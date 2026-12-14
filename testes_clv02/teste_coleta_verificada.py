"""Casos do contrato da coleta verificada, sobre uma cópia do acervo (nunca o original).

Fica fora de `testes/` de propósito: pela D-059, caso novo na suíte só entra com a confirmação de Vicente
(`scripts/trava_testes.py --confirmar`). Uso, da raiz do projeto:
    python testes_clv02/teste_coleta_verificada.py
"""
from __future__ import annotations

import glob
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path.cwd()
SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "conferir_coleta.py"


def veredito(raiz: Path) -> tuple[int, str]:
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), "--veredito", "--raiz", str(raiz)],
                       capture_output=True, text=True, timeout=300)
    return r.returncode, r.stdout + r.stderr


class ColetaVerificada(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for p in ("acervo", "entrada", "esquemas"):
            shutil.copytree(RAIZ / p, self.tmp / p)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def mexer(self, pasta: str, muda):
        arq = sorted(glob.glob(str(self.tmp / pasta / "*.json")))[0]
        d = json.loads(Path(arq).read_text(encoding="utf-8"))
        muda(d)
        Path(arq).write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")

    def reprova(self, regra: str):
        rc, out = veredito(self.tmp)
        self.assertEqual(rc, 1, out)
        self.assertIn(f"REPROVA  {regra}", out)

    def test_acervo_atual_passa(self):
        rc, out = veredito(self.tmp)
        self.assertEqual(rc, 0, out)
        self.assertIn("VEREDITO COLETA VERIFICADA", out)

    def test_trecho_abaixo_do_limiar(self):
        self.mexer("acervo/trechos", lambda d: d.update(grau_semelhanca=0.5))
        self.reprova("todo trecho em uso foi localizado na fonte")

    def test_proposicao_sem_evidencia(self):
        self.mexer("acervo/proposicoes", lambda d: d.update(evidencias=[]))
        self.reprova("toda proposicao tem evidencia que volta para ela")

    def test_fonte_sem_link(self):
        def tira(d):
            d.pop("url", None)
            (d.get("referencia") or {}).pop("link_permanente", None)
        self.mexer("acervo/fontes", tira)
        self.reprova("toda fonte tem link e entrada de origem")

    def test_pessoa_com_nome(self):
        self.mexer("acervo/pessoas", lambda d: d.update(nome="X"))
        self.reprova("pessoa aparece so por codigo")


if __name__ == "__main__":
    unittest.main(verbosity=2)
