"""Proposição cujo trecho não nomeia termo e cujo contexto aponta outra CLB (clb-sem-termo-0.1; regra
R-SEMTERMO de clv02/regras/REGRAS.md; insumo 97). Sem IA.

Ler o contexto é trabalho semântico: quem lê (avaliador ou curador) declara, por Proposição, a CLB que o
contexto aponta e onde leu (`base`, obrigatória; o contexto pode estar na pasta local e não vem ao Git).
O script decide pelo que o trecho diz, igual às Evidências separadas "sem termo" (a5-31 a a5-34 do
K-111): o nome não se infere do contexto.
  - o trecho nomeia uma forma de um Termo da CLB da Proposição (os termos da CLB e os Termos
    relacionados que não são termo de outra CLB, como o insumo): fica na CLB;
  - o trecho nomeia uma forma do Termo da CLB que o contexto aponta: vai a ela (D-039);
  - o trecho não nomeia termo: "sem termo": sai da conta da CLB sem ir à outra; a Proposição fica
    visível, como a Evidência separada sem termo.
Sem opção, o script não grava: diz a decisão por Proposição. A marca "sem termo" no acervo (campo
sem_termo da Proposição: regra, CLB que o contexto aponta e base) é lida pela conta de μ e λ
(calcular_mu_lambda.py: as Evidências ficam em fora_da_conta da Aresta) e pelo montar_grafo.py (fora
do grafo da CLB); era a lacuna L-SEMTERMO-1 de clv02/regras/lacunas.json.
  --marcar          grava a marca nas Proposições decididas "sem termo" (só acrescenta o campo; não
                    mexe em μ, λ, CLB nem Evidências);
  --conferir-marca  reprova se uma Proposição decidida "sem termo" está sem a marca, ou se a marca
                    gravada diz outra coisa.

Uso:
    python scripts/clb_sem_termo.py <declaracao.json> [--raiz <pasta>] [--marcar | --conferir-marca]
Código 0 = todas as Proposições decididas; 1 = declaração sem base, Proposição ou CLB que não existe,
ou (com --conferir-marca) marca que falta ou não bate.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _acervo import carregar_acervo, prefixo  # noqa: E402
from _comum import RAIZ, carregar_json  # noqa: E402
from gerar_termo import formas  # noqa: E402
from triagem_fixa import casa, sem_acento  # noqa: E402

REGRA = "clb-sem-termo-0.1"


def termos_da_clb(clb: dict) -> list[str]:
    return list(dict.fromkeys([*([clb["termo"]] if clb.get("termo") else []), *(clb.get("termos") or [])]))


def termos_proprios(clb_id: str, indice: dict) -> list[str]:
    """Os termos da CLB e os Termos relacionados a eles que não são termo de outra CLB (ex.: o insumo)."""
    proprios = termos_da_clb(indice[clb_id])
    de_outras = {t for i, r in indice.items() if prefixo(i) == "CL" and i != clb_id for t in termos_da_clb(r)}
    rel = set()
    for i, t in indice.items():
        if prefixo(i) != "TE" or i in de_outras or i in proprios:
            continue
        alvos = {x.get("termo") for x in t.get("relacoes", []) or []}
        if alvos & set(proprios) or any(i in {x.get("termo") for x in indice[p].get("relacoes", []) or []}
                                         for p in proprios if p in indice):
            rel.add(i)
    return proprios + sorted(rel)


def nomeia(texto: str, termos: list[str], indice: dict) -> list[str]:
    achou = []
    for t in termos:
        for f in formas(indice.get(t, {})):
            if casa(f, texto):
                achou.append(f"{f} ({t})")
                break
    return achou


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("declaracao", type=Path)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--marcar", action="store_true", help="grava a marca sem_termo nas Proposições decididas 'sem termo'")
    g.add_argument("--conferir-marca", action="store_true", help="reprova se a marca falta ou não bate com a decisão")
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    dec = carregar_json(a.declaracao if a.declaracao.is_absolute() else RAIZ / a.declaracao)
    indice, onde, _ = carregar_acervo(raiz)
    erros, conta = [], {"fica": 0, "vai": 0, "sem termo": 0}
    for d in dec.get("declaracoes", []):
        pr_id, outra = d.get("proposicao", ""), d.get("contexto_aponta", "")
        if not str(d.get("base", "")).strip():
            erros.append(f"{pr_id}: declaração sem base (onde o contexto foi lido)")
            continue
        pr = indice.get(pr_id)
        if not pr or prefixo(pr_id) != "PR":
            erros.append(f"{pr_id}: a Proposição não existe")
            continue
        clb = pr.get("clb", "")
        if clb not in indice or outra not in indice:
            erros.append(f"{pr_id}: CLB que não existe ({clb if clb not in indice else outra})")
            continue
        trechos = [indice.get(indice.get(ev, {}).get("trecho"), {}).get("texto_exato", "") for ev in pr.get("evidencias", [])]
        texto = sem_acento(" ".join(trechos))
        meus = nomeia(texto, termos_proprios(clb, indice), indice)
        dela = nomeia(texto, termos_da_clb(indice[outra]), indice)
        if meus:
            conta["fica"] += 1
            print(f"{pr_id}: fica na {clb} (o trecho nomeia {', '.join(meus)}; o trecho vale sobre o contexto)"
                  + (f"; nomeia também {', '.join(dela)}" if dela else ""))
        elif dela:
            conta["vai"] += 1
            print(f"{pr_id}: vai à {outra} (o trecho nomeia {', '.join(dela)}; D-039)")
        else:
            conta["sem termo"] += 1
            print(f"{pr_id}: sem termo: sai da conta da {clb} sem ir à {outra} (o trecho não nomeia termo; "
                  "o nome não se infere do contexto; fica visível, como a Evidência separada sem termo)")
            marca = {"regra": REGRA, "contexto_aponta": outra, "base": str(d["base"]).strip()}
            if a.marcar and pr.get("sem_termo") != marca:
                pr["sem_termo"] = marca
                onde[pr_id][0].write_text(json.dumps(pr, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                print(f"{pr_id}: marca sem termo gravada em {onde[pr_id][0].relative_to(raiz)}")
            elif a.conferir_marca:
                if not pr.get("sem_termo"):
                    erros.append(f"{pr_id}: sem termo, sem a marca no acervo (gravar com --marcar)")
                elif pr["sem_termo"] != marca:
                    erros.append(f"{pr_id}: a marca gravada não bate com a decisão ({pr['sem_termo']} ≠ {marca})")
                else:
                    print(f"{pr_id}: marca sem termo gravada (contexto aponta {outra})")
    for e in erros:
        print(f"REPROVA: {e}")
    print(f"{REGRA}: {conta['fica']} fica(m), {conta['vai']} vai(ão) à outra CLB, {conta['sem termo']} sem termo; "
          f"{len(erros)} problema(s)")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
