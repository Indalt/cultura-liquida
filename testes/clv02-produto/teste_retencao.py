"""O site só mostra o que a política deixa, registro a registro. Uso: teste_retencao.py <caso>"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
from politica_publicacao import carregar_politica, faltas_que_barram, pode_publicar  # noqa: E402
import site_publico as site  # noqa: E402


def politica() -> dict:
    return {**carregar_politica(), "status_publicaveis": ["ficha montada"]}


def gerar(raiz: Path = RAIZ) -> tuple[dict, Path]:
    saida = Path(tempfile.mkdtemp()) / "site"
    return site.gerar(raiz, politica(), saida), saida


def registro(rid: str) -> dict:
    return json.loads(next((RAIZ / "acervo").rglob(f"{rid}.json")).read_text(encoding="utf-8"))


def retencao() -> str:
    r, s = gerar()
    d = json.loads((s / "dados" / "CL-0001.json").read_text(encoding="utf-8"))
    pol, barra = politica(), faltas_que_barram(RAIZ)
    saiu = d["proposicoes"] + d["evidencias"]
    assert d["proposicoes"], "nenhuma Proposição saiu"
    ruins = [x["id"] for x in saiu if pode_publicar(registro(x["id"]), RAIZ, pol, barra)]
    assert not ruins, f"{len(ruins)} registro(s) retido(s) pela política saíram: {ruins[:4]}"
    texto = "\n".join(p.read_text(encoding="utf-8") for p in s.rglob("*") if p.suffix in (".html", ".json"))
    assert not re.search(r"(?<![\w-])P-\d{4,}", texto), "código de pessoa no site"
    assert d["retidas"]["evidencias"] > 0 and "não aparecem" in (s / "CL-0001.html").read_text(encoding="utf-8"), \
        "a página não diz quantos registros ficaram de fora"
    assert not site.conferir(s, politica(), RAIZ), "o site gerado não passa na própria conferência"
    return "só sai o que a política deixa, e a página diz quantos registros ficaram de fora"


def conferencia() -> str:
    _, s = gerar()
    arq = s / "dados" / "CL-0001.json"
    d = json.loads(arq.read_text(encoding="utf-8"))
    pol, barra = politica(), faltas_que_barram(RAIZ)
    ruim = next(e for e in map(lambda a: json.loads(a.read_text(encoding="utf-8")), sorted((RAIZ / "acervo/evidencias").glob("*.json")))
                if pode_publicar(e, RAIZ, pol, barra))
    d["evidencias"].append({"id": ruim["id"], "nota": "fala de P-0001"})
    arq.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    erros = " | ".join(site.conferir(s, politica(), RAIZ))
    assert ruim["id"] in erros and "código de pessoa" in erros, f"a conferência não viu: {erros or 'nada'}"
    return "a conferência acusa registro retido e código de pessoa"


def estado() -> str:
    antes = site.carregar_acervo

    def trocado(raiz):
        r = antes(raiz)
        r[0]["CL-0001"]["estado"] = "ficha em montagem"
        return r
    site.carregar_acervo = trocado
    r, s = gerar()
    assert not r["publicadas"] and any("CL-0001" in x and "não bate" in x for x in r["fora"]), f"estado divergente passou: {r['fora']}"
    return "ficha e CLB com estados diferentes: a ficha não sai, e o relatório diz por quê"


if __name__ == "__main__":
    try:
        print(f"OK: {({'retencao': retencao, 'conferencia': conferencia, 'estado': estado})[sys.argv[1]]()}")
    except AssertionError as e:
        print(f"FALHOU: {e}")
        sys.exit(1)
