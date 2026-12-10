"""Monta 06_jogo/cenario-01-cauim.html a partir de 06_jogo/src/cenario-01.html: troca {{inner:nome}} pelo conteudo do SVG em 04_assets/svg/nome.svg
(os id="..." viram data-p="..." para nao haver ids repetidos quando a mesma peca aparece mais de uma vez). O resultado abre com duplo clique, sem internet."""
import os, re

J = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(J, "06_jogo", "src", "cenario-01.html"), encoding="utf-8").read()


def inner(m):
    nome = m.group(1)
    svg = open(os.path.join(J, "04_assets", "svg", nome + ".svg"), encoding="utf-8").read()
    corpo = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    return re.sub(r'\bid="([^"]+)"', r'data-p="\1"', corpo)


saida = re.sub(r"\{\{inner:([a-z0-9_]+)\}\}", inner, src)
sobra = re.findall(r"\{\{[^}]*\}\}", saida)
assert not sobra, sobra
destino = os.path.join(J, "06_jogo", "cenario-01-cauim.html")
open(destino, "w", encoding="utf-8", newline="\n").write(saida)
print("ok:", destino, len(saida) // 1024, "KB")
