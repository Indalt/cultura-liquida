"""Confere as normas da triagem fixa contra a conferência na fonte oficial (insumo 53; regra R-TF).

Cada norma dos casos e dos avisos de esquemas/triagem-fixa.json tem de ter, no arquivo de conferência
(padrão: clv02/regras/conferencia-normas-2026-12-14.json), um item com a mesma referência:
  - resultado "bate": cada fragmento lido na fonte oficial está no trecho guardado na regra (espaços e
    quebras de linha normalizados; o "(...)" do trecho guardado só separa fragmentos);
  - resultado "conferido antes": o item aponta a conferência anterior (conferencia_anterior).
Norma sem item, item sem fragmento ou fragmento que não está no trecho reprova (código 1).
O script não abre a fonte: confere o que foi lido e registrado, de modo reprodutível.

Uso:
    python scripts/conferir_normas_triagem.py [--regra esquemas/triagem-fixa.json] [--conferencia <arquivo>]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import ESQUEMAS, RAIZ, carregar_json  # noqa: E402

CONFERENCIA = RAIZ / "clv02" / "regras" / "conferencia-normas-2026-12-14.json"


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip()


def normas_da_regra(regra: dict) -> list[tuple[str, dict]]:
    out = [(f"caso {k}", v["norma"]) for k, v in regra.get("casos", {}).items()]
    for k, v in (regra.get("avisos") or {}).items():
        if isinstance(v, dict):
            out += [(f"aviso {k}", n) for n in v.get("normas", [])]
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--regra", type=Path, default=ESQUEMAS / "triagem-fixa.json")
    ap.add_argument("--conferencia", type=Path, default=CONFERENCIA)
    a = ap.parse_args()
    regra = carregar_json(a.regra if a.regra.is_absolute() else RAIZ / a.regra)
    conf = carregar_json(a.conferencia if a.conferencia.is_absolute() else RAIZ / a.conferencia)
    itens = {i["referencia"]: i for i in conf.get("itens", [])}
    erros, ok = [], 0
    for onde, n in normas_da_regra(regra):
        ref = n.get("referencia", "")
        i = itens.get(ref)
        if not i:
            erros.append(f"{onde}: a norma {ref!r} não tem conferência")
            continue
        if i.get("resultado") == "conferido antes":
            if not i.get("conferencia_anterior"):
                erros.append(f"{onde}: {ref!r} 'conferido antes' sem apontar a conferência anterior")
            else:
                ok += 1
            continue
        if i.get("resultado") != "bate" or not i.get("fragmentos"):
            erros.append(f"{onde}: {ref!r} sem resultado 'bate' com fragmentos lidos na fonte")
            continue
        trecho = norm(n.get("trecho", ""))
        fora = [f for f in i["fragmentos"] if norm(f) not in trecho]
        if fora:
            erros.append(f"{onde}: {ref!r}: o fragmento lido {fora[0]!r} não está no trecho guardado na regra")
        else:
            ok += 1
    for e in erros:
        print(f"REPROVA: {e}")
    print(f"{regra.get('versao_regra')}: {ok} norma(s) bate com a conferência de {conf.get('data')}"
          f" ({a.conferencia.name}); {len(erros)} problema(s)")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
