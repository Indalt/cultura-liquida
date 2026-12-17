#!/usr/bin/env python3
"""Confere o gatilho da fase 2: as três condições juntas. Sem IA.

Regra gatilho-fase2-0.1 (valor `gatilho_fase2` de esquemas/valores-provisorios.json):
  1. uma CLB do acervo foi do bruto à ficha: estado editorial "ficha montada" ou "publicada" e o arquivo
     da ficha existe;
  2. as horas reais de 4 semanas couberam em 1 a 3 h: as últimas 4 linhas da tabela de horas do curador
     (valor checklist_operacao), lidas por scripts/medida.py (horas_semanas), todas medidas e nenhuma acima de 3 h;
  3. as decisões do degrau 2 (licença, aviso de privacidade, canal com o titular) estão tomadas:
     cada uma aponta, no registro, para uma decisão de trilhas/decisoes/ VIGENTE e confirmada pelo curador.
Cada condição sai "atende", "não atende" ou "não medida", com o motivo. O gatilho só fica "aberto" com as
três "atende". O script diz o estado e não abre nada.

Uso:
    python3 scripts/gatilho_fase2.py [--raiz <pasta>] [--checklist <md>] [--decisoes <pasta>] [--json] [--falhar]
--raiz troca a pasta de onde se leem o acervo, as decisões, o checklist e (se a pasta tiver) o registro.
Código 0 = leu (com --falhar: o gatilho está aberto); 1 = com --falhar, o gatilho está fechado.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, checklist_operacao  # noqa: E402
import medida  # noqa: E402

VERSAO = "gatilho-fase2-0.1"
DECISOES = Path("trilhas") / "decisoes"
def _h(x: float) -> str:
    return f"{x:g}".replace(".", ",")


ROTULOS = {"1_clb_do_bruto_a_ficha": "uma CLB do bruto à ficha",
           "2_horas_reais_4_semanas": "as horas reais de 4 semanas",
           "3_decisoes_degrau_2": "as decisões do degrau 2"}


def regra(raiz: Path) -> dict:
    p = raiz / "esquemas" / "valores-provisorios.json"
    if not p.is_file():
        p = RAIZ / "esquemas" / "valores-provisorios.json"
    return json.loads(p.read_text(encoding="utf-8"))["valores"]["gatilho_fase2"]["valor"]


def cond_ficha(raiz: Path, r: dict) -> dict:
    pasta = raiz / "acervo" / "clb"
    clbs = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(pasta.glob("*.json"))] if pasta.is_dir() else []
    if not clbs:
        return {"estado": "não atende", "motivo": "nenhuma CLB no acervo"}
    sem_arquivo = []
    for d in clbs:
        if d.get("estado") in r["estados_ficha"] and not d.get("retirado"):
            ficha = d.get("ficha")
            if ficha and (raiz / ficha).is_file():
                return {"estado": "atende", "motivo": f"{d['id']} em {d.get('estado')!r}, ficha em {ficha}"}
            sem_arquivo.append(f"{d['id']} ({ficha})")
    if sem_arquivo:
        return {"estado": "não atende", "motivo": f"CLB sem o arquivo da ficha: {', '.join(sem_arquivo)}"}
    estados = " ou ".join(repr(e) for e in r["estados_ficha"])
    vistos = ", ".join(f"{d['id']} {d.get('estado')!r}" for d in clbs)
    return {"estado": "não atende", "motivo": f"nenhuma CLB em {estados} ({vistos})"}


def cond_horas(checklist: Path, r: dict) -> dict:
    n, teto = r["semanas"], r["teto_horas_semana"]
    if not checklist.is_file():
        return {"estado": "não medida", "motivo": f"sem o checklist {checklist}"}
    hs = medida.horas_semanas(checklist)
    ult = hs[-n:]
    sem = [h["semana"] for h in ult if h["total_h"] is None]
    if len(ult) < n or sem:
        return {"estado": "não medida",
                "motivo": f"{sum(h['total_h'] is not None for h in hs)} semana(s) com horas medidas de {len(hs)} na tabela; "
                          f"faltam {n} seguidas medidas" + (f" (sem horas: {', '.join(sem)})" if sem else "")}
    acima = [f"{h['semana']} ({_h(h['total_h'])} h)" for h in ult if h["total_h"] > teto]
    if acima:
        return {"estado": "não atende", "motivo": f"semana(s) acima de {_h(teto)} h: {', '.join(acima)}"}
    return {"estado": "atende", "motivo": f"as últimas {n} semanas entre {_h(min(h['total_h'] for h in ult))} e "
                                          f"{_h(max(h['total_h'] for h in ult))} h, dentro de {_h(teto)} h"}


def cond_degrau2(decisoes: Path, r: dict) -> dict:
    faltam = []
    for item, did in r["degrau2"].items():
        if not did:
            faltam.append(f"{item}: não tomada")
            continue
        p = decisoes / f"{did}.json"
        if not p.is_file():
            faltam.append(f"{item}: {did} não existe")
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        if d.get("marcador") != "VIGENTE" or d.get("confirmada_pelo_curador") is not True:
            faltam.append(f"{item}: {did} não está VIGENTE e confirmada pelo curador")
    if faltam:
        return {"estado": "não atende", "motivo": "; ".join(faltam)}
    return {"estado": "atende", "motivo": ", ".join(f"{k}: {v}" for k, v in r["degrau2"].items())}


def avaliar(raiz: Path, checklist: Path | None = None, decisoes: Path | None = None) -> dict:
    r = regra(raiz)
    conds = {"1_clb_do_bruto_a_ficha": cond_ficha(raiz, r),
             "2_horas_reais_4_semanas": cond_horas(checklist or checklist_operacao(raiz), r),
             "3_decisoes_degrau_2": cond_degrau2(decisoes or raiz / DECISOES, r)}
    aberto = all(c["estado"] == "atende" for c in conds.values())
    return {"versao_regra": r["versao_regra"], "aberto": aberto, "condicoes": conds}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--checklist", type=Path)
    ap.add_argument("--decisoes", type=Path)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--falhar", action="store_true")
    a = ap.parse_args()
    abs_ = lambda p: p if p is None or p.is_absolute() else RAIZ / p  # noqa: E731
    g = avaliar(abs_(a.raiz), abs_(a.checklist), abs_(a.decisoes))
    if a.json:
        print(json.dumps(g, ensure_ascii=False, indent=1))
    else:
        for i, (k, c) in enumerate(g["condicoes"].items(), 1):
            print(f"- condição {i} ({ROTULOS[k]}): {c['estado']}; {c['motivo']}")
    if not a.json:
        print(f"{VERSAO}: o gatilho da fase 2 está " + ("aberto (as três condições atendem)" if g["aberto"]
                                                    else "fechado (a fase 1 segue)"))
    return 1 if a.falhar and not g["aberto"] else 0


if __name__ == "__main__":
    sys.exit(main())
