#!/usr/bin/env python3
"""Passos determinísticos da habilidade registrar-termo (insumo 148).

Regra abonar-termo-0.1. Dada uma forma, o script faz o que não pede leitura:
  passo 1 — procura o conceito existente: os Termos que já têm a forma
            (designação, variante ou forma de busca, por igualdade exata
            depois de caixa e espaços);
  passo 2 — separa forma de busca de variante pelo que é formal: a forma
            que só difere de uma forma registrada por acento, hífen ou caixa
            é forma de busca (grafia); a que difere em letras é variante
            candidata e pede leitura (o script não decide sentido);
  passo 4 — lista as abonações candidatas: Evidências cujo Trecho está
            "localizado" e traz a forma no texto exato (palavra inteira);
            com ao menos uma, o Termo candidato pode ir a atestado;
  passo 6 — a forma que está em mais de um Termo pede a marca "termo
            ambíguo" (no tipo_variacao da variante ou na nota); o script
            aponta o Termo que não tem a marca.
Os passos 3 (língua, só quando a fonte a dá), 5 (gerar_termo.py) e 7 (LOG)
ficam onde estão. Não grava nada no acervo.

Uso:
  python3 scripts/abonar_termo.py --forma "cajuína" [--json] [--falhar] [--raiz DIR]
Sai 1 com --falhar quando a forma está em mais de um Termo e algum deles
não tem a marca de ambíguo.
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_json  # noqa: E402
from gerar_termo import formas  # noqa: E402

VERSAO = "abonar-termo-0.1"


def _n(s: str) -> str:
    return " ".join(unicodedata.normalize("NFC", s or "").casefold().split())


def _grafia(s: str) -> str:
    """Forma sem acento, hífen e caixa: o que sobra é a palavra."""
    d = unicodedata.normalize("NFKD", _n(s))
    d = "".join(c for c in d if not unicodedata.combining(c))
    return d.replace("-", "").replace(" ", "")


def _ambiguo(t: dict, forma: str) -> bool:
    for v in t.get("variantes", []):
        if _n(v.get("forma", "")) == _n(forma) and "ambígu" in _n(v.get("tipo_variacao", "")):
            return True
    return "ambígu" in _n(t.get("nota", "")) or "ambígu" in _n(t.get("conceito", ""))


def termos(raiz: Path) -> list[dict]:
    return [carregar_json(Path(p)) for p in sorted(glob.glob(str(raiz / "acervo" / "termos" / "TE-*.json")))]


def abonar(raiz: Path, forma: str) -> dict:
    ts = termos(raiz)
    existentes = [t for t in ts if any(_n(f) == _n(forma) for f in formas(t))]
    grafia = []
    for t in ts:
        for f in formas(t):
            if _n(f) != _n(forma) and _grafia(f) == _grafia(forma):
                grafia.append({"termo": t["id"], "forma_registrada": f})
    if existentes:
        passo2 = "já registrada"
    elif grafia:
        passo2 = "forma de busca (só grafia) de " + ", ".join(sorted({g["termo"] for g in grafia}))
    else:
        passo2 = "variante ou designação nova: pede leitura"

    trechos = {}
    for p in glob.glob(str(raiz / "acervo" / "trechos" / "TR-*.json")):
        tr = carregar_json(Path(p))
        if tr.get("estado") == "localizado":
            trechos[tr["id"]] = tr
    pad = re.compile(r"(?<!\w)" + re.escape(_n(forma)) + r"(?!\w)")
    abon = []
    for p in sorted(glob.glob(str(raiz / "acervo" / "evidencias" / "EV-*.json"))):
        ev = carregar_json(Path(p))
        tr = trechos.get(ev.get("trecho"))
        if tr and pad.search(_n(tr.get("texto_exato", ""))):
            abon.append({"evidencia": ev["id"], "trecho": tr["id"], "fonte": tr.get("fonte")})

    sem_marca = []
    if len(existentes) > 1:
        sem_marca = [t["id"] for t in existentes if not _ambiguo(t, forma)]
    return {
        "versao_regra": VERSAO, "forma": forma,
        "passo1": {"termos": [t["id"] for t in existentes],
                   "estado": "existe" if existentes else "sem Termo: candidato"},
        "passo2": {"classe": passo2, "grafias": grafia},
        "passo4": {"abonacoes_candidatas": abon,
                   "fontes": sorted({a["fonte"] for a in abon if a["fonte"]}),
                   "pode_ir_a_atestado": bool(abon)},
        "passo6": {"em_mais_de_um_termo": len(existentes) > 1, "sem_marca_de_ambiguo": sem_marca},
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--forma", required=True)
    ap.add_argument("--raiz", default=str(RAIZ))
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--falhar", action="store_true")
    a = ap.parse_args()
    r = abonar(Path(a.raiz), a.forma)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        p1, p2, p4, p6 = r["passo1"], r["passo2"], r["passo4"], r["passo6"]
        print(f"forma \"{a.forma}\" ({VERSAO})")
        print(f"- passo 1: {p1['estado']}" + (f" ({', '.join(p1['termos'])})" if p1["termos"] else ""))
        print(f"- passo 2: {p2['classe']}")
        if p4["abonacoes_candidatas"]:
            print(f"- passo 4: {len(p4['abonacoes_candidatas'])} abonação(ões) candidata(s) em Trecho localizado"
                  f" ({', '.join(a['evidencia'] for a in p4['abonacoes_candidatas'][:10])}); pode ir a atestado")
        else:
            print("- passo 4: nenhuma abonação candidata em Trecho localizado")
        if p6["em_mais_de_um_termo"]:
            print(f"- passo 6: a forma está em {len(p1['termos'])} Termos; "
                  + (f"sem a marca 'termo ambíguo': {', '.join(p6['sem_marca_de_ambiguo'])}"
                     if p6["sem_marca_de_ambiguo"] else "todos com a marca 'termo ambíguo'"))
        else:
            print("- passo 6: a forma está em no máximo um Termo")
    if a.falhar and r["passo6"]["sem_marca_de_ambiguo"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
