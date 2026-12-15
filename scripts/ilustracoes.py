#!/usr/bin/env python3
"""Ilustrações técnicas com a origem dita (K-120; §5.8 e Passo 8 da Fundação; D-014), sem IA.
Regra ilustracao-0.1 (valor ilustracao_tecnica de esquemas/valores-provisorios.json).

Como uma ilustração entra no acervo:
  acervo/ilustracoes/IL-nnnn.<formato>   o arquivo (svg, png, jpg, jpeg ou webp; baixa resolução, até o
                                         tamanho máximo do registro de valores)
  acervo/ilustracoes/IL-nnnn.json        o registro (esquemas/ilustracao.schema.json): a CLB, o arquivo e
                                         o sha256 dele, a legenda, a origem e a validação.
A origem diz: o tipo (gerada dos dados da ficha, desenho de pessoa, reprodução de fonte ou IA), o que a
imagem mostra e como foi feita, o autor só por código (P-nnnn, o script, o agente ou "autor da fonte
FO-nnnn"; nunca o nome de uma pessoa), a licença (SPDX ou "não conferido", e a atribuição), a Fonte quando
reproduz uma e o modelo quando é IA. A validação diz o estado (não conferida, conferida contra a ficha ou
diverge da ficha); a "conferida contra a ficha" lista as Proposições da própria CLB contra as quais foi
conferida e quem conferiu, que não é quem fez (quem propõe não aprova, D-038).

O que este script barra (código 1, uma linha por problema):
  - arquivo de imagem sem o registro de origem ao lado; registro sem o arquivo; formato fora da lista;
  - registro fora do esquema (sem origem, sem licença, autor fora do formato, IA sem o modelo...);
  - sha256 que não bate com o arquivo; arquivo acima do tamanho máximo;
  - SVG com script ou com recurso de outro endereço (a imagem não chama a rede);
  - conferida pelo próprio autor; conferida contra Proposição que não existe ou é de outra CLB; CLB que
    não existe.
Só a ilustração sem problema e "conferida contra a ficha" vai ao site (scripts/site_publico.py).
Não gera imagem (nem por IA): só confere a que alguém pôs na pasta.

Uso:
  python3 scripts/ilustracoes.py [--raiz <pasta>]        (confere acervo/ilustracoes/)
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _acervo import carregar_acervo, prefixo  # noqa: E402
from _comum import RAIZ, carregar_esquema, carregar_json, carregar_valores, validar_objeto  # noqa: E402

VERSAO = "ilustracao-0.1"
PASTA = Path("acervo") / "ilustracoes"
CONFERIDA = "conferida contra a ficha"
RE_SVG_PERIGO = re.compile(r"<script\b|\bon[a-z]+\s*=|(href|src)\s*=\s*[\"']?\s*(https?:)?//|@import|url\(\s*[\"']?(https?:)?//",
                           re.I)


def valor() -> dict:
    return carregar_valores()["valores"]["ilustracao_tecnica"]["valor"]


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def checar(raiz: Path, indice: dict | None = None, esquema: bool = True) -> tuple[list[str], dict[str, list[str]]]:
    """Devolve (erros, problemas por IL). Com esquema=False não repete a validação pelo esquema (o
    validar_acervo.py já a faz no item 1)."""
    pasta = raiz / PASTA
    erros: list[str] = []
    por_il: dict[str, list[str]] = {}
    if not pasta.exists():
        return erros, por_il
    v = valor()
    formatos = set(v["formatos"])
    if indice is None:
        indice = carregar_acervo(raiz)[0]
    esq = carregar_esquema("ilustracao") if esquema else None
    registros = {p.stem: p for p in sorted(pasta.glob("*.json"))}

    def erro(il: str, msg: str) -> None:
        por_il.setdefault(il, []).append(msg)
        erros.append(f"{(PASTA / il).as_posix()}: {msg}")

    for arq in sorted(pasta.iterdir()):
        if arq.is_dir() or arq.suffix == ".json":
            continue
        ext = arq.suffix.lstrip(".").lower()
        if ext not in formatos:
            erro(arq.name, f"formato fora da lista ({', '.join(sorted(formatos))})")
        elif arq.stem not in registros:
            erro(arq.stem, f"o arquivo {arq.name} está sem o registro de origem ({arq.stem}.json)")
    for il, p in registros.items():
        try:
            r = carregar_json(p)
        except Exception as e:  # registro ilegível
            erro(il, f"registro ilegível ({e})")
            continue
        if r.get("id") != il:
            erro(il, f"o id do registro ({r.get('id')}) não é o nome do arquivo")
        if r.get("retirado"):
            continue
        if esq is not None:
            for e in validar_objeto(r, esq):
                erro(il, f"fora do esquema: {e}")
        origem = r.get("origem")
        if not isinstance(origem, dict):
            erro(il, "sem a origem (de onde veio, quem fez, a licença)")
            origem = {}
        else:
            if not isinstance(origem.get("licenca"), dict) or not origem["licenca"].get("id"):
                erro(il, "sem a licença (id SPDX ou 'não conferido', e a atribuição)")
            autor = origem.get("autor") or ""
            if not re.fullmatch(v["autor"]["pattern"], autor):
                erro(il, f"autor fora do formato (pessoa só por código P-nnnn; ou o script, o agente, 'autor da fonte FO-nnnn'): {autor!r}")
            if origem.get("tipo") == "IA" and not origem.get("modelo"):
                erro(il, "origem IA sem o modelo dito")
            if origem.get("tipo") == "reprodução de fonte" and prefixo(origem.get("fonte", "")) != "FO":
                erro(il, "reprodução de fonte sem a Fonte (FO-nnnn)")
            if origem.get("fonte") and origem["fonte"] not in indice:
                erro(il, f"a Fonte {origem['fonte']} não existe no acervo")
        clb = r.get("clb")
        if clb and clb not in indice:
            erro(il, f"a CLB {clb} não existe no acervo")
        nome = r.get("arquivo") or ""
        a = pasta / nome
        if not nome or not a.is_file():
            erro(il, f"o registro aponta para um arquivo que não está na pasta ({nome or 'sem arquivo'})")
        else:
            if Path(nome).stem != il:
                erro(il, f"o arquivo {nome} não tem o nome do registro")
            if r.get("sha256") != _sha(a):
                erro(il, "o sha256 do registro não bate com o arquivo (o arquivo mudou sem o registro)")
            if a.stat().st_size > v["tamanho_max_bytes"]:
                erro(il, f"arquivo de {a.stat().st_size} bytes, acima do máximo de baixa resolução ({v['tamanho_max_bytes']})")
            if a.suffix.lower() == ".svg" and RE_SVG_PERIGO.search(a.read_text(encoding="utf-8", errors="ignore")):
                erro(il, "SVG com script ou recurso de outro endereço")
        val = r.get("validacao") or {}
        if val.get("estado") == CONFERIDA:
            contra = val.get("conferida_contra") or []
            if not contra:
                erro(il, "conferida sem as Proposições contra as quais foi conferida")
            for pr in contra:
                rec = indice.get(pr)
                if not rec:
                    erro(il, f"conferida contra {pr}, que não existe no acervo")
                elif rec.get("clb") != clb:
                    erro(il, f"conferida contra {pr}, de outra CLB ({rec.get('clb')}), e não contra a ficha da {clb}")
            quem = (val.get("conferida_por") or "").strip()
            if not quem:
                erro(il, "conferida sem dizer quem conferiu")
            elif quem.casefold() == (origem.get("autor") or "").strip().casefold():
                erro(il, f"conferida pelo próprio autor ({quem}): quem propõe não aprova (D-038)")
    return erros, por_il


def publicaveis(raiz: Path, indice: dict | None = None) -> tuple[dict[str, list[dict]], list[str]]:
    """As ilustrações que podem sair no site, por CLB, e as que ficam fora (com o motivo)."""
    erros, por_il = checar(raiz, indice)
    pasta = raiz / PASTA
    saem: dict[str, list[dict]] = {}
    fora: list[str] = []
    for p in sorted(pasta.glob("*.json")) if pasta.exists() else []:
        try:
            r = carregar_json(p)
        except Exception:
            continue
        il = p.stem
        if r.get("retirado"):
            continue
        if por_il.get(il):
            fora.append(f"{il} ({'; '.join(por_il[il])})")
        elif (r.get("validacao") or {}).get("estado") != CONFERIDA:
            fora.append(f"{il} (validação: {(r.get('validacao') or {}).get('estado')}; só sai a {CONFERIDA!r})")
        else:
            saem.setdefault(r["clb"], []).append(r)
    return saem, fora


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", default=str(RAIZ))
    a = ap.parse_args()
    raiz = Path(a.raiz)
    raiz = raiz if raiz.is_absolute() else RAIZ / raiz
    erros, _ = checar(raiz)
    for e in erros:
        print("ERRO", e)
    n = len(list((raiz / PASTA).glob("*.json"))) if (raiz / PASTA).exists() else 0
    print(f"{VERSAO}: {n} registro(s) de ilustração; {len(erros)} problema(s)")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
