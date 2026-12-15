#!/usr/bin/env python3
"""Calibra pela medida os números provisórios da D-038 e do registro (3ª passada do K-005). Sem IA.

Regra calibrar-numeros-0.1 (CLV02, frente planejamento; bloco 6 da reunião do K-004). Lê só o que já foi
medido, pelo leitor único (`scripts/medida.py`: as linhas de log de `trilhas/logs/` e as tabelas "Semana da
conta" e "Horas de Vicente" do checklist do piloto), e diz, para cada número, se há medida:

  - `orcamento.conversa_principal_pp` e `orcamento.pp_por_100mil_tokens`: o ajuste da 1ª passada
    (pp = m + k × tokens de agentes ÷ 100 mil, mínimos quadrados) nas conversas de desenvolvimento com A0, A1,
    pp e tokens lidos. Calibra só se todo resíduo couber no erro da leitura (±1 pp: cada leitura é inteira),
    o critério com que a 1ª passada aceitou o ajuste. Se não couber, o valor fica e o piso é dito: o menor
    pp medido de uma conversa de desenvolvimento sem agentes (a conversa principal sozinha).
  - `orcamento.estimativa_sem_medida`: a média dos lotes novos (medida "agente") dos agentes do projeto
    (`.claude/agents/`) em Sonnet, a regra da 1ª passada ("a média dos lotes Sonnet dos logs").
  - `lote_maquina`: o lote que a regra dimensionar-0.1 tira do custo medido do avaliador e do auditor
    (`lote_rotina_ia`, que `rotina_ia.py dimensionar --conferir` confere na suíte).
  - `amostra_sorteada`: o custo medido de cada leitura de amostra (linhas de log que citam
    `trilhas/amostras/`); o tamanho não se mede, fica.
  - `fila_curadoria`: as horas medidas de Vicente (bloco 13); sem semana medida, fica.
  - `escala_valencias`: nenhuma medida nos logs; o próprio registro a calibra no Passo 5.

Cada número ganha no registro um bloco `medida` (situação, valor medido ou piso, fonte, comando). Onde a
medida troca o valor, `--conferir` exige que o `valor` seja o medido; onde não troca, diz o porquê.

Uso:
    python3 scripts/calibrar_numeros.py [--json] [--conferir | --gravar]
        [--logs <pasta>] [--checklist <md>] [--registro <json>] [--agentes <pasta>]
Código 0 = leu (ou, com --conferir, o registro bate); 1 = com --conferir, o registro diverge da medida.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ  # noqa: E402
import medida  # noqa: E402

VERSAO = "calibrar-numeros-0.1"
REGISTRO = RAIZ / "esquemas" / "valores-provisorios.json"
AGENTES = RAIZ / ".claude" / "agents"
ERRO_LEITURA_PP = 1.0
DATA = "2026-12-14"


def _fmt(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


def ajuste(pontos: list[tuple[float, int]]) -> dict | None:
    """Mínimos quadrados de pp = m + k × tokens/100 mil; None se não há dois pontos com tokens diferentes."""
    n = len(pontos)
    xs = [t / 100_000 for _, t in pontos]
    ys = [p for p, _ in pontos]
    sx, sy = sum(xs), sum(ys)
    sxx, sxy = sum(x * x for x in xs), sum(x * y for x, y in zip(xs, ys))
    den = n * sxx - sx * sx
    if n < 2 or den == 0:
        return None
    k = (n * sxy - sx * sy) / den
    m = (sy - k * sx) / n
    res = [round(y - (m + k * x), 2) for x, y in zip(xs, ys)]
    return {"n": n, "m": round(m, 2), "k": round(k, 2), "residuo_max": max(abs(r) for r in res)}


def medir(logs: Path, checklist: Path, registro: dict, agentes: Path) -> list[dict]:
    v = registro["valores"]
    out = []
    # 1. a conversa principal e a conversão (Semana da conta)
    dev = [l for l in medida.linhas_semana(checklist) if l["frente"] == "desenvolvimento"]
    pontos = [(l["pp"], l["tokens"]) for l in dev
              if None not in (l["a0"], l["a1"], l["pp"], l["tokens"])]
    aj = ajuste(pontos)
    sem_agentes = [l["pp"] for l in dev if l["tokens"] == 0 and None not in (l["a0"], l["a1"], l["pp"])]
    calibra = aj is not None and aj["residuo_max"] <= ERRO_LEITURA_PP
    fonte_tab = f"trilhas/2026-10-17_execucao-piloto.md, tabela 'Semana da conta': {len(pontos)} conversa(s) de desenvolvimento com A0, A1, pp e tokens lidos"
    for campo, chave in (("conversa_principal_pp", "m"), ("pp_por_100mil_tokens", "k")):
        r = {"chave": f"orcamento.{campo}", "valor_registro": v["orcamento"]["valor"][campo],
             "fonte": fonte_tab, "ajuste": aj}
        if calibra:
            r.update(situacao="medido", valor_medido=aj[chave], troca=True,
                     motivo=f"ajuste com resíduo máximo {_fmt(aj['residuo_max'])} pp, dentro do erro da leitura")
        else:
            r.update(situacao="sem medida", valor_medido=None, troca=False,
                     motivo=("o ajuste não cabe no erro da leitura (resíduo máximo "
                             f"{_fmt(aj['residuo_max']) if aj else '—'} pp > {_fmt(ERRO_LEITURA_PP)}): a medida não separa "
                             "a conversa dos agentes; o valor fica provisório"))
            if campo == "conversa_principal_pp" and sem_agentes:
                r["piso"] = min(sem_agentes)
                r["motivo"] += (f"; piso medido: {_fmt(min(sem_agentes))} pp, o menor pp de {len(sem_agentes)} "
                                "conversa(s) de desenvolvimento sem agentes")
        out.append(r)
    # 2. a estimativa do lote sem medida (logs)
    nossos = {p.stem for p in agentes.glob("*.md")}
    lotes = [d["tokens"] for d in medida.ler_logs(logs)
             if medida.classificar(d) == "agente" and d.get("agente") in nossos
             and "sonnet" in str(d.get("modelo", "")).lower()]
    media = round(sum(lotes) / len(lotes)) if lotes else None
    out.append({"chave": "orcamento.estimativa_sem_medida", "valor_registro": v["orcamento"]["valor"]["estimativa_sem_medida"],
                "situacao": "medido" if lotes else "sem medida", "valor_medido": media, "troca": False,
                "fonte": f"trilhas/logs/*.jsonl: {len(lotes)} lote(s) novo(s) de agentes do projeto em Sonnet "
                         f"(de {min(lotes) if lotes else '—'} a {max(lotes) if lotes else '—'} tokens)",
                "motivo": ("medido, sem troca: o valor serve à estimativa do lote sem medida (medida.py estimativa), e o caso "
                           "travado 'estimativa sem medida: 96.520' (executar-brief) o espera; trocar pede a confirmação "
                           "na trava (D-059)")})
    # 3. o lote de máquina (dimensionar-0.1 sobre o custo medido)
    lr = v.get("lote_rotina_ia", {})
    lote = lr.get("valor", {}).get("lote")
    out.append({"chave": "lote_maquina", "valor_registro": v["lote_maquina"]["valor"],
                "situacao": "medido" if lote else "sem medida", "valor_medido": lote, "troca": bool(lote),
                "fonte": ("esquemas/valores-provisorios.json, lote_rotina_ia: a regra dimensionar-0.1 sobre o custo medido do "
                          "avaliador e do auditor (lote_rotina_ia.medido)"),
                "motivo": ("o lote que o custo medido por lote dá; a conversão de tokens em pp segue provisória "
                           "(orcamento.pp_por_100mil_tokens)")})
    # 4. a amostra (custo medido por leitura)
    amostras = [d["tokens"] for d in medida.ler_logs(logs)
                if medida.classificar(d) == "agente" and "trilhas/amostras/" in str(d.get("entrada_ref", ""))]
    out.append({"chave": "amostra_sorteada.itens", "valor_registro": v["amostra_sorteada"]["valor"]["itens"],
                "situacao": "sem medida", "valor_medido": None, "troca": False,
                "piso": {"leituras": len(amostras), "tokens_min": min(amostras) if amostras else None,
                         "tokens_max": max(amostras) if amostras else None},
                "fonte": f"trilhas/logs/*.jsonl: {len(amostras)} leitura(s) de amostra pelo auditor com tokens medidos",
                "motivo": ("mede-se o custo de cada leitura, não o tamanho: nenhuma regra do projeto tira o tamanho da "
                           "amostra do custo nem dos achados; o valor fica provisório")})
    # 5. a fila da curadoria (horas do bloco 13)
    hs = medida.horas_semanas(checklist)
    medidas_h = [h for h in hs if h["total_h"] is not None]
    out.append({"chave": "fila_curadoria.cartoes_por_semana", "valor_registro": v["fila_curadoria"]["valor"]["cartoes_por_semana"],
                "situacao": "sem medida", "valor_medido": None, "troca": False,
                "piso": {"semanas_na_tabela": len(hs), "semanas_com_horas": len(medidas_h)},
                "fonte": "trilhas/2026-10-17_execucao-piloto.md, tabela 'Horas de Vicente'",
                "motivo": (f"{len(medidas_h)} de {len(hs)} semana(s) com horas medidas: sem horas por cartão, os 15 "
                           "cartões por semana ficam provisórios (insumo 138)")})
    # 6. a escala de valências
    out.append({"chave": "escala_valencias", "valor_registro": v["escala_valencias"]["valor"]["versao_regra"],
                "situacao": "sem medida", "valor_medido": None, "troca": False,
                "fonte": "esquemas/valores-provisorios.json, escala_valencias.calibracao",
                "motivo": ("nenhuma linha de log mede a escala; o próprio registro a calibra no Passo 5, "
                           "com as Entradas triadas, que esta passada não lê")})
    return out


ALVO = {"orcamento.conversa_principal_pp": ("orcamento", "conversa_principal_pp"),
        "orcamento.pp_por_100mil_tokens": ("orcamento", "pp_por_100mil_tokens"),
        "orcamento.estimativa_sem_medida": ("orcamento", "estimativa_sem_medida"),
        "lote_maquina": ("lote_maquina", None),
        "amostra_sorteada.itens": ("amostra_sorteada", "itens"),
        "fila_curadoria.cartoes_por_semana": ("fila_curadoria", "cartoes_por_semana"),
        "escala_valencias": ("escala_valencias", None)}


def bloco(r: dict) -> dict:
    b = {"versao_regra": VERSAO, "data": DATA, "situacao": r["situacao"], "valor_medido": r["valor_medido"],
         "troca": r["troca"], "fonte": r["fonte"], "motivo": r["motivo"],
         "comando": "python3 scripts/calibrar_numeros.py --conferir"}
    if "piso" in r:
        b["piso"] = r["piso"]
    return b


def conferir(reg: dict, rs: list[dict]) -> list[str]:
    dif = []
    for r in rs:
        nome, campo = ALVO[r["chave"]]
        b = reg["valores"][nome].get("medida", {})
        b = b.get(campo) if campo else b
        esp = bloco(r)
        if not b:
            dif.append(f"{r['chave']}: sem o bloco 'medida' no registro")
            continue
        for k in ("situacao", "valor_medido", "troca", "piso"):
            if b.get(k) != esp.get(k):
                dif.append(f"{r['chave']}: {k} no registro {b.get(k)!r} × medida {esp.get(k)!r}")
        if r["troca"] and r["valor_registro"] != r["valor_medido"]:
            dif.append(f"{r['chave']}: o valor do registro ({r['valor_registro']}) não é o medido ({r['valor_medido']})")
    return dif


def gravar(caminho: Path, reg: dict, rs: list[dict]) -> None:
    for r in rs:
        nome, campo = ALVO[r["chave"]]
        ent = reg["valores"][nome]
        if campo:
            ent.setdefault("medida", {})[campo] = bloco(r)
        else:
            ent["medida"] = bloco(r)
        if r["troca"]:
            if campo:
                ent["valor"][campo] = r["valor_medido"]
            else:
                ent["valor"] = r["valor_medido"]
    caminho.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--logs", type=Path, default=medida.LOGS)
    ap.add_argument("--checklist", type=Path, default=medida.CHECKLIST)
    ap.add_argument("--registro", type=Path, default=REGISTRO)
    ap.add_argument("--agentes", type=Path, default=AGENTES)
    ap.add_argument("--json", action="store_true")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--conferir", action="store_true")
    g.add_argument("--gravar", action="store_true")
    a = ap.parse_args()
    abs_ = lambda p: p if p.is_absolute() else RAIZ / p  # noqa: E731
    reg = json.loads(abs_(a.registro).read_text(encoding="utf-8"))
    rs = medir(abs_(a.logs), abs_(a.checklist), reg, abs_(a.agentes))
    if a.json:
        print(json.dumps(rs, ensure_ascii=False, indent=1))
    else:
        for r in rs:
            vm = r["valor_medido"]
            print(f"- {r['chave']}: registro {r['valor_registro']}; {r['situacao']}"
                  + (f" {vm}" if vm is not None else "") + (" (troca)" if r["troca"] else "") + f"; {r['motivo']}")
    trocas = sum(r["troca"] for r in rs)
    medidos = sum(r["situacao"] == "medido" and not r["troca"] for r in rs)
    if a.gravar:
        gravar(abs_(a.registro), reg, rs)
        print(f"{VERSAO}: gravado em {a.registro}")
    if a.conferir:
        dif = conferir(reg, rs)
        for d in dif:
            print(f"- diverge: {d}")
        print(f"{VERSAO}: " + ("o registro bate com a medida" if not dif else f"{len(dif)} divergência(s) entre o registro e a medida"))
        return 1 if dif else 0
    print(f"{VERSAO}: {len(rs)} número(s): {trocas} trocado(s) pela medida, {medidos} medido(s) sem troca, "
          f"{len(rs) - trocas - medidos} sem medida (valor provisório e motivo dito)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
