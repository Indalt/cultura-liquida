"""Casos da rotina diária para CLB em geral, rodados por `scripts/rodar_testes.py`.

A rotina procura CLB em geral. Os nomes novos de bebida
que aparecem no texto das Entradas colhidas saem pelo detector sem IA (`detectar_clb.py`, regra
detectar-clb-0.1) para a lista das CLB candidatas, no mesmo dia em que a rotina grava Entrada nova.

Uso: python testes/rotinas/teste_rotina_nomes.py <caso>
Casos: nomes-novos-na-rotina
Código 0 = o caso se comportou como o critério diz; 1 = não.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import teste_rotinas as tr  # noqa: E402

LISTA = Path("trilhas") / "planejamento" / "clb-candidatas.md"
ENTRADA_COM_NOME = RAIZ / "testes" / "clv02-achar" / "raiz" / "entrada" / "EN-0004.json"


def caso_nomes_novos_na_rotina() -> str:
    d1, d2, _ = tr.dias()
    with tempfile.TemporaryDirectory() as t:
        r, logs = tr.montar(Path(t)), Path(t) / "logs"
        (r / "entrada").mkdir(exist_ok=True)
        en = json.loads(ENTRADA_COM_NOME.read_text(encoding="utf-8"))
        en.setdefault("url_ou_arquivo", "https://repositorio.example/handle/clb-teste")  # sintético, sem dado real
        (r / "entrada" / ENTRADA_COM_NOME.name).write_text(json.dumps(en, ensure_ascii=False), encoding="utf-8")
        for c in (["add", "-A"], ["commit", "-qm", "entrada anterior"]):
            subprocess.run(["git", *c], cwd=r, check=True, capture_output=True)
        out1 = tr.rodar(r, d1, logs)
        lista = r / LISTA
        assert "detectar-clb-0.1" in out1, out1[-800:]
        assert lista.exists(), "a rotina com Entrada nova não gravou a lista das CLB candidatas"
        texto = lista.read_text(encoding="utf-8")
        assert '- sem CL: nome "crivichaça" (sem Termo)' in texto, texto[-800:]
        # sem Entrada nova no dia seguinte, a lista não muda (nada a ler de novo)
        tr.rodar(r, d2, logs)
        assert lista.read_text(encoding="utf-8") == texto
        st = subprocess.run(["git", "show", "--stat", "--format=", "HEAD"], cwd=r, capture_output=True, text=True).stdout
        assert "clb-candidatas" not in st, st
        return ("rotina com Entrada nova: o detector sem IA pôs \"crivichaça\" na lista das CLB candidatas; "
                "sem Entrada nova, a lista fica como está")


CASOS = {"nomes-novos-na-rotina": caso_nomes_novos_na_rotina}

if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(CASOS[sys.argv[1]]())
