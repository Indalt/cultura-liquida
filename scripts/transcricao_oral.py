"""Liga a transcrição de uma fala gravada à fonte de áudio ou vídeo (insumo 62; Fundação, l. 463 e 598).

A oralidade gravada em acervo público é porta aberta (§5.4), com o localizador `t=início,fim` em
segundos (W3C Media Fragments) e a transcrição. A ferramenta não transcreve e não chama serviço de
transcrição: a transcrição vem pronta, feita por qualquer ferramenta ou à mão, com marca de tempo.
Este script, sem IA:
  ligar   acha o trecho na transcrição pela mesma regra do `localizar_trecho.py` (normalização e limiar
          do registro de valores; D-041) e devolve o Trecho localizável: o texto, um pedaço antes e outro
          depois, o localizador `t=início,fim` e o link da mídia com a marca de tempo; quem fala, só por
          código (P-nnnn). O áudio nunca é republicado: entra o link (l. 463). A transcrição não se grava
          no repositório (texto integral fora do Git, l. 100); fica o hash do texto lido.
          Origem do texto (l. 598): `--feita-por acervo` (a transcrição publicada pelo próprio acervo, com
          --link-transcricao) é texto da fonte; `--feita-por ia` entra marcada como transcrição por IA,
          com o link da mídia no tempo no lugar do link da imagem da página; `--feita-por pessoa` (à mão)
          não está entre as origens do Trecho: o trecho sai localizável, mas como Falta "não verificável
          por máquina", com o caminho (a escuta na cota humana, D-016, ou a decisão que inclua a origem).
  falta   sem transcrição: a Falta "trecho não verificável por máquina", dita e nunca completada, com o
          caminho (transcrever com marca de tempo e rodar `ligar`).

Formatos de transcrição aceitos: WebVTT ou SRT (deixas `00:00:05.000 --> 00:00:12.500`; o falante pela
marca de voz `<v P-0001>`), e texto simples com a marca no começo da linha (`[00:01:08] P-0001: ...` ou
`00:01:08 ...`). Falante só por código: uma marca de voz ou um prefixo de falante que não seja P-nnnn
reprova a transcrição inteira.

Uso:
    python scripts/transcricao_oral.py ligar --transcricao <arquivo> --link <url da mídia> --trecho "..." \\
        --feita-por ia|pessoa|acervo [--ferramenta "..."] [--link-transcricao <url>] \\
        [--id TR-nnnn --id-fonte FO-nnnn --execucao EX-nnnn --protecao '{...}'] [--id-falta F-nnnn] [--saida x.json]
    python scripts/transcricao_oral.py falta --link <url da mídia> [--t início,fim] [--id-falta F-nnnn] [--saida x.json]
"ligar": código 0 = localizado; 2 = Falta emitida (abaixo do limiar ou transcrição à mão); 1 = reprova
(entrada inválida: sem marca de tempo, falante sem código, dado pessoal, link inválido).
"falta": código 0 = Falta emitida e válida no esquema.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _acervo import carregar_acervo, proximo_id  # noqa: E402
from _comum import RAIZ, carregar_esquema, validar_objeto  # noqa: E402
from localizar_trecho import CONTEXTO, LIMIAR, VERSAO as VERSAO_NORM, localizar, melhor_janela, normalizar, sha256  # noqa: E402
from procurar_dado_pessoal import achar  # noqa: E402

VERSAO = "transcricao-oral-0.1"
CODIGO = re.compile(r"^P-[0-9]+$")
TEMPO = r"(?:(\d{1,2}):)?(\d{1,2}):(\d{2})(?:[.,](\d{1,3}))?"
DEIXA = re.compile(rf"^\s*{TEMPO}\s*-->\s*{TEMPO}")
LINHA_TEMPO = re.compile(rf"^\s*\[?{TEMPO}\]?\s+(.*)$")
VOZ = re.compile(r"<v(?:\.[^ >]*)?\s+([^>]+)>")
PREFIXO = re.compile(r"^\s*(P-[0-9]+|[^\s:]{1,30}(?:\s[^\s:]{1,30}){0,2})\s*:\s+(.*)$")


def _seg(h, m, s, f) -> float:
    return int(h or 0) * 3600 + int(m) * 60 + int(s) + (int((f or "0").ljust(3, "0")) / 1000)


def _fmt(x: float) -> str:
    return f"{x:.3f}".rstrip("0").rstrip(".")


def ler_transcricao(texto: str) -> tuple[list[dict], list[str]]:
    """Devolve (segmentos {ini, fim, falante, texto}, erros). O fim sem deixa é o início do seguinte."""
    linhas = texto.splitlines()
    deixas = any(DEIXA.match(x) for x in linhas)  # WebVTT ou SRT; senão, texto simples com tempo na linha
    segs, erros, atual = [], [], None
    for linha in linhas:
        if not linha.strip():
            atual = None if deixas else atual
            continue
        if linha.startswith(("WEBVTT", "NOTE", "#")) or re.fullmatch(r"\s*\d+\s*", linha):
            continue
        if deixas:
            m = DEIXA.match(linha)
            if m:
                g = m.groups()
                atual = {"ini": _seg(*g[:4]), "fim": _seg(*g[4:]), "falante": None, "texto": ""}
                segs.append(atual)
                continue
        else:
            m = LINHA_TEMPO.match(linha)
            if m:
                g = m.groups()
                atual = {"ini": _seg(*g[:4]), "fim": None, "falante": None, "texto": ""}
                segs.append(atual)
                linha = g[4]
            else:
                atual = None
        if atual is None:
            erros.append("a transcrição tem linha sem marca de tempo: sem ela não há localizador t=início,fim")
            continue
        for v in VOZ.findall(linha):
            atual["falante"] = v.strip()
        linha = re.sub(r"</?[^>]+>", "", linha)
        p = PREFIXO.match(linha)
        if p and (CODIGO.match(p.group(1)) or not deixas):
            atual["falante"] = p.group(1).strip()
            linha = p.group(2)
        atual["texto"] = (atual["texto"] + " " + linha).strip()
    for i, s in enumerate(segs):
        if s["fim"] is None:
            s["fim"] = segs[i + 1]["ini"] if i + 1 < len(segs) else None
    if not segs:
        erros.append("a transcrição não tem marca de tempo: sem ela não há localizador t=início,fim")
    for s in segs:
        if s["falante"] and not CODIGO.match(s["falante"]):
            erros.append(f"falante {s['falante']!r} não é código: a pessoa aparece só por código (P-nnnn)")
    return segs, list(dict.fromkeys(erros))


def _texto_e_mapa(segs: list[dict]) -> tuple[str, list[tuple[int, int]]]:
    partes, mapa, pos = [], [], 0
    for s in segs:
        t = normalizar(s["texto"])
        mapa.append((pos, pos + len(t)))
        partes.append(t)
        pos += len(t) + 1
    return " ".join(partes), mapa


def _indice(mapa: list[tuple[int, int]], car: int) -> int:
    for i, (a, b) in enumerate(mapa):
        if car <= b:
            return i
    return len(mapa) - 1


def _falta(id_falta: str, onde: str, o_que: str, por_que: str, caminho: str) -> dict:
    return {"id": id_falta, "tipo": "trecho_nao_verificavel", "o_que_falta": o_que, "por_que": por_que,
            "onde_aparece": [onde], "criada_por": f"scripts/transcricao_oral.py ({VERSAO})",
            "data": date.today().isoformat(), "nota": f"caminho: {caminho}"}


def _id_falta(a) -> str:
    return a.id_falta or proximo_id("F", carregar_acervo(RAIZ)[0])


def cmd_ligar(a) -> int:
    erros = []
    if not a.link.startswith("http"):
        erros.append("o link da mídia não começa por http: o áudio nunca é republicado, entra o link (l. 463)")
    if a.feita_por == "acervo" and not (a.link_transcricao or "").startswith("http"):
        erros.append("transcrição do próprio acervo pede --link-transcricao (o link dela, para conferir)")
    if a.feita_por == "ia" and not a.ferramenta:
        erros.append("transcrição por IA pede --ferramenta (qual, para ficar marcada; l. 598)")
    caminho = Path(a.transcricao) if Path(a.transcricao).is_absolute() else RAIZ / a.transcricao
    segs, e = ler_transcricao(caminho.read_text(encoding="utf-8"))
    erros += e
    if erros:
        print("REPROVA: nada gerado.")
        for x in erros:
            print("    -", x)
        return 1
    texto, mapa = _texto_e_mapa(segs)
    r = localizar(texto, [], a.trecho)
    r.pop("palavras_exatas_diferentes", None)
    _, ini, fim = melhor_janela(texto, normalizar(a.trecho))
    i0, i1 = _indice(mapa, ini), _indice(mapa, max(ini, fim - 1))
    t0, t1 = segs[i0]["ini"], segs[i1]["fim"]
    t = f"t={_fmt(t0)}" + (f",{_fmt(t1)}" if t1 is not None else "")
    midia = f"{a.link.split('#')[0]}#{t}"
    falantes = sorted({s["falante"] for s in segs[i0:i1 + 1] if s["falante"]})
    r["localizador"] = f"{t} (W3C Media Fragments); {r['localizador']} da transcrição"
    if a.feita_por == "acervo":
        r["origem_texto"] = "fonte"
        quem = f"transcrição publicada pelo acervo ({a.link_transcricao})"
    elif a.feita_por == "ia":
        r["origem_texto"] = "transcrição por IA"
        r["link_imagem"] = midia
        quem = f"transcrição por IA ({a.ferramenta})"
    else:  # à mão: nenhuma origem do Trecho serve (l. 598); o registro completo não sai, só a Falta
        quem = f"transcrição feita por pessoa{f' ({a.ferramenta})' if a.ferramenta else ''}"
    r["nota"] = f"fala gravada: {midia}; {quem}; falante: {', '.join(falantes) or 'não marcado'} ({VERSAO})"
    for _, tipo, _ in achar(" ".join([r["texto_exato"], r.get("antes", ""), r.get("depois", "")])):
        print(f"REPROVA: dado pessoal ({tipo}) no trecho; nada gerado (D-021).")
        return 1
    motivo = None
    if r["estado"] != "localizado":
        motivo = f"semelhança {r['grau_semelhanca']} abaixo do limiar {LIMIAR} na transcrição ({VERSAO_NORM})"
        caminho_f = "conferir a fala na escuta, no tempo indicado (cota humana, D-016), ou trazer outra transcrição"
    elif a.feita_por == "pessoa":
        motivo = (f"transcrição feita por pessoa: a origem não está entre as do Trecho (fonte, Wayback ou transcrição "
                  f"por IA; Fundação, l. 598); o trecho foi achado na transcrição em {t}, grau {r['grau_semelhanca']}")
        caminho_f = ("conferir a fala na escuta, no tempo indicado (cota humana, D-016); ou a transcrição publicada "
                     "pelo acervo (--feita-por acervo); ou a decisão de Vicente que inclua a transcrição por pessoa "
                     "entre as origens do Trecho")
        r.update(estado="não verificável por máquina")
    saida: dict = {"trecho": r}
    if a.id and a.id_fonte and a.execucao and a.feita_por != "pessoa":
        if not a.protecao:
            raise SystemExit("o registro completo pede --protecao (l. 586)")
        reg = {"id": a.id, "fonte": a.id_fonte, **r, "protecao": json.loads(a.protecao),
               "origem_registro": {"criado_por": "scripts/transcricao_oral.py", "data": date.today().isoformat(),
                                   "execucao": a.execucao, "versao_regra": VERSAO_NORM}}
        if motivo:
            reg["falta"] = _id_falta(a)
        erros_esq = validar_objeto(reg, carregar_esquema("trecho"))
        if erros_esq:
            print("Trecho não valida:", "; ".join(erros_esq), file=sys.stderr)
            return 1
        saida = {"trecho": reg}
    if motivo:
        id_f = saida["trecho"].get("falta") or _id_falta(a)
        saida["falta"] = _falta(id_f, a.id or midia, "trecho não verificável por máquina", motivo, caminho_f)
    js = json.dumps(saida, ensure_ascii=False, indent=2)
    if a.saida:
        Path(a.saida).write_text(js + "\n", encoding="utf-8")
    print(js)
    print(f"estado: {r['estado']} · {t} · grau {r['grau_semelhanca']} · limiar {LIMIAR} · falante: "
          f"{', '.join(falantes) or 'não marcado'} · {VERSAO}")
    if motivo:
        print(f"caminho: {caminho_f}")
    return 2 if motivo else 0


def cmd_falta(a) -> int:
    if not a.link.startswith("http"):
        print("REPROVA: o link da mídia não começa por http.")
        return 1
    onde = a.link.split("#")[0] + (f"#t={a.t}" if a.t else "")
    caminho = ("transcrever o trecho com marca de tempo (qualquer ferramenta, inclusive à mão; sem serviço pago) "
               "e rodar scripts/transcricao_oral.py ligar, ou achar a transcrição publicada pelo acervo")
    f = _falta(_id_falta(a), onde, "transcrição da fala gravada",
               "a ferramenta não transcreve: sem texto, o trecho da fala não se confere por máquina "
               "(Fundação, l. 130 e 598); a fala de quem pratica fica dita como Falta, nunca completada (D-018)", caminho)
    erros = validar_objeto(f, carregar_esquema("falta"))
    js = json.dumps({"falta": f}, ensure_ascii=False, indent=2)
    if a.saida:
        Path(a.saida).write_text(js + "\n", encoding="utf-8")
    print(js)
    if erros:
        print("Falta não valida:", "; ".join(erros))
        return 1
    print(f"Falta válida no esquema; caminho: {caminho} ({VERSAO})")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    l = sub.add_parser("ligar")
    l.add_argument("--transcricao", required=True)
    l.add_argument("--link", required=True)
    l.add_argument("--trecho", required=True)
    l.add_argument("--feita-por", required=True, choices=["ia", "pessoa", "acervo"])
    l.add_argument("--ferramenta")
    l.add_argument("--link-transcricao")
    l.add_argument("--id")
    l.add_argument("--id-fonte")
    l.add_argument("--id-falta")
    l.add_argument("--execucao")
    l.add_argument("--protecao")
    l.add_argument("--saida")
    f = sub.add_parser("falta")
    f.add_argument("--link", required=True)
    f.add_argument("--t")
    f.add_argument("--id-falta")
    f.add_argument("--saida")
    a = ap.parse_args()
    return cmd_ligar(a) if a.cmd == "ligar" else cmd_falta(a)


if __name__ == "__main__":
    sys.exit(main())
