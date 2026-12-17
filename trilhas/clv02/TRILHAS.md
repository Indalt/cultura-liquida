# Trilhas do Cultura Líquida: o que o CLV02 resolveu e o que segue aberto

Lista de tudo o que impedia o Cultura Líquida de ficar pronto: o backlog (`trilhas/insumos-planejamento.md`), a
reunião do K-004 (`trilhas/planejamento/rodadas/2026-11-27_K-004/reuniao.md`), o Sprint 2 (`sprint-2.md`), os
cartões abertos do quadro (`trilhas/planejamento/quadro.md`) e as pastas de `trilhas/`. Cada linha diz o estado e
a prova. As decisões tomadas pelo precedente do projeto estão em `trilhas/clv02/decisoes/` (uma por frente, mais
`juncao.md`), com o trecho de onde cada uma vem.

**Como provar tudo de uma vez:** `python scripts/rodar_testes.py` (a suíte inteira, com os casos novos em
`testes/clv02-*/`) e `python scripts/trava_testes.py` (a trava dos casos em ordem).

**Limites do CLV02, que valem para todas as linhas:** nada rodou com IA paga e nenhuma Entrada foi lida; as
agendas seguem desligadas (commit c737699e); o repositório original `indalt/cultura-liquida` não foi tocado; nenhum
dado da base foi apagado; na segunda leva, 11 casos travados mudaram (o insumo 58 e a saída do `orcamento.py`), conferidos pelo orquestrador e confirmados por Vicente; no fechamento, mais um, o exemplo do teste de linguagem de método da Fundação, também confirmado por ele. As leituras e buscas com IA ficam para quando o projeto rodar pelo próprio
pipeline, como Vicente definiu em 14/12/2026.

**As duas levas:** a primeira (14/12) resolveu 29 dos 38 itens do backlog. A segunda (15/12), depois que Vicente
liberou tudo menos o gasto de IA com leituras, tratou os itens em parte, a saída do `orcamento.py`, os sprints
futuros e as questões legais, estas pela leitura das leis e das regras éticas do projeto e de fora dele
(`trilhas/clv02/decisoes/legal.md`, cada decisão com a lei, o artigo e o endereço oficial lido).

**Os motivos de uma linha ficar aberta ou em parte:** (a) gasta IA com leitura ou busca, que fica para o pipeline
do projeto; (b) pedia a confirmação de Vicente na trava (D-059), que ele deu em 14/12 para os 11 casos, e por isso nenhuma linha ficou; (c) depende de uma configuração do GitHub que só o
dono do repositório liga; (d) é trabalho que só faz sentido depois de a fase 1 rodar (D-062: item do backlog só
entra quando impede um objetivo); (e) pede um ato em nome de Vicente, como cadastro, consentimento, leitura de
termos num navegador ou a aprovação de um texto (a lista está em `trilhas/clv02/atos-do-curador.md`).

## 1. O backlog: os 38 itens abertos depois da limpeza de 20/11 (e os juntados a eles)

| Item | Frente | Estado | Prova | O que falta e por quê |
|---|---|---|---|---|
| insumo 58 | achar; trava (2ª leva) | resolvido no CLV02 | `python3 scripts/rodar_testes.py` (casos de `testes/clv02-trava/` e de `testes/coleta/`) | A regra pretriagem-0.2 está ligada no recorte e `scripts/reavaliar_pegadas.py` reabre as pegadas pela regra nova; os 11 casos travados que mudaram foram conferidos e confirmados por Vicente (`testes/confirmacoes-testes.jsonl`). Reabrir as pegadas reais pede o cache de metadados, que fica fora do Git, na máquina que roda a coleta. |
| insumo 140 (com 21, 57 e 103) | achar | resolvido no CLV02 | `python3 scripts/alcance_consultas.py --consulta CO-0002 && python3 scripts/detectar_clb.py --raiz testes/clv02-achar/raiz --conferir crivichaça` | — |
| insumo 141 (com 93) | achar; trava (2ª leva) | em parte | `python3 scripts/custo_por_parte.py --por clb` | O custo já sai por CLB e por Evidência. A ordem do gesto fica com a leitura; bytes por token segue valor provisório, porque calibrá-lo pede o par tokens de entrada × bytes enviados, que só a rotina com IA dá (a). |
| insumos 143 e 144 | achar | resolvido no CLV02 | `python3 scripts/tensoes_formais.py --raiz testes/clv02-achar/raiz --falhar; python3 scripts/tensoes_formais.py --raiz testes/clv02-achar/raiz-situada --falhar` | — |
| insumo 148 | achar | resolvido no CLV02 | `python3 scripts/levantar_habilidades.py && python3 scripts/preparar_extracao.py --conferir-valencias && python3 scripts/abonar_termo.py --forma mocororó --falhar` | — |
| insumo 61 | casa | resolvido no CLV02 | `python3 scripts/issue_link.py --evento testes/clv02-casa/issue/evento-ok.json --executar --simular --raiz testes/coleta/raiz` | — |
| insumo 62 | casa | resolvido no CLV02 | casos em `testes/clv02-casa/casos.json` | — |
| insumo 94 (K-127, lote 6) | casa | resolvido no CLV02 | `python3 trilhas/2026-11-20_K-127/inventario.py --conferir` | — |
| insumo 145 | casa | resolvido no CLV02 | `python3 testes/clv02-casa/conferir_glossario.py GLOSSARIO.md` | — |
| insumo 146 | casa; trava (2ª leva) | resolvido no CLV02 | `python3 testes/clv02-trava/conferir_kit_educador.py campo_de_acao/kit-fonte-primaria-cajuina.md` | O kit foi reescrito para o educador, com um modelo de termo de consentimento pela LGPD e o tempo tratado como valor provisório. O modelo de termo é sugestão e passa pela triagem jurídica do kit antes de qualquer publicação. |
| insumo 147 | casa | resolvido no CLV02 | casos em `testes/clv02-casa/casos.json` | — |
| insumo 49 | coleta | resolvido no CLV02 | `python3 scripts/rodar_testes.py | grep 'clv02-coleta: retirad'; python3 scripts/rodar_testes.py | grep 'clv02-coleta: barreira'; python3 scripts/deduplicar.py --conferir` | — |
| insumo 55 (com 45) | coleta | resolvido no CLV02 | `python3 scripts/rodar_testes.py | grep 'clv02-coleta: Falta de busca'; python3 scripts/faltas_busca.py --conferir; python3 scripts/validar_acervo.py` | — |
| insumo 69 | coleta | em parte | `python3 scripts/rodar_testes.py | grep 'clv02-coleta: caracteres trocados'; python3 scripts/localizar_trecho.py varrer` | TR-0070 e TR-0071 (já no acervo, achados pelo varrer) seguem 'localizado' contra texto trocado: pedem a transcrição marcada com o link da imagem da página e uma Falta nova, que ficam para a rotina com leitura de imagem. |
| insumo 68 (com 130) | coleta | resolvido no CLV02 | `python3 scripts/rodar_testes.py | grep 'clv02-coleta: leitura'` | — |
| insumo 52 | coleta | resolvido no CLV02 | `python3 scripts/rodar_testes.py | grep 'clv02-coleta: termos de uso'` | — |
| insumo 53 | regras | resolvido no CLV02 | `python3 scripts/conferir_normas_triagem.py && python3 scripts/medir_triagem_fixa.py --conferir regras/medida-triagem-fixa.json` | — |
| insumo 67 | regras | resolvido no CLV02 | `python3 scripts/triagem_fixa.py testes/clv02-regras/triagem/registro-alcool-modo.json --portao` | — |
| insumo 87 (com 66, 90, 124) | regras | resolvido no CLV02 | `python3 scripts/triagem_fixa.py testes/clv02-regras/triagem/registro-ct-indios.json && python3 scripts/conferir_guias.py acervo/faltas .claude/skills/triagem-juridica/exemplos/falta-ct-guia-real.json` | — |
| insumo 77 | regras | resolvido no CLV02 | casos em `testes/clv02-regras/casos.json` | — |
| insumo 128 | regras | resolvido no CLV02 | casos em `testes/clv02-regras/casos.json` | — |
| insumo 97 | regras; trava (2ª leva) | resolvido no CLV02 | `python3 scripts/clb_sem_termo.py regras/declaracao-contexto-outra-clb.json --conferir-marca && python3 scripts/calcular_mu_lambda.py --conferir --sem-grafo` | — (a marca 'sem termo' está no esquema da Proposição e na conta de μ e λ; a PR-0412 está marcada; a lacuna L-SEMTERMO-1 fechou) |
| insumo 123 | regras | resolvido no CLV02 | `! python3 scripts/validar_acervo.py --raiz testes/clv02-regras/acervo-divergente && python3 scripts/validar_acervo.py` | — |
| insumo 112 (com 109) | regras | resolvido no CLV02 | casos em `testes/clv02-regras/casos.json` | — |
| Insumo 46 | relatórios | resolvido no CLV02 | `python3 scripts/conferir_execucoes.py` | — |
| Insumo 63 | relatórios | resolvido no CLV02 | `python3 scripts/rodar_testes.py` | — |
| Insumo 111 | relatórios | resolvido no CLV02 | `python3 testes/clv02-relatorios/teste_ramificacao.py` | — |
| Insumo 137 | relatórios | resolvido no CLV02 | `python3 scripts/estado_ambientes.py` | — |
| Insumo 136 (com 15 e 43) | relatórios; trava (2ª leva) | resolvido no CLV02 | `python3 scripts/medida.py workflow-agent --conferir` | A razão entre o número do Workflow e o do Agent (1,131) vem de 4 pares nos logs, de um só agente e habilidade: é valor provisório, a recalibrar com pares novos. O consumo próprio do curador nas linhas antigas não se recupera sem editar log, e log não se edita. |
| Insumo 139 | relatórios | resolvido no CLV02 | `python3 scripts/medida.py conferir-leitores` | — |
| Logs com tokens 0 que querem dizer não medido (K-004 Bloco 3) | relatórios | resolvido no CLV02 | `python3 scripts/validar.py log trilhas/logs/2026-12-14_curador.jsonl` | — |
| Descontinuação formal do orcamento.py (6 casos da trava) | trava (2ª leva) | resolvido no CLV02 | `python3 testes/clv02-trava/conferir_sem_orcamento.py` | O script saiu do uso (fica no histórico do Git, como no K-127) e o leitor único é `scripts/medida.py`; os 11 casos travados que mudaram foram conferidos e confirmados por Vicente (`testes/confirmacoes-testes.jsonl`). |
| insumo 70 | rotinas | resolvido no CLV02 | casos em `testes/clv02-rotinas/casos.json` | — |
| insumo 129 | rotinas | resolvido no CLV02 | `python3 testes/clv02-rotinas/teste_rotinas_ia.py faixa-camada2 && ! python3 testes/clv02-rotinas/teste_rotinas_ia.py erro-faixa-da-camada1` | — |
| insumo 126 (com 113) | rotinas | em parte | casos em `testes/clv02-rotinas/casos.json` | A proteção do main por regra do GitHub (ruleset ou proteção de ramificação que barre o envio direto da identidade usada pela rotina na nuvem) não é possível daqui: é configuração do repositório no GitHub, de quem o administra. Sem ela, uma sessão da rotina na nuvem que não siga o roteiro (sem core.hooksPath, sem rotina_ia.py enviar) ainda consegue enviar ao main; o vigia (rotina-ia-vigia.yml) continua avisando depois. |
| insumo 104 | rotinas; trava (2ª leva) | em parte | `python3 scripts/manutencao.py --olhar agenda` | A documentação do GitHub não diz se o commit da própria rotina conta como atividade; a regra conta só os commits de pessoa (a leitura mais cautelosa) e fica provisória até se ver o GitHub desligar, ou não, uma agenda. |
| insumo 101 | rotinas | resolvido no CLV02 | `python3 testes/clv02-rotinas/teste_rotinas_ia.py cadencia-regra && python3 scripts/calibrar_cadencia.py --conferir && ! python3 testes/clv02-rotinas/teste_rotinas_ia.py erro-cadencia-desatualizada` | — |
| insumo 135 | rotinas | resolvido no CLV02 | `python3 testes/clv02-rotinas/teste_rotinas_ia.py vistoria-na-rotina` | — |
| insumo 132 (com 38, 127 e 75) | rotinas | em parte | casos em `testes/clv02-rotinas/casos.json` | A sessão da rotina na nuvem não informa o próprio consumo (insumos 38 e 127) e não há conversão medida de tokens para a janela de 5 h: a medida diz os tokens dos agentes e marca a sessão como sem medida, com a estimativa do registro. O lote é provisório até a primeira rodada medida. |
| O3 do Sprint 2 | rotinas | em parte | `python3 testes/clv02-rotinas/teste_rotinas_ia.py rotina-exemplo && ! python3 testes/clv02-rotinas/teste_rotinas_ia.py erro-chave-desligada` | Não rodou com IA (fora do alcance desta frente). A chave fica desligada até a fila do K-004 (D-058; O1 e O2 do Sprint 2 abertos); ligar é mudar leitura_em_bruto.ligada para true. O estado do gatilho da rotina na conta da nuvem não foi conferido daqui, e a rodada de prova (log, portão, junção, relatório do dia) só existe depois de ligada. |
| insumo 105 | — | resolvido antes do CLV02 | K-127, lote 3: `python scripts/checar_cabecalhos.py` | — |

Conta do backlog: dos 38 itens abertos, 33 estão resolvidos com prova (32 no CLV02; o 105 antes) e 5 em parte. Além
deles, o 67 e os logs com 0 (Bloco 3) e a saída do `orcamento.py` foram resolvidos no CLV02, e o O3 do Sprint 2 está
em parte. O que falta nos cinco em parte: 69 (a, transcrição de imagem de página), 104 (a regra é provisória até se
ver o GitHub desligar uma agenda), 126 (c, a proteção do main), 132 (a, a primeira rodada medida) e 141 (a, a ordem
do gesto e os bytes por token ficam com a leitura); o O3 é a própria leitura (a).

## 2. A reunião do K-004, bloco por bloco

| Bloco | Assunto | Estado | Prova ou motivo |
|---|---|---|---|
| 1 | Os fundamentos em aberto (3 [ABERTO] da D-061; insumos 143 e 144) | resolvido antes do CLV02 e no CLV02 | os três [ABERTO] fechados pela D-062 (`trilhas/decisoes/D-062.json`); 143 e 144 com `scripts/tensoes_formais.py` e os casos de `testes/clv02-achar/` |
| 2 | As regras que só Vicente dava (77, 87, 97, 112, 123, 128, 62, D-049, 94/135, D-058) | resolvido no CLV02, menos o 97 em parte | `regras/REGRAS.md`, `trilhas/clv02/decisoes/regras.md`, `trilhas/clv02/decisoes/juncao.md` (128 e D-058) e as linhas da seção 1 |
| 3 | A medida (`orcamento.py`, logs com 0, 132, 136, 139) | resolvido no CLV02, menos o 132 em parte | logs com 0, 136 e 139 resolvidos; o `orcamento.py` saiu do uso (`testes/clv02-trava/conferir_sem_orcamento.py`); o 132 espera a primeira rodada medida (a) |
| 4 | A fila dos 30 e as divergências restantes | resolvido no CLV02 | cada item com destino nesta lista (`trilhas/clv02/decisoes/juncao.md`, O2) |
| 5 | Os estacionados K-125, K-115b, K-115c | aberto (a) | precisam de ensaios de modelo e de uma rodada paga; o estado salvo segue em `trilhas/2026-11-14_manutencao/retomar-K-125.md` e `testes/relatorio-modelos.md` |
| 6 | A 3ª passada do K-005 (números calibrados pela medida) | em parte (a) | `python3 scripts/calibrar_numeros.py --conferir` calibra o que os logs já medem e diz o piso onde não há medida; falta a medida que separe a conversa principal dos agentes, que só vem com rodadas novas |
| 7 | O K-006 (agente de melhorias) | resolvido no CLV02 | `.claude/agents/melhorias.md` e as habilidades consolidar-para-planejamento, medir-custo, preparar-tarefa e triar-contribuicao; `python3 testes/clv02-planejamento/conferir_melhorias.py` |
| 8 | Cartões novos e a volta do K-127 | resolvido no CLV02 | o lote 6 do K-127 (insumo 94) feito; os cartões abertos têm destino na seção 4 |
| 9 | Escrever a Fundação (V-01 a V-39 de `proxima-versao.md`) | em parte (e) | a v0.3 está em `00_Fundacao_Cultura_Liquida.md`, com os V-01 a V-39 em `trilhas/2026-12-14_fundacao-v0.3/mapa-v.json`; as referências da `base.md` §7 foram conferidas só nos dados bibliográficos, e as não oficiais ficaram fora do apoio; falta a segunda verificação por outra ferramenta, prevista na pauta, e a leitura de Vicente |
| 10 | Conferir e fechar | em parte (e) | `scripts/checar_fundacao.py` com 0 achados e `scripts/comparar_anexos.py` com os anexos iguais; a aprovação é de Vicente, com a nota `trilhas/2026-12-14_fundacao-v0.3/leitura-vicente.md`; só depois dela o AGENTS.md passa a citar a v0.3 (V-34) |

## 3. O Sprint 2

| Objetivo | Estado | Prova ou motivo |
|---|---|---|
| O1: o [ABERTO] da D-058 decidido | resolvido no CLV02 | `trilhas/clv02/decisoes/juncao.md`, O1: a fila montada e resolvida no que impede o O3 |
| O2: a fila pronta para liberar a leitura | resolvido no CLV02 | esta lista; os cinco da escala (70, 126, 128, 129, 132) consertados, com o 126 e o 132 em parte pelos motivos (c) e (a) |
| O3: a leitura em bruto roda na rotina | em parte (a) | configurado e testado (`testes/clv02-rotinas/`), com `leitura_em_bruto.ligada` em `false`; rodar a leitura de 2.544 Entradas gasta IA |

## 4. Os cartões abertos do quadro

| Cartão | Estado | Prova, ou o que falta e por quê |
|---|---|---|
| K-004 | em parte | blocos na seção 2 |
| K-005 | em parte (a) | seção 2, bloco 6 |
| K-006 | resolvido no CLV02 | seção 2, bloco 7 |
| K-007 (gatilho da fase 2) | resolvido no CLV02 | `python3 scripts/gatilho_fase2.py --falhar` diz se a fase 2 pode abrir; hoje segue fechada, porque pede 4 semanas seguidas de horas medidas e as decisões legais gravadas |
| K-008 (contribuição de outras pessoas) | em parte (d) | a parte legal está feita (aviso de privacidade em `legal/aviso-de-privacidade.md`, consentimento conferido por `scripts/politica_publicacao.py contribuicao`) e a triagem por `scripts/triar_contribuicao.py`; os formulários e o quadro público abririam um canal que a fase 1 não tem |
| K-009 (revisão de essencialidade) | em parte (d) | `python3 scripts/essencialidade.py` monta a fila e o critério; a revisão vem depois das coletas da fase 1 |
| K-010 (decisões para publicar) | em parte (e) | `esquemas/politica-publicacao.json`, conferido por `scripts/politica_publicacao.py conferir`: só sai ficha marcada como publicada, dado pessoal e contexto de fala nunca saem, licença CC BY 4.0 como valor provisório; marcar uma ficha como publicada e confirmar a licença são atos de Vicente |
| K-117 (legado como ambiente) | em parte (a) | `scripts/legado.py`, testado com dados de exemplo; a pasta do legado não está no repositório, então a Etapa A roda na máquina que a tem, e a Etapa B é leitura com IA |
| K-118 (site público) | em parte (e) | `scripts/site_publico.py` gera e confere o site com a política real; hoje nenhuma ficha sai, porque a CL-0001 está em "ficha montada"; a hospedagem não foi feita, porque o AGENTS.md diz para não publicar site |
| K-119 (grafo 4D) | resolvido no CLV02 | `python3 scripts/vista_grafo.py --clb CL-0001 --saida /tmp/g.html && python3 scripts/vista_grafo.py --clb CL-0001 --conferir /tmp/g.html` |
| K-120 (ilustrações) | em parte | `scripts/ilustracoes.py` barra ilustração sem origem declarada; nenhuma ilustração real entrou e o desenho gerado dos dados da ficha não foi feito |
| K-121 (campo de ação além do kit) | em parte (e) | o programa das 5 aulas foi entregue antes; falta a leitura de Vicente |
| K-122 (fase 2: SKOS, TBX, PROV, Wikidata) | resolvido no CLV02 | `python3 scripts/exportar.py conferir --pasta grafo/exportacoes`; a ligação com a Wikidata é só o campo e a regra, e a busca fica para o pipeline |
| K-125, K-115b, K-115c | aberto (a) | seção 2, bloco 5 |
| K-127 (limpar e arrumar) | resolvido no CLV02 no que estava aberto | lote 6 (insumo 94) e o 135; `trilhas/2026-11-20_K-127/inventario.py --conferir` |
| K-201 (F-0003) | resolvido no CLV02 | a Falta foi liberada pela D-043 (3), agora imposta no código: Trecho acima de 500 caracteres, de Fonte sem autor ou marcado por Falta não liberada não sai (Lei 9.610/1998, art. 46) |
| K-203 (F-0024) | em parte (e) | o site retém os registros marcados; liberar pede o cadastro no SisGen (Lei 13.123/2015) e, se a origem for identificável, consentimento |
| K-204 (F-0025) | em parte (a) | a Fonte ganhou o campo de autores; falta preencher o autor de 34 Fontes, pela leitura da página de cada obra |
| K-205 (F-0032, LGPD) | resolvido no CLV02 | liberada com condições: no site a pessoa aparece só pelo papel, sem código nem os campos de contexto, e dado sensível não sai |
| K-206 (F-0033) | em parte (e) | a Falta fica mantida; publicar o detalhe pede consentimento do povo e cadastro no SisGen |
| K-207 (CLB candidatas de outro termo) | em parte (a) | `python3 scripts/fila_clb_candidatas.py --conferir`: a fila e o critério estão prontos; ver cada candidata é leitura e busca |
| K-208 (F-0034) | em parte (e) | o guia de liberação está feito; a página dos termos do Internet Archive só abre com JavaScript, então Vicente os lê no navegador |

## 5. As pastas de `trilhas/`

As pastas com data são o registro dos cartões concluídos (K-101 a K-113, K-115a, K-124, K-127 e os relatórios
do piloto) e das conversas que deram regra (lógica, acordo entre LLMs, manutenção). Não são pendências: são a
trilha, que não se limpa (D-059). O que delas ficou pendente está no backlog (seção 1). Duas trazem pendência
própria: `2026-11-14_manutencao/` guarda o estado do K-125 (aberto, motivo a) e `2026-11-14_piloto-outras-bebidas/`
é o K-126, encerrado sem execução pela D-061. Os insumos 91 e 131, que a limpeza de 20/11 manteve fora dos 30,
esperam a operação com IA (a): o 91 precisa dos Termos atestados com as variantes das fontes; o 131, da primeira
junção real da rotina com IA (o caminho da junção pelo portão foi construído e testado no CLV02).

## 6. A conta

Resolvido com prova: 33 dos 38 itens do backlog (mais o 67, os logs com 0 e a saída do `orcamento.py`), os blocos
1, 2, 3 (menos o 132), 4, 7 e 8 do K-004, o O1 e o O2 do Sprint 2, o que estava aberto do K-127 e os cartões
K-006, K-007, K-119, K-122, K-201 e K-205. Em parte: 5 itens do backlog, os blocos 6, 9 e 10, o O3 e os cartões da
seção 4 marcados assim. Abertos: o bloco 5 (K-125, K-115b e K-115c), que precisa de ensaios pagos de modelo. Cada
linha em parte ou aberta diz o motivo, e os motivos são só quatro: leitura com IA, o GitHub, depois da
fase 1, ou um ato de Vicente.
