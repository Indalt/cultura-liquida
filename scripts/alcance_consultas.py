"""O alcance de cada Consulta, medido e dito (insumos 140 e 57; D-030), sem IA. Regra alcance-consultas-0.1.

Para cada Consulta (ambientes/consultas/) e cada fonte (Ambiente) em que ela rodou, a partir do que está
gravado em ambientes/ e entrada/:
  - os Recortes, o total que a fonte informou e o que se viu, e o estado de cada um;
  - as pegadas (itens distintos vistos, pelo `id_fonte`), quantas seguiram e quantas ficaram fora pela
    pré-triagem, e as Entradas de trabalho;
  - **o que a fonte faz com o termo**: das Entradas que a Consulta trouxe dessa fonte, quantas mostram no
    título ou na citação do resumo uma forma da própria Consulta (Termos, variantes, descritores) e quantas
    não mostram (a fonte alcançou o item por outro campo: texto completo, assunto, radical); e quantas dessas
    Entradas outra Consulta da mesma fonte também trouxe (a sobreposição, que responde se a busca de
    'cajuína' traz coisa diferente da de 'caju');
  - a sintaxe e a perda da tradução da Consulta para a fonte (ambientes/traducao-consultas.json).
Fala só do que se olhou: a pegada "fora" não guarda título nem resumo, e o texto das Entradas é só o
título e a citação curta do resumo (o resumo inteiro fica fora do Git). Os números não julgam a fonte nem a
CLB: dizem o que a busca alcançou.

Uso:
    python scripts/alcance_consultas.py [--raiz <pasta>] [--consulta CO-nnnn,...] [--saida <arq.md>] [--json <arq.json>]
Código 0 = medido; 1 = Consulta pedida sem registro.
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
from _comum import RAIZ, carregar_json  # noqa: E402
from gerar_termo import formas  # noqa: E402

VERSAO = "alcance-consultas-0.1"


def _n(s: str) -> str:
    return unicodedata.normalize("NFC", s or "").casefold()


def tem(texto: str, x: str) -> bool:
    return re.search(rf"(?<!\w){re.escape(_n(x))}(?!\w)", _n(texto)) is not None


def formas_da_consulta(raiz: Path, c: dict) -> list[str]:
    fs = []
    for te in c.get("termos") or []:
        arq = raiz / "acervo" / "termos" / f"{te}.json"
        if arq.exists():
            fs += formas(carregar_json(arq))
    return list(dict.fromkeys(fs + list(c.get("variantes") or []) + list(c.get("descritores") or [])))


def medir(raiz: Path, so: set[str] | None = None) -> dict:
    consultas = {c["id"]: c for c in (carregar_json(a) for a in sorted((raiz / "ambientes" / "consultas").glob("CO-*.json")))}
    recortes = [carregar_json(a) for a in sorted((raiz / "ambientes" / "recortes").glob("RC-*.json"))]
    trad = {}
    arq_trad = raiz / "ambientes" / "traducao-consultas.json"
    if arq_trad.exists():
        trad = carregar_json(arq_trad)
    nomes_am = {}
    for a in (raiz / "ambientes").glob("AM-*.json"):
        nomes_am[a.stem] = carregar_json(a).get("nome", a.stem)
    entradas = {}
    for a in (raiz / "entrada").glob("EN-*.json"):
        e = carregar_json(a)
        entradas[e["id"]] = f"{e.get('titulo') or ''}\n{e.get('citacao_resumo') or ''}"
    # (CO, AM) → itens e Entradas
    por = {}
    for r in recortes:
        k = (r["consulta"], r["ambiente"])
        p = por.setdefault(k, {"recortes": [], "itens": {}, "entradas": set()})
        p["recortes"].append({"id": r["id"], "periodo": r.get("periodo"), "total_informado": r.get("total_informado"),
                              "total_visto": r.get("total_visto"), "estado": r.get("estado"), "data": r.get("data")})
        peg = raiz / "ambientes" / "pegadas" / f"{r['id']}.jsonl"
        if peg.exists():
            for linha in peg.read_text(encoding="utf-8").splitlines():
                if not linha.strip():
                    continue
                d = json.loads(linha)
                p["itens"][d["id_fonte"]] = d.get("triagem")
                if d.get("entrada") and d.get("triagem") == "segue":  # a pegada fora guarda o número reservado, sem Entrada
                    p["entradas"].add(d["entrada"])
    saida = {"versao_regra": VERSAO, "data": date.today().isoformat(), "consultas": []}
    for co, c in sorted(consultas.items()):
        if so and co not in so:
            continue
        fs = formas_da_consulta(raiz, c)
        item = {"consulta": co, "nome": c.get("nome"), "tipo": c.get("tipo"), "formas": fs, "fontes": []}
        for (co2, am), p in sorted(por.items()):
            if co2 != co:
                continue
            ens = sorted(p["entradas"])
            com_forma = [e for e in ens if e in entradas and any(tem(entradas[e], f) for f in fs)]
            sem_texto = [e for e in ens if e in entradas and not entradas[e].strip()]
            sem_forma = [e for e in ens if e in entradas and e not in com_forma and e not in sem_texto]
            sobre = {}
            for (co3, am3), q in por.items():
                if am3 == am and co3 != co and (n := len(p["entradas"] & q["entradas"])):
                    sobre[co3] = n
            t = (trad.get(co) or {}).get(am) or {}
            item["fontes"].append({
                "ambiente": am, "nome": nomes_am.get(am, am), "recortes": p["recortes"],
                "itens_vistos": len(p["itens"]),
                "seguiram": sum(1 for v in p["itens"].values() if v == "segue"),
                "fora_pela_regra": sum(1 for v in p["itens"].values() if v and v != "segue"),
                "entradas": len(ens), "entradas_com_forma_no_texto": len(com_forma),
                "entradas_sem_forma_no_texto": len(sem_forma), "entradas_sem_texto": len(sem_texto),
                "exemplos_sem_forma": sem_forma[:5],
                "sobreposicao": dict(sorted(sobre.items())),
                "traducao": {k: t[k] for k in ("sintaxe", "perda", "estado") if k in t}})
        item["itens_vistos"] = sum(f["itens_vistos"] for f in item["fontes"])
        item["entradas"] = len(set().union(*[por[(co, f["ambiente"])]["entradas"] for f in item["fontes"]])) if item["fontes"] else 0
        saida["consultas"].append(item)
    saida["alcance"] = {
        "olhado": f"{len(consultas)} Consulta(s), {len(recortes)} Recorte(s) e as pegadas deles, {len(entradas)} Entrada(s) "
                  "(título e citação do resumo), a tradução de cada Consulta",
        "fora": "o texto das pegadas 'fora' (não se guarda), o resumo inteiro e o texto completo das Entradas (fora do Git), "
                "o que cada fonte faz internamente com a busca além do que o resultado mostra"}
    return saida


def leitura(f: dict) -> str:
    """Uma frase só com os números (sem limiar nem juízo)."""
    partes = [f"{f['itens_vistos']} item(ns) visto(s), {f['seguiram']} seguiram e {f['fora_pela_regra']} ficaram fora pela pré-triagem; "
              f"{f['entradas']} Entrada(s)"]
    if f["entradas"]:
        partes.append(f"{f['entradas_com_forma_no_texto']} mostram forma da Consulta no título ou no resumo e "
                      f"{f['entradas_sem_forma_no_texto']} não mostram (a fonte as achou por outro campo)")
    if f["sobreposicao"]:
        partes.append("também trazidas por " + ", ".join(f"{k} ({v})" for k, v in f["sobreposicao"].items()))
    return "; ".join(partes)


def markdown(m: dict) -> str:
    l = [f"# Alcance de cada Consulta (gerado; {m['versao_regra']}, {m['data']})", "",
         "Gerado por `scripts/alcance_consultas.py`, sem IA, do que está em `ambientes/` e `entrada/` (D-030; insumos 140 e 57). "
         "Diz o que cada busca alcançou em cada fonte, não o que a CLB é.", ""]
    for c in m["consultas"]:
        l += [f"## {c['consulta']} — {c['nome']} ({c['tipo']})", "",
              f"Formas lidas: {', '.join(c['formas']) or '(nenhuma)'}. Itens vistos: {c['itens_vistos']}; Entradas: {c['entradas']}.", ""]
        if not c["fontes"]:
            l += ["Nenhum Recorte gravado: a Consulta não rodou em fonte nenhuma.", ""]
            continue
        l += ["| Fonte | Recortes | Vistos | Seguiram | Fora | Entradas | Com forma no texto | Sem forma no texto | Também de |",
              "|---|---|---|---|---|---|---|---|---|"]
        for f in c["fontes"]:
            l.append(f"| {f['ambiente']} ({f['nome'][:40]}) | {len(f['recortes'])} | {f['itens_vistos']} | {f['seguiram']} | "
                     f"{f['fora_pela_regra']} | {f['entradas']} | {f['entradas_com_forma_no_texto']} | {f['entradas_sem_forma_no_texto']} | "
                     f"{', '.join(f'{k} ({v})' for k, v in f['sobreposicao'].items()) or '—'} |")
        l.append("")
        for f in c["fontes"]:
            t = f["traducao"]
            l.append(f"- **{f['ambiente']}**: {leitura(f)}." + (f" Tradução: {t.get('sintaxe', 'sem sintaxe registrada')}"
                     f" ({t.get('estado', 'sem estado')}); perda: {t.get('perda', 'não registrada')}." if t else " Tradução: não registrada."))
        l.append("")
    l += ["## Alcance desta medida", "", f"- Olhado: {m['alcance']['olhado']}.", f"- Fora: {m['alcance']['fora']}.", ""]
    return "\n".join(l)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--consulta", default="")
    ap.add_argument("--saida", type=Path)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    so = {x for x in a.consulta.split(",") if x} or None
    if so:
        falta = [x for x in so if not (raiz / "ambientes" / "consultas" / f"{x}.json").exists()]
        if falta:
            print(f"REPROVA: Consulta sem registro: {', '.join(falta)}")
            return 1
    m = medir(raiz, so)
    texto = markdown(m)
    if a.saida:
        p = a.saida if a.saida.is_absolute() else RAIZ / a.saida
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(texto, encoding="utf-8")
    if a.json:
        p = a.json if a.json.is_absolute() else RAIZ / a.json
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for c in m["consultas"]:
        for f in c["fontes"]:
            print(f"{c['consulta']} em {f['ambiente']}: {leitura(f)}")
        if not c["fontes"]:
            print(f"{c['consulta']}: nenhum Recorte gravado")
    print(f"{VERSAO}: {len(m['consultas'])} Consulta(s) medida(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
