"""Recorte (l. 427, 432): roda um ambiente × Consulta × período pelo adaptador do protocolo e grava o
estado a cada página (cursor, total informado e visto, saturação, erros, próxima ação, teto).

- O adaptador vem de `ambientes/adaptadores.json` (uma linha por ambiente; l. 430). "assistido" não
  roda aqui: é a busca de Vicente, registrada por `scripts/assistido.py` (l. 429). A linha a que falta
  o endereço conferido (`falta_na_cfg` do adaptador, como no feed) não pede nada: código 1.
- **Pré-triagem por regra, na coleta** (D-045; `pretriagem.py`): todo item achado deixa a sua pegada
  no arquivo do Recorte (`ambientes/pegadas/RC-nnnn.jsonl`, uma linha por item; `guarda.py`). Segue
  para a Entrada (`deduplicar.py`: uma por item, com os Recortes de origem; l. 435) o item que já é
  Entrada ou que traz no título ou no resumo uma forma ou um descritor da Consulta ou, numa Consulta de
  Termo de insumo, uma palavra da família do insumo (regra pretriagem-0.2, insumo 58); o resto fica só
  como pegada, "fora do escopo pela regra", com a versão da regra, e reabre com o mesmo EN-nnnn, se
  tinha um, quando seguir.
- **Resposta saturada** (o total passa do limite da fonte): divide a janela do período em duas e
  repete; só a passada completa e não saturada conta como pegada. Ao estourar o teto de chamadas ou
  de divisões, salva o estado e registra a Falta "busca interrompida por teto" (l. 427, 432).
- **Página repetida** (a fonte devolve de novo a página anterior, como a BDTD depois do item 1.000 em
  24/10/2026): a página não conta, e a resposta é tratada como saturada, porque a fonte não entrega
  tudo o que informa; divide-se a janela, e só os Recortes divididos contam como pegada.
- **O teto de chamadas vale para a rodada inteira** (insumo 48): as Consultas da rodada repartem o
  teto, e cada janela dividida recebe a metade do que sobrou (a primeira, arredondado para cima; a
  segunda, o que a primeira não usou), nunca o teto inteiro.
- **Total desconhecido** (a fonte não informa): a Falta "total desconhecido", e o Recorte nunca
  fica "percorrido pela busca" (contrato do Recorte).
- **Falta de busca com tipo próprio** (insumos 45 e 55; `faltas_busca.py`): as duas Faltas acima nascem com
  o tipo `busca_incompleta` e o subtipo, e o caminho (a próxima ação do Recorte). Enquanto valem, são
  uma só por Recorte e subtipo: a rodada que bate no teto de novo mantém a aberta. Quando o Recorte se
  completa (ou a fonte passa a informar o total), a rodada encerra a Falta, com a trilha, sem apagá-la.
- **Item retirado** (insumo 49; `deduplicar.py`): o item cuja Entrada foi retirada fica só como pegada e
  não volta a ser Entrada.
- **Termos de uso** (D-042; insumo 52): o host cuja ficha registra a proibição expressa do acesso
  automatizado não recebe pedido nenhum; o Recorte guarda o erro, e nasce a Falta "fonte inacessível".
- **robots.txt ou proteção anti-robô:** nunca se contorna; o Recorte guarda o erro, a próxima ação
  é a via humana (modo assistido) e nasce a Falta "fonte inacessível" (l. 419).
- Um Recorte já percorrido roda de novo do começo (monitoramento): só o não visto vira Entrada nova.
- O alcance calculado vai ao log (D-030): Recortes previstos e rodados, páginas vistas e total
  informado, ambientes com erro.

Uso:
    python scripts/recorte.py --ambiente AM-0021 --consulta CO-0002[,CO-0001] [--periodo todo|1900-1950]
        [--teto-chamadas 50] [--teto-divisoes 4] [--fixtures <pasta>] [--gravar-fixtures <pasta>]
        [--raiz <pasta>] [--simular] [--entrada-ref "K-107 ..."]
Código 0 = rodou (mesmo com teto ou erro registrados no Recorte); 1 = erro de uso ou de contrato.
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_esquema, carregar_json, validar_objeto  # noqa: E402
from _acervo import carregar_acervo, proximo_id  # noqa: E402
from _coleta import BloqueioAntiRobo, BloqueioRobos, Cliente, Execucao, gravar_json  # noqa: E402
import adaptador_cursor  # noqa: E402
import adaptador_feed  # noqa: E402
import adaptador_oai  # noqa: E402
import adaptador_tainacan  # noqa: E402
import adaptador_vufind  # noqa: E402
import deduplicar  # noqa: E402
import faltas_busca  # noqa: E402
import pretriagem  # noqa: E402
from gerar_termo import formas  # noqa: E402

VERSAO = "recorte-0.4"
ADAPTADORES = {m.PROTOCOLO: m for m in (adaptador_vufind, adaptador_oai, adaptador_tainacan, adaptador_cursor, adaptador_feed)}
INICIO_PERIODO = 1900  # desde 1900 (propósito; §0)
FINAIS = ("percorrido pela busca", "lido por inteiro")


# --- configuração e registros ------------------------------------------------------------------
def carregar_cfg(raiz: Path, ambiente: str) -> dict:
    arq = raiz / "ambientes" / "adaptadores.json"
    cfg = carregar_json(arq).get(ambiente) if arq.exists() else None
    if not cfg:
        raise SystemExit(f"{ambiente}: sem linha em ambientes/adaptadores.json")
    return cfg


def ids_usados(raiz: Path, prefixo: str) -> set[str]:
    """IDs já usados: os do acervo e, para a Falta, também os citados na trilha (F-0001 a F-0003
    nasceram em trilhas/ antes do acervo). Um ID nunca se reaproveita (numeracao_id)."""
    ids = {i for i in carregar_acervo(raiz)[0] if i.startswith(prefixo + "-")}
    if prefixo == "F" and (raiz / "trilhas").exists():
        for arq in (raiz / "trilhas").rglob("*.json"):
            ids |= set(re.findall(r'"(F-[0-9]{4,})"', arq.read_text(encoding="utf-8", errors="replace")))
    return ids


class Registro:
    """O que a rodada grava: Recortes, Faltas e Entradas (estas pelo deduplicar.Indice)."""

    def __init__(self, raiz: Path, ex: Execucao, gravar: bool):
        self.raiz, self.ex, self.gravar = raiz, ex, gravar
        self.pasta_rc = raiz / "ambientes" / "recortes"
        self.recortes: dict[str, dict] = {}
        if self.pasta_rc.exists():
            for arq in self.pasta_rc.glob("*.json"):
                r = carregar_json(arq)
                self.recortes[r["id"]] = r
        self.faltas_ids = ids_usados(raiz, "F")
        self.indice = deduplicar.Indice(raiz)
        self.fora = 0  # itens que ficaram só como pegada, fora do escopo pela regra (D-045)
        self.retirados = 0  # itens de Entrada retirada, que ficaram só como pegada (insumo 49)
        self.faltas = faltas_busca.carregar(raiz)  # as Faltas do acervo, para achar a Falta de busca aberta

    def salvar(self, r: dict) -> None:
        erros = validar_objeto(r, carregar_esquema("recorte"))
        if erros:
            raise SystemExit(f"{r['id']}: Recorte inválido: {'; '.join(erros)}")
        self.recortes[r["id"]] = r
        if self.gravar:
            gravar_json(self.pasta_rc / f"{r['id']}.json", r)
        saida = f"ambientes/recortes/{r['id']}.json"
        if saida not in self.ex.saidas:
            self.ex.saidas.append(saida)

    def falta(self, tipo: str, o_que: str, por_que: str, onde: list[str], subtipo: str | None = None,
              caminho: str | None = None) -> str:
        if subtipo:  # a Falta de busca é uma só por Recorte e subtipo enquanto vale (insumo 55)
            for fid, (_, f) in self.faltas.items():
                if (f.get("tipo") == faltas_busca.TIPO and f.get("subtipo_busca") == subtipo and faltas_busca.aberta(f)
                        and faltas_busca.recorte_de(f) == onde[0]):
                    self.ex.resultados.append(f"{fid}: segue aberta: {f['o_que_falta']} [{tipo}: {subtipo}]")
                    return fid
        f = {"id": proximo_id("F", self.faltas_ids), "tipo": tipo, "o_que_falta": o_que, "por_que": por_que,
             "onde_aparece": onde, "criada_por": f"scripts/recorte.py ({self.ex.id})",
             "data": date.today().isoformat()}
        if subtipo:
            f["subtipo_busca"] = subtipo
        if caminho:
            f["caminho"] = caminho
        erros = validar_objeto(f, carregar_esquema("falta"))
        if erros:
            raise SystemExit(f"Falta inválida: {'; '.join(erros)}")
        self.faltas_ids.add(f["id"])
        arq = self.raiz / "acervo" / "faltas" / f"{f['id']}.json"
        self.faltas[f["id"]] = (arq, f)
        if self.gravar:
            gravar_json(arq, f)
        self.ex.saidas.append(f"acervo/faltas/{f['id']}.json")
        self.ex.resultados.append(f"{f['id']}: {o_que}" + (f" [{tipo}: {subtipo}]" if subtipo else ""))
        return f["id"]

    def encerrar_buscas(self, r: dict) -> None:
        """Encerra, com a trilha, as Faltas de busca abertas que o estado do Recorte resolve (insumo 55)."""
        for fid, (arq, f) in list(self.faltas.items()):
            if f.get("tipo") != faltas_busca.TIPO or not faltas_busca.aberta(f) or faltas_busca.recorte_de(f) != r["id"]:
                continue
            if m := faltas_busca.resolve(f.get("subtipo_busca", ""), r):
                novo = faltas_busca.encerrar(f, m, f"scripts/recorte.py ({self.ex.id})")
                erros = validar_objeto(novo, carregar_esquema("falta"))
                if erros:
                    raise SystemExit(f"Falta inválida: {'; '.join(erros)}")
                self.faltas[fid] = (arq, novo)
                if self.gravar:
                    gravar_json(arq, novo)
                self.ex.saidas.append(f"acervo/faltas/{fid}.json")
                self.ex.decisoes.append({"item": fid, "decisao": "falta", "motivo": f"Falta de busca encerrada: {m} ({faltas_busca.VERSAO})"})
                self.ex.resultados.append(f"{fid}: encerrada: {m}")

    def recorte(self, ambiente: str, consulta: str, periodo: str, modo: str, teto: dict) -> dict:
        """O Recorte de ambiente × Consulta × período × modo: o que existe, ou um novo (sob demanda)."""
        for r in self.recortes.values():
            if (r.get("ambiente"), r.get("consulta"), r.get("periodo", "todo"), r.get("modo")) == (ambiente, consulta, periodo, modo) and not r.get("retirado"):
                r = dict(r)
                if r["estado"] in FINAIS:  # nova passada (monitoramento): do começo, só o não visto é novo
                    r.update(cursor=None, total_visto=0, estado="aberto")
                    r.pop("explicacao_total_visto", None)
                r["teto"] = teto
                return r
        novo = {"id": proximo_id("RC", set(self.recortes)), "ambiente": ambiente, "consulta": consulta,
                "periodo": periodo, "modo": modo, "cursor": None, "total_informado": None, "total_visto": 0,
                "saturacao": "nada visto ainda", "erros": [], "proxima_acao": "rodar a primeira página",
                "teto": teto, "estado": "aberto", "data": date.today().isoformat(),
                "origem_registro": self.ex.origem("scripts/recorte.py", VERSAO)}
        self.recortes[novo["id"]] = novo  # o id fica tomado já na criação
        return novo


# --- Consulta ------------------------------------------------------------------------------------
def carregar_consulta(raiz: Path, co: str) -> dict:
    return carregar_json(raiz / "ambientes" / "consultas" / f"{co}.json")


def modo_da(c: dict) -> str:
    return "descritores" if c["tipo"] == "só descritores" else "termo"


def formas_da(raiz: Path, c: dict) -> list[str]:
    fs = []
    for te in c.get("termos", []):
        arq = raiz / "acervo" / "termos" / f"{te}.json"
        if arq.exists():
            fs += formas(carregar_json(arq))
    fs += c.get("variantes", [])
    return list(dict.fromkeys(fs))


def traducao(raiz: Path, co: str, ambiente: str) -> dict:
    t = carregar_json(raiz / "ambientes" / "traducao-consultas.json").get(co, {}).get(ambiente)
    if not t:
        raise SystemExit(f"{co} × {ambiente}: sem tradução em ambientes/traducao-consultas.json")
    return t


# --- estado --------------------------------------------------------------------------------------
def anotar_pagina(r: dict, total, vistos: int, proximo, data: str) -> None:
    if total is not None or r.get("total_informado") is None:  # página sem total não apaga o já informado (A-002)
        r["total_informado"] = total
    r["total_visto"] = r.get("total_visto", 0) + vistos
    r["cursor"] = proximo
    r["estado"] = "em curso"
    r["data"] = data
    if total is not None and r["total_visto"] > total:
        r["explicacao_total_visto"] = ("a fonte mudou o total entre as páginas: o visto soma o que cada "
                                       "página trouxe")
    else:
        r.pop("explicacao_total_visto", None)


def fechar(reg: Registro, r: dict, *, acabou: bool, teto_estourado: str | None, erro: str | None,
           passageiro: bool = False) -> None:
    faltas = list(r.get("faltas", []))
    if erro and passageiro:  # HTTP 429, 5xx, resposta ilegível: não é barreira, repete-se (S-08)
        r["erros"] = r.get("erros", []) + [erro]
        r["proxima_acao"] = f"repetir mais tarde do cursor {r['cursor']!r}: erro da fonte, não barreira"
        r["saturacao"] = f"não exaurido: {r['total_visto']} visto(s) até o erro"
        if r["estado"] == "em curso" and r["cursor"] is None:
            r["estado"] = "aberto"
    elif erro:
        r["erros"] = r.get("erros", []) + [erro]
        r["proxima_acao"] = "via humana: busca assistida de Vicente (scripts/assistido.py); a via automática não se contorna"
        r["saturacao"] = f"não exaurido: {r['total_visto']} visto(s) até o erro"
        if r["estado"] == "em curso" and r["cursor"] is None:
            r["estado"] = "aberto"
        faltas.append(reg.falta("fonte_inacessivel", f"fonte inacessível pela via automática: {r['ambiente']} × {r['consulta']}",
                                erro, [r["id"], r["ambiente"]], caminho=r["proxima_acao"]))
    elif teto_estourado:
        r["estado"] = "interrompido por teto"
        r["saturacao"] = f"não exaurido: {r['total_visto']} de {r['total_informado'] if r['total_informado'] is not None else '?'} visto(s)"
        r["proxima_acao"] = f"retomar do cursor {r['cursor']!r} com teto novo" if r["cursor"] else "dividir a janela com teto novo"
        faltas.append(reg.falta(faltas_busca.TIPO, f"{faltas_busca.TETO}: {r['id']} ({r['ambiente']} × {r['consulta']}, {r.get('periodo', 'todo')})",
                                teto_estourado, [r["id"]], subtipo=faltas_busca.TETO, caminho=r["proxima_acao"]))
    elif acabou:
        if r["total_informado"] is None:
            r["estado"] = "em curso"
            r["saturacao"] = f"total desconhecido: {r['total_visto']} visto(s) até o fim da lista"
            r["proxima_acao"] = "repetir no monitoramento; o total não se conhece"
            nesta = [f for f in faltas if (x := reg.faltas.get(f)) and x[1].get("subtipo_busca") == faltas_busca.TOTAL
                     and reg.ex.id in x[1].get("criada_por", "")]  # já aberta nesta mesma colheita, numa página do meio
            if not nesta:
                faltas.append(reg.falta(faltas_busca.TIPO, f"{faltas_busca.TOTAL}: {r['id']} ({r['ambiente']} × {r['consulta']})",
                                        "a fonte não informou o total da consulta", [r["id"]], subtipo=faltas_busca.TOTAL,
                                        caminho=r["proxima_acao"]))
        elif r["total_visto"] < r["total_informado"]:  # a lista acabou antes do total: não é pegada (A-003)
            r["estado"] = "em curso"
            r["saturacao"] = f"não exaurido: a lista acabou com {r['total_visto']} de {r['total_informado']} visto(s)"
            r["proxima_acao"] = "repetir a passada do começo: a fonte entregou menos que o total informado"
        else:
            r["estado"] = "percorrido pela busca"
            r["saturacao"] = (f"exaurido: {r['total_visto']} de {r['total_informado']} visto(s), passada completa e não saturada")
            r["proxima_acao"] = "monitoramento: repetir e anotar só o não visto"
    if faltas:
        r["faltas"] = list(dict.fromkeys(faltas))
    if r["total_informado"] is None and not r.get("faltas"):
        r["faltas"] = [reg.falta(faltas_busca.TIPO, f"{faltas_busca.TOTAL}: {r['id']} ({r['ambiente']} × {r['consulta']})",
                                 "a fonte ainda não informou o total", [r["id"]], subtipo=faltas_busca.TOTAL,
                                 caminho=r["proxima_acao"])]
    reg.encerrar_buscas(r)
    reg.salvar(r)


# --- rodadas -------------------------------------------------------------------------------------
def entradas(reg: Registro, r: dict, itens: list[dict]) -> tuple[int, int]:
    """Pegada de cada item e Entrada do que segue na pré-triagem. Devolve (novas, repetidas); os que
    ficam só como pegada contam em reg.fora."""
    novas = repetidas = 0
    peg = reg.indice.pegadas
    for it in itens:
        if en_ret := reg.indice.retirado(it["identificador"]):  # o item retirado não volta pela coleta (insumo 49)
            linha = {"id_fonte": str(it.get("id_fonte") or it["identificador"]).replace(" ", "_"),
                     "identificador": it["identificador"], "link": it["url"], "data": date.today().isoformat(),
                     "hash": it.get("hash"), "triagem": pretriagem.FORA,
                     "motivo": f"Entrada retirada ({en_ret}): o item não volta pela coleta (l. 585; insumo 49)",
                     "versao_regra": pretriagem.VERSAO_CORRENTE, "entrada": en_ret}
            if peg.acrescentar(r["id"], linha, gravar=reg.gravar):
                reg.retirados += 1
            continue
        ja = reg.indice.achar(it["identificador"], it["url"])
        if ja:
            tri = {"estado": pretriagem.SEGUE, "motivo": f"já é Entrada ({ja[1]['id']})", "versao_regra": pretriagem.VERSAO_CORRENTE}
        else:
            tri = pretriagem.avaliar_corrente(reg.raiz, it.get("titulo"), it.get("resumo"), [r["consulta"]])
        en = peg.en_por_identificador.get(it["identificador"])
        nova = False
        if tri["estado"] == pretriagem.SEGUE:
            extra = {} if ja else {"titulo": " ".join((it.get("titulo") or "").split()), "ano": it.get("ano"),
                                   "pretriagem": {k: tri[k] for k in ("estado", "motivo", "versao_regra")},
                                   "citacao_resumo": tri.get("citacao")}
            en, nova = deduplicar.registrar(
                reg.indice, identificador=it["identificador"], url=it["url"], canal="monitoramento e escavação",
                origem=reg.ex.origem("scripts/recorte.py", deduplicar.VERSAO), ambiente=r["ambiente"],
                recorte=r["id"], gravar=reg.gravar, id_=en, extra=extra, mesmo_item_pela_pegada=True)
            if nova:
                peg.ligar(it["identificador"], en, gravar=reg.gravar)
        linha = {"id_fonte": str(it.get("id_fonte") or it["identificador"]).replace(" ", "_"), "identificador": it["identificador"],
                 "link": it["url"], "data": date.today().isoformat(), "hash": it.get("hash"),
                 "triagem": tri["estado"], "motivo": tri["motivo"], "versao_regra": tri["versao_regra"]}
        if en:
            linha["entrada"] = en
        if peg.acrescentar(r["id"], linha, gravar=reg.gravar):
            reg.fora += tri["estado"] == pretriagem.FORA  # uma vez por item no Recorte (S-002)
            saida = f"ambientes/pegadas/{r['id']}.jsonl"
            if saida not in reg.ex.saidas:
                reg.ex.saidas.append(saida)
        novas += nova
        repetidas += not nova and tri["estado"] == pretriagem.SEGUE
    return novas, repetidas


def dividir(periodo: str, cfg: dict) -> tuple[str, str] | None:
    """Divide a janela ao meio. "todo" vai de 1900 ao ano corrente, ou ao "periodo" da linha do ambiente."""
    a, b = (cfg.get("periodo") or [INICIO_PERIODO, date.today().year]) if periodo == "todo" else map(int, periodo.split("-"))
    if a >= b:
        return None
    m = (a + b) // 2
    return f"{a}-{m}", f"{m + 1}-{b}"


def rodar_busca(reg, cli, mod, cfg, ambiente, co, periodo, teto, resumo, cota: int) -> int:
    """Roda uma janela com a cota de chamadas que lhe coube da rodada; devolve as chamadas usadas."""
    c = carregar_consulta(reg.raiz, co)
    consulta = mod.lookfor(traducao(reg.raiz, co, ambiente))
    r = reg.recorte(ambiente, co, periodo, modo_da(c), teto)
    reg.ex.recortes.add(r["id"])
    pags = novas = rep = 0
    anteriores: set = set()
    while True:
        if pags >= cota:
            fechar(reg, r, acabou=False, teto_estourado=f"teto de {teto['chamadas']} chamadas da rodada (cota desta janela: {cota})", erro=None)
            break
        try:
            p = mod.pagina(cli, cfg, ambiente, consulta, periodo, r["cursor"])
        except (BloqueioRobos, BloqueioAntiRobo, RuntimeError) as e:
            reg.ex.erros.append(f"{r['id']}: {e}")
            fechar(reg, r, acabou=False, teto_estourado=None, erro=str(e), passageiro=isinstance(e, RuntimeError))
            break
        pags += 1
        ids = {it.get("id_fonte") or it["identificador"] for it in p["itens"]}
        repetida = bool(ids) and ids <= anteriores and not p.get("reinicio")  # a 1ª página de outra busca da mesma Consulta (Tainacan) não é repetição
        anteriores = ids
        if (p["saturada"] and r["total_visto"] == 0) or repetida:
            partes = dividir(periodo, cfg)
            motivo = (f"a página {pags} repete a anterior: a fonte não entrega além de {r['total_visto']} de {p['total_informado']}"
                      if repetida else f"{p['total_informado']} acima do limite da fonte ({cfg.get('limite_fonte')})")
            if repetida:
                r["erros"] = r.get("erros", []) + [motivo]
            if partes and teto.get("divisoes_janela", 0) > 0:
                r.update(total_informado=p["total_informado"], estado="aberto",
                         saturacao=f"saturada: {motivo}; janela dividida em {partes[0]} e {partes[1]}",
                         proxima_acao="não conta como pegada: valem os Recortes da janela dividida")
                reg.salvar(r)
                resumo.append(f"{r['id']} {ambiente} {co} {periodo}: saturada, dividida em {partes[0]} e {partes[1]}")
                filho = dict(teto, divisoes_janela=teto["divisoes_janela"] - 1)
                resto = cota - pags
                usado = rodar_busca(reg, cli, mod, cfg, ambiente, co, partes[0], filho, resumo, (resto + 1) // 2)
                usado += rodar_busca(reg, cli, mod, cfg, ambiente, co, partes[1], filho, resumo, resto - usado)
                return pags + usado
            fechar(reg, r, acabou=False, teto_estourado=f"resposta saturada ({motivo}) e teto de divisões da janela ({teto.get('divisoes_janela', 0)}) esgotado", erro=None)
            break
        anotar_pagina(r, p["total_informado"], len(p["itens"]), p["proximo"], date.today().isoformat())
        n, k = entradas(reg, r, p["itens"])
        novas, rep = novas + n, rep + k
        if p.get("curta"):
            r["erros"] = r.get("erros", []) + [f"página {pags} curta: {len(p['itens'])} itens antes do fim"]
        if p["proximo"] is None:
            fechar(reg, r, acabou=True, teto_estourado=None, erro=None)
            break
        reg.salvar(r)
    reg.ex.olhado.append(f"{ambiente} × {co} ({periodo}): {pags} página(s), visto {r['total_visto']} de {r['total_informado']}")
    if r["estado"] not in FINAIS:
        reg.ex.fora.append(f"{r['id']}: {r['proxima_acao']}")
    resumo.append(f"{r['id']} {ambiente} {co} {periodo}: {r['estado']}; visto {r['total_visto']} de {r['total_informado']}; {novas} Entrada(s) nova(s), {rep} repetida(s)")
    return pags


def casa_na_colheita(mod, texto: str, formas: list[str], descritores: list[str], tipo: str, familia: list[str]) -> bool:
    """O filtro local da colheita nunca é mais estreito que a pré-triagem em uso (pretriagem-0.2, insumo 58):
    numa Consulta de Termo de insumo, a palavra da família (caju → cajueiro, cajucultura) vale como a forma;
    na Consulta mista, ainda com um descritor. Sem isso, o item sumiria antes da regra, sem pegada."""
    if mod.casa(texto, formas, descritores, tipo):
        return True
    if not familia or not any(pretriagem.achar_familia(texto, f) for f in familia):
        return False
    return tipo == "termo" or mod.casa(texto, [], descritores, "só descritores")


def rodar_colheita(reg, cli, mod, cfg, ambiente, cos, teto, resumo) -> None:
    alvos = []
    for co in cos:
        c = carregar_consulta(reg.raiz, co)
        r = reg.recorte(ambiente, co, "todo", modo_da(c), teto)
        reg.ex.recortes.add(r["id"])
        fam = [f for f, _ in pretriagem.raizes_da_familia(reg.raiz, co)]
        alvos.append((r, formas_da(reg.raiz, c), c.get("descritores", []), c["tipo"], [0, 0], fam))
    cursores = {r["cursor"] for r, *_ in alvos}
    if len(cursores) > 1:  # colheita comum: todos do mesmo ponto
        for r, *_ in alvos:
            r.update(cursor=None, total_visto=0)
    cursor, pags = alvos[0][0]["cursor"], 0
    while True:
        if pags >= teto["chamadas"]:
            for r, *_ in alvos:
                fechar(reg, r, acabou=False, teto_estourado=f"teto de {teto['chamadas']} chamadas da colheita", erro=None)
            break
        try:
            p = mod.pagina(cli, cfg, ambiente, cursor)
        except (BloqueioRobos, BloqueioAntiRobo, RuntimeError) as e:
            reg.ex.erros.append(f"{ambiente}: {e}")
            for r, *_ in alvos:
                fechar(reg, r, acabou=False, teto_estourado=None, erro=str(e), passageiro=isinstance(e, RuntimeError))
            break
        pags += 1
        cursor = p["proximo"]
        for r, fs, ds, tipo, cont, fam in alvos:
            anotar_pagina(r, p["total_informado"], p["vistos"], cursor, date.today().isoformat())
            achados = [it for it in p["itens"] if casa_na_colheita(mod, it["texto"], fs, ds, tipo, fam)]
            n, k = entradas(reg, r, achados)
            cont[0] += n
            cont[1] += k
            if cursor is None:
                fechar(reg, r, acabou=True, teto_estourado=None, erro=None)
            else:
                if r["total_informado"] is None and not r.get("faltas"):  # feed paginado: o total não vem em página nenhuma
                    r["faltas"] = [reg.falta(faltas_busca.TIPO, f"{faltas_busca.TOTAL}: {r['id']} ({ambiente} × {r['consulta']})",
                                             "a fonte não informa o total da colheita", [r["id"]], subtipo=faltas_busca.TOTAL,
                                             caminho="repetir no monitoramento; o total não se conhece")]
                reg.salvar(r)
        if cursor is None:
            break
    for r, _, _, _, cont, _ in alvos:
        total = r["total_informado"] if r["total_informado"] is not None else "?"
        reg.ex.olhado.append(f"{ambiente} × {r['consulta']} (colheita {getattr(mod, 'NOME', 'OAI-PMH')}, filtro local): {pags} página(s), colhido {r['total_visto']} de {total}")
        if r["estado"] not in FINAIS:
            reg.ex.fora.append(f"{r['id']}: {r['proxima_acao']}")
        resumo.append(f"{r['id']} {ambiente} {r['consulta']} todo: {r['estado']}; colhido {r['total_visto']} de {total}; {cont[0]} Entrada(s) nova(s), {cont[1]} repetida(s)")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ambiente", required=True)
    ap.add_argument("--consulta", required=True, help="uma ou mais, separadas por vírgula")
    ap.add_argument("--periodo", default="todo")
    ap.add_argument("--teto-chamadas", type=int, default=50)
    ap.add_argument("--teto-divisoes", type=int, default=4)
    ap.add_argument("--fixtures", type=Path)
    ap.add_argument("--gravar-fixtures", type=Path)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--simular", action="store_true", help="roda sem gravar registros nem log")
    ap.add_argument("--entrada-ref", default="K-107, bloco 5 do brief de execuções")
    ap.add_argument("--execucao", help="id da Execução já reservado (senão, o próximo livre)")
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    fx = (a.fixtures if a.fixtures.is_absolute() else RAIZ / a.fixtures) if a.fixtures else None
    cfg = carregar_cfg(raiz, a.ambiente)
    if cfg["adaptador"] == "assistido":
        print(f"{a.ambiente}: modo assistido ({cfg.get('motivo', '')}); use scripts/assistido.py")
        return 1
    mod = ADAPTADORES.get(cfg["adaptador"])
    if not mod:
        print(f"{a.ambiente}: adaptador {cfg['adaptador']!r} não existe")
        return 1
    if falta := getattr(mod, "falta_na_cfg", lambda c: None)(cfg):  # antes de qualquer pedido
        print(f"{a.ambiente}: {falta}; nada pedido")
        return 1
    ex = Execucao("recorte", a.entrada_ref, id_=a.execucao, simular=a.simular)
    reg = Registro(raiz, ex, gravar=not a.simular)
    cli = Cliente(fixtures=fx, gravar_fixtures=a.gravar_fixtures, raiz=raiz)
    teto = {"chamadas": a.teto_chamadas, "divisoes_janela": a.teto_divisoes}
    cos = [x.strip() for x in a.consulta.split(",") if x.strip()]
    ex.ambientes.add(a.ambiente)
    ex.consultas |= set(cos)
    ex.acoes.append(f"scripts/recorte.py --ambiente {a.ambiente} --consulta {','.join(cos)} --periodo {a.periodo} "
                    f"--teto-chamadas {a.teto_chamadas} --teto-divisoes {a.teto_divisoes}"
                    + (" (fixtures)" if fx else "") + (" --simular" if a.simular else ""))
    resumo: list[str] = []
    if mod.TIPO == "colheita":
        rodar_colheita(reg, cli, mod, cfg, a.ambiente, cos, teto, resumo)
    else:
        restam = a.teto_chamadas
        for i, co in enumerate(cos):
            restam -= rodar_busca(reg, cli, mod, cfg, a.ambiente, co, a.periodo, teto, resumo, -(-restam // (len(cos) - i)))
    ex.resultados = resumo + ex.resultados
    if reg.fora:
        ex.resultados.append(f"{reg.fora} item(ns) só como pegada: {pretriagem.FORA} ({pretriagem.VERSAO_CORRENTE})")
    if reg.retirados:
        ex.resultados.append(f"{reg.retirados} item(ns) retirado(s): fica(m) só como pegada, sem Entrada nova (insumo 49)")
    ex.olhado.append(f"{cli.pedidos} pedido(s) HTTP, robots.txt incluído, robô identificado, 1 por segundo")
    for d in reg.indice.duplicatas:
        ex.erros.append(f"duplicata em entrada/: {d}")
    for x in ex.resultados:
        print(x)
    for x in ex.erros:
        print("ERRO", x)
    print(f"{VERSAO}: {ex.id}; {cli.pedidos} pedido(s); {ex.gravar_log()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
