"""Confere o glossário da casa (insumo 145): cada nome numa linha da tabela, cada caminho citado em
"Onde aparece" existe na pasta, e o nome 'insumo' tem os dois sentidos separados (o item do backlog e o
insumo do eixo X do grafo; D-062). Sem IA; não muda nada.

Uso: python testes/clv02-casa/conferir_glossario.py [GLOSSARIO.md]
Código 0 = em ordem; 1 = algo a corrigir (a saída diz o quê).
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
OBRIGATORIOS = ["cartão", "quadro", "bastão", "trilha", "lote", "habilidade", "falta", "insumo",
                "módulo", "sprint", "backlog", "item do backlog"]


def main() -> int:
    arq = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "GLOSSARIO.md"
    arq = arq if arq.is_absolute() else RAIZ / arq
    texto = arq.read_text(encoding="utf-8")
    linhas = [l for l in texto.splitlines() if l.startswith("| **")]
    nomes = {}
    for l in linhas:
        cel = [c.strip() for c in l.strip().strip("|").split("|")]
        nomes[re.sub(r"\*", "", cel[0]).strip().lower()] = cel
    problemas = [f"nome ausente do glossário: {n}" for n in OBRIGATORIOS if n not in nomes]
    for nome, cel in nomes.items():
        if len(cel) != 4:
            problemas.append(f"linha de {nome!r} sem as 4 colunas (nome, o que é, termo comum, onde aparece)")
            continue
        for cam in re.findall(r"`([^`]+)`", cel[3]):
            if "/" in cam or cam.endswith((".md", ".py", ".json", ".yml")):
                if not (RAIZ / cam.rstrip("/")).exists():
                    problemas.append(f"{nome}: caminho citado que não existe: {cam}")
    ins = nomes.get("insumo", ["", "", "", ""])
    if not ("eixo x" in ins[1].lower() and "backlog" in ins[1].lower()):
        problemas.append("a linha de 'insumo' não separa o eixo X do item do backlog")
    for p in problemas:
        print("A CORRIGIR:", p)
    print(f"glossário: {len(nomes)} nomes; " + ("em ordem" if not problemas else f"{len(problemas)} a corrigir"))
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
