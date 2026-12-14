"""Confere o guia de liberação que cada Falta aponta (insumo 124; regra R-CT de clv02/regras/REGRAS.md).

A Falta com caminho_de_liberacao.guia tem de apontar um guia que existe (um G-... com arquivo em
trilhas/*/guias/) ou dizer que o guia está "a preparar". O guia que só existe como exemplo da
habilidade guia-de-liberacao (.claude/skills/guia-de-liberacao/exemplos/) não é guia real: a Falta que
o aponta reprova, com a indicação do guia real do mesmo assunto quando há. Falta sem caminho de
liberação (tipos não jurídicos) não entra na conta.

Uso:
    python scripts/conferir_guias.py <arquivo ou pasta de Faltas> [...]
Código 0 = todo guia existe ou está "a preparar"; 1 = guia inexistente ou só de exemplo.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_json  # noqa: E402

ID_GUIA = re.compile(r"^(G-[A-Za-z0-9-]+)")


def guias_em(padrao: str) -> dict[str, Path]:
    out = {}
    for arq in sorted(RAIZ.glob(padrao)):
        try:
            d = carregar_json(arq)
        except Exception:
            continue
        if isinstance(d, dict) and str(d.get("id", "")).startswith("G-"):
            out[d["id"]] = arq
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("alvos", nargs="+", type=Path)
    a = ap.parse_args()
    reais = guias_em("trilhas/*/guias/*.json")
    exemplos = guias_em(".claude/skills/guia-de-liberacao/exemplos/*.json")
    arquivos = []
    for alvo in a.alvos:
        p = alvo if alvo.is_absolute() else RAIZ / alvo
        arquivos += sorted(p.glob("*.json")) if p.is_dir() else [p]
    erros, ok = [], 0
    for arq in arquivos:
        f = carregar_json(arq)
        guia = str((f.get("caminho_de_liberacao") or {}).get("guia") or "").strip()
        if not guia:
            continue
        onde = f.get("id") or arq.name
        m = ID_GUIA.match(guia)
        gid = m.group(1) if m else ""
        if gid in reais:
            ok += 1
            print(f"{onde}: guia existe ({gid}: {reais[gid].relative_to(RAIZ)})")
        elif "a preparar" in guia:
            ok += 1
            print(f"{onde}: guia a preparar ({guia[:80]})")
        elif gid in exemplos:
            mesmo = [g for g in reais if g.split("-")[1] == gid.split("-")[1]]
            erros.append(f"{onde}: o guia {gid} só existe como guia de exemplo da habilidade guia-de-liberacao"
                         + (f"; o guia real do assunto é {', '.join(mesmo)}" if mesmo else ""))
        else:
            erros.append(f"{onde}: o guia {guia[:80]!r} não existe em trilhas/*/guias/ e não diz 'a preparar'")
    for e in erros:
        print(f"REPROVA: {e}")
    print(f"guias: {ok} Falta(s) com guia que existe ou a preparar; {len(erros)} problema(s)")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
