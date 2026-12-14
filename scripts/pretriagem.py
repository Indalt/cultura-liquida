"""Pré-triagem por regra, sem IA, na coleta (D-045, item 2; K-108b).

Segue o item que traz no título ou no resumo o termo (uma das formas dos Termos da Consulta) ou um dos
descritores do processo da Consulta (P3). O resto fica só como pegada, "fora do escopo pela regra", com
a versão da regra: nunca se apaga (princípio 10), e a pegada reabre se a regra mudar. O item sem título
nem resumo na fonte segue (a regra não decide sem texto; hospitalidade com o vestígio, princípio 4).

O título e o resumo só servem à regra e ficam na memória: o motivo diz qual forma ou descritor bateu e
onde; a citação curta (até CITACAO_MAX caracteres em volta da ocorrência) só sai quando a ocorrência
está no resumo, para a Entrada que segue (padrão da F-0003).

A busca é por palavra inteira, sem caixa, com a forma em NFC: "caju" não acha "cajueiro"; as formas
sem acento entram só quando o Termo as lista (como "cajuina").

Uso como biblioteca (recorte.py, migrar_entradas.py): avaliar(), consultas_do().

Regra pretriagem-0.2 (insumo 58; D-031: o trabalho começa pelo caju; inclusão por insumo é critério):
a 0.1 mais a **família do insumo**. Para os Termos de insumo da Consulta (o Termo que não identifica
nenhuma CLB do acervo é de insumo, a mesma regra do `fila_ia.py`), segue também o item que traz no
título ou no resumo uma palavra que começa por uma forma do Termo e continua (caju → cajueiro,
cajucultura, cajus): a planta, a cultura, o plural e os derivados que se nomeiam pelo insumo. É padrão
de formação de palavra, sem lista: as palavras não se escrevem em lugar nenhum, e o motivo diz qual bateu.
O Termo de bebida não ganha família (a bebida se nomeia pelo Termo e pelas variantes, D-039). Derivado
com nome próprio que não começa pela forma (LCC, cardanol) só entra quando o acervo o registra como
Insumo (X) ou Termo, de baixo para cima. `avaliar_com_familia()` aplica a 0.2; `avaliar()`, a 0.1.

A regra **em uso** é a 0.2 (`VERSAO_CORRENTE`, `avaliar_corrente()`; ligada no CLV02, `clv02/decisoes/trava.md`,
insumo 58): é a que o `recorte.py` e o `reavaliar_pegadas.py` chamam. A pegada gravada com a 0.1 reabre
pela 0.2 quando o `reavaliar_pegadas.py` roda (a pegada reabre se a regra mudar, D-045).

Medida (sem IA, só leitura): `python scripts/pretriagem.py --medir [--raiz <pasta>]` conta, nas Entradas
(título e citação do resumo) e nos Trechos do acervo, as palavras da família de cada Termo de insumo e as
Entradas que só a família faria seguir. `--avaliar --consulta CO-nnnn [--titulo ...] [--resumo ...]
[--regra 0.1|0.2]` dá a decisão de um item.
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_json  # noqa: E402
from gerar_termo import formas  # noqa: E402

VERSAO = "pretriagem-0.1"
VERSAO_FAMILIA = "pretriagem-0.2"
VERSAO_CORRENTE = VERSAO_FAMILIA  # a regra em uso na coleta e na reabertura das pegadas (insumo 58)
FORA = "fora do escopo pela regra"
SEGUE = "segue"
CITACAO_MAX = 240


def _norm(s: str) -> str:
    return unicodedata.normalize("NFC", s or "").casefold()


def _achar(texto: str, termo: str) -> re.Match | None:
    return re.search(rf"(?<!\w){re.escape(_norm(termo))}(?!\w)", _norm(texto))


def formas_e_descritores(raiz: Path, co: str) -> tuple[list[str], list[str]]:
    c = carregar_json(raiz / "ambientes" / "consultas" / f"{co}.json")
    fs: list[str] = []
    for te in c.get("termos", []):
        arq = raiz / "acervo" / "termos" / f"{te}.json"
        if arq.exists():
            fs += formas(carregar_json(arq))
    fs += c.get("variantes", [])
    return list(dict.fromkeys(fs)), list(c.get("descritores", []))


def citacao(resumo: str, m: re.Match) -> str:
    """Até CITACAO_MAX caracteres em volta da ocorrência, cortados em espaço, com reticências."""
    t = " ".join(resumo.split())
    m2 = _achar(t, m.group(0)) or m
    meio = (m2.start() + m2.end()) // 2
    a, b = max(0, meio - CITACAO_MAX // 2), min(len(t), meio + CITACAO_MAX // 2)
    if a > 0:
        a = t.find(" ", a) + 1 or a
    if b < len(t):
        b = t.rfind(" ", a, b) if t.rfind(" ", a, b) > a else b
    return ("…" if a > 0 else "") + t[a:b].strip() + ("…" if b < len(t) else "")


def avaliar(raiz: Path, titulo: str | None, resumo: str | None, consultas: list[str]) -> dict:
    """{estado, motivo, versao_regra, citacao?} para o item achado pelas Consultas dadas."""
    titulo, resumo = (titulo or "").strip(), (resumo or "").strip()
    if not titulo and not resumo:
        return {"estado": SEGUE, "motivo": "sem título nem resumo na fonte: a regra não decide sem texto",
                "versao_regra": VERSAO}
    for co in consultas:
        fs, ds = formas_e_descritores(raiz, co)
        for tipo, lista in (("forma", fs), ("descritor", ds)):
            for x in lista:
                if _achar(titulo, x):
                    return {"estado": SEGUE, "motivo": f"{tipo} '{x}' no título ({co})", "versao_regra": VERSAO}
        for tipo, lista in (("forma", fs), ("descritor", ds)):
            for x in lista:
                if m := _achar(resumo, x):
                    return {"estado": SEGUE, "motivo": f"{tipo} '{x}' no resumo ({co})", "versao_regra": VERSAO,
                            "citacao": citacao(resumo, m)}
    return {"estado": FORA, "motivo": f"{FORA}: nenhuma forma nem descritor de {', '.join(consultas)} no título nem no resumo",
            "versao_regra": VERSAO}


# --- regra 0.2: a família do insumo (insumo 58) ---------------------------------------------------

def termos_de_bebida(raiz: Path) -> set[str]:
    """O Termo que identifica uma CLB (campo `termo`; D-039) é de bebida; os outros, de insumo (fila_ia.py)."""
    return {carregar_json(a).get("termo") for a in (raiz / "acervo" / "clb").glob("CL-*.json")} - {None}


def raizes_da_familia(raiz: Path, co: str) -> list[tuple[str, str]]:
    """(forma, Termo) de cada Termo de insumo da Consulta: o começo das palavras da família."""
    c = carregar_json(raiz / "ambientes" / "consultas" / f"{co}.json")
    bebida, saida = termos_de_bebida(raiz), []
    for te in c.get("termos") or []:
        arq = raiz / "acervo" / "termos" / f"{te}.json"
        if te in bebida or not arq.exists():
            continue
        for f in formas(carregar_json(arq)):
            if " " not in f.strip():
                saida.append((f, te))
    return list(dict.fromkeys(saida))


def achar_familia(texto: str, forma: str) -> re.Match | None:
    """Palavra que começa pela forma e continua (a forma sozinha é da regra 0.1)."""
    return re.search(rf"(?<!\w){re.escape(_norm(forma))}\w+", _norm(texto))


def avaliar_com_familia(raiz: Path, titulo: str | None, resumo: str | None, consultas: list[str]) -> dict:
    """A regra 0.2: a 0.1 e, se ela deixa fora, a família do insumo (título antes do resumo)."""
    r = dict(avaliar(raiz, titulo, resumo, consultas), versao_regra=VERSAO_FAMILIA)
    if r["estado"] == SEGUE:
        return r
    titulo, resumo = (titulo or "").strip(), (resumo or "").strip()
    for onde, texto in (("título", titulo), ("resumo", resumo)):
        for co in consultas:
            for forma, te in raizes_da_familia(raiz, co):
                if m := achar_familia(texto, forma):
                    out = {"estado": SEGUE, "versao_regra": VERSAO_FAMILIA,
                           "motivo": f"família do insumo '{m.group(0)}' (de '{forma}', {te}) no {onde} ({co})"}
                    if onde == "resumo":
                        out["citacao"] = citacao(resumo, m)
                    return out
    r["motivo"] = r["motivo"].replace("nenhuma forma nem descritor", "nenhuma forma, descritor nem palavra da família do insumo")
    return r


def avaliar_corrente(raiz: Path, titulo: str | None, resumo: str | None, consultas: list[str]) -> dict:
    """A regra em uso (VERSAO_CORRENTE): o que o recorte e a reabertura das pegadas chamam."""
    return avaliar_com_familia(raiz, titulo, resumo, consultas)


def medir(raiz: Path) -> dict:
    """Família de cada Termo de insumo nas Entradas e nos Trechos do acervo (de baixo para cima)."""
    bebida = termos_de_bebida(raiz)
    raizes = []
    for arq in sorted((raiz / "acervo" / "termos").glob("TE-*.json")):
        t = carregar_json(arq)
        if t["id"] in bebida or t.get("retirado"):
            continue
        raizes += [(f, t["id"]) for f in formas(t) if " " not in f.strip()]
    pal: dict[str, dict] = {}
    so_familia = []
    for arq in sorted(glob.glob(str(raiz / "entrada" / "EN-*.json"))):
        e = carregar_json(arq)
        texto = f"{e.get('titulo') or ''} \n {e.get('citacao_resumo') or ''}"
        achou_forma = any(_achar(texto, f) for f, _ in raizes)
        achou = set()
        for f, te in raizes:
            for m in re.finditer(rf"(?<!\w){re.escape(_norm(f))}\w+", _norm(texto)):
                achou.add((m.group(0), f, te))
        for w, f, te in achou:
            p = pal.setdefault(w, {"palavra": w, "forma": f, "termo": te, "entradas": 0, "trechos": 0})
            p["entradas"] += 1
        if achou and not achou_forma:
            so_familia.append(e["id"])
    for arq in sorted((raiz / "acervo" / "trechos").glob("TR-*.json")):
        t = carregar_json(arq)
        achou = set()
        for f, te in raizes:
            for m in re.finditer(rf"(?<!\w){re.escape(_norm(f))}\w+", _norm(t.get("texto_exato", ""))):
                achou.add((m.group(0), f, te))
        for w, f, te in achou:
            p = pal.setdefault(w, {"palavra": w, "forma": f, "termo": te, "entradas": 0, "trechos": 0})
            p["trechos"] += 1
    return {"versao_regra": VERSAO_FAMILIA, "raizes": [{"forma": f, "termo": te} for f, te in raizes],
            "palavras": sorted(pal.values(), key=lambda p: (-p["entradas"] - p["trechos"], p["palavra"])),
            "entradas_so_pela_familia": so_familia,
            "alcance": {"olhado": "título e citação do resumo das Entradas; texto exato dos Trechos do acervo",
                        "fora": "as pegadas 'fora do escopo' (o título e o resumo delas não se guardam: a medida "
                                "delas exige o cache de metadados, fora do Git, com reavaliar_pegadas.py)"}}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--medir", action="store_true")
    ap.add_argument("--avaliar", action="store_true")
    ap.add_argument("--consulta", default="")
    ap.add_argument("--titulo", default="")
    ap.add_argument("--resumo", default="")
    ap.add_argument("--regra", choices=("0.1", "0.2"), default="0.2")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    if a.avaliar:
        cos = [c for c in a.consulta.split(",") if c]
        f = avaliar_com_familia if a.regra == "0.2" else avaliar
        r = f(raiz, a.titulo, a.resumo, cos)
        print(json.dumps(r, ensure_ascii=False))
        return 0 if r["estado"] == SEGUE else 1
    if a.medir:
        m = medir(raiz)
        if a.json:
            print(json.dumps(m, ensure_ascii=False, indent=2))
            return 0
        print(f"{VERSAO_FAMILIA}: raízes da família: " + ", ".join(f"{r['forma']} ({r['termo']})" for r in m["raizes"]))
        for p in m["palavras"]:
            print(f"  {p['palavra']}: {p['entradas']} Entrada(s), {p['trechos']} Trecho(s) do acervo")
        print(f"Entradas com palavra da família e sem a forma do insumo (hoje seguem por outra forma ou descritor): {len(m['entradas_so_pela_familia'])}")
        print(f"alcance: olhado {m['alcance']['olhado']}; fora {m['alcance']['fora']}")
        return 0
    ap.error("--medir ou --avaliar")
    return 2


if __name__ == "__main__":
    sys.exit(main())
