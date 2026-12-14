#!/usr/bin/env python3
"""Levanta, por script, os passos de cada habilidade (.claude/skills/*/SKILL.md).

Regra levantar-habilidades-0.1 (insumo 148). Para cada passo numerado da
seção "## Passos", diz:
  - "tem script": o passo cita um script que existe em scripts/;
  - "cita script ausente": cita um scripts/x.py que não existe;
  - "comando no texto": não cita script, mas traz comando entre crases
    (o passo é mecânico o bastante para virar script);
  - "pede leitura": nenhum dos dois. Não é veredito de que o passo é de
    juízo: é candidato a ler, com o texto do passo à vista.
A classificação é só formal (o que o texto cita); nenhuma lista de palavras.

Junta o custo medido: a linha "Teto e custo" da habilidade e, dos logs de
trilhas/logs/, tokens e chamadas das execuções com aquele nome de habilidade.

Uso:
  python3 scripts/levantar_habilidades.py [--habilidade NOME] [--json]
      [--saida md] [--raiz DIR] [--scripts DIR]
Sai 1 se a habilidade pedida não existe.
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ  # noqa: E402

VERSAO = "levantar-habilidades-0.1"

PASSO = re.compile(r"^\s*(\d+)\.\s+(.*)$")
SCRIPT = re.compile(r"(?:scripts/)?([a-z_][a-z0-9_]*\.py)\b")
CRASE = re.compile(r"`([^`]+)`")


def passos(texto: str) -> list[tuple[str, str]]:
    """Passos numerados da seção ## Passos (o texto do passo vai até o próximo)."""
    dentro, out = False, []
    for linha in texto.splitlines():
        if linha.startswith("## "):
            dentro = linha.strip().lower().startswith("## passos")
            continue
        if not dentro:
            continue
        m = PASSO.match(linha)
        if m:
            out.append([m.group(1), m.group(2)])
        elif out and linha.strip():
            out[-1][1] += " " + linha.strip()
    return [(n, t) for n, t in out]


def secao(texto: str, titulo: str) -> str:
    m = re.search(rf"^## {re.escape(titulo)}[^\n]*\n(.*?)(?=^## |\Z)", texto, re.M | re.S)
    return " ".join(m.group(1).split()) if m else ""


def classificar(texto: str, existentes: set[str]) -> tuple[str, list[str]]:
    citados = sorted({m.group(1) for m in SCRIPT.finditer(texto)})
    tem = [s for s in citados if s in existentes]
    if tem:
        return "tem script", tem
    ausentes = [s for s in citados if s not in existentes and ("scripts/" + s) in texto]
    if ausentes:
        return "cita script ausente", ausentes
    comandos = [c for c in CRASE.findall(texto) if " " in c.strip() and not c.strip().startswith("--")]
    if comandos:
        return "comando no texto", comandos[:3]
    return "pede leitura", []


def custo_logs(raiz: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for f in sorted(glob.glob(str(raiz / "trilhas" / "logs" / "*.jsonl"))):
        for linha in Path(f).read_text(encoding="utf-8").splitlines():
            if not linha.strip():
                continue
            try:
                d = json.loads(linha)
            except json.JSONDecodeError:
                continue
            h = d.get("habilidade")
            if not isinstance(h, str):
                continue
            c = out.setdefault(h, {"execucoes": 0, "tokens": 0, "chamadas": 0})
            c["execucoes"] += 1
            c["tokens"] += int(d.get("tokens") or 0)
            c["chamadas"] += int(d.get("chamadas") or 0)
    return out


def levantar(raiz: Path, scripts: Path | None = None) -> list[dict]:
    existentes = {Path(p).name for p in glob.glob(str((scripts or raiz / "scripts") / "*.py"))}
    logs = custo_logs(raiz)
    out = []
    for sk in sorted(glob.glob(str(raiz / ".claude" / "skills" / "*" / "SKILL.md"))):
        nome = Path(sk).parent.name
        texto = Path(sk).read_text(encoding="utf-8")
        ps = []
        for n, t in passos(texto):
            estado, quais = classificar(t, existentes)
            ps.append({"passo": n, "estado": estado, "scripts_ou_comandos": quais, "texto": t[:200]})
        cont = {}
        for p in ps:
            cont[p["estado"]] = cont.get(p["estado"], 0) + 1
        out.append({
            "habilidade": nome, "passos": ps, "contagem": cont,
            "teto_e_custo": secao(texto, "Teto e custo")[:300],
            "logs": logs.get(nome, {"execucoes": 0, "tokens": 0, "chamadas": 0}),
        })
    return out


def em_md(lev: list[dict]) -> str:
    l = [f"# Passos das habilidades ({VERSAO})", "",
         "| habilidade | passos | tem script | cita script ausente | comando no texto | pede leitura | execuções nos logs | tokens nos logs |",
         "|---|---|---|---|---|---|---|---|"]
    for h in lev:
        c = h["contagem"]
        l.append(f"| {h['habilidade']} | {len(h['passos'])} | {c.get('tem script', 0)} | {c.get('cita script ausente', 0)} "
                 f"| {c.get('comando no texto', 0)} | {c.get('pede leitura', 0)} | {h['logs']['execucoes']} | {h['logs']['tokens']} |")
    for h in lev:
        l += ["", f"## {h['habilidade']}", ""]
        if h["teto_e_custo"]:
            l.append(f"Teto e custo (da habilidade): {h['teto_e_custo']}")
            l.append("")
        for p in h["passos"]:
            extra = f" ({', '.join(p['scripts_ou_comandos'])})" if p["scripts_ou_comandos"] else ""
            l.append(f"- passo {p['passo']}: {p['estado']}{extra}")
    return "\n".join(l) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", default=str(RAIZ))
    ap.add_argument("--scripts", help="pasta dos scripts (padrão: <raiz>/scripts)")
    ap.add_argument("--habilidade")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--saida", choices=["md"])
    a = ap.parse_args()
    lev = levantar(Path(a.raiz), Path(a.scripts) if a.scripts else None)
    if a.habilidade:
        lev = [h for h in lev if h["habilidade"] == a.habilidade]
        if not lev:
            print(f"habilidade sem SKILL.md: {a.habilidade}", file=sys.stderr)
            return 1
    if a.json:
        print(json.dumps({"versao_regra": VERSAO, "habilidades": lev}, ensure_ascii=False, indent=1))
    elif a.saida == "md":
        print(em_md(lev), end="")
    else:
        for h in lev:
            c = h["contagem"]
            print(f"{h['habilidade']}: {len(h['passos'])} passo(s); "
                  + "; ".join(f"{k} {v}" for k, v in sorted(c.items()))
                  + f"; nos logs {h['logs']['execucoes']} execução(ões), {h['logs']['tokens']} tokens")
    return 0


if __name__ == "__main__":
    sys.exit(main())
