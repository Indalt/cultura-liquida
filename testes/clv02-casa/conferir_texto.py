"""Confere que um texto traz e não traz certas expressões (casos da frente casa do CLV02; sem IA).

Uso: python testes/clv02-casa/conferir_texto.py <arquivo> [--contem "..."]... [--nao-contem "..."]...
Código 0 = tudo como pedido; 1 = alguma expressão faltou ou sobrou (a saída diz qual).
"""
import argparse
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("arquivo")
    ap.add_argument("--contem", action="append", default=[])
    ap.add_argument("--nao-contem", action="append", default=[])
    a = ap.parse_args()
    p = Path(a.arquivo) if Path(a.arquivo).is_absolute() else RAIZ / a.arquivo
    t = p.read_text(encoding="utf-8")
    prob = [f"falta: {x!r}" for x in a.contem if x not in t] + [f"sobra: {x!r}" for x in a.nao_contem if x in t]
    for x in prob:
        print("A CORRIGIR:", x)
    print(f"{a.arquivo}: " + ("em ordem" if not prob else f"{len(prob)} a corrigir"))
    return 1 if prob else 0


if __name__ == "__main__":
    sys.exit(main())
