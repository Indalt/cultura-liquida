"""Lê as Entradas novas e devolve o que o curador confere."""
# a forma de um Termo vem do acervo, nunca de uma lista no código
DATA_PADRAO = "AAAA-MM-DD"


def ler(termo: str) -> str:
    return f"conferir {termo}"
