#!/usr/bin/env python3
"""Triagem de uma contribuição de fora (K-008, a porta pelo quadro na fase 2). Sem IA; não grava no acervo nem nas trilhas.

Regra triar-contribuicao-0.1. Uma contribuição chega como JSON (o corpo de um formulário de issue, já
lido): {"tipo": "melhoria" | "fonte" | "correcao", "alvo": "K-nnn" | "insumo N" | "", "texto": "...",
"origem": "..."}. A triagem, nesta ordem, para no primeiro "não":
  1. a fase 2 está aberta? (scripts/gatilho_fase2.py; a fase 1 não recebe contribuições externas, Fundação
     l. 442) — fechada, recusa sem ler o resto;
  2. o texto não traz dado pessoal (scripts/procurar_dado_pessoal.py, os mesmos padrões do pre-commit);
  3. o alvo existe: cartão do quadro (trilhas/planejamento/quadro.md) ou insumo da tabela
     (trilhas/insumos-planejamento.md); sem alvo, vai "a definir pelo planejamento";
  4. sai o insumo proposto, no formato de esquemas/insumo.schema.json, validado, para quem triar gravar com
     a registrar-melhoria (quem propõe não aprova, D-038).
Fica de fora (frente legal): o consentimento, o aviso de privacidade e onde moram os dados dos canais
(o degrau 2 do §5.4), que o gatilho exige antes de a porta abrir.

Uso:
    python3 scripts/triar_contribuicao.py <contribuicao.json> [--raiz <pasta>] [--saida <json>]
Código 0 = insumo proposto; 1 = recusada (o motivo na saída).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_esquema, validar_objeto  # noqa: E402
from procurar_dado_pessoal import achar  # noqa: E402
import gatilho_fase2  # noqa: E402

VERSAO = "triar-contribuicao-0.1"
TIPOS = {"melhoria": ["P"], "fonte": ["O"], "correcao": ["D"]}
DATA = "2026-12-14"


def alvo_existe(raiz: Path, alvo: str) -> bool:
    if m := re.fullmatch(r"K-\d{3}[a-z]?", alvo):
        q = (raiz / "trilhas" / "planejamento" / "quadro.md").read_text(encoding="utf-8")
        return re.search(rf"\*\*{re.escape(m.group(0))}[a-z]?\*\*", q) is not None
    if m := re.fullmatch(r"insumo (\d+)", alvo):
        t = (raiz / "trilhas" / "insumos-planejamento.md").read_text(encoding="utf-8")
        return re.search(rf"^\| {m.group(1)} \|", t, re.M) is not None
    return False


def triar(raiz: Path, c: dict) -> tuple[bool, str, dict | None]:
    g = gatilho_fase2.avaliar(raiz)
    if not g["aberto"]:
        return False, "recusada: o gatilho da fase 2 está fechado, e a fase 1 não recebe contribuições externas (Fundação l. 442)", None
    if c.get("tipo") not in TIPOS:
        return False, f"recusada: tipo {c.get('tipo')!r} fora de {sorted(TIPOS)}", None
    texto = str(c.get("texto", ""))
    if achados := achar(texto + "\n" + str(c.get("origem", ""))):
        return False, f"recusada: dado pessoal na contribuição ({', '.join(sorted({t for _, t, _ in achados}))}); nada entra no repositório", None
    alvo = str(c.get("alvo") or "").strip()
    if alvo and not alvo_existe(raiz, alvo):
        return False, f"recusada: o alvo {alvo!r} não existe no quadro nem na tabela de insumos", None
    vira = alvo if alvo.startswith("K-") else "a definir pelo planejamento"
    ins = {"data": DATA, "origem": f"contribuição de fora, fase 2: {c.get('origem') or 'formulário de issue'}",
           "insumo": texto.strip(), "aonde": f"a contribuição triada pelo planejamento ({alvo or 'sem alvo'})",
           "rotulo": f"contribuição ({c['tipo']})", "frente": TIPOS[c["tipo"]], "vira": vira, "sem_explorar": True}
    erros = validar_objeto(ins, carregar_esquema("insumo"))
    if erros:
        return False, "recusada: o insumo proposto não passa no esquema: " + "; ".join(erros[:3]), None
    return True, f"insumo proposto ({vira}); grava-se com a registrar-melhoria, por quem não o propôs", ins


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("contribuicao", type=Path)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--saida", type=Path)
    a = ap.parse_args()
    abs_ = lambda p: p if p.is_absolute() else RAIZ / p  # noqa: E731
    c = json.loads(abs_(a.contribuicao).read_text(encoding="utf-8"))
    ok, msg, ins = triar(abs_(a.raiz), c)
    if ins:
        print(json.dumps(ins, ensure_ascii=False, indent=1))
        if a.saida:
            abs_(a.saida).write_text(json.dumps(ins, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{VERSAO}: {msg}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
