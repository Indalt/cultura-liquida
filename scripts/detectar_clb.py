"""Detector de CLB candidatas novas no texto das Entradas (insumo 140, com 21 e 103; D-030, D-039), sem IA.
Regra detectar-clb-0.1.

Lê o título e a citação do resumo de cada Entrada (entrada/EN-*.json) e procura, frase a frase, os padrões
de nomeação de bebida. São padrões da língua e do registro, não listas de nomes:
  - **nomeação**: a palavra da classe ("bebida", o que toda CLB é; Fundação, §1) seguida, na mesma frase,
    de um verbo de nomear (chamada, denominada, conhecida como, designada, de nome) e do nome;
  - **aposto**: um nome logo antes da palavra da classe, depois de um artigo e ligado por vírgula, travessão
    ou "é/são" ("a cerveja é a bebida...", "o X, bebida fermentada..."), ou abrindo a frase com "é/são";
  - **aspas**: um nome entre aspas numa frase que tem a palavra da classe;
  - **molde de Termo**: a cabeça de uma designação de várias palavras de um Termo do registro (de
    "vinho de caju", a cabeça "vinho"), seguida de "de" e de outro insumo ("vinho de jenipapo"): o nome
    nasce do jeito que as fontes já nomearam uma CLB registrada, de baixo para cima;
  - **descrição**: a palavra da classe com um insumo ("bebida de pitaia", "bebida à base de soro"), sem
    nome. Não identifica CLB (a CLB se identifica pelo termo, D-039): fica só no relatório, para leitura.
O nome que já é forma de um Termo do registro conta como "já registrada" e não é candidata nova. Nada se
conclui: toda candidata nova pede leitura. Nenhum Termo nem CLB nasce aqui: pela regra do
`mencoes_incidentais.py`, só nasce Termo candidato quando o nome está no texto exato de um Trecho
localizado, e o título ou o resumo da Entrada não é Trecho.

Com `--lista`, grava as candidatas com nome no cartão de lista das CLB candidatas
(`trilhas/planejamento/clb-candidatas.md`, K-207, D-039), num bloco próprio, uma linha por candidata,
com a origem; o bloco se refaz a cada rodada e o resto do arquivo fica como está (o `fila_curadoria.py
--abrir-cartoes` reescreve o arquivo: rodar o detector depois dele).

Uso:
    python scripts/detectar_clb.py [--raiz <pasta>] [--saida <arq.json>] [--lista [<clb-candidatas.md>] [--simular]]
        [--conferir <nome>]
Código 0 = detectado (com ou sem candidatas); com --conferir, 1 se o nome não sai como candidata nova.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import OrderedDict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_json  # noqa: E402
from gerar_termo import formas  # noqa: E402

VERSAO = "detectar-clb-0.1"
CLASSE = "bebida"  # o que toda CLB é (Fundação, §1); a mesma de gerar_termo.py
PALAVRA = r"[^\W\d_][\w-]*"
NOMEAR = r"(?:chamad[ao]s?|denominad[ao]s?|conhecid[ao]s?\s+(?:como|por)|designad[ao]s?|de\s+nome)"
ABRE, FECHA = "\"“«‘", "\"”»’"
INICIO, FIM = "<!-- detectar-clb: início (gerado por scripts/detectar_clb.py; não editar à mão) -->", "<!-- detectar-clb: fim -->"


def _n(s: str) -> str:
    return " ".join(unicodedata.normalize("NFC", s or "").casefold().split())


def frases(texto: str) -> list[str]:
    return [f.strip() for f in re.split(r"(?<=[.;!?])\s+|\n+|\s\|\|\s", texto or "") if f.strip()]


def registro(raiz: Path) -> tuple[dict[str, str], list[str]]:
    """(forma normalizada → Termo) de todo Termo não retirado, e as cabeças das designações de várias palavras."""
    fs, cabecas = {}, []
    for arq in sorted((raiz / "acervo" / "termos").glob("TE-*.json")):
        t = carregar_json(arq)
        if t.get("retirado"):
            continue
        for f in formas(t):
            fs.setdefault(_n(f), t["id"])
        for d in t.get("designacoes", []):
            partes = _n(d["forma"]).split()
            if len(partes) >= 3 and partes[1] in ("de", "do", "da"):
                cabecas.append(partes[0])
    return fs, list(dict.fromkeys(cabecas))


def candidatos_da_frase(frase: str, cabecas: list[str]) -> list[tuple[str, str]]:
    """(padrão, nome ou descrição) achados numa frase."""
    f = unicodedata.normalize("NFC", frase)
    achados = []
    tem_classe = re.search(rf"(?<!\w){CLASSE}s?(?!\w)", f, re.I)
    if tem_classe:
        for m in re.finditer(rf"(?<!\w){CLASSE}s?(?!\w)[^.;:!?]{{0,80}}?(?<!\w){NOMEAR}\s+(?:de\s+|por\s+)?[{ABRE}]?\s*"
                             rf"(?P<nome>{PALAVRA}(?:\s+(?:de|do|da)\s+{PALAVRA})?)", f, re.I):
            achados.append(("nomeação", m.group("nome")))
        # o nome do aposto vem depois de um artigo (a cerveja, uma bebida) ou abre a frase com "é/são"
        for m in re.finditer(rf"(?:(?<!\w)(?:as?|os?|uma?)\s+(?P<nome>{PALAVRA}(?:\s+(?:de|do|da)\s+{PALAVRA})?)\s*(?:,|–|—|\s-|\s(?:é|são|era|eram))"
                             rf"|^(?P<nome2>{PALAVRA}(?:\s+(?:de|do|da)\s+{PALAVRA})?)\s+(?:é|são|era|eram))\s+"
                             rf"(?:uma?\s+|as?\s+|os?\s+)?{CLASSE}s?(?!\w)", f, re.I):
            achados.append(("aposto", m.group("nome") or m.group("nome2")))
        for m in re.finditer(rf"[{ABRE}]\s*(?P<nome>[^{FECHA}{ABRE}\d\n]{{2,40}}?)\s*[{FECHA}]", f):
            nome = m.group("nome").strip(" ,.-–")
            if nome and len(nome.split()) <= 4 and re.fullmatch(rf"{PALAVRA}(?:\s+{PALAVRA})*", nome):
                achados.append(("aspas", nome))
        for m in re.finditer(rf"(?<!\w){CLASSE}s?\s+(?:{PALAVRA}\s+){{0,3}}?(?:à base de|a base de|a partir de|feitas? de|de)\s+"
                             rf"(?:(?:suco|polpa|extrato|soro|xarope)\s+de\s+)?(?P<x>{PALAVRA})", f, re.I):
            achados.append(("descrição", f"{CLASSE} de {m.group('x')}"))
    for cab in cabecas:
        for m in re.finditer(rf"(?<!\w){re.escape(cab)}s?\s+(?P<lig>de|do|da)\s+(?P<x>{PALAVRA})", f, re.I):
            achados.append(("molde de Termo", f"{cab} {m.group('lig').lower()} {m.group('x')}"))
    return achados


def detectar(raiz: Path) -> dict:
    fs, cabecas = registro(raiz)
    cand: "OrderedDict[str, dict]" = OrderedDict()
    n_entradas = 0
    for arq in sorted((raiz / "entrada").glob("EN-*.json")):
        e = carregar_json(arq)
        n_entradas += 1
        for onde, texto in (("título", e.get("titulo")), ("resumo", e.get("citacao_resumo"))):
            for fr in frases(texto or ""):
                for padrao, nome in candidatos_da_frase(fr, cabecas):
                    k = _n(nome)
                    reg = fs.get(k)  # o nome inteiro é forma de um Termo do registro
                    c = cand.setdefault(k, {"nome": nome, "padroes": [], "entradas": [], "onde": [], "ja_registrada": reg})
                    if padrao not in c["padroes"]:
                        c["padroes"].append(padrao)
                    if e["id"] not in c["entradas"]:
                        c["entradas"].append(e["id"])
                        c["onde"].append(onde)
    com_nome = [c for c in cand.values() if set(c["padroes"]) - {"descrição"}]
    so_descricao = [c for c in cand.values() if not set(c["padroes"]) - {"descrição"}]
    ordem = lambda c: (-len(c["entradas"]), c["nome"].casefold())  # noqa: E731
    return {"versao_regra": VERSAO, "data": date.today().isoformat(), "classe": CLASSE, "cabecas_do_registro": cabecas,
            "entradas_lidas": n_entradas,
            "candidatas_novas": sorted([c for c in com_nome if not c["ja_registrada"]], key=ordem),
            "ja_registradas": sorted([c for c in com_nome if c["ja_registrada"]], key=ordem),
            "descricoes_sem_nome": sorted(so_descricao, key=ordem),
            "alcance": {"olhado": f"título e citação do resumo de {n_entradas} Entrada(s); {len(fs)} forma(s) de Termo do registro",
                        "fora": "o resumo inteiro e o texto completo (fora do Git); o nome que não aparece junto da palavra da classe, "
                                "entre aspas nem no molde de um Termo registrado; a leitura de sentido (se é bebida, se é prática "
                                "cultural), que é de quem lê a candidata"}}


def linha(c: dict) -> str:
    ens = ", ".join(c["entradas"][:5]) + (f" e mais {len(c['entradas']) - 5}" if len(c["entradas"]) > 5 else "")
    return (f"- sem CL: nome \"{c['nome']}\" (sem Termo); origem: {VERSAO} no texto de {ens} "
            f"({', '.join(sorted(set(c['onde'])))}), padrão {', '.join(c['padroes'])}; pede leitura: o nome não está num Trecho "
            "localizado, e o Termo candidato só nasce dele (D-039)")


def gravar_lista(arq: Path, d: dict, simular: bool = False) -> None:
    texto = arq.read_text(encoding="utf-8") if arq.exists() else "# CLB candidatas de outro termo (D-039)\n\n"
    if INICIO in texto:
        antes, resto = texto.split(INICIO, 1)
        depois = resto.split(FIM, 1)[1] if FIM in resto else ""
        texto = antes.rstrip("\n") + "\n" + depois.lstrip("\n")
    bloco = [INICIO, "", f"## Candidatas para leitura, achadas no texto das Entradas ({VERSAO}, {d['data']})", "",
             f"{len(d['candidatas_novas'])} nome(s) novo(s) em {d['entradas_lidas']} Entrada(s); "
             f"{len(d['ja_registradas'])} nome(s) já registrado(s) e {len(d['descricoes_sem_nome'])} descrição(ões) sem nome "
             "ficam só no relatório. Nenhuma é conclusão.", ""]
    bloco += [linha(c) for c in d["candidatas_novas"]] or ["- nenhuma candidata nova nesta rodada"]
    bloco += ["", FIM, ""]
    if simular:
        print("\n".join(bloco))
        return
    arq.parent.mkdir(parents=True, exist_ok=True)
    arq.write_text(texto.rstrip("\n") + "\n\n" + "\n".join(bloco), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", type=Path, default=RAIZ)
    ap.add_argument("--saida", type=Path)
    ap.add_argument("--lista", nargs="?", const="", default=None)
    ap.add_argument("--simular", action="store_true", help="com --lista, mostra o bloco sem gravar")
    ap.add_argument("--conferir", help="código 1 se este nome não sai como candidata nova")
    a = ap.parse_args()
    raiz = a.raiz if a.raiz.is_absolute() else RAIZ / a.raiz
    d = detectar(raiz)
    for c in d["candidatas_novas"]:
        print(f"candidata: \"{c['nome']}\" ({', '.join(c['padroes'])}; {len(c['entradas'])} Entrada(s): {', '.join(c['entradas'][:3])})")
    for c in d["ja_registradas"]:
        print(f"já registrada: \"{c['nome']}\" ({c['ja_registrada']}; {len(c['entradas'])} Entrada(s))")
    print(f"descrições sem nome (só no relatório): {len(d['descricoes_sem_nome'])}")
    if a.saida:
        p = a.saida if a.saida.is_absolute() else RAIZ / a.saida
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if a.lista is not None:
        p = Path(a.lista) if a.lista else raiz / "trilhas" / "planejamento" / "clb-candidatas.md"
        p = p if p.is_absolute() else RAIZ / p
        gravar_lista(p, d, a.simular)
        print(f"lista{' (simulada)' if a.simular else ''}: {p.relative_to(RAIZ).as_posix() if p.is_relative_to(RAIZ) else p}")
    print(f"{VERSAO}: {d['entradas_lidas']} Entrada(s); {len(d['candidatas_novas'])} candidata(s) nova(s) com nome; "
          f"{len(d['ja_registradas'])} já registrada(s); {len(d['descricoes_sem_nome'])} descrição(ões) sem nome")
    if a.conferir is not None:
        achou = any(_n(c["nome"]) == _n(a.conferir) for c in d["candidatas_novas"])
        print(f"conferir \"{a.conferir}\": {'candidata nova' if achou else 'não é candidata nova'}")
        return 0 if achou else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
