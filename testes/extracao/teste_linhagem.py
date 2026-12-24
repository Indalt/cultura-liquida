"""A linhagem da Fonte: de onde ela diz que tira a informação. Uso: teste_linhagem.py <caso>

As obras são sintéticas; o acervo de partida é o testes/extracao/raiz, copiado para uma pasta temporária.
"""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
from _acervo import carregar_acervo  # noqa: E402
from calcular_mu_lambda import calcular, linhagens  # noqa: E402
from gravar_extracao import Gravador  # noqa: E402

BASE = RAIZ / "testes" / "extracao"
SAIDA = json.loads((BASE / "saida-ok.json").read_text(encoding="utf-8"))
OBRA = {"obra": "Manual sintético da bebida, 1999", "trecho": "segundo o manual (1999), o suco é clarificado", "localizador": "p. 3"}


def raiz_nova() -> Path:
    r = Path(tempfile.mkdtemp()) / "raiz"
    shutil.copytree(BASE / "raiz", r)
    return r


def gravar(raiz: Path, deriva, entrada: str = "EN-1155") -> dict:
    """Grava um lote de uma Entrada e devolve a Fonte como ficou no disco."""
    if entrada != "EN-1155":
        en = json.loads((raiz / "entrada" / "EN-1155.json").read_text(encoding="utf-8"))
        (raiz / "entrada" / f"{entrada}.json").write_text(json.dumps({**en, "id": entrada}, ensure_ascii=False), encoding="utf-8")
    s = copy.deepcopy(SAIDA)
    s["entradas"][0].update(entrada=entrada)
    s["entradas"][0]["fonte"]["deriva_de"] = deriva
    for ev in s["entradas"][0]["evidencias"]:
        ev["arquivo_trecho"] = str(RAIZ / ev["arquivo_trecho"])
    g = Gravador("EX-0046", raiz, sem_tabela=True)
    erros = g.gravar_lote(s, {})
    assert not erros, f"o lote reprovou: {erros}"
    g.escrever()
    return next(r for r in map(lambda a: json.loads(a.read_text(encoding="utf-8")), (raiz / "acervo/fontes").glob("*.json"))
                if r["entrada"] == entrada)


def graus(raiz: Path) -> tuple[dict, dict]:
    ind, _, erros = carregar_acervo(raiz)
    assert not erros, erros
    return ind, calcular(ind)


def campo() -> str:
    fo = gravar(raiz_nova(), [OBRA])
    lin = fo.get("linhagem") or {}
    assert lin.get("estado") == "deriva", f"a fonte diz de onde tira e a linhagem ficou vazia: {fo.get('linhagem')!r}"
    p = lin["provas"][0]
    assert (p["documento"], p["trecho"]) == (OBRA["obra"], OBRA["trecho"]), f"a prova não guarda a obra e o trecho: {p}"
    return "a fonte diz de onde tira, e o campo guarda a obra com o trecho que prova"


def dentro() -> str:
    raiz = raiz_nova()
    a = gravar(raiz, None)
    b = gravar(raiz, [{**OBRA, "fonte": a["id"]}], "EN-1156")
    assert b["deriva_de"] == [a["id"]], f"a obra citada está no acervo e deriva_de ficou {b['deriva_de']}"
    ind, res = graus(raiz)
    pr = next(i for i in res if i.startswith("PR-"))
    assert res[pr]["linhagens_a_favor"] == 1 and res[pr]["mu"] == 0.5, f"duas fontes da mesma origem contaram como duas: {res[pr]}"
    return "a obra citada que está no acervo entra em deriva_de, e as duas contam uma vez"


def fora() -> str:
    raiz = raiz_nova()
    a, b = gravar(raiz, [OBRA]), gravar(raiz, [{**OBRA, "trecho": "conforme o manual de 1999"}], "EN-1156")
    assert a["deriva_de"] == b["deriva_de"] == [], "documento fora do acervo não vira Fonte"
    ind, res = graus(raiz)
    pr = next(i for i in res if i.startswith("PR-"))
    assert res[pr]["linhagens_a_favor"] == 1, "duas fontes que tiram do mesmo documento fora do acervo contaram como duas"
    c = gravar(raiz, [{**OBRA, "obra": "Outro manual sintético, 2001"}], "EN-1157")
    lin = linhagens(graus(raiz)[0])
    assert lin[a["id"]] == lin[b["id"]] != lin[c["id"]], "o documento diferente não pode juntar"
    return "duas fontes que tiram do mesmo documento fora do acervo contam uma vez; de documentos diferentes, duas"


def duvidosa() -> str:
    raiz = raiz_nova()
    a = gravar(raiz, None)
    b = gravar(raiz, [{**OBRA, "fonte": a["id"], "duvidosa": True, "por_que": "a fonte não diz o ano"}], "EN-1156")
    assert b["deriva_de"] == [] and b["linhagem"]["estado"] == "por conferir", f"a dúvida foi completada: {b['linhagem']}"
    assert b["linhagem"]["provas"][0]["por_que"], "a dúvida ficou sem o porquê"
    lin = linhagens(graus(raiz)[0])
    assert lin[a["id"]] != lin[b["id"]], "o caso duvidoso juntou as fontes"
    return "o caso duvidoso fica marcado, com o porquê, e não junta as fontes"


def texto_solto() -> str:
    fo = gravar(raiz_nova(), "processo administrativo e documentos do órgão")
    lin = fo.get("linhagem") or {}
    assert lin.get("estado") == "por conferir" and "processo administrativo" in lin.get("diz", ""), \
        f"o que a fonte diz ficou só na nota: {fo.get('linhagem')!r}"
    return "o que o avaliador escreve em texto solto fica por conferir, à vista, nunca em branco"


def outro_lote() -> str:
    raiz = raiz_nova()
    gravar(raiz, [OBRA])
    fo = gravar(raiz, None)
    assert (fo.get("linhagem") or {}).get("estado") == "deriva", "o segundo lote da mesma fonte apagou a linhagem"
    return "a fonte lida em mais de um lote não perde a linhagem"


def validador() -> str:
    raiz = raiz_nova()
    fo = gravar(raiz, [OBRA])
    arq = raiz / "acervo/fontes" / f"{fo['id']}.json"

    def reprova(muda, espera: str):
        r = json.loads(json.dumps(fo))
        muda(r)
        arq.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
        s = subprocess.run([sys.executable, str(RAIZ / "scripts/validar_acervo.py"), "--raiz", str(raiz)],
                           capture_output=True, text=True, encoding="utf-8", env={**__import__("os").environ, "PYTHONUTF8": "1"})
        assert s.returncode == 1 and espera in s.stdout, f"passou sem {espera!r}: {s.stdout[-400:]}"
    diz = "de onde a fonte diz que tira a informação: um manual"
    reprova(lambda r: (r.pop("linhagem", None), r.update(nota=diz)), "linhagem em branco")
    reprova(lambda r: r["linhagem"]["provas"][0].pop("trecho"), "trecho")
    reprova(lambda r: r["linhagem"]["provas"][0].update(fonte=fo["id"]), "deriva_de")
    return "o validador reprova a linhagem em branco, a prova sem trecho e a prova que não bate com deriva_de"


if __name__ == "__main__":
    casos = {f.__name__: f for f in (campo, dentro, fora, duvidosa, texto_solto, outro_lote, validador)}
    try:
        print(f"OK: {casos[sys.argv[1]]()}")
    except AssertionError as e:
        print(f"FALHOU: {e}")
        sys.exit(1)
