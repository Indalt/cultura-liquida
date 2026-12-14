"""As partes sem IA da rotina com IA (bloco 10b, camada 2; K-113; D-050, D-053). A rotina do Claude Code
(na assinatura de Vicente) roda estes passos e chama os agentes só onde a habilidade pede IA.

A chave (D-058; O3 do Sprint 2): `preparar` só prepara lote com a leitura em bruto ligada em
`ambientes/rotinas-ia/rotinas.json` (`leitura_em_bruto.ligada` da rotina do Claude; `--rotina gemini` para a
do workflow do Gemini, que fica como estava). Desligada, para sem gravar nada. A configuração fica pronta e testada com dados de exemplo; ligar é mudar esse campo.

Subcomandos:
  preparar --rotulo R [--lote N]    escolhe o lote pela fila (`fila_ia.py`, regra fila-ia-0.1: as faixas 1 a
                                    3, o caju como termo e como insumo, primeiro; D-031), lê o texto das
                                    fontes (`ler_fonte.py`, pasta temporária, fora do Git) e escreve o pedido
                                    ao avaliador (extrair-evidencia) na pasta temporária; grava
                                    `trilhas/rotina-ia/R/lote.json`. Sem --lote, o tamanho vem do registro
                                    (`lote_rotina_ia`, calculado por `dimensionar`). A fonte longa (mais páginas
                                    que `fonte_longa.paginas_por_parte`) sai do lote e vai a
                                    `trilhas/rotina-ia/R/fontes-longas.json`, com as partes e quantos lotes pede.
  preparar --rotulo R --longa EN    um lote só da fonte longa, dividida em partes (`<tmp>/<EN>.parte-k.txt`),
                                    lidas uma por vez (insumos 75 e 132).
  dimensionar [--gravar|--conferir] o tamanho do lote e o número de lotes por rodada, calculados do custo
                                    medido (insumo 132) e do teto da D-050 (20% da semana), na conversão em pp
                                    do registro (`orcamento`); grava ou confere `lote_rotina_ia`.
  medir --rotulo R --execucoes EX,EX
                                    a medida da rodada (insumos 132, 38 e 127): soma os tokens e chamadas dos
                                    agentes pelos logs, converte em pp, diz o que ficou sem medida (a sessão
                                    da rotina na nuvem) e grava `trilhas/rotina-ia/R/medida.json` e a linha
                                    de log da sessão (`registrar_log.py`, fonte "rotina").
  enviar                            envia a ramificação da rotina com IA ao GitHub, só se ela for
                                    `claude/rotina-ia-*`; no main ou noutra ramificação, recusa (insumo 126;
                                    a junção ao main é do portão da camada 2).
  filtrar --rotulo R                separa a Entrada com Evidência de outra CLB (fica para a conversa; D-039).
                                    A Entrada com pessoa citada por rótulo (`voz.rotulo_pessoa`) segue para a
                                    gravação com `gravar_extracao.py --sem-tabela`: código provisório por
                                    Entrada, nenhum nome; a tabela código → nome segue fora do Git e fora da
                                    nuvem (D-021; K-110) e `ligar_pessoas.py` faz a ligação na máquina local
                                    (insumo 128, regra R-PES-PROVISORIO; rotina-ia-0.5).
  amostra --rotulo R                lista o que o lote gravou e sorteia a amostra da segunda leitura só
                                    entre isso (`sortear_amostra.py --lote R --universo`, regra amostra-0.3,
                                    semente gravada; insumo 70) e escreve o pedido ao auditor. Sem mudanças
                                    por gravar, o lote é o que a ramificação mudou desde o main.
  reler --rotulo R                  relê as fontes do lote já proposto (rotina da segunda leitura, D-055).
  fechar --rotulo R --execucao EX --auditor EX --veredito V
                                    grava `trilhas/rotina-ia/R/segunda-leitura.json` (o que o portão da
                                    camada 2 confere) e o relatório do lote (`fila_curadoria.py`).
A pasta temporária é `$CL_FONTES_TMP` (padrão do `localizar_trecho.py`); a de trabalho do lote fica nela,
em `<tmp>/rotina-ia/R/`. Nada de texto de fonte no Git.

Uso:
    python scripts/rotina_ia.py preparar --rotulo RIA-2026-11-13 [--lote 15]
    python scripts/rotina_ia.py filtrar --rotulo RIA-2026-11-13
    python scripts/rotina_ia.py amostra --rotulo RIA-2026-11-13
    python scripts/rotina_ia.py fechar --rotulo RIA-2026-11-13 --execucao EX-50100 --auditor EX-50101 --veredito serve
    python scripts/rotina_ia.py dimensionar --conferir
    python scripts/rotina_ia.py medir --rotulo RIA-2026-11-13 --execucoes EX-100000,EX-100001
    python scripts/rotina_ia.py enviar
Os subcomandos aceitam `--raiz <pasta>` (padrão: o repositório) para os casos de teste com dados de exemplo;
`preparar --textos <pasta>` usa textos já lidos (`<EN>.txt`) no lugar do `ler_fonte.py`, sem rede.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comum import RAIZ, carregar_valores  # noqa: E402

VERSAO = "rotina-ia-0.5"
VERSAO_DIMENSIONAR = "dimensionar-0.1"
PY = sys.executable
S = Path(__file__).resolve().parent
RAIZ_RIA = RAIZ  # a árvore em que a rotina lê a fila e grava a trilha (outra só nos casos de teste)
MARCA_PAGINA = re.compile(r"\[\[p\. (\d+)\]\]")
RAMO_DA_ROTINA = re.compile(r"^claude/rotina-ia-[\w.-]+$")


class SemLote(Exception):
    """Nem um lote cabe no teto (insumo 132): a rotina não roda, em vez de rodar um lote menor que o medido."""


def tmp() -> Path:
    return Path(os.environ.get("CL_FONTES_TMP") or Path(tempfile.gettempdir()) / "cultura-liquida" / "fontes")


def trabalho(rotulo: str) -> Path:
    p = tmp() / "rotina-ia" / rotulo
    p.mkdir(parents=True, exist_ok=True)
    return p


def trilha(rotulo: str) -> Path:
    p = RAIZ_RIA / "trilhas" / "rotina-ia" / rotulo
    p.mkdir(parents=True, exist_ok=True)
    return p


def rodar(*cmd: str) -> subprocess.CompletedProcess:
    r = subprocess.run([PY, *cmd], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
    print((r.stdout or "")[-3000:], (r.stderr or "")[-1500:], sep="\n")
    return r


PEDIDO_AVALIADOR = """# Pedido ao avaliador — rotina com IA (K-113), lote {rotulo}

Habilidade: extrair-evidencia (leia `.claude/skills/extrair-evidencia/SKILL.md` antes de tudo). Modelo: o
da rodada (`ambientes/rotinas-ia/rotinas.json`; K-115a, D-054). Teto: 45 chamadas, contadas como o harness conta; perto do teto,
grave o que tiver, junte, valide e devolva.

Entradas do lote (cada uma em `entrada/<EN>.json`): {ids}.
O texto lido de cada fonte está em `{tmp}/<EN>.txt` (marca `[[p. n]]` por página) e o manifesto em
`{tmp}/lote-{rotulo}.json`; a Entrada sem texto (erro no manifesto) fica em quarentena, sem Evidência.
Leia só por `grep -n` e faixas de linhas. Não leia `acervo/` além do que a habilidade pede, nem `trilhas/`. Sem web.

Para cada Evidência, rode
`{py} scripts/localizar_trecho.py localizar --fonte <arquivo> --trecho "<texto exato>" --saida {trab}/trechos/<EN>-<n>.json`
com `<arquivo>` = o campo `arquivo` da Entrada no manifesto (o `.pdf` ou o `.html` lido), **nunca o `.txt`**: o `.txt`
traz as marcas `[[p. n]]` e o hash dele não bate com o do manifesto (a gravação reprova; rodada de 13/11). Leia o `.txt`
para achar o trecho, e localize no `arquivo`. O Trecho vale pelo arquivo do script, nunca pelo texto que você escreve.
Texto que é página de verificação de navegador ("Verificando seu navegador", captcha) não é fonte: a Entrada vai à
quarentena, sem Evidência (anti-robô nunca se contorna). Pessoa citada só por rótulo local
(`voz.rotulo_pessoa`), nunca pelo nome.

Grave um arquivo pequeno por Entrada em `{trab}/itens/<EN>.json` (um objeto do formato abaixo) e, no fim,
`{py} scripts/juntar_saida.py {trab}/itens --saida {trab}/saida-avaliador.json --chave entradas --base {trab}/base.json`.
Formato de cada Entrada (o do bloco 7):
{{"entrada": "EN-nnnn", "estado": "aceito" | "quarentena",
 "valencias": {{"lastro": 0 a 2, "trecho_localizado": 0 a 2, "voz": 0 ou 1, "versao_regra": "valencias-0.1", "criterio_em_falta": []}},
 "sustenta_aviso_saude_politica": true | false,
 "fonte": {{"titulo": "...", "tipo_documento": "...", "ano": "...", "instituicao": "...", "tipo_evidencia": "...", "perspectiva": "...", "deriva_de": "..."}},
 "evidencias": [{{"arquivo_trecho": "{trab}/trechos/EN-nnnn-1.json", "chave": "<tema>|<valor curto>", "atributo": "...", "valor": "...",
   "periodo_referido": "...", "sentido": "a favor" | "divergente", "voz": {{"tipo": "...", "papel": "..."}},
   "lugares": {{"pratica": null, "publicacao": null, "pesquisa": null}},
   "criterio_pratica_cultural": null, "sustenta_aviso_saude_politica": false}}]}}
Domínios (escala `escala_valencias` de `esquemas/valores-provisorios.json`, valencias-0.1): `voz` só 0 ou 1;
`criterio_em_falta` só com os nomes `"lastro"`, `"trecho_localizado"` e `"voz"` (os que ficaram em 0), sem texto livre;
o motivo vai ao log. Entrada sem texto lido: os três em 0, estado "quarentena", `criterio_em_falta` com os três.
A Evidência de outra CLB (outro termo; D-039) leva `"clb": "outra: <termo>"` e fica para o cartão de lista.

Validação (tem de passar): `{py} scripts/gravar_extracao.py {trab}/saida-avaliador.json --execucao EX-0000 --simular --manifestos {tmp} --sem-tabela`.
Termine com o resultado da validação e o bloco LOG (agente avaliador, habilidade extrair-evidencia, decisões por Entrada, alcance).
"""

PEDIDO_AUDITOR = """# Pedido ao auditor — segunda leitura da rotina com IA (K-113), lote {rotulo}

Habilidade: conferir-fato (olhar mecânico; quem produz não confere; D-026). Modelo: o da rodada (`ambientes/rotinas-ia/rotinas.json`; D-054). Teto: 30 chamadas.
Leia: a amostra `{amostra}` (semente e itens sorteados entre o que o lote gravou; regra amostra-0.3), o que o lote gravou nesta
rodada (a lista em `{trab}/gravado.txt`, feita por script, e os arquivos novos de `acervo/` que ela aponta) e, fora da amostra,
todo item marcado "sustenta aviso, saúde ou política" (D-038). Para cada Trecho lido, confira contra o arquivo lido
da fonte (o campo `arquivo` da Entrada em `{tmp}/lote-{rotulo}.json`, o `.pdf` ou o `.html`; nunca o `.txt`):
`{py} scripts/localizar_trecho.py conferir <TR.json> --fonte <arquivo>`
e a leitura fiel (a Evidência diz o que o trecho diz; negação e sentido contrário). Sem web.
Devolva em `{trab}/auditor.json`: {{"veredito": "serve" | "serve com ressalvas" | "não serve", "achados": [...],
"lidos": [ids]}} (achados no formato de `esquemas/achado-verificacao.schema.json`) e termine com o bloco LOG
(agente auditor, habilidade conferir-fato, alcance: o que leu e o que ficou fora).
"""


AGREGADORES = {"AM-0022": "https://oasisbr.ibict.br/vufind/api/v1/record"}


def original_do_agregador(en: dict) -> str | None:
    """O Oasisbr é agregador (insumo 116), e a página do registro pede verificação de navegador (ficha do
    AM-0022; nunca se contorna). O link do texto vem pela API do VuFind (a via da ficha): o primeiro `urls`
    do registro, no repositório de origem. Sem link, a Entrada vai pela página (e fica sem texto)."""
    from _coleta import Cliente  # noqa: E402
    rid = en.get("identificador", "").split(":", 1)[-1]
    if not rid:
        return None
    try:
        resp = Cliente().pedir(f"{AGREGADORES[en['ambiente']]}?id={rid}&field[]=urls")
        urls = (resp.json().get("records") or [{}])[0].get("urls") or []
    except Exception as e:  # noqa: BLE001
        print(f"{en['id']}: API do agregador sem resposta ({e})")
        return None
    return urls[0]["url"] if urls else None


def leitura_ligada(raiz: Path, chave: str = "claude") -> tuple[bool, str]:
    """A chave da leitura em bruto (D-058; O3): o campo `leitura_em_bruto` da rotina (`chave`) em
    `ambientes/rotinas-ia/rotinas.json`. Sem a rotina ou sem o campo, desligada."""
    arq = raiz / "ambientes" / "rotinas-ia" / "rotinas.json"
    try:
        rot = next(x for x in json.loads(arq.read_text(encoding="utf-8"))["rotinas"] if x.get("chave") == chave)
    except (OSError, ValueError, KeyError, StopIteration):
        return False, f"sem a rotina {chave} em {arq.name}"
    ch = rot.get("leitura_em_bruto") or {}
    return bool(ch.get("ligada")), ch.get("porque", "")


def valor(nome: str) -> dict:
    return carregar_valores()["valores"][nome]["valor"]


def paginas(texto: str) -> int:
    """O número de páginas pelas marcas `[[p. n]]` do `ler_fonte.py` (0: texto sem marca, como a página HTML)."""
    return max((int(n) for n in MARCA_PAGINA.findall(texto)), default=0)


def partes(texto: str, por_parte: int) -> list[list[int]]:
    """As faixas de páginas [primeira, última] em que a fonte se divide, de até `por_parte` páginas cada
    (insumos 75 e 132). Texto sem marca de página não se divide: lista vazia (lido inteiro)."""
    n = paginas(texto)
    return [[i, min(i + por_parte - 1, n)] for i in range(1, n + 1, por_parte)] if n else []


def recortar(texto: str, primeira: int, ultima: int) -> str:
    """O texto das páginas [primeira, última], com as marcas `[[p. n]]` (a página continua a de origem)."""
    marcas = [(int(m.group(1)), m.start()) for m in MARCA_PAGINA.finditer(texto)]
    ini = next(pos for n, pos in marcas if n == primeira)
    fim = next((pos for n, pos in marcas if n == ultima + 1), len(texto))
    return texto[ini:fim]


def usar_textos(rotulo: str, ids: list[str], pasta: Path) -> None:
    """Dados de exemplo (testes): copia `<EN>.txt` já lidos para a pasta temporária e escreve o manifesto no
    formato do `ler_fonte.py`, sem rede."""
    itens = []
    for en in ids:
        src = pasta / f"{en}.txt"
        it = {"id": en, "pagina": None, "pdf": None, "tipo": "exemplo", "paginas": 0, "caracteres": 0,
              "hash_texto": None, "arquivo": None, "erro": None, "via": "texto de exemplo"}
        if src.exists():
            txt = src.read_text(encoding="utf-8")
            shutil.copyfile(src, tmp() / src.name)
            it.update(paginas=paginas(txt), caracteres=len(txt), arquivo=(tmp() / src.name).as_posix())
        else:
            it["erro"] = "sem texto de exemplo"
        itens.append(it)
    (tmp() / f"lote-{rotulo}.json").write_text(json.dumps({"lote": rotulo, "versao": f"{VERSAO} (exemplo)", "itens": itens},
                                                           ensure_ascii=False, indent=2), encoding="utf-8")


def preparar(a) -> int:
    ligada, porque = leitura_ligada(RAIZ_RIA, a.rotina)
    if not ligada:
        print(f"{VERSAO}: chave da leitura em bruto desligada (D-058; ambientes/rotinas-ia/rotinas.json, "
              f"leitura_em_bruto): nenhum lote preparado. {porque}".strip())
        return 1
    import fila_ia
    tmp().mkdir(parents=True, exist_ok=True)
    tamanho = a.lote or int(valor("lote_rotina_ia")["lote"])
    por_parte = int(valor("fonte_longa")["paginas_por_parte"])
    lote = trilha(a.rotulo) / "lote.json"
    if a.longa:
        en = json.loads((RAIZ_RIA / "entrada" / f"{a.longa}.json").read_text(encoding="utf-8"))
        if en.get("estado") != "bruto":
            print(f"{a.longa} não está em bruto ({en.get('estado')}): nada a fazer")
            return 1
        escolha = [{"id": a.longa, "faixa": None, "ambiente": en.get("ambiente"), "motivo": "fonte longa, lote só dela (insumo 75)"}]
        na_fila = None
    else:
        toda = fila_ia.fila(RAIZ_RIA)
        escolha, na_fila = toda[:tamanho], len(toda)
    ids = [x["id"] for x in escolha]
    if not ids:
        lote.write_text(json.dumps({"versao_regra": fila_ia.VERSAO, "na_fila": 0, "lote": []}) + "\n", encoding="utf-8")
        print("fila vazia: nada a fazer nesta rodada")
        return 0
    (trabalho(a.rotulo) / "inicio.txt").write_text(datetime.now().astimezone().isoformat(timespec="seconds"), encoding="utf-8")
    if a.textos:
        usar_textos(a.rotulo, ids, Path(a.textos))
        codigo = 0
    else:
        codigo = ler_fontes(a.rotulo, ids).returncode
    # a fonte longa sai do lote comum e pede lotes só dela, por partes (insumos 75 e 132)
    longas, divididas = [], {}
    for en_id in ids:
        txt = tmp() / f"{en_id}.txt"
        texto = txt.read_text(encoding="utf-8", errors="replace") if txt.exists() else ""
        ps = partes(texto, por_parte)
        if a.longa:
            for k, (p1, p2) in enumerate(ps, 1):
                (tmp() / f"{en_id}.parte-{k}.txt").write_text(recortar(texto, p1, p2), encoding="utf-8")
            divididas[en_id] = ps
        elif len(ps) > 1:
            longas.append({"entrada": en_id, "paginas": paginas(texto), "partes": ps, "lotes": len(ps),
                           "como": f"rotina_ia.py preparar --rotulo <R> --longa {en_id}"})
    fora = {x["entrada"] for x in longas}
    escolha = [x for x in escolha if x["id"] not in fora]
    ids = [x["id"] for x in escolha]
    lote.write_text(json.dumps({"versao_regra": fila_ia.VERSAO, "rotina": VERSAO, "na_fila": na_fila, "lote": escolha,
                                "fora_por_fonte_longa": sorted(fora)}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if longas:
        (trilha(a.rotulo) / "fontes-longas.json").write_text(json.dumps(
            {"versao_regra": VERSAO, "paginas_por_parte": por_parte,
             "regra": "a fonte com mais páginas que paginas_por_parte sai do lote comum (fica em bruto, na fila) e se lê "
                      "num lote só dela, uma parte por lote (registro de valores, fonte_longa; insumos 75 e 132)",
             "entradas": longas}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if not ids:
        print(f"{VERSAO}: o lote só tinha fonte longa ({', '.join(sorted(fora))}): leia-a com --longa")
        return 0
    t = trabalho(a.rotulo)
    (t / "itens").mkdir(exist_ok=True)
    (t / "trechos").mkdir(exist_ok=True)
    (t / "base.json").write_text(json.dumps({"lote": a.rotulo}) + "\n", encoding="utf-8")
    pedido = t / "pedido-avaliador.md"
    texto_pedido = PEDIDO_AVALIADOR.format(rotulo=a.rotulo, ids=", ".join(ids), tmp=tmp().as_posix(),
                                           trab=t.as_posix(), py=Path(PY).as_posix())
    for en_id, ps in divididas.items():
        texto_pedido += PEDIDO_PARTES.format(en=en_id, n=len(ps), por_parte=por_parte, tmp=tmp().as_posix(),
                                             lista=", ".join(f"`{en_id}.parte-{k}.txt` (p. {p1} a {p2})"
                                                             for k, (p1, p2) in enumerate(ps, 1)))
    pedido.write_text(texto_pedido, encoding="utf-8")
    print(f"{VERSAO}: lote {a.rotulo} com {len(ids)} Entrada(s) ({', '.join(ids)})"
          + (f"; fonte longa à parte: {', '.join(sorted(fora))}" if fora else "")
          + f"; pedido ao avaliador em {pedido.as_posix()}")
    return codigo


PEDIDO_PARTES = """
## Fonte longa: {en}, em {n} partes (insumos 75 e 132)
A fonte não cabe num lote: está dividida em partes de até {por_parte} páginas, em `{tmp}`: {lista}.
Leia uma parte por vez, na ordem, e grave os itens de cada parte antes de abrir a seguinte; a página citada é a
da marca `[[p. n]]` (a de origem). O Trecho se localiza no `arquivo` do manifesto, como sempre. Perto do teto,
grave o que tiver e diga no LOG as partes que ficaram sem leitura: a Entrada segue em bruto para a rodada seguinte.
"""


def dimensionar_lote(teto_semana_pp: float, sessao_pp: float, pp_por_100mil: float, avaliador_tokens: int,
                     avaliador_chamadas: int, entradas_medidas: int, auditor_tokens: int,
                     teto_chamadas_avaliador: int) -> dict:
    """O tamanho do lote (n) e os lotes por rodada (L) que mais Entradas leem dentro do teto (insumo 132):
    - tokens disponíveis = (teto da semana − a sessão) ÷ pp por 100 mil × 100 mil;
    - custo de um lote = n × (tokens do avaliador por Entrada, o maior medido) + o auditor (por lote: ele lê a amostra);
    - n não passa do que o teto de chamadas do avaliador deixa (chamadas por Entrada medidas);
    - escolhe-se o n com mais Entradas por rodada (n × L); no empate, o n maior (menos segundas leituras)."""
    disponiveis = math.floor((teto_semana_pp - sessao_pp) / pp_por_100mil * 100_000)
    por_entrada = avaliador_tokens / entradas_medidas
    n_max = math.floor(teto_chamadas_avaliador * entradas_medidas / avaliador_chamadas)
    melhor = None
    for n in range(1, n_max + 1):
        custo = n * por_entrada + auditor_tokens
        lotes = math.floor(disponiveis / custo) if disponiveis > 0 else 0
        chave = (n * lotes, n)
        if lotes and (melhor is None or chave > melhor[0]):
            melhor = (chave, n, lotes, custo)
    if melhor is None:
        raise SemLote(f"nem um lote cabe: {max(disponiveis, 0)} tokens disponíveis para a rodada, e um lote de 1 Entrada "
                      f"custa {math.ceil(por_entrada + auditor_tokens)} (D-050; insumo 132)")
    _, n, lotes, custo = melhor
    return {"lote": n, "lotes_por_rodada": lotes, "entradas_por_rodada": n * lotes,
            "tokens_previstos": math.ceil(lotes * custo), "tokens_disponiveis": disponiveis,
            "tokens_por_entrada_avaliador": round(por_entrada), "lote_maximo_pelas_chamadas": n_max}


def dimensionar(a) -> int:
    reg = carregar_valores()["valores"]
    orc, lr = reg["orcamento"]["valor"], reg["lote_rotina_ia"]
    m = lr["medido"]
    try:
        d = dimensionar_lote(teto_semana_pp=m["teto_semana_pp"], sessao_pp=orc["conversa_principal_pp"],
                             pp_por_100mil=orc["pp_por_100mil_tokens"], avaliador_tokens=m["avaliador_tokens"],
                             avaliador_chamadas=m["avaliador_chamadas"], entradas_medidas=m["entradas_medidas"],
                             auditor_tokens=m["auditor_tokens"], teto_chamadas_avaliador=m["teto_chamadas_avaliador"])
    except SemLote as e:
        print(f"{VERSAO_DIMENSIONAR}: {e}")
        return 1
    print(json.dumps(d, ensure_ascii=False, indent=1))
    calc = {"lote": d["lote"], "lotes_por_rodada": d["lotes_por_rodada"]}
    gravado = {k: lr["valor"].get(k) for k in calc}
    if a.conferir:
        if calc != gravado:
            print(f"{VERSAO_DIMENSIONAR}: não bate: o registro diz {gravado}, o cálculo dá {calc}")
            return 1
        print(f"{VERSAO_DIMENSIONAR}: bate ({d['lote']} Entradas por lote, {d['lotes_por_rodada']} lote(s) por rodada)")
    if a.gravar:
        arq = RAIZ / "esquemas" / "valores-provisorios.json"
        tudo = json.loads(arq.read_text(encoding="utf-8"))
        tudo["valores"]["lote_rotina_ia"]["valor"].update(calc, entradas_por_rodada=d["entradas_por_rodada"],
                                                          tokens_previstos=d["tokens_previstos"],
                                                          tokens_disponiveis=d["tokens_disponiveis"])
        arq.write_text(json.dumps(tudo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{VERSAO_DIMENSIONAR}: gravado em lote_rotina_ia")
    return 0


def medir(a) -> int:
    """A medida da rodada (insumos 132, 38 e 127): o que os agentes informaram, em tokens e em pp, e o que
    ficou sem medida, dito. A linha de log é da sessão da rotina (fonte "rotina", tokens null com o motivo)."""
    import registrar_log as rl
    orc = valor("orcamento")
    ids = [x.strip() for x in a.execucoes.split(",") if x.strip()]
    achados = {}
    for arq in sorted(rl.PASTA_LOGS.glob("*.jsonl")):
        for linha in arq.read_text(encoding="utf-8").splitlines():
            try:
                e = json.loads(linha)
            except ValueError:
                continue
            if e.get("id") in ids:
                achados[e["id"]] = e
    faltam = [i for i in ids if i not in achados]
    tokens = sum(int(e.get("tokens") or 0) for e in achados.values())
    chamadas = sum(int(e.get("chamadas") or 0) for e in achados.values())
    pp = round(tokens / 100_000 * orc["pp_por_100mil_tokens"], 2)
    ini_arq = trabalho(a.rotulo) / "inicio.txt"
    inicio = ini_arq.read_text(encoding="utf-8").strip() if ini_arq.exists() else None
    agora = datetime.now().astimezone()
    duracao = round((agora - datetime.fromisoformat(inicio)).total_seconds()) if inicio else None
    if duracao is not None and duracao < 0:  # relógio fora: sem duração, dito na medida
        duracao = None
    sessao = {"estado": "sem medida", "estimativa_pp": orc["conversa_principal_pp"],
              "porque": "a sessão da rotina na nuvem não informa o próprio consumo e a linha de uso do hook não a vê "
                        "(insumos 38 e 127); a estimativa é a da conversa principal no registro (orcamento)"}
    med = {"versao_regra": VERSAO, "lote": a.rotulo, "execucoes": ids, "sem_log": faltam,
           "tokens_agentes": tokens, "chamadas_agentes": chamadas, "pp_agentes": pp,
           "pp_rodada_estimado": round(pp + orc["conversa_principal_pp"], 2), "sessao": sessao,
           "inicio": inicio, "fim": agora.isoformat(timespec="seconds"), "duracao_s": duracao,
           "conversao": f"{orc['pp_por_100mil_tokens']} pp por 100 mil tokens (registro de valores, orcamento)"}
    (trilha(a.rotulo) / "medida.json").write_text(json.dumps(med, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    e = rl.preparar({"agente": "rotina-ia", "habilidade": "rodada da rotina com IA", "versao_harness": "n/a",
                     "entrada_ref": f"rotina com IA, lote {a.rotulo} (trilhas/rotina-ia/{a.rotulo}/medida.json)",
                     "acoes": [f"scripts/rotina_ia.py medir ({VERSAO})"],
                     "resultados": [f"agentes: {tokens} tokens e {chamadas} chamadas ({pp} pp), pelas Execuções {', '.join(ids)}",
                                    f"rodada estimada em {med['pp_rodada_estimado']} pp com a sessão (sem medida)"],
                     "decisoes": [], "tokens": None, "chamadas": None,
                     "motivo_sem_consumo": "a sessão da rotina na nuvem não informa o próprio consumo (insumos 38 e 127)",
                     "duracao_s": duracao, "erros": [f"sem log: {x}" for x in faltam], "fonte_do_registro": "rotina",
                     "alcance": {"olhado": [f"logs em {rl.PASTA_LOGS.name}/ das Execuções {', '.join(ids)}"],
                                 "fora": ["o consumo da própria sessão da rotina e a leitura da conta em pp"]}})
    erros = rl.conferir(e)
    if erros:
        print("REPROVA: a linha da sessão não foi gravada: " + "; ".join(erros))
        return 1
    destino = rl.gravar(e)
    print(f"{VERSAO}: medida do lote {a.rotulo}: {tokens} tokens dos agentes ({pp} pp); sessão sem medida; "
          f"log {e['id']} em {destino.name}")
    return 0


def enviar(a) -> int:
    """Envia a ramificação da rotina com IA, só se ela for claude/rotina-ia-* (insumo 126)."""
    repo = Path(a.repo) if a.repo else RAIZ
    r = subprocess.run(["git", "branch", "--show-current"], cwd=repo, capture_output=True, text=True, encoding="utf-8")
    ramo = r.stdout.strip()
    if not RAMO_DA_ROTINA.match(ramo):
        print(f"{VERSAO}: envio recusado: a ramificação '{ramo or '(nenhuma)'}' não é claude/rotina-ia-*; a rotina com "
              "IA propõe só na ramificação própria e quem junta ao main é o portão da camada 2 (D-038; insumo 126)")
        return 1
    env = dict(os.environ, CL_GRAVADOR="rotina-ia")  # o gancho pre-push confere de novo
    r = subprocess.run(["git", "push", "-u", "origin", f"HEAD:refs/heads/{ramo}"], cwd=repo, env=env)
    return r.returncode


def ler_fontes(rotulo: str, ids: list[str]) -> subprocess.CompletedProcess:
    """Lê o texto das fontes das Entradas (ler_fonte.py) na pasta temporária, fora do Git."""
    diretas, originais = [], []
    for en_id in ids:
        en = json.loads((RAIZ / "entrada" / f"{en_id}.json").read_text(encoding="utf-8"))
        url = original_do_agregador(en) if en.get("ambiente") in AGREGADORES else None
        if url:
            originais += ["--url", f"{en_id}={url}"]
        else:
            diretas.append(en_id)
    args = ["--rotulo", rotulo] + (["--entrada", ",".join(diretas)] if diretas else []) + originais
    return rodar(str(S / "ler_fonte.py"), *args)


def reler(a) -> int:
    """Na rotina da segunda leitura (D-055): relê as fontes do lote já proposto (o texto não vai ao Git)."""
    ids = [x["id"] for x in json.loads((trilha(a.rotulo) / "lote.json").read_text(encoding="utf-8"))["lote"]]
    r = ler_fontes(a.rotulo, ids)
    trabalho(a.rotulo)
    print(f"{VERSAO}: fontes do lote {a.rotulo} relidas ({len(ids)} Entrada(s)) em {tmp().as_posix()}")
    return r.returncode


def filtrar(a) -> int:
    t = trabalho(a.rotulo)
    arq = t / "saida-avaliador.json"
    s = json.loads(arq.read_text(encoding="utf-8"))
    fica, outra = [], []
    for en in s.get("entradas", []):
        evs = en.get("evidencias", [])
        # Pessoa citada por rótulo (insumo 128, regra R-PES-PROVISORIO em clv02/regras/REGRAS.md): a Entrada segue
        # para a gravação com `--sem-tabela` (código provisório por Entrada, sem nome); a ligação à tabela local
        # fica para `ligar_pessoas.py`, na máquina de Vicente. Não fica mais em bruto à espera da conversa.
        # Evidência de outra CLB (D-039): não entra na CLB do lote; a Entrada fica para a conversa, que grava com
        # `--clb` na CLB candidata e manda o detalhe de povo nomeado à pasta local (D-043, 3; rodada de 13/11)
        if any(str(ev.get("clb", "")).startswith("outra") for ev in evs):
            outra.append(en["entrada"])
        else:
            fica.append(en)
    com_pessoa = [en["entrada"] for en in fica
                  if any((ev.get("voz") or {}).get("rotulo_pessoa") for ev in en.get("evidencias", []))]
    s["entradas"] = fica
    (t / "saida-filtrada.json").write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (trilha(a.rotulo) / "fora-pessoa-citada.json").write_text(json.dumps(
        {"versao_regra": VERSAO, "motivo": "pessoa citada por rótulo: grava com código provisório (--sem-tabela, "
         "R-PES-PROVISORIO); a ligação à tabela código → nome fica para ligar_pessoas.py, fora do Git e fora da nuvem",
         "entradas": [], "com_pessoa_provisoria": com_pessoa,
         "outra_clb": outra, "motivo_outra_clb": "Evidência de outra CLB (D-039): a conversa grava com --clb e manda o "
         "detalhe de povo nomeado à pasta local (D-043, 3)"}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    print(f"{VERSAO}: {len(fica)} Entrada(s) seguem para a gravação ({len(com_pessoa)} com pessoa citada, código "
          f"provisório); {len(outra)} ficam para a conversa ({', '.join(outra) or '-'})")
    print(f"gravar: {Path(PY).as_posix()} scripts/gravar_extracao.py {(t / 'saida-filtrada.json').as_posix()} --execucao <EX do avaliador> "
          f"--manifestos {tmp().as_posix()} --sem-tabela")
    return 0


def amostra(a) -> int:
    t = trabalho(a.rotulo)
    # o que o lote gravou (o executor do Gemini não tem git; K-125): arquivos mudados ou novos do acervo e de entrada/
    g = subprocess.run(["git", "status", "--porcelain", "-uall"], cwd=RAIZ_RIA, capture_output=True, text=True, encoding="utf-8")
    gravado = [x[3:] for x in g.stdout.splitlines() if x[3:].startswith(("acervo/", "entrada/"))]
    if not gravado:  # proposta já enviada (rotina da segunda leitura, D-055): o que a ramificação mudou desde o main
        g = subprocess.run(["git", "diff", "--name-only", "origin/main...HEAD"], cwd=RAIZ_RIA, capture_output=True,
                           text=True, encoding="utf-8")
        gravado = [x for x in g.stdout.splitlines() if x.startswith(("acervo/", "entrada/"))]
    (t / "gravado.txt").write_text("\n".join(gravado) + "\n", encoding="utf-8")
    # a amostra audita só este lote (amostra-0.3; insumo 70): o universo é o que ele gravou
    r = rodar(str(S / "sortear_amostra.py"), "--raiz", str(RAIZ_RIA), "--gravar", "--lote", a.rotulo,
              "--universo", str(t / "gravado.txt"))
    if r.returncode:
        return 1
    novo = RAIZ_RIA / "trilhas" / "amostras" / f"{date.today().isoformat()}_amostra-{a.rotulo}.json"
    am = novo.relative_to(RAIZ_RIA).as_posix()
    (t / "amostra.txt").write_text(am + "\n", encoding="utf-8")
    pedido = t / "pedido-auditor.md"
    pedido.write_text(PEDIDO_AUDITOR.format(rotulo=a.rotulo, amostra=am, tmp=tmp().as_posix(), trab=t.as_posix(), py=Path(PY).as_posix()),
                      encoding="utf-8")
    print(f"{VERSAO}: amostra {am}; pedido ao auditor em {pedido.as_posix()}")
    return 0


def fechar(a) -> int:
    t = trabalho(a.rotulo)
    am = (t / "amostra.txt").read_text(encoding="utf-8").strip()
    aud = json.loads((t / "auditor.json").read_text(encoding="utf-8")) if (t / "auditor.json").exists() else {}
    veredito = aud.get("veredito") or a.veredito
    sl = {"versao_regra": VERSAO, "lote": a.rotulo, "execucao_avaliador": a.execucao, "execucao_auditor": a.auditor,
          "veredito": veredito, "amostra": am, "achados": aud.get("achados", []), "lidos": aud.get("lidos", [])}
    (trilha(a.rotulo) / "segunda-leitura.json").write_text(json.dumps(sl, ensure_ascii=False, indent=1) + "\n",
                                                           encoding="utf-8")
    if RAIZ_RIA == RAIZ:
        rodar(str(S / "fila_curadoria.py"), "--execucao", a.execucao, "--saida", str(trilha(a.rotulo) / "relatorio.md"))
    print(f"{VERSAO}: segunda leitura gravada (veredito: {veredito})")
    return 0


def main() -> int:
    global RAIZ_RIA
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("preparar")
    p.add_argument("--rotulo", required=True)
    p.add_argument("--lote", type=int, help="tamanho do lote (padrão: lote_rotina_ia do registro)")
    p.add_argument("--longa", help="um lote só desta Entrada de fonte longa, por partes")
    p.add_argument("--rotina", default="claude", help="a rotina de ambientes/rotinas-ia/rotinas.json (chave) cuja leitura em bruto vale")
    p.add_argument("--textos", help="textos já lidos (<EN>.txt), sem rede: dados de exemplo dos testes")
    for nome in ("filtrar", "amostra", "reler"):
        sub.add_parser(nome).add_argument("--rotulo", required=True)
    f = sub.add_parser("fechar")
    f.add_argument("--rotulo", required=True)
    f.add_argument("--execucao", required=True)
    f.add_argument("--auditor", required=True)
    f.add_argument("--veredito", default="")
    d = sub.add_parser("dimensionar")
    d.add_argument("--gravar", action="store_true")
    d.add_argument("--conferir", action="store_true")
    m = sub.add_parser("medir")
    m.add_argument("--rotulo", required=True)
    m.add_argument("--execucoes", required=True, help="as Execuções dos agentes da rodada (EX,EX)")
    e = sub.add_parser("enviar")
    e.add_argument("--repo", help="a cópia do repositório (padrão: esta)")
    for x in (p, f, m) + tuple(sub.choices[n] for n in ("filtrar", "amostra", "reler")):
        x.add_argument("--raiz", help="outra árvore (só nos casos de teste)")
    a = ap.parse_args()
    if getattr(a, "raiz", None):
        RAIZ_RIA = Path(a.raiz).resolve()
    return {"preparar": preparar, "filtrar": filtrar, "amostra": amostra, "fechar": fechar, "reler": reler,
            "dimensionar": dimensionar, "medir": medir, "enviar": enviar}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
