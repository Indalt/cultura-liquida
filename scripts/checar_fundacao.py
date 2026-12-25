"""Verificação mecânica da Fundação (olhar "mecanico" da habilidade verificar-fundacao).

Confere, por busca exata:
  1. marcadores de status ([VIGENTE], [PROPOSTA], [PENDENTE], [ABERTO], [ADIADO]);
  2. os textos exigidos da versão (cabeçalho, anexos, legenda das P-refs);
  3. cada decisão da lista da versão;
  4. cada entidade da seção 6;
  5. opcional (--essencias): para cada decisão, a linha que a registra contém os termos-chave da
     essência confirmada; e não contém transcrição literal da fala original (--falas).
     --essencias pode vir mais de uma vez.
O que cada versão tem de conter (textos exigidos, decisões, entidades, lugares e vieses) fica em
esquemas/conferencia-fundacao.json.

Versão 0.3 (cabeçalho "Versão 0.3" nas primeiras linhas; v0.1 e v0.2 seguem conferidas como antes):
  - "Versão 0.3" no lugar de "Versão 0.2", e a lista de decisões da 0.3;
  - em "## 2.", os doze fundamentos (subseção "### " com "fundamentos", itens 1 a 12), o quadro lógico
    da voz própria nos cinco lugares e a página fixa dos vieses estruturais;
  - nenhuma palavra de método fora dos Anexos A e B (o texto fala a língua do domínio);
  - opcional (--mapa M.json): cada item {"v","secao","ancora"} tem o trecho dentro da seção que ele muda;
  - opcional (--referencias R.json): cada referência está no Anexo C com o seu nível, e a não conferida
    ("usar_como_apoio": false) não aparece fora do Anexo C;
  - opcional (--coerencia C.json): para cada ponto em que o texto conta como o sistema está, o arquivo do
    sistema está mesmo assim ("sistema"), o texto o diz ("texto_diz") e não diz o contrário
    ("texto_nao_diz", expressões regulares). Presença de termo não prova coerência: esta parte compara os dois lados.

Saída: relatório JSON no formato de esquemas/achado-verificacao.schema.json (stdout ou --saida).
Código 0 = nenhum achado; 1 = há achados (o que é esperado na v0.1).

Uso:
    python scripts/checar_fundacao.py [arquivo] [--essencias E.json ...] [--falas F.json] [--saida R.json]
                                      [--so-essencias] [--commit <commit>] [--mapa M.json] [--referencias R.json]
                                      [--coerencia C.json]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import unicodedata
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_json  # noqa: E402

# o que cada versão do texto tem de conter fica em dados, não no código
CONTEUDO = carregar_json(RAIZ / "esquemas" / "conferencia-fundacao.json")
MARCADORES = CONTEUDO["marcadores"]


def _decisoes(v: str) -> list[str]:
    d = CONTEUDO["versoes"][v]["decisoes"]
    return [f"{d['prefixo']}{n:03d}" for n in range(d["de"], d["ate"] + 1)]


EXIGIDOS, DECISOES = CONTEUDO["versoes"]["0.2"]["exigidos"], _decisoes("0.2")
EXIGIDOS_03, DECISOES_03 = CONTEUDO["versoes"]["0.3"]["exigidos"], _decisoes("0.3")
LUGARES = CONTEUDO["lugares_do_quadro_logico"]
VIESES = CONTEUDO["vieses_estruturais"]
# palavras de método que não entram no texto da Fundação (a língua é a do domínio)
# Os nomes vão com um caractere entre colchetes para que este arquivo não contenha as próprias palavras que barra.
METODO = [r"cyn[e]fin", r"mead[o]ws", r"ash[b]y", r"\bkle[i]n\b", r"good[h]art", r"snow[d]en", r"teoria dos sis[t]emas",
          r"teoria-sis[t]emas", r"alavancagem"]
ENTIDADES_6 = CONTEUDO["entidades_da_secao_6"]


def sem_acento(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def secao(linhas: list[str], inicio: str, fim_prefixo: str = "## ") -> tuple[int, list[str]]:
    ini = next((i for i, l in enumerate(linhas) if l.startswith(inicio)), None)
    if ini is None:
        return 0, []
    fim = next((i for i in range(ini + 1, len(linhas)) if linhas[i].startswith(fim_prefixo)), len(linhas))
    return ini, linhas[ini:fim]


def achado(n: int, tipo: str, descricao: str, comando: str, linha=None, trecho=None) -> dict:
    a = {"id": f"M-{n:03d}", "tipo": tipo, "descricao": descricao,
         "confirmacao": {"metodo": "script", "comando": comando}, "estado": "confirmado"}
    if linha is not None:
        a["linha"] = linha
    if trecho is not None:
        a["trecho"] = trecho[:300]
    return a


def ler(caminho: Path, commit: str | None = None) -> str:
    if commit:  # versão gravada no Git, para testes estáveis
        rel = caminho.resolve().relative_to(RAIZ).as_posix()
        r = subprocess.run(["git", "show", f"{commit}:{rel}"], cwd=RAIZ, capture_output=True)
        if r.returncode != 0:
            raise SystemExit(f"git show {commit}:{rel} falhou")
        return r.stdout.decode("utf-8")
    return caminho.read_text(encoding="utf-8")


def versao_do_texto(linhas: list[str]) -> str:
    """'0.3' quando o cabeçalho (primeiras 10 linhas) diz "Versão 0.3"; senão '0.2' (o modo de antes)."""
    return "0.3" if any("Versão 0.3" in l for l in linhas[:10]) else "0.2"


def checar(caminho: Path, essencias=None, falas: Path | None = None,
           so_essencias: bool = False, commit: str | None = None,
           mapa: Path | None = None, referencias: Path | None = None,
           coerencia: Path | None = None) -> dict:
    texto = ler(caminho, commit).replace("\r\n", "\n")
    linhas = texto.split("\n")
    versao = versao_do_texto(linhas)
    if isinstance(essencias, (str, Path)):
        essencias = [Path(essencias)]
    achados: list[dict] = []
    presentes: dict[str, int] = {}
    cmd = f"python scripts/checar_fundacao.py {caminho.name}"

    def primeira(s: str, base: list[str] = linhas, desloc: int = 0):
        return next((i + 1 + desloc for i, l in enumerate(base) if s in l), None)

    if not so_essencias:
        _checar_estrutura(linhas, achados, presentes, cmd, primeira, versao)
        if versao == "0.3":
            _checar_v03(linhas, achados, presentes, cmd)
    for e in (essencias or []):
        _checar_essencias(texto, linhas, achados, cmd, primeira, Path(e), None)
    _checar_essencias(texto, linhas, achados, cmd, primeira, None, falas)
    if mapa:
        _checar_mapa(linhas, achados, cmd, mapa)
    if referencias:
        _checar_referencias(linhas, achados, cmd, referencias)
    if coerencia:
        _checar_coerencia(linhas, achados, cmd, coerencia)
    return {
        "arquivo": caminho.name,
        "data": date.today().isoformat(),
        "verificador": "scripts/checar_fundacao.py",
        "olhar": "mecanico",
        "achados": achados,
        "resumo": {"achados": len(achados), "versao": versao, "presentes": presentes},
    }


def _checar_estrutura(linhas, achados, presentes, cmd, primeira, versao: str = "0.2") -> None:
    exigidos, decisoes = (EXIGIDOS_03, DECISOES_03) if versao == "0.3" else (EXIGIDOS, DECISOES)
    for m in MARCADORES:
        ln = primeira(m)
        if ln:
            presentes[m] = ln
        else:
            achados.append(achado(len(achados) + 1, "ausencia", f"marcador {m} ausente", cmd))
    for chave, s in exigidos.items():
        ln = primeira(s)
        if ln:
            presentes[s] = ln
        else:
            achados.append(achado(len(achados) + 1, "ausencia", f"'{s}' ausente ({chave})", cmd))
    for d in decisoes:
        ln = primeira(d)
        if ln:
            presentes[d] = ln
        else:
            achados.append(achado(len(achados) + 1, "ausencia", f"decisão {d} ausente", cmd))

    ini6, sec6 = secao(linhas, "## 6.")
    if not sec6:
        achados.append(achado(len(achados) + 1, "ausencia", "seção '## 6.' não encontrada", cmd))
    for ent in ENTIDADES_6:
        rx = re.compile(r"(?<!\w)" + re.escape(ent) + r"(?!\w)")
        ln = next((ini6 + i + 1 for i, l in enumerate(sec6) if rx.search(l)), None)
        if ln:
            presentes[f"secao 6:{ent}"] = ln
        else:
            achados.append(achado(len(achados) + 1, "ausencia", f"entidade '{ent}' ausente da seção 6", cmd))


def _sub(linhas: list[str], prefixo: str, contem: str = "") -> tuple[int, list[str]]:
    """A subseção que começa numa linha com o prefixo (e o texto, sem caixa) e vai até o próximo título de
    nível igual ou maior."""
    nivel = len(prefixo) - len(prefixo.lstrip("#"))
    ini = next((i for i, l in enumerate(linhas) if l.startswith(prefixo) and sem_acento(contem) in sem_acento(l)), None)
    if ini is None:
        return 0, []
    def fecha(l: str) -> bool:
        m = re.match(r"^(#+) ", l)
        return bool(m) and len(m.group(1)) <= nivel
    fim = next((i for i in range(ini + 1, len(linhas)) if fecha(linhas[i])), len(linhas))
    return ini, linhas[ini:fim]


def _fora_dos_anexos_verbatim(linhas: list[str]) -> list[tuple[int, str]]:
    ini = next((i for i, l in enumerate(linhas) if l.startswith("## Anexo A")), None)
    fim = next((i for i, l in enumerate(linhas) if l.startswith("## Anexo C")), None)
    return [(i + 1, l) for i, l in enumerate(linhas) if ini is None or fim is None or not (ini <= i < fim)]


def _checar_v03(linhas, achados, presentes, cmd) -> None:
    ini2, sec2 = secao(linhas, "## 2.")
    if not sec2:
        achados.append(achado(len(achados) + 1, "ausencia", "seção '## 2.' não encontrada", cmd))
    # os doze fundamentos
    i_f, sf = _sub(sec2, "### ", "fundamentos")
    if not sf:
        achados.append(achado(len(achados) + 1, "ausencia", "subseção dos fundamentos ausente da seção 2", cmd))
    numeros = {int(m.group(1)) for l in sf for m in [re.match(r"^(\d+)\.\s", l)] if m}
    for n in range(1, 13):
        if sf and n not in numeros:
            achados.append(achado(len(achados) + 1, "ausencia", f"fundamento {n} ausente da subseção dos fundamentos", cmd))
    if sf:
        presentes["secao 2:fundamentos"] = ini2 + i_f + 1
    # o quadro lógico da voz própria nos cinco lugares
    i_q, sq = _sub(sec2, "### ", "quadro lógico")
    alvo = sem_acento(" ".join(sq))
    if not sq:
        achados.append(achado(len(achados) + 1, "ausencia", "subseção do quadro lógico ausente da seção 2", cmd))
    for lugar in LUGARES:
        if sq and sem_acento(lugar) not in alvo:
            achados.append(achado(len(achados) + 1, "ausencia", f"quadro lógico sem o lugar '{lugar}'", cmd,
                                  ini2 + i_q + 1, sq[0]))
    if sq:
        presentes["secao 2:quadro lógico"] = ini2 + i_q + 1
    # a página fixa dos vieses estruturais
    i_v, sv = _sub(sec2, "### ", "vieses estruturais")
    if not sv:
        achados.append(achado(len(achados) + 1, "ausencia", "subseção dos vieses estruturais ausente da seção 2", cmd))
    alvo = sem_acento(" ".join(sv))
    for v in VIESES:
        if sv and f"**{sem_acento(v)}" not in alvo:
            achados.append(achado(len(achados) + 1, "ausencia", f"viés '{v}' ausente da página dos vieses estruturais", cmd,
                                  ini2 + i_v + 1, sv[0]))
    if sv:
        presentes["secao 2:vieses estruturais"] = ini2 + i_v + 1
    # a língua do domínio: nenhuma palavra de método fora dos Anexos A e B (que são verbatim)
    for n, l in _fora_dos_anexos_verbatim(linhas):
        for rx in METODO:
            m = re.search(rx, sem_acento(l))
            if m:
                achados.append(achado(len(achados) + 1, "outro", f"linguagem de método no texto ({m.group(0)})",
                                      cmd, n, l))


def _checar_mapa(linhas, achados, cmd, mapa: Path) -> None:
    """Cada item da lista da próxima versão tem o trecho que o aplica, dentro da seção que ele muda."""
    for it in carregar_json(mapa)["itens"]:
        ini, sec = _sub(linhas, it["secao"])
        ln = next((ini + i + 1 for i, l in enumerate(sec) if it["ancora"] in l), None)
        if ln:
            continue
        fora = next((i + 1 for i, l in enumerate(linhas) if it["ancora"] in l), None)
        onde = f"está na linha {fora}, fora de '{it['secao']}'" if fora else "não está no texto"
        if not sec:
            onde = f"a seção '{it['secao']}' não existe"
        achados.append(achado(len(achados) + 1, "ausencia", f"{it['v']}: o trecho '{it['ancora'][:80]}' {onde}",
                              cmd + f" --mapa {mapa.as_posix()}", fora))


def _checar_referencias(linhas, achados, cmd, refs: Path) -> None:
    """Cada referência no Anexo C com o nível; a não conferida não sustenta nada fora do Anexo C."""
    ini_c = next((i for i, l in enumerate(linhas) if l.startswith("## Anexo C")), None)
    fim_c = next((i for i in range((ini_c or 0) + 1, len(linhas)) if linhas[i].startswith("## ")), len(linhas))
    anexo_c = linhas[ini_c:fim_c] if ini_c is not None else []
    c = cmd + f" --referencias {refs.as_posix()}"
    for r in carregar_json(refs)["referencias"]:
        if not any(r["rotulo"] in l and sem_acento(r["nivel"]) in sem_acento(l) for l in anexo_c):
            achados.append(achado(len(achados) + 1, "fato_sem_nivel",
                                  f"{r['rotulo']}: não está no Anexo C com o nível '{r['nivel']}'", c, ini_c + 1 if ini_c is not None else None, r["rotulo"]))
        if not r.get("usar_como_apoio", True):
            for i, l in enumerate(linhas):
                if r["rotulo"] in l and (ini_c is None or not (ini_c <= i < fim_c)):
                    achados.append(achado(len(achados) + 1, "fato_sem_nivel",
                                          f"{r['rotulo']}: referência não conferida usada fora do Anexo C", c, i + 1, l))


def _sistema_difere(s: dict) -> str | None:
    """O que no arquivo do sistema não está como o ponto diz; None quando está."""
    caminho = RAIZ / s["arquivo"]
    if not caminho.is_file():
        return f"{s['arquivo']} não existe"
    if "campo" in s:
        v = carregar_json(caminho)
        for parte in s["campo"].split("/"):
            if not isinstance(v, dict) or parte not in v:
                return f"{s['arquivo']}: sem o campo {s['campo']}"
            v = v[parte]
        if "valor" in s and v != s["valor"]:
            return f"{s['arquivo']}: {s['campo']} é {str(v)[:60]!r}, e não {s['valor']!r}"
        conteudo = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    else:
        conteudo = caminho.read_text(encoding="utf-8")
    if "contem" in s and s["contem"] not in conteudo:
        return f"{s['arquivo']}: não diz {s['contem']!r}"
    if "nao_contem" in s and s["nao_contem"] in conteudo:
        return f"{s['arquivo']}: ainda diz {s['nao_contem']!r}"
    return None


def _checar_coerencia(linhas, achados, cmd, coerencia: Path) -> None:
    """Cada ponto que o texto conta sobre o sistema bate com o sistema, nos dois sentidos."""
    c = cmd + f" --coerencia {coerencia.as_posix()}"
    texto = _fora_dos_anexos_verbatim(linhas)
    for p in carregar_json(coerencia)["pontos"]:
        diz = next(((n, l) for n, l in texto if p["texto_diz"] in l), None)
        if not diz:
            achados.append(achado(len(achados) + 1, "ausencia",
                                  f"{p['ponto']}: o texto não diz {p['texto_diz']!r}", c))
        for rx in p.get("texto_nao_diz", []):
            for n, l in texto:
                m = re.search(rx, l)
                if m:
                    achados.append(achado(len(achados) + 1, "contradicao",
                                          f"{p['ponto']}: o texto diz {m.group(0)[:80]!r}, e o sistema não está assim", c, n, l))
        for s in p["sistema"]:
            difere = _sistema_difere(s)
            if difere:
                n, l = diz or (1, linhas[0])
                achados.append(achado(len(achados) + 1, "contradicao",
                                      f"{p['ponto']}: o sistema não está como o texto diz ({difere})", c, n, l))


def _checar_essencias(texto, linhas, achados, cmd, primeira, essencias, falas) -> None:
    if essencias:
        for e in carregar_json(essencias)["essencias"]:
            # a linha que define a decisão: item de lista ou linha de tabela que começa pelo ID;
            # se não houver, a primeira menção
            rx_def = re.compile(r"^\s*(?:[-*]\s+|\|\s*)?\**" + re.escape(e["id"]) + r"\b")
            ln = next((i + 1 for i, l in enumerate(linhas) if rx_def.match(l)), None) or primeira(e["id"])
            if not ln:
                continue  # a ausência é registrada pela checagem de estrutura
            # a linha da decisão e as continuações (até a próxima linha vazia ou a próxima decisão)
            bloco = [linhas[ln - 1]]
            for l in linhas[ln:]:
                if not l.strip() or re.match(r"^\s*[-*|]?\s*\**D-\d{3}", l):
                    break
                bloco.append(l)
            alvo = sem_acento(" ".join(bloco))
            faltam = [t for t in e["termos_chave"] if sem_acento(t) not in alvo]
            if faltam:
                achados.append(achado(len(achados) + 1, "divergencia_de_essencia",
                                      f"{e['id']}: faltam termos da essência confirmada: {', '.join(faltam)}",
                                      cmd + f" --essencias {essencias.as_posix()}", ln, linhas[ln - 1]))
    if falas:
        def norm(s: str) -> str:
            s = re.sub(r"[\"'“”‘’*_`]", "", sem_acento(s))
            return re.sub(r"\s+", " ", s).strip()
        corpo = norm(texto)
        for f in carregar_json(falas)["falas"]:
            for frase in f["frases"]:
                if len(frase.split()) >= 6 and norm(frase) in corpo:
                    ln = next((i + 1 for i, l in enumerate(linhas) if norm(frase)[:40] in norm(l)), None)
                    achados.append(achado(len(achados) + 1, "transcricao_no_lugar_da_essencia",
                                          f"{f['id']}: transcrição literal da fala original, em vez da essência",
                                          cmd + f" --falas {falas.as_posix()}", ln, frase))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivo", nargs="?", default=str(RAIZ / "00_Fundacao_Cultura_Liquida.md"))
    ap.add_argument("--essencias", type=Path, action="append",
                    help="arquivo de essências; pode vir mais de uma vez")
    ap.add_argument("--falas", type=Path)
    ap.add_argument("--saida", type=Path)
    ap.add_argument("--so-essencias", action="store_true",
                    help="só as checagens de essência e transcrição (para trechos)")
    ap.add_argument("--commit", help="ler o arquivo como está neste commit (git show), em vez da cópia de trabalho")
    ap.add_argument("--mapa", type=Path, help="itens da próxima versão com o trecho que os aplica (v0.3)")
    ap.add_argument("--referencias", type=Path, help="referências conferidas e o nível de cada uma (v0.3)")
    ap.add_argument("--coerencia", type=Path, help="pontos em que o texto e o sistema têm de dizer o mesmo (v0.3)")
    a = ap.parse_args()
    rel = checar(Path(a.arquivo), a.essencias, a.falas, a.so_essencias, a.commit, a.mapa, a.referencias, a.coerencia)
    js = json.dumps(rel, ensure_ascii=False, indent=2)
    if a.saida:
        a.saida.write_text(js + "\n", encoding="utf-8")
        print(f"{len(rel['achados'])} achado(s); relatório em {a.saida}")
    else:
        print(js)
    return 1 if rel["achados"] else 0


if __name__ == "__main__":
    sys.exit(main())
