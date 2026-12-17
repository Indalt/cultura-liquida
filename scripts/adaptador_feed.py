"""Adaptador de feed (l. 430, 431; F-21): a colheita de uma fonte pelo feed que ela publica, em RSS 2.0,
RSS 1.0 ou Atom 1.0 (grupos de discussão com arquivo na web, bibliotecas digitais com página de
últimos acréscimos, blogs e substacks; P75).

O feed não busca por texto: traz os itens que a fonte põe nele, e o filtro das Consultas é local, como na
colheita OAI-PMH (`adaptador_oai.casa`), nos campos título, categorias e texto do item, que ficam só na
memória (o texto não vai ao Git). O título e o texto, sem as marcas de HTML, vão em separado à
pré-triagem por regra (D-045; `pretriagem.py`). Uma colheita serve a todas as Consultas da rodada.

- **O feed é uma janela, não o acervo:** a fonte não informa o total, então o Recorte nunca fica
  "percorrido pela busca" (contrato do Recorte) e a Falta "total desconhecido" fica aberta, uma por
  Recorte. A novidade é o identificador ainda não visto (l. 428): a rotina que repete a colheita só
  cria Entrada para o item novo.
- **Paginação:** só a declarada pela própria fonte, o `link rel="next"` do Atom (RFC 5005); um próximo
  igual à página atual encerra a lista.
- **Endereço conferido antes de tudo:** sem `base` na linha de `ambientes/adaptadores.json`, o recorte
  não pede nada (`falta_na_cfg`); o endereço entra depois de medir o acesso (robots.txt, termos,
  existência do feed) na ficha de acesso do ambiente (§5.2).
- robots.txt, termos de uso e proteção anti-robô passam pelo `Cliente` (`_coleta.py`), como em todo
  pedido: nunca se contornam.

pagina(cliente, cfg, ambiente, cursor) → {total_informado, itens, vistos, proximo, saturada}
casa(texto, formas, descritores, tipo) → a Consulta acha o item? (a mesma regra do OAI-PMH)
"""
from __future__ import annotations

import hashlib
import html
import re
import xml.etree.ElementTree as ET

from adaptador_oai import casa  # noqa: F401 (o mesmo filtro local da colheita)
from deduplicar import chave

PROTOCOLO = "feed"
TIPO = "colheita"  # uma colheita para todas as Consultas
NOME = "feed"
ATOM = "http://www.w3.org/2005/Atom"
RSS1 = "http://purl.org/rss/1.0/"
DC = "http://purl.org/dc/elements/1.1/"
CONTENT = "http://purl.org/rss/1.0/modules/content/"
RE_MARCA = re.compile(r"<[^>]+>")
RE_ANO = re.compile(r"\b(1[5-9]\d\d|20\d\d)\b")


def falta_na_cfg(cfg: dict) -> str | None:
    """O que falta na linha do ambiente para a colheita poder pedir algo; None quando nada falta."""
    if not cfg.get("base"):
        return "endereço do feed ainda não conferido" + (f" ({cfg['a_conferir']})" if cfg.get("a_conferir") else "")
    return None


def _limpo(s: str | None) -> str:
    """O texto sem as marcas de HTML e com as entidades resolvidas (o HTML vem escapado no feed)."""
    t = html.unescape(s or "")
    t = RE_MARCA.sub(" ", t)
    return " ".join(html.unescape(t).split())


def _ano(*datas: str | None) -> str | None:
    anos = [m.group(1) for d in datas if d for m in [RE_ANO.search(d)] if m]
    return min(anos) if anos else None


def _item(ambiente: str, id_fonte: str, url: str, titulo: str, resumo: str, categorias: list[str],
          datas: list[str | None], bruto: ET.Element) -> dict:
    urls = [u for u in (url, id_fonte) if u and u.startswith("http")]
    return {
        "id_fonte": id_fonte,
        "identificador": chave(ambiente, id_fonte, urls),
        "url": url or id_fonte,
        "texto": " ".join([titulo, *categorias, resumo]),
        "titulo": titulo,
        "resumo": resumo,
        "ano": _ano(*datas),
        "hash": hashlib.sha256(ET.tostring(bruto, encoding="unicode").encode("utf-8")).hexdigest(),
    }


def _atom(raiz: ET.Element, ambiente: str) -> tuple[list[dict], int, str | None]:
    a = lambda n: f"{{{ATOM}}}{n}"  # noqa: E731
    itens, vistos = [], 0
    for e in raiz.iter(a("entry")):
        vistos += 1
        links = e.findall(a("link"))
        url = next((l.get("href") for l in links if l.get("rel", "alternate") == "alternate" and l.get("href")), "")
        id_fonte = (e.findtext(a("id")) or url or "").strip()
        if not id_fonte:
            continue
        resumo = _limpo(e.findtext(a("summary")) or e.findtext(a("content")))
        cats = [c.get("term") or c.get("label") or "" for c in e.findall(a("category"))]
        itens.append(_item(ambiente, id_fonte, url, _limpo(e.findtext(a("title"))), resumo, cats,
                           [e.findtext(a("published")), e.findtext(a("updated"))], e))
    prox = next((l.get("href") for l in raiz.findall(a("link")) if l.get("rel") == "next" and l.get("href")), None)
    return itens, vistos, prox


def _rss(raiz: ET.Element, ambiente: str) -> tuple[list[dict], int, str | None]:
    itens, vistos = [], 0
    nos = raiz.findall("./channel/item") or raiz.findall(f"{{{RSS1}}}item")
    rss1 = bool(raiz.findall(f"{{{RSS1}}}item"))
    p = (lambda n: f"{{{RSS1}}}{n}") if rss1 else (lambda n: n)
    for it in nos:
        vistos += 1
        url = (it.findtext(p("link")) or "").strip()
        guid = (it.findtext("guid") or "").strip() if not rss1 else (it.get(f"{{http://www.w3.org/1999/02/22-rdf-syntax-ns#}}about") or "")
        id_fonte = guid or url
        if not id_fonte:
            continue
        resumo = _limpo(it.findtext(f"{{{CONTENT}}}encoded") or it.findtext(p("description")))
        cats = [c.text or "" for c in it.findall("category")] + [c.text or "" for c in it.findall(f"{{{DC}}}subject")]
        itens.append(_item(ambiente, id_fonte, url, _limpo(it.findtext(p("title"))), resumo, cats,
                           [it.findtext("pubDate"), it.findtext(f"{{{DC}}}date")], it))
    return itens, vistos, None


def pagina(cliente, cfg: dict, ambiente: str, cursor) -> dict:
    url = cursor or cfg["base"]
    r = cliente.pedir(url)
    if r.status != 200:
        raise RuntimeError(f"HTTP {r.status} em {url}")
    try:
        raiz = ET.fromstring(r.corpo.encode("utf-8"))
    except ET.ParseError as e:
        raise RuntimeError(f"resposta não é XML de feed em {url}: {e}") from e
    if raiz.tag == f"{{{ATOM}}}feed":
        itens, vistos, prox = _atom(raiz, ambiente)
    elif raiz.tag == "rss" or raiz.tag.endswith("}RDF"):
        itens, vistos, prox = _rss(raiz, ambiente)
    else:
        raise RuntimeError(f"resposta em {url} não é RSS nem Atom (raiz {raiz.tag!r})")
    if prox == url:
        prox = None
    return {"total_informado": None, "itens": itens, "vistos": vistos, "proximo": prox, "saturada": False}
