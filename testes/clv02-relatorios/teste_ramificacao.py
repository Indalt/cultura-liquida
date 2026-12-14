"""Caso do relatório do dia (insumo 111): a contagem da ramificação das rotinas à frente do main, contada
com o commit da própria rodada.

Monta, numa pasta temporária, um repositório de origem com `main` e `rotinas` (1 commit à frente do main
já enviado) e uma cópia de trabalho como a do runner: `rotinas` em uso, a rodada já escreveu os arquivos
e ainda não fez o commit. O commit da rodada é o segundo à frente do main.

Uso:
    python testes/clv02-relatorios/teste_ramificacao.py            # passa se o relatório disser 2
    python testes/clv02-relatorios/teste_ramificacao.py --antes    # a contagem antiga, sem o commit da rodada:
                                                                   # reprova, porque diz 1 quando são 2
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
import relatorio_dia  # noqa: E402

ESPERADO = 2


def git(pasta: Path, *args: str) -> str:
    r = subprocess.run(["git", "-c", "user.name=Teste", "-c", "user.email=teste",
                        "-c", "init.defaultBranch=main", "-c", "commit.gpgsign=false", *args],
                       cwd=pasta, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout.strip()


def montar(base: Path) -> Path:
    origem, trab = base / "origem.git", base / "trabalho"
    git(base, "init", "-q", "--bare", str(origem))
    git(base, "clone", "-q", str(origem), str(trab))
    (trab / "a.txt").write_text("main\n", encoding="utf-8")
    git(trab, "add", "-A")
    git(trab, "commit", "-q", "-m", "main")
    git(trab, "push", "-q", "origin", "HEAD:main")
    git(trab, "checkout", "-q", "-b", "rotinas")
    (trab / "b.txt").write_text("rodada de ontem\n", encoding="utf-8")
    git(trab, "add", "-A")
    git(trab, "commit", "-q", "-m", "rodada de ontem")
    git(trab, "push", "-q", "origin", "rotinas")
    git(trab, "fetch", "-q", "origin")
    # a rodada de hoje: o relatório e as rodadas escritos, o commit ainda não feito
    (trab / "c.txt").write_text("rodada de hoje\n", encoding="utf-8")
    return trab


def main() -> int:
    antes = "--antes" in sys.argv[1:]
    with tempfile.TemporaryDirectory() as t:
        trab = montar(Path(t))
        texto = relatorio_dia.ramificacao_rotinas(trab, commit_da_rodada=not antes)
    print(f"relatório: {texto}")
    if texto and f": {ESPERADO} commit(s) à frente do main" in texto:
        print(f"passa: {ESPERADO} commits à frente do main, contando o da rodada")
        return 0
    print(f"reprova: a ramificação está {ESPERADO} commits à frente do main depois do commit da rodada")
    return 1


if __name__ == "__main__":
    sys.exit(main())
