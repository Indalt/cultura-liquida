"""Lê o texto das Fontes de um lote na pasta temporária, fora do repositório (bloco 7; l. 100; K-109).

Para cada Entrada pedida, abre a página do item (o `url_ou_arquivo` da Entrada) pelo cliente da coleta
(robô identificado, robots.txt de cada host, 1 pedido por segundo; proteção anti-robô nunca se contorna),
acha o PDF do item pela meta `citation_pdf_url` (DSpace e repositórios que seguem a convenção do Google
Acadêmico) ou, sem ela, pelo primeiro link de `bitstream` terminado em `.pdf`, e baixa o PDF. Sem PDF,
fica a página. Grava na pasta temporária das fontes (a mesma do `localizar_trecho.py`;
`<TEMP>/cultura-liquida/fontes/` ou `CL_FONTES_TMP`):
  - `<EN>.pdf` ou `<EN>.html`, os bytes lidos (é deles que o `localizar_trecho.py` relê o trecho);
  - `<EN>.txt`, o texto normalizado pela mesma regra do `localizar_trecho.py`, com a marca
    `[[p. n]]` no começo de cada página do PDF, para o avaliador ler por `grep -n` e faixas;
  - `lote-<rotulo>.json`, o manifesto: por Entrada, a página, o PDF, o tipo, as páginas, o tamanho do
    texto, o SHA-256 do texto lido (o mesmo `hash` do Trecho) e o erro, se houver.
Nada disso entra no Git: a pasta temporária fica fora do repositório, e o script recusa o contrário.
Ao fim do lote, `--apagar <rotulo>` apaga os arquivos do lote (o texto integral não fica).

**Cópia arquivada, só na falha (D-048; ler-fonte-0.2):** quando a página não abre por erro que não é
bloqueio (HTTP 404, 410, 5xx, rede), o script consulta a captura que já existe no Wayback (Availability
API; nunca pede captura nova, D-043) e lê a cópia (`/web/<data>id_/<url>`). Nunca quando a falha é
bloqueio contra robô (403, captcha, verificação de navegador; D-044) ou o robots.txt, nunca para link de
host cuja ficha registra barreira, e nunca em Entrada com proteção (D-043, 2; `wayback.protecao_barra`).
O Internet Archive recebe no máximo 1 pedido a cada 10 s (valor provisório; insumos 78 e 96), e o
primeiro HTTP 429 encerra a consulta de cópias no lote. O manifesto diz "via" (direto ou a cópia).

**Cada repositório pela via que ele dá, e o que não se lê, dito (ler-fonte-0.3; insumos 68 e 130, CLV02;
valor leitura_fonte):**
  - DSpace 7 (página em Angular, com `<ds-app>`, sem o link do PDF): o PDF vem da API REST do próprio
    repositório (`/server/api/pid/find?id=hdl:<handle>`, o pacote ORIGINAL, o primeiro PDF), pelo mesmo
    cliente (termos, robots.txt, 1 pedido por segundo);
  - a página que não traz a obra (casca de aplicação, página de verificação: HTML sem PDF, sem meta de
    metadados da obra e com pouco texto) nunca é gravada como texto da fonte; o PDF que é imagem (sem
    texto legível) também não: ambos ficam ditos, sem texto, e não vão à cópia arquivada;
  - os termos de uso que proíbem o acesso automatizado (ficha de acesso; D-042; insumo 52) barram o
    pedido antes do robots.txt, e a cópia arquivada também não se lê;
  - **toda Entrada não lida vira Falta "fonte inacessível" com o caminho** (via humana, transcrição
    marcada, outra via, repetir mais tarde), uma só por Entrada enquanto vale, encerrada com a trilha
    quando a leitura seguinte acha o texto. Com `--fixtures`, a Falta só se diz (simulada);
  - o texto com troca de caracteres do PDF (`localizar_trecho.trocas`; insumo 69) vai com aviso no
    manifesto (`caracteres_trocados`).

O que não faz: não cria Fonte nem Trecho (é o avaliador, com o `localizar_trecho.py`, e o curador
grava); não lê página vedada pelo robots.txt nem com desafio anti-robô (vira erro no manifesto, no
log e na Falta, e a Entrada fica para a via humana); não baixa PDF acima de `--max-mb` (padrão 60).

Uso:
    python scripts/ler_fonte.py --rotulo K109-L1 --entrada EN-1155,EN-1543 [--url URL ...] [--max-mb 60]
        [--raiz <pasta>] [--raiz-barreiras <pasta>]
    python scripts/ler_fonte.py --apagar K109-L1
Código 0 = leu todas; 2 = alguma Entrada sem texto (dita no manifesto, no log e na Falta); 1 = erro de uso.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.parse
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _acervo import carregar_acervo, proximo_id  # noqa: E402
from _comum import RAIZ, carregar_esquema, carregar_json, carregar_valores, validar_objeto  # noqa: E402
from _coleta import SINAIS_ANTIROBO, BloqueioAntiRobo, BloqueioRobos, BloqueioTermos, Cliente, Execucao, gravar_json  # noqa: E402
from localizar_trecho import MIN_TEXTO_LEGIVEL, extrair_texto, pasta_temporaria, sha256, trocas  # noqa: E402
import wayback  # noqa: E402

LEITURA = carregar_valores()["valores"]["leitura_fonte"]["valor"]
VERSAO = LEITURA["versao_regra"]  # ler-fonte-0.3
MIN_PAGINA = int(LEITURA["min_caracteres_pagina_sem_metadados"])
METAS_OBRA = {m.lower() for m in LEITURA["metadados_da_obra"]}
NAO_LIDO = "texto da fonte não lido"
CAMINHO = {
    "bloqueio": ("via humana: Vicente abre o item no navegador e traz o PDF ou o trecho (canal 'link ou documento "
                 "trazido por Vicente'); a via automática não se contorna (l. 419; D-042; D-044)"),
    "imagem": ("transcrição marcada (localizar_trecho.py --transcricao-ia, com --link-imagem da página; l. 598) "
               "ou leitura humana"),
    "casca": ("ler pela via que a ficha de acesso do repositório mostra (API, OAI-PMH, link do PDF) ou via humana: "
              "a página lida não traz a obra"),
    "sem_pdf": "via humana: o repositório não dá ao robô o PDF do item",
    "erro": "repetir a leitura mais tarde; sem cópia arquivada que já exista, via humana",
}
IA_INTERVALO_S = float(carregar_valores()["valores"]["ritmo_internet_archive"]["valor"]["intervalo_s"])  # registro de valores (K-127; insumo 102)


class _Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pdf_meta: str | None = None
        self.links: list[str] = []
        self.metas_obra: set[str] = set()  # as metas de metadados da obra que a página traz (valor leitura_fonte)
        self.dspace7 = False  # a página é a aplicação Angular do DSpace 7 (<ds-app>)

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        nome = (d.get("name") or "").lower()
        if tag == "meta" and nome == "citation_pdf_url" and d.get("content"):
            self.pdf_meta = self.pdf_meta or d["content"]
        if tag == "meta" and nome in METAS_OBRA and d.get("content"):
            self.metas_obra.add(nome)
        if tag == "ds-app":
            self.dspace7 = True
        if tag == "a" and d.get("href"):
            self.links.append(d["href"])


def analisar(html_texto: str) -> _Links:
    p = _Links()
    p.feed(html_texto)
    return p


def achar_pdf(html_texto: str, base: str) -> str | None:
    p = analisar(html_texto)
    if p.pdf_meta:
        return urllib.parse.urljoin(base, p.pdf_meta)
    for h in p.links:
        if "bitstream" in h and re.search(r"\.pdf(\?|$)", h, re.I):
            return urllib.parse.urljoin(base, h)
    return None


RE_HANDLE = re.compile(r"/handle/([^/?#\s]+/[^/?#\s]+)")
RE_ITEM = re.compile(r"/items/([0-9a-fA-F-]{36})")


class SemTexto(Exception):
    """A fonte abriu, mas o que veio não é o texto da obra; `tipo` escolhe o caminho da Falta."""

    def __init__(self, msg: str, tipo: str):
        super().__init__(msg)
        self.tipo = tipo


def pdf_dspace7(cli: Cliente, url: str) -> str:
    """O link do PDF do item pela API REST do DSpace 7 (/server/api): o handle leva ao item, o item ao pacote
    ORIGINAL, e o pacote ao primeiro PDF. Sem ele, SemTexto (insumo 68)."""
    p = urllib.parse.urlsplit(url)
    base = f"{p.scheme}://{p.netloc}"
    if m := RE_HANDLE.search(p.path):
        api = f"{base}/server/api/pid/find?id=hdl:{m.group(1)}"
    elif m := RE_ITEM.search(p.path):
        api = f"{base}/server/api/core/items/{m.group(1)}"
    else:
        raise SemTexto("página do DSpace 7 sem handle nem item no link: a API REST não se acha", "casca")

    def js(u: str) -> dict:
        r = cli.pedir(u)
        if r.status >= 400:
            raise SemTexto(f"HTTP {r.status} na API REST do DSpace 7 ({u})", "erro")
        try:
            return r.json()
        except ValueError:
            raise SemTexto(f"resposta ilegível da API REST do DSpace 7 ({u})", "erro")

    item = js(api)
    bundles = (js(item["_links"]["bundles"]["href"]).get("_embedded") or {}).get("bundles", [])
    orig = next((b for b in bundles if b.get("name") == "ORIGINAL"), None)
    bits = (js(orig["_links"]["bitstreams"]["href"]).get("_embedded") or {}).get("bitstreams", []) if orig else []
    pdf = next((b for b in bits if str(b.get("name", "")).lower().endswith(".pdf")), None)
    if not pdf:
        raise SemTexto("sem PDF no pacote ORIGINAL do item (API REST do DSpace 7)", "sem_pdf")
    return urllib.parse.urljoin(base, pdf["_links"]["content"]["href"])


def texto_com_paginas(texto: str, inicios: list[int]) -> str:
    if not inicios:
        return texto
    partes = []
    for k, ini in enumerate(inicios):
        fim = inicios[k + 1] - 1 if k + 1 < len(inicios) else len(texto)
        partes.append(f"[[p. {k + 1}]] {texto[ini:fim]}")
    return "\n".join(partes)


def casca(pagina: _Links, texto: str, tem_pdf: bool, copia: bool) -> bool:
    """A página lida não traz a obra (valor leitura_fonte). Na leitura direta: HTML sem PDF, sem meta da obra e
    com menos de min_caracteres_pagina_sem_metadados. Na cópia arquivada, que é a captura da própria página do
    item (curta, às vezes), só a casca do DSpace 7 ou a página de verificação."""
    if tem_pdf or pagina.metas_obra:
        return False
    verificacao = pagina.dspace7 or any(x in texto.lower() for x in SINAIS_ANTIROBO)
    return verificacao or (not copia and len(texto) < MIN_PAGINA)


def ler(cli: Cliente, rotulo: str, url: str, pasta: Path, max_mb: int, copia: bool = False) -> dict:
    item = {"id": rotulo, "pagina": url, "pdf": None, "tipo": None, "paginas": 0, "caracteres": 0,
            "hash_texto": None, "arquivo": None, "erro": None}
    try:
        r = cli.pedir(url)
        if r.status >= 400:
            item["erro"] = f"HTTP {r.status} na página"
            item["caminho"] = CAMINHO["erro"]
            return item
        dados, tipo, ctype = r.bruto, "html", (r.headers.get("Content-Type") or r.headers.get("content-type") or "").lower()
        pagina = None
        if dados[:5] == b"%PDF-" or "pdf" in ctype:
            tipo = "pdf"
        else:
            pagina = analisar(r.corpo)
            pdf = achar_pdf(r.corpo, r.url)
            if not pdf and pagina.dspace7:  # DSpace 7 em Angular: o PDF pela API REST (insumo 68)
                pdf = pdf_dspace7(cli, r.url)
                item["via_pdf"] = "API REST do DSpace 7"
            if pdf:
                item["pdf"] = pdf
                rp = cli.pedir(pdf)
                if rp.status < 400 and len(rp.bruto) <= max_mb * 1024 * 1024 and rp.bruto[:5] == b"%PDF-":
                    dados, tipo = rp.bruto, "pdf"
                else:
                    item["erro"] = (f"PDF não lido (HTTP {rp.status}, {len(rp.bruto)} bytes); fica a página")
        texto, inicios = extrair_texto(dados, tipo)
        if tipo == "pdf" and len(texto) < MIN_TEXTO_LEGIVEL:
            raise SemTexto(f"PDF sem texto legível por máquina ({len(texto)} caracteres): imagem, sem texto extraível", "imagem")
        if tipo == "html" and pagina is not None and casca(pagina, texto, bool(item["pdf"]), copia):
            raise SemTexto(f"página sem o texto nem os metadados da obra ({len(texto)} caracteres, abaixo de {MIN_PAGINA}, "
                           f"sem PDF nem meta da obra): casca de aplicação ou página de verificação, não gravada como texto da fonte", "casca")
        arq = pasta / f"{rotulo}.{tipo}"
        arq.write_bytes(dados)
        (pasta / f"{rotulo}.txt").write_text(texto_com_paginas(texto, inicios), encoding="utf-8", errors="replace")
        item.update(tipo=tipo, paginas=len(inicios), caracteres=len(texto), hash_texto=sha256(texto),
                    arquivo=str(arq))
        if ws := trocas(texto):  # aviso: o trecho daqui não localiza onde há troca (insumo 69)
            item["caracteres_trocados"] = ws[:10]
    except SemTexto as e:
        item.update(erro=str(e), caminho=CAMINHO[e.tipo], sem_texto=e.tipo)
    except (BloqueioRobos, BloqueioAntiRobo) as e:  # os termos de uso (BloqueioTermos) também
        item.update(erro=str(e), caminho=CAMINHO["bloqueio"])
    except RuntimeError as e:
        item.update(erro=str(e), caminho=CAMINHO["erro"])
    except Exception as e:  # rede, PDF ilegível: dito, nunca completado
        item.update(erro=f"{type(e).__name__}: {e}", caminho=CAMINHO["erro"])
    return item


class CopiaArquivada:
    """A consulta da cópia arquivada no lote: um cliente próprio, no ritmo do Internet Archive."""

    def __init__(self, fixtures: Path | None = None, raiz: Path = RAIZ):
        self.cli = Cliente(fixtures=fixtures, intervalo_s=IA_INTERVALO_S, raiz=raiz)
        self.raiz = raiz  # de onde vêm as fichas e as Faltas que barram (outra só nos testes)
        self.parado: str | None = None

    def motivo_para_nao(self, item: dict, entrada: dict | None) -> str | None:
        erro = item.get("erro") or ""
        if item.get("caracteres"):
            return "a fonte abriu"
        if "anti-robô" in erro or "robots.txt" in erro or "HTTP 403" in erro or "termos de uso" in erro:
            return "a falha é bloqueio (anti-robô, robots.txt ou termos de uso): não se lê cópia (D-042; D-044)"
        if item.get("sem_texto") in ("imagem", "casca", "sem_pdf"):
            return "a fonte abriu sem o texto da obra: a cópia arquivada traria o mesmo"
        if entrada and (m := wayback.protecao_barra(entrada)):
            return f"Entrada com proteção ({m}; D-043, 2)"
        if m := wayback.barrado(self.raiz, (entrada or {}).get("ambiente"), item["pagina"]):
            return m
        if f := wayback.falta_que_barra(self.raiz):
            return f"Falta {f} barra a consulta"
        if self.parado:
            return self.parado
        return None

    def ler(self, cli_fonte: Cliente, item: dict, pasta: Path, max_mb: int) -> dict:
        try:
            copia = wayback.captura_existente(self.cli, item["pagina"])
        except RuntimeError as e:
            if "429" in str(e):
                self.parado = "o Internet Archive respondeu 429: a consulta de cópias parou neste lote"
            item["copia"] = f"não consultada: {e}"
            return item
        if not copia:
            item["copia"] = wayback.SEM_COPIA
            return item
        bruta = copia.replace("/" + item["pagina"], "id_/" + item["pagina"], 1)
        novo = ler(self.cli, item["id"], bruta, pasta, max_mb, copia=True)
        novo.update(pagina=item["pagina"], via=f"cópia arquivada {copia}", erro_direto=item["erro"])
        return novo


def faltas_de_leitura(raiz: Path) -> dict[str, tuple[Path, dict]]:
    """As Faltas de leitura que valem (sem encerramento), pela Entrada: EN → (arquivo, Falta)."""
    pasta = raiz / "acervo" / "faltas"
    abertas = {}
    for arq in sorted(pasta.glob("F-*.json")) if pasta.exists() else []:
        f = carregar_json(arq)
        o = f.get("o_que_falta", "")
        if f.get("tipo") == "fonte_inacessivel" and o.startswith(NAO_LIDO + ": ") and "encerramento" not in f:
            abertas[o.split(": ", 1)[1].strip()] = (arq, f)
    return abertas


def falta_de_leitura(fid: str, en: str, item: dict, ex_id: str) -> dict:
    return {"id": fid, "tipo": "fonte_inacessivel", "o_que_falta": f"{NAO_LIDO}: {en}",
            "por_que": (item["erro"] or "sem texto")[:600], "onde_aparece": [f"entrada/{en}.json"],
            "criada_por": f"scripts/ler_fonte.py ({ex_id})", "data": date.today().isoformat(),
            "caminho": item.get("caminho") or CAMINHO["erro"]}


def dizer_faltas(itens: list[dict], entradas: dict[str, dict], raiz: Path, ex: Execucao, simular: bool) -> list[str]:
    """Toda Entrada não lida vira Falta com o caminho (uma só por Entrada enquanto vale); a lida encerra a sua
    (insumo 68). Simulado: só diz. Devolve as linhas a mostrar."""
    linhas, sufixo = [], " (simulada)" if simular else ""
    abertas = faltas_de_leitura(raiz)
    ids = set(carregar_acervo(raiz)[0]) | {f["id"] for _, f in abertas.values()}
    esq = carregar_esquema("falta")
    for it in itens:
        en = it["id"]
        if en not in entradas:
            continue
        if it["caracteres"]:
            if en in abertas:
                arq, f = abertas[en]
                f = dict(f)
                f["encerramento"] = {"data": date.today().isoformat(), "motivo": f"a fonte foi lida ({it['via']}, "
                                     f"{it['caracteres']} caracteres)", "por": f"scripts/ler_fonte.py ({ex.id})",
                                     "versao_regra": VERSAO}
                if not simular:
                    gravar_json(arq, f)
                    ex.saidas.append(f"acervo/faltas/{f['id']}.json")
                ex.decisoes.append({"item": f"entrada/{en}.json", "decisao": "aceito",
                                    "motivo": f"a fonte foi lida; {f['id']} encerrada"})
                linhas.append(f"{f['id']}: encerrada{sufixo}: a fonte foi lida ({en})")
            continue
        if en in abertas:
            linhas.append(f"{abertas[en][1]['id']}: segue aberta: {NAO_LIDO}: {en}")
            continue
        fid = proximo_id("F", ids)
        ids.add(fid)
        f = falta_de_leitura(fid, en, it, ex.id)
        if erros := validar_objeto(f, esq):
            raise SystemExit(f"FALTA INVÁLIDA ({fid}): {'; '.join(erros)}")
        if not simular:
            pf = raiz / "acervo" / "faltas"
            pf.mkdir(parents=True, exist_ok=True)
            gravar_json(pf / f"{fid}.json", f)
            ex.saidas.append(f"acervo/faltas/{fid}.json")
        ex.decisoes.append({"item": f"entrada/{en}.json", "decisao": "falta",
                            "motivo": f"{NAO_LIDO} ({fid}): {f['por_que'][:200]}; caminho: {f['caminho'][:200]}"})
        linhas.append(f"{fid}{sufixo}: {NAO_LIDO}: {en} — caminho: {f['caminho']}")
    return linhas


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rotulo", help="nome do lote (ex.: K109-L1)")
    ap.add_argument("--entrada", default="", help="EN-nnnn separados por vírgula")
    ap.add_argument("--url", action="append", default=[], help="ROTULO=URL de item ainda sem Entrada")
    ap.add_argument("--max-mb", type=int, default=60)
    ap.add_argument("--apagar", help="apaga os arquivos do lote dado")
    ap.add_argument("--fixtures", type=Path, help="respostas gravadas (testes, sem rede)")
    ap.add_argument("--raiz", type=Path, default=RAIZ, help="Entradas e Faltas (outra só nos testes)")
    ap.add_argument("--raiz-barreiras", type=Path, help="fichas (termos de uso) e Faltas que barram a leitura e a "
                    "cópia (padrão: --raiz; outra só nos testes)")
    a = ap.parse_args()
    raiz = a.raiz.resolve()
    barreiras = (a.raiz_barreiras or a.raiz).resolve()
    pasta = pasta_temporaria()
    if a.apagar:
        man = pasta / f"lote-{a.apagar}.json"
        if not man.exists():
            raise SystemExit(f"sem manifesto {man}")
        n = 0
        for it in json.loads(man.read_text(encoding="utf-8"))["itens"]:
            for ext in ("pdf", "html", "txt"):
                f = pasta / f"{it['id']}.{ext}"
                if f.exists():
                    f.unlink()
                    n += 1
        man.unlink()
        print(f"{n} arquivo(s) do lote {a.apagar} apagado(s) da pasta temporária")
        return 0
    if not a.rotulo or not (a.entrada or a.url):
        ap.error("--rotulo e --entrada ou --url")
    alvos: list[tuple[str, str]] = []
    entradas: dict[str, dict] = {}
    for en in filter(None, a.entrada.split(",")):
        e = carregar_json(raiz / "entrada" / f"{en.strip()}.json")
        alvos.append((e["id"], e["url_ou_arquivo"]))
        entradas[e["id"]] = e
    for u in a.url:
        rot, _, url = u.partition("=")
        alvos.append((rot, url))
    ex = Execucao("script", f"leitura das Fontes do lote {a.rotulo} ({VERSAO})", simular=bool(a.fixtures))
    cli = Cliente(fixtures=a.fixtures, raiz=barreiras)  # os termos de uso barram antes do robots.txt (insumo 52)
    copias = CopiaArquivada(fixtures=a.fixtures, raiz=barreiras)
    itens = []
    for rot, url in alvos:
        it = ler(cli, rot, url, pasta, a.max_mb)
        it.setdefault("via", "direto")
        if not it["caracteres"]:
            if m := copias.motivo_para_nao(it, entradas.get(rot)):
                it["copia"] = f"não consultada: {m}"
            else:
                it = copias.ler(cli, it, pasta, a.max_mb)
        itens.append(it)
    (pasta / f"lote-{a.rotulo}.json").write_text(json.dumps(
        {"lote": a.rotulo, "versao": VERSAO, "execucao": ex.id, "itens": itens}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    sem = [i for i in itens if not i["caracteres"]]
    linhas_faltas = dizer_faltas(itens, entradas, raiz, ex, simular=bool(a.fixtures))
    ex.acoes.append(f"leu {len(itens)} item(ns) pelo cliente da coleta (robots.txt, robô identificado, 1 pedido/s)")
    ex.resultados.append(f"{len(itens) - len(sem)} com texto ({sum(1 for i in itens if i['tipo'] == 'pdf')} PDF); "
                         f"{len(sem)} sem texto; pasta temporária fora do Git")
    ex.olhado = [f"{i['id']}: {i['pdf'] or i['pagina']} ({i['tipo'] or 'sem texto'}, {i['paginas']} p.)" for i in itens]
    ex.fora = [f"{i['id']}: {i['erro']}" for i in itens if i["erro"]] + [
        f"{cli.pedidos + copias.cli.pedidos} pedidos HTTP no total ({copias.cli.pedidos} ao Internet Archive), robots.txt incluídos; o texto integral não entra no Git"]
    ex.erros = [f"{i['id']}: {i['erro']}" for i in sem]
    ex.resultados += linhas_faltas
    avisos = [f"{i['id']}: caracteres trocados no texto extraído ({', '.join(i['caracteres_trocados'][:3])}): "
              "o trecho daqui não se localiza onde há troca (insumo 69)" for i in itens if i.get("caracteres_trocados")]
    ex.fora += avisos
    print(ex.gravar_log() if not a.fixtures else "teste com respostas gravadas: log não gravado")
    for i in itens:
        via = i["via"] + (f" (PDF via {i['via_pdf']})" if i.get("via_pdf") else "")
        print(f"{i['id']}\t{i['tipo']}\t{i['paginas']} p.\t{i['caracteres']} car.\t{via}\t{i['erro'] or ''}\t{i.get('copia', '')}")
    for x in avisos + linhas_faltas:
        print(x)
    print(f"manifesto: {pasta / ('lote-' + a.rotulo + '.json')}")
    return 2 if sem else 0


if __name__ == "__main__":
    sys.exit(main())
