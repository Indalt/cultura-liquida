"""Diz a via de acesso a uma fonte pela regra intervencao-humana-0.1 (esquemas/intervencao-humana.json;
regras R-IH e R-TERMOS de clv02/regras/REGRAS.md; insumos 109 e 112; D-042, D-044, D-049). Sem IA.

Dois modos:
  --caso <nome>: o caso de 'intervenção humana' pedido (busca_a_mao, entrada_por_link,
      termos_no_navegador, pedido_de_acesso_a_instituicao, alertas_por_email, conta_login_ou_chave):
      "segue o plano" ou "espera financiamento (passo para melhoria)". Código 0.
  fatos da fonte: --pede nada|cadastro|conta|login|chave|pessoa; --termos lidos-sem-proibicao|proibem|nao-abrem;
      --pagina-automacao permite|proibe|nenhuma com --url-pagina-automacao (a página oficial de acesso
      automatizado do mesmo serviço). Ordem: o que a fonte pede vem antes de tudo (D-049); depois os
      termos e a página oficial (D-042, D-044). Com --portao, código 1 quando a fonte não vai à rotina.
Página de acesso automatizado sem o endereço não vale (código 1).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import ESQUEMAS, carregar_json  # noqa: E402

PEDE_CONTA = {"cadastro", "conta", "login", "chave"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--regra", type=Path, default=ESQUEMAS / "intervencao-humana.json")
    ap.add_argument("--caso")
    ap.add_argument("--pede", choices=sorted(PEDE_CONTA | {"nada", "pessoa"}), default="nada")
    ap.add_argument("--termos", choices=("lidos-sem-proibicao", "proibem", "nao-abrem"))
    ap.add_argument("--pagina-automacao", choices=("permite", "proibe", "nenhuma"), default="nenhuma")
    ap.add_argument("--url-pagina-automacao")
    ap.add_argument("--portao", action="store_true")
    a = ap.parse_args()
    r = carregar_json(a.regra)
    v = r["versao_regra"]
    if a.caso:
        c = r["casos"].get(a.caso)
        if not c:
            print(f"caso desconhecido: {a.caso} (casos: {', '.join(r['casos'])})")
            return 1
        extra = " (passo para melhoria; D-049, (3))" if c["decisao"] == "espera financiamento" else ""
        print(f"{a.caso}: {c['decisao']}{extra}: {c['o_que_e']}; a fonte pede: {c['a_fonte_pede']}; {c['por_que']} ({v})")
        return 0
    t = r["termos_que_o_robo_nao_le"]
    if a.pagina_automacao != "nenhuma" and not (a.url_pagina_automacao or "").startswith("http"):
        print(f"REPROVA: página oficial de acesso automatizado sem o endereço; o que se leu tem endereço ({v})")
        return 1
    rotina = False
    if a.pede in PEDE_CONTA:
        msg = f"a fonte pede {a.pede}: espera financiamento (passo para melhoria; D-049, (1) e (3))"
    elif a.pede == "pessoa":
        msg = "a fonte pede que uma pessoa da instituição conceda o acesso: espera financiamento (passo para melhoria; D-049)"
    elif a.termos == "proibem" or a.pagina_automacao == "proibe":
        msg = "os termos ou a página oficial proíbem o acesso automatizado: via humana (D-044), sem robô"
    elif a.termos == "nao-abrem" and a.pagina_automacao == "permite":
        rotina = True
        msg = f"termos que o robô não lê, com página oficial que permite: vai à rotina pelas regras de {a.url_pagina_automacao}; {t['nota']}"
    elif a.termos == "nao-abrem":
        msg = t["sem_pagina_oficial_de_acesso_automatizado"]
    elif a.termos == "lidos-sem-proibicao":
        rotina = True
        msg = "termos lidos sem proibição: vai à rotina (D-042, D-044, D-049, (2))"
    else:
        msg = "termos não informados: diga --termos (sem ler os termos, a fonte não vai à rotina)"
    print(f"{msg} ({v})")
    if a.portao and not rotina:
        print("PORTÃO: a fonte não vai à rotina")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
