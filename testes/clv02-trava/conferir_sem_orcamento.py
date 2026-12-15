"""Confere que o `scripts/orcamento.py` saiu do uso (D-060, fala 14 de Vicente; CLV02, frente trava).

Reprova (código 1) se o arquivo ainda está em `scripts/` ou se algum arquivo vivo o chama ou o cita como
coisa a rodar: os scripts, os agentes e as habilidades (`.claude/`), os workflows, os casos de teste
(`casos*.json`) e as regras (AGENTS.md, CLAUDE.md, README.md). A trilha (`trilhas/`, os logs), o
`RETOMAR.md`, o registro do CLV02 (`clv02/`) e as linhas de essência das decisões no AGENTS.md
(`- **D-nnn:**`, o registro do que foi decidido) e a seção "## Histórico" de agentes e habilidades são
histórico: ficam como estão e não se olham.

Uso:
    python testes/clv02-trava/conferir_sem_orcamento.py [--raiz <pasta>]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
NOME = "orcamento.py"
CHAMADA = re.compile(r"(?<!\w)orcamento\.py|^\s*(from\s+orcamento\s+import|import\s+orcamento\b)")  # o nome solto ou o import
VIVOS = ("scripts/*.py", ".claude/agents/*.md", ".claude/skills/*/SKILL.md", ".claude/skills/*/exemplos/casos*.json",
         ".github/workflows/*.yml", "testes/*/casos.json", "testes/*/*.py", "AGENTS.md", "CLAUDE.md", "README.md")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    achados = []
    if (raiz / "scripts" / NOME).exists():
        achados.append(f"scripts/{NOME} ainda está na pasta")
    proprio = Path(__file__).resolve()
    for padrao in VIVOS:
        for arq in sorted(raiz.glob(padrao)):
            if arq.resolve() == proprio:
                continue
            historico = False
            for n, linha in enumerate(arq.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if linha.startswith("## "):
                    historico = linha.strip() == "## Histórico"
                if historico or (arq.name == "AGENTS.md" and linha.startswith("- **D-")):
                    continue
                if CHAMADA.search(linha):
                    achados.append(f"{arq.relative_to(raiz)}:{n} cita {NOME}")
    for x in achados:
        print(f"- {x}")
    print(f"conferir-sem-orcamento: " + ("nenhum uso vivo do script da conta antiga" if not achados else f"{len(achados)} uso(s) vivo(s)"))
    return 1 if achados else 0


if __name__ == "__main__":
    sys.exit(main())
