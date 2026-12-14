"""Confere as Execuções descartadas nos logs e o não reaproveitamento dos IDs que elas deram (insumo 46), sem IA.

Uma Execução cujas saídas foram descartadas antes do commit continua no log, como trilha (o log não se
apaga); o que a marca é uma linha posterior com o campo `descarta` (esquema de log 0.1.2), gravada por
`scripts/registrar_log.py`, com o motivo e os IDs que outra Execução já deu de novo antes da marca
(`ids_reemitidos`). A regra é a do valor `numeracao_id` do registro de valores: "Um ID nunca se repete nem
se reaproveita".

Os IDs de uma Execução: os do campo `recortes` e os dos arquivos de registro em `saidas`
(`.../<PREFIXO>-<número>.json`). Os IDs que a Execução descartada **deu** são os que nenhuma Execução
anterior a ela cita (os que ela só atualizou já eram de outra). Reprova (código 1) se:
  - a marca aponta para uma Execução que não está nos logs, ou a mesma Execução tem duas marcas;
  - um ID que a Execução descartada deu aparece em outra Execução e não está em `ids_reemitidos` da marca
    (ID reaproveitado, ou reemitido sem a trilha dizer);
  - um ID de `ids_reemitidos` não é um dos que a Execução descartada deu (a marca diz o que não houve).
Atualizar depois um registro reemitido não é reaproveitar: ele é o registro de quem o reemitiu.

Uso:
    python scripts/conferir_execucoes.py [--logs <pasta>] [--propor EX-nnnn]
`--propor EX-nnnn` mostra os IDs que a Execução deu e quem os deu de novo, para escrever a marca.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ  # noqa: E402

VERSAO = "conferir-execucoes-0.1"
LOGS = RAIZ / "trilhas" / "logs"
RE_REG = re.compile(r"(?:^|/)([A-Z]{1,3}-[0-9]{4,})\.json$")


def ler(pasta: Path) -> list[dict]:
    out = []
    for arq in sorted(pasta.glob("*.jsonl")):
        for l in arq.read_text(encoding="utf-8").splitlines():
            if l.strip():
                d = json.loads(l)
                if d.get("id"):
                    out.append(d)
    return sorted(out, key=lambda d: (d.get("data_hora", ""), d["id"]))


def ids_da(d: dict) -> set[str]:
    ids = {x for x in d.get("recortes", []) if isinstance(x, str)}
    for s in d.get("saidas", []):
        if m := RE_REG.search(str(s)):
            ids.add(m.group(1))
    return ids


def deu(linhas: list[dict], ex: str) -> tuple[set[str], dict[str, list[str]]]:
    """(IDs que a Execução deu, {ID: as outras Execuções que o citam})."""
    pos = next(i for i, d in enumerate(linhas) if d["id"] == ex)
    antes = set().union(*(ids_da(d) for d in linhas[:pos])) if pos else set()
    dados = ids_da(linhas[pos]) - antes
    outras = {i: [d["id"] for d in linhas if d["id"] != ex and i in ids_da(d)] for i in sorted(dados)}
    return dados, outras


def conferir(linhas: list[dict]) -> tuple[list[str], list[str], list[str]]:
    """(Execuções descartadas, problemas, avisos)."""
    ids = {d["id"] for d in linhas}
    marcas = [(d, x) for d in linhas for x in d.get("descarta", [])]
    descartadas, problemas, avisos = [], [], []
    vistas = set()
    for d, x in marcas:
        ex = x["execucao"]
        if ex not in ids:
            problemas.append(f"{d['id']} marca {ex} como descartada, e {ex} não está nos logs")
            continue
        if ex in vistas:
            problemas.append(f"{ex} tem mais de uma marca de descarte")
            continue
        vistas.add(ex)
        descartadas.append(ex)
        dados, outras = deu(linhas, ex)
        reem = set(x.get("ids_reemitidos", []))
        for i, quem in outras.items():
            if quem and i not in reem:
                problemas.append(f"{i}: dado pela Execução descartada {ex} e usado de novo por {', '.join(quem)} "
                                 f"sem a marca ({d['id']}) dizer (ID reaproveitado)")
        for i in sorted(reem - dados):
            problemas.append(f"{i}: a marca de {ex} ({d['id']}) o diz reemitido, mas {ex} não o deu")
        for i in sorted(dados - reem):
            if not outras.get(i):
                avisos.append(f"{i}: dado por {ex} (descartada) e não usado por outra Execução: não se reaproveita")
    return descartadas, problemas, avisos


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--logs", type=Path, default=LOGS)
    ap.add_argument("--propor")
    a = ap.parse_args()
    pasta = a.logs if a.logs.is_absolute() else RAIZ / a.logs
    linhas = ler(pasta)
    if a.propor:
        if a.propor not in {d["id"] for d in linhas}:
            print(f"{a.propor} não está nos logs")
            return 1
        dados, outras = deu(linhas, a.propor)
        for i, quem in outras.items():
            print(f"{i}: " + (f"reemitido por {', '.join(quem)}" if quem else "não usado por outra Execução"))
        print("ids_reemitidos: " + json.dumps([i for i, q in outras.items() if q]))
        return 0
    descartadas, problemas, avisos = conferir(linhas)
    for p in problemas:
        print(f"PROBLEMA {p}")
    for x in avisos:
        print(f"- {x}")
    reaprov = sum(1 for p in problemas if "reaproveitado" in p)
    n = len(descartadas)
    print(f"{VERSAO}: {n} Execuç{'ão' if n == 1 else 'ões'} descartada{'' if n == 1 else 's'}"
          + (f" ({', '.join(descartadas)})" if descartadas else "")
          + f"; {reaprov} ID reaproveitado; {len(problemas)} problema(s)")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
