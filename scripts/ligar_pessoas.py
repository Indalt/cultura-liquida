"""Liga o código provisório de pessoa à tabela local código → nome (pessoas-0.1; regra R-PES-PROVISORIO; insumo 128).

Roda na máquina local, onde está a tabela (fora do repositório). A Entrada gravada sem a tabela
(`gravar_extracao.py --sem-tabela`) tem Pessoa com código provisório por Entrada; quem tem a tabela grava,
fora do Git, o arquivo de ligação {"P-nnnn": {"nome": ..., "outras_formas": [...], "juncao_fonte": {...}}}
e roda este script, que:
  - recusa o arquivo de ligação ou a pasta privada dentro do repositório (fora os casos de teste);
  - recusa o código que não é provisório (a nota do registro no Git não começa por
    "código provisório por Entrada");
  - aplica a regra da junção de formas (pessoas-0.1: a forma que não é parte do nome precisa do trecho
    da fonte que diz as duas formas juntas);
  - põe o código na tabela local; se a tabela já tem o mesmo nome noutro código, anota na tabela
    local que é a mesma pessoa (a junção no acervo, com fundido_em, fica na lacuna L-PES-1 de
    clv02/regras/lacunas.json);
  - troca a nota do registro no Git para "código ligado à tabela local", sem nome.
Nenhum nome vai ao Git: a saída só diz códigos.

Uso:
    python scripts/ligar_pessoas.py <ligacao.json> [--raiz <pasta>] [--privado <pasta>] [--simular]
Código 0 = ligado (ou simulado); 1 = recusado (nada gravado).
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ  # noqa: E402
from gravar_extracao import NOTA_PROVISORIO, REGRA_PESSOAS, chave, fora_do_repositorio, juncao_sem_base, pasta_privada  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ligacao", type=Path)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--privado", type=Path)
    ap.add_argument("--simular", action="store_true")
    a = ap.parse_args()
    lig = a.ligacao if a.ligacao.is_absolute() else RAIZ / a.ligacao
    if not fora_do_repositorio(lig):
        print("REPROVA: o arquivo de ligação está dentro do repositório (o nome nunca fica na pasta versionada); nada gravado.")
        return 1
    privado = a.privado if a.privado else pasta_privada()
    privado = privado if privado.is_absolute() else RAIZ / privado
    if not fora_do_repositorio(privado):
        print("REPROVA: a pasta privada está dentro do repositório; nada gravado.")
        return 1
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    mapa = json.loads(lig.read_text(encoding="utf-8"))
    arq_tab = privado / "tabela.json"
    tabela = json.loads(arq_tab.read_text(encoding="utf-8")) if arq_tab.exists() else {}
    erros, mudados = [], {}
    for cod, info in mapa.items():
        arq = raiz / "acervo" / "pessoas" / f"{cod}.json"
        if not arq.exists():
            erros.append(f"{cod}: não há registro de pessoa com esse código no acervo")
            continue
        reg = json.loads(arq.read_text(encoding="utf-8"))
        if not str(reg.get("nota", "")).startswith(NOTA_PROVISORIO):
            erros.append(f"{cod}: não é código provisório (a ligação por este caminho é só do código gravado sem a tabela)")
            continue
        if not info.get("nome"):
            erros.append(f"{cod}: ligação sem nome")
            continue
        erros += juncao_sem_base(cod, info)
        mesmo = next((c for c, t in tabela.items() if c != cod and chave(t.get("nome", "")) == chave(info["nome"])), None)
        tabela[cod] = {"nome": info["nome"], "outras_formas": info.get("outras_formas", []),
                       "onde": [f"acervo/pessoas/{cod}.json"], **({"juncao_fonte": info["juncao_fonte"]} if info.get("juncao_fonte") else {}),
                       **({"mesma_pessoa_que": mesmo} if mesmo else {})}
        resto = reg["nota"].split(";", 1)[0].split(", na Entrada ", 1)
        en = resto[1] if len(resto) > 1 else "?"
        reg["nota"] = (f"código ligado à tabela local em {date.today().isoformat()} ({REGRA_PESSOAS}); gravado antes sem a tabela, "
                       f"na Entrada {en}; no Git, só o código e os papéis")
        mudados[arq] = reg
        print(f"{cod} ligado à tabela local" + (f"; mesmo nome que {mesmo} na tabela (a junção no acervo fica na lacuna L-PES-1)"
                                                 if mesmo else ""))
    if erros:
        for e in erros:
            print(f"REPROVA: {e}")
        print("nada gravado")
        return 1
    if a.simular:
        print(f"simulado: nada gravado ({len(mudados)} código(s))")
        return 0
    privado.mkdir(parents=True, exist_ok=True)
    arq_tab.write_text(json.dumps(tabela, ensure_ascii=False, indent=2), encoding="utf-8")
    for arq, reg in mudados.items():
        arq.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(mudados)} código(s) ligado(s); tabela local: {arq_tab}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
