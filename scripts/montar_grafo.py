#!/usr/bin/env python3
"""Monta por script os Elementos do grafo e o esqueleto da ficha de uma CLB,
a partir das Proposições e Evidências do acervo, e compara com o que existe
(insumos 141 e 93).

Regra montar-grafo-0.2 (a 0.2 tira do grafo a Proposição marcada "sem termo", que fica listada à
parte; R-SEMTERMO, insumo 97). O que é formal, o script faz:
  Elementos — Y: o Processo registrado (acervo/processos) que lista a
      Proposição; um Elemento por Processo e por W. W: a Compreensão local
      cujas Evidências cruzam as da Proposição; sem cruzamento, Falta.
      X: o Insumo registrado (acervo/insumos-x) que lista a Proposição; sem
      ele, Falta. Z: os períodos que as Proposições do Elemento dizem; os que
      dizem "não dito na fonte" não contam; sem nenhum, Falta.
      Ficam com a leitura: a ordem do gesto (as arestas de sequência), a
      etapa sem Processo registrado e o rótulo do período (o script mostra
      o período como as Proposições o dizem).
  Ficha — esqueleto: cabeçalho (Termos, X, Y, W), Proposições por atributo
      com estado e μ/λ (os de calcular_mu_lambda.py), tensões (estado
      inconsistente ou Evidência divergente) e Faltas do grafo. A redação
      (compreensão local antes da tradução, frases) fica com a leitura.
Com --comparar, diz o que bate e o que não bate com acervo/elementos e com
a ficha em acervo/fichas/<CLB>.md (marcas [PR-nnnn]).
Não grava nada no acervo; --saida grava o esqueleto onde for pedido.

Uso:
  python3 scripts/montar_grafo.py --clb CL-0001 [--comparar] [--json]
      [--ficha] [--saida ARQ] [--raiz DIR]
Sai 1 se a CLB não existe, ou, com --comparar --falhar, se a ficha cita
Proposição que não está no acervo.
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_json  # noqa: E402

VERSAO = "montar-grafo-0.2"
NAO_DITO = "não dito na fonte"


def _todos(raiz: Path, pasta: str, pref: str) -> list[dict]:
    return [carregar_json(Path(p)) for p in sorted(glob.glob(str(raiz / "acervo" / pasta / f"{pref}-*.json")))]


def _lista(v) -> list:
    return v if isinstance(v, list) else []


def montar(raiz: Path, clb: str) -> dict:
    da_clb = [p for p in _todos(raiz, "proposicoes", "PR") if p.get("clb") == clb]
    # a Proposição "sem termo" (R-SEMTERMO, insumo 97) fica visível, mas fora da conta e do grafo da CLB
    prs = {p["id"]: p for p in da_clb if not p.get("sem_termo")}
    sem_termo = sorted(p["id"] for p in da_clb if p.get("sem_termo"))
    pcs = _todos(raiz, "processos", "PC")
    ins = _todos(raiz, "insumos-x", "IN")
    cps = _todos(raiz, "compreensoes-locais", "CP")
    grupos: dict[tuple[str, str], dict] = {}
    sem_processo = []
    for pid, pr in sorted(prs.items()):
        ys = [pc["id"] for pc in pcs if pid in _lista(pc.get("proposicoes"))]
        if not ys:
            sem_processo.append(pid)
            continue
        evs = set(_lista(pr.get("evidencias")))
        ws = [cp["id"] for cp in cps if evs & set(_lista(cp.get("evidencias")))] or ["Falta"]
        xs = [i["id"] for i in ins if pid in _lista(i.get("proposicoes"))]
        per = (pr.get("periodo") or {}).get("referido")
        for y in ys:
            for w in ws:
                g = grupos.setdefault((y, w), {"y": y, "w": w, "x": set(), "z": set(), "proposicoes": []})
                g["x"].update(xs)
                if per and per != NAO_DITO:
                    g["z"].add(per)
                g["proposicoes"].append(pid)
    elementos = []
    for (y, w), g in sorted(grupos.items()):
        elementos.append({"y": y, "w": w, "x": sorted(g["x"]) or ["Falta"],
                          "z": sorted(g["z"]) or ["Falta"], "proposicoes": sorted(g["proposicoes"])})
    return {"versao_regra": VERSAO, "clb": clb, "proposicoes": prs,
            "elementos": elementos, "sem_processo": sem_processo, "sem_termo": sem_termo}


def comparar(raiz: Path, m: dict) -> dict:
    acervo = [e for e in _todos(raiz, "elementos", "EL") if e.get("clb") == m["clb"]]
    chave = lambda y, w: (y, "Falta" if not str(w).startswith("CP-") else w)  # noqa: E731
    ac: dict[tuple, dict] = {}
    for e in acervo:
        for y in _lista(e.get("y")):
            k = chave(y, e.get("w"))
            a = ac.setdefault(k, {"x": set(), "proposicoes": set(), "ids": []})
            a["x"].update(_lista(e.get("x")))
            a["proposicoes"].update(_lista(e.get("proposicoes")))
            a["ids"].append(e["id"])
    sc = {chave(e["y"], e["w"]): e for e in m["elementos"]}
    so_acervo = sorted(set(ac) - set(sc))
    so_script = sorted(set(sc) - set(ac))
    comuns = sorted(set(ac) & set(sc))
    x_igual = [k for k in comuns if ac[k]["x"] == set(x for x in sc[k]["x"] if x != "Falta")]
    pr_contidas = [k for k in comuns if ac[k]["proposicoes"] <= set(sc[k]["proposicoes"])]
    pr_fora = sorted({p for k in comuns for p in ac[k]["proposicoes"] - set(sc[k]["proposicoes"])})
    # ficha
    ficha = raiz / "acervo" / "fichas" / f"{m['clb']}.md"
    marcas = set(re.findall(r"PR-\d{4}", ficha.read_text(encoding="utf-8"))) if ficha.exists() else set()
    todos_pr = {p["id"] for p in _todos(raiz, "proposicoes", "PR")}
    return {
        "elementos_acervo": len(acervo), "grupos_acervo": len(ac), "grupos_script": len(sc),
        "grupos_comuns": len(comuns), "so_acervo": [list(k) for k in so_acervo],
        "so_script": [list(k) for k in so_script],
        "x_igual": len(x_igual), "proposicoes_do_acervo_contidas": len(pr_contidas),
        "proposicoes_do_acervo_fora_do_grupo": pr_fora,
        "ficha": {"existe": ficha.exists(), "marcas": len(marcas),
                  "marcas_da_clb": len(marcas & set(m["proposicoes"])),
                  "marcas_fora_do_acervo": sorted(marcas - todos_pr),
                  "marcas_de_outra_clb": sorted((marcas & todos_pr) - set(m["proposicoes"])),
                  "proposicoes_nao_citadas": len(set(m["proposicoes"]) - marcas)},
    }


def ficha_md(raiz: Path, m: dict) -> str:
    clb = carregar_json(raiz / "acervo" / "clb" / f"{m['clb']}.json")
    termos = []
    for t in _lista(clb.get("termos")) or [clb.get("termo")]:
        p = raiz / "acervo" / "termos" / f"{t}.json"
        if p.exists():
            d = carregar_json(p)
            termos.append(f"{t} ({', '.join(x['forma'] for x in _lista(d.get('designacoes')))})")
    el = m["elementos"]
    l = [f"# {m['clb']} — esqueleto da ficha ({VERSAO})", "",
         "Montado por script das Proposições e Evidências do acervo; a redação fica com a leitura.", "",
         "## Cabeçalho", "",
         f"- Termos: {'; '.join(termos) or 'Falta'}",
         f"- X (insumos): {', '.join(sorted({x for e in el for x in e['x']})) or 'Falta'}",
         f"- Y (processos): {', '.join(sorted({e['y'] for e in el})) or 'Falta'}",
         f"- W (compreensões locais): {', '.join(sorted({e['w'] for e in el})) or 'Falta'}", ""]
    por_atr: dict[str, list] = {}
    for pid, pr in sorted(m["proposicoes"].items()):
        por_atr.setdefault(pr.get("atributo") or "sem atributo", []).append(pr)
    for atr, lst in sorted(por_atr.items()):
        l += [f"## {atr}", ""]
        for pr in lst:
            ml = (f"μ={pr['mu']}, λ={pr['lambda']}" if pr.get("mu") is not None
                  else "μ e λ ainda não calculados (calcular_mu_lambda.py)")
            l.append(f"- [{pr['id']}] {pr.get('valor', '')} — {pr.get('estado', 'sem estado')}"
                     f" ({ml}; período: {(pr.get('periodo') or {}).get('referido', NAO_DITO)})")
        l.append("")
    tens = [pr["id"] for pr in m["proposicoes"].values()
            if pr.get("estado") == "inconsistente" or (pr.get("lambda") or 0) > 0]
    l += ["## Tensões (λ > 0 ou estado inconsistente; ficam lado a lado)", "",
          ", ".join(sorted(tens)) or "nenhuma", "",
          "## Faltas do grafo", ""]
    faltas = [f"{e['y']} com W={e['w']}, X={','.join(e['x'])}, Z={','.join(e['z'])}" for e in el
              if "Falta" in (e["w"], *e["x"], *e["z"])]
    l += [f"- {f}" for f in faltas] or ["nenhuma"]
    l += ["", f"Proposições sem Processo registrado (ficam ditas na nota, não viram Elemento): "
          f"{len(m['sem_processo'])}", ""]
    return "\n".join(l)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--clb", required=True)
    ap.add_argument("--raiz", default=str(RAIZ))
    ap.add_argument("--comparar", action="store_true")
    ap.add_argument("--falhar", action="store_true")
    ap.add_argument("--ficha", action="store_true")
    ap.add_argument("--saida")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    raiz = Path(a.raiz)
    if not (raiz / "acervo" / "clb" / f"{a.clb}.json").exists():
        print(f"CLB não encontrada: {a.clb}", file=sys.stderr)
        return 1
    m = montar(raiz, a.clb)
    if a.ficha:
        texto = ficha_md(raiz, m)
        if a.saida:
            Path(a.saida).write_text(texto, encoding="utf-8")
            print(f"esqueleto gravado em {a.saida}")
        else:
            print(texto, end="")
        return 0
    c = comparar(raiz, m) if a.comparar else None
    if a.json:
        sai = {k: v for k, v in m.items() if k != "proposicoes"}
        sai["comparacao"] = c
        print(json.dumps(sai, ensure_ascii=False, indent=1))
    else:
        print(f"{a.clb} ({VERSAO}): {len(m['proposicoes'])} Proposição(ões); {len(m['elementos'])} Elemento(s) "
              f"por Processo e W; {len(m['sem_processo'])} Proposição(ões) sem Processo registrado")
        if m["sem_termo"]:
            print(f"{len(m['sem_termo'])} Proposição(ões) sem termo, fora da conta da CLB: {', '.join(m['sem_termo'])}")
        for e in m["elementos"]:
            print(f"- Y {e['y']} · W {e['w']} · X {','.join(e['x'])} · Z {'; '.join(e['z'])[:80]} · "
                  f"{len(e['proposicoes'])} Proposição(ões)")
        if c:
            f = c["ficha"]
            print(f"comparação com acervo/elementos: {c['elementos_acervo']} Elemento(s) em {c['grupos_acervo']} par(es) "
                  f"Processo·W; o script dá {c['grupos_script']}; {c['grupos_comuns']} par(es) em comum; "
                  f"só no acervo {len(c['so_acervo'])}; só no script {len(c['so_script'])}; X igual em {c['x_igual']}; "
                  f"Proposições do acervo contidas no grupo do script em {c['proposicoes_do_acervo_contidas']}")
            print(f"comparação com a ficha: {f['marcas']} marca(s) de Proposição; {f['marcas_da_clb']} da CLB; "
                  f"{len(f['marcas_fora_do_acervo'])} fora do acervo; {len(f['marcas_de_outra_clb'])} de outra CLB; "
                  f"{f['proposicoes_nao_citadas']} Proposição(ões) da CLB não citada(s)")
            if f["marcas_fora_do_acervo"]:
                print(f"- marcas fora do acervo: {', '.join(f['marcas_fora_do_acervo'])}")
    if c and a.falhar and c["ficha"]["marcas_fora_do_acervo"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
