"""Funções comuns aos scripts do núcleo: leitura do acervo, índice por ID,
esquema de cada prefixo e o próximo ID da faixa do gravador.

Layout (esquemas/valores-provisorios.json, valor "layout"; ambientes/adaptadores.json é configuração
dos adaptadores): ambientes/<id>.json,
ambientes/consultas/, ambientes/recortes/, entrada/, acervo/<tipo>/. As pastas nascem
no passo em que entram: pasta ausente não é erro.
"""
from __future__ import annotations

import os
import re
import unicodedata
from pathlib import Path

from _comum import RAIZ, carregar_json, carregar_valores

# prefixo do ID → nome do esquema em esquemas/
ESQUEMA_POR_PREFIXO = {
    "AM": "ambiente", "CO": "consulta", "RC": "recorte", "EN": "entrada", "FO": "fonte",
    "TR": "trecho", "EV": "evidencia", "PR": "proposicao", "CL": "clb", "EL": "elemento",
    "IN": "insumo-x", "PC": "processo", "CP": "compreensao-local", "TF": "transformacao",
    "AR": "aresta", "TE": "termo", "LU": "lugar", "F": "falta", "P": "pessoa",
    "IL": "ilustracao",  # a ilustração técnica (frente produto)
}
PASTAS_ACERVO = ["ambientes", "entrada", "acervo"]
RE_ID = re.compile(r"^([A-Z]{1,2})-([0-9]{4,})$")


def prefixo(id_: str) -> str | None:
    m = RE_ID.match(id_ or "")
    return m.group(1) if m else None


def id_do_registro(obj) -> str | None:
    """O ID de um registro: 'id' em todos, 'codigo' na Pessoa."""
    if not isinstance(obj, dict):
        return None
    return obj.get("id") or obj.get("codigo")


def arquivos_acervo(raiz: Path = RAIZ) -> list[Path]:
    """Os JSON do acervo, fora os arquivos de configuração do layout (tradução, rotinas, limites do Gemini)."""
    saida = []
    for nome in PASTAS_ACERVO:
        pasta = raiz / nome
        if pasta.exists():
            saida += sorted(p for p in pasta.rglob("*.json")
                            if p.name not in ("traducao-consultas.json", "rotinas.json", "adaptadores.json",
                                                       "limites-gemini.json"))
    return saida


def onde_esta_no_layout(arq: Path, raiz: Path, pastas: tuple[str, ...]) -> bool:
    """O arquivo está numa das pastas de topo dadas (ex.: ("entrada", "acervo"))?"""
    return arq.relative_to(raiz).parts[0] in pastas


def carregar_acervo(raiz: Path = RAIZ) -> tuple[dict[str, dict], dict[str, list[Path]], list[str]]:
    """Devolve (índice id → registro, id → arquivos onde aparece, erros de leitura)."""
    indice: dict[str, dict] = {}
    onde: dict[str, list[Path]] = {}
    erros: list[str] = []
    for arq in arquivos_acervo(raiz):
        try:
            obj = carregar_json(arq)
        except Exception as e:
            erros.append(f"{arq.relative_to(raiz)}: JSON ilegível ({e})")
            continue
        id_ = id_do_registro(obj)
        if not id_:
            erros.append(f"{arq.relative_to(raiz)}: registro sem id")
            continue
        onde.setdefault(id_, []).append(arq)
        indice.setdefault(id_, obj)
    return indice, onde, erros


def faixas() -> dict[str, list[int]]:
    return carregar_valores()["valores"]["numeracao_id"]["valor"]["faixas"]


def gravador_atual() -> str:
    """O gravador desta execução: "conversa" (padrão) ou o da variável CL_GRAVADOR (as rotinas do
    workflow gravam com CL_GRAVADOR=rotina, para nunca colidir com a conversa)."""
    return os.environ.get("CL_GRAVADOR") or "conversa"


def proximo_id(prefixo_: str, ids_existentes, gravador: str | None = None) -> str:
    """O maior número da faixa do gravador + 1 (valor numeracao_id)."""
    gravador = gravador or gravador_atual()
    ini, fim = faixas()[gravador]
    nums = [int(m.group(2)) for i in ids_existentes
            if (m := RE_ID.match(i)) and m.group(1) == prefixo_ and ini <= int(m.group(2)) <= fim]
    n = max(nums) + 1 if nums else ini
    if n > fim:
        raise ValueError(f"faixa {gravador} de {prefixo_} esgotada")
    return f"{prefixo_}-{n:04d}"


def textos(obj, caminho: str = ""):
    """Percorre todas as cadeias de um registro: (caminho, texto)."""
    if isinstance(obj, str):
        yield caminho, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from textos(v, f"{caminho}/{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from textos(v, f"{caminho}/{i}")


REGRA_LINHAGEM = "linhagem-0.1"
DIZ_ORIGEM = "de onde a fonte diz que tira a informação"  # o que a leitura anota na nota da Fonte


def chave_documento(p: dict) -> str:
    """A obra citada, para saber se duas Fontes falam da mesma: a chave dada, ou a referência normalizada."""
    t = unicodedata.normalize("NFD", p.get("chave") or p["documento"])
    return "-".join(re.findall(r"[a-z0-9]+", "".join(c for c in t if unicodedata.category(c) != "Mn").lower()))


def documentos_de_fora(fonte: dict) -> list[str]:
    """Os documentos fora do acervo de que a Fonte tira a informação, só com prova certa ("~" não é prefixo de registro)."""
    return ["~" + chave_documento(p) for p in (fonte.get("linhagem") or {}).get("provas", [])
            if not p.get("fonte") and not p.get("duvidosa")]


def montar_linhagem(dito, antes: dict | None = None) -> tuple[list[str], dict]:
    """(deriva_de, linhagem) pelo que a leitura disse, somado ao que a Fonte já tinha (fonte lida em mais de um lote).
    `dito`: lista de obras {obra, trecho, localizador, fonte?, chave?, como?, duvidosa?, por_que?}, texto solto ou vazio."""
    antes = antes or {}
    lin = dict(antes.get("linhagem") or {})
    provas = list(lin.get("provas", []))
    for o in dito if isinstance(dito, list) else []:
        p = {"documento": o["obra"], **{k: o[k] for k in ("chave", "fonte", "trecho", "localizador") if o.get(k)},
             "como": o.get("como") or "a fonte diz"}
        if o.get("duvidosa"):
            p.update(duvidosa=True, por_que=o.get("por_que") or "a leitura não disse o porquê")
        if p not in provas:
            provas.append(p)
    if isinstance(dito, str) and dito.strip():
        lin["diz"] = "; ".join(dict.fromkeys([*filter(None, [lin.get("diz")]), dito.strip()]))
    if provas:
        lin["provas"] = provas
    certas = [p for p in provas if not p.get("duvidosa")]
    if certas:
        lin["estado"] = "deriva"
    elif provas or lin.get("diz"):
        lin["estado"] = "por conferir"
    lin.setdefault("estado", "não dita")
    lin["versao_regra"] = REGRA_LINHAGEM
    deriva = list(dict.fromkeys([*antes.get("deriva_de", []), *(p["fonte"] for p in certas if p.get("fonte"))]))
    return deriva, lin


def problemas_linhagem(fonte: dict) -> list[str]:
    lin = fonte.get("linhagem")
    if not lin:
        return ["linhagem em branco, e a nota diz de onde a fonte tira a informação"] if DIZ_ORIGEM in fonte.get("nota", "") else []
    certas = [p for p in lin.get("provas", []) if not p.get("duvidosa")]
    erros = []
    if {p["fonte"] for p in certas if p.get("fonte")} != set(fonte.get("deriva_de", [])):
        erros.append("deriva_de não bate com as provas certas da linhagem")
    if bool(certas) != (lin.get("estado") == "deriva"):
        erros.append(f"linhagem {lin.get('estado')!r} não bate com as provas: 'deriva' pede prova certa, e só ela")
    return erros
