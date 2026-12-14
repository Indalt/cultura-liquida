"""O legado como ambiente (K-117; Passo 3, l. 728-737; §3, l. 153; §5.2, l. 417): o sistema anterior, exportado
do Drive em .docx para `legado/` (fora do Git, só leitura), passa pelas mesmas conferências de qualquer fonte.
Regra legado-0.1 (valor provisório `legado_ambiente`; D-024; D-034).

Etapa A, por script e sem IA:
  - `inventario`: 100% dos arquivos da pasta, com tamanho e hash; os .docx viram texto (só a biblioteca
    padrão: o XML de dentro do .docx), com os títulos (o nome de cada verbete), as tabelas e os links;
    .md, .txt, .csv, .json e .html dão os links do texto. As planilhas com dado pessoal (os nomes do valor
    `nao_abrir`, os mesmos do .gitignore) são contadas e **nunca abertas**. Nada se escreve na pasta do
    legado; com `--saida`, o inventário completo e os textos vão para fora do Git (`legado-etapa-a/`).
  - `reconciliar`: os verbetes (um arquivo por verbete, na pasta do valor `verbetes_em`) contra as bebidas
    do Feed (títulos e primeira coluna das tabelas do arquivo `feed_bebidas`), com as contagens declaradas
    na Fundação (45 e 69, §3.2): em ambos, só nos verbetes, só no Feed.
  - `links`: cada link externo citado, uma vez: abre? (o mesmo cliente da coleta: robô identificado,
    robots.txt, 1 pedido por segundo; proteção anti-robô não se contorna e fica "barrado ao robô"); e,
    para o que não abre e não barra robô, há cópia no Wayback? (só a captura que já existe, D-043; nada
    se consulta com Falta jurídica aberta que barre o wayback.py).
Semear (só com `--gravar` grava; sem ele, mostra o que gravaria, já validado pelos esquemas):
  - `semear`: o próprio legado entra no Registro de Ambientes (um ambiente, uma vez); os nomes dos verbetes
    e das bebidas entram como Termos **candidatos** com `do_legado` (servem de busca até ganharem abonação;
    nome que já é forma de um Termo não se repete); os hosts das fontes citadas entram como ambientes
    "proposto" (host que já está no Registro não se repete; link do próprio legado não é fonte; perfil de
    pessoa em rede social nunca entra, D-021).
Etapa B (a leitura com IA fica para o pipeline; aqui só o sorteio e a conta):
  - `amostra`: sorteia, com semente registrada, os itens que a leitura vai conferir (tamanho do valor
    `amostra_sorteada`); o resto recebe o selo NAO_VERIFICADO. `--conferir` refaz o sorteio.
  - `relatorio`: o relatório calculado do "pronto quando": quantos itens há, quantos links abrem e, na
    amostra, quantos sustentam o texto e quantos ficaram em quarentena, e por quê (com `--veredictos`, o
    arquivo que a leitura da Etapa B gravar; sem ele, a amostra fica "leitura pendente"). Só números e
    motivos: pode ir ao Git.

Uso:
    python scripts/legado.py inventario [--pasta legado] [--saida legado-etapa-a] [--tambem-nao-abrir <padrão>]
    python scripts/legado.py reconciliar [--pasta legado]
    python scripts/legado.py links [--pasta legado] [--fixtures <pasta>] [--max N]
    python scripts/legado.py semear [--pasta legado] [--raiz .] --execucao EX-nnnn [--gravar]
    python scripts/legado.py amostra [--pasta legado] [--semente N] [--saida <arq>] | --conferir <arq>
    python scripts/legado.py relatorio [--pasta legado] [--fixtures <pasta>] [--semente N] [--veredictos <arq>]
Código 0 = rodou; 1 = pasta ausente, saída dentro do repositório, registro inválido ou amostra que não bate.
"""
from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import random
import re
import sys
import unicodedata
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _acervo import proximo_id  # noqa: E402
from _comum import RAIZ, carregar_esquema, carregar_json, carregar_valores, validar_objeto  # noqa: E402
from procurar_dado_pessoal import achar  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

VERSAO = "legado-0.1"
VALORES = carregar_valores()["valores"]
VALOR = VALORES["legado_ambiente"]["valor"]
ITENS_AMOSTRA = VALORES["amostra_sorteada"]["valor"]["itens"]
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R_ID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
TEXTO = {".md", ".txt", ".csv", ".json", ".html", ".htm", ".tsv"}
RE_URL = re.compile(r"https?://[^\s<>\"'\)\]\}]+")
RE_TITULO = re.compile(r"(?i)^(heading|t[ií]tulo|title)\s*(\d*)$")


def normal(s: str) -> str:
    s = unicodedata.normalize("NFD", s.casefold())
    return re.sub(r"\s+", " ", "".join(c for c in s if unicodedata.category(c) != "Mn")).strip()


def host(url: str) -> str:
    return urllib.parse.urlsplit(url).netloc.lower().removeprefix("www.")


def interno(url: str) -> bool:
    return host(url) in VALOR["hosts_do_proprio_legado"]


EXTRA_NAO_ABRIR: list[str] = []  # --tambem-nao-abrir: só acrescenta nomes (nunca tira os do valor)


def nao_abrir(nome: str) -> bool:
    return any(fnmatch.fnmatch(nome, p) for p in VALOR["nao_abrir"] + EXTRA_NAO_ABRIR)


# ------------------------------------------------------------------------------------- leitura do .docx

def ler_docx(caminho: Path) -> dict:
    with zipfile.ZipFile(caminho) as z:
        doc = ET.fromstring(z.read("word/document.xml"))
        rels = {}
        if "word/_rels/document.xml.rels" in z.namelist():
            for r in ET.fromstring(z.read("word/_rels/document.xml.rels")):
                if r.get("TargetMode") == "External":
                    rels[r.get("Id")] = r.get("Target")
    paragrafos, titulos, linhas_tabela, links = [], [], [], []
    corpo = doc.find(W + "body")
    for bloco in (corpo if corpo is not None else []):
        if bloco.tag == W + "p":
            texto = "".join(t.text or "" for t in bloco.iter(W + "t")).strip()
            estilo = bloco.find(f"{W}pPr/{W}pStyle")
            m = RE_TITULO.match(estilo.get(W + "val", "")) if estilo is not None else None
            if texto:
                paragrafos.append(texto)
                if m:
                    titulos.append({"nivel": int(m.group(2) or 0), "texto": texto})
        elif bloco.tag == W + "tbl":
            for tr in bloco.iter(W + "tr"):
                celulas = ["".join(t.text or "" for t in tc.iter(W + "t")).strip() for tc in tr.iter(W + "tc")]
                linhas_tabela.append(celulas)
                paragrafos.append(" | ".join(celulas))
    for h in doc.iter(W + "hyperlink"):
        if (alvo := rels.get(h.get(R_ID))) and alvo.startswith(("http://", "https://")):
            links.append(alvo)
    texto = "\n".join(paragrafos)
    links += RE_URL.findall(texto)
    return {"texto": texto, "titulos": titulos, "tabela": linhas_tabela, "links": list(dict.fromkeys(links))}


def inventario(pasta: Path) -> dict:
    arquivos = []
    for p in sorted(x for x in pasta.rglob("*") if x.is_file()):
        rel = p.relative_to(pasta).as_posix()
        bruto = p.read_bytes()
        reg = {"caminho": rel, "bytes": len(bruto), "sha256": hashlib.sha256(bruto).hexdigest(),
               "tipo": p.suffix.lower().lstrip(".") or "sem extensão"}
        if nao_abrir(p.name):
            reg.update(lido=False, motivo="não aberto: planilha com dado pessoal (fica no Drive; .gitignore)")
            reg.pop("sha256")
        elif p.suffix.lower() == ".docx":
            try:
                reg.update(lido=True, **ler_docx(p))
            except (zipfile.BadZipFile, KeyError, ET.ParseError) as e:
                reg.update(lido=False, motivo=f".docx que não abre: {type(e).__name__}")
        elif p.suffix.lower() in TEXTO:
            texto = bruto.decode("utf-8", "replace")
            reg.update(lido=True, texto=texto, titulos=[], tabela=[], links=list(dict.fromkeys(RE_URL.findall(texto))))
        else:
            reg.update(lido=False, motivo=f"contado; a conversão de .{reg['tipo']} fica para a leitura da fonte (ler_fonte.py)")
        if reg.get("lido"):
            reg["titulo"] = (reg["titulos"][0]["texto"] if reg["titulos"] else p.stem)
        arquivos.append(reg)
    links = {}
    for a in arquivos:
        for u in a.get("links", []):
            links.setdefault(u, []).append(a["caminho"])
    return {"versao_regra": VERSAO, "pasta": pasta.name, "arquivos": arquivos, "links": links}


def resumo_inventario(inv: dict) -> dict:
    arqs = inv["arquivos"]
    por_tipo: dict[str, int] = {}
    for a in arqs:
        por_tipo[a["tipo"]] = por_tipo.get(a["tipo"], 0) + 1
    externos = [u for u in inv["links"] if not interno(u)]
    return {"arquivos": len(arqs), "lidos": sum(1 for a in arqs if a.get("lido")),
            "nao_abertos_dado_pessoal": sum(1 for a in arqs if "dado pessoal" in a.get("motivo", "")),
            "contados_sem_conversao": sum(1 for a in arqs if not a.get("lido") and "dado pessoal" not in a.get("motivo", "")),
            "por_tipo": dict(sorted(por_tipo.items())), "links_unicos": len(inv["links"]),
            "links_externos": len(externos), "links_do_proprio_legado": len(inv["links"]) - len(externos)}


# ------------------------------------------------------------------------------------- reconciliar

def verbetes(inv: dict) -> list[dict]:
    pasta = VALOR["verbetes_em"]
    return [{"nome": a["titulo"], "arquivo": a["caminho"]} for a in inv["arquivos"]
            if a.get("lido") and pasta in a["caminho"].split("/")[:-1]]


def bebidas_do_feed(inv: dict) -> list[dict]:
    nomes = []
    for a in inv["arquivos"]:
        if a.get("lido") and VALOR["feed_bebidas"] in Path(a["caminho"]).stem:
            nomes += [t["texto"] for t in a["titulos"][1:]]  # o primeiro título é o do documento
            nomes += [linha[0] for linha in a["tabela"][1:] if linha and linha[0]]  # a 1ª linha é o cabeçalho
            return [{"nome": n, "arquivo": a["caminho"]} for n in dict.fromkeys(nomes)]
    return []


def reconciliar(inv: dict) -> dict:
    ve, fe = verbetes(inv), bebidas_do_feed(inv)
    nv, nf = {normal(x["nome"]): x["nome"] for x in ve}, {normal(x["nome"]): x["nome"] for x in fe}
    dec = VALOR["declarados_fundacao"]
    return {"verbetes": len(ve), "verbetes_declarados": dec["verbetes"], "bebidas_feed": len(fe),
            "bebidas_declaradas": dec["bebidas_feed"], "em_ambos": sorted(nv[k] for k in nv.keys() & nf.keys()),
            "so_nos_verbetes": sorted(nv[k] for k in nv.keys() - nf.keys()),
            "so_no_feed": sorted(nf[k] for k in nf.keys() - nv.keys())}


# ------------------------------------------------------------------------------------- links

def testar_links(inv: dict, fixtures: Path | None, maximo: int | None, raiz: Path) -> list[dict]:
    from _coleta import Cliente
    from verificar_links import conferir
    from wayback import captura_existente, falta_que_barra
    cli = Cliente(fixtures=fixtures, raiz=raiz)
    barra_wayback = falta_que_barra(raiz)
    saida = []
    externos = sorted(u for u in inv["links"] if not interno(u))
    for u in externos[:maximo] if maximo else externos:
        estado, detalhe = conferir(cli, u)
        r = {"url": u, "estado": estado, "detalhe": detalhe, "citado_em": len(inv["links"][u])}
        if estado != "abre":
            if estado == "barrado ao robô":
                r["copia_arquivada"] = "não consultada: ler a cópia de quem barra robô seria contornar a barreira"
            elif barra_wayback:
                r["copia_arquivada"] = f"não consultada: a Falta {barra_wayback} barra o wayback.py"
            else:
                try:
                    r["copia_arquivada"] = captura_existente(cli, u) or "sem cópia arquivada"
                except Exception as e:  # rede, fixture ausente
                    r["copia_arquivada"] = f"não conferida: {type(e).__name__}"
        saida.append(r)
    return saida


# ------------------------------------------------------------------------------------- semear

def registros_do_acervo(raiz: Path, pasta: str, prefixo: str) -> list[dict]:
    p = raiz / pasta
    return [carregar_json(a) for a in sorted(p.glob(f"{prefixo}-*.json"))] if p.exists() else []


def ficha_do_legado(inv: dict, hoje: str) -> dict:
    r = resumo_inventario(inv)
    return {"nome": VALOR["ambiente_nome"], "tipo": VALOR["ambiente_tipo_detalhe"],
            "acesso": "arquivo local, só leitura, fora do Git (D-021, D-024); as planilhas com dado pessoal não vieram e ficam no Drive",
            "como_buscar": "inventário de 100% dos arquivos e conversão dos .docx a texto por scripts/legado.py; sem busca por termo",
            "endpoint": "legado/ (pasta local na máquina de Vicente)",
            "link_permanente": "não há: caminho relativo em legado/ e o hash SHA-256 do arquivo, no inventário fora do Git",
            "texto_integral": ".docx convertido a texto por script; outros formatos contados, convertidos na leitura da fonte",
            "termos": "material do próprio projeto, não publicado: o conteúdo fica fora do Git; só os nomes dos verbetes (Termos "
                      "candidatos) e os hosts das fontes citadas entram no Registro",
            "robots": "não se aplica (arquivo local)", "cobertura": f"{r['arquivos']} arquivos no inventário de {hoje}",
            "uso": "escavação", "nivel": "oficial",
            "teste": {"data": hoje, "pedido": "python scripts/legado.py inventario",
                      "resposta": f"{r['arquivos']} arquivos; {r['lidos']} lidos; {r['nao_abertos_dado_pessoal']} não abertos (dado "
                                  f"pessoal); {r['links_externos']} links externos"},
            "decisao": "ambiente do Registro (Passo 3): o que ele traz passa pelas mesmas conferências de qualquer fonte; "
                       "nada do legado se apaga"}


def semear(inv: dict, raiz: Path, execucao: str, hoje: str) -> tuple[list[tuple[str, dict]], list[str], list[str]]:
    """(registros novos [(caminho relativo, registro)], avisos, erros de esquema)."""
    origem = {"criado_por": f"scripts/legado.py ({VERSAO})", "data": hoje, "execucao": execucao}
    termos = registros_do_acervo(raiz, "acervo/termos", "TE")
    ambientes = registros_do_acervo(raiz, "ambientes", "AM")
    ids_te, ids_am = [t["id"] for t in termos], [a["id"] for a in ambientes]
    novos, avisos = [], []
    # o próprio legado, uma vez
    if not any(a.get("tipo_detalhe", "").startswith(VALOR["ambiente_tipo_detalhe"]) for a in ambientes):
        am = {"id": proximo_id("AM", ids_am), "nome": VALOR["ambiente_nome"], "tipo": "outro",
              "tipo_detalhe": VALOR["ambiente_tipo_detalhe"], "via_protocolo": VALOR["ambiente_via"],
              "estado_escavacao": "mapeando", "estado_monitoramento": "não iniciado", "ultima_visita": hoje,
              "ficha_de_acesso": ficha_do_legado(inv, hoje), "origem_registro": origem,
              "nota": "Passo 3 (D-024): só entra no acervo o que for verificável e condizente com as regras novas; o resto "
                      "não se apaga e fica no Drive e em legado/, só leitura. Monitoramento não se aplica: o legado não recebe "
                      f"itens novos. Etapa A por scripts/legado.py; {len(inv['arquivos'])} arquivos no inventário de {hoje}."}
        ids_am.append(am["id"])
        novos.append((f"ambientes/{am['id']}.json", am))
    # termos candidatos
    formas = {}
    for t in termos:
        for f in [d["forma"] for d in t.get("designacoes", [])] + [v["forma"] for v in t.get("variantes", [])] + t.get("formas_de_busca", []):
            formas.setdefault(normal(f), t["id"])
    for item in verbetes(inv) + bebidas_do_feed(inv):
        n = normal(item["nome"])
        if n in formas:
            avisos.append(f"'{item['nome']}' já é forma de {formas[n]}: não se repete")
            continue
        if achar(item["nome"]):
            avisos.append(f"nome de {item['arquivo']} com dado pessoal: não entra")
            continue
        te = {"id": proximo_id("TE", ids_te), "conceito": "Nome trazido do legado (sistema anterior); o conceito se constrói "
              "das abonações quando a busca as achar.", "designacoes": [{"forma": item["nome"]}], "estado": "candidato",
              "do_legado": True, "origem_registro": origem,
              "nota": f"do legado: {item['arquivo']} (Passo 3; serve de busca até ganhar abonação; língua não dada)"}
        ids_te.append(te["id"])
        formas[n] = te["id"]
        novos.append((f"acervo/termos/{te['id']}.json", te))
    # fontes citadas: um ambiente proposto por host
    registro = json.dumps(ambientes, ensure_ascii=False).lower()
    por_host: dict[str, list[str]] = {}
    for u in inv["links"]:
        if interno(u):
            continue
        if achar(u):
            avisos.append("link de perfil ou com dado pessoal: não vira ambiente (D-021)")
            continue
        por_host.setdefault(host(u), []).append(u)
    for h, us in sorted(por_host.items()):
        if h in registro:
            avisos.append(f"{h} já está no Registro de Ambientes")
            continue
        am = {"id": proximo_id("AM", ids_am), "nome": h, "tipo": "outro",
              "tipo_detalhe": "fonte citada no legado (a classificar na ficha de acesso)",
              "via_protocolo": "a definir na ficha de acesso (Passo 4)", "estado_escavacao": "proposto",
              "estado_monitoramento": "não iniciado", "origem_registro": origem,
              "nota": f"semeado do legado (Passo 3): {len(us)} link(s) citados no legado; endereço de exemplo: {us[0]}"}
        ids_am.append(am["id"])
        registro += h
        novos.append((f"ambientes/{am['id']}.json", am))
    erros = []
    for caminho, reg in novos:
        esq = carregar_esquema("ambiente" if caminho.startswith("ambientes/") else "termo")
        erros += [f"{caminho}: {e}" for e in validar_objeto(reg, esq)]
    return novos, avisos, erros


# ------------------------------------------------------------------------------------- amostra e relatório

def sortear(universo: list[str], semente: int) -> list[str]:
    return sorted(random.Random(semente).sample(sorted(universo), min(ITENS_AMOSTRA, len(universo))))


def amostra(inv: dict, semente: int) -> dict:
    universo = sorted(dict.fromkeys(x["arquivo"] for x in verbetes(inv)) | dict.fromkeys(
        a["caminho"] for a in inv["arquivos"] if a.get("lido") and a.get("links")))
    itens = sortear(universo, semente)
    return {"versao_regra": VERSAO, "semente": semente, "tamanho_regra": ITENS_AMOSTRA, "universo": universo, "itens": itens,
            "fora_da_amostra": {"selo": VALOR["selo_fora_da_amostra"], "itens": [u for u in universo if u not in itens]},
            "nota": "itens = verbetes e arquivos com links; a leitura (Etapa B, com IA) confere se o texto é sustentado pela "
                    "fonte e grava os veredictos; fica para o pipeline do projeto"}


def relatorio(inv: dict, links: list[dict] | None, am: dict, veredictos: list[dict] | None) -> tuple[dict, list[str]]:
    erros = []
    rel = {"versao_regra": VERSAO, "inventario": resumo_inventario(inv)}
    rec = reconciliar(inv)
    rel["reconciliacao"] = {k: (len(v) if isinstance(v, list) else v) for k, v in rec.items()}
    if links is not None:
        est: dict[str, int] = {}
        for r in links:
            est[r["estado"]] = est.get(r["estado"], 0) + 1
        rel["links"] = {"testados": len(links), "por_estado": dict(sorted(est.items())),
                        "com_copia_arquivada": sum(1 for r in links if str(r.get("copia_arquivada", "")).startswith("https://web.archive.org/"))}
    rel["amostra"] = {"semente": am["semente"], "universo": len(am["universo"]), "sorteados": len(am["itens"]),
                      "nao_verificados": len(am["fora_da_amostra"]["itens"]), "selo": am["fora_da_amostra"]["selo"]}
    if veredictos is None:
        rel["amostra"]["leitura"] = "pendente: a Etapa B usa IA e fica para o pipeline do projeto"
    else:
        dentro = set(am["itens"])
        for v in veredictos:
            if v.get("item") not in dentro:
                erros.append(f"veredicto fora da amostra sorteada: {v.get('item')}")
            if v.get("sustenta") is False and not v.get("motivo"):
                erros.append(f"item em quarentena sem motivo: {v.get('item')}")
        motivos: dict[str, int] = {}
        for v in veredictos:
            if v.get("sustenta") is False and v.get("motivo"):
                motivos[v["motivo"]] = motivos.get(v["motivo"], 0) + 1
        rel["amostra"].update(lidos=len(veredictos), sustentam=sum(1 for v in veredictos if v.get("sustenta") is True),
                              em_quarentena=sum(1 for v in veredictos if v.get("sustenta") is False),
                              quarentena_por_motivo=motivos, sem_leitura=len(dentro - {v.get("item") for v in veredictos}))
    return rel, erros


# ------------------------------------------------------------------------------------- comandos

def dentro_do_repositorio(p: Path) -> bool:
    p = p.resolve()
    fora = (RAIZ / VALOR["saida_fora_do_git"]).resolve()
    testes = (RAIZ / ".saida-testes").resolve()
    return p.is_relative_to(RAIZ) and not (p.is_relative_to(fora) or p.is_relative_to(testes))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("comando", choices=["inventario", "reconciliar", "links", "semear", "amostra", "relatorio"])
    ap.add_argument("--pasta", type=Path, default=RAIZ / VALOR["pasta"])
    ap.add_argument("--saida", type=Path)
    ap.add_argument("--fixtures", type=Path)
    ap.add_argument("--max", type=int)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--execucao", default="EX-0000")
    ap.add_argument("--gravar", action="store_true")
    ap.add_argument("--semente", type=int)
    ap.add_argument("--conferir", type=Path)
    ap.add_argument("--veredictos", type=Path)
    ap.add_argument("--data", default=date.today().isoformat())
    ap.add_argument("--tambem-nao-abrir", action="append", default=[], help="padrão de nome a mais que não se abre")
    a = ap.parse_args()
    EXTRA_NAO_ABRIR.extend(a.tambem_nao_abrir)

    if a.comando == "amostra" and a.conferir:
        am = carregar_json(a.conferir)
        refeito = sortear(am["universo"], am["semente"])
        if refeito != sorted(am["itens"]):
            print(f"NÃO BATE: a semente {am['semente']} sobre o universo gravado dá {refeito}, e a amostra diz {sorted(am['itens'])}")
            return 1
        print(f"a amostra bate com a semente {am['semente']} ({len(refeito)} itens de {len(am['universo'])})")
        return 0
    if not a.pasta.is_dir():
        print(f"ERRO: a pasta do legado não existe: {a.pasta} (o legado fica fora do Git, na máquina de Vicente; §3.5)")
        return 1
    if a.saida and dentro_do_repositorio(a.saida):
        print(f"ERRO: {a.saida} está dentro do repositório público; o conteúdo do legado fica fora do Git "
              f"(D-021): use {VALOR['saida_fora_do_git']}")
        return 1
    inv = inventario(a.pasta)

    if a.comando == "inventario":
        print(json.dumps(resumo_inventario(inv), ensure_ascii=False, indent=1))
        for x in inv["arquivos"]:
            if not x.get("lido"):
                print(f"- {x['caminho']}: {x['motivo']}")
        if a.saida:
            (a.saida / "texto").mkdir(parents=True, exist_ok=True)
            for x in inv["arquivos"]:
                if x.get("lido"):
                    destino = a.saida / "texto" / (x["caminho"] + ".txt")
                    destino.parent.mkdir(parents=True, exist_ok=True)
                    destino.write_text(x["texto"], encoding="utf-8")
            sem_texto = {**inv, "arquivos": [{k: v for k, v in x.items() if k != "texto"} for x in inv["arquivos"]]}
            (a.saida / "inventario.json").write_text(json.dumps(sem_texto, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print(f"inventário e textos em {a.saida}")
        r = resumo_inventario(inv)
        print(f"{VERSAO}: {r['arquivos']} arquivos; {r['lidos']} lidos; {r['nao_abertos_dado_pessoal']} não abertos (dado pessoal); "
              f"{r['links_externos']} links externos")
        return 0

    if a.comando == "reconciliar":
        rec = reconciliar(inv)
        print(json.dumps(rec, ensure_ascii=False, indent=1))
        print(f"verbetes {rec['verbetes']} (declarados {rec['verbetes_declarados']}) × bebidas do Feed {rec['bebidas_feed']} "
              f"(declaradas {rec['bebidas_declaradas']}): {len(rec['em_ambos'])} em ambos, {len(rec['so_nos_verbetes'])} só nos "
              f"verbetes, {len(rec['so_no_feed'])} só no Feed")
        return 0

    if a.comando == "links":
        res = testar_links(inv, a.fixtures, a.max, a.raiz)
        print(json.dumps(res, ensure_ascii=False, indent=1))
        est: dict[str, int] = {}
        for r in res:
            est[r["estado"]] = est.get(r["estado"], 0) + 1
        print(f"{len(res)} links testados: " + "; ".join(f"{k}: {v}" for k, v in sorted(est.items())))
        return 0

    if a.comando == "semear":
        novos, avisos, erros = semear(inv, a.raiz, a.execucao, a.data)
        for c, reg in novos:
            print(f"{'grava' if a.gravar and not erros else 'gravaria'} {c}: {reg.get('nome') or reg['designacoes'][0]['forma']}")
        for x in avisos:
            print("-", x)
        for e in erros:
            print("ERRO", e)
        if erros:
            print(f"{len(erros)} registro(s) inválido(s): nada gravado")
            return 1
        if a.gravar:
            for c, reg in novos:
                destino = a.raiz / c
                if destino.exists():  # nunca sobrescreve
                    print(f"ERRO: {c} já existe")
                    return 1
                destino.parent.mkdir(parents=True, exist_ok=True)
                destino.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        n_am = sum(1 for c, _ in novos if c.startswith("ambientes/"))
        print(f"{VERSAO}: {len(novos) - n_am} Termos candidatos do legado e {n_am} ambientes novos"
              + (" gravados" if a.gravar else " (sem --gravar, nada gravado)"))
        return 0

    semente = a.semente if a.semente is not None else int(a.data.replace("-", ""))
    am = amostra(inv, semente)
    if a.comando == "amostra":
        print(json.dumps(am, ensure_ascii=False, indent=1))
        if a.saida:
            a.saida.parent.mkdir(parents=True, exist_ok=True)
            a.saida.write_text(json.dumps(am, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{VERSAO}: semente {semente}; {len(am['itens'])} de {len(am['universo'])} sorteados; "
              f"{len(am['fora_da_amostra']['itens'])} com o selo {VALOR['selo_fora_da_amostra']}")
        return 0

    links = testar_links(inv, a.fixtures, a.max, a.raiz) if a.fixtures or a.max is not None else None
    vered = carregar_json(a.veredictos) if a.veredictos else None
    rel, erros = relatorio(inv, links, am, vered)
    print(json.dumps(rel, ensure_ascii=False, indent=1))
    for e in erros:
        print("ERRO", e)
    if a.saida and not erros:
        a.saida.parent.mkdir(parents=True, exist_ok=True)
        a.saida.write_text(json.dumps(rel, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("relatório calculado do legado" + (f": {len(erros)} problema(s)" if erros else " em ordem"))
    return 1 if erros else 0


if __name__ == "__main__":
    raise SystemExit(main())
