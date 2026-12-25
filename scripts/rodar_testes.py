"""Roda os casos de teste de todas as habilidades (.claude/skills/*/exemplos/casos.json e, da rodada B, casos-rodada-b.json)
e dos contratos (esquemas/exemplos/casos.json) e dos scripts do núcleo (testes/nucleo/casos.json) da coleta (testes/coleta/casos.json) do bloco 7 (testes/extracao/casos.json) e das menções incidentais (testes/mencoes/casos.json) e dos scripts do harness 0.2.0 (testes/rodada-b/casos.json) e das rotinas sem IA (testes/rotinas/casos.json) e da manutenção da casa (testes/manutencao/casos.json).

Formato de casos.json:
    {"habilidade": "...", "rodada": "A"|"B", "casos": [
       {"nome": "...", "espera": "passa"|"reprova"|"pendente",
        "esquema": "conferencia", "entrada": "caminho/relativo/a/raiz.json"}          # validação por esquema
       ou
        "comando": ["scripts/x.py", "arg", ...], "saida_contem": "texto opcional"}   # script: código 0 = passa
       "criterio": "o que o caso demonstra"}]}

Um caso dá OK quando o resultado é o esperado (inclusive "reprova" esperado).

Com --mudados, roda só os casos ligados aos arquivos que vão no commit: os da pasta de teste mudada, os que rodam o script
mudado (direto, por importação ou por chamada), os que leem o esquema ou o arquivo mudado, os que rodam sobre o projeto
de verdade e os que dividem com um desses a pasta de saída ou o rótulo do lote. Se algum arquivo de código mudado não é alcançado por nenhum caso, não dá para saber quais são os seus, e a
suíte inteira roda. A suíte inteira roda sempre no GitHub, a cada envio.

Uso:
    python scripts/rodar_testes.py [--rodada A] [--relatorio testes/relatorio-rodada-A.md]
    python scripts/rodar_testes.py --mudados [--listar]    # o que o gancho de pre-commit roda; --listar só mostra a escolha
Código 0 = todos OK (pendentes não contam como falha); 1 = algum resultado inesperado.
"""
from __future__ import annotations

import argparse
import ast
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_esquema, carregar_json  # noqa: E402
from procurar_dado_pessoal import achar  # noqa: E402
from validar import validar_arquivo  # noqa: E402
from trava_testes import PASTAS_DE_TESTE, arquivos_de_casos, conferir as conferir_trava  # noqa: E402

CODIGO = ("scripts/", "esquemas/", "testes/", ".claude/", ".githooks/", ".github/")  # o que a suíte prova
CONTROLE = ("testes/trava-testes.json", "testes/confirmacoes-testes.jsonl", "testes/falhas-conhecidas.txt")  # a trava os confere
DEIXADO = re.compile(r"\.saida-testes/[^/]+|TESTE-[\w-]+")  # o que um caso deixa para outro: a pasta de saída da suíte e o rótulo do lote


def mudados_no_commit(raiz: Path) -> list[str]:
    """Os arquivos que vão no commit, com o nome antigo do que mudou de lugar."""
    r = subprocess.run(["git", "-c", "core.quotePath=false", "diff", "--cached", "--name-only", "--no-renames"], cwd=raiz,
                       capture_output=True, text=True, encoding="utf-8", check=True)
    return r.stdout.splitlines()


class Ligacoes:
    """O que cada caso alcança: o script que ele roda, os scripts que esse importa ou chama e os arquivos que eles nomeiam."""

    def __init__(self, raiz: Path):
        self.raiz = raiz
        self.modulos = {p.stem: f"scripts/{p.name}" for p in (raiz / "scripts").glob("*.py")}
        self._lidos: dict[str, tuple[set[str], set[str], bool]] = {}
        self._alcance: dict[str, tuple[set[str], set[str], bool]] = {}

    def _ler(self, rel: str) -> tuple[set[str], set[str], bool]:
        """(scripts que ele importa ou chama, textos que ele traz no código, se ele lê esquema)."""
        if rel not in self._lidos:
            arvore = ast.parse((self.raiz / rel).read_text(encoding="utf-8-sig"))
            docs = {id(n.body[0].value) for n in ast.walk(arvore)
                    if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and ast.get_docstring(n, clean=False) is not None}
            nomes, textos, esquema = set(), set(), False
            for n in ast.walk(arvore):
                if isinstance(n, ast.Import):
                    nomes |= {x.name for x in n.names}
                elif isinstance(n, ast.ImportFrom) and n.module:
                    nomes.add(n.module)
                    esquema |= any(x.name == "carregar_esquema" for x in n.names)
                elif isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docs:
                    textos.add(n.value)
            nomes |= {m for t in textos for m in re.findall(r"(\w+)\.py\b", t)}
            self._lidos[rel] = {self.modulos[n] for n in nomes if n in self.modulos}, textos, esquema
        return self._lidos[rel]

    def alcance(self, rel: str) -> tuple[set[str], set[str], bool]:
        if rel not in self._alcance:
            vistos, textos, esquema, fila = {rel}, set(), False, [rel]
            while fila:
                deps, t, e = self._ler(fila.pop())
                textos |= t
                esquema |= e
                fila += deps - vistos
                vistos |= deps
            self._alcance[rel] = vistos, textos, esquema
        return self._alcance[rel]

    def liga(self, caso: dict, pasta: str, mudado: str) -> bool:
        """O caso depende do arquivo mudado? `pasta` é a do casos.json; na dúvida entre ligar e não ligar, liga."""
        if mudado.startswith(pasta + "/"):
            return True  # a pasta de teste do próprio caso (o caso, a entrada ou a pasta de partida)
        if "esquema" in caso:
            return mudado.startswith("esquemas/") or mudado in ("scripts/_comum.py", "scripts/validar.py") or caso.get("entrada") == mudado
        cmd = [str(x).replace("\\", "/") for x in caso.get("comando") or []]
        if not cmd or not cmd[0].endswith(".py") or not (self.raiz / cmd[0]).exists():
            return True
        args = [x.split("=", 1)[-1].rstrip("/") for x in cmd[1:]]
        if any(mudado == x or mudado.startswith(x + "/") for x in args if x not in ("", ".")):
            return True
        if cmd[0].startswith("scripts/") and not any(x.startswith(PASTAS_DE_TESTE) for x in args):
            return True  # roda sobre o projeto de verdade: qualquer arquivo dele pode contar
        scripts, textos, esquema = self.alcance(cmd[0])
        nome = mudado.rsplit("/", 1)[-1]
        if mudado in scripts or any(nome in t for t in textos):
            return True
        return esquema and mudado.startswith("esquemas/") and mudado.endswith(".json")


def casos_ligados(raiz: Path, mudados: list[str]) -> tuple[set[tuple[str, int]] | None, str]:
    """({(casos.json, posição)}, o que se escolheu) dos casos ligados aos arquivos mudados; None = a suíte inteira, com o
    motivo: um arquivo de código que nenhum caso alcança não diz quais são os seus."""
    mudados = [m for m in mudados if m.startswith(CODIGO) and m not in CONTROLE]
    if not mudados:
        return set(), "nenhum arquivo de código, esquema, teste ou harness mudou"
    lig, escolhidos, alcancados, total = Ligacoes(raiz), set(), set(), 0
    for arq in arquivos_de_casos(raiz):
        rel, casos, daqui = arq.relative_to(raiz).as_posix(), carregar_json(arq)["casos"], set()
        total += len(casos)
        for k, c in enumerate(casos):
            do_projeto = (c.get("comando") or [""])[0].startswith("scripts/") and not any(
                str(x).startswith(PASTAS_DE_TESTE) for x in c["comando"][1:])
            for m in mudados:
                if lig.liga(c, rel.rsplit("/", 1)[0], m):
                    daqui.add(k)
                    if not do_projeto or m in lig.alcance(c["comando"][0])[0]:
                        alcancados.add(m)  # quem varre o projeto todo não prova que o arquivo tem caso
        deixa = [{d for x in c.get("comando") or [] for d in DEIXADO.findall(str(x).replace("\\", "/"))} for c in casos]
        while novos := {k for k, d in enumerate(deixa) if k not in daqui and any(d & deixa[j] for j in daqui)}:
            daqui |= novos  # quem deixa e quem usa correm juntos, na ordem do arquivo
        escolhidos |= {(rel, k) for k in daqui}
    if soltos := [m for m in mudados if m not in alcancados]:
        return None, f"a suíte inteira ({total} casos): nenhum caso diz que alcança {', '.join(soltos[:3])}"
    return escolhidos, f"{len(escolhidos)} de {total} casos, ligados a {len(mudados)} arquivo(s) mudado(s)"


def rodar_caso(c: dict) -> tuple[str, str]:
    """Devolve (obtido, detalhe): obtido em {passa, reprova, pendente, erro}."""
    if c["espera"] == "pendente":
        return "pendente", c.get("criterio", "")
    try:
        if "esquema" in c:
            erros = validar_arquivo(RAIZ / c["entrada"], carregar_esquema(c["esquema"]))
            return ("passa" if not erros else "reprova"), "; ".join(erros[:3])
        cmd = [sys.executable, *[str(RAIZ / x) if i == 0 else x for i, x in enumerate(c["comando"])]]
        # os casos rodam com o gravador da conversa: a faixa de IDs da rotina (CL_GRAVADOR) vem do workflow
        # e mudaria os números esperados; o caso que testa a rotina a liga no próprio comando
        env = {k: v for k, v in os.environ.items() if k != "CL_GRAVADOR"}
        r = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", env=env)
        saida = (r.stdout + r.stderr).strip()
        obtido = "passa" if r.returncode == 0 else "reprova"
        if c.get("saida_contem") and c["saida_contem"] not in saida:
            return "erro", f"saída não contém {c['saida_contem']!r}: {saida[:200]}"
        return obtido, saida.splitlines()[-1][:200] if saida else ""
    except Exception as e:  # caso mal escrito
        return "erro", f"{type(e).__name__}: {e}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rodada")
    ap.add_argument("--relatorio", type=Path)
    ap.add_argument("--mudados", action="store_true", help="só os casos ligados aos arquivos que vão no commit")
    ap.add_argument("--listar", action="store_true", help="com --mudados: mostra os casos escolhidos, sem rodar")
    a = ap.parse_args()
    escolhidos = None
    if a.mudados:
        escolhidos, dito = casos_ligados(RAIZ, mudados_no_commit(RAIZ))
        print(f"casos do commit: {dito}")
        if a.listar:
            print("\n".join(f"{arq}::{carregar_json(RAIZ / arq)['casos'][k]['nome']}" for arq, k in sorted(escolhidos or [])))
            return 0
    linhas_rel = []
    cont = {"ok": 0, "falha": 0, "pendente": 0}
    arquivos = arquivos_de_casos(RAIZ)  # a mesma lista que a trava dos testes guarda
    # trava dos testes: caso mudado ou tirado sem confirmação reprova a suíte inteira
    trava = conferir_trava(RAIZ)
    for prob in trava:
        print(f"TRAVA                        {prob}")
    for arq in [x for x in arquivos if x.exists()]:
        spec = carregar_json(arq)
        if a.rodada and spec.get("rodada") != a.rodada:
            continue
        rel = arq.relative_to(RAIZ).as_posix()
        casos = [c for k, c in enumerate(spec["casos"]) if escolhidos is None or (rel, k) in escolhidos]
        if not casos:
            continue
        linhas_rel.append(f"\n### {spec['habilidade']} (rodada {spec.get('rodada', '?')})\n")
        linhas_rel.append("| Caso | Esperado | Obtido | Resultado | Detalhe |")
        linhas_rel.append("|---|---|---|---|---|")
        for c in casos:
            obtido, det = rodar_caso(c)
            if obtido == "pendente":
                res = "PENDENTE"
                cont["pendente"] += 1
            elif obtido == c["espera"]:
                res = "OK" + (" (reprovou como esperado)" if obtido == "reprova" else "")
                cont["ok"] += 1
            else:
                res = "FALHA"
                cont["falha"] += 1
            det = det.replace("|", "/").replace("\n", " ")
            for _, _, s in achar(det):  # o relatório vai para o Git: nunca repetir dado pessoal, nem fictício
                det = det.replace(s, "[dado pessoal omitido]")
            linhas_rel.append(f"| {c['nome']} | {c['espera']} | {obtido} | {res} | {det} |")
            print(f"{res:<28} {spec['habilidade']}: {c['nome']}" + (f" — {det}" if res == "FALHA" else ""))
    total = f"OK: {cont['ok']} · FALHA: {cont['falha']} · PENDENTE: {cont['pendente']}"
    print(total)
    if a.relatorio:
        cab = [
            f"# Relatório de testes{' da rodada ' + a.rodada if a.rodada else ''}",
            "",
            f"Gerado por `scripts/rodar_testes.py` em {datetime.now().astimezone().isoformat(timespec='seconds')}.",
            f"Validador: `jsonschema` se instalado (.venv), senão o validador mínimo de `scripts/_comum.py`. Python: {sys.version.split()[0]}.",
            "",
            f"**Totais:** {total}.",
            "",
            "\"OK (reprovou como esperado)\" = o caso com erro foi recusado pelo validador, como deve ser.",
        ] + (["", "**Trava dos testes:** " + "; ".join(trava)] if trava else [])
        a.relatorio.parent.mkdir(parents=True, exist_ok=True)
        a.relatorio.write_text("\n".join(cab + linhas_rel) + "\n", encoding="utf-8")
        print(f"relatório: {a.relatorio}")
    if trava:
        print(f"TRAVA: {len(trava)} problema(s) na trava dos testes: verificar e confirmar antes de admitir a mudança")
    return 1 if cont["falha"] or trava else 0


if __name__ == "__main__":
    sys.exit(main())
