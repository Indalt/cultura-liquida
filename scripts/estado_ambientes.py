"""O estado de cada Ambiente calculado do que a ferramenta faz nele (insumo 137; antes, insumo 47), sem IA.

Os dois eixos de estado do Ambiente (Fundação, l. 415 e l. 590): escavação (proposto → mapeando →
minerando → exaurido, "sempre por Recorte") e monitoramento, "que nunca se exaure". Os campos
`estado_escavacao` e `estado_monitoramento` de cada `ambientes/AM-*.json` foram escritos à mão quando o
Ambiente nasceu, e nada os atualizava: os 69 seguiam 'não iniciado' e 'proposto' com a rotina diária
consultando quatro deles todo dia. Aqui o estado se calcula a cada leitura, pela regra do valor
`estado_ambiente` do registro de valores (esquemas/valores-provisorios.json):
  - monitoramento: "ativo" se o Ambiente está ligado na agenda das rotinas (`ambientes/rotinas.json`);
    "pausado" se está na agenda desligado e já teve Recorte; "não iniciado" no resto;
  - escavação, pelos Recortes do Ambiente (`ambientes/recortes/`, sem os retirados): "proposto" sem Recorte;
    "mapeando" com Recorte e nenhum item visto ainda; "minerando" com item visto e Recorte por terminar
    (aberto, em curso ou interrompido por teto); "exaurido" com todos os Recortes percorridos pela busca ou
    lidos por inteiro (vale até uma variante nova reabrir, l. 415).
Não grava nada: o relatório do dia e o relatório do piloto leem o calculado; o campo do AM fica como o
registro de quando o Ambiente nasceu.

Uso:
    python scripts/estado_ambientes.py [--raiz <pasta>] [--so AM-0021 ...] [--conferir] [--json]
`--conferir` reprova (código 1) se o estado registrado no AM diverge do calculado.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_json, carregar_valores  # noqa: E402

REGRA = carregar_valores()["valores"]["estado_ambiente"]["valor"]
VERSAO = REGRA["versao_regra"]


def _json_dir(p: Path) -> list[dict]:
    return [carregar_json(a) for a in sorted(p.glob("*.json"))] if p.exists() else []


def calcular(raiz: Path) -> list[dict]:
    """Uma linha por Ambiente: id, nome, registrado e calculado nos dois eixos, e o porquê."""
    amb = raiz / "ambientes"
    ams = [a for a in _json_dir(amb) if str(a.get("id", "")).startswith("AM-")]
    agenda = carregar_json(amb / "rotinas.json") if (amb / "rotinas.json").exists() else {}
    rcs = defaultdict(list)
    for r in _json_dir(amb / "recortes"):
        if not r.get("retirado"):
            rcs[r.get("ambiente")].append(r)
    terminados = set(REGRA["recorte_terminado"])
    out = []
    for a in ams:
        i = a["id"]
        meus = rcs.get(i, [])
        lig = agenda.get(i) if isinstance(agenda.get(i), dict) else None
        if lig and lig.get("ligado"):
            mon, pq_m = "ativo", "ligado na agenda das rotinas"
        elif lig and meus:
            mon, pq_m = "pausado", "na agenda, desligado, depois de ter Recorte"
        else:
            mon, pq_m = "não iniciado", "fora da agenda das rotinas" if not lig else "na agenda, desligado, sem Recorte"
        est = Counter(r.get("estado") for r in meus)
        visto = any((r.get("total_visto") or 0) > 0 for r in meus)
        if not meus:
            esc, pq_e = "proposto", "sem Recorte"
        elif all(r.get("estado") in terminados for r in meus):
            esc, pq_e = "exaurido", f"{len(meus)} Recorte(s), todos terminados"
        elif not visto:
            esc, pq_e = "mapeando", f"{len(meus)} Recorte(s), nenhum item visto ainda"
        else:
            esc, pq_e = "minerando", ", ".join(f"{k} {v}" for k, v in sorted(est.items()))
        out.append({"id": i, "nome": a.get("nome", ""), "recortes": len(meus),
                    "registrado": {"monitoramento": a.get("estado_monitoramento"), "escavacao": a.get("estado_escavacao")},
                    "calculado": {"monitoramento": mon, "escavacao": esc},
                    "porque": {"monitoramento": pq_m, "escavacao": pq_e}, "versao_regra": VERSAO})
    return out


def contagem(linhas: list[dict]) -> dict:
    return {"por_estado_monitoramento": dict(Counter(l["calculado"]["monitoramento"] for l in linhas).most_common()),
            "por_estado_escavacao": dict(Counter(l["calculado"]["escavacao"] for l in linhas).most_common()),
            "versao_regra": VERSAO}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--so", nargs="*")
    ap.add_argument("--conferir", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    linhas = [l for l in calcular(raiz) if not a.so or l["id"] in a.so]
    if a.json:
        print(json.dumps({"ambientes": linhas, **contagem(linhas)}, ensure_ascii=False, indent=1))
        return 0
    div = [l for l in linhas if l["registrado"] != l["calculado"]]
    for l in linhas:
        if l["recortes"] or l["calculado"]["monitoramento"] != "não iniciado" or a.so:
            c = l["calculado"]
            print(f"{l['id']}: monitoramento {c['monitoramento']}, escavação {c['escavacao']} "
                  f"({l['porque']['monitoramento']}; {l['porque']['escavacao']})")
    k = contagem(linhas)
    print("por monitoramento: " + ", ".join(f"{x} {n}" for x, n in k["por_estado_monitoramento"].items()))
    print("por escavação: " + ", ".join(f"{x} {n}" for x, n in k["por_estado_escavacao"].items()))
    if a.conferir:
        for l in div:
            print(f"DIVERGE {l['id']}: registrado {l['registrado']['monitoramento']}/{l['registrado']['escavacao']}, "
                  f"calculado {l['calculado']['monitoramento']}/{l['calculado']['escavacao']}")
        print(f"{VERSAO}: {len(linhas)} Ambiente(s) conferido(s), {len(div)} divergente(s)")
        return 1 if div else 0
    print(f"{VERSAO}: {len(linhas)} Ambiente(s); {len(div)} com o registro diferente do calculado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
