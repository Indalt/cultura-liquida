"""Guarda do envio da rotina com IA (insumo 126, com o 113; K-113; D-038): o gancho `pre-push` chama este
script, e ele recusa que a camada 2 envie ao main.

Quem propõe não aprova (D-038): a rotina com IA propõe numa ramificação `claude/rotina-ia-*` e quem junta
ao main é o portão da camada 2 (`.github/workflows/rotina-ia-juncao.yml`). A proteção do main no GitHub não
pode barrar a rotina sem barrar também o dono, porque o envio sai com a mesma identidade (insumo 126); por
isso a barreira fica aqui, na própria cópia em que a rotina trabalha: com `CL_GRAVADOR=rotina-ia` (o
gravador da camada 2, insumo 129), todo envio a outra referência que não `refs/heads/claude/rotina-ia-*`
(ou `claude/rotina-ia-gemini-*`) é recusado antes de sair. Sem esse gravador (as conversas de trabalho, a
rotina diária sem IA), o script deixa passar sem olhar.

Instalação: `git config core.hooksPath .githooks` (o roteiro da rotina com IA faz isso no passo 1; o
`scripts/rotina_ia.py enviar` também se recusa a enviar sem a ramificação própria).

Uso (pelo Git, no gancho `pre-push`): python scripts/guarda_push.py <remoto> <url>  < linhas do Git
Cada linha: <ref local> <sha local> <ref remota> <sha remoto>.
Código 0 = pode seguir; 1 = recusado.
"""
from __future__ import annotations

import os
import re
import sys

VERSAO = "guarda-push-0.1"
GRAVADOR_DA_CAMADA_2 = "rotina-ia"
PERMITIDAS = re.compile(r"^refs/heads/claude/rotina-ia-[\w.-]+$")


def recusadas(linhas: list[str]) -> list[str]:
    fora = []
    for linha in linhas:
        partes = linha.split()
        if len(partes) >= 3 and not PERMITIDAS.match(partes[2]):
            fora.append(partes[2])
    return fora


def main() -> int:
    if os.environ.get("CL_GRAVADOR") != GRAVADOR_DA_CAMADA_2:
        return 0
    fora = recusadas(sys.stdin.read().splitlines())
    if fora:
        print(f"{VERSAO}: envio recusado: a rotina com IA (CL_GRAVADOR={GRAVADOR_DA_CAMADA_2}) só envia a "
              f"refs/heads/claude/rotina-ia-*; quem junta ao main é o portão da camada 2 (D-038; insumo 126). "
              f"Recusadas: {', '.join(fora)}", file=sys.stderr)
        return 1
    print(f"{VERSAO}: envio à ramificação própria da rotina com IA; pode seguir")
    return 0


if __name__ == "__main__":
    sys.exit(main())
