#!/usr/bin/env python3
"""Passos determinísticos da habilidade extrair-evidencia (insumo 148).

Regra preparar-extracao-0.1. Antes de o avaliador ler, o script prepara o
que não pede leitura, por Entrada do lote:
  passo 1 (lastro) — a valência "lastro" da escala valencias-0.1 pelo que é
      formal na Entrada: cópia no Wayback ou identificador permanente
      (DOI ou handle) dá 2; link sem isso dá 1, com a observação de que
      "URL estável" também dá 2 e pede leitura; sem link nem identificador,
      0. Os outros dois critérios (trecho localizado e voz) ficam com
      localizar_trecho.py e com a leitura;
  material fechado — as formas de Termos registrados que aparecem no título
      ou no resumo (com o Termo) e, para a CLB pedida, as Proposições que
      já existem, por atributo, para reuso em vez de criar outra igual.
Com --conferir-valencias, compara o lastro do script com o que já está
gravado nas Entradas (vindo da leitura) e lista as diferenças.
Não grava nada.

Uso:
  python3 scripts/preparar_extracao.py --entradas EN-0001 EN-0002 [--clb CL-0001] [--json] [--raiz DIR]
  python3 scripts/preparar_extracao.py --conferir-valencias [--raiz DIR]
Sai 1 se uma Entrada pedida não existe, ou, com --conferir-valencias,
se o script e o gravado divergem sem caso de leitura.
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

VERSAO = "preparar-extracao-0.1"
DOI = re.compile(r"(?:doi\.org/|\bdoi:\s*|\b)10\.\d{4,9}/\S+", re.I)
HANDLE = re.compile(r"(?:/handle/\d+|hdl\.handle\.net/|/handle/[\w.-]+/\d+)", re.I)


def _n(s: str) -> str:
    return " ".join(unicodedata.normalize("NFC", s or "").casefold().split())


def lastro(en: dict) -> dict:
    url = en.get("url_ou_arquivo") or ""
    ident = en.get("identificador") or ""
    if en.get("wayback"):
        return {"lastro": 2, "motivo": "cópia no Wayback", "pede_leitura": False}
    alvo = url + " " + ident
    if DOI.search(alvo):
        return {"lastro": 2, "motivo": "DOI", "pede_leitura": False}
    if HANDLE.search(alvo):
        return {"lastro": 2, "motivo": "handle", "pede_leitura": False}
    if url.startswith(("http://", "https://")):
        return {"lastro": 1, "motivo": "link sem DOI, handle nem Wayback; se for URL estável, vale 2",
                "pede_leitura": True}
    if url or ident:
        return {"lastro": 1, "motivo": "referência sem link permanente", "pede_leitura": True}
    return {"lastro": 0, "motivo": "sem referência que se possa conferir", "pede_leitura": False}


def preparar(raiz: Path, ids: list[str], clb: str | None) -> tuple[list[dict], list[str]]:
    ts = [carregar_json(Path(p)) for p in sorted(glob.glob(str(raiz / "acervo" / "termos" / "TE-*.json")))]
    faltam, out = [], []
    for i in ids:
        p = raiz / "entrada" / f"{i}.json"
        if not p.exists():
            faltam.append(i)
            continue
        en = carregar_json(p)
        texto = _n((en.get("titulo") or "") + " " + (en.get("citacao_resumo") or ""))
        achadas = []
        for t in ts:
            for f in formas(t):
                if re.search(r"(?<!\w)" + re.escape(_n(f)) + r"(?!\w)", texto):
                    achadas.append({"forma": f, "termo": t["id"]})
        out.append({"entrada": i, "estado": en.get("estado"), "lastro": lastro(en), "formas_de_termos": achadas})
    reuso = {}
    if clb:
        for p in sorted(glob.glob(str(raiz / "acervo" / "proposicoes" / "PR-*.json"))):
            pr = carregar_json(Path(p))
            if pr.get("clb") == clb:
                reuso.setdefault(pr.get("atributo") or "sem atributo", []).append(pr["id"])
    if clb:
        out.append({"clb": clb, "proposicoes_por_atributo": reuso})
    return out, faltam


def conferir(raiz: Path) -> tuple[list[dict], int, int]:
    dif, iguais, leitura = [], 0, 0
    for p in sorted(glob.glob(str(raiz / "entrada" / "EN-*.json"))):
        en = carregar_json(Path(p))
        v = en.get("valencias")
        if not isinstance(v, dict) or "lastro" not in v:
            continue
        s = lastro(en)
        if s["lastro"] == v["lastro"]:
            iguais += 1
        elif s["pede_leitura"] and v["lastro"] == 2:
            leitura += 1
        else:
            dif.append({"entrada": en["id"], "gravado": v["lastro"], "script": s["lastro"], "motivo": s["motivo"]})
    return dif, iguais, leitura


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", default=str(RAIZ))
    ap.add_argument("--entradas", nargs="*", default=[])
    ap.add_argument("--clb")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--conferir-valencias", action="store_true")
    a = ap.parse_args()
    raiz = Path(a.raiz)
    if a.conferir_valencias:
        dif, iguais, leitura = conferir(raiz)
        print(f"lastro ({VERSAO}): {iguais} igual(is) ao gravado; {leitura} com link que a leitura deu como estável; "
              f"{len(dif)} diferença(s)")
        for d in dif:
            print(f"- {d['entrada']}: gravado {d['gravado']}, script {d['script']} ({d['motivo']})")
        return 1 if dif else 0
    out, faltam = preparar(raiz, a.entradas, a.clb)
    if a.json:
        print(json.dumps({"versao_regra": VERSAO, "lote": out, "faltam": faltam}, ensure_ascii=False, indent=1))
    else:
        for o in out:
            if "entrada" in o:
                l = o["lastro"]
                fs = ", ".join(f"{x['forma']} ({x['termo']})" for x in o["formas_de_termos"]) or "nenhuma"
                print(f"{o['entrada']}: lastro {l['lastro']} ({l['motivo']}); formas de Termos no título ou resumo: {fs}")
            else:
                print(f"{o['clb']}: Proposições existentes por atributo: "
                      + ("; ".join(f"{k} {len(v)}" for k, v in sorted(o["proposicoes_por_atributo"].items())) or "nenhuma"))
    for i in faltam:
        print(f"Entrada não encontrada: {i}", file=sys.stderr)
    return 1 if faltam else 0


if __name__ == "__main__":
    sys.exit(main())
