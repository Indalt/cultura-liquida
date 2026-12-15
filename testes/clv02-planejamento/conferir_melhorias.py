#!/usr/bin/env python3
"""Confere a estrutura do agente de melhorias e das suas habilidades (K-006; CLV02, frente planejamento). Sem IA.

O que confere, numa pasta com agents/ e skills/ (padrão: a .claude do projeto):
  - agents/melhorias.md tem cabeçalho com name, description, tools, model, effort e a lista skills, e a lista
    traz as cinco habilidades do ciclo (registrar-melhoria, consolidar-para-planejamento, medir-custo,
    preparar-tarefa, triar-contribuicao);
  - cada habilidade listada tem skills/<nome>/SKILL.md, com as seções do formato do projeto e a pasta
    exemplos/;
  - nos Passos, ao menos um passo cita script existente (pela classificação de scripts/levantar_habilidades.py),
    e todo `scripts/x.py` citado no SKILL.md existe em scripts/.

Uso: python3 testes/clv02-planejamento/conferir_melhorias.py [--claude <pasta>] [--scripts <pasta>]
Código 0 = confere; 1 = algum problema (listado).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
from levantar_habilidades import classificar, passos  # noqa: E402

ESPERADAS = ["registrar-melhoria", "consolidar-para-planejamento", "medir-custo", "preparar-tarefa", "triar-contribuicao"]
CHAVES = ["name", "description", "tools", "model", "effort", "skills"]
SECOES = ["Objetivo", "Quando usar", "Entradas e saídas", "Passos", "Teto e custo", "Critério de parada", "O que não faz"]


def cabecalho(arq: Path) -> tuple[dict, list[str]]:
    linhas = arq.read_text(encoding="utf-8").splitlines()
    fim = next((i for i, x in enumerate(linhas[1:], 1) if x.strip() == "---"), None) if linhas and linhas[0] == "---" else None
    if fim is None:
        return {}, []
    chaves, lista, atual = {}, [], None
    for x in linhas[1:fim]:
        if m := re.match(r"^([\w-]+):\s*(.*)$", x):
            atual = m.group(1)
            chaves[atual] = m.group(2).strip()
        elif (m := re.match(r"^\s+-\s+(\S+)", x)) and atual == "skills":
            lista.append(m.group(1))
    return chaves, lista


def conferir(claude: Path, scripts: Path) -> list[str]:
    probs = []
    existentes = {p.name for p in scripts.glob("*.py")}
    ag = claude / "agents" / "melhorias.md"
    if not ag.is_file():
        return [f"falta {ag}"]
    ch, skills = cabecalho(ag)
    probs += [f"melhorias.md sem '{c}' no cabeçalho" for c in CHAVES if c not in ch]
    if ch.get("name") != "melhorias":
        probs.append("melhorias.md: o name não é 'melhorias'")
    probs += [f"melhorias.md não lista a habilidade {s}" for s in ESPERADAS if s not in skills]
    for s in skills:
        sk = claude / "skills" / s / "SKILL.md"
        if not sk.is_file():
            probs.append(f"habilidade {s} sem SKILL.md")
            continue
        texto = sk.read_text(encoding="utf-8")
        probs += [f"{s}: sem a seção '{t}'" for t in SECOES if not re.search(rf"^## {re.escape(t)}", texto, re.M)]
        if not (sk.parent / "exemplos").is_dir():
            probs.append(f"{s}: sem a pasta exemplos/")
        ps = passos(texto)
        if not any(classificar(t, existentes)[0] == "tem script" for _, t in ps):
            probs.append(f"{s}: nenhum passo cita script existente")
        probs += [f"{s}: cita scripts/{x}, que não existe" for x in sorted(set(re.findall(r"scripts/([a-z_][a-z0-9_]*\.py)", texto)))
                  if x not in existentes]
    return probs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--claude", type=Path, default=RAIZ / ".claude")
    ap.add_argument("--scripts", type=Path, default=RAIZ / "scripts")
    a = ap.parse_args()
    abs_ = lambda p: p if p.is_absolute() else RAIZ / p  # noqa: E731
    probs = conferir(abs_(a.claude), abs_(a.scripts))
    for p in probs:
        print(f"- {p}")
    print("conferir-melhorias: " + ("confere" if not probs else f"{len(probs)} problema(s)"))
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
