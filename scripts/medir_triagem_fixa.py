"""Mede as listas da triagem fixa no acervo (insumo 53; regra R-TF; valor provisório listas_triagem_fixa).

Para cada palavra de cada caso e de cada aviso de esquemas/triagem-fixa.json, conta em quantos Trechos
(texto_exato) e Proposições (valor) do acervo ela casa, pela mesma regra de casar do
scripts/triagem_fixa.py (palavra inteira; '*' no fim = radical; sem acento). Diz também os registros
lidos e as palavras que nunca casaram, para a calibração do valor provisório.
--gravar grava a medida (JSON); --conferir <arquivo> refaz a conta e compara com a gravada (reprova se
não bate). A medida não muda a lista: a lista só muda por decisão registrada em clv02/regras/REGRAS.md.

Uso:
    python scripts/medir_triagem_fixa.py [--raiz <pasta>] [--regra <arquivo>] [--gravar <arquivo> | --conferir <arquivo>]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _acervo import carregar_acervo, prefixo  # noqa: E402
from _comum import ESQUEMAS, RAIZ, carregar_json  # noqa: E402
from triagem_fixa import casa, sem_acento  # noqa: E402


def listas(regra: dict) -> dict[str, list[str]]:
    out = {}
    for k, v in regra.get("casos", {}).items():
        for campo in ("palavras", "palavras_modo"):
            if v.get(campo):
                out[f"caso {k}: {campo}"] = v[campo]
    for k, v in (regra.get("avisos") or {}).items():
        if isinstance(v, dict):
            for campo in ("palavras", "palavras_modo"):
                if v.get(campo):
                    out[f"aviso {k}: {campo}"] = v[campo]
    return out


def medir(raiz: Path, regra: dict) -> dict:
    indice, _, _ = carregar_acervo(raiz)
    textos = []
    for id_, r in sorted(indice.items()):
        if prefixo(id_) == "TR" and r.get("texto_exato"):
            textos.append(sem_acento(r["texto_exato"]))
        elif prefixo(id_) == "PR" and r.get("valor"):
            textos.append(sem_acento(str(r["valor"])))
    contagem = {nome: {p: sum(1 for t in textos if casa(p, t)) for p in lista} for nome, lista in listas(regra).items()}
    return {"regra": regra.get("versao_regra"), "registros_lidos": len(textos),
            "o_que_se_le": "texto_exato dos Trechos e valor das Proposições",
            "contagem": contagem,
            "nunca_casaram": sorted({p for c in contagem.values() for p, n in c.items() if n == 0})}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--regra", type=Path, default=ESQUEMAS / "triagem-fixa.json")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--gravar", type=Path)
    g.add_argument("--conferir", type=Path)
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    m = medir(raiz, carregar_json(a.regra if a.regra.is_absolute() else RAIZ / a.regra))
    casaram = sum(1 for c in m["contagem"].values() for n in c.values() if n)
    total = sum(len(c) for c in m["contagem"].values())
    print(f"{m['regra']}: {m['registros_lidos']} registro(s) lido(s); {casaram} de {total} palavra(s) casaram ao menos uma vez")
    if a.gravar:
        arq = a.gravar if a.gravar.is_absolute() else RAIZ / a.gravar
        arq.parent.mkdir(parents=True, exist_ok=True)
        arq.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"medida gravada em {a.gravar}")
    if a.conferir:
        g_ = carregar_json(a.conferir if a.conferir.is_absolute() else RAIZ / a.conferir)
        dif = [k for k in ("regra", "registros_lidos", "contagem") if g_.get(k) != m[k]]
        if dif:
            print(f"REPROVA: a medida gravada em {a.conferir} não confere com a conta refeita ({', '.join(dif)})")
            return 1
        print(f"medida confere com {a.conferir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
