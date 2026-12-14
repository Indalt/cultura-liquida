"""Tensões formais no acervo e nas regras (insumos 143 e 144; princípio 3; D-041, D-061, D-062), sem IA.
Regra tensoes-formais-0.1.

A ferramenta resolve as diferenças situando-as ou predicando a tensão (D-061, fundamento d): este script
acha, por regra, os pontos em que a tensão é formal e a **marca**, sem apagar nada, sem escolher lado
(D-019) e sem mexer em μ e λ (que seguem como estão, `calcular_mu_lambda.py`). A tensão marcada é gatilho
para reler, nunca veredito (D-062, item 5). Quatro pontos de partida (insumo 144), lista aberta (D-017):

1. **A mesma afirmação a favor e contra no mesmo contexto** (formal):
   a. na mesma Proposição, Evidência a favor e Evidência divergente com o mesmo lugar de prática
      (o período é o da Proposição): o contexto é o mesmo, a tensão fica marcada; se o lugar de uma delas é
      Falta (não captado), o contexto não se compara, e isso se diz;
   b. duas Proposições da mesma CLB, com o mesmo atributo e o mesmo período, cujos valores só diferem por
      palavra de negação ou de sentido contrário (a lista do registro, `normalizacao_e_limiar`, D-041).
2. **Termo ambíguo ao situar as buscas** (formal): a Consulta lê uma forma que o registro de Termos dá a
   mais de um Termo, ou que um Termo marca "ambígu" (D-039): o que ela traz não se situa numa CLB só.
3. **Conflito entre regras** (formal): o mesmo item com decisões automáticas diferentes (aceito, descartado,
   quarentena...) por regras diferentes nos logs (`decisoes` com `automatica` e `versao_regra`).
4. **Tradução curta (X, Y) contra a compreensão local (W)**: o formal é só a âncora: o Elemento cuja W é
   uma Compreensão local que não tem nenhuma Evidência em comum com as Proposições do Elemento (a tradução
   e a W não falam da mesma documentação). Se a tradução trai o que W diz é leitura de sentido: fica como
   lacuna declarada, com contrato (abaixo), e não se decide por script.

Contrato do que é semântico (para quem lê, não para o script): separar inconsistência de erro de leitura
(a releitura do trecho resolve o erro; a inconsistência fica, lado a lado); separar regime situado
(lugares ou períodos diferentes: não é tensão) de tensão no mesmo contexto; dizer o que não se captou.

Uso:
    python scripts/tensoes_formais.py [--raiz <pasta>] [--saida <arq.md>] [--json <arq.json>] [--falhar]
Código 0 = relatório (com ou sem tensões); com --falhar, 1 quando há tensão marcada (para teste e portão).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _acervo import carregar_acervo, prefixo  # noqa: E402
from _comum import RAIZ, carregar_json, carregar_valores  # noqa: E402
from gerar_termo import formas  # noqa: E402

VERSAO = "tensoes-formais-0.1"
_PAL = carregar_valores()["valores"]["normalizacao_e_limiar"]["valor"]["palavras_exatas"]


def _sem_acento(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s or "") if unicodedata.category(c) != "Mn").casefold()


CONTRARIAS = {_sem_acento(p) for k in ("negacao", "sentido_contrario") for p in _PAL[k]}


def palavras(s: str) -> list[str]:
    return re.findall(r"\w+", _sem_acento(s))


def mesma_afirmacao_oposta(a: str, b: str) -> list[str] | None:
    """Se os valores só diferem por palavras de negação ou de sentido contrário, devolve essas palavras."""
    pa, pb = palavras(a), palavras(b)
    if pa == pb:
        return None
    sa, sb = [p for p in pa if p not in CONTRARIAS], [p for p in pb if p not in CONTRARIAS]
    if sa != sb or not sa:
        return None
    dif = sorted((set(pa) ^ set(pb)) & CONTRARIAS) or sorted({p for p in pa + pb if p in CONTRARIAS})
    return dif or None


def tensoes_do_acervo(indice: dict) -> tuple[list[dict], dict]:
    t, contagem = [], {"contexto_nao_captado": 0}
    vivos = {i: r for i, r in indice.items() if not r.get("retirado")}
    # 1a: na mesma Proposição, a favor e divergente no mesmo lugar de prática
    for i, pr in sorted(vivos.items()):
        if prefixo(i) != "PR":
            continue
        por_lugar: dict[str, dict[str, list[str]]] = {}
        for ev in pr.get("evidencias", []):
            e = vivos.get(ev)
            if not e:
                continue
            lu = (e.get("lugares") or {}).get("pratica") or "sem lugar"
            lado = "a favor" if e.get("sentido") == "a favor" else "divergente"
            por_lugar.setdefault(lu, {}).setdefault(lado, []).append(ev)
        lados_gerais = {ld for d in por_lugar.values() for ld in d}
        for lu, d in sorted(por_lugar.items()):
            if len(d) == 2 and prefixo(lu) == "LU":
                t.append({"tipo": "mesma afirmação a favor e contra no mesmo contexto", "proposicao": i,
                          "contexto": {"lugar_pratica": lu, "periodo": (pr.get("periodo") or {}).get("referido")},
                          "a_favor": sorted(d["a favor"]), "divergente": sorted(d["divergente"]),
                          "marca": "tensão marcada: as duas ficam, lado a lado; reler (gatilho), sem veredito"})
        if lados_gerais == {"a favor", "divergente"} and not any(len(d) == 2 and prefixo(lu) == "LU" for lu, d in por_lugar.items()):
            if any(prefixo(lu) != "LU" for lu in por_lugar):
                contagem["contexto_nao_captado"] += 1
    # 1b: Proposições opostas por negação, mesma CLB, atributo e período
    prs = [(i, r) for i, r in sorted(vivos.items()) if prefixo(i) == "PR"]
    grupos: dict[tuple, list] = {}
    for i, r in prs:
        grupos.setdefault((r.get("clb"), r.get("atributo"), _sem_acento((r.get("periodo") or {}).get("referido", ""))), []).append((i, r))
    for (clb, atr, per), lista in sorted(grupos.items(), key=lambda x: str(x[0])):
        for x in range(len(lista)):
            for y in range(x + 1, len(lista)):
                (ia, ra), (ib, rb) = lista[x], lista[y]
                if dif := mesma_afirmacao_oposta(ra.get("valor", ""), rb.get("valor", "")):
                    t.append({"tipo": "a mesma afirmação dita de modos opostos no mesmo contexto", "proposicoes": [ia, ib],
                              "contexto": {"clb": clb, "atributo": atr, "periodo": (ra.get("periodo") or {}).get("referido")},
                              "palavras": dif, "marca": "tensão marcada: as duas Proposições ficam; reler (gatilho), sem veredito"})
    # 4 (âncora formal): W sem Evidência em comum com a tradução do Elemento
    cps = {i: set(r.get("evidencias", [])) for i, r in vivos.items() if prefixo(i) == "CP"}
    for i, el in sorted(vivos.items()):
        if prefixo(i) != "EL" or prefixo(el.get("w", "")) != "CP":
            continue
        evs = {ev for p in el.get("proposicoes", []) for ev in vivos.get(p, {}).get("evidencias", [])}
        if el["w"] in cps and not (evs & cps[el["w"]]):
            t.append({"tipo": "compreensão local sem Evidência em comum com a tradução", "elemento": i, "w": el["w"],
                      "proposicoes": el.get("proposicoes", []),
                      "marca": "âncora formal marcada; se a tradução trai a W é leitura de sentido (lacuna declarada)"})
    return t, contagem


def tensoes_das_buscas(raiz: Path, indice: dict) -> list[dict]:
    termos = {i: r for i, r in indice.items() if prefixo(i) == "TE" and not r.get("retirado")}
    dono: dict[str, set[str]] = {}
    marcadas = set()
    for te, r in termos.items():
        for f in [d["forma"] for d in r.get("designacoes", [])] + [v["forma"] for v in r.get("variantes", [])]:
            dono.setdefault(_sem_acento(f), set()).add(te)
        for v in r.get("variantes", []):
            if "ambígu" in (v.get("tipo_variacao") or "").casefold():
                marcadas.add(_sem_acento(v["forma"]))
    t = []
    for arq in sorted((raiz / "ambientes" / "consultas").glob("CO-*.json")):
        c = carregar_json(arq)
        lidas = []
        for te in c.get("termos") or []:
            if te in termos:
                lidas += formas(termos[te])
        lidas += c.get("variantes") or []
        for f in dict.fromkeys(lidas):
            k = _sem_acento(f)
            if len(dono.get(k, ())) > 1 or k in marcadas:
                t.append({"tipo": "termo ambíguo ao situar a busca", "consulta": c["id"], "forma": f,
                          "termos": sorted(dono.get(k, ())),
                          "marca": "tensão marcada: o que a Consulta traz por esta forma não se situa numa CLB só (D-039)"})
    return t


def tensoes_das_regras(raiz: Path) -> list[dict]:
    por_item: dict[str, dict[str, set[str]]] = {}
    pasta = raiz / "trilhas" / "logs"
    for arq in sorted(pasta.glob("*.jsonl")) if pasta.exists() else []:
        for linha in arq.read_text(encoding="utf-8").splitlines():
            try:
                d = json.loads(linha)
            except ValueError:
                continue
            for dec in d.get("decisoes") or []:
                if isinstance(dec, dict) and dec.get("automatica") and dec.get("versao_regra") and dec.get("decisao"):
                    por_item.setdefault(str(dec.get("item")), {}).setdefault(dec["decisao"], set()).add(dec["versao_regra"])
    t = []
    for item, d in sorted(por_item.items()):
        regras = {v for vs in d.values() for v in vs}
        if len(d) > 1 and len(regras) > 1:
            t.append({"tipo": "conflito entre regras", "item": item,
                      "decisoes": {dec: sorted(vs) for dec, vs in sorted(d.items())},
                      "marca": "tensão marcada: as duas decisões ficam no log; a versão mais nova da regra não apaga a antiga"})
    return t


def markdown(r: dict) -> str:
    l = [f"# Tensões formais (gerado; {r['versao_regra']}, {r['data']})", "",
         "Gerado por `scripts/tensoes_formais.py`, sem IA. Cada tensão fica marcada, sem apagar nada e sem mudar μ e λ; "
         "é gatilho para reler, nunca veredito (D-062, item 5).", ""]
    for tipo in r["por_tipo"]:
        itens = [x for x in r["tensoes"] if x["tipo"] == tipo]
        l += [f"## {tipo} ({len(itens)})", ""]
        for x in itens:
            resto = {k: v for k, v in x.items() if k not in ("tipo", "marca")}
            l.append(f"- {json.dumps(resto, ensure_ascii=False)}; {x['marca']}")
        if not itens:
            l.append("- nenhuma")
        l.append("")
    l += ["## Lacuna declarada (semântico)", "", f"- {r['lacuna']}", "",
          "## Alcance", "", f"- Olhado: {r['alcance']['olhado']}.", f"- Fora: {r['alcance']['fora']}.", ""]
    return "\n".join(l)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--saida", type=Path)
    ap.add_argument("--json", type=Path)
    ap.add_argument("--falhar", action="store_true")
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    indice, _, erros = carregar_acervo(raiz)
    if erros:
        print("REPROVA: acervo ilegível: " + "; ".join(erros[:3]))
        return 1
    t1, cont = tensoes_do_acervo(indice)
    t = t1 + tensoes_das_buscas(raiz, indice) + tensoes_das_regras(raiz)
    tipos = ["mesma afirmação a favor e contra no mesmo contexto", "a mesma afirmação dita de modos opostos no mesmo contexto",
             "termo ambíguo ao situar a busca", "conflito entre regras", "compreensão local sem Evidência em comum com a tradução"]
    r = {"versao_regra": VERSAO, "data": date.today().isoformat(), "por_tipo": tipos, "tensoes": t,
         "contexto_nao_captado": cont["contexto_nao_captado"],
         "lacuna": "se a tradução curta (X, Y) trai a compreensão local (W), e se uma diferença é inconsistência ou erro de leitura, "
                   "pede leitura de sentido; o script só marca a âncora formal e não decide",
         "alcance": {"olhado": f"{sum(1 for i in indice if prefixo(i) == 'PR')} Proposição(ões), as Evidências, os Elementos e as "
                               "Compreensões locais do acervo; as Consultas e o registro de Termos; as decisões automáticas dos logs",
                     "fora": f"{cont['contexto_nao_captado']} Proposição(ões) com a favor e divergente em que um dos lugares é Falta "
                             "(contexto não comparável); a leitura de sentido; o que os logs não gravaram como decisão automática"}}
    for x in t:
        alvo = x.get("elemento") or x.get("proposicao") or x.get("proposicoes") or x.get("consulta") or x.get("item")
        print(f"{x['tipo']}: {' e '.join(alvo) if isinstance(alvo, list) else alvo}")
    print(f"{VERSAO}: {len(t)} tensão(ões) marcada(s); {cont['contexto_nao_captado']} com contexto não captado")
    if a.saida:
        p = a.saida if a.saida.is_absolute() else RAIZ / a.saida
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(markdown(r), encoding="utf-8")
    if a.json:
        p = a.json if a.json.is_absolute() else RAIZ / a.json
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 1 if a.falhar and t else 0


if __name__ == "__main__":
    sys.exit(main())
