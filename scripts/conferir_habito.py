"""Confere se o código e os textos do sistema dizem só o que fazem, sem lembretes de conversa nem fatos de teste.

Um lembrete é o que pertence à memória do projeto e não ao sistema: o nome de uma pessoa, a data de uma
conversa, o número de uma decisão, de uma reunião, de um insumo, de uma linha ou de uma seção de um
documento. Um fato de teste é um dado do caso usado para provar o sistema (a bebida, o Termo ou a CLB do
caso), que o sistema não pode tratar como regra. A origem de cada peça fica no índice da pasta trilhas.

A lista fica em trilhas/habito.json, no lugar da memória: os nomes, os fatos de teste, o que se confere
("conferir": pasta, extensões, nomes de arquivo, subpastas de fora e o modo) e os campos de proveniência.
No modo "tudo" (código, esquemas, configurações, workflows) vale toda a lista; no modo "nomes" (registros
de dados) só o nome de pessoa. Num JSON, o texto dentro de um campo de proveniência (o lugar próprio de
decisão, data e norma de origem) também só se confere pelo nome de pessoa; o valor de "pattern", "$id",
"$ref", "$schema" e "format" não é texto corrido e fica fora. Sem a lista, a conferência não diz que está
limpo; sem "conferir", vale só a pasta scripts. Uma subpasta "de fora" (exemplos, referências) fica fora
em qualquer profundidade. Com "indice" na lista, cada peça do primeiro nível da pasta trilhas tem de
aparecer no índice entre crases (`nome`), para que se saiba onde está toda a memória do projeto.

Uso:
    python3 scripts/conferir_habito.py [--raiz DIR] [--json]
Código 0 = nenhum achado; 1 = achados ou lista ausente.
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
from pathlib import Path

VERSAO = "conferir-habito-0.3"
RAIZ = Path(__file__).resolve().parent.parent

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


PADRAO = [{"pasta": "scripts", "extensoes": [".py", ".sh"], "modo": "tudo"}]
SEM_TEXTO = {"pattern", "$id", "$ref", "$schema", "format"}  # chaves cujo valor não é texto corrido
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")  # endereço publicado é contato, não lembrete


def ler_lista(raiz: Path) -> dict | None:
    p = raiz / "trilhas" / "habito.json"
    if not p.exists():
        return None
    d = json.loads(p.read_text(encoding="utf-8"))
    return {"pessoas": list(d.get("pessoas", [])), "fatos_de_teste": list(d.get("fatos_de_teste", [])),
            "conferir": list(d.get("conferir", PADRAO)), "proveniencia": list(d.get("campos_de_proveniencia", [])),
            "indice": d.get("indice")}


def _candidatos(base: Path, e: dict):
    """Os arquivos de uma entrada: os nomes exatos direto, sem varrer a pasta; senão a pasta toda."""
    nomes = e.get("arquivos") or []
    if nomes and not any(ch in g for g in nomes for ch in "*?["):
        return [base / g for g in nomes]
    return sorted(base.rglob("*"))


def arquivos(raiz: Path, conferir: list[dict]) -> list[tuple[Path, str]]:
    """(arquivo, modo) de cada entrada da lista: a pasta, as extensões, os nomes (opcional) e as subpastas de fora."""
    saida, vistos = [], set()
    for e in conferir:
        base = raiz / e["pasta"]
        if not base.exists():
            continue
        fora = set(e.get("fora", []))
        for p in _candidatos(base, e):
            rel = p.relative_to(base)
            if (not p.is_file() or p.suffix not in e.get("extensoes", []) or "__pycache__" in rel.parts
                    or fora.intersection(rel.parts[:-1])):
                continue
            if e.get("arquivos") and not any(fnmatch.fnmatch(rel.as_posix(), g) for g in e["arquivos"]):
                continue
            if p not in vistos:
                vistos.add(p)
                saida.append((p, e.get("modo", "tudo")))
    return saida


def conferir_indice(raiz: Path, indice: str) -> list[dict]:
    """Cada peça do primeiro nível da pasta trilhas aparece no índice entre crases."""
    arq = raiz / indice
    if not arq.is_file():
        return [{"arquivo": indice, "linha": 0, "tipo": "índice da memória ausente", "trecho": indice}]
    texto = arq.read_text(encoding="utf-8")
    trilhas = raiz / "trilhas"
    return [{"arquivo": indice, "linha": 0, "tipo": "peça da memória fora do índice", "trecho": p.name}
            for p in sorted(trilhas.iterdir())
            if p != arq and not p.name.startswith(".") and "`" + p.name not in texto]


def _de_proveniencia(chave: str, campos: list[str]) -> bool:
    return any(chave == c or chave.startswith(c + "_") for c in campos)


def _textos_json(o, caminho: str, prov: bool, campos: list[str]):
    """(caminho, texto, só_nomes) de cada chave e de cada texto do JSON."""
    if isinstance(o, dict):
        for k, v in o.items():
            yield f"{caminho}/{k}", k, prov
            if k in SEM_TEXTO:
                continue
            yield from _textos_json(v, f"{caminho}/{k}", prov or _de_proveniencia(k, campos), campos)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from _textos_json(v, f"{caminho}/{i}", prov, campos)
    elif isinstance(o, str):
        yield caminho, o, prov


def conferir(raiz: Path) -> tuple[list[dict] | None, int, list[str]]:
    lista = ler_lista(raiz)
    if lista is None:
        return None, 0, []
    nomes = {f"nome de pessoa ({n})": palavra(n) for n in lista["pessoas"]}
    padroes = dict(LEMBRETES)
    padroes.update(nomes)
    padroes.update({f"fato de teste ({f})": palavra(f) for f in lista["fatos_de_teste"]})
    achados, arqs = [], arquivos(raiz, lista["conferir"])

    def procurar(rel: str, onde, texto: str, so_nomes: bool) -> None:
        texto = EMAIL.sub(" ", texto)
        for tipo, rx in (nomes if so_nomes else padroes).items():
            for m in rx.finditer(texto):
                achados.append({"arquivo": rel, "linha": onde, "tipo": tipo, "trecho": m.group(0)})

    for arq, modo in arqs:
        rel = arq.relative_to(raiz).as_posix()
        procurar(rel, 0, arq.name, True)
        texto = arq.read_text(encoding="utf-8")
        if arq.suffix == ".json":
            for caminho, t, prov in _textos_json(json.loads(texto), "", False, lista["proveniencia"]):
                procurar(rel, caminho or "/", t, modo == "nomes" or prov)
        else:
            for i, linha in enumerate(texto.splitlines(), 1):
                procurar(rel, i, linha, modo == "nomes")
    if lista["indice"]:
        achados.extend(conferir_indice(raiz, lista["indice"]))
    pastas = list(dict.fromkeys(e["pasta"] for e in lista["conferir"]))
    return achados, len(arqs), pastas


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else (Path.cwd() / a.raiz)
    achados, n_arq, pastas = conferir(raiz.resolve())
    if achados is None:
        print(f"{VERSAO}: sem trilhas/habito.json, a lista dos nomes e dos fatos de teste; nada conferido")
        return 1
    if a.json:
        print(json.dumps(achados, ensure_ascii=False, indent=1))
    else:
        for x in achados:
            print(f"{x['arquivo']}:{x['linha']}: {x['tipo']}: {x['trecho']}")
    print(f"{VERSAO}: {len(achados)} achado(s) em {', '.join(pastas)} ({n_arq} arquivo(s))")
    return 1 if achados else 0


if __name__ == "__main__":
    sys.exit(main())
