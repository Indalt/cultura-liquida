#!/usr/bin/env python3
"""Custo por parte (leitura, agente, escrita) a partir dos logs (insumo 141).

Regra custo-por-parte-0.1. Os logs de trilhas/logs/ guardam o total de
tokens e de chamadas de cada execução, sem separar as partes. O script
separa assim, e diz que é estimativa:
  agente  — o contexto fixo: AGENTS.md e CLAUDE.md (carregados em todo
            agente), o arquivo do agente (.claude/agents/<agente>.md) e o
            SKILL.md da habilidade; bytes ÷ bytes_por_token, uma vez. O total
            do log é o número do retorno do Agent, tratado como o contexto
            acumulado da execução, não como a soma de cada chamada: o script
            conta em quantas execuções o contexto fixo vezes as chamadas
            passaria do total (o que mostra que o total não é essa soma);
  escrita — os arquivos listados em "saidas" que existem hoje;
            bytes ÷ bytes_por_token;
  leitura — o que sobra do total (resíduo: inclui o texto lido e o raciocínio).
As partes nunca passam do total: agente e escrita são cortados pelo total,
nessa ordem. Os tamanhos são os dos arquivos de hoje, não os do dia da
execução. bytes_por_token vem do registro de valores (custo_por_parte).
Por Evidência: o total da execução que criou Evidências (origem_registro.
execucao = id do log) dividido pelo número delas.
Por CLB (--por clb; custo-por-parte-0.2): cada Evidência leva a sua parte do
total da execução que a criou e vai à CLB da sua Proposição; a execução que
não criou Evidência fica à parte, "sem CLB". bytes_por_token segue valor
provisório: os logs guardam o total da execução, não os tokens de entrada de
cada chamada com os bytes enviados, e sem esse par não há calibração.

Uso:
  python3 scripts/custo_por_parte.py [--por agente|habilidade|clb] [--json] [--raiz DIR]
Sai 1 se não há execução com tokens nos logs.
"""
from __future__ import annotations

import argparse
import glob
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_json  # noqa: E402

VERSAO = "custo-por-parte-0.2"


def bytes_por_token(raiz: Path) -> float:
    p = raiz / "esquemas" / "valores-provisorios.json"
    if p.exists():
        v = carregar_json(p).get("valores", {}).get("custo_por_parte", {}).get("valor", {})
        if v.get("bytes_por_token"):
            return float(v["bytes_por_token"])
    return float(carregar_json(RAIZ / "esquemas" / "valores-provisorios.json")
                 ["valores"]["custo_por_parte"]["valor"]["bytes_por_token"])


def _tam(p: Path) -> int:
    return p.stat().st_size if p.is_file() else 0


def execucoes(raiz: Path) -> list[dict]:
    out = []
    for f in sorted(glob.glob(str(raiz / "trilhas" / "logs" / "*.jsonl"))):
        for linha in Path(f).read_text(encoding="utf-8").splitlines():
            if not linha.strip():
                continue
            try:
                d = json.loads(linha)
            except json.JSONDecodeError:
                continue
            if int(d.get("tokens") or 0) > 0:
                out.append(d)
    return out


def partes(raiz: Path, d: dict, bpt: float) -> dict:
    tokens, chamadas = int(d.get("tokens") or 0), int(d.get("chamadas") or 0)
    ag, hab = str(d.get("agente") or ""), str(d.get("habilidade") or "")
    prompt = (_tam(raiz / "AGENTS.md") + _tam(raiz / "CLAUDE.md")
              + _tam(raiz / ".claude" / "agents" / f"{ag}.md")
              + _tam(raiz / ".claude" / "skills" / hab / "SKILL.md"))
    agente = min(tokens, round(prompt / bpt))
    soma_passaria = prompt / bpt * max(chamadas, 1) > tokens
    saidas = d.get("saidas") if isinstance(d.get("saidas"), list) else []
    escrita = min(tokens - agente, round(sum(_tam(raiz / s) for s in saidas if isinstance(s, str)) / bpt))
    return {"agente": agente, "escrita": escrita, "leitura": tokens - agente - escrita, "tokens": tokens,
            "soma_passaria": soma_passaria}


def por_evidencia(raiz: Path, exs: list[dict]) -> dict:
    cont: dict[str, int] = {}
    for p in glob.glob(str(raiz / "acervo" / "evidencias" / "EV-*.json")):
        e = carregar_json(Path(p)).get("origem_registro", {}).get("execucao")
        if e:
            cont[e] = cont.get(e, 0) + 1
    out = {}
    for d in exs:
        i = d.get("id")
        if i in cont:
            out[i] = {"tokens": int(d["tokens"]), "evidencias": cont[i],
                      "tokens_por_evidencia": round(int(d["tokens"]) / cont[i])}
    return out


def por_clb(raiz: Path, exs: list[dict]) -> tuple[dict, dict]:
    """CLB → tokens, Evidências e execuções; e o que ficou sem CLB (execuções sem Evidência)."""
    clb_de = {}
    for p in glob.glob(str(raiz / "acervo" / "proposicoes" / "PR-*.json")):
        d = carregar_json(Path(p))
        clb_de[d.get("id")] = d.get("clb") or "sem CLB na Proposição"
    evs: dict[str, list[str]] = {}
    for p in glob.glob(str(raiz / "acervo" / "evidencias" / "EV-*.json")):
        d = carregar_json(Path(p))
        e = d.get("origem_registro", {}).get("execucao")
        if e:
            evs.setdefault(e, []).append(clb_de.get(d.get("proposicao"), "sem CLB na Proposição"))
    out: dict[str, dict] = {}
    sem = {"tokens": 0, "execucoes": 0}
    for d in exs:
        clbs = evs.get(d.get("id"))
        if not clbs:
            sem["tokens"] += int(d["tokens"])
            sem["execucoes"] += 1
            continue
        parte = int(d["tokens"]) / len(clbs)
        for c in set(clbs):
            g = out.setdefault(c, {"tokens": 0.0, "evidencias": 0, "execucoes": 0})
            g["tokens"] += parte * clbs.count(c)
            g["evidencias"] += clbs.count(c)
            g["execucoes"] += 1
    return {c: {**g, "tokens": round(g["tokens"])} for c, g in sorted(out.items())}, sem


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", default=str(RAIZ))
    ap.add_argument("--por", choices=["agente", "habilidade", "clb"], default="agente")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    raiz = Path(a.raiz)
    bpt = bytes_por_token(raiz)
    exs = execucoes(raiz)
    if not exs:
        print("nenhuma execução com tokens nos logs", file=sys.stderr)
        return 1
    if a.por == "clb":
        clbs, sem = por_clb(raiz, exs)
        if a.json:
            print(json.dumps({"versao_regra": VERSAO, "bytes_por_token": bpt, "por": "clb", "clb": clbs,
                              "sem_clb": sem}, ensure_ascii=False, indent=1))
            return 0
        print(f"{VERSAO} (estimativa; bytes_por_token={bpt}, valor provisório): {len(exs)} execução(ões) com tokens, "
              f"{sum(int(d['tokens']) for d in exs)} tokens; por CLB, pelas Evidências que cada execução criou")
        for c, g in clbs.items():
            print(f"- {c}: {g['tokens']} tokens, {g['evidencias']} Evidência(s) de {g['execucoes']} execução(ões); "
                  f"{round(g['tokens'] / g['evidencias'])} por Evidência")
        print(f"- sem CLB (execuções que não criaram Evidência): {sem['tokens']} tokens em {sem['execucoes']} execução(ões)")
        return 0
    grupos: dict[str, dict] = {}
    passaria = 0
    for d in exs:
        k = str(d.get(a.por) or "sem nome")
        g = grupos.setdefault(k, {"execucoes": 0, "chamadas": 0, "tokens": 0, "agente": 0, "escrita": 0, "leitura": 0})
        p = partes(raiz, d, bpt)
        passaria += p["soma_passaria"]
        g["execucoes"] += 1
        g["chamadas"] += int(d.get("chamadas") or 0)
        for c in ("tokens", "agente", "escrita", "leitura"):
            g[c] += p[c]
    pe = por_evidencia(raiz, exs)
    if a.json:
        print(json.dumps({"versao_regra": VERSAO, "bytes_por_token": bpt, "por": a.por,
                          "grupos": grupos, "por_evidencia": pe,
                          "execucoes_em_que_a_soma_por_chamada_passaria_do_total": passaria}, ensure_ascii=False, indent=1))
        return 0
    tot = {c: sum(g[c] for g in grupos.values()) for c in ("tokens", "agente", "escrita", "leitura")}
    print(f"{VERSAO} (estimativa; bytes_por_token={bpt}, valor provisório): {len(exs)} execução(ões) com tokens, "
          f"{tot['tokens']} tokens; agente {tot['agente']}, escrita {tot['escrita']}, leitura (resíduo) {tot['leitura']}")
    print(f"em {passaria} de {len(exs)} execução(ões), o contexto fixo vezes as chamadas passaria do total: "
          f"o total do log é o contexto acumulado, e o contexto fixo conta uma vez")
    for k, g in sorted(grupos.items(), key=lambda x: -x[1]["tokens"]):
        pc = lambda c: round(100 * g[c] / g["tokens"]) if g["tokens"] else 0  # noqa: E731
        print(f"- {k}: {g['execucoes']} execução(ões), {g['chamadas']} chamada(s), {g['tokens']} tokens; "
              f"agente {pc('agente')}%, escrita {pc('escrita')}%, leitura {pc('leitura')}%")
    if pe:
        vals = sorted(v["tokens_por_evidencia"] for v in pe.values())
        print(f"por Evidência: {len(pe)} execução(ões) que criaram Evidências; de {vals[0]} a {vals[-1]} tokens por Evidência")
    return 0


if __name__ == "__main__":
    sys.exit(main())
