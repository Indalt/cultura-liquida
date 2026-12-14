"""Exportações da fase 2 (K-122; §7, l. 674; princípio 2, l. 103): o vocabulário dos Termos em SKOS, a
terminologia em TBX e a proveniência das Evidências e Proposições em PROV, mais a ponte com a Wikidata.
Sem IA e sem rede: tudo sai do acervo por script (regra exportar-0.1).

O que sai (em `grafo/exportacoes/`, gerado e conferido; nunca se edita à mão):
  - `termos.skos.ttl`, `termos.skos.rdf`, `termos.skos.jsonld`: o mesmo vocabulário SKOS em Turtle, RDF/XML e
    JSON-LD (forma expandida). Cada Termo ativo é um `skos:Concept`; a primeira designação de cada língua
    (ou de `und`, sem língua dada) vai ao `skos:prefLabel`, as outras designações e as variantes ao
    `skos:altLabel`, as formas de busca (OCR, grafia truncada) ao `skos:hiddenLabel`; as relações a
    `skos:broader`/`narrower`/`related`; as abonações a `dct:source`; o estado numa `skos:editorialNote`;
    o QID aceito pela regra da ponte a `skos:closeMatch`. Língua nunca se infere: sem a da fonte, `und`.
  - `termos.tbx`: TBX-Basic (TBX v3, ISO 30042:2019, estilo dca): um `conceptEntry` por Termo, um `langSec`
    por língua, um `termSec` por designação ou variante, com `administrativeStatus` (a primeira designação
    da língua é `preferredTerm-admn-sts`, as outras `admittedTerm-admn-sts`) e `termType` `variant` nas
    variantes. As formas de busca não são termos e não vão ao TBX.
  - `proveniencia.prov.ttl`, `proveniencia.prov.rdf`, `proveniencia.prov.jsonld`: PROV-O. Fonte, Trecho,
    Evidência e Proposição são `prov:Entity`; o Trecho `prov:wasQuotedFrom` a Fonte; a Evidência
    `prov:wasDerivedFrom` o Trecho; a Proposição `prov:wasInfluencedBy` as Evidências, com o sentido de
    cada uma numa influência qualificada; a Execução (EX-) é `prov:Activity`, ligada ao script ou ao agente
    que gravou (`prov:SoftwareAgent`); a voz da Evidência, quando é pessoa, é `prov:Person` só pelo código
    (P-nnnn). Nenhum texto de fonte, título, nome ou papel escrito sai: só IDs, ligações, datas e links.

A conferência (`conferir`) relê os arquivos e reprova: XML que não abre; as três formas de um mesmo
vocabulário com triplas diferentes; conceito sem `prefLabel`, mais de um `prefLabel` por etiqueta de língua
(SKOS S14), o mesmo rótulo em `prefLabel`, `altLabel` ou `hiddenLabel` (S13), rótulo sem língua, relação
para conceito que não existe, `related` junto de `broader` (S27); no TBX, raiz sem `type="TBX-Basic"` e
`style="dca"`, `conceptEntry` sem `id` ou sem `langSec`, `langSec` sem `xml:lang`, `termSec` sem `term`,
tipo de dado fora da lista do dialeto ou no nível errado, `target` que não é ID nem http(s), e mais de
um termo preferido por língua; no PROV, Evidência sem Trecho, Trecho sem Fonte, Proposição sem Evidência,
ligação para registro que não existe e pessoa com rótulo que não é código; em todos, texto com dado pessoal
(`procurar_dado_pessoal.achar`). Com `--raiz`, confere também se os arquivos batem com o acervo de agora.

Ponte com a Wikidata (`wikidata`): só a regra de aceitar um QID para um Termo, sem busca (a busca é do
pipeline do projeto). Recebe o JSON da entidade (o formato de Special:EntityData) e aceita o QID quando:
o QID tem a forma Q + número; a entidade não é página de desambiguação (classe do valor provisório);
um rótulo ou um nome alternativo da entidade é igual (sem diferença de caixa) a uma designação ou variante
do Termo, na mesma língua quando o Termo a dá. A ligação é sempre `skos:closeMatch` (a Wikidata é
semente de termos candidatos, nunca abonação; nome igual não prova conceito igual) e nunca muda o
estado do Termo. Com `--gravar`, escreve o campo `wikidata` no Termo.

Uso:
    python scripts/exportar.py gerar [--raiz <pasta>] [--saida <pasta>] [--simular]
    python scripts/exportar.py conferir [--pasta <pasta>] [--raiz <pasta>]
    python scripts/exportar.py wikidata --termo <TE.json> --entidade <entidade.json> [--data AAAA-MM-DD] [--gravar]
Código 0 = em ordem; 1 = problema (nada é gravado com problema).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_json, carregar_valores  # noqa: E402
from procurar_dado_pessoal import achar  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

VERSAO = "exportar-0.1"
VALOR = carregar_valores()["valores"]["exportacoes"]["valor"]
BASE = VALOR["base_iri"]
WD = VALOR["wikidata"]["namespace_entidade"]
SAIDA_PADRAO = Path("grafo") / "exportacoes"

NS = {
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dct": "http://purl.org/dc/terms/",
    "prov": "http://www.w3.org/ns/prov#",
}
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"
TBX_NS = "urn:iso:std:iso:30042:ed-2"
TIPO = NS["rdf"] + "type"
LINGUA_DO_PROJETO = "pt-BR"  # o texto escrito pelo próprio projeto (notas); a língua das designações vem da fonte
RE_PESSOA = re.compile(r"^P-[0-9]{4,}$")
RE_QID = re.compile(r"^Q[1-9][0-9]*$")
PREFIXO = "@" + "prefix"  # a diretiva do Turtle (montada assim para a busca de @perfil não a confundir)
RE_LINGUA = re.compile(r"^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$")


def q(curto: str) -> str:
    p, local = curto.split(":", 1)
    return NS[p] + local


def iri_registro(pasta: str, id_: str) -> str:
    return f"{BASE}{pasta}/{id_}.json"


def lit(valor: str, lingua: str | None = None, tipo: str | None = None) -> tuple:
    return ("lit", str(valor), lingua, tipo)


def ref(iri: str) -> tuple:
    return ("iri", iri)


# ----------------------------------------------------------------------------------------- leitura

def ler_pasta(raiz: Path, pasta: str) -> list[dict]:
    p = raiz / "acervo" / pasta
    regs = [carregar_json(a) for a in sorted(p.glob("*.json"))] if p.exists() else []
    return [r for r in regs if not r.get("retirado")]


# ----------------------------------------------------------------------------------------- SKOS

def triplas_skos(raiz: Path) -> list[tuple]:
    esquema = BASE + "acervo/termos/"
    t: list[tuple] = [
        (esquema, TIPO, ref(q("skos:ConceptScheme"))),
        (esquema, q("dct:title"), lit("Termos do Cultura Líquida", LINGUA_DO_PROJETO)),
        (esquema, q("skos:editorialNote"), lit(f"gerado por scripts/exportar.py ({VERSAO}) a partir de acervo/termos/", LINGUA_DO_PROJETO)),
    ]
    termos = ler_pasta(raiz, "termos")
    for te in termos:
        c = iri_registro("acervo/termos", te["id"])
        t += [(c, TIPO, ref(q("skos:Concept"))), (c, q("skos:inScheme"), ref(esquema)),
              (c, q("skos:notation"), lit(te["id"]))]
        vistas: set[str] = set()
        for d in te.get("designacoes", []):
            lg = d.get("lingua") or "und"
            prop = "skos:altLabel" if lg in vistas else "skos:prefLabel"
            vistas.add(lg)
            t.append((c, q(prop), lit(d["forma"], lg)))
        for v in te.get("variantes", []):
            t.append((c, q("skos:altLabel"), lit(v["forma"], v.get("lingua") or "und")))
        for f in te.get("formas_de_busca", []):
            t.append((c, q("skos:hiddenLabel"), lit(f, "und")))
        if te.get("conceito"):
            t.append((c, q("skos:note"), lit(te["conceito"], LINGUA_DO_PROJETO)))
        if te.get("definicao"):
            t.append((c, q("skos:definition"), lit(te["definicao"], LINGUA_DO_PROJETO)))
        estado = te.get("estado", "")
        if te.get("do_legado"):
            estado += " (do legado)"
        t.append((c, q("skos:editorialNote"), lit(f"estado: {estado}", LINGUA_DO_PROJETO)))
        prop_rel = {"mais amplo": "skos:broader", "mais estrito": "skos:narrower", "relacionado": "skos:related"}
        for r in te.get("relacoes", []):
            t.append((c, q(prop_rel[r["tipo"]]), ref(iri_registro("acervo/termos", r["termo"]))))
        for ev in te.get("abonacoes", []):
            t.append((c, q("dct:source"), ref(iri_registro("acervo/evidencias", ev))))
        if (wd := te.get("wikidata")) and RE_QID.match(wd.get("qid", "")):
            t.append((c, q("skos:closeMatch"), ref(WD + wd["qid"])))
        if not any(r["tipo"] == "mais amplo" for r in te.get("relacoes", [])):
            t += [(c, q("skos:topConceptOf"), ref(esquema)), (esquema, q("skos:hasTopConcept"), ref(c))]
    return t


# ----------------------------------------------------------------------------------------- PROV

def agente(criado_por: str) -> tuple[str, str]:
    """(IRI, rótulo) de quem gravou: o script (scripts/x.py) ou o agente do projeto (.claude/agents/<nome>.md)."""
    cp = (criado_por or "").strip()
    if cp.startswith("scripts/"):
        return BASE + cp.split()[0], cp
    nome = re.match(r"[a-z\-]+", cp)
    return (BASE + f".claude/agents/{nome.group(0)}.md" if nome else BASE + "agente-desconhecido"), cp or "não registrado"


def geracao(t: list[tuple], s: str, o: dict, ativ: dict, agentes: dict) -> None:
    o = o or {}
    if o.get("data"):
        t.append((s, q("dct:created"), lit(o["data"], tipo=q("xsd:date"))))
    if ex := o.get("execucao"):
        a = BASE + f"trilhas/logs#{ex}"
        t.append((s, q("prov:wasGeneratedBy"), ref(a)))
        ativ.setdefault(a, (ex, set()))
        if o.get("criado_por"):
            ag, rot = agente(o["criado_por"])
            agentes[ag] = ag[len(BASE):] if ag.startswith(BASE) else rot
            ativ[a][1].add(ag)


def triplas_prov(raiz: Path) -> list[tuple]:
    t: list[tuple] = []
    ativ: dict[str, tuple[str, set]] = {}
    agentes: dict[str, str] = {}
    pessoas: set[str] = set()
    for fo in ler_pasta(raiz, "fontes"):
        s = iri_registro("acervo/fontes", fo["id"])
        t += [(s, TIPO, ref(q("prov:Entity"))), (s, q("rdfs:label"), lit(fo["id"]))]
        if str(fo.get("url", "")).startswith(("http://", "https://")):
            t.append((s, q("rdfs:seeAlso"), ref(fo["url"])))
        if fo.get("entrada"):
            en = iri_registro("entrada", fo["entrada"])
            t += [(s, q("prov:wasDerivedFrom"), ref(en)), (en, TIPO, ref(q("prov:Entity"))),
                  (en, q("rdfs:label"), lit(fo["entrada"]))]
        for d in fo.get("deriva_de", []):
            t.append((s, q("prov:wasDerivedFrom"), ref(iri_registro("acervo/fontes", d))))
        geracao(t, s, fo.get("origem_registro"), ativ, agentes)
    for tr in ler_pasta(raiz, "trechos"):
        s = iri_registro("acervo/trechos", tr["id"])
        t += [(s, TIPO, ref(q("prov:Entity"))), (s, q("rdfs:label"), lit(tr["id"])),
              (s, q("prov:wasQuotedFrom"), ref(iri_registro("acervo/fontes", tr["fonte"])))]
        geracao(t, s, tr.get("origem_registro"), ativ, agentes)
    for ev in ler_pasta(raiz, "evidencias"):
        s = iri_registro("acervo/evidencias", ev["id"])
        t += [(s, TIPO, ref(q("prov:Entity"))), (s, q("rdfs:label"), lit(ev["id"])),
              (s, q("prov:wasDerivedFrom"), ref(iri_registro("acervo/trechos", ev["trecho"])))]
        p = (ev.get("voz") or {}).get("pessoa")
        if p and RE_PESSOA.match(p):
            pessoas.add(p)
            t.append((s, q("prov:wasAttributedTo"), ref(iri_registro("acervo/pessoas", p))))
        geracao(t, s, ev.get("origem_registro"), ativ, agentes)
    sentido = {ev["id"]: ev.get("sentido", "") for ev in ler_pasta(raiz, "evidencias")}
    for pr in ler_pasta(raiz, "proposicoes"):
        s = iri_registro("acervo/proposicoes", pr["id"])
        t += [(s, TIPO, ref(q("prov:Entity"))), (s, q("rdfs:label"), lit(pr["id"]))]
        for e in pr.get("evidencias", []):
            ie = iri_registro("acervo/evidencias", e)
            infl = f"{s}#influencia-{e}"
            t += [(s, q("prov:wasInfluencedBy"), ref(ie)), (s, q("prov:qualifiedInfluence"), ref(infl)),
                  (infl, TIPO, ref(q("prov:Influence"))), (infl, q("prov:influencer"), ref(ie)),
                  (infl, q("rdfs:comment"), lit(f"sentido da Evidência: {sentido.get(e) or 'não registrado'}", LINGUA_DO_PROJETO))]
        geracao(t, s, pr.get("origem_registro"), ativ, agentes)
    for p in sorted(pessoas):
        s = iri_registro("acervo/pessoas", p)
        t += [(s, TIPO, ref(q("prov:Person"))), (s, q("rdfs:label"), lit(p))]
    for a, (ex, ags) in sorted(ativ.items()):
        t += [(a, TIPO, ref(q("prov:Activity"))), (a, q("rdfs:label"), lit(ex))]
        t += [(a, q("prov:wasAssociatedWith"), ref(g)) for g in sorted(ags)]
    for g, rot in sorted(agentes.items()):
        t += [(g, TIPO, ref(q("prov:SoftwareAgent"))), (g, q("rdfs:label"), lit(rot))]
    return t


# ----------------------------------------------------------------------------------------- escrita RDF

def _curto(iri: str) -> str | None:
    for p, n in NS.items():
        if iri.startswith(n) and re.fullmatch(r"[A-Za-z][A-Za-z0-9_\-]*", iri[len(n):]):
            return f"{p}:{iri[len(n):]}"
    return None


def _esc_ttl(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t")


def _obj_ttl(o: tuple) -> str:
    if o[0] == "iri":
        return _curto(o[1]) or f"<{o[1]}>"
    s = f'"{_esc_ttl(o[1])}"'
    if o[2]:
        return f"{s}@{o[2]}"
    if o[3]:
        return f"{s}^^{_curto(o[3]) or '<' + o[3] + '>'}"
    return s


def _por_sujeito(triplas: list[tuple]) -> dict[str, list[tuple]]:
    saida: dict[str, list[tuple]] = {}
    for s, p, o in triplas:
        lst = saida.setdefault(s, [])
        if (p, o) not in lst:
            lst.append((p, o))
    return saida


def turtle(triplas: list[tuple]) -> str:
    linhas = [f"{PREFIXO} {p}: <{n}> ." for p, n in NS.items()] + [""]
    for s, po in _por_sujeito(triplas).items():
        linhas.append(f"<{s}>")
        for i, (p, o) in enumerate(po):
            pred = "a" if p == TIPO else (_curto(p) or f"<{p}>")
            linhas.append(f"    {pred} {_obj_ttl(o)} {'.' if i == len(po) - 1 else ';'}")
        linhas.append("")
    return "\n".join(linhas)


def rdfxml(triplas: list[tuple]) -> str:
    cab = " ".join(f'xmlns:{p}="{n}"' for p, n in NS.items())
    linhas = ['<?xml version="1.0" encoding="UTF-8"?>', f"<rdf:RDF {cab}>"]
    for s, po in _por_sujeito(triplas).items():
        linhas.append(f"  <rdf:Description rdf:about={quoteattr(s)}>")
        for p, o in po:
            tag = _curto(p)
            if o[0] == "iri":
                linhas.append(f"    <{tag} rdf:resource={quoteattr(o[1])}/>")
            elif o[2]:
                linhas.append(f'    <{tag} xml:lang="{o[2]}">{escape(o[1])}</{tag}>')
            elif o[3]:
                linhas.append(f"    <{tag} rdf:datatype={quoteattr(o[3])}>{escape(o[1])}</{tag}>")
            else:
                linhas.append(f"    <{tag}>{escape(o[1])}</{tag}>")
        linhas.append("  </rdf:Description>")
    linhas.append("</rdf:RDF>")
    return "\n".join(linhas) + "\n"


def jsonld(triplas: list[tuple]) -> str:
    nos = []
    for s, po in _por_sujeito(triplas).items():
        no: dict = {"@id": s}
        for p, o in po:
            if p == TIPO:
                no.setdefault("@type", []).append(o[1])
                continue
            v = {"@id": o[1]} if o[0] == "iri" else {"@value": o[1]}
            if o[0] == "lit" and o[2]:
                v["@language"] = o[2]
            elif o[0] == "lit" and o[3]:
                v["@type"] = o[3]
            no.setdefault(p, []).append(v)
        nos.append(no)
    return json.dumps(nos, ensure_ascii=False, indent=1) + "\n"


# ----------------------------------------------------------------------------------------- leitura RDF

RE_OBJ = re.compile(r'^(?:<([^>]*)>|([a-z]+):([A-Za-z][A-Za-z0-9_\-]*)|"((?:[^"\\]|\\.)*)"(?:@([A-Za-z0-9\-]+)|\^\^(?:<([^>]*)>|([a-z]+):([A-Za-z0-9_\-]+)))?)$')


def _des_ttl(s: str) -> str:
    return re.sub(r"\\(.)", lambda m: {"n": "\n", "r": "\r", "t": "\t"}.get(m.group(1), m.group(1)), s)


def ler_turtle(texto: str) -> set[tuple]:
    """Lê o Turtle na forma que este script escreve (um sujeito por bloco, pares 'pred obj ;' e '.')."""
    pref, triplas, sujeito = {}, set(), None
    for n, linha in enumerate(texto.splitlines(), 1):
        if not linha.strip():
            continue
        if m := re.match(r"^" + PREFIXO + r" ([a-z]+): <([^>]+)> \.$", linha):
            pref[m.group(1)] = m.group(2)
            continue
        if m := re.match(r"^<([^>]+)>$", linha):
            if sujeito:
                raise ValueError(f"linha {n}: sujeito novo sem fechar o anterior com '.'")
            sujeito = m.group(1)
            continue
        m = re.match(r"^    (a|[a-z]+:[A-Za-z][A-Za-z0-9_\-]*) (.+) ([;.])$", linha)
        if not m or not sujeito:
            raise ValueError(f"linha {n}: fora da forma esperada: {linha[:80]}")
        pr = TIPO if m.group(1) == "a" else pref[m.group(1).split(":")[0]] + m.group(1).split(":", 1)[1]
        mo = RE_OBJ.match(m.group(2))
        if not mo:
            raise ValueError(f"linha {n}: objeto ilegível: {m.group(2)[:80]}")
        if mo.group(1) is not None:
            o = ("iri", mo.group(1))
        elif mo.group(2):
            o = ("iri", pref[mo.group(2)] + mo.group(3))
        else:
            dt = mo.group(6) or (pref[mo.group(7)] + mo.group(8) if mo.group(7) else None)
            o = ("lit", _des_ttl(mo.group(4)), mo.group(5), dt)
        triplas.add((sujeito, pr, o))
        if m.group(3) == ".":
            sujeito = None
    if sujeito:
        raise ValueError("o último sujeito não fecha com '.'")
    return triplas


def ler_rdfxml(texto: str) -> set[tuple]:
    raiz = ET.fromstring(texto.encode("utf-8"))
    rdf = "{" + NS["rdf"] + "}"
    if raiz.tag != rdf + "RDF":
        raise ValueError("a raiz não é rdf:RDF")
    triplas = set()
    for d in raiz:
        s = d.get(rdf + "about")
        if d.tag != rdf + "Description" or not s:
            raise ValueError("elemento fora de rdf:Description com rdf:about")
        for e in d:
            p = e.tag[1:].replace("}", "")
            if res := e.get(rdf + "resource"):
                triplas.add((s, p, ("iri", res)))
            else:
                triplas.add((s, p, ("lit", e.text or "", e.get(XML_LANG), e.get(rdf + "datatype"))))
    return triplas


def ler_jsonld(texto: str) -> set[tuple]:
    triplas = set()
    for no in json.loads(texto):
        s = no["@id"]
        for k, vs in no.items():
            if k == "@id":
                continue
            if k == "@type":
                triplas |= {(s, TIPO, ("iri", x)) for x in vs}
                continue
            for v in vs:
                triplas.add((s, k, ("iri", v["@id"]) if "@id" in v else ("lit", v["@value"], v.get("@language"), v.get("@type"))))
    return triplas


# ----------------------------------------------------------------------------------------- TBX

def tbx(raiz: Path) -> str:
    L = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<?xml-model href="https://raw.githubusercontent.com/LTAC-Global/TBX_Core_RNG/master/TBXcoreStructV03.rng" '
         'type="application/xml" schematypens="http://relaxng.org/ns/structure/1.0"?>',
         '<?xml-model href="https://raw.githubusercontent.com/LTAC-Global/TBX-Basic_dialect/master/DCA/TBX-Basic_DCA.sch" '
         'type="application/xml" schematypens="http://purl.oclc.org/dsdl/schematron"?>',
         f'<tbx type="TBX-Basic" style="dca" xml:lang="{LINGUA_DO_PROJETO}" xmlns="{TBX_NS}">',
         "  <tbxHeader>", "    <fileDesc>", "      <sourceDesc>",
         f"        <p>Termos do Cultura Líquida, gerados por scripts/exportar.py ({VERSAO}) a partir de acervo/termos/. "
         "Sem a língua dada pela fonte, a seção de língua é 'und'. As formas de busca não são termos e não entram.</p>",
         "      </sourceDesc>", "    </fileDesc>", "  </tbxHeader>", "  <text>", "    <body>"]
    for te in ler_pasta(raiz, "termos"):
        L.append(f'      <conceptEntry id="{te["id"]}">')
        if te.get("definicao"):
            L.append(f'        <descrip type="definition">{escape(te["definicao"])}</descrip>')
        if te.get("conceito"):
            L.append(f"        <note>{escape(te['conceito'])}</note>")
        estado = te.get("estado", "") + (" (do legado)" if te.get("do_legado") else "")
        L.append(f"        <note>estado: {escape(estado)}</note>")
        for ev in te.get("abonacoes", []):
            L.append(f'        <admin type="source">{ev}</admin>')
        for r in te.get("relacoes", []):
            L.append(f'        <ref type="crossReference" target="{r["termo"]}">{escape(r["tipo"])}</ref>')
        L.append(f'        <xref type="externalCrossReference" target={quoteattr(iri_registro("acervo/termos", te["id"]))}>registro no acervo</xref>')
        if (wd := te.get("wikidata")) and RE_QID.match(wd.get("qid", "")):
            L.append(f'        <xref type="externalCrossReference" target="{WD}{wd["qid"]}">Wikidata (correspondência próxima)</xref>')
        o = te.get("origem_registro") or {}
        if o.get("data"):
            L += ["        <transacGrp>", '          <transac type="transactionType">origination</transac>',
                  f"          <date>{o['data']}</date>",
                  f'          <transacNote type="responsibility">{escape(o.get("criado_por", ""))}</transacNote>',
                  "        </transacGrp>"]
        secoes: dict[str, list[tuple[str, str, dict]]] = {}
        for d in te.get("designacoes", []):
            lg = d.get("lingua") or "und"
            st = "admittedTerm-admn-sts" if lg in secoes else "preferredTerm-admn-sts"
            secoes.setdefault(lg, []).append((d["forma"], st, {}))
        for v in te.get("variantes", []):
            secoes.setdefault(v.get("lingua") or "und", []).append((v["forma"], "admittedTerm-admn-sts", v))
        for lg, termos in secoes.items():
            L.append(f'        <langSec xml:lang="{lg}">')
            for forma, st, v in termos:
                L += ["          <termSec>", f"            <term>{escape(forma)}</term>",
                      f'            <termNote type="administrativeStatus">{st}</termNote>']
                if v:
                    L.append('            <termNote type="termType">variant</termNote>')
                    L.append(f"            <note>variação: {escape(v.get('tipo_variacao', ''))}</note>")
                    for ev in v.get("abonacoes", []):
                        L.append(f'            <admin type="source">{ev}</admin>')
                L.append("          </termSec>")
            L.append("        </langSec>")
        L.append("      </conceptEntry>")
    L += ["    </body>", "  </text>", "</tbx>"]
    return "\n".join(L) + "\n"


# ----------------------------------------------------------------------------------------- conferência

def literais(triplas) -> list[str]:
    return [o[1] for _, _, o in triplas if o[0] == "lit"]


def conferir_skos(tr: set[tuple]) -> list[str]:
    erros = []
    conceitos = {s for s, p, o in tr if p == TIPO and o == ("iri", q("skos:Concept"))}
    if not conceitos:
        erros.append("SKOS: nenhum skos:Concept")
    rotulos = {"skos:prefLabel": q("skos:prefLabel"), "skos:altLabel": q("skos:altLabel"), "skos:hiddenLabel": q("skos:hiddenLabel")}
    for c in sorted(conceitos):
        nome = c.rsplit("/", 1)[-1]
        pref = [o for s, p, o in tr if s == c and p == rotulos["skos:prefLabel"]]
        if not pref:
            erros.append(f"SKOS: {nome} sem skos:prefLabel")
        lgs = [o[2] for o in pref]
        for lg in {x for x in lgs if lgs.count(x) > 1}:
            erros.append(f"SKOS (S14): {nome} com mais de um skos:prefLabel na língua {lg}")
        por_rotulo: dict[tuple, list[str]] = {}
        for k, iri in rotulos.items():
            for s, p, o in tr:
                if s == c and p == iri:
                    if not o[2] or not RE_LINGUA.match(o[2]):
                        erros.append(f"SKOS: {nome} com {k} sem etiqueta de língua válida: {o[1]!r}")
                    por_rotulo.setdefault((o[1], o[2]), []).append(k)
        for (forma, lg), ks in por_rotulo.items():
            if len(set(ks)) > 1:
                erros.append(f"SKOS (S13): {nome}: {forma!r}@{lg} em {' e '.join(sorted(set(ks)))}")
        alvos = {}
        for rel in ("skos:broader", "skos:narrower", "skos:related"):
            alvos[rel] = {o[1] for s, p, o in tr if s == c and p == q(rel)}
            for a in alvos[rel] - conceitos:
                erros.append(f"SKOS: {nome} com {rel} para conceito que não existe: {a.rsplit('/', 1)[-1]}")
        if alvos["skos:related"] & alvos["skos:broader"]:
            erros.append(f"SKOS (S27): {nome} com skos:related e skos:broader para o mesmo conceito")
    return erros


def conferir_prov(tr: set[tuple]) -> list[str]:
    erros = []
    tipos = {}
    for s, p, o in tr:
        if p == TIPO:
            tipos.setdefault(s, set()).add(o[1])
    rot = {s: o[1] for s, p, o in tr if p == q("rdfs:label")}

    def ligados(s, pred):
        return {o[1] for x, p, o in tr if x == s and p == q(pred)}

    for s, ts in tipos.items():
        nome = rot.get(s, s)
        if q("prov:Person") in ts and not RE_PESSOA.match(rot.get(s, "")):
            erros.append(f"PROV: pessoa com rótulo que não é código (P-nnnn): {s}")
        if "/acervo/evidencias/" in s:
            alvo = ligados(s, "prov:wasDerivedFrom")
            if not alvo or not all(q("prov:Entity") in tipos.get(a, set()) for a in alvo):
                erros.append(f"PROV: Evidência {nome} sem Trecho existente (prov:wasDerivedFrom)")
        if "/acervo/trechos/" in s:
            alvo = ligados(s, "prov:wasQuotedFrom")
            if not alvo or not all(q("prov:Entity") in tipos.get(a, set()) for a in alvo):
                erros.append(f"PROV: Trecho {nome} sem Fonte existente (prov:wasQuotedFrom)")
        if "/acervo/proposicoes/" in s and "#" not in s:
            alvo = ligados(s, "prov:wasInfluencedBy")
            if not alvo or not all(q("prov:Entity") in tipos.get(a, set()) for a in alvo):
                erros.append(f"PROV: Proposição {nome} sem Evidência existente (prov:wasInfluencedBy)")
    for s, p, o in tr:
        if p in (q("prov:wasGeneratedBy"), q("prov:wasAssociatedWith"), q("prov:wasAttributedTo")) and o[1] not in tipos:
            erros.append(f"PROV: {rot.get(s, s)} aponta para o que não foi declarado: {o[1]}")
    return erros


def conferir_tbx(texto: str) -> list[str]:
    try:
        raiz = ET.fromstring(texto.encode("utf-8"))
    except ET.ParseError as e:
        return [f"TBX: XML que não abre: {e}"]
    t = "{" + TBX_NS + "}"
    erros = []
    if raiz.tag != t + "tbx" or raiz.get("type") != "TBX-Basic" or raiz.get("style") != "dca":
        erros.append('TBX: a raiz não é <tbx type="TBX-Basic" style="dca"> no espaço urn:iso:std:iso:30042:ed-2')
    permitidos = {"admin": {"customerSubset", "projectSubset", "source"}, "descrip": {"subjectField", "context", "definition"},
                  "ref": {"crossReference"}, "termNote": {"administrativeStatus", "partOfSpeech", "geographicalUsage",
                                                          "grammaticalGender", "termLocation", "termType"},
                  "transac": {"transactionType"}, "transacNote": {"responsibility"}, "xref": {"externalCrossReference", "xGraphic"}}
    niveis = {"definition": {"conceptEntry", "langSec"}, "crossReference": {"conceptEntry", "termSec"},
              "externalCrossReference": {"conceptEntry", "langSec", "termSec"}, "source": {"conceptEntry", "langSec", "termSec"},
              "context": {"termSec"}, "subjectField": {"conceptEntry"}}
    picklists = {"administrativeStatus": {"admittedTerm-admn-sts", "deprecatedTerm-admn-sts", "supersededTerm-admn-sts", "preferredTerm-admn-sts"},
                 "termType": {"fullForm", "acronym", "abbreviation", "shortForm", "variant", "phrase"}}
    ids = {e.get("id") for e in raiz.iter() if e.get("id")}
    pai = {f: p for p in raiz.iter() for f in p}
    for e in raiz.iter():
        nome = e.tag.replace(t, "")
        if not e.tag.startswith(t):
            erros.append(f"TBX: elemento fora do espaço do TBX (estilo dca): {e.tag}")
        if nome in permitidos:
            tp = e.get("type", "")
            if tp not in permitidos[nome]:
                erros.append(f"TBX: <{nome} type={tp!r}> fora do dialeto TBX-Basic")
            nivel = pai[e].tag.replace(t, "")
            if nivel.endswith("Grp") and nivel != "transacGrp":
                nivel = pai[pai[e]].tag.replace(t, "")
            if tp in niveis and nivel not in niveis[tp]:
                erros.append(f"TBX: {tp} no nível {nivel}, e o dialeto só o admite em {', '.join(sorted(niveis[tp]))}")
            if nome == "termNote" and nivel != "termSec":
                erros.append("TBX: termNote fora do termSec")
            if tp in picklists and (e.text or "").strip() not in picklists[tp]:
                erros.append(f"TBX: {tp} com valor fora da lista: {(e.text or '').strip()!r}")
        if (tg := e.get("target")) is not None and not (re.match(r"https?://.+", tg) or tg in ids):
            erros.append(f"TBX: target que não é ID do arquivo nem endereço http(s): {tg!r}")
    entradas = list(raiz.iter(t + "conceptEntry"))
    if not entradas:
        erros.append("TBX: nenhum conceptEntry")
    for ce in entradas:
        cid = ce.get("id") or "?"
        if not ce.get("id"):
            erros.append("TBX: conceptEntry sem id")
        secs = ce.findall(t + "langSec")
        if not secs:
            erros.append(f"TBX: {cid} sem langSec")
        for ls in secs:
            lg = ls.get(XML_LANG)
            if not lg or not RE_LINGUA.match(lg):
                erros.append(f"TBX: {cid} com langSec sem xml:lang válido")
            tss = ls.findall(t + "termSec")
            if not tss:
                erros.append(f"TBX: {cid}/{lg} sem termSec")
            pref = 0
            for ts in tss:
                termo = ts.find(t + "term")
                if termo is None or not (termo.text or "").strip():
                    erros.append(f"TBX: {cid}/{lg} com termSec sem term")
                pref += sum(1 for n in ts.findall(t + "termNote")
                            if n.get("type") == "administrativeStatus" and (n.text or "").strip() == "preferredTerm-admn-sts")
            if pref > 1:
                erros.append(f"TBX: {cid}/{lg} com mais de um termo preferido")
    return erros


def dado_pessoal(textos: list[str], onde: str) -> list[str]:
    erros = []
    for x in textos:
        for _, tipo, trecho in achar(x):
            erros.append(f"{onde}: dado pessoal ({tipo}) num texto exportado")
    return erros


ARQUIVOS = {"skos": ["termos.skos.ttl", "termos.skos.rdf", "termos.skos.jsonld"],
            "prov": ["proveniencia.prov.ttl", "proveniencia.prov.rdf", "proveniencia.prov.jsonld"],
            "tbx": ["termos.tbx"]}


def gerar_tudo(raiz: Path) -> dict[str, str]:
    sk, pv = triplas_skos(raiz), triplas_prov(raiz)
    saida = {}
    for nome, tr in (("skos", sk), ("prov", pv)):
        ttl, rdf, jl = ARQUIVOS[nome]
        saida[ttl], saida[rdf], saida[jl] = turtle(tr), rdfxml(tr), jsonld(tr)
    saida["termos.tbx"] = tbx(raiz)
    return saida


def conferir_textos(textos: dict[str, str]) -> list[str]:
    erros = []
    for nome, conferidor in (("skos", conferir_skos), ("prov", conferir_prov)):
        conjuntos = {}
        for arq, leitor in zip(ARQUIVOS[nome], (ler_turtle, ler_rdfxml, ler_jsonld)):
            if arq not in textos:
                erros.append(f"{arq}: ausente")
                continue
            try:
                conjuntos[arq] = leitor(textos[arq])
            except (ValueError, KeyError, ET.ParseError, json.JSONDecodeError) as e:
                erros.append(f"{arq}: não abre: {e}")
        if len(conjuntos) == 3:
            base = conjuntos[ARQUIVOS[nome][0]]
            for arq, cj in conjuntos.items():
                if cj != base:
                    erros.append(f"{arq}: triplas diferentes de {ARQUIVOS[nome][0]} ({len(cj ^ base)} a mais ou a menos)")
        for arq, cj in conjuntos.items():
            erros += [f"{arq}: {e}" for e in conferidor(cj)]
            erros += dado_pessoal(literais(cj) + [o[1] for _, _, o in cj if o[0] == "iri"], arq)
            break  # as três formas têm as mesmas triplas (conferido acima): basta uma
    if "termos.tbx" in textos:
        erros += [f"termos.tbx: {e}" for e in conferir_tbx(textos["termos.tbx"])]
        erros += dado_pessoal([textos["termos.tbx"]], "termos.tbx")
    else:
        erros.append("termos.tbx: ausente")
    return list(dict.fromkeys(erros))


# ----------------------------------------------------------------------------------------- Wikidata

def aceitar_qid(termo: dict, entidade: dict, hoje: str) -> tuple[dict | None, str]:
    regra = VALOR["wikidata"]
    ents = entidade.get("entities") or {}
    if len(ents) != 1:
        return None, "o JSON da entidade deve trazer exatamente uma entidade (formato de Special:EntityData)"
    qid, ent = next(iter(ents.items()))
    if not RE_QID.match(qid) or ent.get("id", qid) != qid:
        return None, f"QID fora da forma Q + número: {qid!r}"
    for cl in (ent.get("claims") or {}).get(regra["propriedade_classe"], []):
        v = (((cl.get("mainsnak") or {}).get("datavalue") or {}).get("value") or {}).get("id")
        if v in regra["classes_recusadas"]:
            return None, f"{qid} é página de desambiguação ({v}): o nome é ambíguo, não se liga"
    formas = [(d["forma"], d.get("lingua")) for d in termo.get("designacoes", [])]
    formas += [(v["forma"], v.get("lingua")) for v in termo.get("variantes", [])]
    nomes = [(x["value"], x.get("language", lg)) for lg, x in (ent.get("labels") or {}).items()]
    nomes += [(x["value"], x.get("language", lg)) for lg, xs in (ent.get("aliases") or {}).items() for x in xs]
    for forma, lg_termo in formas:
        for valor, lg_ent in nomes:
            mesma_lingua = lg_termo is None or lg_ent == lg_termo or lg_ent.split("-")[0] == lg_termo.split("-")[0]
            if valor.casefold() == forma.casefold() and mesma_lingua:
                return {"qid": qid, "relacao": "closeMatch", "forma_que_bateu": forma, "lingua_wikidata": lg_ent,
                        "data_conferencia": hoje, "versao_regra": regra["versao_regra"]}, f"{qid} aceito: {forma!r} = rótulo {lg_ent}"
    return None, f"{qid} recusado: nenhum rótulo ou nome alternativo é igual a uma designação ou variante do Termo"


# ----------------------------------------------------------------------------------------- comandos

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gerar")
    g.add_argument("--raiz", type=Path, default=RAIZ)
    g.add_argument("--saida", type=Path)
    g.add_argument("--simular", action="store_true", help="gera e confere em memória, sem gravar")
    c = sub.add_parser("conferir")
    c.add_argument("--pasta", type=Path, default=RAIZ / SAIDA_PADRAO)
    c.add_argument("--raiz", type=Path, help="confere também se os arquivos batem com o acervo desta raiz")
    w = sub.add_parser("wikidata")
    w.add_argument("--termo", type=Path, required=True)
    w.add_argument("--entidade", type=Path, required=True)
    w.add_argument("--data", default=date.today().isoformat())
    w.add_argument("--gravar", action="store_true")
    a = ap.parse_args()

    if a.cmd == "gerar":
        textos = gerar_tudo(a.raiz)
        erros = conferir_textos(textos)
        for e in erros:
            print("ERRO", e)
        if erros:
            print(f"{len(erros)} problema(s): nada gravado")
            return 1
        n = {k: sum(1 for x in ler_pasta(a.raiz, k)) for k in ("termos", "fontes", "trechos", "evidencias", "proposicoes")}
        print(f"exportações em ordem ({VERSAO}): {n['termos']} conceitos SKOS e entradas TBX; PROV com {n['fontes']} Fontes, "
              f"{n['trechos']} Trechos, {n['evidencias']} Evidências e {n['proposicoes']} Proposições")
        if not a.simular:
            pasta = a.saida or (a.raiz / SAIDA_PADRAO)
            pasta.mkdir(parents=True, exist_ok=True)
            for nome, texto in textos.items():
                (pasta / nome).write_text(texto, encoding="utf-8", newline="\n")
            print(f"gravado em {pasta}")
        return 0

    if a.cmd == "conferir":
        textos = {p.name: p.read_text(encoding="utf-8") for p in sorted(a.pasta.glob("*")) if p.is_file()}
        erros = conferir_textos(textos)
        if a.raiz:
            novos = gerar_tudo(a.raiz)
            for nome, texto in novos.items():
                if textos.get(nome, "").replace("\r\n", "\n") != texto:
                    erros.append(f"{nome}: não bate com o acervo de agora (rode exportar.py gerar)")
        for e in erros:
            print("ERRO", e)
        print("exportações em ordem" if not erros else f"{len(erros)} problema(s) nas exportações")
        return 1 if erros else 0

    termo, ent = carregar_json(a.termo), carregar_json(a.entidade)
    campo, motivo = aceitar_qid(termo, ent, a.data)
    print(motivo)
    if not campo:
        return 1
    print(json.dumps({"wikidata": campo}, ensure_ascii=False))
    if a.gravar:
        termo["wikidata"] = campo
        a.termo.write_text(json.dumps(termo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"gravado em {a.termo}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
