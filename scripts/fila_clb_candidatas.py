#!/usr/bin/env python3
"""A fila das CLB candidatas de outro termo (K-207), pronta para o pipeline do projeto. Sem IA; não lê Entradas.

Regra fila-clb-candidatas-0.1 (valor `fila_clb_candidatas` de esquemas/valores-provisorios.json). Lê cada
linha de lista de trilhas/planejamento/clb-candidatas.md (as registradas, "- CL-nnnn: termo TE-nnnn (...)",
e as que o detectar_clb.py acha, "- sem CL: nome "..." (sem Termo); origem: ... no texto de EN-..., ... e mais
N"), e devolve a fila na ordem da regra, com o próximo passo de cada uma. A leitura e a busca de cada
candidata são do pipeline do projeto, quando ele rodar (gastam IA); aqui só a ordem e o critério.
Nenhuma linha some: a linha de lista que não se lê reprova o --conferir. Não chama Vicente (K-207).

Uso:
    python3 scripts/fila_clb_candidatas.py [--arquivo <md>] [--json] [--conferir] [--max N]
Código 0 = leu (com --conferir: todas as linhas lidas); 1 = com --conferir, alguma linha não se lê.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_valores  # noqa: E402

VERSAO = "fila-clb-candidatas-0.1"
ARQUIVO = RAIZ / "trilhas" / "planejamento" / "clb-candidatas.md"
COM_CL = re.compile(r"^- (CL-\d{4,}): termo (TE-\d{4,}) \(([^)]+)\); origem: (.+)$")
SEM_CL = re.compile(r"^- sem CL: nome \"([^\"]+)\" \(sem Termo\); origem: .*?no texto de ([^()]+?) \(")


def entradas(lista: str) -> int:
    ids = re.findall(r"EN-\d+", lista)
    mais = re.search(r"e mais (\d+)", lista)
    return len(ids) + (int(mais.group(1)) if mais else 0)


def ler(arq: Path) -> tuple[list[dict], list[str]]:
    itens, ilegiveis = [], []
    for n, l in enumerate(arq.read_text(encoding="utf-8").splitlines(), 1):
        if not l.startswith("- "):
            continue
        if m := COM_CL.match(l):
            itens.append({"id": m.group(1), "nome": m.group(3), "termo": m.group(2), "com_cl": True,
                          "entradas": None, "linha": n})  # a origem cita Evidências e Trechos, não Entradas
        elif m := SEM_CL.match(l):
            itens.append({"id": None, "nome": m.group(1), "termo": None, "com_cl": False,
                          "entradas": entradas(m.group(2)), "linha": n})
        else:
            ilegiveis.append(f"l. {n}: {l[:80]}")
    return itens, ilegiveis


def ordenar(itens: list[dict], regra: dict) -> list[dict]:
    fila = sorted(itens, key=lambda x: (not x["com_cl"], -(x["entradas"] or 0), x["nome"].casefold()))
    for i, x in enumerate(fila, 1):
        x["ordem"] = i
        x["proximo_passo"] = regra["proximo_passo"]["com_cl" if x["com_cl"] else "sem_cl"]
    return fila


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arquivo", type=Path, default=ARQUIVO)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--conferir", action="store_true")
    ap.add_argument("--max", type=int)
    a = ap.parse_args()
    arq = a.arquivo if a.arquivo.is_absolute() else RAIZ / a.arquivo
    regra = carregar_valores()["valores"]["fila_clb_candidatas"]["valor"]
    itens, ilegiveis = ler(arq)
    fila = ordenar(itens, regra)[: a.max or None]
    if a.json:
        print(json.dumps({"versao_regra": regra["versao_regra"], "fila": fila, "ilegiveis": ilegiveis},
                         ensure_ascii=False, indent=1))
    else:
        for x in fila:
            quem = f"{x['id']} ({x['termo']})" if x["com_cl"] else "sem CL"
            qt = "origem em Evidências do acervo" if x["entradas"] is None else f"{x['entradas']} Entrada(s)"
            print(f"{x['ordem']}. {quem}: \"{x['nome']}\", {qt}; próximo: {x['proximo_passo']}")
        for x in ilegiveis:
            print(f"- linha que não se lê: {x}")
    if not a.json:
        print(f"{VERSAO}: {len(itens)} candidata(s) na fila ({sum(x['com_cl'] for x in itens)} com CL), "
              f"{len(ilegiveis)} linha(s) que não se leem")
    return 1 if a.conferir and ilegiveis else 0


if __name__ == "__main__":
    sys.exit(main())
