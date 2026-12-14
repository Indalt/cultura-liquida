"""Confere que o corpo do kit para o educador fala a língua da sala, e que o rastreio fica no anexo
(insumo 146; sem IA).

O corpo é tudo antes da primeira linha que começa com "## Anexo". Nele não pode haver código interno
do projeto (D-nnn, K-nnn, F-nnnn, PR-nnnn, EV-nnnn, FO-nnnn, EN-nnnn, TR-nnnn, P-nn de pergunta,
CL-nnnn), nem os termos de auditoria (μ, λ, hash, OCR, Git, script, "Fundação", "§" que não seja de artigo de lei,
"l. nnn").
Os códigos de pessoa P-1, P-2 (uso em sala) são permitidos. O anexo tem de existir.

Uso: python testes/clv02-trava/conferir_kit_educador.py <arquivo.md>
Código 0 = corpo limpo e anexo presente; 1 = sobra código ou termo no corpo, ou falta o anexo.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PADROES = [
    (r"\b(?:D|K)-\d{3}\b", "código de decisão ou de rodada"),
    (r"\b(?:F|PR|EV|FO|EN|TR|CL|EX)-\d{4,}\b", "código do acervo"),
    (r"\bP\d{2}\b", "código de pergunta"),
    (r"[μλ]", "grau da conta"),
    (r"\b(?:hash|OCR|Git|script)\b", "termo de auditoria"),
    (r"Fundação|(?<![º0-9], )§", "referência ao documento interno"),  # o § de lei ("art. 8º, § 4º") vale
    (r"\bl\. \d+", "linha de documento interno"),
]


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    p = Path(sys.argv[1]) if Path(sys.argv[1]).is_absolute() else RAIZ / sys.argv[1]
    linhas = p.read_text(encoding="utf-8").splitlines()
    fim = next((i for i, l in enumerate(linhas) if l.startswith("## Anexo")), None)
    corpo = linhas[: fim if fim is not None else len(linhas)]
    achados = []
    for n, l in enumerate(corpo, 1):
        if l.startswith("<!--"):
            continue  # o carimbo do arquivo não aparece na leitura
        for rx, oque in PADROES:
            for m in re.finditer(rx, l):
                achados.append(f"l. {n}: {oque}: {m.group(0)!r}")
    for a in achados[:20]:
        print("NO CORPO:", a)
    if fim is None:
        print("FALTA: o anexo para quem coordena (linha '## Anexo ...')")
    ok = not achados and fim is not None
    print(f"{sys.argv[1]}: " + ("corpo na língua da sala, rastreio no anexo" if ok
                                else f"{len(achados)} código(s) ou termo(s) no corpo"
                                + ("" if fim is not None else "; sem anexo")))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
