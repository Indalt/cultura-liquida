"""Casos da frente "rotinas" do CLV02 (insumos 70, 101, 104, 126 com 113, 129, 132 com 38 e 127, 135 e o O3
do Sprint 2), rodados por `scripts/rodar_testes.py` (`testes/clv02-rotinas/casos.json`).

Cada caso monta o que precisa numa pasta temporária (às vezes com `git init`) e confere o que o script
disse. Nada se grava na pasta real, nada chama IA e nada usa a rede: os dados de exemplo estão nesta pasta
(`raiz-exemplo/`, `textos-exemplo/`, `workflows-ruins/`).

Uso: python testes/clv02-rotinas/teste_rotinas_ia.py <caso>
Código 0 = o caso se comportou como o critério diz; 1 = não (ou é o caso que reprova de propósito: ele
devolve o código do próprio script que reprova).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import date, datetime, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
S = RAIZ / "scripts"
sys.path.insert(0, str(S))
PY = sys.executable


def rodar(*cmd: str, cwd: Path = RAIZ, env: dict | None = None, entrada: str | None = None) -> subprocess.CompletedProcess:
    e = {k: v for k, v in os.environ.items() if k != "CL_GRAVADOR"}
    e.update(env or {})
    e["PYTHONUTF8"] = "1"
    return subprocess.run([PY, *cmd], cwd=cwd, capture_output=True, text=True, encoding="utf-8", env=e, input=entrada)


def git(pasta: Path, *args: str, env: dict | None = None) -> str:
    e = dict(os.environ, **(env or {}))
    r = subprocess.run(["git", "-c", "user.name=teste", "-c", "user.email=noreply@anthropic.com", *args], cwd=pasta,
                       capture_output=True, text=True, encoding="utf-8", env=e)
    if r.returncode:
        raise SystemExit(f"git {' '.join(args)}: {r.stderr}")
    return r.stdout


def escrever(p: Path, obj) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text((obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False, indent=1)) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- insumo 70: a amostra do lote

def raiz_com_lote(t: Path) -> Path:
    """Uma árvore com 3 Entradas da camada 1 (coleta) e o que um lote da camada 2 gravou (2 Evidências,
    1 Trecho, 1 Entrada lida), e uma amostra anterior."""
    r = t / "raiz"
    for i in (1, 2, 3):
        escrever(r / "entrada" / f"EN-5000{i}.json", {"id": f"EN-5000{i}", "estado": "bruto"})
    escrever(r / "entrada" / "EN-50004.json", {"id": "EN-50004", "estado": "extraído"})
    escrever(r / "acervo" / "evidencias" / "EV-100000.json", {"id": "EV-100000"})
    escrever(r / "acervo" / "evidencias" / "EV-100001.json", {"id": "EV-100001"})
    escrever(r / "acervo" / "trechos" / "TR-100000.json", {"id": "TR-100000"})
    escrever(r / "trilhas" / "amostras" / "2026-11-01_amostra.json",
             {"data": "2026-11-01", "semente": 1, "universo": ["EN-0001"], "itens": ["EN-0001"]})
    escrever(r / "gravado.txt", "\n".join(["entrada/EN-50004.json", "acervo/evidencias/EV-100000.json",
                                          "acervo/evidencias/EV-100001.json", "acervo/trechos/TR-100000.json"]))
    return r


def caso_amostra_do_lote() -> int:
    with tempfile.TemporaryDirectory() as t:
        r = raiz_com_lote(Path(t))
        p = rodar(str(S / "sortear_amostra.py"), "--raiz", str(r), "--semente", "7", "--gravar",
                  "--lote", "RIA-EXEMPLO-L1", "--universo", str(r / "gravado.txt"))
        if p.returncode:
            print(p.stdout + p.stderr)
            return 1
        arq = r / "trilhas" / "amostras" / f"{date.today().isoformat()}_amostra-RIA-EXEMPLO-L1.json"
        am = json.loads(arq.read_text(encoding="utf-8"))
        esperado = ["EN-50004", "EV-100000", "EV-100001", "TR-100000"]
        ok = am["universo"] == esperado and am.get("lote") == "RIA-EXEMPLO-L1" and sorted(am["itens"]) == esperado
        conf = rodar(str(S / "sortear_amostra.py"), "--conferir", str(arq))
        print(f"amostra do lote: universo {am['universo']} (as Entradas da camada 1 ficaram fora); conferir: "
              f"{conf.stdout.strip().splitlines()[-1] if conf.stdout.strip() else conf.stderr}")
        return 0 if ok and conf.returncode == 0 else 1


def _segunda_leitura(r: Path, universo: list[str], lote: str = "RIA-EXEMPLO-L1") -> list[str]:
    import portao_camada2
    import sortear_amostra
    am = {"data": "2026-12-14", "versao_regra": "amostra-0.3", "lote": lote, "semente": 3, "universo": universo,
          "itens": sortear_amostra.sortear(universo, 3), "lidos_todos_fora_da_amostra": []}
    escrever(r / "trilhas" / "amostras" / f"2026-12-14_amostra-{lote}.json", am)
    ms = [("A", "acervo/evidencias/EV-100000.json"), ("A", "acervo/trechos/TR-100000.json"),
          ("M", "entrada/EN-50004.json"), ("A", f"trilhas/amostras/2026-12-14_amostra-{lote}.json")]
    return portao_camada2.checar_amostra_do_lote(r, ms, f"trilhas/amostras/2026-12-14_amostra-{lote}.json", lote)


def caso_portao_amostra_do_lote() -> int:
    with tempfile.TemporaryDirectory() as t:
        r = raiz_com_lote(Path(t))
        erros = _segunda_leitura(r, ["EN-50004", "EV-100000", "TR-100000"])
        print("portão: a amostra só tem o que o lote gravou" if not erros else f"portão reprovou: {erros}")
        return 0 if not erros else 1


def caso_erro_amostra_mistura_camadas() -> int:
    with tempfile.TemporaryDirectory() as t:
        r = raiz_com_lote(Path(t))
        erros = _segunda_leitura(r, ["EN-50001", "EN-50004", "EV-100000", "TR-100000"])
        print(f"REPROVA como esperado: {erros}" if erros else "o portão deixou passar a amostra misturada")
        return 1 if erros else 0


# ---------------------------------------------------------------- insumo 129: faixa própria da camada 2

def caso_faixa_camada2() -> int:
    import portao_camada2
    from _comum import carregar_valores
    f = carregar_valores()["valores"]["numeracao_id"]["valor"]["faixas"]
    ia = f.get("rotina-ia")
    if not ia:
        print("sem a faixa rotina-ia no registro")
        return 1
    sobrepoe = [k for k, (a, b) in f.items() if k != "rotina-ia" and not (b < ia[0] or a > ia[1])]
    erros = portao_camada2.checar_faixa([("A", "acervo/evidencias/EV-100000.json"), ("A", "acervo/trechos/TR-100007.json")])
    print(f"faixa rotina-ia {ia}, sem sobrepor {sorted(set(f) - {'rotina-ia'})}; portão: {erros or 'passa'}")
    return 0 if not sobrepoe and not erros else 1


def caso_erro_faixa_da_camada1() -> int:
    import portao_camada2
    erros = portao_camada2.checar_faixa([("A", "acervo/evidencias/EV-50012.json")])
    print(f"REPROVA como esperado: {erros}" if erros else "o portão aceitou ID da faixa da camada 1")
    return 1 if erros else 0


# ---------------------------------------------------------------- insumo 126 (com 113): a barreira por máquina

def caso_guarda_push(destino: str) -> int:
    linha = f"refs/heads/x 1111111111111111111111111111111111111111 {destino} 0000000000000000000000000000000000000000\n"
    p = rodar(str(S / "guarda_push.py"), "origin", "https://exemplo.invalid/r.git", env={"CL_GRAVADOR": "rotina-ia"}, entrada=linha)
    print((p.stdout + p.stderr).strip().splitlines()[-1] if (p.stdout + p.stderr).strip() else f"código {p.returncode}")
    return p.returncode


def caso_enviar_recusa_main() -> int:
    with tempfile.TemporaryDirectory() as t:
        r = Path(t) / "r"
        r.mkdir()
        git(r, "init", "-q", "-b", "main")
        escrever(r / "a.txt", "a")
        git(r, "add", "-A")
        git(r, "commit", "-qm", "a")
        p = rodar(str(S / "rotina_ia.py"), "enviar", "--repo", str(r))
        saida = (p.stdout + p.stderr).strip()
        print(saida.splitlines()[-1] if saida else f"código {p.returncode}")
        return 0 if p.returncode != 0 and "recusado" in saida else 1


# ---------------------------------------------------------------- insumo 104: o aviso da agenda

def casa_com_agenda(t: Path, agenda_ligada: bool, dias_humano: int, dias_rotina: int | None) -> Path:
    r = t / "casa"
    r.mkdir()
    cron = '  schedule:\n    - cron: "17 9 * * *"\n' if agenda_ligada else '  # schedule:\n  #   - cron: "17 9 * * *"\n'
    escrever(r / ".github" / "workflows" / "rotinas.yml", f"name: rotinas\non:\n{cron}  workflow_dispatch: {{}}\njobs: {{}}")
    git(r, "init", "-q", "-b", "main")
    git(r, "add", "-A")
    quando = (datetime.now() - timedelta(days=dias_humano, hours=1)).strftime("%Y-%m-%dT%H:%M:%S")
    git(r, "commit", "-qm", "Muda a ficha", env={"GIT_AUTHOR_DATE": quando, "GIT_COMMITTER_DATE": quando})
    if dias_rotina is not None:
        escrever(r / "trilhas" / "relatorios" / "x.md", "x")
        git(r, "add", "-A")
        quando = (datetime.now() - timedelta(days=dias_rotina, hours=1)).strftime("%Y-%m-%dT%H:%M:%S")
        git(r, "commit", "-qm", "Rotina diária de 2026-12-13 (camada 1, sem IA; portão: passa)",
            env={"GIT_AUTHOR_DATE": quando, "GIT_COMMITTER_DATE": quando})
    return r


def agenda(r: Path) -> list[dict]:
    p = rodar(str(S / "manutencao.py"), "--raiz", str(r), "--olhar", "agenda", "--json")
    return [a for a in json.loads(p.stdout)["achados"] if a["olhar"] == "agenda"]


def caso_agenda_aviso() -> int:
    with tempfile.TemporaryDirectory() as t:
        r = casa_com_agenda(Path(t), True, 50, 1)
        ach = agenda(r)
        avisos = [a for a in ach if a["grau"] in ("olhar", "arrumar")]
        print("; ".join(a["o_que"] for a in ach))
        return 0 if avisos and "50 dias" in avisos[0]["o_que"] else 1


def caso_agenda_desligada() -> int:
    with tempfile.TemporaryDirectory() as t:
        r = casa_com_agenda(Path(t), False, 50, None)
        ach = agenda(r)
        print("; ".join(a["o_que"] for a in ach))
        return 0 if ach and all(a["grau"] == "nota" for a in ach) else 1


# ---------------------------------------------------------------- insumo 101: a cadência calibrada pela medida

def caso_cadencia_regra() -> int:
    import calibrar_cadencia
    hist = [{"data": "2026-11-0%d" % d, "ambiente": "AM-1", "intervalo_dias": 7, "entradas_novas": n, "pegadas_novas": 0,
             "cursores_avancados": [], "erro": None} for d, n in ((1, 3), (8, 0))]
    hist += [{"data": "2026-11-15", "ambiente": "AM-1", "intervalo_dias": 14, "entradas_novas": 0, "pegadas_novas": 0,
              "cursores_avancados": [], "erro": "HTTP 503"}]
    hist += [{"data": "2026-11-0%d" % d, "ambiente": "AM-2", "intervalo_dias": 1, "entradas_novas": 1, "pegadas_novas": 4,
              "cursores_avancados": [], "erro": None} for d in range(1, 8)]
    linhas = {"AM-1": {"cadencia_min_dias": 7, "cadencia_max_dias": 28}, "AM-2": {"cadencia_min_dias": 1, "cadencia_max_dias": 28}}
    cal = calibrar_cadencia.calibrar(hist, linhas)
    a1, a2 = cal["AM-1"], cal["AM-2"]
    ok = (a1["rodadas_validas"] == 2 and a1["taxa_novidade"] == 0.5 and a1["min_dias"] == 14
          and a2["min_dias"] == 1 and a2["primeiros_7_dias"]["entradas_novas"] == 7)
    print(f"AM-1: {a1['min_dias']} dia(s) (taxa {a1['taxa_novidade']}); AM-2: {a2['min_dias']} dia(s), "
          f"{a2['primeiros_7_dias']['entradas_novas']} Entradas nos primeiros 7 dias")
    return 0 if ok else 1


def caso_erro_cadencia_desatualizada() -> int:
    with tempfile.TemporaryDirectory() as t:
        rod = Path(t) / "rodadas.jsonl"
        rod.write_text(json.dumps({"data": "2026-11-01", "ambiente": "AM-0021", "intervalo_dias": 1, "entradas_novas": 0,
                                   "pegadas_novas": 0, "cursores_avancados": [], "erro": None}) + "\n", encoding="utf-8")
        p = rodar(str(S / "calibrar_cadencia.py"), "--conferir", "--rodadas", str(rod))
        print((p.stdout + p.stderr).strip().splitlines()[-1])
        return p.returncode


# ---------------------------------------------------------------- insumo 135: a vistoria na rotina diária

def caso_vistoria_na_rotina() -> int:
    sys.path.insert(0, str(RAIZ / "testes" / "rotinas"))
    import teste_rotinas as tr
    with tempfile.TemporaryDirectory() as t:
        r, logs = tr.montar(Path(t)), Path(t) / "logs"
        saida = tr.rodar(r, date.today().isoformat(), logs)
        arq = r / "trilhas" / "relatorios" / "vistorias.jsonl"
        if not arq.exists():
            print("a rotina diária não gravou a vistoria")
            return 1
        linha = json.loads(arq.read_text(encoding="utf-8").splitlines()[-1])
        ok = linha.get("versao", "").startswith("manutencao-") and "arrumar" in linha and "vistoria da casa:" in saida
        print(f"vistoria da casa na rotina diária: {linha.get('arrumar')} a arrumar, {linha.get('olhar')} a olhar "
              f"(olhares {', '.join(linha.get('olhares', []))})")
        return 0 if ok else 1


# ---------------------------------------------------------------- insumo 132 (com 38, 127): lote, fonte longa, medida

def caso_lote_dimensionado() -> int:
    import rotina_ia
    d = rotina_ia.dimensionar_lote(teto_semana_pp=20, sessao_pp=2, pp_por_100mil=1.6,
                                   avaliador_tokens=260510, avaliador_chamadas=35, entradas_medidas=15,
                                   auditor_tokens=89320, teto_chamadas_avaliador=45)
    print(f"lote de {d['lote']} Entradas, {d['lotes_por_rodada']} lote(s) por rodada, "
          f"{d['entradas_por_rodada']} Entradas; {d['tokens_previstos']} tokens previstos de {d['tokens_disponiveis']}")
    return 0 if (d["lote"], d["lotes_por_rodada"]) == (16, 3) and d["tokens_previstos"] <= d["tokens_disponiveis"] else 1


def caso_erro_teto_sem_lote() -> int:
    import rotina_ia
    try:
        rotina_ia.dimensionar_lote(teto_semana_pp=3, sessao_pp=2, pp_por_100mil=1.6, avaliador_tokens=260510,
                                   avaliador_chamadas=35, entradas_medidas=15, auditor_tokens=89320, teto_chamadas_avaliador=45)
    except rotina_ia.SemLote as e:
        print(f"REPROVA como esperado: {e}")
        return 1
    print("o teto pequeno deu lote")
    return 0


def caso_fonte_longa() -> int:
    import rotina_ia
    longo = (AQUI / "textos-exemplo" / "EN-900005.txt").read_text(encoding="utf-8")
    curto = (AQUI / "textos-exemplo" / "EN-900002.txt").read_text(encoding="utf-8")
    sem_pag = (AQUI / "textos-exemplo" / "EN-900001.txt").read_text(encoding="utf-8")
    pl, pc, ps = rotina_ia.partes(longo, 69), rotina_ia.partes(curto, 69), rotina_ia.partes(sem_pag, 69)
    ok = pl == [[1, 69], [70, 138], [139, 207]] and pc == [[1, 2]] and ps == []
    print(f"207 páginas em {len(pl)} partes {pl}; 2 páginas em {len(pc)}; sem marca de página: {ps or 'inteira'}")
    return 0 if ok else 1


def caso_medida_da_sessao() -> int:
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        logs, trab = t / "logs", t / "trabalho"
        escrever(logs / "2026-12-14_avaliador-rotina-ia.jsonl",
                 json.dumps({"id": "EX-100000", "agente": "avaliador", "tokens": 200000, "chamadas": 30}))
        escrever(logs / "2026-12-14_auditor-rotina-ia.jsonl",
                 json.dumps({"id": "EX-100001", "agente": "auditor", "tokens": 90000, "chamadas": 26}))
        escrever(trab / "rotina-ia" / "RIA-EXEMPLO-L1" / "inicio.txt",
                 (datetime.now().astimezone() - timedelta(minutes=30)).isoformat(timespec="seconds"))
        env = {"CL_PASTA_LOGS": str(logs), "CL_FONTES_TMP": str(trab), "CL_GRAVADOR": "rotina-ia"}
        p = rodar(str(S / "rotina_ia.py"), "medir", "--rotulo", "RIA-EXEMPLO-L1", "--raiz", str(t / "raiz"),
                  "--execucoes", "EX-100000,EX-100001", env=env)
        if p.returncode:
            print(p.stdout + p.stderr)
            return 1
        med = json.loads((t / "raiz" / "trilhas" / "rotina-ia" / "RIA-EXEMPLO-L1" / "medida.json").read_text(encoding="utf-8"))
        linhas = [json.loads(x) for f in logs.glob("*_rotina-ia*.jsonl") for x in f.read_text(encoding="utf-8").splitlines()
                  if '"agente": "rotina-ia"' in x]
        ok = med["tokens_agentes"] == 290000 and med["pp_agentes"] == 4.64 and linhas and linhas[-1]["tokens"] is None
        print(f"medida: {med['tokens_agentes']} tokens dos agentes ({med['pp_agentes']} pp), sessão {med['sessao']['estado']}; "
              f"log da sessão {linhas[-1]['id'] if linhas else 'ausente'}")
        return 0 if ok else 1


# ---------------------------------------------------------------- O3: a rotina com IA pronta, com dados de exemplo

def raiz_exemplo(t: Path, ligada: bool) -> Path:
    r = t / "raiz"
    shutil.copytree(AQUI / "raiz-exemplo", r)
    cfg = r / "ambientes" / "rotinas-ia" / "rotinas.json"
    d = json.loads(cfg.read_text(encoding="utf-8"))
    d["rotinas"][0]["leitura_em_bruto"]["ligada"] = ligada
    escrever(cfg, d)
    return r


def caso_rotina_exemplo() -> int:
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        r = raiz_exemplo(t, True)
        env = {"CL_FONTES_TMP": str(t / "tmp")}
        p = rodar(str(S / "rotina_ia.py"), "preparar", "--rotulo", "RIA-EXEMPLO-L1", "--lote", "4", "--raiz", str(r),
                  "--textos", str(AQUI / "textos-exemplo"), env=env)
        if p.returncode:
            print(p.stdout + p.stderr)
            return 1
        lote = json.loads((r / "trilhas" / "rotina-ia" / "RIA-EXEMPLO-L1" / "lote.json").read_text(encoding="utf-8"))
        longas = json.loads((r / "trilhas" / "rotina-ia" / "RIA-EXEMPLO-L1" / "fontes-longas.json").read_text(encoding="utf-8"))
        pedido = (t / "tmp" / "rotina-ia" / "RIA-EXEMPLO-L1" / "pedido-avaliador.md").read_text(encoding="utf-8")
        ids = [x["id"] for x in lote["lote"]]
        faixas = [x["faixa"] for x in lote["lote"]]
        ok = (ids == ["EN-900002", "EN-900004", "EN-900001"] and faixas == sorted(faixas)
              and [x["entrada"] for x in longas["entradas"]] == ["EN-900005"] and longas["entradas"][0]["lotes"] == 3
              and "EN-900002, EN-900004, EN-900001" in pedido and "EN-900005" not in pedido)
        # a fonte longa num lote só dela, por partes
        p2 = rodar(str(S / "rotina_ia.py"), "preparar", "--rotulo", "RIA-EXEMPLO-L2", "--longa", "EN-900005", "--raiz", str(r),
                   "--textos", str(AQUI / "textos-exemplo"), env=env)
        trab2 = t / "tmp" / "rotina-ia" / "RIA-EXEMPLO-L2"
        ped2 = (trab2 / "pedido-avaliador.md").read_text(encoding="utf-8") if p2.returncode == 0 else ""
        partes = sorted(x.name for x in (t / "tmp").glob("EN-900005.parte-*.txt"))
        ok2 = p2.returncode == 0 and partes == ["EN-900005.parte-1.txt", "EN-900005.parte-2.txt", "EN-900005.parte-3.txt"] \
            and "parte-1" in ped2
        print(f"lote pela fila (faixas {faixas}): {ids}; fonte longa à parte: "
              f"{[(x['entrada'], x['paginas'], x['lotes']) for x in longas['entradas']]}; lote da fonte longa: {partes}")
        return 0 if ok and ok2 else 1


def caso_erro_chave_desligada() -> int:
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        r = raiz_exemplo(t, False)
        p = rodar(str(S / "rotina_ia.py"), "preparar", "--rotulo", "RIA-EXEMPLO-L1", "--raiz", str(r),
                  "--textos", str(AQUI / "textos-exemplo"), env={"CL_FONTES_TMP": str(t / "tmp")})
        saida = (p.stdout + p.stderr).strip()
        print(saida.splitlines()[-1] if saida else f"código {p.returncode}")
        gravou = (r / "trilhas" / "rotina-ia").exists()
        return p.returncode if not gravou else 0


CASOS = {
    "amostra-do-lote": caso_amostra_do_lote,
    "portao-amostra-do-lote": caso_portao_amostra_do_lote,
    "erro-amostra-mistura-camadas": caso_erro_amostra_mistura_camadas,
    "faixa-camada2": caso_faixa_camada2,
    "erro-faixa-da-camada1": caso_erro_faixa_da_camada1,
    "guarda-push-ramificacao": lambda: caso_guarda_push("refs/heads/claude/rotina-ia-2026-12-17"),
    "erro-guarda-push-main": lambda: caso_guarda_push("refs/heads/main"),
    "enviar-recusa-main": caso_enviar_recusa_main,
    "agenda-aviso": caso_agenda_aviso,
    "agenda-desligada": caso_agenda_desligada,
    "cadencia-regra": caso_cadencia_regra,
    "erro-cadencia-desatualizada": caso_erro_cadencia_desatualizada,
    "vistoria-na-rotina": caso_vistoria_na_rotina,
    "lote-dimensionado": caso_lote_dimensionado,
    "erro-teto-sem-lote": caso_erro_teto_sem_lote,
    "fonte-longa": caso_fonte_longa,
    "medida-da-sessao": caso_medida_da_sessao,
    "rotina-exemplo": caso_rotina_exemplo,
    "erro-chave-desligada": caso_erro_chave_desligada,
}


if __name__ == "__main__":
    caso = sys.argv[1] if len(sys.argv) > 1 else ""
    if caso not in CASOS:
        print(__doc__)
        sys.exit(2)
    try:
        sys.exit(CASOS[caso]())
    except SystemExit:
        raise
    except Exception as e:  # o caso quebrado conta como falha, dito
        print(f"o caso quebrou: {type(e).__name__}: {e}")
        sys.exit(1)
