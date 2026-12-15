"""Números do relatório do piloto (K-116; brief de execuções, bloco 14, "Antes da v0.3"), sem IA.

Lê o acervo, as Entradas, os ambientes, os Recortes, as pegadas, o grafo, as Faltas, os logs e as tabelas
do checklist do piloto, e grava os números num JSON e num Markdown, para o redator escrever e o auditor
conferir. Não muda nada fora da pasta de saída.

Regras da conta (0.3: as duas leituras de consumo pelo leitor único, scripts/medida.py; insumos 136 e 139):
  - tokens e chamadas: uma medida por linha de log. Produção = lote novo de agente + agente retomado +
    consumo próprio declarado; a linha do curador sem o campo `medida` agrega os subagentes da conversa, que
    já têm linha própria (achado A1 do auditor no K-116), e fica à parte, em "agregados_do_curador", sem
    somar; workflow (outra conta, insumo 15), não medido e linhas com 0 (não rodou ou sem número) ficam à
    parte; a linha mínima do hook SubagentStop não conta;
  - os registros de teste de modelo (entrada_ref com "[teste de modelo]", D-051) ficam à parte, fora da
    medida de produção, separados por família (claude, gemini);
  - pp por frente: a soma da coluna pp da tabela "Semana da conta" do checklist, só o medido; o estimado
    ("~4 (estimado...)", "8 (estimado; ...)") fica à parte, no seu campo; a célula ilegível é listada;
  - Ambientes: além do estado registrado em cada AM, o estado calculado dos Recortes e da agenda das
    rotinas (scripts/estado_ambientes.py; insumo 137).

Uso:
    python scripts/relatorio_piloto.py [--saida trilhas/2026-11-14_relatorio-piloto]
"""
import argparse
import collections
import glob
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import medida  # noqa: E402  (o leitor único da tabela da conta e dos logs; insumos 136 e 139)
import estado_ambientes  # noqa: E402  (o estado dos Ambientes calculado dos Recortes; insumo 137)

VERSAO = "relatorio-piloto-0.3"
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKLIST = "trilhas/2026-10-17_execucao-piloto.md"


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as f:
        return json.load(f)


def arquivos(padrao):
    return sorted(glob.glob(os.path.join(RAIZ, padrao)))


def contar(itens, chave):
    c = collections.Counter()
    for d in itens:
        v = d.get(chave)
        if isinstance(v, dict):
            v = v.get("estado", json.dumps(v, ensure_ascii=False))
        c[str(v) if v is not None else "(sem campo)"] += 1
    return dict(c.most_common())


def json_dir(padrao):
    out = []
    for f in arquivos(padrao):
        try:
            with open(f, encoding="utf-8") as h:
                out.append(json.load(h))
        except (json.JSONDecodeError, UnicodeDecodeError):
            out.append({"_erro": os.path.basename(f)})
    return out


def numero(s):
    """Um número com separador de milhar (ex.: os totais dos Recortes, "1.306"); não lê a tabela da conta,
    que tem leitor único em scripts/medida.py (insumo 139)."""
    s = (s or "").strip().replace(".", "").replace(",", ".")
    m = re.match(r"^-?\d+(\.\d+)?", s)
    return float(m.group(0)) if m else None


def leitura_semana(checklist):
    """(semana, frente, pp medido) de cada linha da tabela "Semana da conta", pelo leitor único."""
    return [(l["semana"], l["frente"], l["pp"]) for l in medida.linhas_semana(checklist)]


def tabela_md(texto, cabecalho_inicio):
    """Linhas da primeira tabela cujo cabeçalho começa com cabecalho_inicio."""
    linhas = texto.splitlines()
    for i, l in enumerate(linhas):
        if l.startswith(cabecalho_inicio):
            cab = [c.strip() for c in l.strip("|").split("|")]
            rows = []
            for l2 in linhas[i + 2:]:
                if not l2.startswith("|"):
                    break
                cel = [c.strip() for c in l2.strip("|").split("|")]
                rows.append(dict(zip(cab, cel)))
            return rows
    return []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--saida", default="trilhas/2026-11-14_relatorio-piloto")
    a = ap.parse_args()
    r = {"versao": VERSAO, "alcance": {"olhado": [], "fora": []}}

    # Acervo
    acervo = {}
    for d in sorted(os.listdir(os.path.join(RAIZ, "acervo"))):
        p = os.path.join(RAIZ, "acervo", d)
        if os.path.isdir(p):
            acervo[d] = len([x for x in os.listdir(p) if not x.startswith(".")])
    r["acervo_arquivos"] = acervo
    props = json_dir("acervo/proposicoes/*.json")
    r["proposicoes"] = {
        "total": len(props),
        "por_estado": contar(props, "estado"),
        "por_atributo": contar(props, "atributo"),
        "sustentam_aviso_saude_politica": sum(1 for p in props if p.get("sustenta_aviso_saude_politica") is True),
        "com_evidencia_fora_da_conta": sum(1 for p in props if p.get("fora_da_conta")),
        "com_tensao_interna": sum(1 for p in props if p.get("tensao_interna")),
        "versao_regra": contar(props, "versao_regra"),
    }
    evs = json_dir("acervo/evidencias/*.json")
    r["evidencias"] = {"total": len(evs), "por_tipo_de_voz": collections.Counter(
        (e.get("voz") or {}).get("tipo", "(sem voz)") if isinstance(e.get("voz"), dict) else str(e.get("voz"))
        for e in evs).most_common()}
    trs = json_dir("acervo/trechos/*.json")
    r["trechos"] = {"total": len(trs)}
    for campo in ("localizacao", "estado", "metodo"):
        if trs and any(campo in t for t in trs):
            r["trechos"]["por_" + campo] = contar(trs, campo)
    r["clb"] = {"total": len(json_dir("acervo/clb/*.json")), "por_estado": contar(json_dir("acervo/clb/*.json"), "estado")}
    r["termos"] = {"total": len(json_dir("acervo/termos/*.json")), "por_estado": contar(json_dir("acervo/termos/*.json"), "estado")}
    r["fontes"] = {"total": len(json_dir("acervo/fontes/*.json")), "por_tipo_de_evidencia": contar(json_dir("acervo/fontes/*.json"), "tipo_evidencia")}
    fichas = [os.path.relpath(f, RAIZ).replace("\\", "/") for f in arquivos("acervo/fichas/**/*.md")]
    r["fichas"] = fichas
    r["alcance"]["olhado"].append("acervo/ (todas as pastas, contagem de arquivos; Proposições, Evidências, Trechos, CLB, Termos e Fontes lidos por inteiro)")

    # Faltas
    fal = json_dir("acervo/faltas/*.json")
    r["faltas"] = {
        "total": len(fal),
        "por_tipo": contar(fal, "tipo"),
        "por_subtipo_juridico": contar([f for f in fal if f.get("subtipo_juridico")], "subtipo_juridico"),
        "por_vale_para": contar(fal, "vale_para"),
        "caminho_de_liberacao_estado": contar(fal, "caminho_de_liberacao"),
    }

    # Entradas e pegadas
    ens = json_dir("entrada/EN-*.json")
    r["entradas"] = {
        "total": len(ens),
        "por_estado": contar(ens, "estado"),
        "por_ambiente": contar(ens, "ambiente"),
        "por_pretriagem": contar(ens, "pretriagem"),
        "por_mes_de_entrada": dict(sorted(collections.Counter((e.get("data_entrada") or "")[:7] for e in ens).items())),
    }
    peg_linhas = 0
    for f in arquivos("ambientes/pegadas/*.jsonl"):
        with open(f, encoding="utf-8") as h:
            peg_linhas += sum(1 for l in h if l.strip())
    r["pegadas"] = {"arquivos": len(arquivos("ambientes/pegadas/*.jsonl")), "itens_vistos": peg_linhas}
    r["alcance"]["olhado"].append("entrada/EN-*.json e ambientes/pegadas/*.jsonl (contagem)")
    r["alcance"]["fora"].append("o bruto fora do Git (D-045) e o wiki local")

    # Ambientes e Recortes
    ams = json_dir("ambientes/AM-*.json")
    via = collections.Counter()
    for m in ams:
        v = (m.get("via_protocolo") or "(sem via)").split(":")[0].strip()
        via[v] += 1
    r["ambientes"] = {
        "total": len(ams),
        "por_estado_monitoramento": contar(ams, "estado_monitoramento"),
        "por_estado_escavacao": contar(ams, "estado_escavacao"),
        "por_via": dict(via.most_common()),
        "por_tipo": contar(ams, "tipo"),
        "calculado_dos_recortes_e_da_agenda": estado_ambientes.contagem(estado_ambientes.calcular(Path(RAIZ))),
    }
    rcs = json_dir("ambientes/recortes/*.json")
    inf = [numero(str(x.get("total_informado"))) for x in rcs]
    vis = [numero(str(x.get("total_visto"))) for x in rcs]
    r["recortes"] = {
        "total": len(rcs),
        "por_estado": contar(rcs, "estado"),
        "por_ambiente": contar(rcs, "ambiente"),
        "soma_total_informado": sum(x for x in inf if x is not None),
        "soma_total_visto": sum(x for x in vis if x is not None),
        "sem_total_informado": sum(1 for x in inf if x is None),
    }
    r["consultas"] = len(arquivos("ambientes/consultas/*.json"))
    try:
        rot = ler("ambientes/rotinas.json")
        r["rotinas"] = {"versao": rot.get("versao"), "chaves": list(rot.keys())[:20]}
    except Exception as e:  # noqa: BLE001
        r["rotinas"] = {"erro": str(e)}

    # Grafo
    nos = ler("grafo/nos.json")
    ar = ler("grafo/arestas.json")
    r["grafo"] = {
        "versao_regra": nos.get("versao_regra"),
        "nos": len(nos.get("nos", [])),
        "arestas": len(ar.get("arestas", [])),
        "nos_por_tipo": contar(nos.get("nos", []), "tipo"),
        "arestas_por_estado": contar(ar.get("arestas", []), "estado"),
    }

    # Logs
    linhas = []
    for f in arquivos("trilhas/logs/*.jsonl"):
        with open(f, encoding="utf-8") as h:
            for l in h:
                l = l.strip()
                if l:
                    try:
                        linhas.append(json.loads(l))
                    except json.JSONDecodeError:
                        pass
    soma = medida.somar_logs(linhas)
    pa = soma["por_agente"]
    juntar = {}
    for m in medida.PRODUCAO:
        for k, v in pa.get(m, {}).items():
            j = juntar.setdefault(k, {"execucoes": 0, "tokens": 0, "chamadas": 0, "modelos": set()})
            j["execucoes"] += v["execucoes"]
            j["tokens"] += v["tokens"]
            j["chamadas"] += v["chamadas"]
            j["modelos"] |= set(v["modelos"])

    def fechar(t):
        return {k: {**v, "modelos": sorted(v["modelos"])} for k, v in sorted(t.items(), key=lambda x: -x[1]["tokens"])}

    teste = pa.get("teste", {})
    teste_familia = collections.Counter()
    for d in linhas:
        if medida.classificar(d) == "teste" and isinstance(d.get("tokens"), int):
            teste_familia["gemini" if "gemini" in str(d.get("modelo", "")) else "claude"] += d["tokens"]
    por_fonte = collections.Counter(d.get("fonte_do_registro", "(sem campo)") for d in linhas)
    r["logs"] = {
        "linhas": len(linhas),
        "regra_da_medida": f"{medida.VERSAO} (scripts/medida.py): produção = lote novo de agente + retomada + consumo próprio; agregado do curador, workflow, não medido, 0, hook e teste de modelo à parte",
        "por_fonte_do_registro": dict(por_fonte.most_common()),
        "por_medida": soma["por_medida"],
        "producao_por_agente_habilidade": fechar(juntar),
        "producao_total_tokens": soma["producao_tokens"],
        "producao_total_chamadas": soma["producao_chamadas"],
        "teste_de_modelo_por_agente_habilidade": teste,
        "teste_total_tokens": sum(v["tokens"] for v in teste.values()),
        "teste_tokens_por_familia": dict(teste_familia),
        "workflow_outra_conta_nao_somada": pa.get("workflow", {}),
        "workflow_total_tokens": soma["por_medida"].get("workflow", {}).get("tokens", 0),
        "agregados_do_curador_nao_somados": pa.get("agregado", {}),
        "agregados_do_curador_total_tokens": soma["por_medida"].get("agregado", {}).get("tokens", 0),
        "primeira_data": min((str(d.get("data_hora", ""))[:10] for d in linhas if d.get("data_hora")), default=None),
        "ultima_data": max((str(d.get("data_hora", ""))[:10] for d in linhas if d.get("data_hora")), default=None),
    }
    r["alcance"]["olhado"].append("trilhas/logs/*.jsonl (todas as linhas)")
    r["logs"]["gerado_em"] = __import__("datetime").datetime.now().isoformat(timespec="minutes")
    r["alcance"]["fora"].append("tokens da conversa principal (não registrados por linha; só os pp da tabela) e o consumo do Gemini (contador próprio do K-125)")

    # Checklist: Semana da conta e horas
    with open(os.path.join(RAIZ, CHECKLIST), encoding="utf-8") as h:
        ck = h.read()
    sem = medida.linhas_semana(Path(RAIZ) / CHECKLIST)
    pp = collections.defaultdict(float)
    estimados = [{"semana": l["semana"], "frente": l["frente"], "cartao": l["cartao"], "pp": l["celula"],
                  "pp_estimado": l["pp_estimado"]} for l in sem if l["pp_estimado"] is not None]
    for l in sem:
        if l["pp"] is not None:
            pp[(l["semana"], l["frente"])] += l["pp"]
    r["semana_da_conta"] = {
        "leitor": f"{medida.VERSAO} (scripts/medida.py), o mesmo do relatorio_dia.py",
        "linhas": len(sem),
        "linhas_sem_pp_medido": sum(1 for l in sem if l["pp"] is None),
        "linhas_com_pp_ilegivel": [l["celula"] for l in sem if l["ilegivel"]],
        "pp_estimados_nao_somados": estimados,
        "pp_por_semana_e_frente": {f"{s} | {fr}": round(v, 2) for (s, fr), v in pp.items()},
        "pp_por_frente": {fr: round(sum(v for (s2, f2), v in pp.items() if f2 == fr), 2) for fr in sorted({f for _, f in pp})},
    }
    r["horas_de_vicente"] = tabela_md(ck, "| Semana | Revisões (h)")
    r["alcance"]["olhado"].append(f"{CHECKLIST}: tabelas 'Semana da conta' e 'Horas de Vicente'")

    # Gatilho da fase 2 (Fundação, l. 676-679): só os dados; a avaliação é do relatório
    cl1 = next((c for c in json_dir("acervo/clb/*.json") if c.get("id") == "CL-0001"), {})
    r["gatilho_fase2_dados"] = {
        "1_caso_piloto_do_bruto_a_ficha": {"CL-0001_estado": cl1.get("estado"), "ficha": cl1.get("ficha")},
        "2_horas_reais_4_semanas": {"semanas_com_linha": len(r["horas_de_vicente"]),
                                     "valores": [l.get("Revisões (h)") for l in r["horas_de_vicente"]]},
        "3_decisoes_degrau_2": "sem campo no acervo; conferir no §5.4 e nas decisões (licença, aviso de privacidade, canal com o titular)",
    }

    out = os.path.join(RAIZ, a.saida)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "dados.json"), "w", encoding="utf-8") as h:
        json.dump(r, h, ensure_ascii=False, indent=2)
        h.write("\n")
    print(f"{VERSAO}: {len(props)} Proposições, {len(evs)} Evidências, {len(ens)} Entradas, {peg_linhas} pegadas, "
          f"{len(ams)} ambientes, {len(rcs)} Recortes, {len(fal)} Faltas; tokens de produção {r['logs']['producao_total_tokens']}; "
          f"gravado em {a.saida}/dados.json")


if __name__ == "__main__":
    sys.exit(main())
