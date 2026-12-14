# Trilhas do Cultura Líquida: o que o CLV02 resolveu e o que segue aberto

Lista de tudo o que impedia o Cultura Líquida de ficar pronto: o backlog (`trilhas/insumos-planejamento.md`), a
reunião do K-004 (`trilhas/planejamento/rodadas/2026-11-27_K-004/reuniao.md`), o Sprint 2 (`sprint-2.md`), os
cartões abertos do quadro (`trilhas/planejamento/quadro.md`) e as pastas de `trilhas/`. Cada linha diz o estado e
a prova. As decisões tomadas pelo precedente do projeto estão em `clv02/decisoes/` (uma por frente, mais
`juncao.md`), com o trecho de onde cada uma vem.

**Como provar tudo de uma vez:** `python scripts/rodar_testes.py` (a suíte inteira, com os casos novos em
`testes/clv02-*/`) e `python scripts/trava_testes.py` (a trava dos casos em ordem).

**Limites do CLV02, que valem para todas as linhas:** nada rodou com IA paga; as agendas seguem desligadas
(commit c737699e); o repositório original `indalt/cultura-liquida` não foi tocado; nenhum caso travado foi
mudado ou tirado (pela D-059, isso só com a confirmação de Vicente); nenhum dado da base foi apagado.

**Os cinco motivos de uma linha ficar aberta:** (a) gasta IA paga; (b) pede a confirmação de Vicente na trava,
pela regra dele (D-059); (c) depende de uma configuração do GitHub que só o dono do repositório liga; (d) é
trabalho de sprint ou módulo futuro, que não impede a coleta verificada (D-062: item do backlog só entra quando
impede um objetivo); (e) é obrigação legal, que não se decide por precedente.

## 1. O backlog: os 38 itens abertos depois da limpeza de 20/11 (e os juntados a eles)

| Item | Frente | Estado | Prova | O que falta e por quê |
|---|---|---|---|---|
| insumo 58 | achar | em parte | `python3 scripts/pretriagem.py --raiz testes/clv02-achar/raiz --avaliar --consulta CO-0001 --titulo 'O cajueiro do quintal' --resumo '' --regra 0.2` | Ligar a 0.2 no recorte (scripts/recorte.py, fora desta frente) e reavaliar as pegadas: o caso travado de testes/coleta/casos.json espera '(pretriagem-0.1)' e não se muda sem a confirmação de Vicente. LCC e cardanol entram quando forem forma de um Termo registrado. |
| insumo 140 (com 21, 57 e 103) | achar | resolvido no CLV02 | `python3 scripts/alcance_consultas.py --consulta CO-0002 && python3 scripts/detectar_clb.py --raiz testes/clv02-achar/raiz --conferir crivichaça` | — |
| insumo 141 (com 93) | achar | em parte | `python3 scripts/montar_grafo.py --clb CL-0001 --comparar && python3 scripts/custo_por_parte.py --por habilidade` | A ordem do gesto (arestas) e a redação da ficha ficam com a leitura; o X diverge porque as listas de Proposições dos Insumos estão incompletas; bytes por token é valor provisório sem medida (calibrar quando a rotina com IA rodar); o custo ainda não aparece junto de cada resultado nem por CLB. |
| insumos 143 e 144 | achar | resolvido no CLV02 | `python3 scripts/tensoes_formais.py --raiz testes/clv02-achar/raiz --falhar; python3 scripts/tensoes_formais.py --raiz testes/clv02-achar/raiz-situada --falhar` | — |
| insumo 148 | achar | resolvido no CLV02 | `python3 scripts/levantar_habilidades.py && python3 scripts/preparar_extracao.py --conferir-valencias && python3 scripts/abonar_termo.py --forma mocororó --falhar` | — |
| insumo 61 | casa | resolvido no CLV02 | `python3 scripts/issue_link.py --evento testes/clv02-casa/issue/evento-ok.json --executar --simular --raiz testes/coleta/raiz` | — |
| insumo 62 | casa | resolvido no CLV02 | casos em `testes/clv02-casa/casos.json` | — |
| insumo 94 (K-127, lote 6) | casa | resolvido no CLV02 | `python3 trilhas/2026-11-20_K-127/inventario.py --conferir` | — |
| insumo 145 | casa | resolvido no CLV02 | `python3 testes/clv02-casa/conferir_glossario.py GLOSSARIO.md` | — |
| insumo 146 | casa | em parte | casos em `testes/clv02-casa/casos.json` | Pontos da crítica que nenhuma fonte oficial confere ficaram sem mudança: o vocabulário interno pesado para o educador, a sugestão de modelo de termo de consentimento e o tempo de 7 minutos; pedem a reescrita do kit para o educador, outro trabalho. |
| insumo 147 | casa | resolvido no CLV02 | casos em `testes/clv02-casa/casos.json` | — |
| insumo 49 | coleta | resolvido no CLV02 | `python3 scripts/rodar_testes.py | grep 'clv02-coleta: retirad'; python3 scripts/rodar_testes.py | grep 'clv02-coleta: barreira'; python3 scripts/deduplicar.py --conferir` | — |
| insumo 55 (com 45) | coleta | resolvido no CLV02 | `python3 scripts/rodar_testes.py | grep 'clv02-coleta: Falta de busca'; python3 scripts/faltas_busca.py --conferir; python3 scripts/validar_acervo.py` | — |
| insumo 69 | coleta | em parte | `python3 scripts/rodar_testes.py | grep 'clv02-coleta: caracteres trocados'; python3 scripts/localizar_trecho.py varrer` | TR-0070 e TR-0071 (já no acervo, achados pelo varrer) seguem 'localizado' contra texto trocado: pedem a transcrição marcada com o link da imagem da página e uma Falta nova, que ficam para a rotina com leitura de imagem. |
| insumo 68 (com 130) | coleta | resolvido no CLV02 | `python3 scripts/rodar_testes.py | grep 'clv02-coleta: leitura'` | — |
| insumo 52 | coleta | resolvido no CLV02 | `python3 scripts/rodar_testes.py | grep 'clv02-coleta: termos de uso'` | — |
| insumo 53 | regras | resolvido no CLV02 | `python3 scripts/conferir_normas_triagem.py && python3 scripts/medir_triagem_fixa.py --conferir clv02/regras/medida-triagem-fixa.json` | — |
| insumo 67 | regras | resolvido no CLV02 | `python3 scripts/triagem_fixa.py testes/clv02-regras/triagem/registro-alcool-modo.json --portao` | — |
| insumo 87 (com 66, 90, 124) | regras | resolvido no CLV02 | `python3 scripts/triagem_fixa.py testes/clv02-regras/triagem/registro-ct-indios.json && python3 scripts/conferir_guias.py acervo/faltas .claude/skills/triagem-juridica/exemplos/falta-ct-guia-real.json` | — |
| insumo 77 | regras | resolvido no CLV02 | casos em `testes/clv02-regras/casos.json` | — |
| insumo 128 | regras | resolvido no CLV02 | casos em `testes/clv02-regras/casos.json` | — |
| insumo 97 | regras | em parte | `python3 scripts/clb_sem_termo.py clv02/regras/declaracao-contexto-outra-clb.json` | gravar 'sem termo' no acervo pede a marca na Proposição e na conta de μ e λ (lacuna L-SEMTERMO-1); a PR-0412 segue na CL-0001 no acervo |
| insumo 123 | regras | resolvido no CLV02 | `! python3 scripts/validar_acervo.py --raiz testes/clv02-regras/acervo-divergente && python3 scripts/validar_acervo.py` | — |
| insumo 112 (com 109) | regras | resolvido no CLV02 | casos em `testes/clv02-regras/casos.json` | — |
| Insumo 46 | relatórios | resolvido no CLV02 | `python3 scripts/conferir_execucoes.py` | — |
| Insumo 63 | relatórios | resolvido no CLV02 | `python3 scripts/rodar_testes.py` | — |
| Insumo 111 | relatórios | resolvido no CLV02 | `python3 testes/clv02-relatorios/teste_ramificacao.py` | — |
| Insumo 137 | relatórios | resolvido no CLV02 | `python3 scripts/estado_ambientes.py` | — |
| Insumo 136 (com 15 e 43) | relatórios | em parte | `python3 scripts/medida.py logs` | Sem calibração entre o número do Workflow e o do Agent; o consumo próprio do curador nas linhas antigas não se recupera sem editar log. |
| Insumo 139 | relatórios | resolvido no CLV02 | `python3 scripts/medida.py conferir-leitores` | — |
| Logs com tokens 0 que querem dizer não medido (K-004 Bloco 3) | relatórios | resolvido no CLV02 | `python3 scripts/validar.py log trilhas/logs/2026-12-14_curador.jsonl` | — |
| Descontinuação formal do orcamento.py (6 casos da trava) | relatórios | aberto | — | Confirmação de Vicente para mudar ou tirar os 6 casos do orcamento.py na trava. |
| insumo 70 | rotinas | resolvido no CLV02 | casos em `testes/clv02-rotinas/casos.json` | — |
| insumo 129 | rotinas | resolvido no CLV02 | `python3 testes/clv02-rotinas/teste_rotinas_ia.py faixa-camada2 && ! python3 testes/clv02-rotinas/teste_rotinas_ia.py erro-faixa-da-camada1` | — |
| insumo 126 (com 113) | rotinas | em parte | casos em `testes/clv02-rotinas/casos.json` | A proteção do main por regra do GitHub (ruleset ou proteção de ramificação que barre o envio direto da identidade usada pela rotina na nuvem) não é possível daqui: é configuração do repositório no GitHub, de quem o administra. Sem ela, uma sessão da rotina na nuvem que não siga o roteiro (sem core.hooksPath, sem rotina_ia.py enviar) ainda consegue enviar ao main; o vigia (rotina-ia-vigia.yml) continua avisando depois. |
| insumo 104 | rotinas | em parte | `python3 testes/clv02-rotinas/teste_rotinas_ia.py agenda-aviso && python3 testes/clv02-rotinas/teste_rotinas_ia.py agenda-desligada && python3 scripts/manutencao.py --olhar agenda` | A documentação não define o que conta como atividade nem se o commit do próprio workflow conta; a regra conta só os commits de pessoa (a leitura mais cautelosa) e fica provisória até a experiência mostrar se o GitHub desliga um schedule com só commits de rotina. |
| insumo 101 | rotinas | resolvido no CLV02 | `python3 testes/clv02-rotinas/teste_rotinas_ia.py cadencia-regra && python3 scripts/calibrar_cadencia.py --conferir && ! python3 testes/clv02-rotinas/teste_rotinas_ia.py erro-cadencia-desatualizada` | — |
| insumo 135 | rotinas | resolvido no CLV02 | `python3 testes/clv02-rotinas/teste_rotinas_ia.py vistoria-na-rotina` | — |
| insumo 132 (com 38, 127 e 75) | rotinas | em parte | casos em `testes/clv02-rotinas/casos.json` | A sessão da rotina na nuvem não informa o próprio consumo (insumos 38 e 127) e não há conversão medida de tokens para a janela de 5 h: a medida diz os tokens dos agentes e marca a sessão como sem medida, com a estimativa do registro. O lote é provisório até a primeira rodada medida. |
| O3 do Sprint 2 | rotinas | em parte | `python3 testes/clv02-rotinas/teste_rotinas_ia.py rotina-exemplo && ! python3 testes/clv02-rotinas/teste_rotinas_ia.py erro-chave-desligada` | Não rodou com IA (fora do alcance desta frente). A chave fica desligada até a fila do K-004 (D-058; O1 e O2 do Sprint 2 abertos); ligar é mudar leitura_em_bruto.ligada para true. O estado do gatilho da rotina na conta da nuvem não foi conferido daqui, e a rodada de prova (log, portão, junção, relatório do dia) só existe depois de ligada. |
| insumo 105 | — | resolvido antes do CLV02 | K-127, lote 3: `python scripts/checar_cabecalhos.py` | — |

Conta do backlog: dos 38 itens abertos, 29 estão resolvidos com prova (28 no CLV02; o 105 antes) e 9 em parte.
Além deles, o 67 e os logs com 0 (Bloco 3) foram resolvidos no CLV02, o O3 do Sprint 2 está em parte e a
descontinuação do `orcamento.py` segue aberta (motivo b). O que falta em cada linha em parte cai num dos motivos:
58 (b, o caso travado da pré-triagem espera "pretriagem-0.1"), 69 (a, transcrição de imagem de página), 97 (d, a
marca "sem termo" na conta de μ e λ), 104 (a regra é provisória até se ver o GitHub desligar uma agenda), 126 (c,
a proteção do main), 132 e 136 (a, a primeira rodada medida), 141 (a, a ordem do gesto fica com a leitura), 146
(d, a reescrita do kit para o educador) e o O3 (a).

## 2. A reunião do K-004, bloco por bloco

| Bloco | Assunto | Estado | Prova ou motivo |
|---|---|---|---|
| 1 | Os fundamentos em aberto (3 [ABERTO] da D-061; insumos 143 e 144) | resolvido antes do CLV02 e no CLV02 | os três [ABERTO] fechados pela D-062 (`trilhas/decisoes/D-062.json`); 143 e 144 com `scripts/tensoes_formais.py` e os casos de `testes/clv02-achar/` |
| 2 | As regras que só Vicente dava (77, 87, 97, 112, 123, 128, 62, D-049, 94/135, D-058) | resolvido no CLV02, menos o 97 em parte | `clv02/regras/REGRAS.md`, `clv02/decisoes/regras.md`, `clv02/decisoes/juncao.md` (128 e D-058) e as linhas da seção 1 |
| 3 | A medida (`orcamento.py`, logs com 0, 132, 136, 139) | em parte | logs com 0 e 139 resolvidos; 132 e 136 esperam a primeira rodada medida (a); a descontinuação do `orcamento.py` espera a confirmação dos 6 casos na trava (b) |
| 4 | A fila dos 30 e as divergências restantes | resolvido no CLV02 | cada item com destino nesta lista (`clv02/decisoes/juncao.md`, O2) |
| 5 | Os estacionados K-125, K-115b, K-115c | aberto (a) | precisam de ensaios de modelo e de uma rodada paga; o estado salvo segue em `trilhas/2026-11-14_manutencao/retomar-K-125.md` e `testes/relatorio-modelos.md` |
| 6 | A 3ª passada do K-005 (números calibrados pela medida) | aberto (a) | `scripts/medida.py` dá o leitor único, mas os números só se calibram com rodadas medidas, que gastam IA |
| 7 | O K-006 (agente de melhorias) | aberto (d) | não impede a coleta verificada; destino: sprint futuro |
| 8 | Cartões novos e a volta do K-127 | resolvido no CLV02 | o lote 6 do K-127 (insumo 94) feito; os cartões abertos têm destino na seção 4 |
| 9 | Escrever a Fundação (V-01 a V-39 de `proxima-versao.md`) | aberto (a e d) | a escrita é o único bloco com agentes em escala (a v0.2 custou 1.227.342 tokens de agentes); pela D-062, "a escrita da Fundação vira um trabalho entre outros"; destino: sprint futuro |
| 10 | Conferir e fechar | aberto (d) | depende do bloco 9 |

## 3. O Sprint 2

| Objetivo | Estado | Prova ou motivo |
|---|---|---|
| O1: o [ABERTO] da D-058 decidido | resolvido no CLV02 | `clv02/decisoes/juncao.md`, O1: a fila montada e resolvida no que impede o O3 |
| O2: a fila pronta para liberar a leitura | resolvido no CLV02 | esta lista; os cinco da escala (70, 126, 128, 129, 132) consertados, com o 126 e o 132 em parte pelos motivos (c) e (a) |
| O3: a leitura em bruto roda na rotina | em parte (a) | configurado e testado (`testes/clv02-rotinas/`), com `leitura_em_bruto.ligada` em `false`; rodar a leitura de 2.544 Entradas gasta IA |

## 4. Os cartões abertos do quadro

| Cartão | Estado | Destino e motivo |
|---|---|---|
| K-004 | em parte | blocos na seção 2 |
| K-121 (campo de ação além do kit) | em parte | o programa das 5 aulas foi entregue antes; falta a leitura de Vicente, que o sprint não pede |
| K-127 (limpar e arrumar) | resolvido no CLV02 no que estava aberto | lote 6 (insumo 94) e o 135; `trilhas/2026-11-20_K-127/inventario.py --conferir` |
| K-125, K-115b, K-115c | aberto (a) | seção 2, bloco 5 |
| K-005 | aberto (a) | seção 2, bloco 6 |
| K-006 | aberto (d) | seção 2, bloco 7 |
| K-007 (gatilho da fase 2) | aberto (d) | pede 4 semanas medidas com a rotina ligada |
| K-008 (contribuição de outras pessoas) | aberto (d e e) | depois do K-007; envolve LGPD e consentimento |
| K-009 (revisão de essencialidade) | aberto (d) | depois das coletas e verificações da fase 1 |
| K-010 (decisões para publicar) | aberto (e) | Lei 13.123, licença do acervo, Res. CNS 510 e visibilidade são obrigação legal |
| K-117 a K-120 (legado, site público, grafo 4D, ilustrações) | aberto (d) | passos 3, 6, 7 e 8 do plano; o K-118 espera o K-010 |
| K-122 (fase 2) | aberto (d) | depois do K-007 |
| K-201, K-203 a K-206, K-208 (Faltas jurídicas a liberar) | aberto (e) | esperam a decisão de publicar (K-010) |
| K-207 (CLB candidatas de outro termo) | aberto (d) | baixa prioridade pelo próprio cartão; a fila existe em `trilhas/planejamento/clb-candidatas.md` |

## 5. As pastas de `trilhas/`

As pastas com data são o registro dos cartões concluídos (K-101 a K-113, K-115a, K-124, K-127 e os relatórios
do piloto) e das conversas que deram regra (lógica, acordo entre LLMs, manutenção). Não são pendências: são a
trilha, que não se limpa (D-059). O que delas ficou pendente está no backlog (seção 1). Duas trazem pendência
própria: `2026-11-14_manutencao/` guarda o estado do K-125 (aberto, motivo a) e `2026-11-14_piloto-outras-bebidas/`
é o K-126, encerrado sem execução pela D-061. Os insumos 91 e 131, que a limpeza de 20/11 manteve fora dos 30,
esperam a operação com IA (a): o 91 precisa dos Termos atestados com as variantes das fontes; o 131, da primeira
junção real da rotina com IA (o caminho da junção pelo portão foi construído e testado no CLV02).

## 6. A conta

Resolvido com prova: 29 dos 38 itens do backlog (mais o 67 e os logs com 0), os blocos 1, 2, 4 e 8 do K-004, o O1 e o O2 do Sprint 2 e o que
estava aberto do K-127. Em parte: 9 itens do backlog, o bloco 3 do K-004, o O3 e o K-121. Abertos: a
descontinuação do `orcamento.py` (b), os blocos 5, 6, 7, 9 e 10, e os cartões das seções 4 e 5 pelos motivos
dados. Nenhuma linha aberta ficou sem motivo.
