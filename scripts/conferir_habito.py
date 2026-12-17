"""Confere se os scripts dizem só o que fazem, sem lembretes de conversa nem fatos de teste.

Um lembrete é o que pertence à memória do projeto e não ao código: o nome de uma pessoa, a data de uma
conversa, o número de uma decisão, de uma reunião, de um insumo, de uma linha ou de uma seção de um
documento. Um fato de teste é um dado do caso usado para provar o sistema (a bebida, o Termo ou a CLB do
caso), que o código não pode tratar como regra. A origem de cada peça fica no índice da pasta trilhas.

A lista dos nomes e dos fatos de teste fica em trilhas/habito.json, no lugar da memória: o código não a
repete. Sem ela, a conferência não diz que está limpo.

Uso:
    python3 scripts/conferir_habito.py [--raiz DIR] [--json]
Código 0 = nenhum achado; 1 = achados ou lista ausente.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

VERSAO = "conferir-habito-0.1"
RAIZ = Path(__file__).resolve().parent.parent
PASTAS = ("scripts",)
EXTENSOES = (".py", ".sh")

# os padrões gerais de um lembrete; os nomes e os fatos de teste vêm da lista no lugar da memória
LEMBRETES = {
    "número de decisão, reunião ou item": re.compile(r"(?<![\w-])(?:D|K|V|A|R|F|O)-\d{2,4}[a-z]?(?![\w-])"),
    "número de insumo": re.compile(r"(?<!\w)insumos?\s+\d+(?!\s+a\s)", re.I),  # "1 a N" é faixa, não citação
    "número de linha de documento": re.compile(r"(?<!\w)ll?\.\s?\d+"),
    "número de seção de documento": re.compile(r"§\s?\d+(?![º°\d])"),
    "data de conversa": re.compile(r"(?<!\d)(?:\d{1,2}/\d{1,2}/20\d\d|20\d\d-\d\d-\d\d)(?!\d)"),
}


def palavra(termo: str) -> re.Pattern:
    """O termo inteiro, sem colar em letra, dígito ou sublinhado (pega 'termos_X' e 'X.py')."""
    return re.compile(r"(?<![^\W_])" + re.escape(termo) + r"(?![^\W_])", re.I)


def ler_lista(raiz: Path) -> dict | None:
    p = raiz / "trilhas" / "habito.json"
    if not p.exists():
        return None
    d = json.loads(p.read_text(encoding="utf-8"))
    return {"pessoas": list(d.get("pessoas", [])), "fatos_de_teste": list(d.get("fatos_de_teste", []))}


def arquivos(raiz: Path) -> list[Path]:
    saida = []
    for pasta in PASTAS:
        base = raiz / pasta
        if base.exists():
            saida += sorted(p for p in base.rglob("*") if p.suffix in EXTENSOES and "__pycache__" not in p.parts)
    return saida


def conferir(raiz: Path) -> tuple[list[dict] | None, int]:
    lista = ler_lista(raiz)
    if lista is None:
        return None, 0
    padroes = dict(LEMBRETES)
    padroes.update({f"nome de pessoa ({n})": palavra(n) for n in lista["pessoas"]})
    padroes.update({f"fato de teste ({f})": palavra(f) for f in lista["fatos_de_teste"]})
    achados, n_arq = [], 0
    for arq in arquivos(raiz):
        n_arq += 1
        rel = arq.relative_to(raiz).as_posix()
        for tipo, rx in padroes.items():
            if tipo.startswith(("nome", "fato")) and rx.search(arq.name):
                achados.append({"arquivo": rel, "linha": 0, "tipo": tipo, "trecho": arq.name})
        for i, linha in enumerate(arq.read_text(encoding="utf-8").splitlines(), 1):
            for tipo, rx in padroes.items():
                for m in rx.finditer(linha):
                    achados.append({"arquivo": rel, "linha": i, "tipo": tipo, "trecho": m.group(0)})
    return achados, n_arq


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else (Path.cwd() / a.raiz)
    achados, n_arq = conferir(raiz.resolve())
    if achados is None:
        print(f"{VERSAO}: sem trilhas/habito.json, a lista dos nomes e dos fatos de teste; nada conferido")
        return 1
    if a.json:
        print(json.dumps(achados, ensure_ascii=False, indent=1))
    else:
        for x in achados:
            print(f"{x['arquivo']}:{x['linha']}: {x['tipo']}: {x['trecho']}")
    print(f"{VERSAO}: {len(achados)} achado(s) em {n_arq} arquivo(s)")
    return 1 if achados else 0


if __name__ == "__main__":
    sys.exit(main())
