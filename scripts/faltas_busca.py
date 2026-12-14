"""A Falta de busca (l. 427, 432): "busca interrompida por teto" e "total desconhecido", com tipo próprio
no contrato da Falta (`busca_incompleta`, com `subtipo_busca`) e encerrada, com trilha, quando o Recorte a
resolve (insumos 45 e 55, CLV02). Sem IA.

- Enquanto vale, a Falta de busca é dita, uma só por Recorte e subtipo: a rodada que bate no teto de novo
  não abre outra (o `recorte.py` acha a aberta e a mantém).
- Encerra-se quando o que faltava passou a existir pela própria busca, nunca por inferência (D-018):
  a "busca interrompida por teto", quando o Recorte fica "percorrido pela busca" ou "lido por inteiro";
  o "total desconhecido", quando a fonte passa a informar o total do Recorte. A Falta encerrada fica no
  acervo, com o campo `encerramento` (data, motivo, quem encerrou e a versão da regra): a quarentena não
  descarta (princípio 10), e "Falta resolvida" é o que reabre o Recorte (l. 592).
- As Faltas de busca gravadas antes do tipo próprio têm tipo "outro" e se reconhecem só pelo começo do
  texto; `--migrar` as passa ao tipo próprio, uma vez, sem mudar o texto, e `--conferir` reprova a que
  ficar com o tipo antigo.

Uso:
    python scripts/faltas_busca.py --conferir [--raiz <pasta>]          # código 1 com problema
    python scripts/faltas_busca.py --migrar [--simular] [--raiz <pasta>]
    python scripts/faltas_busca.py --encerrar [--simular] [--raiz <pasta>]
Uso como biblioteca (recorte.py): TIPO, TETO, TOTAL, carregar(), resolve(), encerrar().
"""
from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_esquema, carregar_json, validar_objeto  # noqa: E402
from _coleta import Execucao, gravar_json  # noqa: E402

VERSAO = "faltas-busca-0.1"
TIPO = "busca_incompleta"
TETO = "busca interrompida por teto"
TOTAL = "total desconhecido"
FINAIS = ("percorrido pela busca", "lido por inteiro")


def carregar(raiz: Path) -> dict[str, tuple[Path, dict]]:
    """As Faltas de `acervo/faltas/`, por id."""
    pasta = raiz / "acervo" / "faltas"
    return {(f := carregar_json(arq))["id"]: (arq, f) for arq in sorted(pasta.glob("F-*.json"))} if pasta.exists() else {}


def subtipo_legado(f: dict) -> str | None:
    """O subtipo da Falta de busca gravada com tipo "outro", antes do tipo próprio (só para migrar e conferir)."""
    if f.get("tipo") != "outro":
        return None
    return next((s for s in (TETO, TOTAL) if str(f.get("o_que_falta", "")).startswith(s + ":")), None)


def recorte_de(f: dict) -> str | None:
    return next((o for o in f.get("onde_aparece", []) if o.startswith("RC-")), None)


def aberta(f: dict) -> bool:
    return not f.get("encerramento")


def resolve(subtipo: str, r: dict) -> str | None:
    """O motivo, se o estado do Recorte resolve a Falta de busca deste subtipo."""
    if not r or r.get("retirado"):
        return None
    if subtipo == TETO and r.get("estado") in FINAIS:
        return (f"o Recorte {r['id']} ficou '{r['estado']}': visto {r.get('total_visto')} de "
                f"{r.get('total_informado') if r.get('total_informado') is not None else '?'}")
    if subtipo == TOTAL and r.get("total_informado") is not None:
        return f"a fonte informou o total do Recorte {r['id']}: {r['total_informado']}"
    return None


def encerrar(f: dict, motivo: str, por: str) -> dict:
    f = dict(f)
    f["encerramento"] = {"data": date.today().isoformat(), "motivo": motivo, "por": por, "versao_regra": VERSAO}
    return f


def recortes(raiz: Path) -> dict[str, dict]:
    pasta = raiz / "ambientes" / "recortes"
    return {(r := carregar_json(arq))["id"]: r for arq in sorted(pasta.glob("RC-*.json"))} if pasta.exists() else {}


def conferir(raiz: Path) -> list[str]:
    problemas = []
    rcs = recortes(raiz)
    for fid, (_, f) in carregar(raiz).items():
        if s := subtipo_legado(f):
            problemas.append(f"{fid} é Falta de busca com tipo 'outro' ({s}): passe ao tipo {TIPO} com --migrar (insumo 45)")
            continue
        if f.get("tipo") != TIPO:
            continue
        rc = recorte_de(f)
        if not rc:
            problemas.append(f"{fid}: Falta de busca sem o Recorte em onde_aparece")
        elif aberta(f) and (m := resolve(f.get("subtipo_busca", ""), rcs.get(rc, {}))):
            problemas.append(f"{fid} segue aberta, e o Recorte {rc} está "
                             + (f"'{rcs[rc]['estado']}'" if f.get("subtipo_busca") == TETO else "com o total informado")
                             + f": {m} (insumo 55)")
    return problemas


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--conferir", action="store_true")
    ap.add_argument("--migrar", action="store_true")
    ap.add_argument("--encerrar", action="store_true")
    ap.add_argument("--simular", action="store_true", help="diz o que faria, sem gravar")
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    if not (a.conferir or a.migrar or a.encerrar):
        ap.error("--conferir, --migrar ou --encerrar")
    esq = carregar_esquema("falta")
    sim = " (simulado)" if a.simular else ""
    ex = None
    if a.migrar or a.encerrar:
        ex = Execucao("script", f"Faltas de busca: tipo próprio e encerramento ({VERSAO}; insumos 45 e 55)", simular=a.simular)
    if a.migrar:
        n = 0
        for fid, (arq, f) in carregar(raiz).items():
            if s := subtipo_legado(f):
                novo = dict(f, tipo=TIPO, subtipo_busca=s)
                if erros := validar_objeto(novo, esq):
                    print(f"REPROVA {fid}: {'; '.join(erros)}")
                    return 1
                if not a.simular:
                    gravar_json(arq, novo)
                n += 1
                ex.saidas.append(f"acervo/faltas/{fid}.json")
                print(f"{fid}: tipo 'outro' → {TIPO} ({s}){sim}")
        print(f"{VERSAO}: {n} Falta(s) de busca passa(m) a {TIPO}{sim}")
        ex.acoes.append(f"--migrar: tipo 'outro' com o texto de Falta de busca → {TIPO}")
        ex.resultados.append(f"{n} Falta(s) de busca passaram ao tipo próprio, sem mudar o texto")
    if a.encerrar:
        n = 0
        rcs = recortes(raiz)
        for fid, (arq, f) in carregar(raiz).items():
            if f.get("tipo") != TIPO or not aberta(f) or not (rc := recorte_de(f)):
                continue
            if m := resolve(f.get("subtipo_busca", ""), rcs.get(rc, {})):
                novo = encerrar(f, m, f"scripts/faltas_busca.py ({ex.id})")
                if erros := validar_objeto(novo, esq):
                    print(f"REPROVA {fid}: {'; '.join(erros)}")
                    return 1
                if not a.simular:
                    gravar_json(arq, novo)
                n += 1
                ex.saidas.append(f"acervo/faltas/{fid}.json")
                ex.decisoes.append({"item": fid, "decisao": "falta", "motivo": f"Falta de busca encerrada: {m} ({VERSAO})"})
                print(f"{fid}: encerrada{sim}: {m}")
        print(f"{VERSAO}: {n} Falta(s) de busca encerrada(s){sim}")
        ex.acoes.append("--encerrar: Faltas de busca abertas cujo Recorte as resolve")
        ex.resultados.append(f"{n} Falta(s) de busca encerrada(s), com a trilha no campo encerramento")
    if ex:
        ex.olhado.append(f"acervo/faltas e ambientes/recortes de {raiz.name or raiz}")
        ex.saidas = list(dict.fromkeys(ex.saidas))
        print(ex.gravar_log() if not a.simular else "simulado: log não gravado")
    if a.conferir:
        problemas = conferir(raiz)
        for p in problemas:
            print("PROBLEMA", p)
        print(f"{VERSAO}: {len(problemas)} problema(s) nas Faltas de busca")
        return 1 if problemas else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
