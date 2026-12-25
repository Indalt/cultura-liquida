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
from _comum import carregar_esquema, validar_objeto  # noqa: E402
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


# ---------- a origem pelo texto e a quase cópia (deduplicar.py --fontes) ----------

def palavras_de(marca: str, n: int) -> list[str]:
    """Palavras sintéticas, todas diferentes: a obra `marca` não repete a de outra marca."""
    return [f"{marca}{''.join(chr(97 + int(d)) for d in str(k))}" for k in range(n)]


def obras(*pecas: tuple[str, str, list[str], str]) -> tuple[Path, Path]:
    """(raiz, pasta dos textos): cada peça é (Entrada, ano, palavras, tipo do arquivo lido: pdf, html ou nada)."""
    raiz = raiz_nova()
    pasta = raiz.parent / "textos"
    pasta.mkdir()
    for en, ano, ws, tipo in pecas:
        fo = gravar(raiz, None, en)
        arq = raiz / "acervo/fontes" / f"{fo['id']}.json"
        fo["referencia"].update(ano=ano, titulo=f"Obra sintética {en}")
        arq.write_text(json.dumps(fo, ensure_ascii=False), encoding="utf-8")
        if tipo == "nada":
            continue
        meio = len(ws) // 2
        (pasta / f"{en}.txt").write_text(f"[[p. 1]] {' '.join(ws[:meio])}\n[[p. 2]] {' '.join(ws[meio:])}", encoding="utf-8")
        (pasta / f"{en}.{tipo}").write_text('<html><head><meta name="citation_title" content="x"></head></html>'
                                           if tipo == "html" else "%PDF-", encoding="utf-8")
    return raiz, pasta


def fontes(raiz: Path, pasta: Path, *opcoes: str) -> tuple[str, dict]:
    """Roda a comparação; devolve a saída e as Fontes como ficaram, por Entrada."""
    r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "deduplicar.py"), "--fontes", str(pasta), "--raiz", str(raiz), *opcoes],
                       capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stdout + r.stderr
    fos = [json.loads(a.read_text(encoding="utf-8")) for a in (raiz / "acervo/fontes").glob("*.json")]
    return r.stdout, {f["entrada"]: f for f in fos}


def regra_do_texto() -> dict:
    return json.loads((RAIZ / "esquemas/valores-provisorios.json").read_text(encoding="utf-8"))["valores"]["origem_por_texto"]["valor"]


def mesma_origem() -> str:
    v = regra_do_texto()
    comum = palavras_de("comum", v["janelas_mesma_origem"] + v["palavras_por_janela"] - 1)  # o mínimo de janelas, sem folga
    sujo = [w.upper() + "," if k % 7 else w.replace("m", "ḿ", 1) for k, w in enumerate(comum)]  # caixa, vírgula e acento não contam
    raiz, pasta = obras(("EN-1155", "2004", palavras_de("a", 300) + comum, "pdf"),
                        ("EN-1156", "2011", sujo + palavras_de("b", 400), "pdf"))
    _, antes = fontes(raiz, pasta)
    assert not any(f["deriva_de"] for f in antes.values()), "sem --gravar, a comparação mudou a Fonte"
    dito, fos = fontes(raiz, pasta, "--gravar")
    a, b = fos["EN-1155"], fos["EN-1156"]
    assert b["deriva_de"] == [a["id"]] and a["deriva_de"] == [], f"a obra mais nova é a que tira da outra: {b['deriva_de']}, {a['deriva_de']}"
    p = b["linhagem"]["provas"][0]
    assert p["como"] == "texto igual" and "COMUMB," in p["trecho"] and p["localizador"].startswith("p. "), f"a prova não traz a passagem: {p}"
    ind, res = graus(raiz)
    pr = next(i for i in res if i.startswith("PR-"))
    assert res[pr]["linhagens_a_favor"] == 1, "duas obras com a mesma passagem contaram como duas origens"
    assert f"{pr}: μ 1.0 → 0.5" in dito, f"a saída não mostra o antes e o depois do grau:\n{dito}"
    return "a passagem igual, no mínimo de janelas, junta as duas obras, com a prova e o antes e o depois do grau"


def abaixo_do_limite() -> str:
    v = regra_do_texto()
    comum = palavras_de("comum", v["janelas_mesma_origem"] + v["palavras_por_janela"] - 2)  # uma janela a menos
    raiz, pasta = obras(("EN-1155", "2004", palavras_de("a", 300) + comum, "pdf"), ("EN-1156", "2011", comum + palavras_de("b", 400), "pdf"))
    dito, fos = fontes(raiz, pasta, "--gravar")
    assert not any(f["deriva_de"] for f in fos.values()), "uma janela abaixo do limite juntou as obras"
    assert "abaixo do limite" in dito, f"o par abaixo do limite não ficou à vista:\n{dito}"
    return "abaixo do limite as obras ficam separadas, e a saída o diz"


def pagina_fora() -> str:
    comum = palavras_de("comum", 400)
    raiz, pasta = obras(("EN-1155", "2004", comum, "html"), ("EN-1156", "2011", comum, "html"), ("EN-1157", "2012", [], "nada"))
    dito, fos = fontes(raiz, pasta, "--gravar")
    assert not any(f["deriva_de"] or f.get("retirado") for f in fos.values()), "a página do repositório foi comparada como se fosse a obra"
    fora = [l for l in dito.splitlines() if l.startswith("fora:")]
    assert any(fos["EN-1155"]["id"] in l and "página" in l for l in fora) and any(fos["EN-1157"]["id"] in l and "sem texto" in l for l in fora), dito
    return "a página do repositório e a obra sem texto ficam fora da comparação, ditas uma a uma"


def quase_copia() -> str:
    corpo = palavras_de("corpo", 1000)
    raiz, pasta = obras(("EN-1155", "2004", corpo + palavras_de("a", 100), "pdf"), ("EN-1156", "2011", corpo + palavras_de("b", 60), "pdf"),
                        ("EN-1157", "2015", palavras_de("c", 900), "pdf"))
    dito, fos = fontes(raiz, pasta, "--gravar")
    a, b, c = (fos[f"EN-{n}"] for n in (1155, 1156, 1157))
    assert b.get("retirado") and b["fundido_em"] == a["id"], f"a quase cópia não aponta para a Fonte principal: {b}"
    assert not a.get("retirado") and not c.get("retirado"), "a Fonte principal ou a obra diferente saiu"
    assert b["referencia"]["titulo"] and b["url"].startswith("http"), "a quase cópia perdeu os metadados ou o link"
    assert not {"perspectiva", "tipo_evidencia", "protecao"} & set(b), f"ficou mais do que os metadados: {sorted(b)}"
    assert not validar_objeto(b, carregar_esquema("fonte")), validar_objeto(b, carregar_esquema("fonte"))
    assert validar_objeto({k: v for k, v in b.items() if k != "url"}, carregar_esquema("fonte")), "quase cópia sem o link passou no esquema"
    ind, res = graus(raiz)
    pr = next(i for i in res if i.startswith("PR-"))
    assert res[pr]["linhagens_a_favor"] == 2, f"a quase cópia ainda conta como origem: {res[pr]}"
    assert any(a["id"] in m for m in res[pr]["fora_da_conta"].values()), "a Evidência da cópia saiu da conta sem o motivo"
    assert "quase cópia" in dito and a["id"] in dito
    return "a quase cópia fica só com os metadados e o link, aponta para a Fonte principal e não conta"


def parte_repetida() -> str:
    corpo = palavras_de("corpo", 500)
    raiz, pasta = obras(("EN-1155", "2004", corpo + palavras_de("a", 500), "pdf"), ("EN-1156", "2011", corpo + palavras_de("b", 500), "pdf"))
    dito, fos = fontes(raiz, pasta, "--gravar")
    assert not any(f.get("retirado") for f in fos.values()), "a obra com metade própria saiu como quase cópia"
    assert fos["EN-1156"]["deriva_de"] == [fos["EN-1155"]["id"]], "a metade repetida não juntou as origens"
    assert "49%" in dito, f"a saída não diz a maior parte repetida:\n{dito}"
    return "a obra que repete metade da outra continua Fonte, com a mesma origem"


def obra_contida() -> str:
    corpo = palavras_de("corpo", 400)
    raiz, pasta = obras(("EN-1155", "2004", corpo, "pdf"), ("EN-1156", "2011", corpo + palavras_de("b", 2000), "pdf"))
    _, fos = fontes(raiz, pasta, "--gravar")
    assert fos["EN-1155"].get("fundido_em") == fos["EN-1156"]["id"] and not fos["EN-1156"].get("retirado"), \
        "a obra que está inteira na outra é a que fica só com os metadados"
    return "a obra que está inteira dentro de outra aponta para a que a contém, mesmo mais antiga"


def declarada_continua() -> str:
    raiz, pasta = obras(("EN-1155", "2004", palavras_de("a", 300), "pdf"), ("EN-1156", "2011", palavras_de("b", 300), "pdf"),
                        ("EN-1157", "2012", palavras_de("c", 300), "pdf"))
    _, fos = fontes(raiz, pasta)
    a = fos["EN-1155"]["id"]
    gravar(raiz, [{**OBRA, "fonte": a}], "EN-1156")
    gravar(raiz, [{**OBRA, "fonte": a, "duvidosa": True, "por_que": "a fonte não diz o ano"}], "EN-1157")
    antes = {k: v["linhagem"] for k, v in fontes(raiz, pasta)[1].items()}
    depois = {k: v["linhagem"] for k, v in fontes(raiz, pasta, "--gravar")[1].items()}
    assert antes == depois, "a comparação dos textos mexeu na origem declarada ou na dúvida"
    lin = linhagens(graus(raiz)[0])
    assert lin[a] == lin[fos["EN-1156"]["id"]] != lin[fos["EN-1157"]["id"]], "a declarada junta; a dúvida fica separada"
    return "a origem que a fonte declara continua valendo, e a dúvida continua separada e marcada"


# ---------- a divergência em palavras (montar_programa.py) ----------

def divergencia() -> str:
    import montar_programa as mp
    raiz = raiz_nova()
    a, b = gravar(raiz, None), gravar(raiz, [{**OBRA}], "EN-1156")
    mp.ACERVO = raiz / "acervo"
    ind, _ = graus(raiz)
    pr = next(r for i, r in ind.items() if i.startswith("PR-") and len(r["evidencias"]) >= 2)
    evs = [ind[e] for e in pr["evidencias"]][:2]
    pr["evidencias"] = [e["id"] for e in evs]

    def ev(k, **muda):
        evs[k].update(muda)
        (raiz / "acervo/evidencias" / f"{evs[k]['id']}.json").write_text(json.dumps(evs[k], ensure_ascii=False), encoding="utf-8")

    def frase(**campos):
        return mp.grau_em_palavras({**{k: v for k, v in pr.items() if k != "tensao_interna"}, **campos})

    tr = ind[evs[0]["trecho"]]["fonte"]
    for k in (0, 1):  # os dois lados no mesmo documento
        t = ind[evs[k]["trecho"]]
        t["fonte"] = tr
        (raiz / "acervo/trechos" / f"{t['id']}.json").write_text(json.dumps(t, ensure_ascii=False), encoding="utf-8")
    ev(0, sentido="a favor", voz={"tipo": "pessoa citada em fala direta", "papel": "detentor ou mestre", "pessoa": "P-0001"})
    ev(1, sentido="divergente", voz={"tipo": "autor", "papel": "equipe da pesquisa"})
    dita = frase(estado="paracompleto", mu=0.0, **{"lambda": 0.0}, tensao_interna=[tr])
    assert dita.startswith("as fontes divergem"), f"os dois lados no mesmo documento saíram como: {dita!r}"
    um, outro = dita.split("; em sentido contrário, ")
    ref = json.loads((raiz / "acervo/fontes" / f"{tr}.json").read_text(encoding="utf-8"))["referencia"]
    assert "detentor ou mestre em " in um and um.count(str(ref["ano"])) == outro.count(str(ref["ano"])) == 1, f"falta quem diz cada lado: {dita}"
    assert "P-0001" not in dita, "o código da pessoa saiu na frase"
    ev(0, voz={"tipo": "autor"})
    assert frase(tensao_interna=[tr]).endswith("(os dois lados no mesmo documento)"), "a mesma citação nos dois lados parece engano"
    assert frase(estado="intermediário", mu=0.5, **{"lambda": 0.5}).startswith("as fontes divergem: "), "a divergência entre documentos sem os nomes"
    ev(0, sentido="divergente")
    assert "a favor, nenhuma fonte" in frase(estado="intermediário", mu=0.0, **{"lambda": 0.5}), "o lado sem fonte não ficou dito"
    assert frase(estado="paracompleto", mu=0.0, **{"lambda": 0.0}) == "as fontes não bastam para afirmar nem negar"
    assert frase(estado="verdadeiro", mu=1.0, **{"lambda": 0.0}) == "fontes independentes concordam"
    return "a divergência diz quem fala de cada lado, também quando os dois estão no mesmo documento"


if __name__ == "__main__":
    casos = {f.__name__: f for f in (campo, dentro, fora, duvidosa, texto_solto, outro_lote, validador, mesma_origem,
                                          abaixo_do_limite, pagina_fora, quase_copia, parte_repetida, obra_contida,
                                          declarada_continua, divergencia)}
    try:
        print(f"OK: {casos[sys.argv[1]]()}")
    except AssertionError as e:
        print(f"FALHOU: {e}")
        sys.exit(1)
