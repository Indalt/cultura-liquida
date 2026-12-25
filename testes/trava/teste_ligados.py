"""Quais casos a suíte roda no commit: os ligados aos arquivos mudados. Uso: teste_ligados.py <caso>

O projeto é sintético, montado numa pasta temporária.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
from rodar_testes import casos_ligados, mudados_no_commit  # noqa: E402

ARQUIVOS = {
    "scripts/_base.py": "X = 1\n",
    "scripts/_comum.py": "def carregar_esquema(n): ...\n",
    "scripts/soma.py": '"""Não usa o conta.py."""\nfrom _base import X\n',
    "scripts/conta.py": 'import subprocess\nsubprocess.run(["soma.py"])\nLISTA = "regras/lista.json"\n',
    "scripts/valida.py": "from _comum import carregar_esquema\ncarregar_esquema('obra')\n",
    "scripts/varre.py": "print('varre o projeto')\n",
    "scripts/sozinho.py": "print('sem teste')\n",
    "esquemas/obra.schema.json": "{}",
    "testes/nucleo/entrada.json": "{}",
    "testes/nucleo/casos.json": json.dumps({"casos": [
        {"nome": "soma", "comando": ["scripts/soma.py", "testes/nucleo/entrada.json"]},
        {"nome": "varre", "comando": ["scripts/varre.py"]}]}),
    "testes/coleta/casos.json": json.dumps({"casos": [
        {"nome": "conta", "comando": ["scripts/conta.py", "--raiz", "testes/coleta/raiz"]},
        {"nome": "valida", "comando": ["scripts/valida.py", "testes/coleta/x.json"]}]}),
    "testes/extracao/teste_direto.py": "import sys\nfrom valida import *\n",
    "testes/extracao/casos.json": json.dumps({"casos": [{"nome": "direto", "comando": ["testes/extracao/teste_direto.py", "a"]}]}),
    "esquemas/exemplos/casos.json": json.dumps({"casos": [{"nome": "contrato", "esquema": "obra", "entrada": "esquemas/exemplos/o.json"}]}),
}


def projeto() -> Path:
    r = Path(tempfile.mkdtemp())
    for rel, texto in ARQUIVOS.items():
        (r / rel).parent.mkdir(parents=True, exist_ok=True)
        (r / rel).write_text(texto, encoding="utf-8")
    return r


def nomes(raiz: Path, *mudados: str) -> set[str] | None:
    casos, _ = casos_ligados(raiz, list(mudados))
    return None if casos is None else {json.loads((raiz / a).read_text(encoding="utf-8"))["casos"][k]["nome"] for a, k in casos}


def ligados() -> str:
    r = projeto()
    assert nomes(r, "scripts/conta.py") == {"conta", "varre"}, f"só o caso que roda o script e o que varre o projeto: {nomes(r, 'scripts/conta.py')}"
    assert nomes(r, "scripts/_base.py") == {"soma", "conta", "varre"}, f"quem importa e quem chama por fora: {nomes(r, 'scripts/_base.py')}"
    assert nomes(r, "testes/nucleo/entrada.json") == {"soma", "varre"}, nomes(r, "testes/nucleo/entrada.json")
    assert nomes(r, "esquemas/obra.schema.json") == {"contrato", "valida", "direto", "varre"}, nomes(r, "esquemas/obra.schema.json")
    assert nomes(r, "testes/extracao/teste_direto.py") == {"direto", "varre"}, nomes(r, "testes/extracao/teste_direto.py")
    return "roda o caso que usa o arquivo mudado, direto, por importação, por chamada ou por esquema, e o que varre o projeto"


def na_duvida_tudo() -> str:
    r = projeto()
    for m in ("scripts/sozinho.py", ".githooks/pre-commit", "scripts/apagado.py"):
        assert nomes(r, m) is None, f"{m}: nenhum caso o alcança e a suíte inteira não rodou"
        assert nomes(r, "scripts/conta.py", m) is None, "um arquivo conhecido escondeu o desconhecido"
        assert m in casos_ligados(r, [m])[1], "não diz por que rodou tudo"
    return "sem saber quais são os casos do arquivo, roda a suíte inteira e diz por quê"


def fora_do_codigo() -> str:
    r = projeto()
    assert nomes(r, "trilhas/RETOMAR.md", "testes/trava-testes.json") == set(), "texto e registro da trava não pedem caso"
    subprocess.run(["git", "init", "-q"], cwd=r, check=True)
    subprocess.run(["git", "add", "scripts/conta.py"], cwd=r, check=True)
    assert mudados_no_commit(r) == ["scripts/conta.py"], f"só o que vai no commit: {mudados_no_commit(r)}"
    return "o texto e o registro da trava não pedem caso, e só conta o que vai no commit"


def em_cadeia() -> str:
    r = projeto()
    (r / "testes/rotinas").mkdir()
    (r / "testes/rotinas/casos.json").write_text(json.dumps({"casos": [
        {"nome": "deixa o lote", "comando": ["scripts/soma.py", "--rotulo", "TESTE-A", "testes/rotinas/a.json"]},
        {"nome": "outro lote", "comando": ["scripts/soma.py", "--rotulo", "TESTE-A2", "testes/rotinas/a.json"]},
        {"nome": "usa o lote", "comando": ["scripts/conta.py", "--raiz", "testes/rotinas/raiz", "--apagar", "TESTE-A"]},
        {"nome": "deixa a pasta", "comando": ["scripts/valida.py", "testes/rotinas/x.json", "--saida=.saida-testes/p"]},
        {"nome": "usa a pasta", "comando": ["scripts/conta.py", "--raiz", "testes/rotinas/raiz", ".saida-testes/p/sub"]}]}), encoding="utf-8")
    cadeia = {"deixa o lote", "usa o lote", "deixa a pasta", "usa a pasta"}
    tem = nomes(r, "scripts/conta.py")
    assert tem == {"conta", "varre"} | cadeia, f"o caso que usa o que outro deixou correu sem ele, ou veio lote alheio: {tem}"
    tem = nomes(r, "scripts/valida.py")
    assert {"deixa a pasta", "usa a pasta"} <= tem and "usa o lote" not in tem, f"mudou quem deixa a pasta e quem a usa não correu: {tem}"
    return "o caso que usa a pasta ou o lote que outro deixou corre junto com ele, nos dois sentidos"


if __name__ == "__main__":
    casos = {f.__name__: f for f in (ligados, na_duvida_tudo, fora_do_codigo, em_cadeia)}
    try:
        print(f"OK: {casos[sys.argv[1]]()}")
    except AssertionError as e:
        print(f"FALHOU: {e}")
        sys.exit(1)
