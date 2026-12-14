"""A cadência das rotinas sem IA calibrada pelo rendimento medido (calibrar-cadencia-0.1; insumo 101; D-048).

A D-048 pede que a cadência de cada ambiente saia do rendimento medido; a agenda-0.1 começou com números
da ficha (o mínimo de cada linha de `ambientes/rotinas.json`) sem conferência pelos primeiros dias. Este
script lê as rodadas gravadas (`trilhas/relatorios/rodadas.jsonl`) e calcula, por ambiente:

- rodadas válidas: as sem erro da fonte (o erro não mede rendimento, como na agenda);
- taxa de novidade: a fração das válidas com Entrada nova ou pegada nova (o cursor que avança não conta:
  é o que falta ver, não o que rendeu);
- o mínimo medido: o mínimo da ficha dividido pela taxa, arredondado para cima e limitado ao máximo da linha
  (taxa 1: o da ficha; taxa 0: o máximo); sem rodada válida, o da ficha;
- os primeiros 7 dias: rodadas, Entradas novas e pegadas novas a partir da primeira rodada do ambiente.

O resultado é valor provisório do registro (`cadencia_rotinas_medida`), com as rodadas até a data `ate`;
a agenda usa o mínimo medido quando ele é maior que o da ficha (agenda-0.2). As rodadas reprovadas pelo
portão (`rodadas-reprovadas.jsonl`) não têm linha por ambiente e ficam fora, dito no registro.

Uso:
    python scripts/calibrar_cadencia.py                 # mostra a calibração
    python scripts/calibrar_cadencia.py --gravar        # grava no registro de valores
    python scripts/calibrar_cadencia.py --conferir      # o registro bate com as rodadas até a data dele?
    python scripts/calibrar_cadencia.py --conferir --rodadas <arquivo>
"""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
import sys
from datetime import date, timedelta
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_valores  # noqa: E402

VERSAO = "calibrar-cadencia-0.1"
CHAVE = "cadencia_rotinas_medida"


def novidade(r: dict) -> bool:
    return bool(r.get("entradas_novas") or r.get("pegadas_novas"))


def calibrar(hist: list[dict], linhas: dict[str, dict]) -> dict[str, dict]:
    padrao = carregar_valores()["valores"]["cadencia_rotinas"]["valor"]
    por_amb: dict[str, list[dict]] = {}
    for r in hist:
        por_amb.setdefault(r["ambiente"], []).append(r)
    saida = {}
    for am in sorted(set(por_amb) | set(linhas)):
        linha = linhas.get(am, {})
        mini = int(linha.get("cadencia_min_dias", padrao["min_dias_padrao"]))
        maxi = max(mini, int(linha.get("cadencia_max_dias", padrao["max_dias_padrao"])))
        rs = sorted(por_amb.get(am, []), key=lambda r: r["data"])
        validas = [r for r in rs if not r.get("erro")]
        com = sum(1 for r in validas if novidade(r))
        taxa = round(com / len(validas), 3) if validas else None
        if taxa is None:
            medido = mini
        elif com == 0:
            medido = maxi
        else:
            medido = min(maxi, math.ceil(Fraction(mini * len(validas), com)))
        primeiros = {"rodadas": 0, "entradas_novas": 0, "pegadas_novas": 0}
        if rs:
            fim = date.fromisoformat(rs[0]["data"]) + timedelta(days=7)
            for r in rs:
                if date.fromisoformat(r["data"]) < fim:
                    primeiros["rodadas"] += 1
                    primeiros["entradas_novas"] += int(r.get("entradas_novas") or 0)
                    primeiros["pegadas_novas"] += int(r.get("pegadas_novas") or 0)
        saida[am] = {"rodadas": len(rs), "rodadas_validas": len(validas), "taxa_novidade": taxa,
                     "min_ficha": mini, "min_dias": medido, "max_dias": maxi, "primeiros_7_dias": primeiros}
    return saida


def ler_rodadas(arq: Path, ate: str | None = None) -> list[dict]:
    if not arq.exists():
        return []
    rs = [json.loads(x) for x in arq.read_text(encoding="utf-8").splitlines() if x.strip()]
    return [r for r in rs if ate is None or r["data"] <= ate]


def linhas_rotinas(raiz: Path) -> dict[str, dict]:
    cfg = json.loads((raiz / "ambientes" / "rotinas.json").read_text(encoding="utf-8"))
    return {k: v for k, v in cfg.items() if k.startswith("AM-")}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rodadas", type=Path, default=RAIZ / "trilhas" / "relatorios" / "rodadas.jsonl")
    ap.add_argument("--gravar", action="store_true")
    ap.add_argument("--conferir", action="store_true")
    a = ap.parse_args()
    linhas = linhas_rotinas(RAIZ)
    if a.conferir:
        reg = carregar_valores()["valores"][CHAVE]["valor"]
        todas = ler_rodadas(a.rodadas)
        cal = calibrar(ler_rodadas(a.rodadas, reg["ate"]), linhas)
        if cal != reg["ambientes"]:
            dif = sorted(k for k in set(cal) | set(reg["ambientes"]) if cal.get(k) != reg["ambientes"].get(k))
            print(f"{VERSAO}: calibração desatualizada (até {reg['ate']}): muda em {', '.join(dif)}; "
                  "refazer com --gravar")
            return 1
        depois = sum(1 for r in todas if r["data"] > reg["ate"])
        print(f"{VERSAO}: bate com as rodadas até {reg['ate']}" + (f"; {depois} rodada(s) depois, para a próxima calibração" if depois else ""))
        return 0
    rs = ler_rodadas(a.rodadas)
    cal = calibrar(rs, linhas)
    for am, c in cal.items():
        print(f"{am}: mínimo {c['min_ficha']} → {c['min_dias']} dia(s); taxa {c['taxa_novidade']} em "
              f"{c['rodadas_validas']} rodada(s) válida(s) de {c['rodadas']}; primeiros 7 dias: {c['primeiros_7_dias']}")
    if a.gravar:
        arq = RAIZ / "esquemas" / "valores-provisorios.json"
        tudo = json.loads(arq.read_text(encoding="utf-8"))
        v = tudo["valores"][CHAVE]["valor"]
        v.update(ate=max((r["data"] for r in rs), default=None), ambientes=cal)
        arq.write_text(json.dumps(tudo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{VERSAO}: gravado em {CHAVE} (rodadas até {v['ate']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
