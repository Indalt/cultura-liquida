"""Agenda das rotinas sem IA: o que roda em cada dia, por ambiente.

A cadência não é "cada ambiente toda semana": é **cada fonte no ritmo que aceita e que rende
novidade, medido pela ferramenta**. A regra (agenda-0.1; os números são provisórios):

- **O que a fonte aceita** vem da linha do ambiente em `ambientes/rotinas.json`, tirada da ficha de
  acesso: `cadencia_min_dias` (o menor intervalo; 1 sem limite publicado, maior quando uma passada
  inteira pesa na fonte, como a colheita OAI-PMH) e `cadencia_max_dias` (o maior intervalo, para
  nenhuma fonte ficar esquecida). `teto_chamadas` é o teto da rodada daquele ambiente.
- **O rendimento medido** vem das linhas das rodadas anteriores (`trilhas/relatorios/rodadas.jsonl`,
  uma por ambiente e dia, gravada pela `rotina_diaria.py` com ou sem novidade): o intervalo começa no
  mínimo; uma rodada com novidade (Entrada nova ou pegada nova) o leva de volta ao mínimo; uma rodada
  sem novidade o dobra, até o máximo; uma rodada com erro da fonte o mantém e a repete no dia seguinte.
- O ambiente roda no dia em que `hoje − última rodada ≥ intervalo`. Ambiente sem rodada anterior é
  **porta nova**: só abre com a fila de curadoria abaixo de uma semana (`fila_curadoria`).
- Ambiente com `ligado: false` não roda (o motivo fica na linha e no relatório).
- **agenda-0.3: as Consultas de cada ambiente saem da regra, não de uma lista.** Roda toda Consulta
  gravada (`ambientes/consultas/`) que o ambiente sabe rodar: no protocolo de colheita (OAI-PMH, feed),
  todas, porque o filtro é local; no protocolo de busca, as que têm tradução testada para o ambiente
  (`ambientes/traducao-consultas.json`, estado que começa por "testada"); na via humana ("assistido"),
  nenhuma. Uma Consulta nova, de qualquer CLB, entra na rotina assim que tem tradução testada (ou logo,
  na colheita), sem editar `rotinas.json`.
- **agenda-0.2:** o mínimo medido (`calibrar_cadencia.py`, registro `cadencia_rotinas_medida`)
  substitui o da ficha quando é maior e a linha do ambiente é a mesma com que se mediu (mesmo mínimo e
  máximo); linha mudada, vale a ficha até a próxima calibração.

Uso:
    python scripts/agendar.py [--data AAAA-MM-DD] [--raiz <pasta>]    # mostra o plano do dia
Importado pela `rotina_diaria.py` (plano(raiz, hoje, fila)).
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_json, carregar_valores  # noqa: E402
import adaptador_cursor  # noqa: E402
import adaptador_feed  # noqa: E402
import adaptador_oai  # noqa: E402
import adaptador_tainacan  # noqa: E402
import adaptador_vufind  # noqa: E402

CADENCIA = carregar_valores()["valores"]["cadencia_rotinas"]["valor"]  # registro de valores
MEDIDA = carregar_valores()["valores"].get("cadencia_rotinas_medida", {}).get("valor", {}).get("ambientes", {})

VERSAO = "agenda-0.3"
TIPOS = {m.PROTOCOLO: m.TIPO for m in (adaptador_vufind, adaptador_oai, adaptador_tainacan, adaptador_cursor, adaptador_feed)}
RODADAS = Path("trilhas") / "relatorios" / "rodadas.jsonl"


def linhas_rotinas(raiz: Path) -> dict[str, dict]:
    arq = raiz / "ambientes" / "rotinas.json"
    cfg = carregar_json(arq) if arq.exists() else {}
    return {k: v for k, v in cfg.items() if k.startswith("AM-")}


def consultas_do_ambiente(raiz: Path, ambiente: str) -> tuple[list[str], str]:
    """As Consultas que o ambiente sabe rodar (agenda-0.3) e, sem nenhuma, o porquê."""
    arq_ad = raiz / "ambientes" / "adaptadores.json"
    cfg = (carregar_json(arq_ad) if arq_ad.exists() else {}).get(ambiente)
    if not isinstance(cfg, dict) or not cfg.get("adaptador"):
        return [], "sem linha em ambientes/adaptadores.json"
    tipo = TIPOS.get(cfg["adaptador"])
    if tipo is None:
        return [], f"via {cfg['adaptador']}: a rotina sem IA não roda Consulta nela"
    pasta = raiz / "ambientes" / "consultas"
    todas = sorted(p.stem for p in pasta.glob("CO-*.json")) if pasta.exists() else []
    if tipo == "colheita":
        return todas, "nenhuma Consulta gravada"
    arq_tr = raiz / "ambientes" / "traducao-consultas.json"
    tr = carregar_json(arq_tr) if arq_tr.exists() else {}
    feitas = [co for co in todas if str((tr.get(co) or {}).get(ambiente, {}).get("estado", "")).startswith("testada")]
    return feitas, "nenhuma Consulta com tradução testada para o ambiente"


def rodadas(raiz: Path) -> list[dict]:
    arq = raiz / RODADAS
    if not arq.exists():
        return []
    return [json.loads(x) for x in arq.read_text(encoding="utf-8").splitlines() if x.strip()]


def intervalo(linha: dict, hist: list[dict]) -> int:
    """O intervalo em dias depois das rodadas dadas (em ordem de data), pela regra agenda-0.1 (a mesma na 0.2)."""
    mini = int(linha.get("cadencia_min_dias", CADENCIA["min_dias_padrao"]))
    maxi = max(mini, int(linha.get("cadencia_max_dias", CADENCIA["max_dias_padrao"])))
    n = mini
    for r in hist:
        if r.get("erro"):
            continue  # erro da fonte não mede rendimento
        n = mini if (r.get("entradas_novas", 0) or r.get("pegadas_novas", 0)) else min(maxi, n * 2)
    return n


def com_medida(am: str, linha: dict) -> dict:
    """A linha com o mínimo medido, se ele vale para ela (agenda-0.2)."""
    m = MEDIDA.get(am)
    mini = int(linha.get("cadencia_min_dias", CADENCIA["min_dias_padrao"]))
    maxi = max(mini, int(linha.get("cadencia_max_dias", CADENCIA["max_dias_padrao"])))
    if m and m["min_ficha"] == mini and m["max_dias"] == maxi and m["min_dias"] > mini:
        return dict(linha, cadencia_min_dias=m["min_dias"], cadencia_medida=True)
    return linha


def plano(raiz: Path, hoje: date, fila: int | None = None, fila_max: int = 15) -> list[dict]:
    """Uma linha por ambiente: roda ou não, e por quê."""
    por_amb: dict[str, list[dict]] = {}
    for r in rodadas(raiz):
        por_amb.setdefault(r["ambiente"], []).append(r)
    saida = []
    for am, linha in sorted(linhas_rotinas(raiz).items()):
        linha = com_medida(am, linha)
        hist = sorted(por_amb.get(am, []), key=lambda r: r["data"])
        cos, porque = consultas_do_ambiente(raiz, am)
        item = {"ambiente": am, "consultas": cos, "teto_chamadas": linha.get("teto_chamadas", 50), "roda": False}
        if not linha.get("ligado", False):
            item["motivo"] = f"desligado: {linha.get('motivo', 'sem motivo na linha')}"
        elif not item["consultas"]:
            item["motivo"] = f"sem Consulta: {porque}"
        elif not hist:
            if fila is not None and fila > fila_max:
                item["motivo"] = f"porta nova fechada: fila cheia ({fila} cartões, acima de {fila_max})"
            else:
                item.update(roda=True, motivo="porta nova: primeira rodada", intervalo=int(linha.get("cadencia_min_dias", CADENCIA["min_dias_padrao"])))
        else:
            n = intervalo(linha, hist)
            ultima = date.fromisoformat(hist[-1]["data"])
            dias = (hoje - ultima).days
            if hist[-1].get("erro") and dias >= 1:
                item.update(roda=True, motivo=f"repete: a última rodada ({ultima}) teve erro da fonte", intervalo=n)
            elif dias >= n:
                item.update(roda=True, motivo=f"intervalo de {n} dia(s) cumprido (última rodada em {ultima})", intervalo=n)
            else:
                item.update(motivo=f"intervalo de {n} dia(s); última rodada em {ultima}; volta em {n - dias} dia(s)", intervalo=n)
            if linha.get("cadencia_medida"):
                item["motivo"] += f"; mínimo medido de {linha['cadencia_min_dias']} dia(s) (calibrar-cadencia)"
        saida.append(item)
    return saida


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data")
    ap.add_argument("--fila", type=int, help="cartões na fila de curadoria (sem ele, não se confere)")
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    hoje = date.fromisoformat(a.data) if a.data else date.today()
    for it in plano(raiz, hoje, a.fila):
        print(f"{it['ambiente']}: {'RODA' if it['roda'] else 'não roda'}; {it['motivo']}")
    print(f"{VERSAO}: plano de {hoje}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
