"""Gera a tabela do Anexo E da Fundação (ambientes candidatos) a partir do catálogo da pesquisa de 15/10.

Lê as fontes ("sources") de:
  - trilhas/2026-10-15_pesquisa/w16qvy0xk.output.json (frentes FH, PA e MO; o mesmo resultado do
    registro wf_89a76895-c9b.journal.jsonl);
  - trilhas/2026-10-15_pesquisa/wviefxn3h.output.json (lote A).
Junta as repetidas pelo nome (a primeira ocorrência vale) e escreve uma tabela em Markdown:
ambiente, tipo, via de acesso, como buscar (sintaxe), uso, nível, link e termos de uso.

Uso:
    python scripts/gerar_anexo_e.py [--saida arquivo.md]
    python scripts/gerar_anexo_e.py --de-ambientes [--saida arquivo.md] [--conferir Fundacao.md]

--de-ambientes (Fundação v0.3, V-33): a tabela sai do registro de ambientes (ambientes/AM-*.json), um por
linha, com código, nome, tipo, via de acesso, o estado calculado nos dois eixos (scripts/estado_ambientes.py)
e o número de Recortes. --conferir: a seção "## Anexo E" do arquivo tem exatamente os ambientes do registro,
com o código e o nome de cada um (o estado não se confere, porque muda a cada rodada; ele é o do dia em que
a tabela foi gerada); código 1 se falta, sobra ou diverge algum.
O texto de cada célula é o do catálogo, sem resumo: só as quebras de linha e as barras verticais
são trocadas, para não quebrar a tabela.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ  # noqa: E402

PASTA = RAIZ / "trilhas" / "2026-10-15_pesquisa"
ARQUIVOS = [("w16qvy0xk.output.json", "frentes FH, PA e MO"), ("wviefxn3h.output.json", "lote A")]


def fontes(obj, achadas: list[dict]) -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "sources" and isinstance(v, list):
                achadas.extend(x for x in v if isinstance(x, dict))
            else:
                fontes(v, achadas)
    elif isinstance(obj, list):
        for v in obj:
            fontes(v, achadas)


def celula(v) -> str:
    if v is None or v == "":
        return "—"
    if isinstance(v, (list, dict)):
        v = json.dumps(v, ensure_ascii=False)
    return str(v).replace("\r", " ").replace("\n", " ").replace("|", "/").strip()


CAB_AMBIENTES = ("| Código | Ambiente | Tipo | Via de acesso | Monitoramento | Escavação | Recortes |\n"
                 "|---|---|---|---|---|---|---|")


def linhas_de_ambientes(raiz: Path = RAIZ) -> list[tuple[str, str, str]]:
    """(código, nome, linha da tabela) de cada ambientes/AM-*.json, na ordem do código."""
    from estado_ambientes import calcular  # noqa: E402 (só neste modo)
    calc = {l["id"]: l for l in calcular(raiz)}
    saida = []
    for arq in sorted((raiz / "ambientes").glob("AM-*.json")):
        a = json.loads(arq.read_text(encoding="utf-8"))
        c = calc.get(a["id"], {})
        est = c.get("calculado", {})
        saida.append((a["id"], celula(a.get("nome")), "| " + " | ".join([
            a["id"], celula(a.get("nome")), celula(a.get("tipo_detalhe") or a.get("tipo")), celula(a.get("via_protocolo")),
            celula(est.get("monitoramento")), celula(est.get("escavacao")), str(c.get("recortes", 0)),
        ]) + " |"))
    return saida


def conferir_anexo_e(arquivo: Path, esperadas: list[tuple[str, str, str]]) -> list[str]:
    t = arquivo.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    ini = next((i for i, l in enumerate(t) if l.startswith("## Anexo E")), None)
    if ini is None:
        return ["seção '## Anexo E' não encontrada"]
    fim = next((i for i in range(ini + 1, len(t)) if t[i].startswith("## ")), len(t))
    achadas = {}
    for l in t[ini:fim]:
        cel = [x.strip() for x in l.strip().strip("|").split("|")]
        if l.startswith("| AM-") and len(cel) >= 2:
            achadas[cel[0]] = cel[1]
    prob = []
    for cod, nome, _ in esperadas:
        if cod not in achadas:
            prob.append(f"falta {cod} ({nome})")
        elif achadas[cod] != nome:
            prob.append(f"{cod}: nome '{achadas[cod]}' no Anexo E, '{nome}' no registro")
    codigos = {c for c, _, _ in esperadas}
    prob += [f"sobra {c} no Anexo E, fora do registro de ambientes" for c in achadas if c not in codigos]
    return prob


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--saida")
    ap.add_argument("--de-ambientes", action="store_true", help="gerar do registro de ambientes (v0.3)")
    ap.add_argument("--conferir", type=Path, help="com --de-ambientes: conferir o Anexo E deste arquivo")
    args = ap.parse_args()
    if args.de_ambientes:
        esperadas = linhas_de_ambientes()
        if args.conferir:
            arq = args.conferir if args.conferir.is_absolute() else RAIZ / args.conferir
            prob = conferir_anexo_e(arq, esperadas)
            for p in prob:
                print(p)
            print(f"Anexo E {'diverge' if prob else 'confere'}: {len(esperadas)} ambientes no registro, "
                  f"{len(prob)} problema(s)")
            return 1 if prob else 0
        texto = CAB_AMBIENTES + "\n" + "\n".join(l for _, _, l in esperadas) + "\n"
        if args.saida:
            Path(args.saida).write_text(texto, encoding="utf-8")
            print(f"{len(esperadas)} ambientes gravados em {args.saida}")
        else:
            sys.stdout.write(texto)
        return 0

    linhas, vistos = [], set()
    for nome, origem in ARQUIVOS:
        achadas: list[dict] = []
        fontes(json.loads((PASTA / nome).read_text(encoding="utf-8")), achadas)
        for f in achadas:
            chave = celula(f.get("name")).lower()
            if chave in vistos:
                continue
            vistos.add(chave)
            link = f.get("url") or f.get("permalink") or f.get("endpoint")
            linhas.append("| " + " | ".join([
                celula(f.get("name")), celula(f.get("kind")), celula(f.get("access")),
                celula(f.get("how_to_search")), celula(f.get("use")), celula(f.get("level")),
                celula(link), celula(f.get("terms")), origem,
            ]) + " |")

    cab = ("| Ambiente | Tipo | Via de acesso | Como buscar | Uso | Nível | Link | Termos de uso | Origem |\n"
           "|---|---|---|---|---|---|---|---|---|")
    texto = cab + "\n" + "\n".join(linhas) + "\n"
    if args.saida:
        Path(args.saida).write_text(texto, encoding="utf-8")
        print(f"{len(linhas)} ambientes gravados em {args.saida}")
    else:
        sys.stdout.write(texto)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
