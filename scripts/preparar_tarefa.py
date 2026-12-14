#!/usr/bin/env python3
"""Prepara a tarefa de um cartão do quadro (K-006, habilidade preparar-tarefa). Sem IA; não grava nada.

Regra preparar-tarefa-0.1. Junta, para um cartão, o que a sessão precisa para abrir o trabalho, sem decidir
nada por ela:
  - o cartão como está no quadro (coluna, título, origem, destino); cartão concluído ou encerrado não vira
    tarefa (reprova);
  - os insumos que a seção 6 do mapa das três frentes aponta para ele;
  - com --agente e --habilidade: o modelo e o esforço do frontmatter do agente (o que roda; D-060, toda tarefa
    diz modelo e esforço) e a estimativa do lote pela última medida do mesmo agente com a mesma habilidade
    (scripts/medida.py), ou, sem medida, a estimativa do registro (orcamento.estimativa_sem_medida), dita
    como estimativa.

Uso:
    python3 scripts/preparar_tarefa.py --cartao K-nnn [--agente <a> --habilidade <h>] [--raiz <pasta>] [--logs <pasta>]
Código 0 = tarefa preparada; 1 = cartão ausente, concluído ou agente inexistente.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ  # noqa: E402
import medida  # noqa: E402

VERSAO = "preparar-tarefa-0.1"
FECHADO = ("Concluído", "Encerrado")


def cartao(raiz: Path, k: str) -> dict | None:
    for l in (raiz / "trilhas" / "planejamento" / "quadro.md").read_text(encoding="utf-8").splitlines():
        cel = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cel) >= 4 and re.match(rf"\*\*{re.escape(k)}\*\*", cel[1]):
            titulo = re.sub(r"\*\*", "", cel[1]).split(". *")[0]
            return {"coluna": cel[0], "titulo": titulo[:300], "origem": cel[2], "destino": cel[3][:300]}
    return None


def insumos(raiz: Path, k: str) -> list[str]:
    mapa = (raiz / "trilhas" / "planejamento" / "mapa-tres-frentes.md").read_text(encoding="utf-8")
    i, j = mapa.find("## 6."), mapa.find("## 7.", mapa.find("## 6."))
    out = []
    for l in mapa[i:j].splitlines():
        cel = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cel) >= 3 and re.match(r"\d+,", cel[0]) and re.search(rf"{re.escape(k)}(?![\d])", cel[2]):
            out.append(cel[0].split(",")[0])
    return out


def frontmatter(arq: Path) -> dict:
    linhas = arq.read_text(encoding="utf-8").splitlines()
    fim = next(i for i, x in enumerate(linhas[1:], 1) if x.strip() == "---")
    return {m.group(1): m.group(2).strip() for x in linhas[1:fim] if (m := re.match(r"^([\w-]+):\s*(.*)$", x))}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cartao", required=True)
    ap.add_argument("--agente")
    ap.add_argument("--habilidade")
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--logs", type=Path, default=medida.LOGS)
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    logs = a.logs if a.logs.is_absolute() else RAIZ / a.logs
    c = cartao(raiz, a.cartao)
    if c is None:
        print(f"{VERSAO}: o cartão {a.cartao} não está no quadro")
        return 1
    if c["coluna"].startswith(FECHADO):
        print(f"{VERSAO}: o cartão {a.cartao} está em '{c['coluna']}': não vira tarefa")
        return 1
    print(f"- cartão: {c['titulo']}")
    print(f"- coluna: {c['coluna']}; origem: {c['origem']}")
    print(f"- destino: {c['destino']}")
    ins = insumos(raiz, a.cartao)
    print(f"- insumos que o mapa aponta: {', '.join(ins) if ins else 'nenhum'}")
    if a.agente:
        arq = raiz / ".claude" / "agents" / f"{a.agente}.md"
        if not arq.is_file():
            print(f"{VERSAO}: o agente {a.agente} não existe em .claude/agents/")
            return 1
        fm = frontmatter(arq)
        print(f"- modelo e esforço (frontmatter de {a.agente}): {fm.get('model', '?')}, {fm.get('effort', '?')}")
        if a.habilidade:
            u = medida.ultima_medida(logs, a.agente, a.habilidade)
            if u:
                print(f"- estimativa do lote: {medida.milhar(u['tokens'])} tokens, a última medida de "
                      f"{a.agente}/{a.habilidade} ({str(u.get('data_hora', ''))[:10]})")
            else:
                orc = json.loads((RAIZ / "esquemas" / "valores-provisorios.json").read_text(encoding="utf-8"))
                est = orc["valores"]["orcamento"]["valor"]["estimativa_sem_medida"]
                print(f"- estimativa do lote: {medida.milhar(est)} tokens, sem medida de {a.agente}/{a.habilidade} "
                      "(orcamento.estimativa_sem_medida do registro; estimativa, não medida)")
    print(f"{VERSAO}: tarefa preparada para {a.cartao}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
