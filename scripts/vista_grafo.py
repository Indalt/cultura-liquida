#!/usr/bin/env python3
"""Vista navegável do grafo 4D de uma CLB, em HTML e SVG estáticos,
sem IA, sem script e sem nada de fora: lê o grafo que já existe e não desenha nada à mão.
Regra vista-grafo-0.1.

De onde vêm os dados: grafo/nos.json e grafo/arestas.json (calcular_mu_lambda.py, com μ e λ), os nomes de
X (acervo/insumos-x), Y (acervo/processos) e W (acervo/compreensoes-locais), as Proposições, Evidências e
Trechos do acervo, a marca de tensão das Arestas (acervo/arestas, campo tensao) e as tensões formais de
scripts/tensoes_formais.py (a favor e divergente no mesmo lugar; a mesma afirmação dita de modos opostos).

O que a vista mostra:
  - o desenho: Y (processo) nas colunas, Z (período, como a fonte o diz) nas linhas; cada nó é um
    Elemento, com a cor pela W (captada; Falta, como nó vazio); as arestas com o estado de μ e λ, e as de
    tensão em destaque; cada nó leva à Proposição na ficha, e a ficha leva ao nó (o clique de ida e volta);
  - as tensões lado a lado: as duas partes juntas, cada uma com a sua Evidência e o trecho;
  - a matriz X×Y: a célula sem nenhuma Evidência conferida (eixo 3) de trecho localizado (eixo 2) diz
    "não observada" e não vira Falta nem vácuo (isso só com indício);
  - a linha do tempo Z e a lista por W, que fazem o papel dos filtros por Z e por W numa página estática;
  - a tabela dos nós, com X, Y, Z, W e as Proposições.
A ordem das linhas Z no desenho é só de leitura (pelo primeiro ano ou século que o período diz; o que não
diz ano fica por último); o período aparece sempre como a fonte o diz.

--conferir relê uma vista já gerada e compara os nós e as arestas (e as dimensões de cada nó) com grafo/:
a vista é leitura dos dados, e a que foi mexida à mão reprova.

Uso:
  python3 scripts/vista_grafo.py --clb CL-nnnn --saida <arquivo.html> [--raiz <pasta>] [--ficha-url CL-nnnn.html]
  python3 scripts/vista_grafo.py --clb CL-nnnn --conferir <arquivo.html> [--raiz <pasta>]
Sai 1 se a CLB não existe ou não tem nó no grafo, ou se a conferência acha diferença.
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _acervo import carregar_acervo, prefixo  # noqa: E402
from _comum import RAIZ, carregar_json  # noqa: E402
from tensoes_formais import tensoes_do_acervo  # noqa: E402

VERSAO = "vista-grafo-0.1"
CSP = ("default-src 'none'; img-src 'self'; style-src 'self' 'unsafe-inline'; "
       "base-uri 'none'; form-action 'none'")

CSS = """
.grafo svg{max-width:100%;height:auto;border:1px solid #ccc;background:#fff}
.grafo .no circle{stroke:#222;stroke-width:1}
.grafo .no.captada circle{fill:#3a7d44}
.grafo .no.falta circle{fill:#fff;stroke-dasharray:3 2}
.grafo .no.outra circle{fill:#d9a400}
.grafo .no:target circle{stroke:#c00;stroke-width:3}
.grafo .aresta line{stroke:#888;stroke-width:1.2}
.grafo .aresta.verdadeiro line{stroke:#3a7d44}
.grafo .aresta.paracompleto line{stroke:#bbb;stroke-dasharray:2 3}
.grafo .aresta.tensao line{stroke:#c00;stroke-width:2.4;stroke-dasharray:6 3}
.grafo .lado{display:flex;gap:1em;flex-wrap:wrap}
.grafo .lado>div{flex:1 1 18em;border:1px solid #ccc;padding:.5em}
.grafo .tensao-bloco{border-left:4px solid #c00;padding-left:.6em;margin:1em 0}
.grafo td.nao-observada{color:#777;font-style:italic}
.grafo table{border-collapse:collapse}
.grafo td,.grafo th{border:1px solid #ccc;padding:.25em .4em;vertical-align:top}
.grafo tr:target,.grafo td:target{background:#fff4c2}
"""


def _e(s) -> str:
    return html.escape(str(s if s is not None else ""), quote=True)


def _lista(v) -> list:
    return v if isinstance(v, list) else ([] if v in (None, "") else [v])


def limpar(obj, proibidos: set[str]):
    """Tira, em qualquer nível, as chaves cujo nome está na lista de campos proibidos."""
    if isinstance(obj, dict):
        return {k: limpar(v, proibidos) for k, v in obj.items() if normalizar(k) not in proibidos}
    if isinstance(obj, list):
        return [limpar(x, proibidos) for x in obj]
    return obj


def normalizar(nome: str) -> str:
    import unicodedata
    s = "".join(c for c in unicodedata.normalize("NFD", str(nome)) if unicodedata.category(c) != "Mn")
    return re.sub(r"[\s-]+", "_", s.strip().casefold())


def ordem_z(z: str) -> tuple:
    """Só para a ordem de leitura das linhas: o primeiro ano (ou século em romanos) que o período diz."""
    m = re.search(r"\b(1[5-9]|20)[0-9]{2}\b", z or "")
    if m:
        return (0, int(m.group(0)), z)
    sec = re.search(r"s[ée]culo\s+([XVI]+)", z or "", re.I)
    if sec:
        rom = {"I": 1, "V": 5, "X": 10}
        v = sec.group(1).upper()
        n = sum(rom[c] if i + 1 == len(v) or rom[c] >= rom[v[i + 1]] else -rom[c] for i, c in enumerate(v))
        return (0, (n - 1) * 100 + (90 if re.search(r"final", z, re.I) else 0), z)
    return (1, 0, z or "")


def dados(raiz: Path, clb: str, proibidos: set[str] | None = None, retidos: set[str] | None = None) -> dict | None:
    """Tudo o que a vista usa, já sem os campos proibidos e sem os registros retidos pela política. None se a CLB não existe ou não tem nó."""
    proibidos, retidos = proibidos or set(), retidos or set()
    if not (raiz / "acervo" / "clb" / f"{clb}.json").exists():
        return None
    gn, ga = raiz / "grafo" / "nos.json", raiz / "grafo" / "arestas.json"
    if not gn.exists():
        return None
    nos = [n for n in carregar_json(gn).get("nos", []) if n.get("clb") == clb]
    if retidos:  # o nó sai sem as Proposições retidas; o que só tinha retidas não sai
        nos = [{**n, "proposicoes": [p for p in n.get("proposicoes", []) if p not in retidos]} for n in nos
               if not n.get("proposicoes") or set(n["proposicoes"]) - retidos]
    if not nos:
        return None
    ids = {n["id"] for n in nos}
    arestas = [a for a in (carregar_json(ga).get("arestas", []) if ga.exists() else [])
               if a.get("de") in ids and a.get("para") in ids]
    indice = carregar_acervo(raiz)[0]
    tens_ac = {i for i, r in indice.items() if prefixo(i) == "AR" and r.get("tensao") is True}
    for a in arestas:
        a["_tensao"] = a["id"] in tens_ac or a.get("estado") == "inconsistente"
    prs = {i: r for i, r in indice.items() if prefixo(i) == "PR" and r.get("clb") == clb and i not in retidos}
    tf, _ = tensoes_do_acervo(indice)
    # as tensões entre Proposições desta CLB (a âncora formal da W sem Evidência em comum não é tensão entre
    # duas partes: fica no relatório de tensoes_formais.py)
    tf = [t for t in tf if t.get("proposicao") in prs
          or ("proposicoes" in t and "elemento" not in t and any(p in prs for p in t["proposicoes"]))]
    return {"clb": clb, "indice": indice, "nos": [limpar(n, proibidos) for n in nos],
            "arestas": [limpar(a, proibidos) for a in arestas], "prs": prs, "tensoes": tf, "proibidos": proibidos,
            "retidos": retidos}


def nome(d: dict, i: str) -> str:
    r = d["indice"].get(i) or {}
    r = limpar(r, d["proibidos"])
    n = r.get("nome") or r.get("designacao_local") or ""
    return f"{n} ({i})" if n else i


def evidencia_verificada(d: dict, ev: str) -> bool:
    e = d["indice"].get(ev) or {}
    t = d["indice"].get(e.get("trecho")) or {}
    return e.get("estado") == "conferida" and t.get("estado") == "localizado" and not e.get("retirado")


def no_observado(d: dict, n: dict) -> bool:
    return any(evidencia_verificada(d, ev) for p in n.get("proposicoes", []) for ev in d["indice"].get(p, {}).get("evidencias", []))


def _classe_w(n: dict) -> str:
    w = str(n.get("w") or "")
    if n.get("w_estado") == "captada" and w.startswith("CP-"):
        return "captada"
    return "falta" if not w.startswith("CP-") else "outra"


def svg(d: dict, ficha_url: str | None) -> str:
    nos = d["nos"]
    ys = sorted({y for n in nos for y in _lista(n.get("y"))})
    zs = sorted({str(n.get("z") or "Falta") for n in nos}, key=ordem_z)
    celula: dict[tuple, list] = {}
    for n in nos:
        celula.setdefault((_lista(n.get("y"))[0] if _lista(n.get("y")) else "Falta", str(n.get("z") or "Falta")), []).append(n)
    por_linha = 6
    alt_z = {z: max([((len(v) - 1) // por_linha + 1) for (y, zz), v in celula.items() if zz == z] + [1]) * 22 + 16 for z in zs}
    larg_col, esq, topo = 150, 210, 70
    larg = esq + larg_col * len(ys) + 10
    alt = topo + sum(alt_z.values()) + 10
    pos: dict[str, tuple[int, int]] = {}
    partes = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {larg} {alt}" width="{larg}" height="{alt}" '
              f'role="img" aria-label="Grafo 4D da {_e(d["clb"])}: Y nas colunas, Z nas linhas, cor pela W">']
    for j, y in enumerate(ys):
        x0 = esq + j * larg_col
        partes.append(f'<text x="{x0 + 4}" y="{topo - 40}" font-size="10">{_e(y)}</text>')
        partes.append(f'<text x="{x0 + 4}" y="{topo - 26}" font-size="9">{_e(nome(d, y).replace(f" ({y})", "")[:28])}</text>')
        partes.append(f'<line x1="{x0}" y1="{topo - 20}" x2="{x0}" y2="{alt - 10}" stroke="#eee"/>')
    yacc = topo
    for z in zs:
        partes.append(f'<line x1="0" y1="{yacc}" x2="{larg}" y2="{yacc}" stroke="#eee"/>')
        partes.append(f'<text x="4" y="{yacc + 14}" font-size="9">{_e(z[:40])}</text>')
        for j, y in enumerate(ys):
            for k, n in enumerate(sorted(celula.get((y, z), []), key=lambda n: n["id"])):
                pos[n["id"]] = (esq + j * larg_col + 14 + (k % por_linha) * 22, yacc + 14 + (k // por_linha) * 22)
        yacc += alt_z[z]
    for a in d["arestas"]:
        if a["de"] not in pos or a["para"] not in pos:
            continue
        (x1, y1), (x2, y2) = pos[a["de"]], pos[a["para"]]
        cls = "aresta " + _e(normalizar(a.get("estado") or "sem_estado")) + (" tensao" if a.get("_tensao") else "")
        partes.append(f'<g class="{cls}" id="svg-{_e(a["id"])}" data-de="{_e(a["de"])}" data-para="{_e(a["para"])}">'
                      f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
                      f'<title>{_e(a["id"])} · {_e(a.get("tipo"))} · {_e(a.get("estado"))}'
                      f' (μ={_e(a.get("mu"))}, λ={_e(a.get("lambda"))}){" · tensão" if a.get("_tensao") else ""}</title></g>')
    for n in nos:
        x, y = pos[n["id"]]
        prs = n.get("proposicoes") or []
        alvo = f'{ficha_url}#{prs[0]}' if ficha_url and prs else f'#tab-{n["id"]}'
        dim = (f'X: {", ".join(_lista(n.get("x")))} · Y: {", ".join(_lista(n.get("y")))} · Z: {n.get("z")} · '
               f'W: {n.get("w")} ({n.get("w_estado")})')
        partes.append(f'<g class="no {_classe_w(n)}" id="{_e(n["id"])}" data-x="{_e(",".join(_lista(n.get("x"))))}" '
                      f'data-y="{_e(",".join(_lista(n.get("y"))))}" data-z="{_e(n.get("z"))}" data-w="{_e(n.get("w"))}">'
                      f'<a href="{_e(alvo)}"><circle cx="{x}" cy="{y}" r="8"/>'
                      f'<title>{_e(n["id"])} · {_e(dim)}</title></a></g>')
    partes.append("</svg>")
    return "\n".join(partes)


def _evidencias(d: dict, evs: list[str], ficha_url: str | None) -> str:
    itens = []
    ret = [ev for ev in evs if ev in d.get("retidos", ())]
    for ev in (x for x in evs if x not in ret):
        e = limpar(d["indice"].get(ev) or {}, d["proibidos"])
        t = limpar(d["indice"].get(e.get("trecho")) or {}, d["proibidos"])
        txt = t.get("texto_exato")
        estado = f'{e.get("estado", "sem estado")}; trecho {t.get("estado", "sem estado")}'
        itens.append(f'<li><b>{_e(ev)}</b> ({_e(e.get("sentido"))}; {_e(estado)})'
                     + (f': “{_e(txt)}”' if txt else "")
                     + (f' — {_e(t.get("fonte"))}, {_e(t.get("localizador"))}' if t.get("fonte") else "") + "</li>")
    if ret:
        itens.append(f"<li>{len(ret)} Evidência(s) não aparecem, pela política de publicação</li>")
    return "<ul>" + "".join(itens) + "</ul>" if itens else "<p>sem Evidência</p>"


def _prop(d: dict, p: str, ficha_url: str | None, evs: list[str] | None = None) -> str:
    r = limpar(d["prs"].get(p) or d["indice"].get(p) or {}, d["proibidos"])
    link = f'<a href="{_e(ficha_url)}#{_e(p)}">{_e(p)}</a>' if ficha_url else _e(p)
    return (f'<p>{link}: {_e(r.get("valor", ""))} <small>({_e(r.get("estado"))}; μ={_e(r.get("mu"))}, '
            f'λ={_e(r.get("lambda"))}; período: {_e((r.get("periodo") or {}).get("referido"))})</small></p>'
            + _evidencias(d, evs if evs is not None else r.get("evidencias", []), ficha_url))


def tensoes_html(d: dict, ficha_url: str | None) -> str:
    blocos = []
    for t in d["tensoes"]:
        if t.get("proposicao"):
            p = t["proposicao"]
            blocos.append(f'<div class="tensao-bloco" id="tensao-{_e(p)}"><h3>{_e(p)}: {_e(t["tipo"])}</h3>'
                          f'<p>Contexto: lugar da prática {_e(t["contexto"].get("lugar_pratica"))}; período '
                          f'{_e(t["contexto"].get("periodo"))}. As duas partes ficam, lado a lado, sem veredito.</p>'
                          f'<div class="lado"><div><h4>A favor</h4>{_prop(d, p, ficha_url, t["a_favor"])}</div>'
                          f'<div><h4>Divergente</h4>{_prop(d, p, ficha_url, t["divergente"])}</div></div></div>')
        else:
            a, b = t["proposicoes"][:2]
            blocos.append(f'<div class="tensao-bloco" id="tensao-{_e(a)}-{_e(b)}"><h3>{_e(a)} e {_e(b)}: {_e(t["tipo"])}</h3>'
                          f'<p>Palavras que as opõem: {_e(", ".join(t.get("palavras", [])))}.</p>'
                          f'<div class="lado"><div>{_prop(d, a, ficha_url)}</div><div>{_prop(d, b, ficha_url)}</div></div></div>')
    nos = {n["id"]: n for n in d["nos"]}
    for a in d["arestas"]:
        if not a.get("_tensao"):
            continue
        lados = []
        for el in (a["de"], a["para"]):
            prs_el = nos.get(el, {}).get("proposicoes", [])
            prs = [p for p in a.get("proposicoes", []) if p in prs_el] or prs_el
            lados.append(f'<div><h4><a href="#{_e(el)}">{_e(el)}</a></h4>' + "".join(_prop(d, p, ficha_url) for p in prs) + "</div>")
        blocos.append(f'<div class="tensao-bloco" id="tensao-{_e(a["id"])}"><h3>Aresta {_e(a["id"])}: {_e(a.get("tipo"))}</h3>'
                      f'<p>Estado {_e(a.get("estado"))} (μ={_e(a.get("mu"))}, λ={_e(a.get("lambda"))}); '
                      f'Z: {_e(a.get("z"))}; W: {_e(a.get("w"))}.</p><div class="lado">{"".join(lados)}</div></div>')
    return "\n".join(blocos) or "<p>Nenhuma tensão nesta CLB.</p>"


def matriz_html(d: dict) -> str:
    nos = d["nos"]
    xs = sorted({x for n in nos for x in _lista(n.get("x"))} |
                {i for i, r in d["indice"].items() if prefixo(i) == "IN" and set(r.get("proposicoes", [])) & set(d["prs"])})
    ys = sorted({y for n in nos for y in _lista(n.get("y"))})
    l = ['<table class="matriz"><tr><th>X insumo \\ Y processo</th>' + "".join(f"<th>{_e(nome(d, y))}</th>" for y in ys) + "</tr>"]
    for x in xs:
        cel = []
        for y in ys:
            ns = sorted((n for n in nos if x in _lista(n.get("x")) and y in _lista(n.get("y"))), key=lambda n: n["id"])
            obs = [n for n in ns if no_observado(d, n)]
            sem = [n for n in ns if n not in obs]
            ident = f'xy-{x}-{y}'
            if obs:
                txt = ", ".join(f'<a href="#{_e(n["id"])}">{_e(n["id"])}</a>' for n in obs)
                if sem:
                    txt += f'<br><small>sem Evidência conferida: {", ".join(_e(n["id"]) for n in sem)}</small>'
                cel.append(f'<td id="{_e(ident)}">{txt}</td>')
            else:
                extra = (f'<br><small>Elemento(s) sem Evidência conferida: {", ".join(_e(n["id"]) for n in sem)}</small>'
                         if sem else "")
                cel.append(f'<td class="nao-observada" id="{_e(ident)}">não observada{extra}</td>')
        l.append(f"<tr><th>{_e(nome(d, x))}</th>{''.join(cel)}</tr>")
    l.append("</table>")
    return "\n".join(l)


def tabela_nos(d: dict, ficha_url: str | None) -> str:
    l = ["<table><tr><th>Nó</th><th>X</th><th>Y</th><th>Z</th><th>W</th><th>Proposições</th></tr>"]
    for n in sorted(d["nos"], key=lambda n: n["id"]):
        prs = " ".join(f'<a href="{_e(ficha_url)}#{_e(p)}">{_e(p)}</a>' if ficha_url else _e(p) for p in n.get("proposicoes", []))
        l.append(f'<tr id="tab-{_e(n["id"])}"><td><a href="#{_e(n["id"])}">{_e(n["id"])}</a></td>'
                 f'<td>{_e("; ".join(nome(d, x) for x in _lista(n.get("x"))))}</td>'
                 f'<td>{_e("; ".join(nome(d, y) for y in _lista(n.get("y"))))}</td><td>{_e(n.get("z"))}</td>'
                 f'<td>{_e(nome(d, n.get("w")))} ({_e(n.get("w_estado"))})</td><td>{prs}</td></tr>')
    l.append("</table>")
    return "\n".join(l)


def por_chave(d: dict, chave: str, titulo: str) -> str:
    grupos: dict[str, list] = {}
    for n in d["nos"]:
        grupos.setdefault(str(n.get(chave) or "Falta"), []).append(n["id"])
    ordem = sorted(grupos, key=ordem_z) if chave == "z" else sorted(grupos)
    l = [f"<table><tr><th>{_e(titulo)}</th><th>Nós</th></tr>"]
    for g in ordem:
        rot = nome(d, g) if chave == "w" else g
        l.append(f"<tr><td>{_e(rot)}</td><td>{' '.join(f'<a href=\"#{_e(i)}\">{_e(i)}</a>' for i in sorted(grupos[g]))}</td></tr>")
    l.append("</table>")
    return "\n".join(l)


def corpo(d: dict, ficha_url: str | None) -> str:
    volta = f' <a href="{_e(ficha_url)}">Voltar à ficha da {_e(d["clb"])}</a>.' if ficha_url else ""
    return f"""<div class="grafo">
<h1>Grafo 4D da {_e(d["clb"])}</h1>
<p>Gerado por script dos dados do grafo ({VERSAO}); nada aqui é desenhado à mão. {len(d["nos"])} nós (Elementos de
prática) e {len(d["arestas"])} arestas. Colunas: Y, o processo; linhas: Z, o período como a fonte o diz; cor: W, a
compreensão local (verde, captada; vazio tracejado, Falta). Arestas em vermelho tracejado: tensão. Cada nó leva à
Proposição na ficha.{volta}</p>
{svg(d, ficha_url)}
<h2 id="tensoes">Tensões, lado a lado</h2>
{tensoes_html(d, ficha_url)}
<h2 id="matriz">Matriz X × Y</h2>
<p>A célula sem nenhuma Evidência conferida, de trecho localizado, diz “não observada”: não é Falta nem vácuo,
que só se dizem com indício.</p>
{matriz_html(d)}
<h2 id="linha-z">Linha do tempo (Z)</h2>
{por_chave(d, "z", "Período (Z)")}
<h2 id="por-w">Por compreensão local (W)</h2>
{por_chave(d, "w", "Compreensão local (W)")}
<h2 id="nos">Os nós</h2>
{tabela_nos(d, ficha_url)}
</div>"""


def pagina(d: dict, ficha_url: str | None) -> str:
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Grafo 4D da {_e(d["clb"])}</title><style>{CSS}</style></head>
<body>{corpo(d, ficha_url)}
<footer><p>Vista local, gerada por scripts/vista_grafo.py ({VERSAO}); não é publicação.</p></footer></body></html>
"""


def conferir(d: dict, texto: str) -> list[str]:
    erros = []
    achados = {m.group(1): m.group(2) for m in re.finditer(r'<g class="no[^"]*" id="(EL-[0-9]+)"([^>]*)>', texto)}
    esperados = {n["id"]: n for n in d["nos"]}
    for i in sorted(set(esperados) - set(achados)):
        erros.append(f"nó {i} está em grafo/ e não está na vista")
    for i in sorted(set(achados) - set(esperados)):
        erros.append(f"nó {i} está na vista e não está em grafo/ (para esta CLB)")
    for i in sorted(set(esperados) & set(achados)):
        n, attrs = esperados[i], html.unescape(achados[i])
        for k, v in (("x", ",".join(_lista(n.get("x")))), ("y", ",".join(_lista(n.get("y")))), ("z", n.get("z")), ("w", n.get("w"))):
            if f'data-{k}="{v}"' not in attrs:
                erros.append(f"nó {i}: a dimensão {k.upper()} da vista não é a de grafo/ ({v})")
    ar = set(re.findall(r'<g class="aresta[^"]*" id="svg-(AR-[0-9]+)"', texto))
    esp_ar = {a["id"] for a in d["arestas"]}
    for i in sorted(esp_ar ^ ar):
        erros.append(f"aresta {i} {'falta na vista' if i in esp_ar else 'sobra na vista'}")
    return erros


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--clb", required=True)
    ap.add_argument("--raiz", default=str(RAIZ))
    ap.add_argument("--saida")
    ap.add_argument("--ficha-url")
    ap.add_argument("--conferir")
    a = ap.parse_args()
    raiz = Path(a.raiz)
    raiz = raiz if raiz.is_absolute() else RAIZ / raiz
    d = dados(raiz, a.clb)
    if d is None:
        print(f"CLB não encontrada no acervo ou sem nó em grafo/nos.json: {a.clb}", file=sys.stderr)
        return 1
    if a.conferir:
        erros = conferir(d, Path(a.conferir).read_text(encoding="utf-8"))
        for e in erros:
            print("ERRO", e)
        print(f"{VERSAO}: {'a vista não bate com grafo/' if erros else 'a vista bate com grafo/'} "
              f"({len(d['nos'])} nós, {len(d['arestas'])} arestas)")
        return 1 if erros else 0
    if not a.saida:
        print("diga --saida <arquivo.html> ou --conferir <arquivo.html>", file=sys.stderr)
        return 2
    Path(a.saida).parent.mkdir(parents=True, exist_ok=True)
    Path(a.saida).write_text(pagina(d, a.ficha_url), encoding="utf-8")
    print(f"{VERSAO}: {a.clb}, {len(d['nos'])} nós, {len(d['arestas'])} arestas, {len(d['tensoes'])} tensão(ões) formal(is) "
          f"e {sum(1 for x in d['arestas'] if x.get('_tensao'))} aresta(s) de tensão; gravado em {a.saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
