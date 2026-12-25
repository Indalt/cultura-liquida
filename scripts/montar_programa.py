"""Monta um programa de aulas do campo de ação a partir de blocos escritos pela IA (habilidade planejar-aulas).

A IA escreve só o texto dos blocos; este script faz o resto, sem IA:
  material  prepara, para cada bloco, o material fechado: só as afirmações do bloco, com o grau em
            palavras e a citação curta prontos (a IA não abre o acervo).
  montar    junta os blocos em N aulas (1, 3, 5... conforme as montagens do programa), põe as
            referências de cada aula, e grava a nota do educador (rastreio, cuidados, carimbo,
            espaço para anotar) e o kit do professor com as referências. Cada aula leva uma só
            previsão de duração (a soma das previsões dos blocos), sem aviso: o tempo é proposta
            para organizar e submeter o plano, e na sala é elástico.
  conferir  barra a invenção: toda marca <!-- PR-nnnn --> existe no acervo e pertence ao material do
            bloco; toda data, número e nome próprio do bloco aparece no material; nenhum dado pessoal.
  pdf       converte os .md de uma pasta montada (aulas, nota, kit) em HTML e PDF para imprimir ou
            enviar, em <pasta>/impressao/ (fora do Git). O PDF sai pelo navegador da máquina (Edge,
            Chrome ou Chromium, sem janela); sem navegador, sai só o HTML, que abre em qualquer um.

O programa é um JSON na pasta do programa (programa.json):
  {"clb": "CL-nnnn", "titulo": "...", "minutos_por_aula": 50,
   "carimbo": {"versao_ficha": "...", "nivel": "...", "data": "AAAA-MM-DD", "como_citar": "..."},
   "cuidados": ["texto simples", ...], "faltas": ["F-nnnn: o que falta", ...],
   "blocos": [{"id": "abertura", "titulo": "...", "minutos": 15, "proposicoes": ["PR-nnnn", ...]}, ...],
  ("minutos_por_aula" e "minutos" são previsões, não limites.)
   "montagens": {"1": [["abertura", "b1"]], "3": [["abertura", "b1"], ["b2"], ["b3"]]}}
Os blocos ficam em <pasta>/blocos/<id>.md; o kit, em <pasta>/blocos/kit.md (opcional).
Cada frase com fato leva logo depois a marca invisível <!-- PR-nnnn --> da afirmação.

Uso:
    python scripts/montar_programa.py material <programa.json> [--saida DIR]
    python scripts/montar_programa.py montar   <programa.json> --aulas 3 [--saida DIR]
    python scripts/montar_programa.py conferir <programa.json>
    python scripts/montar_programa.py pdf      <pasta montada> [--saida DIR] [--sem-pdf]
Código 0 = feito ou conferido; 1 = reprovado (a conferência diz o quê); 2 = erro de entrada.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ  # noqa: E402
from procurar_dado_pessoal import achar  # noqa: E402

VERSAO = "montar-programa-0.2"
ACERVO = RAIZ / "acervo"
MARCA = re.compile(r"<!--\s*(PR-\d{4})\s*-->")
COMENTARIO = re.compile(r"<!--.*?-->", re.S)


def _registro(pasta: str, id_: str) -> dict:
    arq = ACERVO / pasta / f"{id_}.json"
    if not arq.exists():
        achados = list((ACERVO / pasta).rglob(f"{id_}.json"))
        if not achados:
            raise FileNotFoundError(f"{id_} não existe em acervo/{pasta}")
        arq = achados[0]
    return json.loads(arq.read_text(encoding="utf-8"))


def lados(pr: dict) -> tuple[list[str], list[str]]:
    """(quem diz a favor, quem diz o contrário), pelas Evidências que contam: o documento, com o papel de quem fala nele
    quando a fala é de outra pessoa."""
    favor, contra = [], []
    for ev_id in pr.get("evidencias", []):
        ev = _registro("evidencias", ev_id)
        fo = _registro("fontes", _registro("trechos", ev["trecho"])["fonte"])
        if ev.get("retirado") or fo.get("retirado") or ev_id in (pr.get("fora_da_conta") or {}):
            continue
        voz, quem = ev.get("voz") or {}, citacao_curta(fo["referencia"])[1:-1]
        if voz.get("tipo") == "pessoa citada em fala direta" and voz.get("papel"):
            quem = f"{voz['papel']} em {quem}"
        lado = favor if ev.get("sentido") == "a favor" else contra
        if quem not in lado:
            lado.append(quem)
    return favor, contra


def grau_em_palavras(pr: dict) -> str:
    if (pr.get("lambda") or 0) > 0 or pr.get("tensao_interna"):  # tensão interna: os dois lados na mesma origem
        favor, contra = lados(pr)
        mesmo = " (os dois lados no mesmo documento)" if set(favor) & set(contra) else ""
        favor, contra = ("; ".join(x) or "nenhuma fonte" for x in (favor, contra))
        return f"as fontes divergem: a favor, {favor}; em sentido contrário, {contra}{mesmo}"
    return {"verdadeiro": "fontes independentes concordam",
            "intermediário": "uma fonte só, ainda sem confirmação independente",
            "paracompleto": "as fontes não bastam para afirmar nem negar"}.get(pr.get("estado"), pr.get("estado", "?"))


def fontes_da(pr: dict) -> list[dict]:
    """[{fo, localizador, ref}] pelas Evidências da Proposição (Evidência -> Trecho -> Fonte)."""
    saida, vistos = [], set()
    for ev_id in pr.get("evidencias", []):
        ev = _registro("evidencias", ev_id)
        tr = _registro("trechos", ev["trecho"])
        fo = _registro("fontes", tr["fonte"])
        if fo.get("retirado"):  # a quase cópia não conta como Fonte
            continue
        chave = (fo["id"], tr.get("localizador", ""))
        if chave in vistos:
            continue
        vistos.add(chave)
        saida.append({"fo": fo["id"], "localizador": tr.get("localizador", "").split(";")[0],
                      "trecho": tr.get("texto_exato", ""), "ref": fo["referencia"]})
    return saida


def citacao_curta(ref: dict) -> str:
    inst = ref.get("autor") or ref["instituicao"].split(" (")[0]
    return f"({inst}, {ref['ano']})"


def referencia_completa(ref: dict) -> str:
    quem = ref.get("autor") or ref["instituicao"]
    return f"{quem}. *{ref['titulo']}*. {ref['ano']}. Disponível em: {ref['link_permanente']}."


def carregar_programa(caminho: Path) -> dict:
    prog = json.loads(caminho.read_text(encoding="utf-8"))
    prog["_pasta"] = caminho.parent
    prog["_blocos"] = {b["id"]: b for b in prog["blocos"]}
    return prog


def material_do_bloco(bloco: dict) -> list[dict]:
    itens = []
    for pr_id in bloco["proposicoes"]:
        pr = _registro("proposicoes", pr_id)
        fs = fontes_da(pr)
        itens.append({"pr": pr_id, "valor": pr["valor"], "grau": grau_em_palavras(pr),
                      "aviso": bool(pr.get("sustenta_aviso_saude_politica")),
                      "citacao": "; ".join(dict.fromkeys(citacao_curta(f["ref"]) for f in fs)), "fontes": fs})
    return itens


def cmd_material(prog: dict, saida: Path | None = None) -> int:
    pasta = (saida or prog["_pasta"]) / "material"
    pasta.mkdir(parents=True, exist_ok=True)
    for b in prog["blocos"]:
        linhas = [f"# Material do bloco {b['id']}: {b['titulo']} (previsão: {b.get('minutos', '?')} min)", "",
                  "Só estas afirmações entram no bloco. O que não está aqui não entra na aula. "
                  "Depois de cada frase com fato, ponha a marca invisível <!-- PR-nnnn -->. "
                  "Use o grau em palavras e a citação como estão.", ""]
        for i in material_do_bloco(b):
            linhas.append(f"- **{i['pr']}** — {i['valor']}")
            linhas.append(f"  - grau: {i['grau']}; citação: {i['citacao']}")
            if i["aviso"]:
                linhas.append("  - sustenta aviso (saúde, norma ou risco): só \"a fonte diz\", sem conselho nem instrução")
        (pasta / f"{b['id']}.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"{VERSAO}: material de {len(prog['blocos'])} bloco(s) em {pasta}")
    return 0


def _frase_antes(texto: str, pos: int) -> str:
    antes = COMENTARIO.sub("", texto[:pos]).rstrip()
    frase = re.split(r"(?<=[.!?])\s+|\n", antes)[-1].strip(" -*")
    palavras = frase.split()
    return " ".join(palavras[:12]) + (" ..." if len(palavras) > 12 else "")


def _ler_bloco(prog: dict, id_: str) -> str:
    arq = prog["_pasta"] / "blocos" / f"{id_}.md"
    if not arq.exists():
        raise FileNotFoundError(f"falta o bloco {arq}")
    return arq.read_text(encoding="utf-8")


def _referencias(textos: list[str]) -> list[str]:
    refs = {}
    for t in textos:
        for pr_id in MARCA.findall(t):
            for f in fontes_da(_registro("proposicoes", pr_id)):
                refs[f["fo"]] = referencia_completa(f["ref"])
    return [refs[k] for k in sorted(refs)]


def cmd_montar(prog: dict, n: int, saida: Path | None = None) -> int:
    montagem = prog.get("montagens", {}).get(str(n))
    if not montagem:
        print(f"erro: o programa não tem montagem para {n} aula(s); há: {sorted(prog.get('montagens', {}))}")
        return 2
    pasta = saida or prog["_pasta"]
    pasta.mkdir(parents=True, exist_ok=True)
    nota = [f"> Rascunho, não publicado. Nota do educador — {prog['titulo']} em {n} aula(s).", "",
            f"# Nota do educador: {prog['titulo']}", "",
            "Esta nota é só do educador: diz de onde vem cada frase das aulas, os cuidados e onde adaptar. "
            "As aulas não dependem dela para serem dadas.", "",
            "## Ajuste ao público e ao educador", "", "Público: ______________________________", "",
            "Educador (formação, lugar, pertencimento, língua; se é quem sabe fazer): ______________________________", "",
            "O que muda nas aulas: ______________________________", ""]
    for k, ids in enumerate(montagem, 1):
        textos = [_ler_bloco(prog, i) for i in ids]
        minutos = sum(prog["_blocos"][i].get("minutos", 0) for i in ids) or prog.get("minutos_por_aula")
        titulo = " · ".join(prog["_blocos"][i]["titulo"] for i in ids)
        corpo = [f"> Rascunho, não publicado.", "", f"# Aula {k} de {n} — {titulo}", "",
                 *([f"Previsão: cerca de {minutos} minutos.", ""] if minutos else [])]
        for i, t in zip(ids, textos):
            corpo += [t.rstrip(), ""]
        refs = _referencias(textos)
        if refs:
            corpo += ["## Referências", ""] + [f"- {r}" for r in refs]
        (pasta / f"aula-{k}.md").write_text("\n".join(corpo) + "\n", encoding="utf-8")
        nota += [f"## Aula {k}: {titulo}", "", "| Frase da aula | Afirmação | Grau | Fonte | Onde |", "|---|---|---|---|---|"]
        for t in textos:
            for m in MARCA.finditer(t):
                pr = _registro("proposicoes", m.group(1))
                for f in fontes_da(pr) or [{"fo": "—", "localizador": "—"}]:
                    nota.append(f"| {_frase_antes(t, m.start()).replace('|', '/')} | {m.group(1)} | "
                                f"{grau_em_palavras(pr)} | {f['fo']} | {f['localizador']} |")
        nota += ["", "**Anotações (à mão ou digitadas):**", ""]
        for _ in range(5):
            nota += ["______________________________________________", ""]
        nota += ["Digite aqui: ", ""]
    nota += ["## Cuidados", ""] + [f"- {c}" for c in prog.get("cuidados", [])]
    nota += ["", "## O que as fontes ainda não dizem", ""] + [f"- {f}" for f in prog.get("faltas", [])]
    c = prog.get("carimbo", {})
    nota += ["", "## Carimbo", f"- **Versão da ficha:** {c.get('versao_ficha', '?')}", f"- **Nível:** {c.get('nivel', '?')}",
             f"- **Faltas:** ver \"O que as fontes ainda não dizem\"", f"- **Data:** {c.get('data', '?')}",
             f"- **Como citar:** {c.get('como_citar', '?')}", "- **Aviso:** não é orientação jurídica nem sanitária.",
             f"- **Montado por:** scripts/montar_programa.py ({VERSAO})"]
    (pasta / "nota-do-educador.md").write_text("\n".join(nota) + "\n", encoding="utf-8")
    kit = prog["_pasta"] / "blocos" / "kit.md"
    if kit.exists():
        t = kit.read_text(encoding="utf-8")
        refs = _referencias([t])
        saida = ["> Rascunho, não publicado.", "", t.rstrip(), ""] + (["## Referências", ""] + [f"- {r}" for r in refs] if refs else [])
        (pasta / "kit-do-professor.md").write_text("\n".join(saida) + "\n", encoding="utf-8")
    for velho in sorted(pasta.glob("aula-*.md")):
        if int(re.search(r"\d+", velho.stem).group()) > n:
            velho.unlink()
    print(f"{VERSAO}: {n} aula(s), nota do educador{' e kit' if kit.exists() else ''} em {pasta}")
    return 0


# números que são da própria aula, não fato: minutos, faixas de roteiro, itens numerados, "aula 2", códigos P-1
NAO_FATO = re.compile(r"\d+\s*(?:[-–a]\s*\d+\s*)?min(?:utos)?\b|^\s*\|?\s*\d+\s*[-–]\s*\d+\s*\||^\s*\d+[.)]\s|"
                      r"[Aa]ulas?\s+\d+|\bP-\d+\b|\b\d+\s+aulas?\b", re.M)
NUMERO = re.compile(r"\b\d+(?:[.,]\d+)?\b")
NOME = re.compile(r"[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+(?:\s+(?:d[aeo]s?\s+)?[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+)*")


def nomes_proprios(texto: str) -> set[str]:
    """Palavras com maiúscula que não abrem frase, linha ou item (heurística: o que sobra é provável nome)."""
    achados = set()
    for m in NOME.finditer(texto):
        antes = texto[:m.start()].rstrip(" \t*_\"'(“")
        if not antes or antes[-1] in ".!?:\n|#->":
            continue
        achados.add(m.group(0))
    return achados


def _sem_acento(s: str) -> str:
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def conferir_bloco(bloco: dict, texto: str, permitidos: set[str]) -> list[str]:
    problemas = []
    for pr_id in MARCA.findall(texto):
        if pr_id not in permitidos:
            problemas.append(f"marca {pr_id} fora do material do bloco")
    itens = [i for i in material_do_bloco(bloco)] if bloco else []
    corpus = _sem_acento(" ".join([i["valor"] + " " + i["citacao"] + " " + " ".join(
        f["trecho"] + " " + f["ref"]["titulo"] + " " + f["ref"]["instituicao"] for f in i["fontes"]) for i in itens]))
    limpo = NAO_FATO.sub(" ", COMENTARIO.sub(" ", texto))
    for n in sorted(set(NUMERO.findall(limpo))):
        if _sem_acento(n) not in corpus:
            problemas.append(f"número ou data fora do material: {n}")
    for nome in sorted(nomes_proprios(limpo)):
        if _sem_acento(nome) not in corpus:
            problemas.append(f"nome próprio fora do material: {nome}")
    for linha, tipo, trecho in achar(texto):
        problemas.append(f"dado pessoal ({tipo}) na linha {linha}: {trecho}")
    return problemas


def cmd_conferir(prog: dict) -> int:
    todos, total = set(), 0
    for b in prog["blocos"]:
        for pr_id in b["proposicoes"]:
            try:
                _registro("proposicoes", pr_id)
                todos.add(pr_id)
            except FileNotFoundError as e:
                print(f"REPROVA  {b['id']}: {e}")
                total += 1
    for b in prog["blocos"]:
        try:
            texto = _ler_bloco(prog, b["id"])
        except FileNotFoundError as e:
            print(f"REPROVA  {b['id']}: {e}")
            total += 1
            continue
        probs = conferir_bloco(b, texto, set(b["proposicoes"]))
        total += len(probs)
        print(("REPROVA  " if probs else "PASSA    ") + b["id"] + "".join(f"\n  - {p}" for p in probs))
    kit = prog["_pasta"] / "blocos" / "kit.md"
    if kit.exists():
        t = kit.read_text(encoding="utf-8")
        probs = [f"marca {p} fora do programa" for p in MARCA.findall(t) if p not in todos]
        probs += [f"dado pessoal ({tp}) na linha {ln}: {tr}" for ln, tp, tr in achar(t)]
        total += len(probs)
        print(("REPROVA  " if probs else "PASSA    ") + "kit" + "".join(f"\n  - {p}" for p in probs))
    print(f"{VERSAO}: {'PASSA' if not total else f'REPROVA ({total} ponto(s) a corrigir)'}")
    return 0 if not total else 1


# --- pdf: o .md montado vira HTML e PDF, para imprimir ou enviar (sem IA) ---

# a arroba vai separada da palavra porque o procurar_dado_pessoal.py lê "arroba + palavra" como perfil
CSS = "@" + """page { size: A4; margin: 2cm; }  /* fim da regra da página */
body { font-family: Georgia, 'Times New Roman', serif; font-size: 12pt; line-height: 1.45; color: #111;
       background: #fff; max-width: 46em; margin: 0 auto; padding: 1em; }
h1 { font-size: 18pt; margin: 1.2em 0 .4em; break-after: avoid; }
h2 { font-size: 14pt; margin: 1em 0 .3em; break-after: avoid; }
h3, h4 { font-size: 12pt; margin: .8em 0 .2em; break-after: avoid; }
blockquote { margin: 0 0 1em; padding: .3em .8em; border-left: 3px solid #999; color: #444; }
table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: .5em 0; }
th, td { border: 1px solid #999; padding: .25em .4em; text-align: left; vertical-align: top; }
li { margin: .15em 0; }
hr { border: 0; border-top: 1px solid #bbb; margin: 1.5em 0; }
code { font-family: Consolas, monospace; font-size: 10pt; }
a { color: #114; overflow-wrap: anywhere; }
"""
ITEM = re.compile(r"^(\s*)([-*]|\d+[.)])\s+(.*)$")
INICIO_DE_BLOCO = re.compile(r"^(\s*([-*]|\d+[.)])\s|#{1,4}\s|>|\s*\||\s*(-{3,}|\*{3,})\s*$)")


def _inline(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"(?<![\"'>])(https?://[^\s<>()]+?)([.,;:]?)(?=\s|$|\))", r'<a href="\1">\1</a>\2', s)
    return s


def md_para_html(md: str, titulo: str) -> str:
    """Converte o markdown simples das aulas (títulos, listas, tabelas, citação, ênfase) em HTML."""
    linhas = COMENTARIO.sub("", md).splitlines()
    out: list[str] = []
    pilha: list[tuple[str, int]] = []          # listas abertas: (ul|ol, recuo)

    def fechar(ate: int = -1) -> None:
        while pilha and pilha[-1][1] > ate:
            out.append(f"</li></{pilha.pop()[0]}>")

    i = 0
    while i < len(linhas):
        ln = linhas[i]
        if m := ITEM.match(ln):
            recuo, tipo, texto = len(m.group(1)), ("ul" if m.group(2) in "-*" else "ol"), m.group(3)
            fechar(recuo)
            if pilha and pilha[-1][1] == recuo:
                if pilha[-1][0] == tipo:
                    out.append("</li>")
                else:
                    out.append(f"</li></{pilha.pop()[0]}><{tipo}>")
                    pilha.append((tipo, recuo))
            else:
                out.append(f"<{tipo}>")
                pilha.append((tipo, recuo))
            out.append(f"<li>{_inline(texto)}")
            i += 1
            continue
        if pilha and ln.strip() and (ln.startswith(" ") or not INICIO_DE_BLOCO.match(ln)) and linhas[i - 1].strip():
            out.append(" " + _inline(ln.strip()))
            i += 1
            continue
        fechar()
        if not ln.strip():
            i += 1
        elif m := re.match(r"^(#{1,4})\s+(.*)$", ln):
            n = len(m.group(1))
            out.append(f"<h{n}>{_inline(m.group(2))}</h{n}>")
            i += 1
        elif re.match(r"^\s*(-{3,}|\*{3,})\s*$", ln):
            out.append("<hr>")
            i += 1
        elif ln.startswith(">"):
            bloco = []
            while i < len(linhas) and linhas[i].startswith(">"):
                bloco.append(linhas[i].lstrip(">").strip())
                i += 1
            out.append(f"<blockquote><p>{'<br>'.join(_inline(b) for b in bloco)}</p></blockquote>")
        elif ln.lstrip().startswith("|"):
            tab = []
            while i < len(linhas) and linhas[i].lstrip().startswith("|"):
                tab.append(linhas[i].strip().strip("|"))
                i += 1
            celulas = [[c.strip() for c in r.split("|")] for r in tab if not re.fullmatch(r"[\s|:-]+", r)]
            if celulas:
                cab, *corpo = celulas
                out.append("<table><thead><tr>" + "".join(f"<th>{_inline(c)}</th>" for c in cab) + "</tr></thead><tbody>")
                out += ["<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in r) + "</tr>" for r in corpo]
                out.append("</tbody></table>")
        else:
            par = [ln.strip()]
            i += 1
            while i < len(linhas) and linhas[i].strip() and not INICIO_DE_BLOCO.match(linhas[i]):
                par.append(linhas[i].strip())
                i += 1
            out.append(f"<p>{' '.join(_inline(x) for x in par)}</p>")
    fechar()
    return ('<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f"<title>{html.escape(titulo)}</title><style>{CSS}</style></head>\n<body>\n"
            + "\n".join(out) + "\n</body></html>\n")


def _navegador() -> str | None:
    """O navegador da máquina que imprime em PDF sem janela (CLB_NAVEGADOR escolhe outro)."""
    if os.environ.get("CLB_NAVEGADOR"):
        return os.environ["CLB_NAVEGADOR"]
    for nome in ("msedge", "chrome", "google-chrome", "chromium", "chromium-browser"):
        if achado := shutil.which(nome):
            return achado
    for var in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA"):
        base = os.environ.get(var)
        for rel in ("Microsoft/Edge/Application/msedge.exe", "Google/Chrome/Application/chrome.exe"):
            if base and (Path(base) / rel).exists():
                return str(Path(base) / rel)
    return None


def cmd_pdf(pasta: Path, saida: Path | None = None, sem_pdf: bool = False) -> int:
    if not pasta.is_dir():
        print(f"erro: {pasta} não é uma pasta montada")
        return 2
    mds = sorted(pasta.glob("*.md"))
    if not mds:
        print(f"erro: nenhum .md em {pasta}")
        return 2
    destino = saida or pasta / "impressao"
    destino.mkdir(parents=True, exist_ok=True)
    nav = None if sem_pdf else _navegador()
    pdfs, falhas = 0, []
    for md in mds:
        texto = md.read_text(encoding="utf-8")
        m = re.search(r"^#\s+(.*)$", texto, re.M)
        arq_html = destino / f"{md.stem}.html"
        arq_html.write_text(md_para_html(texto, m.group(1) if m else md.stem), encoding="utf-8")
        if not nav:
            continue
        arq_pdf = (destino / f"{md.stem}.pdf").resolve()
        arq_pdf.unlink(missing_ok=True)
        try:
            with tempfile.TemporaryDirectory() as perfil:
                subprocess.run([nav, "--headless", "--disable-gpu", "--no-first-run", f"--user-data-dir={perfil}",
                                "--no-pdf-header-footer", f"--print-to-pdf={arq_pdf}", arq_html.resolve().as_uri()],
                               capture_output=True, timeout=120)
        except (OSError, subprocess.TimeoutExpired) as e:
            falhas.append(f"{md.name}: {type(e).__name__}")
            continue
        if arq_pdf.exists() and arq_pdf.stat().st_size > 0:
            pdfs += 1
        else:
            falhas.append(f"{md.name}: o navegador não gerou o PDF")
    print(f"{VERSAO}: {len(mds)} HTML e {pdfs} PDF em {destino}"
          + ("" if nav or sem_pdf else " (sem navegador: só HTML, que abre e imprime em qualquer navegador)"))
    for f in falhas:
        print(f"aviso: {f}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("acao", choices=["material", "montar", "conferir", "pdf"])
    ap.add_argument("programa", type=Path, help="o programa.json (no pdf: a pasta montada)")
    ap.add_argument("--aulas", type=int)
    ap.add_argument("--saida", type=Path, help="pasta de saída (padrão: a pasta do programa; no pdf, <pasta>/impressao)")
    ap.add_argument("--sem-pdf", action="store_true", help="no pdf: só o HTML, sem chamar o navegador")
    a = ap.parse_args()
    caminho = a.programa if a.programa.is_absolute() else RAIZ / a.programa
    try:
        saida = (a.saida if a.saida.is_absolute() else RAIZ / a.saida) if a.saida else None
        if a.acao == "pdf":
            return cmd_pdf(caminho, saida, a.sem_pdf)
        prog = carregar_programa(caminho)
        if a.acao == "material":
            return cmd_material(prog, saida)
        if a.acao == "montar":
            if not a.aulas:
                print("erro: montar pede --aulas N")
                return 2
            return cmd_montar(prog, a.aulas, saida)
        return cmd_conferir(prog)
    except (FileNotFoundError, KeyError, json.JSONDecodeError) as e:
        print(f"erro: {type(e).__name__}: {e}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
