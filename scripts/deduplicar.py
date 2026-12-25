"""Uma Entrada por item: a deduplicação de `entrada/` pelo identificador do item.

A chave é o identificador: DOI, handle ou o ID na fonte, nessa ordem (doi:<DOI>, hdl:<handle>,
<ambiente>:<ID>). Um handle só vale como chave global quando é resolvível no hdl.handle.net, ou
quando tem prefixo do Handle System (com ponto, como 20.500.12733, ou de 4 algarismos ou mais), diferente do 123456789 (o prefixo de exemplo do DSpace, que muitos
repositórios mantêm); senão, a chave é a do ambiente com o handle local e o repositório
(<ambiente>:<host>/handle/<handle>, sem porta nem www.: dois registros da BDTD que apontam para o mesmo
handle num espelho do repositório são o mesmo item) e, sem handle, o ID na fonte. Quando várias Consultas acham o mesmo item, a
Entrada é uma só, com todos os Recortes de origem; o rendimento de cada Consulta (itens achados e
descobertas, isto é, itens que ela achou primeiro) sai das Entradas. A Entrada não guarda autoria.

O item que não segue na pré-triagem fica só como pegada
(`ambientes/pegadas/`): os EN-nnnn que as pegadas guardam contam como usados (um ID nunca se
reaproveita), e o item que reabre volta com o mesmo EN-nnnn. `--conferir` reprova também a pegada que
aponta para uma Entrada de outro identificador e a Entrada de trabalho sem a pegada do seu Recorte.

**Retirada (deduplicacao-0.3):** a Entrada retirada guarda o identificador (a chave do
item), sem o conteúdo. A coleta seguinte não recria o item: o `Indice` guarda as chaves retiradas, e
`registrar` devolve o EN-nnnn retirado, sem Entrada nova; a Entrada fundida (`fundido_em`) leva a chave
à Entrada em que foi fundida. `--conferir` reprova a Entrada ativa que recria um item retirado.

**A origem e a quase cópia, pelo texto (`--fontes`):** compara o texto das obras lidas, sem caixa, acento, pontuação nem
marca de página, em janelas de palavras seguidas. Com o mínimo de janelas iguais, as duas obras têm a mesma origem: a mais
nova ganha a prova "texto igual" na linhagem, e as duas contam uma vez em μ e λ. A obra que tem quase todo o seu texto em
outra é quase cópia: fica só com os metadados e o link (`retirado`), aponta para a principal (`fundido_em`) e não conta. Os
limites são o valor origem_por_texto do registro. O script só acrescenta a ligação que falta: a origem que a fonte declara
e a dúvida marcada ficam como estão. Fica fora, e é dita, a Fonte sem texto lido e a de que só se leu a página do
repositório, que repete o texto do próprio repositório em todas as obras. Os textos lidos ficam fora do Git.

Uso como biblioteca (recorte.py, assistido.py, entrada_link.py): chave, Indice, registrar.
Uso como script:
    python scripts/deduplicar.py --conferir [--raiz <pasta>]   # reprova (código 1) se houver duplicata
    python scripts/deduplicar.py --rendimento [--raiz <pasta>]  # itens e descobertas por Consulta
    python scripts/deduplicar.py --fontes <pasta dos textos> [<outra>...] [--gravar] [--raiz <pasta>]
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
import urllib.parse
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_esquema, carregar_json, carregar_valores, validar_objeto  # noqa: E402
from _acervo import carregar_acervo, montar_linhagem, proximo_id  # noqa: E402
from calcular_mu_lambda import calcular, linhagens  # noqa: E402
from _coleta import gravar_json  # noqa: E402
from guarda import Pegadas  # noqa: E402
from procurar_dado_pessoal import achar  # noqa: E402

VERSAO = "deduplicacao-0.3"
TEXTO = carregar_valores()["valores"]["origem_por_texto"]["valor"]
PROTECAO_PADRAO = {
    "licenca": "não conferido", "consentimento": "não se aplica", "restricao_comunitaria": "nenhuma conhecida",
    "precisao_lugar": "não se aplica", "dado_sensivel": False, "crianca_ou_adolescente": False,
    "pedido_de_retirada": "nenhum",
}
RE_DOI = re.compile(r"(10\.\d{4,9}/[^\s?#]+)", re.I)  # sem a query nem o fragmento do link
RE_HANDLE = re.compile(r"(?:hdl\.handle\.net/|/handle/)([^/?#\s]+/[^/?#\s]+)")


def chave(ambiente: str, id_fonte: str, urls: list[str] = (), doi: str | None = None) -> str:
    """O identificador do item: doi:, hdl: ou <ambiente>:<ID na fonte>."""
    if doi and (m := RE_DOI.search(doi)):
        return "doi:" + m.group(1).rstrip(".").lower()
    for u in urls:
        if "doi.org/" in u and (m := RE_DOI.search(urllib.parse.unquote(u))):
            return "doi:" + m.group(1).rstrip(".").lower()
    for u in urls:
        m = RE_HANDLE.search(u)
        if not m:
            continue
        h = m.group(1)
        prefixo_h = h.split("/")[0]
        global_ = prefixo_h.replace(".", "").isdigit() and ("." in prefixo_h or len(prefixo_h) >= 4) and prefixo_h != "123456789"
        if "hdl.handle.net/" in u or global_:  # prefixos curtos (1, 2...) são locais do DSpace
            return "hdl:" + h
    for u in urls:  # handle local: o item é o handle naquele repositório (host sem porta nem www.)
        if m := RE_HANDLE.search(u):
            host = urllib.parse.urlsplit(u).hostname or ""
            return f"{ambiente}:{host.removeprefix('www.')}/handle/{m.group(1)}"
    return f"{ambiente}:{re.sub(r'\s', '_', str(id_fonte))}"  # ID com espaço (Oasisbr: "ICESP - 2_..."; 08/11)


def normalizar_url(u: str) -> str:
    return u.strip().rstrip("/").replace("http://", "https://", 1).lower()


class Indice:
    """As Entradas de `entrada/`, por identificador e, sem ele, pelo link (normalizado)."""

    def __init__(self, raiz: Path = RAIZ):
        self.pasta = raiz / "entrada"
        self.por_chave: dict[str, tuple[Path, dict]] = {}
        self.por_url: dict[str, tuple[Path, dict]] = {}
        self.ids: set[str] = set()
        self.duplicatas: list[str] = []
        self.retirados: dict[str, str] = {}  # identificador → EN-nnnn da Entrada retirada
        self.fundidos: dict[str, str] = {}  # identificador → EN-nnnn em que a Entrada foi fundida
        if self.pasta.exists():
            for arq in sorted(self.pasta.glob("*.json")):
                self._por(arq, carregar_json(arq))
        self.pegadas = Pegadas(raiz)
        self.ids |= self.pegadas.ens  # o EN-nnnn de um item que ficou só como pegada não se reaproveita

    def _por(self, arq: Path, e: dict) -> None:
        self.ids.add(e["id"])
        if e.get("retirado"):
            if k := e.get("identificador"):
                if e.get("fundido_em"):
                    self.fundidos[k] = e["fundido_em"]
                else:
                    self.retirados[k] = e["id"]
            return
        k = e.get("identificador")
        if k:
            if k in self.por_chave:
                self.duplicatas.append(f"{k}: {self.por_chave[k][1]['id']} e {e['id']}")
            else:
                self.por_chave[k] = (arq, e)
        self.por_url.setdefault(normalizar_url(e["url_ou_arquivo"]), (arq, e))

    def achar(self, identificador: str | None, url: str) -> tuple[Path, dict] | None:
        if identificador and identificador in self.por_chave:
            return self.por_chave[identificador]
        if identificador and (alvo := self.fundidos.get(identificador)):  # a Entrada fundida leva à outra
            if achada := next(((a, x) for a, x in [*self.por_chave.values(), *self.por_url.values()] if x["id"] == alvo), None):
                return achada
        return self.por_url.get(normalizar_url(url))  # o mesmo link é o mesmo item, com ou sem chave

    def retirado(self, identificador: str | None) -> str | None:
        """O EN-nnnn da Entrada retirada com esta chave, se houver: o item não volta pela coleta."""
        return self.retirados.get(identificador) if identificador else None


def registrar(ind: Indice, *, identificador: str | None, url: str, canal: str, origem: dict,
              ambiente: str | None = None, recorte: str | None = None, localizador: str | None = None,
              nota: str | None = None, gravar: bool = True, id_: str | None = None,
              extra: dict | None = None, mesmo_item_pela_pegada: bool = False) -> tuple[str, bool]:
    """Grava a Entrada do item ou acrescenta o Recorte à que já existe. Devolve (id, nova?).
    Sem identificador (link trazido sem DOI, handle nem ambiente), a chave é o próprio link.
    `id_` reabre um item com o EN-nnnn que a pegada guardava; `extra` traz o título, o ano, a
    pré-triagem e a citação curta do resumo. O item retirado não volta: devolve o EN-nnnn
    retirado, sem Entrada nova nem Recorte acrescentado."""
    if en_retirado := ind.retirado(identificador):
        return en_retirado, False
    if achada := ind.achar(identificador, url):
        arq, e = achada
        if identificador and identificador not in ind.por_chave:
            # achada pelo link com outra chave (agregador como o Oasisbr, 08/11): a chave vira apelido na
            # memória da rodada, e o outro registro do mesmo item, por outro link, acha a mesma Entrada
            ind.por_chave[identificador] = achada
        if recorte and recorte not in e.setdefault("recortes", []):
            e["recortes"].append(recorte)
            if gravar:
                gravar_json(arq, e)
        return e["id"], False
    em_entrada = id_ and any(e["id"] == id_ for _, e in ind.por_chave.values())
    if mesmo_item_pela_pegada and em_entrada and ind.pegadas.en_por_identificador.get(identificador or "") == id_:
        # na coleta: a pegada desta chave já aponta a Entrada achada antes pelo link (agregador como o Oasisbr;
        # rodadas de 09 a 11/11): é o mesmo item, e o Recorte se acrescenta a ela
        arq, e = next((a, x) for a, x in ind.por_chave.values() if x["id"] == id_)
        if identificador:
            ind.por_chave.setdefault(identificador, (arq, e))
        if recorte and recorte not in e.setdefault("recortes", []):
            e["recortes"].append(recorte)
            if gravar:
                gravar_json(arq, e)
        return e["id"], False
    if id_ and (em_entrada or (id_ in ind.ids and ind.pegadas.en_por_identificador.get(identificador or "") != id_)):
        raise ValueError(f"{id_} já é de outro item: só se reabre com o EN-nnnn da pegada do mesmo identificador")
    e = {"id": id_ or proximo_id("EN", ind.ids), "canal": canal}
    if ambiente:
        e["ambiente"] = ambiente
    if recorte:
        e["recortes"] = [recorte]
    e.update(data_entrada=date.today().isoformat(), url_ou_arquivo=url)
    if identificador:
        e["identificador"] = identificador
    if localizador:
        e["localizador"] = localizador
    for k, v in (extra or {}).items():
        if v not in (None, ""):
            e[k] = v
    e.update(estado="bruto", sustenta_aviso_saude_politica=False, protecao=dict(PROTECAO_PADRAO))
    e["nota"] = nota or ("a marca de aviso, saúde ou política é posta na triagem; "
                         "licença e proteção a conferir na triagem")
    e["origem_registro"] = origem
    erros = validar_objeto(e, carregar_esquema("entrada"))
    if erros:
        raise ValueError(f"Entrada inválida: {'; '.join(erros)}")
    arq = ind.pasta / f"{e['id']}.json"
    if gravar:
        gravar_json(arq, e)
    ind._por(arq, e)
    return e["id"], True


def rendimento(raiz: Path) -> dict[str, dict[str, int]]:
    """Por Consulta: itens achados e descobertas (o primeiro Recorte da Entrada é o da descoberta)."""
    consulta_do = {}
    pasta = raiz / "ambientes" / "recortes"
    if pasta.exists():
        for arq in pasta.glob("*.json"):
            r = carregar_json(arq)
            consulta_do[r["id"]] = r.get("consulta", "?")
    saida: dict[str, dict[str, int]] = {}
    for _, e in Indice(raiz).por_chave.values():
        cons = [consulta_do.get(r, "?") for r in e.get("recortes", [])]
        for i, c in enumerate(dict.fromkeys(cons)):
            d = saida.setdefault(c, {"itens": 0, "descobertas": 0})
            d["itens"] += 1
            d["descobertas"] += 1 if i == 0 else 0
    return saida


def conferir_retirados(ind: Indice) -> list[str]:
    """A Entrada ativa com a chave de um item retirado é o item que voltou pela coleta."""
    return [f"{e['id']} recria o item retirado {ind.retirados[k]} ({k})"
            for k, (_, e) in sorted(ind.por_chave.items()) if k in ind.retirados]


def conferir_pegadas(ind: Indice) -> list[str]:
    """A pegada e a Entrada contam a mesma história: o EN-nnnn de um identificador é sempre o mesmo, e
    a Entrada de trabalho com Recortes tem a pegada de cada um deles (quando o Recorte já tem pegadas)."""
    erros, en_de = [], {}
    por_id = {x["id"]: x for _, x in [*ind.por_chave.values(), *ind.por_url.values()]}
    ids_entradas = set(por_id)

    def pelo_link(en: str, p: dict) -> bool:  # outro registro do mesmo item, achado pelo link
        x = por_id.get(en)
        return bool(x) and normalizar_url(p.get("link") or "") == normalizar_url(x["url_ou_arquivo"])

    for rc, linhas in ind.pegadas.por_recorte.items():
        for p in linhas:
            en = p.get("entrada")
            if not en:
                continue
            if en_de.setdefault(en, p["identificador"]) != p["identificador"] and not pelo_link(en, p):
                erros.append(f"{en} em pegadas de dois identificadores ({en_de[en]} e {p['identificador']})")
            e = ind.por_chave.get(p["identificador"])
            if e and e[1]["id"] != en:
                erros.append(f"pegada de {p['identificador']} em {rc} aponta {en}, e a Entrada é {e[1]['id']}")
            if p["triagem"] == "segue" and not e and en not in ids_entradas:  # achada pelo link vale
                erros.append(f"pegada 'segue' de {p['identificador']} em {rc} sem a Entrada {en}")
    for k, (_, e) in ind.por_chave.items():
        for rc in e.get("recortes", []):
            # a pegada pode vir de outro registro do mesmo item, achado pelo link: ela aponta a Entrada
            if rc in ind.pegadas.por_recorte and not ind.pegadas.tem(rc, k) and not any(
                    p.get("entrada") == e["id"] for p in ind.pegadas.por_recorte[rc]):
                erros.append(f"{e['id']} sem pegada em {rc}")
    return erros


# ---------- a origem pelo texto e a quase cópia ----------

RE_PALAVRA = re.compile(r"\[\[p\. (\d+)\]\]|[^\W_]+(?: ?-\s*[^\W_]+)*")


def palavras(texto: str) -> list[tuple[str, int, int, str | None]]:
    """As palavras do texto, sem caixa, acento, pontuação, hífen de quebra nem marca de página, com o lugar de cada
    uma no original: (palavra, início, fim, página)."""
    saida, pagina = [], None
    for m in RE_PALAVRA.finditer(texto):
        if m.group(1):
            pagina = m.group(1)
            continue
        w = "".join(c for c in unicodedata.normalize("NFKD", m.group(0).lower()) if c.isalnum())
        saida.append((w, m.start(), m.end(), pagina))
    return saida


class Obra:
    """O texto de uma obra em janelas de palavras seguidas."""

    def __init__(self, id_: str, ref: dict, texto: str):
        self.id, self.ref, self.texto = id_, ref, unicodedata.normalize("NFC", texto)  # a letra e o acento num sinal só
        self.palavras = palavras(self.texto)
        ws, n = [w for w, *_ in self.palavras], TEXTO["palavras_por_janela"]
        self.janelas = [hash(tuple(ws[k:k + n])) for k in range(len(ws) - n + 1)]
        self.conjunto = set(self.janelas)
        ano = re.search(r"\d{4}", str(ref.get("ano", "")))
        self.ano = int(ano.group()) if ano else None

    def parte_em(self, outra: "Obra") -> float:
        return len(self.conjunto & outra.conjunto) / len(self.conjunto) if self.conjunto else 0.0

    def passagem(self, outra: "Obra") -> tuple[str, str]:
        """(trecho, localizador) da maior passagem que também está na outra, cortada no tamanho da citação da prova.
        O trecho com dado pessoal não serve de prova: vale a passagem seguinte."""
        trechos, ini = [], None
        for k, j in enumerate([*self.janelas, None]):
            if j in outra.conjunto:
                ini = k if ini is None else ini
            elif ini is not None:
                trechos.append((k - ini, ini))
                ini = None
        for tamanho, ini in sorted(trechos, key=lambda t: (-t[0], t[1])):
            fim = min(ini + tamanho + TEXTO["palavras_por_janela"] - 1, ini + TEXTO["palavras_na_prova"]) - 1
            _, a, _, pagina = self.palavras[ini]
            trecho = re.sub(r"\s+", " ", re.sub(r"\[\[p\. \d+\]\]", " ", self.texto[a:self.palavras[fim][2] + 1])).strip(" [")
            if not achar(trecho):
                return trecho, f"p. {pagina} do PDF" if pagina else "texto lido (sem número de página)"
        return "", ""


def texto_da_obra(en: str, pastas: list[Path]) -> tuple[str | None, str]:
    """(texto, "") ou (None, por que fica fora). Só vale o texto da obra: a página do repositório sobre a obra (HTML com
    os metadados dela) repete o texto do próprio repositório em todas as obras, e não se compara."""
    from ler_fonte import analisar
    for p in pastas:
        txt, pagina = p / f"{en}.txt", p / f"{en}.html"
        if not txt.exists():
            continue
        if not (p / f"{en}.pdf").exists() and pagina.exists() and analisar(pagina.read_text(encoding="utf-8", errors="replace")).metas_obra:
            return None, "só a página do repositório foi lida, não a obra"
        return txt.read_text(encoding="utf-8", errors="replace"), ""
    return None, "sem texto nas pastas dadas"


def mais_nova(a: Obra, b: Obra) -> tuple[Obra, Obra]:
    """(a que tira, a de que se tira): a mais nova tira da mais antiga; sem ano que decida, a que tem a maior parte do seu
    texto na outra."""
    if a.ano and b.ano and a.ano != b.ano:
        return (a, b) if a.ano > b.ano else (b, a)
    return (a, b) if (a.parte_em(b), a.id) > (b.parte_em(a), b.id) else (b, a)


def quase_copias(obras: list[Obra]) -> dict[str, str]:
    """Obra → a principal, para a que tem no texto de outra a parte do limite ou mais. Quando cada uma está na outra, sai
    a mais nova; quando só uma está contida na outra, sai a contida."""
    limite, minimo, copia = TEXTO["parte_quase_copia"], TEXTO["janelas_mesma_origem"], {}
    for x in sorted(obras, key=lambda o: (-(o.ano or 0), len(o.janelas), o.id)):
        alvos = [(x.parte_em(y), y.id) for y in obras
                 if y is not x and y.id not in copia and len(x.conjunto & y.conjunto) >= minimo and x.parte_em(y) >= limite
                 and (y.parte_em(x) < limite or mais_nova(x, y)[0] is x)]
        if alvos:
            copia[x.id] = max(alvos)[1]
    for x in copia:  # a principal que também é cópia leva à dela
        while copia[x] in copia:
            copia[x] = copia[copia[x]]
    return copia


CAMPOS_DA_COPIA = ("id", "referencia", "data_fonte", "url", "entrada", "deriva_de", "linhagem", "origem_registro")


def comparar_fontes(raiz: Path, pastas: list[Path], gravar: bool) -> int:
    """A origem e a quase cópia pelo texto das obras. Só escreve a ligação que falta: a origem já provada e a dúvida
    ficam como estão."""
    indice, onde, erros = carregar_acervo(raiz)
    if erros:
        print("\n".join(erros))
        return 1
    antes = calcular(indice)
    fontes = {i: r for i, r in indice.items() if i.startswith("FO-") and not r.get("retirado")}
    obras, versao = [], TEXTO["versao_regra"]
    com_fonte = {r.get("entrada") for i, r in indice.items() if i.startswith("FO-")}
    novas = {f.stem for p in pastas for f in p.glob("EN-*.txt")} - com_fonte  # lidas e ainda sem Fonte: só se avisa
    for i, r in [*sorted(fontes.items()), *((en, indice[en]) for en in sorted(novas) if en in indice)]:
        texto, por_que = texto_da_obra(r.get("entrada", i), pastas)
        if texto is None:
            print(f"fora: {i} ({por_que})")
        else:
            obras.append(Obra(i, r.get("referencia") or {"titulo": r.get("titulo", ""), "ano": r.get("ano", "")}, texto))
    print(f"{versao}: {len(obras)} obra(s) comparada(s), {len(fontes) - sum(o.id in fontes for o in obras)} Fonte(s) fora")
    pares = [(len(a.conjunto & b.conjunto), a, b) for k, a in enumerate(obras) for b in obras[k + 1:]]
    pares = sorted((p for p in pares if p[0]), key=lambda p: (-p[0], p[1].id, p[2].id))
    mudou: set[str] = set()
    for n, a, b in pares:
        nova, velha = mais_nova(a, b)
        dito = f"{nova.id} e {velha.id}: {n} janelas iguais, {nova.parte_em(velha):.0%} de {nova.id} e {velha.parte_em(nova):.0%} de {velha.id}"
        lin = linhagens(indice)
        ligadas = a.id in lin and lin[a.id] == lin.get(b.id)
        if n < TEXTO["janelas_mesma_origem"]:
            if 2 * n >= TEXTO["janelas_mesma_origem"]:  # perto do limite: fica à vista
                print(f"abaixo do limite, {'já ligadas por outra prova, que fica' if ligadas else 'separadas'}: {dito}")
            continue
        if not {a.id, b.id} <= set(fontes):
            print(f"mesma origem (ainda sem Fonte): {dito}")
            continue
        if ligadas:
            print(f"mesma origem, já ligadas: {dito}")
            continue
        trecho, onde_esta = nova.passagem(velha)
        ref = velha.ref
        r = fontes[nova.id]
        r["deriva_de"], r["linhagem"] = montar_linhagem([{
            "obra": f"{'; '.join(ref.get('autores') or [ref['instituicao']])}. {ref['titulo']}, {ref['ano']}", "fonte": velha.id,
            "trecho": trecho or f"{n} janelas iguais (a passagem traz dado pessoal e fica fora)",
            "localizador": onde_esta or "texto lido", "como": "texto igual"}], r)
        mudou.add(nova.id)
        print(f"mesma origem, ligação nova: {dito}")
    partes = [(x.parte_em(y), x.id, y.id) for _, a, b in pares for x, y in ((a, b), (b, a))]
    if partes:
        p, x, y = max(partes)
        print(f"maior parte repetida: {p:.0%} de {x} está em {y}; a quase cópia começa em {TEXTO['parte_quase_copia']:.0%}")
    por_id = {o.id: o for o in obras}
    for x, y in sorted(quase_copias(obras).items()):
        parte = f"{por_id[x].parte_em(por_id[y]):.0%} do texto está em {y}"
        if x not in fontes:
            print(f"quase cópia (ainda sem Fonte): {x}: {parte}; não se extrai: vale a principal")
            continue
        evs = [i for i, r in indice.items() if i.startswith("EV-") and indice.get(r.get("trecho"), {}).get("fonte") == x and not r.get("retirado")]
        r = fontes[x]
        copia = {k: r[k] for k in CAMPOS_DA_COPIA if k in r} | {"retirado": True, "fundido_em": y, "nota": f"quase cópia: {parte} ({versao})"}
        r.clear()
        r.update(copia)
        mudou.add(x)
        print(f"quase cópia: {x}: {parte}; fica só com os metadados e o link, e {len(evs)} Evidência(s) dela saem da conta")
    depois = calcular(indice)
    trocas = [i for i in sorted(antes) if any(antes[i][k] != depois[i][k] for k in ("mu", "lambda", "estado", "tensao_interna"))]
    for i in trocas:
        a, d = antes[i], depois[i]
        print(f"{i}: μ {a['mu']} → {d['mu']}, λ {a['lambda']} → {d['lambda']}, {a['estado']} → {d['estado']}")
    print(f"{versao}: {len(mudou)} Fonte(s) {'mudada(s)' if gravar else 'a mudar (sem --gravar, nada se escreve)'}; "
          f"{len(trocas)} grau(s) {'a regravar com calcular_mu_lambda.py --gravar' if trocas else 'mudam'}")
    if gravar:
        for i in sorted(mudou):
            if e := validar_objeto(indice[i], carregar_esquema("fonte")):
                raise SystemExit(f"{i} inválida, nada gravado dela: {'; '.join(e)}")
            gravar_json(onde[i][0], indice[i])
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--conferir", action="store_true")
    ap.add_argument("--rendimento", action="store_true")
    ap.add_argument("--fontes", type=Path, nargs="+", metavar="PASTA", help="compara o texto das obras lidas nestas pastas")
    ap.add_argument("--gravar", action="store_true", help="com --fontes, grava as ligações que faltam e as quase cópias")
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    if a.fontes:
        return comparar_fontes(raiz, a.fontes, a.gravar)
    ind = Indice(raiz)
    if a.rendimento:
        for c, d in sorted(rendimento(raiz).items()):
            print(f"{c}: {d['itens']} itens, {d['descobertas']} descobertas")
    for d in ind.duplicatas + conferir_pegadas(ind):
        print("DUPLICATA", d)
    for d in conferir_retirados(ind):
        print("RETIRADO", d)
    print(f"{VERSAO}: {len(ind.por_chave)} Entradas com identificador; "
          f"{'sem duplicata' if not ind.duplicatas else f'{len(ind.duplicatas)} duplicata(s)'}")
    print(f"{VERSAO}: {ind.pegadas.total()} pegada(s) em {len(ind.pegadas.por_recorte)} Recorte(s)")
    if ind.retirados or ind.fundidos:
        print(f"{VERSAO}: {len(ind.retirados)} item(ns) retirado(s) e {len(ind.fundidos)} fundido(s) guardam a chave")
    return 1 if a.conferir and (ind.duplicatas or conferir_pegadas(ind) or conferir_retirados(ind)) else 0


if __name__ == "__main__":
    sys.exit(main())
