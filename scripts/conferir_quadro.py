#!/usr/bin/env python3
"""Confere o quadro e o mapa das três frentes a cada rodada do planejamento (insumo 18; K-006). Sem IA.

Regra conferir-quadro-0.1. O que a checagem do K-001 fazia uma vez (trilhas/planejamento/rodadas/
2026-10-21_K-001/checar_mapa.py, que fica como registro daquela rodada), agora para qualquer rodada:
  1. cada cartão (**K-nnn** na coluna Cartão de trilhas/planejamento/quadro.md) aparece uma vez só;
  2. cada cartão que a seção 6 do mapa (trilhas/planejamento/mapa-tres-frentes.md) aponta existe no quadro,
     por si ou pelos sub-cartões (K-115 → K-115a, K-115b, K-115c);
  3. a tabela de insumos (trilhas/insumos-planejamento.md) e o título da seção 6 do mapa vão até o mesmo
     número (a sincronia que a registrar-melhoria exige para gravar).

Uso:
    python3 scripts/conferir_quadro.py [--raiz <pasta>]
Código 0 = confere; 1 = algum problema (listado).
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ  # noqa: E402

VERSAO = "conferir-quadro-0.1"
CARTAO = re.compile(r"^\| [^|]*\| \*\*(K-\d{3}[a-z]?)\*\*", re.M)


def conferir(raiz: Path) -> tuple[list[str], dict]:
    pl = raiz / "trilhas" / "planejamento"
    quadro = (pl / "quadro.md").read_text(encoding="utf-8")
    mapa = (pl / "mapa-tres-frentes.md").read_text(encoding="utf-8")
    insumos = (raiz / "trilhas" / "insumos-planejamento.md").read_text(encoding="utf-8")
    problemas = []
    cartoes = CARTAO.findall(quadro)
    problemas += [f"cartão {k} aparece {n} vezes no quadro" for k, n in Counter(cartoes).items() if n > 1]
    ids = set(cartoes)
    i = mapa.find("## 6.")
    j = mapa.find("## 7.", i)
    s6 = mapa[i:j] if i >= 0 else ""
    if not s6:
        problemas.append("o mapa não tem a seção 6 (insumos)")
    for k in sorted(set(re.findall(r"K-\d{3}[a-z]?", s6))):
        if k not in ids and not any(c.startswith(k) and len(c) == len(k) + 1 for c in ids):
            problemas.append(f"a seção 6 do mapa aponta {k}, que não está no quadro")
    nums = [int(x) for x in re.findall(r"^\| (\d+) \|", insumos, re.M)]
    tit = re.search(r"^## 6\. Insumos 1 a (\d+)", mapa, re.M)
    ult = max(nums) if nums else 0
    if not tit:
        problemas.append("o título da seção 6 do mapa não diz até que insumo vai")
    elif int(tit.group(1)) != ult:
        problemas.append(f"fora de sincronia: a tabela de insumos vai até {ult} e o título da seção 6 do mapa até {tit.group(1)}")
    return problemas, {"cartoes": len(cartoes), "insumos": ult}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    problemas, n = conferir(raiz)
    for p in problemas:
        print(f"- {p}")
    print(f"{VERSAO}: {n['cartoes']} cartão(ões), insumos até {n['insumos']}: "
          + ("confere" if not problemas else f"{len(problemas)} problema(s)"))
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
