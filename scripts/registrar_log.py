"""Acrescenta uma linha validada ao log de uma Execução: trilhas/logs/AAAA-MM-DD_<agente>.jsonl.

O log completo de agente é gravado pelo curador (sessão principal) depois de cada chamada de Agent,
porque é ele quem recebe os tokens e as chamadas no retorno do Agent (o número oficial; nunca a
soma pelo transcript). Scripts, rotinas e pessoa gravam com `fonte_do_registro` "script", "rotina"
ou "pessoa", sem os campos de agente e com tokens e chamadas null e o motivo.

Uso:
    python scripts/registrar_log.py <arquivo.json>      # um objeto no formato de esquemas/log.schema.json
    python scripts/registrar_log.py -                   # o objeto vem pela entrada padrão
    python scripts/registrar_log.py <arquivo.json> --simular   # valida e mostra, sem gravar

Preenche `data_hora` (hora local, ISO 8601), `fonte_do_registro` ("curador") e o `id` da
Execução (EX-nnnn, o próximo número livre da faixa da conversa em trilhas/logs/; prefixo e
faixa no registro de valores provisórios, esquemas/valores-provisorios.json) se faltarem.
Na linha do curador sem o campo `medida`, preenche a medida pela regra do leitor único (`scripts/medida.py`;
insumo 136): "agregado" na linha do agente curador (soma os subagentes, que têm linha própria), "workflow",
"retomada" (com `retomada_de`), "nao_medido" (tokens null, com o motivo; Bloco 3 do K-004) ou "agente".
O curador declara "consumo_proprio" quando a linha tem consumo que nenhuma outra tem.
Reprova (código 1, sem gravar) se:
  - o objeto não passa no esquema de log (com id, o alcance é obrigatório: D-030);
  - a marca de Execução descartada (`descarta`; insumo 46) aponta para Execução que não está nos logs, já
    marcada, ou para a própria linha;
  - aparece dado pessoal de terceiros (scripts/procurar_dado_pessoal.py).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_esquema, carregar_valores, validar_objeto  # noqa: E402
from procurar_dado_pessoal import achar  # noqa: E402

PASTA_LOGS = Path(os.environ["CL_PASTA_LOGS"]) if os.environ.get("CL_PASTA_LOGS") else RAIZ / "trilhas" / "logs"  # outra pasta só nos testes (K-112)
_VALORES = carregar_valores()["valores"]
PREFIXO_ID = "EX"  # o prefixo da Execução no registro de valores (prefixos_id; insumo 28)
assert PREFIXO_ID in _VALORES["prefixos_id"]["valor"]["tipos"]
FAIXAS = _VALORES["numeracao_id"]["valor"]["faixas"]


def gravador() -> str:
    """A conversa, por padrão; a rotina do workflow grava com CL_GRAVADOR=rotina (K-112)."""
    return os.environ.get("CL_GRAVADOR") or "conversa"


def proximo_id() -> str:
    """O maior número da faixa do gravador + 1 (registro de valores: numeracao_id)."""
    menor, teto = FAIXAS[gravador()]
    maior = menor - 1
    for arq in PASTA_LOGS.glob("*.jsonl"):
        for m in re.finditer(rf'"id": "{PREFIXO_ID}-([0-9]+)"', arq.read_text(encoding="utf-8")):
            if menor <= int(m.group(1)) <= teto:
                maior = max(maior, int(m.group(1)))
    if maior + 1 > teto:
        raise SystemExit(f"faixa {gravador()} cheia ({menor}-{teto}): faixa nova só por decisão")
    return f"{PREFIXO_ID}-{maior + 1:04d}"


def preparar(entrada: dict) -> dict:
    e = dict(entrada)
    e.setdefault("data_hora", datetime.now().astimezone().isoformat(timespec="seconds"))
    e.setdefault("fonte_do_registro", "curador")
    if e["fonte_do_registro"] != "hook-SubagentStop":
        e.setdefault("id", proximo_id())
    if e["fonte_do_registro"] == "curador" and "medida" not in e:
        e["medida"] = medida_padrao(e)
    return e


def medida_padrao(e: dict) -> str:
    """A medida que a linha de agente declara, quando o curador não a deu (insumo 136; scripts/medida.py):
    a do curador agrega os subagentes; a de workflow é a outra conta; tokens null é não medido."""
    if e.get("workflow"):
        return "workflow"
    if e.get("tokens") is None:
        return "nao_medido"
    if e.get("retomada_de"):
        return "retomada"
    return "agregado" if e.get("agente") == "curador" else "agente"


def linhas_dos_logs() -> dict[str, dict]:
    """As linhas com id dos logs, por id."""
    out = {}
    for arq in sorted(PASTA_LOGS.glob("*.jsonl")):
        for l in arq.read_text(encoding="utf-8").splitlines():
            if '"id": "' in l:
                d = json.loads(l)
                if d.get("id"):
                    out[d["id"]] = d
    return out


def conferir_descarte(e: dict) -> list[str]:
    """A marca de Execução descartada (insumo 46) aponta para Execução que está nos logs e ainda sem marca."""
    if not e.get("descarta"):
        return []
    todas = linhas_dos_logs()
    ja = {x["execucao"] for d in todas.values() for x in d.get("descarta", [])}
    erros = []
    for x in e["descarta"]:
        if x["execucao"] not in todas:
            erros.append(f"descarta: {x['execucao']} não está nos logs")
        elif x["execucao"] in ja:
            erros.append(f"descarta: {x['execucao']} já está marcada como descartada")
        elif x["execucao"] == e.get("id"):
            erros.append("descarta: a linha não marca a si mesma")
    return erros


def conferir(e: dict) -> list[str]:
    erros = [f"esquema: {x}" for x in validar_objeto(e, carregar_esquema("log"))]
    erros += conferir_descarte(e)
    texto = json.dumps(e, ensure_ascii=False, indent=0)
    erros += [f"dado pessoal de terceiros: {tipo}: {s}" for _, tipo, s in achar(texto)]
    return erros


def gravar(e: dict) -> Path:
    PASTA_LOGS.mkdir(parents=True, exist_ok=True)
    sufixo = "" if gravador() == "conversa" else f"-{gravador()}"  # arquivo próprio da rotina: sem conflito na junção
    destino = PASTA_LOGS / f"{e['data_hora'][:10]}_{e['agente']}{sufixo}.jsonl"
    with destino.open("a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(e, ensure_ascii=False) + "\n")
    return destino


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivo", help="JSON com a entrada do log, ou - para a entrada padrão")
    ap.add_argument("--simular", action="store_true", help="valida e mostra, sem gravar")
    a = ap.parse_args()
    bruto = sys.stdin.read() if a.arquivo == "-" else Path(a.arquivo).read_text(encoding="utf-8")
    e = preparar(json.loads(bruto))
    erros = conferir(e)
    if erros:
        print("REPROVA: a linha não foi gravada.")
        for x in erros:
            print(f"    - {x}")
        return 1
    if a.simular:
        print("PASSA (simulação, nada gravado)")
        print(json.dumps(e, ensure_ascii=False, indent=2))
        return 0
    destino = gravar(e)
    print(f"PASSA: linha gravada em {destino.relative_to(RAIZ).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
