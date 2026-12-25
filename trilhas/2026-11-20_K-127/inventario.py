"""K-127 (D-059): inventário por script, sem IA — quem usa cada script, esquema e habilidade.

Uso vivo = citado pelo nome em: .github/workflows, .githooks, scripts/ (outro script), testes/ e os
casos das habilidades, .claude/ (agentes e habilidades), ambientes/rotinas.json, AGENTS.md, CLAUDE.md,
README. A trilha (trilhas/, logs) não conta como uso vivo: é registro do caminho, que não se limpa.
Saída: lista.md nesta pasta (uma linha por item: usado por; proposta fica / olhar). Não muda nada.
Uso: python trilhas/2026-11-20_K-127/inventario.py   (PYTHONUTF8=1)
     python trilhas/2026-11-20_K-127/inventario.py --saida <arquivo.md>   (grava noutro lugar; a lista.md
         desta pasta tem, depois da parte gerada, a tabela de decisões, que a geração por cima apagaria)
     python trilhas/2026-11-20_K-127/inventario.py --conferir [--lista <lista.md>]   (não grava nada:
         reprova, código 1, se algum item sem uso vivo de hoje não tem linha na tabela de decisões; insumo 94)
"""
import argparse
import pathlib
import re
import sys

_RAIZ_REPO = pathlib.Path(__file__).resolve().parents[2]
# --raiz <pasta> (relativa à raiz do repositório): conferir outra árvore, como a dos testes, sem depender do estado do dia
RAIZ = (_RAIZ_REPO / sys.argv[sys.argv.index("--raiz") + 1]).resolve() if "--raiz" in sys.argv[:-1] else _RAIZ_REPO
PASTA = pathlib.Path(__file__).resolve().parent
LUGARES = {
    "workflows": list((RAIZ / ".github" / "workflows").glob("*.yml")),
    "gancho": list((RAIZ / ".githooks").glob("*")),
    "scripts": list((RAIZ / "scripts").glob("*.py")),
    "testes": [p for p in (RAIZ / "testes").rglob("*") if p.is_file() and p.suffix in (".json", ".py", ".md")
               and "fixtures" not in p.parts],
    "harness": [p for p in (RAIZ / ".claude").rglob("*") if p.is_file() and p.suffix in (".md", ".json", ".py")],
    "esquemas": list((RAIZ / "esquemas").glob("*.json")),
    "rotinas": [RAIZ / "ambientes" / "rotinas.json", RAIZ / "ambientes" / "adaptadores.json"],
    "regras": [RAIZ / x for x in ("AGENTS.md", "CLAUDE.md", "README.md") if (RAIZ / x).exists()],
}
TEXTO = {k: [(p, p.read_text(encoding="utf-8", errors="ignore")) for p in v if p.exists()] for k, v in LUGARES.items()}


def usos(alvo: pathlib.Path, nome: str) -> list[str]:
    if nome.endswith(".schema.json"):  # esquema: citado pelo nome inteiro, por "x.schema" ou pela chave "x" entre aspas
        b = re.escape(nome[: -len(".schema.json")])
        pad = re.compile(rf"{b}\.schema|[\"']{b}[\"']")
    else:
        pad = re.compile(r"(?<![\w-])" + re.escape(nome) + r"(?![\w-])")
    achados = []
    for lugar, arqs in TEXTO.items():
        n = sum(1 for p, t in arqs if p != alvo and pad.search(t))  # os dois saem da mesma RAIZ
        if n:
            achados.append(f"{lugar} {n}")
    return achados


def gerar():
    linhas = ["# Inventário do K-127 (D-059), por script, sem IA", "",
              "Gerado por `inventario.py`. 'Usado por' conta arquivos que citam o nome fora da trilha. "
              "Sem uso vivo = candidato a sair (fica no histórico do Git); a decisão de cada linha vai na lista do lote.", ""]
    grupos = [("Scripts", sorted((RAIZ / "scripts").glob("*.py")), lambda p: p.stem),
              ("Esquemas", sorted((RAIZ / "esquemas").glob("*.json")), lambda p: p.name),
              ("Habilidades", sorted(p for p in (RAIZ / ".claude" / "skills").iterdir() if p.is_dir()), lambda p: p.name),
              ("Agentes", sorted((RAIZ / ".claude" / "agents").glob("*.md")), lambda p: p.stem)]
    sem_uso = []
    for titulo, itens, nome in grupos:
        linhas += [f"## {titulo}", "", "| Item | Usado por | Proposta |", "|---|---|---|"]
        for p in itens:
            if p.name.startswith("_") and p.suffix == ".py":
                u = usos(p, p.stem) or ["(módulo interno)"]
            else:
                u = usos(p, nome(p))
            prop = "fica" if u else "olhar: sem uso vivo"
            if not u:
                sem_uso.append(f"{titulo}: {p.relative_to(RAIZ).as_posix()}")
            linhas.append(f"| `{p.relative_to(RAIZ).as_posix()}` | {', '.join(u) or '—'} | {prop} |")
        linhas.append("")
    linhas += ["## Sem uso vivo", ""] + [f"- {s}" for s in sem_uso]
    return linhas, sem_uso


def conferir(lista: pathlib.Path, sem_uso: list[str]) -> int:
    texto = lista.read_text(encoding="utf-8")
    decisoes = texto.split("## Decisões por item", 1)[1] if "## Decisões por item" in texto else ""
    faltam = [s.split(": ", 1)[1] for s in sem_uso if f"`{s.split(': ', 1)[1]}`" not in decisoes]
    for f in faltam:
        print(f"sem decisão na lista: {f} (sem uso vivo hoje)")
    print(f"{len(sem_uso)} sem uso vivo; " + ("lista fechada: todos com decisão" if not faltam else f"{len(faltam)} sem decisão"))
    return 1 if faltam else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--saida", type=pathlib.Path, default=PASTA / "lista.md")
    ap.add_argument("--conferir", action="store_true")
    ap.add_argument("--raiz", help="outra árvore, relativa à raiz do repositório (testes)")
    ap.add_argument("--lista", type=pathlib.Path, default=PASTA / "lista.md")
    a = ap.parse_args()
    linhas, sem_uso = gerar()
    if a.conferir:
        lista = a.lista if a.lista.is_absolute() else RAIZ / a.lista
        return conferir(lista, sem_uso)
    a.saida.write_text("\n".join(linhas) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(sem_uso)} sem uso vivo"); print("\n".join(sem_uso))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
