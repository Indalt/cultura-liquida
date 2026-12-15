#!/usr/bin/env python3
"""A fila da revisão de essencialidade (K-009; D-025; Fundação l. 681), com o seu gatilho. Sem IA.

Regra essencialidade-0.1 (valor `essencialidade` de esquemas/valores-provisorios.json). A revisão em si é
de leitura e só acontece "depois das coletas e verificações da fase 1"; aqui fica pronta a fila e o critério:
  - as regras de organização: cada valor do registro de valores provisórios;
  - as regras jurídicas fixas: cada lista de esquemas/triagem-fixa.json (os casos óbvios do Jurídico);
  - as barreiras jurídicas: cada Falta impedimento_juridico de acervo/faltas/, com a norma e o caminho de
    liberação (D-025: toda barreira traz porquê e caminho).
Cada linha diz se cita norma (o padrão `norma` da regra, na base, na linha da Fundação ou na Falta): a que
cita é obrigação legal possível e não sai sem a leitura da norma (D-025: obrigação legal nunca se despreza).
O gatilho: nenhuma Entrada no eixo 1 em "bruto" (só o campo de estado de cada Entrada se lê, como no
relatório do dia; nunca o texto).

Uso:
    python3 scripts/essencialidade.py [--raiz <pasta>] [--json] [--falhar]
Código 0 = leu (com --falhar: a revisão pode abrir); 1 = com --falhar, a revisão ainda espera o gatilho.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ  # noqa: E402

VERSAO = "essencialidade-0.1"


def _json(p: Path):
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def fila(raiz: Path, regra: dict, registro: dict) -> list[dict]:
    norma = re.compile(regra["norma"])
    out = []
    for k, v in sorted(registro.get("valores", {}).items()):
        base = f"{v.get('base', '')} {v.get('linha_fundacao', '')}"
        out.append({"tipo": "organização", "regra": f"valores-provisorios: {k}", "obrigacao_legal": bool(norma.search(base)),
                    "base": v.get("base", "")})
    tf = _json(raiz / "esquemas" / "triagem-fixa.json") or {}
    for grupo in ("casos", "avisos", "fora_do_script"):
        for k, v in sorted((tf.get(grupo) or {}).items()):
            if k == "descricao":
                continue
            ref = v.get("norma", v) if isinstance(v, dict) else v
            out.append({"tipo": "jurídica (triagem fixa)", "regra": f"triagem-fixa: {grupo}.{k}",
                        "obrigacao_legal": bool(norma.search(json.dumps(ref, ensure_ascii=False))),
                        "base": tf.get("versao_regra", "")})
    for p in sorted((raiz / "acervo" / "faltas").glob("F-*.json")):
        f = _json(p)
        if f and f.get("tipo") == "impedimento_juridico":
            cam = f.get("caminho_de_liberacao") or {}
            out.append({"tipo": "jurídica (barreira)", "regra": f"{f['id']}: {str(f.get('o_que_falta', ''))[:80]}",
                        "obrigacao_legal": bool(norma.search(str(f.get("norma", "")))),
                        "base": str(f.get("norma", ""))[:120],
                        "porque_e_caminho": bool(f.get("por_que")) and bool(cam.get("guia") if isinstance(cam, dict) else cam)})
    return out


def gatilho(raiz: Path) -> dict:
    estados = Counter()
    for p in (raiz / "entrada").glob("EN-*.json"):
        try:
            estados[json.loads(p.read_text(encoding="utf-8")).get("estado")] += 1
        except json.JSONDecodeError:
            estados["(ilegível)"] += 1
    brutas = estados.get("bruto", 0)
    return {"entradas": sum(estados.values()), "em_bruto": brutas, "aberto": brutas == 0 and sum(estados.values()) > 0}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--falhar", action="store_true")
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    registro = _json(raiz / "esquemas" / "valores-provisorios.json") or {}
    regra = (registro.get("valores", {}).get("essencialidade")
             or _json(RAIZ / "esquemas" / "valores-provisorios.json")["valores"]["essencialidade"])["valor"]
    f, g = fila(raiz, regra, registro), gatilho(raiz)
    sem_caminho = [x["regra"] for x in f if x.get("porque_e_caminho") is False]
    if a.json:
        print(json.dumps({"versao_regra": regra["versao_regra"], "gatilho": g, "fila": f}, ensure_ascii=False, indent=1))
    else:
        for tipo in ("organização", "jurídica (triagem fixa)", "jurídica (barreira)"):
            xs = [x for x in f if x["tipo"] == tipo]
            print(f"- {tipo}: {len(xs)} regra(s), {sum(x['obrigacao_legal'] for x in xs)} com obrigação legal possível "
                  f"(citam norma: não saem sem a leitura da norma)")
        for x in sem_caminho:
            print(f"- barreira sem porquê ou sem caminho de liberação: {x}")
        print(f"- gatilho: {g['em_bruto']} de {g['entradas']} Entrada(s) ainda em bruto")
    if not a.json:
        print(f"{VERSAO}: {len(f)} regra(s) na fila; a revisão " + ("pode abrir" if g["aberto"] else
              "espera as coletas e verificações da fase 1"))
    return 1 if (a.falhar and not g["aberto"]) or sem_caminho else 0


if __name__ == "__main__":
    sys.exit(main())
