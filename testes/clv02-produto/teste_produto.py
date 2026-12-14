"""Casos da frente "produto" do CLV02 (K-118 site público, K-119 vista do grafo 4D, K-120 ilustrações),
rodados por `scripts/rodar_testes.py` (`testes/clv02-produto/casos.json`).

Cada caso gera o que precisa numa pasta temporária, fora do repositório, e confere o resultado. Nada se grava
na pasta real, nada chama IA e nada usa a rede. Os dados de exemplo estão em `raiz/` (um acervo mínimo com três
fichas, o grafo, as Evidências e uma ilustração) e a política de exemplo em `politica-exemplo.json` (a política
de verdade, `esquemas/politica-publicacao.json`, é da frente legal; aqui só se usa a cópia de exemplo).

Uso: python testes/clv02-produto/teste_produto.py <caso>
Código 0 = o caso se comportou como o critério diz; 1 = não. Os casos "erro-..." devolvem o código do script
que reprova (1), para o casos.json esperar "reprova".
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
S = RAIZ / "scripts"
PY = sys.executable
FIX = AQUI / "raiz"
POL = AQUI / "politica-exemplo.json"
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def rodar(*cmd: str) -> subprocess.CompletedProcess:
    e = {k: v for k, v in os.environ.items() if k != "CL_GRAVADOR"}
    e["PYTHONUTF8"] = "1"
    return subprocess.run([PY, *cmd], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", env=e)


def falha(msg: str) -> int:
    print(f"FALHOU: {msg}")
    return 1


def ok(msg: str) -> int:
    print(f"OK: {msg}")
    return 0


def tmp() -> Path:
    return Path(tempfile.mkdtemp(prefix="clv02-produto-"))


def gerar_site(raiz: Path = FIX, politica: Path = POL) -> tuple[subprocess.CompletedProcess, Path]:
    saida = tmp() / "site"
    r = rodar("scripts/site_publico.py", "--raiz", str(raiz), "--politica", str(politica), "--saida", str(saida))
    return r, saida


def textos(saida: Path) -> dict[str, str]:
    return {str(p.relative_to(saida)): p.read_text(encoding="utf-8", errors="ignore")
            for p in saida.rglob("*") if p.is_file() and p.suffix in (".html", ".json", ".css", ".svg", ".txt")}


def copia_fix() -> Path:
    d = tmp() / "raiz"
    shutil.copytree(FIX, d)
    return d


def ler(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def gravar(p: Path, obj) -> None:
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ---------- K-118: site público ----------

def site_gera() -> int:
    r, s = gerar_site()
    if r.returncode:
        return falha(f"o gerador saiu com {r.returncode}: {r.stdout}{r.stderr}")
    for f in ("index.html", "CL-0001.html", "estilo.css", "dados/CL-0001.json"):
        if not (s / f).exists():
            return falha(f"{f} não foi gerado")
    return ok("o site de exemplo saiu, com a ficha publicável, o índice, o estilo e os dados abertos")


def site_ficha_retida() -> int:
    r, s = gerar_site()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    if (s / "CL-0002.html").exists() or (s / "dados" / "CL-0002.json").exists():
        return falha("a ficha 'ficha montada' (fora de status_publicaveis) saiu")
    vaz = [f for f, t in textos(s).items() if "PR-0005" in t or "bebida retida" in t]
    if vaz:
        return falha(f"conteúdo da ficha retida aparece em {vaz}")
    if "CL-0002" not in r.stdout or "status" not in r.stdout:
        return falha(f"o relatório não diz por que CL-0002 ficou fora: {r.stdout}")
    return ok("a ficha cujo estado não está na política fica fora do site inteiro, e o relatório diz por quê")


def site_frase_sem_marca() -> int:
    r, s = gerar_site()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    if (s / "CL-0003.html").exists():
        return falha("a ficha com frase factual sem marca de Proposição saiu")
    if "CL-0003" not in r.stdout or "sem marcação" not in r.stdout:
        return falha(f"o relatório não diz por que CL-0003 ficou fora: {r.stdout}")
    return ok("ficha publicável pelo estado, mas com frase sem marca de Proposição, fica fora (Passo 6)")


def site_campo_proibido() -> int:
    r, s = gerar_site()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    vaz = [f for f, t in textos(s).items() if "VALOR-PROIBIDO" in t or "NOTA-INTERNA-DO-COMENTARIO" in t]
    if vaz:
        return falha(f"campo proibido ou comentário interno saiu em {vaz}")
    dados = ler(s / "dados" / "CL-0001.json")
    if '"nota"' in json.dumps(dados) or '"consentimento"' in json.dumps(dados):
        return falha("os dados abertos trazem chave proibida")
    if "PR-0003" not in (s / "CL-0001.html").read_text(encoding="utf-8"):
        return falha("a Proposição que tinha a nota proibida sumiu inteira (só o campo devia sair)")
    return ok("o campo proibido não sai nem no texto da ficha nem nos dados abertos; o resto do registro sai")


def site_licenca_aviso() -> int:
    r, s = gerar_site()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    pol = ler(POL)
    pags = sorted(s.rglob("*.html"))
    if len(pags) < 3:
        return falha(f"poucas páginas: {pags}")
    for p in pags:
        t = p.read_text(encoding="utf-8")
        for x in (pol["licenca"]["id"], pol["licenca"]["atribuicao"], pol["aviso_legal"], pol["versao"],
                  *[f["url"] for f in pol["fontes_legais"]]):
            if x not in t:
                return falha(f"{p.relative_to(s)} sem {x!r}")
    return ok(f"licença, atribuição, aviso legal, versão da política e fontes legais em todas as {len(pags)} páginas")


RE_EXTERNO = re.compile(r"""(<(script|img|iframe|link|source|audio|video|embed|object)\b[^>]*\b(src|href|data)\s*=\s*["']?(https?:)?//)"""
                        r"""|@import|url\(\s*["']?(https?:)?//""", re.I)


def sem_rede(s: Path) -> list[str]:
    erros = []
    for f, t in textos(s).items():
        if f.endswith(".html"):
            if "Content-Security-Policy" not in t:
                erros.append(f"{f}: sem a política de conteúdo que barra recurso externo")
            # <link rel="stylesheet" href="https://..."> e <a> não se confundem: só <a> pode apontar para fora
        if RE_EXTERNO.search(t):
            erros.append(f"{f}: carrega recurso de fora ({RE_EXTERNO.search(t).group(0)[:60]})")
    return erros


def site_sem_rede() -> int:
    r, s = gerar_site()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    erros = sem_rede(s)
    return falha("; ".join(erros)) if erros else ok("nenhuma página carrega recurso de fora; todas trazem a política de conteúdo")


def site_conferir() -> int:
    r, s = gerar_site()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    c = rodar("scripts/site_publico.py", "--conferir", str(s), "--politica", str(POL), "--raiz", str(FIX))
    return falha(c.stdout + c.stderr) if c.returncode else ok("o site gerado passa na conferência independente")


def erro_pagina_sem_licenca() -> int:
    r, s = gerar_site()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    p = s / "CL-0001.html"
    p.write_text(p.read_text(encoding="utf-8").replace(ler(POL)["aviso_legal"], ""), encoding="utf-8")
    c = rodar("scripts/site_publico.py", "--conferir", str(s), "--politica", str(POL), "--raiz", str(FIX))
    print(c.stdout + c.stderr)
    return c.returncode


def erro_dado_com_campo_proibido() -> int:
    r, s = gerar_site()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    p = s / "dados" / "CL-0001.json"
    d = ler(p)
    d["nota"] = "vazou"
    gravar(p, d)
    c = rodar("scripts/site_publico.py", "--conferir", str(s), "--politica", str(POL), "--raiz", str(FIX))
    print(c.stdout + c.stderr)
    return c.returncode


def erro_pagina_com_recurso_externo() -> int:
    r, s = gerar_site()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    p = s / "index.html"
    p.write_text(p.read_text(encoding="utf-8").replace("</body>", '<script src="https://exemplo.invalid/x.js"></script></body>'),
                 encoding="utf-8")
    c = rodar("scripts/site_publico.py", "--conferir", str(s), "--politica", str(POL), "--raiz", str(FIX))
    print(c.stdout + c.stderr)
    return c.returncode


def site_acervo_real() -> int:
    """O acervo de verdade, com uma cópia da política em que 'ficha montada' é publicável: só para provar que a
    ficha real se transforma em página e passa na conferência (o que é publicável de fato é da política da
    frente legal)."""
    d = tmp()
    pol = ler(POL)
    pol["status_publicaveis"] = ["ficha montada"]
    gravar(d / "pol.json", pol)
    saida = d / "site"
    r = rodar("scripts/site_publico.py", "--politica", str(d / "pol.json"), "--saida", str(saida))
    if r.returncode:
        return falha(r.stdout + r.stderr)
    if not (saida / "CL-0001.html").exists() or not (saida / "grafo-CL-0001.html").exists():
        return falha(f"a ficha real CL-0001 e a vista do grafo não saíram: {r.stdout}")
    c = rodar("scripts/site_publico.py", "--conferir", str(saida), "--politica", str(d / "pol.json"))
    if c.returncode:
        return falha(c.stdout + c.stderr)
    erros = sem_rede(saida)
    return falha("; ".join(erros)) if erros else ok("a ficha real CL-0001 vira página, com a vista do grafo, e passa na conferência")


# ---------- K-119: vista do grafo 4D ----------

def gerar_grafo(raiz: Path = FIX, clb: str = "CL-0001", *extra: str) -> tuple[subprocess.CompletedProcess, Path]:
    arq = tmp() / f"grafo-{clb}.html"
    r = rodar("scripts/vista_grafo.py", "--raiz", str(raiz), "--clb", clb, "--saida", str(arq), *extra)
    return r, arq


def grafo_gera() -> int:
    r, a = gerar_grafo()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    t = a.read_text(encoding="utf-8")
    if "<svg" not in t:
        return falha("sem o desenho SVG")
    for el in ("EL-0001", "EL-0002", "EL-0003"):
        if f'id="{el}"' not in t:
            return falha(f"o nó {el} não tem âncora")
    if "EL-0004" in t:
        return falha("nó de outra CLB entrou")
    for x in ("cortar o suco", "filtrar o suco", "décadas de 1940 e 1950", "anos 2000", "CP-0001", "F-0001"):
        if x not in t:
            return falha(f"falta {x!r} (as quatro dimensões: X, Y, Z e W)")
    return ok("a vista sai dos dados do grafo, só da CLB pedida, com as quatro dimensões")


def _bloco(t: str, ancora: str) -> str:
    """O pedaço da página que começa no elemento de id dado: a célula ou linha da tabela inteira; para um bloco
    de tensão, até o bloco seguinte ou o título seguinte."""
    m = re.search(rf'<(td|tr)[^>]*id="{re.escape(ancora)}".*?</\1>', t, re.S)
    if m:
        return m.group(0)
    i = t.find(f'id="{ancora}"')
    if i < 0:
        return ""
    fim = [j for j in (t.find('class="tensao-bloco"', i + 1), t.find("<h2", i + 1)) if j > 0]
    return t[i:min(fim)] if fim else t[i:]


def grafo_tensao() -> int:
    r, a = gerar_grafo()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    t = a.read_text(encoding="utf-8")
    b = _bloco(t, "tensao-PR-0002")
    if not b:
        return falha("a tensão da PR-0002 (a favor e divergente no mesmo lugar) não aparece")
    for x in ("não se põe água no caju", "aqui se põe um pouco de água no caju", "EV-0002", "EV-0003"):
        if x not in b:
            return falha(f"na tensão da PR-0002 falta {x!r}: os dois lados ficam juntos, cada um com sua Evidência")
    b2 = _bloco(t, "tensao-AR-0002")
    for x in ("PR-0003", "PR-0004", "o suco se filtra no pano", "a resina vai também no filtro"):
        if x not in b2:
            return falha(f"na aresta de tensão AR-0002 falta {x!r}")
    return ok("as tensões aparecem lado a lado, cada Proposição com a sua Evidência")


def grafo_nao_observada() -> int:
    r, a = gerar_grafo()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    t = a.read_text(encoding="utf-8")
    cel = {k: _bloco(t, k) for k in ("xy-IN-0001-PC-0001", "xy-IN-0001-PC-0002", "xy-IN-0002-PC-0001", "xy-IN-0002-PC-0002")}
    if not all(cel.values()):
        return falha(f"célula da matriz sem âncora: {[k for k, v in cel.items() if not v]}")
    if "não observada" in cel["xy-IN-0001-PC-0001"] or "EL-0001" not in cel["xy-IN-0001-PC-0001"]:
        return falha("a célula com Evidência conferida devia mostrar o Elemento")
    if "não observada" not in cel["xy-IN-0001-PC-0002"]:
        return falha("a célula só com Evidência não conferida devia dizer 'não observada'")
    if "não observada" not in cel["xy-IN-0002-PC-0001"]:
        return falha("a célula vazia devia dizer 'não observada'")
    if "não observada" in cel["xy-IN-0002-PC-0002"]:
        return falha("a célula IN-0002 × PC-0002 tem Evidência conferida")
    if "Falta" in cel["xy-IN-0002-PC-0001"]:
        return falha("célula sem indício não vira Falta")
    return ok("na matriz X×Y, a célula sem Evidência conferida diz 'não observada', e não vira Falta")


def grafo_clique() -> int:
    r, s = gerar_site()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    g, f = s / "grafo-CL-0001.html", s / "CL-0001.html"
    if not g.exists():
        return falha("o site não traz a vista do grafo da ficha publicada")
    tg, tf = g.read_text(encoding="utf-8"), f.read_text(encoding="utf-8")
    if 'href="grafo-CL-0001.html#EL-0001"' not in tf:
        return falha("a ficha não leva ao nó do grafo")
    if 'href="CL-0001.html#PR-0001"' not in tg:
        return falha("o nó do grafo não leva de volta à Proposição na ficha")
    if 'id="PR-0001"' not in tf:
        return falha("a ficha não tem a âncora da Proposição")
    if (s / "grafo-CL-0002.html").exists():
        return falha("a vista do grafo da ficha retida saiu")
    return ok("o clique leva da ficha ao nó do grafo e do nó de volta à Proposição da ficha")


def grafo_sem_rede() -> int:
    r, a = gerar_grafo()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    d = a.parent
    erros = sem_rede(d)
    return falha("; ".join(erros)) if erros else ok("a vista do grafo não carrega nada de fora")


def grafo_conferir() -> int:
    r, a = gerar_grafo()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    c = rodar("scripts/vista_grafo.py", "--raiz", str(FIX), "--clb", "CL-0001", "--conferir", str(a))
    return falha(c.stdout + c.stderr) if c.returncode else ok("a vista bate com os dados do grafo")


def erro_grafo_editado_a_mao() -> int:
    r, a = gerar_grafo()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    t = a.read_text(encoding="utf-8")
    a.write_text(re.sub(r'<g class="no[^"]*" id="EL-0003"[^>]*>.*?</g>', "", t, flags=re.S), encoding="utf-8")
    c = rodar("scripts/vista_grafo.py", "--raiz", str(FIX), "--clb", "CL-0001", "--conferir", str(a))
    print(c.stdout + c.stderr)
    return c.returncode


def grafo_acervo_real() -> int:
    arq = tmp() / "grafo.html"
    r = rodar("scripts/vista_grafo.py", "--clb", "CL-0001", "--saida", str(arq))
    if r.returncode:
        return falha(r.stdout + r.stderr)
    t = arq.read_text(encoding="utf-8")
    nos = ler(RAIZ / "grafo" / "nos.json")["nos"]
    faltam = [n["id"] for n in nos if n.get("clb") == "CL-0001" and f'id="{n["id"]}"' not in t]
    if faltam:
        return falha(f"nós do grafo real sem âncora: {faltam[:5]}")
    if "não observada" not in t:
        return falha("a matriz do grafo real devia ter célula 'não observada'")
    c = rodar("scripts/vista_grafo.py", "--clb", "CL-0001", "--conferir", str(arq))
    if c.returncode:
        return falha(c.stdout + c.stderr)
    return ok(f"a vista do grafo real da CL-0001 traz os {len(nos)} nós e bate com grafo/")


# ---------- K-120: ilustrações ----------

def ilustracao_valida() -> int:
    r = rodar("scripts/ilustracoes.py", "--raiz", str(FIX))
    return falha(r.stdout + r.stderr) if r.returncode else ok("a ilustração de exemplo tem origem, licença, autor por código e conferência")


def _mudar_il(mudar) -> int:
    d = copia_fix()
    mudar(d / "acervo" / "ilustracoes")
    r = rodar("scripts/ilustracoes.py", "--raiz", str(d))
    print(r.stdout + r.stderr)
    return r.returncode


def erro_ilustracao_sem_metadado() -> int:
    return _mudar_il(lambda p: (p / "IL-0002.svg").write_text("<svg xmlns='http://www.w3.org/2000/svg'/>\n", encoding="utf-8"))


def _json(p: Path, f) -> None:
    d = ler(p / "IL-0001.json")
    f(d)
    gravar(p / "IL-0001.json", d)


def erro_ilustracao_sem_origem() -> int:
    return _mudar_il(lambda p: _json(p, lambda d: d.pop("origem")))


def erro_ilustracao_autor_com_nome() -> int:
    return _mudar_il(lambda p: _json(p, lambda d: d["origem"].__setitem__("autor", "Nome Sobrenome de Exemplo")))


def erro_ilustracao_arquivo_trocado() -> int:
    return _mudar_il(lambda p: (p / "IL-0001.svg").write_text("<svg xmlns='http://www.w3.org/2000/svg'><circle r='3'/></svg>\n",
                                                             encoding="utf-8"))


def erro_ilustracao_conferida_por_quem_fez() -> int:
    return _mudar_il(lambda p: _json(p, lambda d: d["validacao"].__setitem__("conferida_por", d["origem"]["autor"])))


def erro_ilustracao_conferida_contra_outra_clb() -> int:
    return _mudar_il(lambda p: _json(p, lambda d: d["validacao"].__setitem__("conferida_contra", ["PR-0005"])))


def erro_ilustracao_ia_sem_modelo() -> int:
    return _mudar_il(lambda p: _json(p, lambda d: d["origem"].__setitem__("tipo", "IA")))


def erro_ilustracao_sem_licenca() -> int:
    return _mudar_il(lambda p: _json(p, lambda d: d["origem"].pop("licenca")))


def erro_validar_acervo_ilustracao_sem_origem() -> int:
    """O acervo de exemplo é mínimo e tem outros erros de esquema; o que se confere é que a ilustração boa não
    aparece nos erros do validador e a sem origem aparece."""
    boa = rodar("scripts/validar_acervo.py", "--raiz", str(FIX))
    if "IL-0001" in boa.stdout:
        return falha(f"a ilustração boa aparece nos erros do validador: {boa.stdout[-800:]}")
    d = copia_fix()
    _json(d / "acervo" / "ilustracoes", lambda x: x.pop("origem"))
    r = rodar("scripts/validar_acervo.py", "--raiz", str(d))
    linhas = [x for x in r.stdout.splitlines() if "IL-0001" in x]
    print("\n".join(linhas))
    if not linhas:
        return falha("o validador do acervo não aponta a ilustração sem origem")
    return r.returncode


def site_ilustracao() -> int:
    r, s = gerar_site()
    if r.returncode:
        return falha(r.stdout + r.stderr)
    t = (s / "CL-0001.html").read_text(encoding="utf-8")
    if not (s / "ilustracoes" / "IL-0001.svg").exists() or 'src="ilustracoes/IL-0001.svg"' not in t:
        return falha("a ilustração conferida não entrou na página da ficha")
    for x in ("gerada dos dados da ficha", "P-0001", "CC-BY-4.0", "conferida contra a ficha", "PR-0001"):
        if x not in t:
            return falha(f"a legenda da ilustração não diz {x!r}")
    return ok("a ilustração entra na ficha com a origem, o autor por código, a licença e a conferência ditas")


def site_ilustracao_nao_conferida_fica_fora() -> int:
    d = copia_fix()
    _json(d / "acervo" / "ilustracoes", lambda x: x["validacao"].update({"estado": "não conferida", "conferida_contra": []}))
    r, s = gerar_site(raiz=d)
    if r.returncode:
        return falha(r.stdout + r.stderr)
    if (s / "ilustracoes" / "IL-0001.svg").exists() or "IL-0001" in (s / "CL-0001.html").read_text(encoding="utf-8"):
        return falha("a ilustração não conferida contra a ficha saiu no site")
    if "IL-0001" not in r.stdout:
        return falha("o relatório não diz que a ilustração ficou fora")
    return ok("ilustração ainda não conferida contra a ficha não sai no site (Passo 8)")


CASOS = {n.replace("_", "-"): f for n, f in list(globals().items())
         if callable(f) and (n.startswith(("site_", "grafo_", "ilustracao_", "erro_")))}


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] not in CASOS:
        print("casos:", ", ".join(sorted(CASOS)))
        return 2
    return CASOS[sys.argv[1]]()


if __name__ == "__main__":
    sys.exit(main())
