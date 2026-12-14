"""Mede no acervo e nas Entradas os fatos da coleta verificada (sem IA) e os entrega ao contrato
`contratos/ColetaVerificada.lean`, que dá o veredito.

A regra vem do princípio 1 da Fundação (transparência e rastreabilidade), do princípio 10
(a quarentena não descarta) e do valor `normalizacao_e_limiar` de `esquemas/valores-provisorios.json` (o trecho
vale localizado por script, com grau de 0,9 para cima; abaixo disso é Falta, nunca completado).

A cadeia conferida, de ponta a ponta:
  Proposição → Evidência → Trecho → Fonte → Entrada
e, no caminho, que a pessoa aparece só por código.

Uso:
    python scripts/conferir_coleta.py [--raiz CAMINHO] [--fatos SAIDA.json] [--detalhe]
        mede e grava os fatos (padrão: imprime o JSON)
    python scripts/conferir_coleta.py --veredito [--raiz CAMINHO]
        mede e roda o contrato no Lean (LEAN_BIN ou `lean` no PATH); código 0 = coleta verificada
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

VERSAO = "conferir-coleta-0.1"
AQUI = Path(__file__).resolve().parent
CONTRATO = AQUI.parent / "contratos" / "ColetaVerificada.lean"


def carregar(pasta: Path) -> dict[str, dict]:
    reg = {}
    for f in sorted(pasta.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        reg[d.get("id") or d.get("codigo") or f.stem] = d
    return reg


def limiar(raiz: Path) -> float:
    v = json.loads((raiz / "esquemas" / "valores-provisorios.json").read_text(encoding="utf-8"))
    return float(v["valores"]["normalizacao_e_limiar"]["valor"]["limiar_semelhanca"]) \
        if "valores" in v else float(_achar(v, "limiar_semelhanca"))


def _achar(d, chave):
    if isinstance(d, dict):
        if chave in d:
            return d[chave]
        for x in d.values():
            r = _achar(x, chave)
            if r is not None:
                return r
    elif isinstance(d, list):
        for x in d:
            r = _achar(x, chave)
            if r is not None:
                return r
    return None


def medir(raiz: Path) -> tuple[dict, dict]:
    a = raiz / "acervo"
    pr, ev, tr, fo = (carregar(a / p) for p in ("proposicoes", "evidencias", "trechos", "fontes"))
    pe = carregar(a / "pessoas")
    en = carregar(raiz / "entrada")
    lim = limiar(raiz)
    det: dict[str, list[str]] = {}

    def anota(nome, item):
        det.setdefault(nome, []).append(item)

    for pid, p in pr.items():
        evs = p.get("evidencias") or []
        if not evs:
            anota("proposicoesSemEvidencia", pid)
        for e in evs:
            if e not in ev:
                anota("evidenciasCitadasAusentes", f"{pid}->{e}")
            elif ev[e].get("proposicao") != pid:
                anota("evidenciasSemVolta", f"{pid}->{e}")
    for eid, e in ev.items():
        if e.get("proposicao") not in pr:
            anota("evidenciasOrfas", eid)
        t = e.get("trecho")
        if t not in tr:
            anota("evidenciasSemTrecho", eid)
    usados = {e.get("trecho") for e in ev.values()}
    for tid, t in tr.items():
        if t.get("fonte") not in fo:
            anota("trechosSemFonte", tid)
        if tid in usados:
            g = t.get("grau_semelhanca")
            if t.get("estado") != "localizado" or not isinstance(g, (int, float)) or g < lim:
                anota("trechosNaoLocalizadosEmUso", tid)
            if not t.get("hash") or not t.get("texto_exato"):
                anota("trechosSemHashOuTexto", tid)
    for fid, f in fo.items():
        link = f.get("url") or (f.get("referencia") or {}).get("link_permanente")
        if not link:
            anota("fontesSemLink", fid)
        e = f.get("entrada")
        if e and e not in en:
            anota("fontesComEntradaAusente", fid)
        elif e and en[e].get("estado") == "bruto":
            anota("fontesComEntradaEmBruto", f"{fid}<-{e}")
    com_fonte = {f.get("entrada") for f in fo.values()}
    for eid, e in en.items():
        if e.get("estado") in ("extraído", "extraido") and eid not in com_fonte:
            anota("entradasExtraidasSemFonte", eid)
    for cod, p in pe.items():
        if any(k in p for k in ("nome", "nome_completo", "apelido")):
            anota("pessoasComNome", cod)
    estados = {}
    for e in en.values():
        estados[e.get("estado")] = estados.get(e.get("estado"), 0) + 1
    fatos = {k: len(det.get(k, [])) for k in (
        "proposicoesSemEvidencia", "evidenciasCitadasAusentes", "evidenciasSemVolta", "evidenciasOrfas",
        "evidenciasSemTrecho", "trechosSemFonte", "trechosNaoLocalizadosEmUso", "trechosSemHashOuTexto",
        "fontesSemLink", "fontesComEntradaAusente", "fontesComEntradaEmBruto",
        "entradasExtraidasSemFonte", "pessoasComNome")}
    fatos["entradasEmBruto"] = estados.get("bruto", 0)
    fatos["entradasLidas"] = sum(v for k, v in estados.items() if k != "bruto")
    contexto = {"versao": VERSAO, "limiar": lim, "proposicoes": len(pr), "evidencias": len(ev),
                "trechos": len(tr), "fontes": len(fo), "entradas": len(en), "estados": estados}
    return fatos, {"contexto": contexto, "detalhe": det}


def lean_bin() -> str:
    for c in (os.environ.get("LEAN_BIN"), shutil.which("lean"), "/opt/leanx/lean-4.36.0-linux/bin/lean"):
        if c and Path(c).exists():
            return c
    sys.exit("Lean 4 não encontrado: defina LEAN_BIN (Lean 4.36.0, sem Mathlib).")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raiz", default=".")
    ap.add_argument("--fatos")
    ap.add_argument("--detalhe", action="store_true")
    ap.add_argument("--veredito", action="store_true")
    a = ap.parse_args()
    raiz = Path(a.raiz).resolve()
    fatos, extra = medir(raiz)
    if a.fatos:
        Path(a.fatos).write_text(json.dumps(fatos, ensure_ascii=False, indent=1), encoding="utf-8")
    if not a.veredito:
        print(json.dumps({"fatos": fatos, **(extra if a.detalhe else {"contexto": extra["contexto"]})},
                         ensure_ascii=False, indent=1))
        return 0
    with tempfile.TemporaryDirectory() as tmp:
        arq = Path(tmp) / "fatos.json"
        arq.write_text(json.dumps(fatos), encoding="utf-8")
        p = subprocess.run([lean_bin(), "--run", str(CONTRATO), str(arq)], capture_output=True, text=True, timeout=300)
    print(p.stdout, end="")
    print(p.stderr, end="", file=sys.stderr)
    print(f"{VERSAO}: {extra['contexto']['proposicoes']} Proposições, {extra['contexto']['evidencias']} Evidências, "
          f"{extra['contexto']['entradas']} Entradas medidas")
    return p.returncode


if __name__ == "__main__":
    sys.exit(main())
