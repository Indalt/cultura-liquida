"""Caso da junção das frentes do CLV02 (insumo 128): a rotina com IA não deixa em bruto a Entrada com pessoa citada.

Monta, numa pasta temporária, a saída do avaliador com três Entradas (uma comum, uma com pessoa citada por
rótulo, uma com Evidência de outra CLB) e roda `rotina_ia.py filtrar`. Pela regra R-PES-PROVISORIO
(clv02/regras/REGRAS.md; gravar_extracao.py --sem-tabela), a Entrada com pessoa segue para a gravação com
código provisório, sem a tabela código → nome; só a de outra CLB fica para a conversa (D-039).

Uso: python testes/clv02-juncao/teste_filtrar.py
Código 0 = o comportamento é o da regra; 1 = não.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def main() -> int:
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        trab = d / "fontes" / "rotina-ia" / "R-TESTE"
        trab.mkdir(parents=True)
        saida = {"entradas": [
            {"entrada": "EN-9001", "evidencias": [{"clb": "CL-0001"}]},
            {"entrada": "EN-9002", "evidencias": [{"clb": "CL-0001", "voz": {"rotulo_pessoa": "V01"}}]},
            {"entrada": "EN-9003", "evidencias": [{"clb": "outra: vinho de caju"}]},
        ]}
        (trab / "saida-avaliador.json").write_text(json.dumps(saida), encoding="utf-8")
        raiz = d / "raiz"
        raiz.mkdir()
        env = dict(os.environ, CL_FONTES_TMP=str(d / "fontes"))
        r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "rotina_ia.py"), "filtrar", "--rotulo", "R-TESTE",
                            "--raiz", str(raiz)], capture_output=True, text=True, encoding="utf-8", env=env)
        print(r.stdout, r.stderr)
        if r.returncode != 0:
            return 1
        fica = [e["entrada"] for e in json.loads((trab / "saida-filtrada.json").read_text(encoding="utf-8"))["entradas"]]
        fora = json.loads((raiz / "trilhas" / "rotina-ia" / "R-TESTE" / "fora-pessoa-citada.json").read_text(encoding="utf-8"))
        ok = (fica == ["EN-9001", "EN-9002"] and fora["outra_clb"] == ["EN-9003"] and not fora["entradas"]
              and "--sem-tabela" in r.stdout and "--privado" not in r.stdout)
        print("comportamento da regra R-PES-PROVISORIO" if ok else f"inesperado: fica={fica} fora={fora}")
        return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
