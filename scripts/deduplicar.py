"""Uma Entrada por item (l. 435): a deduplicação de `entrada/` pelo identificador do item.

A chave é o identificador: DOI, handle ou o ID na fonte, nessa ordem (doi:<DOI>, hdl:<handle>,
<ambiente>:<ID>). Um handle só vale como chave global quando é resolvível no hdl.handle.net, ou
quando tem prefixo do Handle System (com ponto, como 20.500.12733, ou de 4 algarismos ou mais), diferente do 123456789 (o prefixo de exemplo do DSpace, que muitos
repositórios mantêm); senão, a chave é a do ambiente com o handle local e o repositório
(<ambiente>:<host>/handle/<handle>, sem porta nem www.: dois registros da BDTD que apontam para o mesmo
handle num espelho do repositório são o mesmo item) e, sem handle, o ID na fonte. Quando várias Consultas acham o mesmo item, a
Entrada é uma só, com todos os Recortes de origem; o rendimento de cada Consulta (itens achados e
descobertas, isto é, itens que ela achou primeiro) sai das Entradas. A Entrada não guarda autoria
(l. 596).

Depois do K-108b (D-045), o item que não segue na pré-triagem fica só como pegada
(`ambientes/pegadas/`): os EN-nnnn que as pegadas guardam contam como usados (um ID nunca se
reaproveita), e o item que reabre volta com o mesmo EN-nnnn. `--conferir` reprova também a pegada que
aponta para uma Entrada de outro identificador e a Entrada de trabalho sem a pegada do seu Recorte.

**Retirada (l. 585; insumo 49, deduplicacao-0.3):** a Entrada retirada guarda o identificador (a chave do
item), sem o conteúdo. A coleta seguinte não recria o item: o `Indice` guarda as chaves retiradas, e
`registrar()` devolve o EN-nnnn retirado, sem Entrada nova; a Entrada fundida (`fundido_em`) leva a chave
à Entrada em que foi fundida. `--conferir` reprova a Entrada ativa que recria um item retirado.

Uso como biblioteca (recorte.py, assistido.py, entrada_link.py): chave(), Indice, registrar().
Uso como script:
    python scripts/deduplicar.py --conferir [--raiz <pasta>]   # reprova (código 1) se houver duplicata
    python scripts/deduplicar.py --rendimento [--raiz <pasta>]  # itens e descobertas por Consulta
"""
from __future__ import annotations

import argparse
import re
import sys
import urllib.parse
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_esquema, carregar_json, validar_objeto  # noqa: E402
from _acervo import proximo_id  # noqa: E402
from _coleta import gravar_json  # noqa: E402
from guarda import Pegadas  # noqa: E402

VERSAO = "deduplicacao-0.3"
PROTECAO_PADRAO = {
    "licenca": "não conferido", "consentimento": "não se aplica", "restricao_comunitaria": "nenhuma conhecida",
    "precisao_lugar": "não se aplica", "dado_sensivel": False, "crianca_ou_adolescente": False,
    "pedido_de_retirada": "nenhum",
}
RE_DOI = re.compile(r"(10\.\d{4,9}/[^\s?#]+)", re.I)  # sem a query nem o fragmento do link (A-006)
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
        if "hdl.handle.net/" in u or global_:  # prefixos curtos (1, 2...) são locais do DSpace (A-005)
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
        self.retirados: dict[str, str] = {}  # identificador → EN-nnnn da Entrada retirada (insumo 49)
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
        return self.por_url.get(normalizar_url(url))  # o mesmo link é o mesmo item, com ou sem chave (A-007)

    def retirado(self, identificador: str | None) -> str | None:
        """O EN-nnnn da Entrada retirada com esta chave, se houver: o item não volta pela coleta (insumo 49)."""
        return self.retirados.get(identificador) if identificador else None


def registrar(ind: Indice, *, identificador: str | None, url: str, canal: str, origem: dict,
              ambiente: str | None = None, recorte: str | None = None, localizador: str | None = None,
              nota: str | None = None, gravar: bool = True, id_: str | None = None,
              extra: dict | None = None, mesmo_item_pela_pegada: bool = False) -> tuple[str, bool]:
    """Grava a Entrada do item ou acrescenta o Recorte à que já existe. Devolve (id, nova?).
    Sem identificador (link trazido sem DOI, handle nem ambiente), a chave é o próprio link.
    `id_` reabre um item com o EN-nnnn que a pegada guardava; `extra` traz o título, o ano, a
    pré-triagem e a citação curta do resumo (D-045). O item retirado não volta: devolve o EN-nnnn
    retirado, sem Entrada nova nem Recorte acrescentado (insumo 49)."""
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
        raise ValueError(f"{id_} já é de outro item: só se reabre com o EN-nnnn da pegada do mesmo identificador (A-001)")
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
    e["nota"] = nota or ("a marca de aviso, saúde ou política é posta na triagem (bloco 7); "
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
    """A Entrada ativa com a chave de um item retirado é o item que voltou pela coleta (insumo 49)."""
    return [f"{e['id']} recria o item retirado {ind.retirados[k]} ({k})"
            for k, (_, e) in sorted(ind.por_chave.items()) if k in ind.retirados]


def conferir_pegadas(ind: Indice) -> list[str]:
    """A pegada e a Entrada contam a mesma história: o EN-nnnn de um identificador é sempre o mesmo, e
    a Entrada de trabalho com Recortes tem a pegada de cada um deles (quando o Recorte já tem pegadas)."""
    erros, en_de = [], {}
    por_id = {x["id"]: x for _, x in [*ind.por_chave.values(), *ind.por_url.values()]}
    ids_entradas = set(por_id)

    def pelo_link(en: str, p: dict) -> bool:  # outro registro do mesmo item, achado pelo link (A-007)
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
            if p["triagem"] == "segue" and not e and en not in ids_entradas:  # achada pelo link vale (A-007)
                erros.append(f"pegada 'segue' de {p['identificador']} em {rc} sem a Entrada {en}")
    for k, (_, e) in ind.por_chave.items():
        for rc in e.get("recortes", []):
            # a pegada pode vir de outro registro do mesmo item, achado pelo link (A-007): ela aponta a Entrada
            if rc in ind.pegadas.por_recorte and not ind.pegadas.tem(rc, k) and not any(
                    p.get("entrada") == e["id"] for p in ind.pegadas.por_recorte[rc]):
                erros.append(f"{e['id']} sem pegada em {rc}")
    return erros


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--conferir", action="store_true")
    ap.add_argument("--rendimento", action="store_true")
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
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
