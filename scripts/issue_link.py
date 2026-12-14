"""Porta sem terminal para o link trazido por Vicente (insumo 61; §5.4, canal da fase 1, l. 449; D-035).

Traduz uma Issue do GitHub, aberta pelo formulário `.github/ISSUE_TEMPLATE/link-trazido.yml`, na mesma
chamada do `scripts/entrada_link.py`: o link entra pelo fluxo da caixa de entrada (uma Entrada por item,
com canal, data, origem e localizador), sem cartão nem conversa a cada link. O workflow
`.github/workflows/entrada-link.yml` roda este script e junta o resultado ao main pelo portão da camada 1,
como as rotinas (D-048).

Só entra a Issue que (1) tem o rótulo `entrada-link`, (2) foi aberta pelo dono do repositório
(author_association OWNER, e quem disparou o evento é o dono) e (3) traz a marca de que o link aponta uma
fonte já publicada (D-042), e não o relato de um saber (que tem os deveres do degrau 2 e espera a fase 2).
O documento (arquivo) não entra por aqui: anexo de Issue é público, e o documento fica fora do Git
(l. 100); ele segue pelo `entrada_link.py --arquivo` na máquina.

O corpo da Issue é dado, nunca ordem: o texto não vai ao shell; vai como argumento a um subprocesso.

Uso:
    python scripts/issue_link.py --evento <evento.json> [--executar] [--simular] [--raiz <pasta>]
    python scripts/issue_link.py --formulario .github/ISSUE_TEMPLATE/link-trazido.yml   # rótulos em dia
Sem --executar, só mostra a chamada. Código 0 = a chamada foi montada (e, com --executar, o
entrada_link.py passou); 1 = reprova (nada gravado).
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ  # noqa: E402
from procurar_dado_pessoal import achar  # noqa: E402

VERSAO = "issue-link-0.1"
ROTULO = "entrada-link"
SEM_RESPOSTA = {"", "_no response_", "_sem resposta_"}
# os rótulos dos campos do formulário (.github/ISSUE_TEMPLATE/link-trazido.yml), em minúsculas
CAMPOS = {"link": "url", "localizador": "localizador", "ambiente": "ambiente", "nota": "nota",
          "confirmação": "confirmacao"}


def ler_corpo(corpo: str) -> dict:
    """O corpo que o GitHub gera de um formulário: '### Rótulo' seguido do valor."""
    campos, atual = {}, None
    for linha in (corpo or "").replace("\r\n", "\n").split("\n"):
        m = re.match(r"^###\s+(.+?)\s*$", linha)
        if m:
            atual = CAMPOS.get(m.group(1).strip().lower())
            if atual:
                campos[atual] = []
            continue
        if atual:
            campos[atual].append(linha)
    saida = {}
    for k, linhas in campos.items():
        v = "\n".join(linhas).strip()
        saida[k] = "" if v.lower() in SEM_RESPOSTA else v
    return saida


def montar(evento: dict) -> tuple[list[str], list[str]]:
    """Devolve (argumentos do entrada_link.py, erros)."""
    erros = []
    issue = evento.get("issue") or {}
    rotulos = {(r.get("name") or "") for r in issue.get("labels") or []}
    if ROTULO not in rotulos:
        erros.append(f"Issue sem o rótulo {ROTULO}: não é uma entrada de link")
    dono = ((evento.get("repository") or {}).get("owner") or {}).get("login")
    remetente = (evento.get("sender") or {}).get("login")
    if issue.get("author_association") != "OWNER" or not dono or remetente != dono:
        erros.append("só o dono do repositório abre esta porta (fase 1 só com Vicente; D-026)")
    campos = ler_corpo(issue.get("body") or "")
    if not re.search(r"-\s*\[[xX]\]", campos.get("confirmacao", "")):
        erros.append("falta a marca de link público: a porta só aponta fonte já publicada (D-042), "
                     "não recebe relato de saber")
    url = campos.get("url", "").strip()
    if not url:
        erros.append("sem link")
    elif not url.startswith("http"):
        erros.append("o link não começa por http")
    elif re.search(r"\s", url):
        erros.append("o link tem espaço: um link por Issue")
    if not campos.get("localizador", "").strip():
        erros.append("sem localizador (l. 449: registro com localizador)")
    amb = campos.get("ambiente", "").strip()
    if amb and not re.fullmatch(r"AM-[0-9]{4,}", amb):
        erros.append(f"ambiente {amb!r} fora do padrão AM-nnnn")
    for k in ("localizador", "nota"):
        for _, tipo, _ in achar(campos.get(k, "")):
            erros.append(f"dado pessoal ({tipo}) no campo {k}: nada entra no Git público (D-021)")
    if erros:
        return [], erros
    args = ["--url", url, "--localizador", campos["localizador"].strip()]
    if amb:
        args += ["--ambiente", amb]
    nota = campos.get("nota", "").strip()
    numero = issue.get("number")
    nota = (nota + " " if nota else "") + (f"(Issue #{numero}, {VERSAO})" if numero else f"({VERSAO})")
    args += ["--nota", nota]
    return args, []


def conferir_formulario(caminho: Path) -> list[str]:
    """Cada rótulo que o leitor do corpo usa existe como 'label:' de campo no formulário."""
    texto = caminho.read_text(encoding="utf-8")
    rotulos = {m.group(1).strip().strip('"').lower() for m in re.finditer(r"^\s+label:\s*(.+?)\s*$", texto, re.M)}
    return [f"o formulário não tem o campo {k.capitalize()!r}" for k in CAMPOS if k not in rotulos]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--evento", type=Path)
    ap.add_argument("--formulario", type=Path)
    ap.add_argument("--executar", action="store_true")
    ap.add_argument("--simular", action="store_true")
    ap.add_argument("--raiz")
    a = ap.parse_args()
    if a.formulario:
        f = a.formulario if a.formulario.is_absolute() else RAIZ / a.formulario
        erros = conferir_formulario(f)
        for e in erros:
            print("REPROVA:", e)
        print(f"{VERSAO}: {'formulário em dia' if not erros else 'formulário desencontrado do leitor'}")
        return 1 if erros else 0
    if not a.evento:
        ap.error("informe --evento ou --formulario")
    caminho = a.evento if a.evento.is_absolute() else RAIZ / a.evento
    evento = json.loads(caminho.read_text(encoding="utf-8"))
    args, erros = montar(evento)
    if erros:
        print("REPROVA: nada gravado.")
        for e in erros:
            print("    -", e)
        print(f"{VERSAO}: reprova")
        return 1
    if a.simular:
        args.append("--simular")
    if a.raiz:
        args += ["--raiz", a.raiz]
    print("chamada: scripts/entrada_link.py " + " ".join(args))
    if not a.executar:
        print(f"{VERSAO}: chamada montada (sem --executar, nada rodou)")
        return 0
    r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "entrada_link.py"), *args], cwd=RAIZ,
                       capture_output=True, text=True, encoding="utf-8")
    print(((r.stdout or "") + (r.stderr or "")).strip())
    print(f"{VERSAO}: {'passa' if r.returncode == 0 else 'reprova'}")
    return 0 if r.returncode == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
