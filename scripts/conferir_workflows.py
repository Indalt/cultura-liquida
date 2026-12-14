"""Conferência dos workflows da rotina com IA (conferir-workflows-0.1; insumos 126 e 113; D-038, D-056).

A rotina com IA propõe e não junta: grava só na ramificação própria `claude/rotina-ia-*`, e quem leva a
proposta ao main é a junção (`rotina-ia-juncao.yml`), depois do portão da camada 2. A proteção do main por
regra do GitHub não se configura pelo repositório; esta conferência é a barreira que fica no repositório,
lendo os workflows linha a linha (sem IA, sem biblioteca de fora):

- workflow da rotina com IA (nome `rotina-ia-*`, ou que chama `rotina_ia.py`, `gemini_agente.py` ou usa a
  chave do Gemini), fora a junção: nenhum `git push` ao main; nenhum `git push` solto (o envio é pelo
  `rotina_ia.py enviar`, que recusa ramificação que não seja `claude/rotina-ia-*`); sem o `ROTINAS_TOKEN`
  (o token que grava no main); `CL_GRAVADOR`, quando posto, é `rotina-ia` (a faixa da camada 2; insumo 129);
- a junção (o workflow que roda `portao_camada2.py`): o passo que envia ao main só roda com o portão
  passando (`if:` com `steps.portao.outputs.passa == '1'`).

Uso:
    python scripts/conferir_workflows.py                    # .github/workflows
    python scripts/conferir_workflows.py --pasta <pasta>    # outra pasta (os casos de teste usam)
Código 0 = passa; 1 = algum workflow quebra a regra (dito por linha).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

VERSAO = "conferir-workflows-0.1"
RAIZ = Path(__file__).resolve().parent.parent
PUSH = re.compile(r"\bgit\b(?:\s+-c\s+\S+|\s+-\S+)*\s+push\b")
AO_MAIN = re.compile(r"(:|\s)(refs/heads/)?main\b")
PORTAO_PASSA = re.compile(r"steps\.portao\.outputs\.passa\s*==\s*'1'")


def sem_comentario(linha: str) -> str:
    return "" if linha.lstrip().startswith("#") else re.sub(r"\s#\s.*$", "", linha)


def passos(linhas: list[str]) -> list[list[tuple[int, str]]]:
    """Os passos (listas de (número da linha, linha)) do primeiro bloco `steps:` de cada job."""
    saida, atual, recuo = [], None, None
    for n, linha in enumerate(linhas, 1):
        if re.match(r"^\s*steps:\s*$", linha):
            recuo, atual = None, None
            continue
        m = re.match(r"^(\s*)- ", linha)
        if m and (recuo is None or len(m.group(1)) == recuo) and (atual is not None or recuo is None):
            recuo = len(m.group(1))
            atual = [(n, linha)]
            saida.append(atual)
        elif atual is not None:
            if linha.strip() and len(linha) - len(linha.lstrip()) < (recuo or 0):
                atual = None
            else:
                atual.append((n, linha))
    return saida


def conferir(arq: Path) -> list[str]:
    texto = arq.read_text(encoding="utf-8")
    linhas = texto.splitlines()
    vivas = [(n, sem_comentario(x)) for n, x in enumerate(linhas, 1)]
    juncao = any("portao_camada2.py" in x for _, x in vivas)
    nome = re.search(r"^name:\s*(\S+)", texto, re.M)
    ia = (not juncao) and ((nome and nome.group(1).startswith("rotina-ia")) or any(
        k in x for _, x in vivas for k in ("rotina_ia.py", "gemini_agente.py", "GEMINI_API_KEY")))
    erros = []
    if ia:
        for n, x in vivas:
            if PUSH.search(x):
                if AO_MAIN.search(x):
                    erros.append(f"{arq.name}:{n}: a rotina com IA envia ao main (só a junção, depois do portão; insumo 126)")
                else:
                    erros.append(f"{arq.name}:{n}: git push solto; o envio da rotina com IA é pelo rotina_ia.py enviar "
                                 "(só claude/rotina-ia-*)")
            if "ROTINAS_TOKEN" in x:
                erros.append(f"{arq.name}:{n}: a rotina com IA usa o ROTINAS_TOKEN, que grava no main")
            m = re.search(r"CL_GRAVADOR:\s*\"?([\w-]+)", x)
            if m and m.group(1) != "rotina-ia":
                erros.append(f"{arq.name}:{n}: CL_GRAVADOR {m.group(1)}; a rotina com IA grava na faixa rotina-ia (insumo 129)")
    if juncao:
        for passo in passos(linhas):
            vivos = [(n, sem_comentario(x)) for n, x in passo]
            envio = [n for n, x in vivos if PUSH.search(x) and AO_MAIN.search(x)]
            condicao = " ".join(x for _, x in vivos if re.match(r"^\s*(- )?if:", x))
            if envio and not PORTAO_PASSA.search(condicao):
                erros.append(f"{arq.name}:{envio[0]}: a junção envia ao main sem depender do portão "
                             "(o passo precisa de if: steps.portao.outputs.passa == '1')")
    return erros


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pasta", type=Path, default=RAIZ / ".github" / "workflows")
    a = ap.parse_args()
    pasta = a.pasta if a.pasta.is_absolute() else RAIZ / a.pasta
    arquivos = sorted(pasta.glob("*.y*ml"))
    erros = [e for arq in arquivos for e in conferir(arq)]
    for e in erros:
        print(f"REPROVA: {e}")
    if erros:
        print(f"{VERSAO}: reprova ({len(erros)} achado(s) em {len(arquivos)} workflow(s))")
        return 1
    print(f"{VERSAO}: passa ({len(arquivos)} workflow(s); a rotina com IA só propõe e a junção depende do portão)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
