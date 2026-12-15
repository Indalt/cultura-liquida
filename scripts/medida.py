"""Leitor único da medida de consumo: as linhas de log (tokens) e a tabela "Semana da conta" do checklist
do piloto (pp). Sem IA; não grava nada.

O `relatorio_piloto.py` (os números do piloto) e o `relatorio_dia.py` (o consumo da semana) leem por aqui,
para que a mesma linha não se conte de dois modos (insumos 15, 43, 136 e 139; Bloco 3 do K-004). Desde a
medida-0.2 (CLV02, frente trava), o que restava da conta antes de abrir um agente também está aqui: a
estimativa do lote pelos logs (`estimativa`) e a leitura oficial da conta (`leitura`). A conta em pp com os
tetos do projeto e do desenvolvimento saiu do uso com o antigo script da conta (no histórico do Git desde o
CLV02): Vicente suspendeu os tetos de 50 e 60 pp em 14/11/2026 e retirou as limitações por uso estimado em
26/11/2026 (só a leitura oficial limita).

**Tabela "Semana da conta"** (coluna pp; insumo 139). Cada célula se lê uma vez só, em três campos:
  - `medido`: a célula só com o número ("5", "2,5", "12.5");
  - `estimado`: o número com "~" na frente ou seguido de um parêntese que diz "estimado"
    ("~4 (estimado: ...)", "8 (estimado; ...)"); também a coluna própria "pp estimado", se a tabela a tiver;
  - sem pp: "—", "-", "a informar", "em curso", "não lido" e a célula vazia.
  Qualquer outra coisa é "ilegível" e vira aviso (com `--conferir`, reprova): nada some calado da soma.
  A soma da semana usa só o medido; o estimado fica à parte, como já fazia a 0.2 do `relatorio_piloto.py`.

**Linhas de log** (tokens; insumos 15, 43 e 136). Cada linha tem uma só medida (o campo `medida` do esquema
de log, ou, nas linhas antigas sem o campo, a regra abaixo):
  - `agente`: o número do retorno do Agent, de um lote aberto do zero: é produção e é a base da
    estimativa do lote seguinte do mesmo agente e habilidade;
  - `retomada`: o mesmo agente retomado (campo `retomada_de`): é produção, mas o número inclui a releitura do
    contexto, e por isso não serve de estimativa de lote novo (insumo 43);
  - `consumo_proprio`: consumo que só esta linha tem (ex.: o da própria conversa, medido): é produção;
  - `agregado`: a linha do curador que soma os subagentes da conversa, que já têm linha própria: fica à
    parte e não soma (insumo 136; achado A1 do auditor no K-116). Regra das linhas antigas: agente "curador";
  - `workflow`: o agente rodou num Workflow (campo `workflow`), que conta outra coisa (a entrada do último
    turno de cada agente, sem a saída: insumo 15), com número ou sem: fica à parte, sem somar com a conta do
    Agent e sem virar estimativa de lote;
  - `nao_medido`: o consumo não foi medido (tokens null com o motivo; ex.: sessão de outra LLM);
  - `zero`: as linhas com 0 (as antigas, de antes de o esquema aceitar o null com o motivo): 0 quer dizer
    "não rodou", "nenhum subagente" ou "não medido", e nunca entra como medida nem como estimativa;
  - fora da medida: a linha mínima do hook SubagentStop (segurança), o teste de modelo (entrada_ref começando
    por "[teste de modelo]"; D-051, D-053) e as linhas de script, rotina e pessoa sem tokens.

**Workflow × Agent** (`workflow-agent`; insumo 136): as linhas de agentes que rodaram num Workflow e guardam
os dois números, o do agente (último turno do transcrito, com a saída, como o retorno do Agent) e, na frase
literal "Workflow informou N", o total que o Workflow deu à passada. Por Workflow, a soma dos agentes contra
o número do Workflow; a razão geral é a soma dos agentes sobre a soma dos Workflow. A razão só descreve a
diferença (o Workflow não conta a saída do último turno; insumo 15): as linhas de Workflow continuam à parte,
sem somar e sem virar estimativa. Com `--conferir`, reprova se o valor provisório `workflow_agent` do registro
de valores não bate com a razão dos logs.

**Estimativa do lote** (`estimativa`; D-040, diretriz 5): a última medida de lote novo do mesmo agente com a
mesma habilidade; sem medida, `estimativa_sem_medida` do registro de valores (`orcamento`).

**Leitura oficial da conta** (`leitura`; D-040 e a fala de 26/11): A0, o uso semanal lido ao abrir, e o uso da
janela de 5 h. Na linha da conta (`linha_conta_pct`, 90%) ou acima, não se abre agente: a conta nunca passa
de 90%. Com a janela acima de `janela_5h_lote_unico_pct` (70%), só um lote, e a conversa fecha com o estado
salvo. Nenhum número estimado entra nessa decisão.

**Leituras acrescentadas no CLV02 (frente planejamento, 3ª passada do K-005)**, que não mudam as de antes:
  - em cada linha da tabela "Semana da conta", `a0`, `a1` (o número lido, ou None) e `tokens` (a coluna
    "Tokens de agentes": o número sozinho ou seguido de um parêntese sem soma; "—", célula vazia ou soma com
    "+" dão None, porque não dizem um número só);
  - `horas_semanas()`: a tabela "Horas de Vicente" (bloco 13), uma linha por semana, com o total de horas só
    quando todas as colunas de horas têm número ou "—" (sem atividade, 0) e ao menos uma tem número; o resto
    ("não informado", "não registrado") é semana sem medida.

Uso:
    python scripts/medida.py semana [--checklist <md>] [--semana <semana>] [--conferir]
    python scripts/medida.py logs [--logs <pasta>]
    python scripts/medida.py estimativa --agente <a> --habilidade <h> [--logs <pasta>]
    python scripts/medida.py leitura --a0 <uso semanal %> [--janela <uso da janela de 5 h %>]
    python scripts/medida.py conferir-leitores [--checklist <md>]
    python scripts/medida.py workflow-agent [--logs <pasta>] [--conferir]
Código 0 = leu (em leitura: pode abrir o agente); 1 = com --conferir, célula ilegível; em leitura, a conta
está na linha de 90% ou acima; em conferir-leitores, as leituras divergem; em workflow-agent, nenhum par ou,
com --conferir, o valor provisório não bate.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_valores  # noqa: E402

VERSAO = "medida-0.2"
CHECKLIST = RAIZ / "trilhas" / "2026-10-17_execucao-piloto.md"
LOGS = RAIZ / "trilhas" / "logs"
CABECALHO = "| Semana da conta |"
MARCA_TESTE = "[teste de modelo]"
VAZIOS = {"", "—", "-", "–", "a informar", "em curso", "não lido", "nao lido"}
PRODUCAO = ("agente", "retomada", "consumo_proprio")
MEDIDAS = ("agente", "retomada", "consumo_proprio", "agregado", "workflow", "nao_medido")
_NUM = r"-?\d+(?:[.,]\d+)?"


# --- a tabela "Semana da conta" ---------------------------------------------------------------------
def _float(s: str) -> float:
    return float(s.replace(",", "."))


def ler_pp(celula: str | None) -> dict:
    """Uma célula da coluna pp: {"medido", "estimado", "vazio", "ilegivel"} (um só dos três primeiros)."""
    c = (celula or "").strip()
    r = {"medido": None, "estimado": None, "vazio": False, "ilegivel": False}
    if c.lower() in VAZIOS:
        r["vazio"] = True
    elif m := re.fullmatch(rf"({_NUM})", c):
        r["medido"] = _float(m.group(1))
    elif m := re.fullmatch(rf"~\s*({_NUM})(?:\s*\(.*\))?", c):
        r["estimado"] = _float(m.group(1))
    elif (m := re.fullmatch(rf"({_NUM})\s*\((.*)\)", c)) and "estimad" in m.group(2).lower():
        r["estimado"] = _float(m.group(1))
    else:
        r["ilegivel"] = True
    return r


_NUM_PT = r"\d{1,3}(?:\.\d{3})+|\d+"  # 1.064.272 ou 0


def ler_tokens(celula: str | None) -> int | None:
    """A coluna "Tokens de agentes": o número, sozinho ou com um parêntese que não soma outra parcela."""
    c = (celula or "").strip()
    m = re.fullmatch(rf"({_NUM_PT})(?:\s*\((?P<nota>.*)\))?", c)
    if not m or "+" in (m.group("nota") or ""):
        return None
    return int(m.group(1).replace(".", ""))


def _leitura(celula: str | None) -> float | None:
    c = (celula or "").strip()
    return _float(c) if re.fullmatch(_NUM, c) else None


def linhas_semana(checklist: Path) -> list[dict]:
    """As linhas da tabela "Semana da conta": semana, frente, cartão, pp (o medido), pp_estimado, a célula."""
    linhas, dentro, cols = [], False, []
    for l in checklist.read_text(encoding="utf-8").splitlines():
        if l.startswith(CABECALHO):
            dentro, cols = True, [c.strip().lower() for c in l.strip().strip("|").split("|")]
            continue
        if dentro:
            if not l.startswith("|"):
                break
            cel = [c.strip() for c in l.strip().strip("|").split("|")]
            if set(cel[0]) <= set("-: "):
                continue
            r = dict(zip(cols, cel))
            pp = ler_pp(r.get("pp", ""))
            if "pp estimado" in r and pp["estimado"] is None:  # a coluna própria, quando a tabela a tiver
                est = ler_pp(r["pp estimado"])
                pp["estimado"] = est["medido"] if est["medido"] is not None else est["estimado"]
            linhas.append({"semana": r.get("semana da conta", ""), "frente": r.get("frente", "").lower(),
                           "cartao": r.get("cartão", ""), "pp": pp["medido"], "pp_estimado": pp["estimado"],
                           "sem_pp": pp["vazio"], "ilegivel": pp["ilegivel"], "celula": r.get("pp", ""),
                           "a0": _leitura(r.get("a0 (%)")), "a1": _leitura(r.get("a1 (%)")),
                           "tokens": ler_tokens(r.get("tokens de agentes"))})
    return linhas


CABECALHO_HORAS = "| Semana | Revisões (h)"


def horas_semanas(checklist: Path) -> list[dict]:
    """A tabela "Horas de Vicente": semana, total de horas (None = semana sem medida) e as células lidas."""
    out, dentro, cols = [], False, []
    for l in checklist.read_text(encoding="utf-8").splitlines():
        if l.startswith(CABECALHO_HORAS):
            dentro, cols = True, [c.strip() for c in l.strip().strip("|").split("|")]
            continue
        if dentro:
            if not l.startswith("|"):
                break
            cel = [c.strip() for c in l.strip().strip("|").split("|")]
            if set(cel[0]) <= set("-: "):
                continue
            r = dict(zip(cols, cel))
            horas = {k: v for k, v in r.items() if k.endswith("(h)")}
            nums = [_leitura(v) for v in horas.values()]
            vazias = [v.strip() in ("—", "-", "–") for v in horas.values()]
            medida = all(n is not None or z for n, z in zip(nums, vazias)) and any(n is not None for n in nums)
            out.append({"semana": r.get("Semana", ""), "total_h": sum(n or 0 for n in nums) if medida else None,
                        "celulas": horas})
    return out


def soma_semana(linhas: list[dict], semana: str) -> dict:
    """Medido e estimado da semana, por frente; avisos das linhas sem pp medido."""
    da = [l for l in linhas if l["semana"] == semana]
    por: dict[str, dict[str, float]] = defaultdict(lambda: {"medido": 0.0, "estimado": 0.0})
    for l in da:
        por[l["frente"]]["medido"] += l["pp"] or 0
        por[l["frente"]]["estimado"] += l["pp_estimado"] or 0
    avisos = [f"linha sem pp ({l['cartao'] or l['frente']}): não entra na soma" for l in da if l["pp"] is None]
    ileg = [f"pp ilegível ({l['cartao'] or l['frente']}): {l['celula']!r}" for l in da if l["ilegivel"]]
    return {"por_frente": dict(por), "medido": sum(v["medido"] for v in por.values()),
            "estimado": sum(v["estimado"] for v in por.values()), "avisos": avisos, "ilegiveis": ileg}


# --- as linhas de log --------------------------------------------------------------------------------
def classificar(d: dict) -> str:
    """A medida de uma linha de log (ver o topo). Fora da medida: 'hook', 'teste', 'sem_consumo'."""
    if d.get("fonte_do_registro") == "hook-SubagentStop":
        return "hook"
    if str(d.get("entrada_ref", "")).startswith(MARCA_TESTE):
        return "teste"
    m = d.get("medida")
    if m in ("workflow", "nao_medido"):
        return m
    tok = d.get("tokens")
    if d.get("workflow") and m not in MEDIDAS:  # com número ou sem: a conta do Workflow é outra (insumo 15)
        return "workflow"
    if not isinstance(tok, int):
        return "nao_medido" if d.get("fonte_do_registro") in (None, "curador") else "sem_consumo"
    if tok == 0:
        return "zero"
    if m in MEDIDAS:
        return m
    if d.get("retomada_de"):
        return "retomada"
    if d.get("agente") == "curador":
        return "agregado"
    return "agente"


def ler_logs(pasta: Path) -> list[dict]:
    out = []
    for arq in sorted(pasta.glob("*.jsonl")):
        for l in arq.read_text(encoding="utf-8").splitlines():
            if l.strip():
                try:
                    out.append(json.loads(l))
                except json.JSONDecodeError:
                    pass
    return out


def ultima_medida(pasta: Path, agente: str, habilidade: str) -> dict | None:
    """A última linha de lote novo (medida 'agente') do mesmo agente com a mesma habilidade."""
    ultima = None
    for d in ler_logs(pasta):
        if d.get("agente") == agente and d.get("habilidade") == habilidade and classificar(d) == "agente":
            if ultima is None or d.get("data_hora", "") >= ultima.get("data_hora", ""):
                ultima = d
    return ultima


def somar_logs(linhas: list[dict]) -> dict:
    """Tokens por medida e por agente/habilidade, sem dupla contagem."""
    por = defaultdict(lambda: {"linhas": 0, "tokens": 0, "chamadas": 0})
    por_agente = defaultdict(lambda: defaultdict(lambda: {"execucoes": 0, "tokens": 0, "chamadas": 0, "modelos": set()}))
    for d in linhas:
        m = classificar(d)
        por[m]["linhas"] += 1
        if isinstance(d.get("tokens"), int):
            por[m]["tokens"] += d["tokens"]
            por[m]["chamadas"] += d.get("chamadas") or 0
        if m in PRODUCAO + ("agregado", "workflow", "teste") and isinstance(d.get("tokens"), int):
            k = f'{d.get("agente")} / {d.get("habilidade")}'
            a = por_agente[m][k]
            a["execucoes"] += 1
            a["tokens"] += d["tokens"]
            a["chamadas"] += d.get("chamadas") or 0
            a["modelos"].add(str(d.get("modelo")))
    return {"por_medida": {k: dict(v) for k, v in por.items()},
            "producao_tokens": sum(por[m]["tokens"] for m in PRODUCAO),
            "producao_chamadas": sum(por[m]["chamadas"] for m in PRODUCAO),
            "por_agente": {m: {k: {**v, "modelos": sorted(v["modelos"])} for k, v in t.items()}
                           for m, t in por_agente.items()}}


# --- saída --------------------------------------------------------------------------------------------
_WORKFLOW_INFORMOU = re.compile(r"Workflow informou (\d{1,3}(?:\.\d{3})*|\d+)")


def pares_workflow(linhas: list[dict]) -> tuple[list[dict], int]:
    """Por Workflow: a soma dos agentes e o número do Workflow (frase literal da linha). Devolve os pares e
    quantas linhas de Workflow com número de agente não trazem o número do Workflow."""
    por: dict[str, dict] = {}
    sem = 0
    for d in linhas:
        wf, tok = d.get("workflow"), d.get("tokens")
        if not wf or not isinstance(tok, int) or tok <= 0:
            continue
        nums = {int(m.group(1).replace(".", "")) for r in (d.get("resultados") or []) if isinstance(r, str)
                for m in _WORKFLOW_INFORMOU.finditer(r)}
        if len(nums) != 1:
            sem += 1
            continue
        g = por.setdefault(wf, {"workflow": wf, "agentes": 0, "agent": 0, "numeros": set()})
        g["agentes"] += 1
        g["agent"] += tok
        g["numeros"] |= nums
    pares = []
    for wf, g in sorted(por.items()):
        if len(g["numeros"]) == 1:
            n = g["numeros"].pop()
            pares.append({"workflow": wf, "agentes": g["agentes"], "agent": g["agent"], "workflow_tokens": n,
                          "razao": g["agent"] / n})
        else:
            sem += g["agentes"]
    return pares, sem


def milhar(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def fmt(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


def _leitura_piloto(checklist: Path) -> list[tuple]:
    import relatorio_piloto  # a leitura que o relatório do piloto faz da tabela
    return relatorio_piloto.leitura_semana(checklist)


def _leitura_medida(checklist: Path) -> list[tuple]:
    """A leitura deste leitor, a que o relatório do dia usa para a soma da semana."""
    return [(l["semana"], l["frente"], l["pp"]) for l in linhas_semana(checklist)]


def _orcamento() -> dict:
    """O valor `orcamento` do registro de valores provisórios (estimativa sem medida, linha da conta, janela)."""
    return carregar_valores()["valores"]["orcamento"]["valor"]


def estimativa(pasta: Path, agente: str, habilidade: str) -> tuple[int, str]:
    """A última medida de lote novo do mesmo agente com a mesma habilidade; sem medida, a do registro."""
    ultima = ultima_medida(pasta, agente, habilidade)
    if ultima:
        return ultima["tokens"], f"última medida de {agente}/{habilidade} ({ultima.get('data_hora', '')[:16]})"
    return _orcamento()["estimativa_sem_medida"], f"{agente}/{habilidade} sem medida: estimativa_sem_medida"


def leitura(a0: float, janela: float | None) -> tuple[bool, list[str]]:
    """A leitura oficial ao abrir: (pode abrir o agente, linhas a dizer)."""
    orc = _orcamento()
    linha, lote = orc["linha_conta_pct"], orc["janela_5h_lote_unico_pct"]
    pode = a0 < linha
    ls = [f"uso semanal da conta (A0) {fmt(a0)}%: " + (f"abaixo da linha da conta de {linha}%" if pode else
          f"na linha da conta de {linha}% ou acima: a conta nunca passa de {linha}%")]
    if janela is not None and janela > lote:
        ls.append(f"janela de 5 h em {fmt(janela)}% (acima de {lote}%): só um lote, e a conversa fecha com o estado salvo")
    return pode, ls


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("modo", choices=["semana", "logs", "estimativa", "leitura", "conferir-leitores", "workflow-agent"])
    ap.add_argument("--checklist", type=Path, default=CHECKLIST)
    ap.add_argument("--semana")
    ap.add_argument("--logs", type=Path, default=LOGS)
    ap.add_argument("--conferir", action="store_true")
    ap.add_argument("--agente")
    ap.add_argument("--habilidade")
    ap.add_argument("--a0", type=float, help="uso semanal da conta ao abrir (%%), a leitura oficial")
    ap.add_argument("--janela", type=float, help="uso da janela de 5 h ao abrir (%%), a leitura oficial")
    a = ap.parse_args()
    chk = a.checklist if a.checklist.is_absolute() else RAIZ / a.checklist
    logs = a.logs if a.logs.is_absolute() else RAIZ / a.logs

    if a.modo == "semana":
        linhas = linhas_semana(chk)
        if not linhas:
            print(f"sem a tabela '{CABECALHO.strip('| ')}' em {chk}")
            return 1
        semana = a.semana or linhas[-1]["semana"]
        s = soma_semana(linhas, semana)
        print(f"{semana}: medido {fmt(s['medido'])} pp; estimado {fmt(s['estimado'])} pp")
        for fr, v in sorted(s["por_frente"].items()):
            print(f"- {fr}: medido {fmt(v['medido'])} pp; estimado {fmt(v['estimado'])} pp")
        for x in s["avisos"] + s["ilegiveis"]:
            print(f"- {x}")
        todas = [l for l in linhas if l["ilegivel"]]
        print(f"{VERSAO}: {len(linhas)} linha(s) na tabela; {len(todas)} com pp ilegível")
        return 1 if a.conferir and todas else 0

    if a.modo == "logs":
        s = somar_logs(ler_logs(logs))
        pm = s["por_medida"]
        g = lambda m, c="tokens": pm.get(m, {}).get(c, 0)  # noqa: E731
        print(f"produção {milhar(s['producao_tokens'])} tokens; agregado do curador {milhar(g('agregado'))} (não soma)")
        print(f"- lote novo de agente: {milhar(g('agente'))} em {g('agente', 'linhas')} linha(s); "
              f"retomada: {milhar(g('retomada'))} em {g('retomada', 'linhas')}; "
              f"consumo próprio: {milhar(g('consumo_proprio'))} em {g('consumo_proprio', 'linhas')}")
        print(f"- workflow (outra conta, não soma): {g('workflow', 'linhas')} linha(s); "
              f"não medido: {g('nao_medido', 'linhas')} linha(s); com 0 (não rodou ou sem número): {g('zero', 'linhas')} linha(s); "
              f"tokens na conta do workflow: {milhar(g('workflow'))}")
        print(f"- fora da medida: hook {g('hook', 'linhas')}, teste de modelo {g('teste', 'linhas')}, "
              f"script/rotina/pessoa sem consumo {g('sem_consumo', 'linhas')}")
        print(f"{VERSAO}: {sum(v['linhas'] for v in pm.values())} linha(s) lida(s)")
        return 0

    if a.modo == "workflow-agent":
        pares, sem = pares_workflow(ler_logs(logs))
        if not pares:
            print(f"{VERSAO}: nenhum par Workflow × Agent nos logs; {sem} linha(s) de Workflow sem o número do Workflow")
            return 1
        v = lambda r: f"{r:.3f}".replace(".", ",")  # noqa: E731
        for x in pares:
            print(f"- {x['workflow']}: Agent {milhar(x['agent'])} ({x['agentes']} agente(s)) × Workflow "
                  f"{milhar(x['workflow_tokens'])}; razão {v(x['razao'])}")
        rs = [x["razao"] for x in pares]
        geral = sum(x["agent"] for x in pares) / sum(x["workflow_tokens"] for x in pares)
        print(f"{VERSAO}: {len(pares)} par(es); razão geral {v(geral)} (de {v(min(rs))} a {v(max(rs))}); "
              f"{sem} linha(s) de Workflow sem o número do Workflow")
        if a.conferir:
            reg = carregar_valores()["valores"].get("workflow_agent", {}).get("valor", {})
            if reg.get("razao") != round(geral, 3) or reg.get("pares") != len(pares):
                print(f"NÃO BATE: o registro de valores (workflow_agent) diz razão {reg.get('razao')} em "
                      f"{reg.get('pares')} par(es); os logs dão {round(geral, 3)} em {len(pares)}")
                return 1
            print("o registro de valores (workflow_agent) bate com os logs")
        return 0

    if a.modo == "estimativa":
        if not (a.agente and a.habilidade):
            ap.error("estimativa pede --agente e --habilidade")
        n, origem = estimativa(logs, a.agente, a.habilidade)
        print(f"estimativa do lote: {milhar(n)} tokens, {origem}")
        print(f"{VERSAO}: a estimativa não decide se o agente abre (só a leitura oficial limita)")
        return 0

    if a.modo == "leitura":
        if a.a0 is None:
            ap.error("leitura pede --a0 (o uso semanal lido ao abrir)")
        pode, ls = leitura(a.a0, a.janela)
        for x in ls:
            print(x)
        print(f"{VERSAO}: " + ("PODE abrir o agente" if pode else "PARAR: a conta está na linha; salvar o estado, commit e push"))
        return 0 if pode else 1

    # conferir-leitores: o relatório do piloto e este leitor dão o mesmo, linha a linha
    p, o = _leitura_piloto(chk), _leitura_medida(chk)
    dif = [f"linha {i + 1}: piloto {x} × medida {y}" for i, (x, y) in enumerate(zip(p, o)) if x != y]
    if len(p) != len(o):
        dif.append(f"{len(p)} linha(s) no piloto × {len(o)} na medida")
    for x in dif:
        print(f"- {x}")
    print(f"{VERSAO}: " + ("mesma leitura" if not dif else f"{len(dif)} divergência(s)")
          + f" da tabela em {len(o)} linha(s)")
    return 1 if dif else 0


if __name__ == "__main__":
    sys.exit(main())
