#!/usr/bin/env python3
"""Site público estático do acervo, gerado por script, só com a biblioteca
padrão, sem IA e sem nada de fora. Regra site-publico-0.1.

O que pode sair é da política de publicação (--politica; padrão esquemas/politica-publicacao.json, da frente
legal), com exatamente as chaves: versao (texto), status_publicaveis (lista de estados de ficha, no eixo 5:
candidata, admitida, ficha em montagem, ficha montada, publicada), campos_proibidos (nomes de campo que nunca
saem), licenca ({"id": SPDX, "atribuicao": texto}), aviso_legal (texto) e fontes_legais (lista de
{"lei", "artigo", "url"}). Sem o arquivo, ou com chave faltando ou a mais, não se gera nada.

Uma ficha (acervo/fichas/CL-nnnn.md) sai só se:
  - o estado do título ("— estado: <valor>") está em status_publicaveis;
  - passa na checagem das fichas do validar_acervo.py (toda frase factual com a marca da Proposição que
    existe; "o validador reprova toda frase factual de ficha sem marcação de Proposição").
O que não sai de jeito nenhum: os campos de campos_proibidos, em qualquer nível dos dados abertos, da tabela
de Proposições, do grafo e das Evidências, e a linha da ficha rotulada com o nome de um deles
("- **<campo>:** ..."); os comentários internos da ficha (<!-- -->).
O que a política retém, registro a registro (politica_publicacao.pode_publicar): a Proposição e a Evidência
retidas não saem na tabela, no grafo nem nos dados; a linha da ficha que cita Proposição retida não sai; o
código de pessoa (P-nnnn) vira "[pessoa]" em todo texto, menos no crédito da ilustração. A página diz quantos registros ficaram de fora.
O estado da ficha (no título) e o da CLB (acervo/clb) têm de ser o mesmo; se divergem, a ficha não sai.
Em toda página: a licença (id e atribuição), o aviso legal, as fontes legais e a versão da política.
Nenhuma página carrega nada de outro endereço (a política de conteúdo do navegador barra; os links para as
fontes são só links).

O site tem: index.html (as fichas publicadas), termos.html (o glossário: os Termos das fichas publicadas),
uma página por ficha (o texto, a camada Educação quando há e passa na checagem, as ilustrações conferidas, a
tabela das Proposições com âncora para cada uma e o link para o nó do grafo), a vista do grafo 4D de cada
ficha (scripts/vista_grafo.py, com o clique de ida e volta), dados/CL-nnnn.json (dados abertos: a CLB, as
Proposições citadas e as Evidências delas, sem os campos proibidos), ilustracoes/ (as conferidas,
scripts/ilustracoes.py) e estilo.css.

A pasta de saída não se versiona: fora do repositório, ou em site-publico/ (no .gitignore). Pasta que já
existe só é refeita se tem a marca .site-publico deste gerador.

--conferir <pasta> relê um site pronto contra a política, sem confiar no gerador: licença, aviso, fontes
legais e versão em toda página; nenhuma chave proibida nos dados; nenhum recurso de fora; nenhum comentário
interno; nenhum registro retido e nenhum código de pessoa; e cada ficha publicada com estado publicável no acervo (--raiz).

Uso:
  python3 scripts/site_publico.py --saida <pasta> [--politica <arq.json>] [--raiz <pasta>]
  python3 scripts/site_publico.py --conferir <pasta> [--politica <arq.json>] [--raiz <pasta>]
Código 0 = gerado (ou conferido sem problema); 1 = política ausente ou inválida, saída recusada ou problema
na conferência.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _acervo import carregar_acervo, prefixo  # noqa: E402
from _comum import RAIZ, carregar_json, carregar_valores  # noqa: E402
from ilustracoes import publicaveis as ilustracoes_publicaveis  # noqa: E402
from politica_publicacao import retidos as retidos_pela_politica  # noqa: E402
from validar_acervo import checar_educacao, checar_ficha  # noqa: E402
import vista_grafo  # noqa: E402

VERSAO = "site-publico-0.2"
MARCA = ".site-publico"
POLITICA_PADRAO = "esquemas/politica-publicacao.json"
CHAVES = {"versao": str, "status_publicaveis": list, "campos_proibidos": list, "licenca": dict,
          "aviso_legal": str, "fontes_legais": list}
RE_ESTADO = re.compile(r"^#\s+.*?[—-]\s*estado:\s*(.+?)\s*$")
# "autor: P-nnnn" é o crédito de quem fez a ilustração, e fica
RE_PESSOA = re.compile(r"(?<!autor: )(?<![\w-])P-[0-9]{4,}(?![\w-])")
RE_EXTERNO = re.compile(r"""(<(script|img|iframe|link|source|audio|video|embed|object)\b[^>]*\b(src|href|data)\s*=\s*["']?(https?:)?//)"""
                        r"""|@import|url\(\s*["']?(https?:)?//""", re.I)
CSS = """
body{font-family:Georgia,serif;max-width:60em;margin:0 auto;padding:1em;line-height:1.45;color:#222}
nav a{margin-right:1em}
footer{border-top:1px solid #aaa;margin-top:2em;padding-top:.5em;font-size:.9em;color:#444}
table{border-collapse:collapse}td,th{border:1px solid #ccc;padding:.25em .4em;vertical-align:top}
tr:target{background:#fff4c2}
figure{border:1px solid #ccc;padding:.5em;margin:1em 0}figure img{max-width:100%}
.pr{font-size:.85em}
""" + vista_grafo.CSS


class Recusa(Exception):
    pass


def _e(s) -> str:
    return html.escape(str(s if s is not None else ""), quote=True)


# ---------- política ----------

def carregar_politica(caminho: Path) -> dict:
    if not caminho.is_file():
        raise Recusa(f"política de publicação não encontrada: {caminho} (a frente legal a cria em {POLITICA_PADRAO}); "
                     "sem ela não se gera o site")
    try:
        pol = carregar_json(caminho)
    except Exception as e:
        raise Recusa(f"política de publicação ilegível: {caminho} ({e})")
    erros = []
    if not isinstance(pol, dict):
        raise Recusa("política de publicação não é um objeto JSON")
    for k, tipo in CHAVES.items():
        if k not in pol:
            erros.append(f"falta a chave '{k}'")
        elif not isinstance(pol[k], tipo):
            erros.append(f"a chave '{k}' devia ser {tipo.__name__}")
    for k in sorted(set(pol) - set(CHAVES)):
        erros.append(f"chave a mais: '{k}'")
    if not erros:
        if not all(isinstance(x, str) and x for x in pol["status_publicaveis"]):
            erros.append("status_publicaveis: só textos")
        if not all(isinstance(x, str) and x for x in pol["campos_proibidos"]):
            erros.append("campos_proibidos: só nomes de campo")
        if not (isinstance(pol["licenca"].get("id"), str) and pol["licenca"]["id"]
                and isinstance(pol["licenca"].get("atribuicao"), str) and pol["licenca"]["atribuicao"]):
            erros.append("licenca: precisa de 'id' e 'atribuicao'")
        if not pol["aviso_legal"].strip():
            erros.append("aviso_legal vazio")
        for f in pol["fontes_legais"]:
            if not (isinstance(f, dict) and all(isinstance(f.get(c), str) and f.get(c) for c in ("lei", "artigo", "url"))):
                erros.append(f"fontes_legais: cada uma com lei, artigo e url ({f!r})")
            elif not f["url"].startswith("https://"):
                erros.append(f"fontes_legais: url sem https ({f['url']})")
    if erros:
        raise Recusa(f"política de publicação inválida ({caminho}): " + "; ".join(erros))
    return pol


def estados_eixo5() -> list[str]:
    return carregar_valores()["valores"]["eixo5_estado_editorial"]["valor"]["esquema"]["enum"]


# ---------- markdown da ficha ----------

def _inline(s: str, ancoras: set[str]) -> str:
    s = _e(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[([^\]]+)\]\((https://[^)\s]+)\)", r'<a href="\2" rel="noopener">\1</a>', s)
    s = re.sub(r"(?<![\"'>=])(https://[^\s<)\]]+[^\s<)\].,;:])", r'<a href="\1" rel="noopener">\1</a>', s)

    def pr(m: re.Match) -> str:
        i = m.group(0)
        return f'<a class="pr" href="#{i}">{i}</a>' if i in ancoras else i
    return re.sub(r"(?<![\w#-])PR-[0-9]{4,}(?![\w-])", pr, s)


def sem_comentarios(md: str) -> str:
    return re.sub(r"<!--.*?-->", "", md, flags=re.S)


def sem_retidas(md: str, retidos: set[str]) -> tuple[str, int]:
    """O texto sem as linhas que citam Proposição retida, e quantas saíram."""
    linhas = md.splitlines()
    ficam = [x for x in linhas if not retidos & set(re.findall(r"PR-[0-9]{4,}", x))]
    return "\n".join(ficam), len(linhas) - len(ficam)


def _gravar(p: Path, texto: str) -> None:
    p.write_text(RE_PESSOA.sub("[pessoa]", texto), encoding="utf-8")


def md_para_html(md: str, proibidos: set[str], ancoras: set[str], pular_titulo: bool = True) -> str:
    md = sem_comentarios(md)
    linhas = md.splitlines()
    out: list[str] = []
    lista = False
    tabela: list[str] = []

    def fecha_lista():
        nonlocal lista
        if lista:
            out.append("</ul>")
            lista = False

    def fecha_tabela():
        nonlocal tabela
        if tabela:
            cel = [[c.strip() for c in t.strip().strip("|").split("|")] for t in tabela]
            cel = [c for c in cel if not all(re.fullmatch(r":?-{2,}:?", x or "-") for x in c)]
            out.append("<table>" + "".join(
                "<tr>" + "".join(f"<{'th' if n == 0 else 'td'}>{_inline(x, ancoras)}</{'th' if n == 0 else 'td'}>" for x in c) + "</tr>"
                for n, c in enumerate(cel)) + "</table>")
            tabela = []
    primeiro = True
    for linha in linhas:
        s = linha.strip()
        m = re.match(r"^[-*]\s+\*\*([^*]+?):?\*\*:?", s)
        if m and vista_grafo.normalizar(m.group(1).rstrip(":")) in proibidos:
            continue  # linha rotulada com o nome de um campo proibido
        if s.startswith("|"):
            fecha_lista()
            tabela.append(s)
            continue
        fecha_tabela()
        h = re.match(r"^(#{1,6})\s+(.*)$", s)
        if h:
            fecha_lista()
            if primeiro and pular_titulo and len(h.group(1)) == 1:
                primeiro = False
                continue
            primeiro = False
            nivel = min(len(h.group(1)) + 1, 6)
            out.append(f"<h{nivel}>{_inline(h.group(2), ancoras)}</h{nivel}>")
            continue
        if re.match(r"^([-*]|\d+\.)\s+", s):
            if not lista:
                out.append("<ul>")
                lista = True
            out.append(f"<li>{_inline(re.sub(r'^([-*]|\d+\.)\s+', '', s), ancoras)}</li>")
            continue
        fecha_lista()
        if s:
            out.append(f"<p>{_inline(s, ancoras)}</p>")
    fecha_lista()
    fecha_tabela()
    return "\n".join(out)


# ---------- páginas ----------

def rodape(pol: dict) -> str:
    fontes = "".join(f'<li>{_e(f["lei"])}, {_e(f["artigo"])}: <a href="{_e(f["url"])}" rel="noopener">{_e(f["url"])}</a></li>'
                     for f in pol["fontes_legais"])
    return (f'<footer><p><strong>Licença:</strong> {_e(pol["licenca"]["id"])} — {_e(pol["licenca"]["atribuicao"])}</p>'
            f'<p><strong>Aviso legal:</strong> {_e(pol["aviso_legal"])}</p>'
            f'<p><strong>Fontes legais:</strong></p><ul>{fontes}</ul>'
            f'<p>Política de publicação {_e(pol["versao"])} · gerado por scripts/site_publico.py ({VERSAO}) em '
            f'{date.today().isoformat()}.</p></footer>')


def pagina(titulo: str, corpo: str, pol: dict) -> str:
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{vista_grafo.CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_e(titulo)} · Cultura Líquida</title><link rel="stylesheet" href="estilo.css"></head>
<body><nav><a href="index.html">Fichas</a><a href="termos.html">Termos</a></nav>
{corpo}
{rodape(pol)}
</body></html>
"""


def estado_da_ficha(md: str) -> str | None:
    for linha in sem_comentarios(md).splitlines():
        if linha.startswith("# "):
            m = RE_ESTADO.match(linha.strip())
            return m.group(1) if m else None
    return None


def titulo_da_ficha(md: str, clb: str) -> str:
    for linha in sem_comentarios(md).splitlines():
        if linha.startswith("# "):
            return re.sub(r"\s*[—-]\s*estado:.*$", "", linha[2:].strip())
    return clb


def _celula(v) -> str:
    if isinstance(v, dict):
        return _e(v.get("referido") or json.dumps(v, ensure_ascii=False))
    if isinstance(v, list):
        return _e(", ".join(map(str, v)))
    return _e(v) if v is not None else "—"


def tabela_proposicoes(clb: str, prs: list[str], indice: dict, proibidos: set[str], no_de: dict[str, list[str]],
                       tem_grafo: bool) -> str:
    l = ["<table><tr><th>Proposição</th><th>Atributo</th><th>Valor</th><th>Período</th><th>Estado</th>"
         "<th>μ</th><th>λ</th><th>Evidências</th><th>No grafo</th></tr>"]
    for p in prs:
        r = vista_grafo.limpar(indice.get(p) or {}, proibidos)
        nos = " ".join(f'<a href="grafo-{_e(clb)}.html#{_e(n)}">{_e(n)}</a>' for n in no_de.get(p, [])) if tem_grafo else ""
        l.append(f'<tr id="{_e(p)}"><td>{_e(p)}</td><td>{_celula(r.get("atributo"))}</td><td>{_celula(r.get("valor"))}</td>'
                 f'<td>{_celula(r.get("periodo"))}</td><td>{_celula(r.get("estado"))}</td><td>{_celula(r.get("mu"))}</td>'
                 f'<td>{_celula(r.get("lambda"))}</td><td>{_celula(r.get("evidencias"))}</td><td>{nos or "—"}</td></tr>')
    l.append("</table>")
    return "\n".join(l)


def figura(il: dict, proibidos: set[str]) -> str:
    r = vista_grafo.limpar(il, proibidos)
    o, v = r.get("origem", {}), r.get("validacao", {})
    lic = o.get("licenca", {})
    partes = [f'tipo: {o.get("tipo")}', f'autor: {o.get("autor")}']
    if o.get("fonte"):
        partes.append(f'fonte: {o["fonte"]}')
    if o.get("modelo"):
        partes.append(f'modelo: {o["modelo"]}')
    if lic:
        partes.append(f'licença: {lic.get("id")} — {lic.get("atribuicao")}')
    partes.append(f'{v.get("estado")} ({", ".join(v.get("conferida_contra", []))}; por {v.get("conferida_por")}, {v.get("data")})')
    return (f'<figure id="{_e(r["id"])}"><img src="ilustracoes/{_e(r["arquivo"])}" alt="{_e(r.get("legenda"))}">'
            f'<figcaption>{_e(r.get("legenda"))}<br><small>Origem — {_e("; ".join(partes))}. '
            f'{_e(o.get("descricao"))}</small></figcaption></figure>')


# ---------- geração ----------

def preparar_saida(saida: Path) -> None:
    saida = saida.resolve()
    repo = RAIZ.resolve()
    if saida == repo or repo in saida.parents:
        permitida = repo / "site-publico"
        if not (saida == permitida or permitida in saida.parents):
            raise Recusa(f"saída dentro do repositório ({saida}): o site gerado com dados do acervo fica fora do Git; "
                         "use uma pasta fora do repositório ou site-publico/ (no .gitignore)")
    if saida.exists():
        if not saida.is_dir():
            raise Recusa(f"a saída {saida} existe e não é pasta")
        if any(saida.iterdir()):
            if not (saida / MARCA).exists():
                raise Recusa(f"a pasta {saida} já tem arquivos e não é um site deste gerador (sem {MARCA}); nada se apaga")
            shutil.rmtree(saida)
    saida.mkdir(parents=True, exist_ok=True)
    (saida / MARCA).write_text(f"{VERSAO}\n", encoding="utf-8")


def gerar(raiz: Path, pol: dict, saida: Path) -> dict:
    proibidos = {vista_grafo.normalizar(c) for c in pol["campos_proibidos"]}
    publicaveis = set(pol["status_publicaveis"])
    eixo5 = estados_eixo5()
    avisos = [f"status '{s}' da política fora do eixo 5 ({', '.join(eixo5)}): nenhuma ficha o terá"
              for s in sorted(publicaveis - set(eixo5))]
    indice = carregar_acervo(raiz)[0]
    ret = retidos_pela_politica(indice, raiz, pol)
    padrao = carregar_valores()["valores"]["marcacao_frase_proposicao"]["valor"]["padrao"]
    fichas_dir = raiz / "acervo" / "fichas"
    # a Proposição que sai lista só as Evidências que saem
    visivel = {i: {**r, "evidencias": [e for e in r["evidencias"] if e not in ret]} if i.startswith("PR-") and r.get("evidencias") else r
               for i, r in indice.items() if i not in ret}
    saem, fora = [], []
    for arq in sorted(fichas_dir.glob("CL-*.md")) if fichas_dir.exists() else []:
        clb = arq.stem
        md = arq.read_text(encoding="utf-8")
        est = estado_da_ficha(md)
        if est is None:
            fora.append(f"{clb} (sem o estado no título)")
        elif est not in eixo5:
            fora.append(f"{clb} (estado '{est}' fora do eixo 5)")
        elif est not in publicaveis:
            fora.append(f"{clb} (status '{est}' fora de status_publicaveis)")
        elif (est_clb := (indice.get(clb) or {}).get("estado")) not in (None, est):
            fora.append(f"{clb} (o estado da ficha, '{est}', não bate com o da CLB, '{est_clb}')")
        elif (erros := checar_ficha(arq, indice, padrao)):
            fora.append(f"{clb} (não passa na checagem da ficha: {erros[0]}{f' e mais {len(erros) - 1}' if len(erros) > 1 else ''})")
        else:
            saem.append((clb, md))
    ils, ils_fora = ilustracoes_publicaveis(raiz, indice)
    preparar_saida(saida)
    (saida / "estilo.css").write_text(CSS, encoding="utf-8")
    (saida / "dados").mkdir()
    lista_idx, termos = [], {}
    ils_saem = []
    for clb, md in saem:
        clb_rec = indice.get(clb) or {}
        citadas = set(re.findall(r"PR-[0-9]{4,}", sem_comentarios(md)))
        md, linhas_ret = sem_retidas(md, ret)
        prs = sorted({p for p in re.findall(r"PR-[0-9]{4,}", sem_comentarios(md)) if p in indice})
        d = vista_grafo.dados(raiz, clb, proibidos, ret)
        tem_grafo = d is not None
        no_de: dict[str, list[str]] = {}
        if tem_grafo:
            for n in d["nos"]:
                for p in n.get("proposicoes", []):
                    no_de.setdefault(p, []).append(n["id"])
            corpo_g = vista_grafo.corpo(d, f"{clb}.html")
            _gravar(saida / f"grafo-{clb}.html", pagina(f"Grafo 4D da {clb}", corpo_g, pol))
        titulo = titulo_da_ficha(md, clb)
        partes = [f"<h1>{_e(titulo)}</h1>"]
        if tem_grafo:
            prim = sorted(d["nos"], key=lambda n: n["id"])[0]["id"]
            partes.append(f'<p><a href="grafo-{_e(clb)}.html#{_e(prim)}">Ver o grafo 4D desta ficha</a> '
                          f'(cada Proposição na tabela abaixo leva ao seu nó, e cada nó volta aqui).</p>')
        figs = ils.get(clb, [])
        if figs:
            ildir = saida / "ilustracoes"
            ildir.mkdir(exist_ok=True)
            for il in figs:
                shutil.copy2(raiz / "acervo" / "ilustracoes" / il["arquivo"], ildir / il["arquivo"])
                ils_saem.append(il["id"])
            partes.append("<section><h2>Ilustrações técnicas</h2>" + "".join(figura(il, proibidos) for il in figs) + "</section>")
        partes.append(md_para_html(md, proibidos, set(prs)))
        edu = raiz / "acervo" / "fichas" / "educacao" / f"{clb}.md"
        edu_prs: list[str] = []
        if edu.exists():
            if checar_educacao(edu, indice, padrao):
                fora.append(f"camada Educação da {clb} (não passa na checagem; a ficha sai sem ela)")
            else:
                emd = edu.read_text(encoding="utf-8")
                citadas |= set(re.findall(r"PR-[0-9]{4,}", sem_comentarios(emd)))
                emd, n = sem_retidas(emd, ret)
                linhas_ret += n
                edu_prs = sorted({p for p in re.findall(r"PR-[0-9]{4,}", sem_comentarios(emd)) if p in indice})
                partes.append('<section id="educacao"><h2>Camada Educação</h2>'
                              + md_para_html(emd, proibidos, set(prs) | set(edu_prs)) + "</section>")
        todas = sorted(set(prs) | set(edu_prs))
        evs_todas = sorted({ev for p in todas for ev in (indice.get(p) or {}).get("evidencias", [])})
        evs = [ev for ev in evs_todas if ev in indice and ev not in ret]
        fica = {"proposicoes": len(citadas & ret), "evidencias": len(set(evs_todas) & ret), "linhas_da_ficha": linhas_ret}
        nao = (f'<p>Pela política de publicação, não aparecem {fica["proposicoes"]} Proposição(ões), {fica["evidencias"]} '
               f'Evidência(s) e {linhas_ret} linha(s) do texto.</p>') if any(fica.values()) else ""
        partes.append(f'<section id="proposicoes"><h2>Proposições citadas</h2>{nao}'
                      f'<p>Os dados abertos desta ficha: <a href="dados/{_e(clb)}.json">dados/{_e(clb)}.json</a>.</p>'
                      f'{tabela_proposicoes(clb, todas, visivel, proibidos, no_de, tem_grafo)}</section>')
        _gravar(saida / f"{clb}.html", pagina(titulo, "\n".join(partes), pol))
        dados = {"gerado_por": f"scripts/site_publico.py ({VERSAO})", "politica": pol["versao"], "licenca": pol["licenca"],
                 "retidas": fica, "clb": vista_grafo.limpar(clb_rec, proibidos),
                 "proposicoes": [vista_grafo.limpar(visivel[p], proibidos) for p in todas],
                 "evidencias": [vista_grafo.limpar(indice[e], proibidos) for e in evs]}
        _gravar(saida / "dados" / f"{clb}.json", json.dumps(dados, ensure_ascii=False, indent=1) + "\n")
        lista_idx.append(f'<li><a href="{_e(clb)}.html">{_e(titulo)}</a></li>')
        for t in vista_grafo._lista(clb_rec.get("termos")) or vista_grafo._lista(clb_rec.get("termo")):
            termos.setdefault(t, []).append(clb)
    idx = ("<h1>Cultura Líquida: fichas publicadas</h1>"
           + (f"<ul>{''.join(lista_idx)}</ul>" if lista_idx else "<p>Nenhuma ficha publicada por esta política.</p>"))
    (saida / "index.html").write_text(pagina("Fichas", idx, pol), encoding="utf-8")
    lt = []
    for t in sorted(termos):
        r = vista_grafo.limpar(indice.get(t) or {}, proibidos)
        formas = ", ".join(x.get("forma", "") for x in r.get("designacoes", []) if isinstance(x, dict))
        fichas = ", ".join(f'<a href="{_e(c)}.html">{_e(c)}</a>' for c in termos[t])
        lt.append(f'<tr id="{_e(t)}"><td>{_e(formas or t)}</td><td>{_e(t)}</td><td>{_e(r.get("conceito", "—"))}</td><td>{fichas}</td></tr>')
    corpo_t = ("<h1>Termos</h1><table><tr><th>Designação</th><th>Termo</th><th>Conceito</th><th>Ficha</th></tr>"
               + "".join(lt) + "</table>") if lt else "<h1>Termos</h1><p>Nenhum Termo de ficha publicada.</p>"
    (saida / "termos.html").write_text(pagina("Termos", corpo_t, pol), encoding="utf-8")
    ils_fora += [f"{i} (a ficha da {r['clb']} não sai)" for c, rs in ils.items() for r in rs if r["id"] not in ils_saem
                 for i in [r["id"]]]
    return {"publicadas": [c for c, _ in saem], "fora": fora, "ilustracoes": ils_saem, "ilustracoes_fora": ils_fora,
            "avisos": avisos}


# ---------- conferência ----------

def conferir(saida: Path, pol: dict, raiz: Path) -> list[str]:
    erros = []
    proibidos = {vista_grafo.normalizar(c) for c in pol["campos_proibidos"]}
    pags = sorted(saida.rglob("*.html"))
    if not pags:
        return [f"{saida}: nenhuma página"]
    exig = [("a licença", pol["licenca"]["id"]), ("a atribuição da licença", pol["licenca"]["atribuicao"]),
            ("o aviso legal", pol["aviso_legal"]), ("a versão da política", pol["versao"])]
    exig += [(f"a fonte legal {f['lei']}", f["url"]) for f in pol["fontes_legais"]]
    for p in pags:
        t = p.read_text(encoding="utf-8", errors="ignore")
        rel = p.relative_to(saida)
        texto = html.unescape(t)
        for nome, v in exig:
            if v not in texto:
                erros.append(f"{rel}: sem {nome}")
        if "Content-Security-Policy" not in t:
            erros.append(f"{rel}: sem a política de conteúdo que barra recurso de fora")
        if "<!--" in t:
            erros.append(f"{rel}: comentário interno na página")
    for p in sorted(saida.rglob("*")):
        if p.is_file() and p.suffix in (".html", ".css", ".svg", ".json"):
            m = RE_EXTERNO.search(p.read_text(encoding="utf-8", errors="ignore"))
            if m:
                erros.append(f"{p.relative_to(saida)}: carrega recurso de fora ({m.group(0)[:60]})")

    def chaves(o, caminho=""):
        if isinstance(o, dict):
            for k, v in o.items():
                if vista_grafo.normalizar(k) in proibidos:
                    yield f"{caminho}/{k}"
                yield from chaves(v, f"{caminho}/{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o):
                yield from chaves(v, f"{caminho}/{i}")
    ret = retidos_pela_politica(carregar_acervo(raiz)[0], raiz, pol)
    for p in sorted(saida.rglob("*")):
        if p.is_file() and p.suffix in (".html", ".json") and RE_PESSOA.search(p.read_text(encoding="utf-8", errors="ignore")):
            erros.append(f"{p.relative_to(saida)}: código de pessoa no texto")
    for p in pags:  # a âncora de Proposição retida na página
        for i in sorted(set(re.findall(r'id="(PR-[0-9]{4,})"', p.read_text(encoding="utf-8", errors="ignore"))) & ret):
            erros.append(f"{p.relative_to(saida)}: {i} é retida pela política")
    for p in sorted((saida / "dados").glob("*.json")) if (saida / "dados").exists() else []:
        try:
            d = carregar_json(p)
        except Exception as e:
            erros.append(f"{p.relative_to(saida)}: JSON ilegível ({e})")
            continue
        for c in chaves(d):
            erros.append(f"{p.relative_to(saida)}: campo proibido {c}")
        for x in [*d.get("proposicoes", []), *d.get("evidencias", [])]:
            if x.get("id") in ret:
                erros.append(f"{p.relative_to(saida)}: {x['id']} é retida pela política")
    publicaveis = set(pol["status_publicaveis"])
    for p in sorted(saida.glob("CL-*.html")):
        ficha = raiz / "acervo" / "fichas" / f"{p.stem}.md"
        est = estado_da_ficha(ficha.read_text(encoding="utf-8")) if ficha.exists() else None
        if est not in publicaveis:
            erros.append(f"{p.name}: publicada, mas a ficha no acervo está em '{est}', fora de status_publicaveis")
    return erros


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", default=str(RAIZ))
    ap.add_argument("--politica", default=POLITICA_PADRAO)
    ap.add_argument("--saida")
    ap.add_argument("--conferir")
    a = ap.parse_args()
    raiz = Path(a.raiz)
    raiz = raiz if raiz.is_absolute() else RAIZ / raiz
    pol_arq = Path(a.politica)
    pol_arq = pol_arq if pol_arq.is_absolute() else RAIZ / pol_arq
    try:
        pol = carregar_politica(pol_arq)
        if a.conferir:
            erros = conferir(Path(a.conferir), pol, raiz)
            for e in erros:
                print("ERRO", e)
            print(f"{VERSAO}: conferência de {a.conferir}: {len(erros)} problema(s)")
            return 1 if erros else 0
        if not a.saida:
            raise Recusa("diga --saida <pasta> (fora do repositório, ou site-publico/) ou --conferir <pasta>")
        saida = Path(a.saida)
        saida = saida if saida.is_absolute() else RAIZ / saida
        r = gerar(raiz, pol, saida)
    except Recusa as e:
        print(f"RECUSADO: {e}", file=sys.stderr)
        return 1
    for x in r["avisos"]:
        print("AVISO", x)
    print(f"{VERSAO} · política {pol['versao']} · {len(r['publicadas'])} ficha(s) publicada(s): "
          f"{', '.join(r['publicadas']) or 'nenhuma'}")
    for x in r["fora"]:
        print(f"fora: {x}")
    print(f"ilustrações publicadas: {', '.join(r['ilustracoes']) or 'nenhuma'}")
    for x in r["ilustracoes_fora"]:
        print(f"ilustração fora: {x}")
    print(f"gravado em {saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
