"""Política de publicação do Cultura Líquida (regra publicacao-0.1, frente legal).

O que pode sair no site público, sob qual licença e com qual aviso: o contrato está em
esquemas/politica-publicacao.json (versao, status_publicaveis, campos_proibidos, licenca, aviso_legal,
fontes_legais). As decisões e as leis lidas estão em trilhas/clv02/decisoes/legal.md; a conferência de cada norma
na fonte oficial, em legal/conferencia-normas-legal.json. Sem IA; não abre rede; não muda nada.

Subcomandos (código 0 = em ordem ou publicável; 1 = reprova, com o motivo):
  conferir     [--politica P] [--conferencia C]   o contrato: as seis chaves, status do eixo 5, licença SPDX,
                                                  aviso curto, campos de dado pessoal, normas conferidas
  registro     <arquivo.json> [...] [--raiz R]    um registro do acervo (ou exportado) pode sair no site?
                                                  os campos proibidos nunca saem (o site os omite; a saída
                                                  diz quais); proteção (sensível, criança, restrição
                                                  comunitária, retirada); dado pessoal no texto; Falta jurídica
                                                  não liberada que o marca; trecho: citação curta de Fonte com
                                                  autor e origem (Lei 9.610, art. 46, III)
  clb          <CL-nnnn> [--raiz R] [--listar]    a ficha está num status publicável? diz quantos registros
                                                  da CLB ficam retidos (e quais, com --listar)
  autoria      [--raiz R]                         Fontes sem o nome do autor
  acervo       [--raiz R]                         Trechos além da citação curta
  contribuicao <arquivo.json> [...]               registro de consentimento de quem contribui (fase 2)
  privacidade  <aviso.md>                         o aviso de privacidade traz o que a LGPD, art. 9º, pede
  decisoes     <decisoes.md>                      cada precedente é cópia literal do arquivo citado e cada
                                                  fonte legal tem conferência

Uso como módulo (frente produto): projetar(registro, politica) -> (o registro sem os campos proibidos,
caminhos omitidos) é o que o site mostra; pode_publicar(registro: dict, raiz) -> list[str] (lista vazia = sai);
estado_publicavel(clb: dict) -> bool; carregar_politica.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import ESQUEMAS, RAIZ, carregar_json  # noqa: E402
from procurar_dado_pessoal import achar  # noqa: E402

VERSAO = "publicacao-0.1"
POLITICA = ESQUEMAS / "politica-publicacao.json"
CONFERENCIA = RAIZ / "legal" / "conferencia-normas-legal.json"
CHAVES = ["versao", "status_publicaveis", "campos_proibidos", "licenca", "aviso_legal", "fontes_legais"]
# campos que a política tem de proibir sempre (dado pessoal direto; LGPD, art. 5º, I)
NUCLEO_PROIBIDO = {"nome_pessoa", "email", "telefone", "cpf", "endereco", "perfil", "pessoa", "antes", "depois"}
# identificadores SPDX das licenças Creative Commons 4.0 e CC0
SPDX_ACEITOS = {"CC-BY-4.0", "CC-BY-SA-4.0", "CC-BY-NC-4.0", "CC-BY-NC-SA-4.0", "CC-BY-ND-4.0",
                "CC-BY-NC-ND-4.0", "CC0-1.0"}
AVISO_MAX = 800
SEM_RESTRICAO = {"", "nenhuma conhecida", "nenhuma"}
SEM_RETIRADA = {"", "nenhum"}
ID = re.compile(r"\b([A-Z]{1,2})-(\d{4,})\b(?!\.md)")
FAIXA = re.compile(r"\b([A-Z]{1,2})-(\d{4,})(?:\.json)?\s+a\s+(?:[a-z/]+/)?\1-(\d{4,})\b")
PASTAS = {"FO": "fontes", "TR": "trechos", "EV": "evidencias", "PR": "proposicoes", "CL": "clb", "P": "pessoas"}


def _abs(p: Path | str) -> Path:
    p = Path(p)
    return p if p.is_absolute() else RAIZ / p


def carregar_politica(caminho: Path | str = POLITICA) -> dict:
    return carregar_json(_abs(caminho))


def citacao_max() -> int:
    v = carregar_json(ESQUEMAS / "valores-provisorios.json")["valores"]["citacao_curta"]["valor"]
    return int(v["max_caracteres_trecho"])


def eixo5() -> list[str]:
    v = carregar_json(ESQUEMAS / "valores-provisorios.json")["valores"]["eixo5_estado_editorial"]
    return v["valor"]["esquema"]["enum"]


# ---------------------------------------------------------------- conferir
def conferir_politica(pol: dict, conf: dict) -> list[str]:
    erros = []
    if list(pol.keys()) != CHAVES and set(pol.keys()) != set(CHAVES):
        a_mais = sorted(set(pol) - set(CHAVES))
        falta = sorted(set(CHAVES) - set(pol))
        return [f"chave a mais {a_mais} ou faltando {falta}: o contrato tem exatamente {CHAVES}"]
    if not isinstance(pol["versao"], str) or not pol["versao"]:
        erros.append("versao vazia")
    st = pol["status_publicaveis"]
    validos = eixo5()
    if not st or any(s not in validos for s in st):
        erros.append(f"status_publicaveis fora do eixo 5 ({validos}): {st}")
    if "candidata" in st:
        erros.append("candidata não se publica")
    cp = set(pol["campos_proibidos"])
    if NUCLEO_PROIBIDO - cp:
        erros.append(f"campos_proibidos sem {sorted(NUCLEO_PROIBIDO - cp)} (dado pessoal; LGPD, art. 5º, I)")
    lic = pol["licenca"]
    if not isinstance(lic, dict) or set(lic) != {"id", "atribuicao"}:
        erros.append("licenca tem de ser {id, atribuicao}")
    else:
        if lic["id"] not in SPDX_ACEITOS:
            erros.append(f"licença {lic['id']!r} sem identificador SPDX aceito ({sorted(SPDX_ACEITOS)})")
        if "terceiros" not in lic.get("atribuicao", ""):
            erros.append("a atribuição tem de dizer que os trechos de terceiros seguem a regra da fonte")
    av = pol["aviso_legal"]
    if not isinstance(av, str) or not av.strip() or len(av) > AVISO_MAX:
        erros.append(f"aviso_legal vazio ou longo ({len(av) if isinstance(av, str) else '?'} > {AVISO_MAX} caracteres)")
    else:
        for n, tipo, s in achar(av):
            erros.append(f"aviso_legal com dado pessoal ({tipo}: {s})")
    itens = {(i["lei"], i["artigo"]): i for i in conf.get("itens", [])}
    if not pol["fontes_legais"]:
        erros.append("fontes_legais vazia")
    for f in pol["fontes_legais"]:
        if set(f) != {"lei", "artigo", "url"}:
            erros.append(f"fonte legal com chaves {sorted(f)}: tem de ser lei, artigo, url")
            continue
        i = itens.get((f["lei"], f["artigo"]))
        if not i:
            erros.append(f"fonte legal sem conferência: {f['lei']}, {f['artigo']}")
        elif i.get("url") != f["url"] or i.get("resultado") != "lido" or not i.get("fragmentos"):
            erros.append(f"fonte legal com conferência que não bate (url, resultado 'lido' e fragmentos): {f['lei']}, {f['artigo']}")
    return erros


# ---------------------------------------------------------------- registro
def _chaves(d, caminho="") -> list[tuple[str, str]]:
    out = []
    if isinstance(d, dict):
        for k, v in d.items():
            out.append((k, f"{caminho}{k}"))
            out += _chaves(v, f"{caminho}{k}.")
    elif isinstance(d, list):
        for i, v in enumerate(d):
            out += _chaves(v, f"{caminho}{i}.")
    return out


def _textos(d) -> list[str]:
    if isinstance(d, str):
        return [d]
    if isinstance(d, dict):
        return [t for v in d.values() for t in _textos(v)]
    if isinstance(d, list):
        return [t for v in d for t in _textos(v)]
    return []


def ids_marcados(onde: list[str]) -> set[str]:
    """IDs que o campo onde_aparece de uma Falta marca, com as faixas 'X-0001 a X-0015' abertas (o que está entre
    parênteses é contexto e não conta)."""
    ids = set()
    for linha in onde:
        linha = re.sub(r"\([^()]*\)", " ", linha)  # o que vem entre parênteses é contexto, não o marcado
        for m in FAIXA.finditer(linha):
            pre, a, b = m.group(1), int(m.group(2)), int(m.group(3))
            larg = len(m.group(2))
            ids |= {f"{pre}-{n:0{larg}d}" for n in range(a, b + 1)}
        ids |= {f"{m.group(1)}-{m.group(2)}" for m in ID.finditer(linha)}
    return ids


def faltas_que_barram(raiz: Path) -> dict[str, list[str]]:
    """ID do registro -> Faltas jurídicas não liberadas que o marcam (vale para publicar ou agora)."""
    barra: dict[str, list[str]] = {}
    pasta = raiz / "acervo" / "faltas"
    for arq in sorted(pasta.glob("*.json")) if pasta.exists() else []:
        f = carregar_json(arq)
        if f.get("tipo") != "impedimento_juridico" or f.get("retirado"):
            continue
        if (f.get("caminho_de_liberacao") or {}).get("estado") == "liberado":
            continue
        for i in ids_marcados(f.get("onde_aparece", [])):
            barra.setdefault(i, []).append(f.get("id", arq.stem))
    return barra


def _ler(raiz: Path, rid: str) -> dict | None:
    pre = rid.split("-")[0]
    p = raiz / "acervo" / PASTAS.get(pre, "") / f"{rid}.json"
    return carregar_json(p) if pre in PASTAS and p.exists() else None


def projetar(reg, pol: dict, caminho: str = ""):
    """O registro como o site o mostra: sem os campos proibidos, em qualquer nível. Devolve (projeção, omitidos)."""
    proib, omit = set(pol["campos_proibidos"]), []
    if isinstance(reg, dict):
        out = {}
        for k, v in reg.items():
            if k in proib:
                omit.append(f"{caminho}{k}")
                continue
            out[k], o = projetar(v, pol, f"{caminho}{k}.")
            omit += o
        return out, omit
    if isinstance(reg, list):
        out = []
        for v in reg:
            x, o = projetar(v, pol, caminho)
            out.append(x)
            omit += o
        return out, sorted(set(omit))
    return reg, omit


def pode_publicar(reg: dict, raiz: Path = RAIZ, pol: dict | None = None, _barra=None, _vistos=None) -> list[str]:
    """Motivos pelos quais o registro não sai no site (lista vazia = sai, sem os campos proibidos)."""
    pol = pol or carregar_politica()
    barra = faltas_que_barram(raiz) if _barra is None else _barra
    vistos = set() if _vistos is None else _vistos
    rid = str(reg.get("id") or reg.get("codigo") or "?")
    if rid in vistos:
        return []
    vistos.add(rid)
    m = []
    if rid.startswith("P-"):
        return [f"{rid}: registro de pessoa não se publica (só o papel; LGPD, art. 6º, III)"]
    if reg.get("retirado"):
        m.append(f"{rid}: retirado")
    proj, _ = projetar(reg, pol)
    pr = reg.get("protecao") or {}
    if pr.get("dado_sensivel") is True:
        m.append(f"{rid}: dado sensível (LGPD, art. 11)")
    if pr.get("crianca_ou_adolescente") is True:
        m.append(f"{rid}: criança ou adolescente")
    if str(pr.get("restricao_comunitaria", "")).strip().lower() not in SEM_RESTRICAO:
        m.append(f"{rid}: restrição comunitária ({pr['restricao_comunitaria']}; Convenção de 2003, art. 13, d, ii)")
    if str(pr.get("pedido_de_retirada", "")).strip().lower() not in SEM_RETIRADA:
        m.append(f"{rid}: pedido de retirada ({pr['pedido_de_retirada']}; LGPD, art. 18)")
    for t in _textos(proj):
        for n, tipo, s in achar(t):
            m.append(f"{rid}: {tipo} no texto ({s})")
    for f in barra.get(rid, []):
        m.append(f"{rid}: marcado pela Falta {f}, não liberada")
    # Trecho: citação curta de Fonte com autor e origem (Lei 9.610, art. 46, III)
    if rid.startswith("TR-") or "texto_exato" in reg:
        if len(reg.get("texto_exato", "")) > citacao_max():
            m.append(f"{rid}: além da citação curta ({len(reg.get('texto_exato', ''))} > {citacao_max()} caracteres; valor citacao_curta)")
        fo = _ler(raiz, str(reg.get("fonte", "")))
        if fo is None:
            m.append(f"{rid}: Fonte {reg.get('fonte')!r} não encontrada (sem origem, art. 46, III)")
        else:
            ref = fo.get("referencia")
            if not (isinstance(ref, dict) and ref.get("autores")):
                m.append(f"{rid}: a Fonte {fo.get('id')} não tem o nome do autor (Lei 9.610, art. 46, III)")
            m += pode_publicar(fo, raiz, pol, barra, vistos)
    # Evidência: leva a regra do trecho que cita
    if rid.startswith("EV-") and reg.get("trecho"):
        tr = _ler(raiz, str(reg["trecho"]))
        if tr is None:
            m.append(f"{rid}: Trecho {reg['trecho']!r} não encontrado")
        else:
            m += pode_publicar(tr, raiz, pol, barra, vistos)
    return m


def retidos(indice: dict, raiz: Path, pol: dict) -> set[str]:
    """Os IDs de Proposição, Evidência e Trecho que a política não deixa sair."""
    barra = faltas_que_barram(raiz)
    return {i for i, r in indice.items() if i.split("-")[0] in ("PR", "EV", "TR") and pode_publicar(r, raiz, pol, barra)}


def estado_publicavel(clb: dict, pol: dict | None = None) -> bool:
    pol = pol or carregar_politica()
    return clb.get("estado") in pol["status_publicaveis"] and not clb.get("retirado")


# ---------------------------------------------------------------- contribuição
CONTRIB_OBRIG = ["id", "titular", "data", "forma", "clausula_destacada", "finalidades", "forma_atribuicao",
                 "licenca_contribuicao", "aviso_privacidade", "revogavel", "dado_sensivel",
                 "crianca_ou_adolescente", "conhecimento_tradicional", "referencia_termo_local"]
GENERICA = re.compile(r"\b(qualquer|quaisquer|todos? os usos|todas as finalidades|outras finalidades|"
                      r"fins diversos|o que o projeto quiser)\b", re.I)
P_CODIGO = re.compile(r"^P-\d{4,}$")


def conferir_contribuicao(c: dict, pol: dict) -> list[str]:
    e = [f"falta o campo {k!r}" for k in CONTRIB_OBRIG if k not in c]
    if e:
        return e
    proib = set(pol["campos_proibidos"]) - {"titular", "consentimento", "referencia_termo"}
    e += [f"campo de dado pessoal {onde!r} no Git (o termo e a tabela ficam fora)"
          for k, onde in _chaves(c) if k in proib]
    e += [f"dado pessoal no texto ({tipo}: {s})" for t in _textos(c) for n, tipo, s in achar(t)]
    if not P_CODIGO.match(str(c["titular"])):
        e.append("o titular entra só pelo código opaco P-nnnn")
    if c["forma"] not in ("escrito", "outro meio que demonstre a manifestação de vontade"):
        e.append("forma do consentimento: por escrito ou outro meio que demonstre a vontade (LGPD, art. 8º, caput)")
    if c["forma"] == "escrito" and c["clausula_destacada"] is not True:
        e.append("consentimento por escrito sem cláusula destacada (LGPD, art. 8º, § 1º)")
    fins = c["finalidades"]
    if not isinstance(fins, list) or not fins or any(not str(f).strip() or GENERICA.search(str(f)) for f in fins):
        e.append("finalidade genérica ou vazia: o consentimento se refere a finalidades determinadas (LGPD, art. 8º, § 4º)")
    if c["revogavel"] is not True:
        e.append("o consentimento é revogável a qualquer momento (LGPD, art. 8º, § 5º; art. 18, IX)")
    if c["forma_atribuicao"] not in ("nome", "pseudônimo", "anônimo", "coletivo"):
        e.append("forma de atribuição: nome, pseudônimo, anônimo ou coletivo")
    if c["licenca_contribuicao"] not in SPDX_ACEITOS:
        e.append("a contribuição entra por licença com identificador SPDX (Lei 9.610, art. 29), não por cessão (arts. 49 e 50)")
    if c["dado_sensivel"] is True and c.get("consentimento_sensivel_destacado") is not True:
        e.append("dado sensível sem consentimento específico e destacado (LGPD, art. 11, I)")
    if c["crianca_ou_adolescente"] is True:
        e.append("criança ou adolescente: o projeto não recebe (nunca imagem, voz nem nome)")
    ct = c["conhecimento_tradicional"]
    if ct not in ("nenhum", "origem não identificável", "origem identificável"):
        e.append("conhecimento_tradicional: nenhum, origem não identificável ou origem identificável")
    if ct == "origem identificável" and not str(c.get("consentimento_comunidade", "")).strip():
        e.append("conhecimento tradicional de origem identificável sem o consentimento da comunidade "
                 "(Lei 13.123, art. 9º, caput e § 1º): quem contribui não consente pela comunidade")
    return e


# ---------------------------------------------------------------- aviso de privacidade (LGPD, art. 9º)
PRIVACIDADE = [("finalidade", "I, finalidade específica"), ("forma e duração", "II, forma e duração"),
               ("controlador", "III, identificação do controlador"), ("contato", "IV, contato do controlador"),
               ("uso compartilhado", "V, uso compartilhado"), ("responsabilidades", "VI, responsabilidades"),
               ("direitos", "VII, direitos do titular (art. 18)")]


def conferir_privacidade(texto: str) -> list[str]:
    titulos = [l.lstrip("#").strip().lower() for l in texto.splitlines() if l.startswith("#")]
    e = [f"falta a seção '{p}' (LGPD, art. 9º, {inc})" for p, inc in PRIVACIDADE
         if not any(t.startswith(p) or p in t for t in titulos)]
    if "art. 18" not in texto:
        e.append("os direitos do titular sem menção explícita ao art. 18 (LGPD, art. 9º, VII)")
    return e


# ---------------------------------------------------------------- decisões
PRECEDENTE = re.compile(r"`([^`]+)`\s+—\s+\"(.+?)\"(?=;\s+`|\s*$|;\s*$)")
URL = re.compile(r"https?://[^\s);,]+")


def conferir_decisoes(texto: str, conf: dict) -> list[str]:
    urls_conf = {i["url"] for i in conf.get("itens", [])}
    e, blocos = [], 0
    for bloco in re.split(r"(?m)^### ", texto)[1:]:
        blocos += 1
        titulo = bloco.splitlines()[0][:60]
        prec = [l for l in bloco.splitlines() if l.startswith("- Precedente documental:")]
        fl = [l for l in bloco.splitlines() if l.startswith("- Fonte legal:")]
        if not prec:
            e.append(f"{titulo}: sem 'Precedente documental'")
        if not fl:
            e.append(f"{titulo}: sem 'Fonte legal'")
        for l in prec:
            pares = PRECEDENTE.findall(l)
            if not pares:
                e.append(f"{titulo}: precedente sem `arquivo` — \"trecho\"")
            for arq, trecho in pares:
                p = _abs(arq)
                if not p.is_file():
                    e.append(f"{titulo}: o arquivo {arq} não existe")
                elif trecho not in p.read_text(encoding="utf-8"):
                    e.append(f"{titulo}: o trecho não está em {arq}: \"{trecho[:60]}\"")
        for l in fl:
            urls = URL.findall(l)
            if not urls:
                e.append(f"{titulo}: fonte legal sem URL")
            e += [f"{titulo}: a URL {u} não tem conferência em legal/conferencia-normas-legal.json"
                  for u in urls if u not in urls_conf]
    if not blocos:
        e.append("nenhum bloco de decisão (### ...)")
    return e


# ---------------------------------------------------------------- linha de comando
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("acao", choices=["conferir", "registro", "clb", "autoria", "acervo", "contribuicao",
                                     "privacidade", "decisoes"])
    ap.add_argument("alvos", nargs="*")
    ap.add_argument("--politica", default=str(POLITICA))
    ap.add_argument("--conferencia", default=str(CONFERENCIA))
    ap.add_argument("--raiz", default=str(RAIZ))
    ap.add_argument("--listar", action="store_true")
    a = ap.parse_args()
    pol = carregar_politica(a.politica)
    raiz = _abs(a.raiz)
    erros: list[str] = []

    if a.acao == "conferir":
        erros = conferir_politica(pol, carregar_json(_abs(a.conferencia)))
        ok = f"política {pol.get('versao')}: em ordem ({len(pol.get('fontes_legais', []))} fontes legais conferidas)"
    elif a.acao == "registro":
        barra = faltas_que_barram(raiz)
        for alvo in a.alvos:
            reg = carregar_json(_abs(alvo))
            m = pode_publicar(reg, raiz, pol, barra)
            erros += m
            if not m:
                omit = projetar(reg, pol)[1]
                print(f"{Path(alvo).name}: publicável" + (f" (o site omite: {', '.join(omit)})" if omit else ""))
        ok = f"{len(a.alvos)} registro(s) publicável(is) ({VERSAO})"
    elif a.acao == "clb":
        for cid in a.alvos:
            clb = _ler(raiz, cid)
            if clb is None:
                erros.append(f"{cid}: não encontrada")
                continue
            barra = faltas_que_barram(raiz)
            retidos, total = [], 0
            for arq in sorted((raiz / "acervo" / "proposicoes").glob("*.json")):
                pr = carregar_json(arq)
                if pr.get("clb") != cid:
                    continue
                for rid in [pr.get("id")] + list(pr.get("evidencias", [])):
                    reg = pr if rid == pr.get("id") else _ler(raiz, rid)
                    if reg is None:
                        continue
                    total += 1
                    mm = pode_publicar(reg, raiz, pol, barra)
                    if mm:
                        retidos.append((rid, mm[0]))
            pode = estado_publicavel(clb, pol)
            if not pode:
                erros.append(f"{cid}: estado {clb.get('estado')!r} não publicável (publicáveis: {pol['status_publicaveis']})")
            print(f"{cid}: estado {clb.get('estado')!r}, {'publicável' if pode else 'ainda não publicável'}; "
                  f"{len(retidos)} de {total} Proposições e Evidências ficam retidas pela política (o site as omite)")
            if a.listar:
                for rid, motivo in retidos:
                    print(f"  retido {rid}: {motivo}")
        ok = f"{len(a.alvos)} ficha(s) publicável(is) ({VERSAO})"
    elif a.acao == "autoria":
        sem = []
        for arq in sorted((raiz / "acervo" / "fontes").glob("*.json")):
            fo = carregar_json(arq)
            if not fo.get("retirado") and not (fo.get("referencia") or {}).get("autores"):
                sem.append(fo.get("id", arq.stem))
        erros = [f"{i}: sem o nome do autor (Lei 9.610, art. 46, III)" for i in sem]
        ok = "todas as Fontes com o nome do autor"
    elif a.acao == "acervo":
        mx = citacao_max()
        for arq in sorted((raiz / "acervo" / "trechos").glob("*.json")):
            tr = carregar_json(arq)
            n = len(tr.get("texto_exato", ""))
            if n > mx:
                erros.append(f"{tr.get('id', arq.stem)}: {n} caracteres, além da citação curta ({mx}; valor citacao_curta)")
        ok = f"todos os Trechos dentro da citação curta (até {mx} caracteres)"
    elif a.acao == "contribuicao":
        for alvo in a.alvos:
            erros += [f"{Path(alvo).name}: {x}" for x in conferir_contribuicao(carregar_json(_abs(alvo)), pol)]
        ok = f"{len(a.alvos)} contribuição(ões): em ordem"
    elif a.acao == "privacidade":
        for alvo in a.alvos:
            erros += [f"{Path(alvo).name}: {x}" for x in conferir_privacidade(_abs(alvo).read_text(encoding="utf-8"))]
        ok = "aviso de privacidade: em ordem (LGPD, art. 9º)"
    else:
        conf = carregar_json(_abs(a.conferencia))
        for alvo in a.alvos:
            erros += [f"{Path(alvo).name}: {x}" for x in conferir_decisoes(_abs(alvo).read_text(encoding="utf-8"), conf)]
        ok = "decisões: em ordem (precedentes literais e fontes legais conferidas)"

    for x in erros:
        print(f"REPROVA: {x}")
    print(ok if not erros else f"{len(erros)} problema(s) ({VERSAO})")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
