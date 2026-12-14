# Passos das habilidades (levantar-habilidades-0.1)

| habilidade | passos | tem script | cita script ausente | comando no texto | pede leitura | execuções nos logs | tokens nos logs |
|---|---|---|---|---|---|---|---|
| conferir-fato | 9 | 1 | 0 | 2 | 6 | 23 | 1706290 |
| consulta | 6 | 0 | 0 | 0 | 6 | 1 | 51898 |
| escrever-secao-fundacao | 8 | 1 | 0 | 2 | 5 | 11 | 895134 |
| executar-brief | 14 | 6 | 0 | 0 | 8 | 20 | 6859879 |
| extrair-evidencia | 11 | 3 | 0 | 1 | 7 | 13 | 2175214 |
| ficha-de-acesso | 5 | 0 | 0 | 2 | 3 | 3 | 273890 |
| gerar-grafo | 6 | 0 | 0 | 0 | 6 | 6 | 630020 |
| guia-de-liberacao | 8 | 1 | 0 | 0 | 7 | 3 | 278283 |
| kit-fonte-primaria | 4 | 0 | 0 | 0 | 4 | 1 | 103960 |
| montar-ficha | 7 | 1 | 0 | 0 | 6 | 3 | 250865 |
| planejar-aulas | 6 | 3 | 0 | 1 | 2 | 3 | 283851 |
| registrar-decisao | 7 | 1 | 0 | 1 | 5 | 20 | 716661 |
| registrar-melhoria | 8 | 2 | 0 | 1 | 5 | 5 | 0 |
| registrar-termo | 7 | 3 | 0 | 0 | 4 | 5 | 353289 |
| triagem-juridica | 6 | 1 | 0 | 1 | 4 | 8 | 661817 |
| verificar-fundacao | 6 | 2 | 0 | 3 | 1 | 10 | 1080247 |

## conferir-fato

Teto e custo (da habilidade): - Chamadas: o teto informado pelo curador (15 a 20), com uma reservada para a validação. Ao chegar na penúltima, pare, valide e entregue o que tem. - Tokens estimados: 60 a 85 mil por lote de 5 a 6 itens em Sonnet 5.5 alto (medidos: C1 = 81.852 com 19 chamadas; C2 = 77.351 com 19).

- passo 1: pede leitura
- passo 2: pede leitura
- passo 3: comando no texto (curl -sL -A "Mozilla/5.0" <url> | iconv -f latin1 -t utf-8 | grep -n "Art. 46")
- passo 4: comando no texto (grep -n)
- passo 5: pede leitura
- passo 6: pede leitura
- passo 7: pede leitura
- passo 8: tem script (validar.py)
- passo 9: pede leitura

## consulta

Teto e custo (da habilidade): Teto de chamadas informado pelo curador por lote; ao chegar nele, grava o cursor e para. Estimativa a medir no caso-piloto (Sonnet 5.5 alto, a testar contra o Haiku 5.5).

- passo 1: pede leitura
- passo 2: pede leitura
- passo 3: pede leitura
- passo 4: pede leitura
- passo 5: pede leitura
- passo 6: pede leitura

## escrever-secao-fundacao

Teto e custo (da habilidade): Um grupo por chamada; até 40 turnos. Estimativa: 40 a 120 mil tokens por grupo em Opus 5.5 médio (a medir no Bloco 3).

- passo 1: comando no texto (grep -n "^## \|^### ", sed -n 'a,bp')
- passo 2: pede leitura
- passo 3: pede leitura
- passo 4: pede leitura
- passo 5: comando no texto (#### Pn)
- passo 6: pede leitura
- passo 7: tem script (checar_fundacao.py, comparar_anexos.py)
- passo 8: pede leitura

## executar-brief

Teto e custo (da habilidade): Em pontos percentuais (pp) do limite semanal da conta (D-040; brief, seção 0; registro, `orcamento`): o projeto até 60 pp por semana, somadas as três frentes; o desenvolvimento até 50; o planejamento o resto; a conta nunca acima de 90%. A folga da conversa é H = o menor entre (50 − o desenvolvimento

- passo 1: pede leitura
- passo 2: tem script (relatorio_dia.py, rodar_testes.py)
- passo 3: pede leitura
- passo 4: pede leitura
- passo 1: tem script (orcamento.py)
- passo 2: tem script (juntar_saida.py)
- passo 3: tem script (validar.py)
- passo 4: tem script (registrar_log.py)
- passo 5: pede leitura
- passo 6: pede leitura
- passo 7: tem script (procurar_dado_pessoal.py)
- passo 5: pede leitura
- passo 6: pede leitura
- passo 7: pede leitura

## extrair-evidencia

Teto e custo (da habilidade): Medido no piloto (logs, avaliador): 7 lotes, 1.212.590 tokens e 155 chamadas; de 126.968 a 212.245 tokens por lote de até 15 Entradas.

- passo 1: tem script (preparar_extracao.py)
- passo 2: pede leitura
- passo 3: comando no texto (automatica: true)
- passo 4: pede leitura
- passo 5: pede leitura
- passo 6: pede leitura
- passo 7: pede leitura
- passo 8: tem script (gravar_extracao.py, mencoes_incidentais.py)
- passo 9: tem script (nomes_provaveis.py)
- passo 10: pede leitura
- passo 11: pede leitura

## ficha-de-acesso

Teto e custo (da habilidade): Até 6 chamadas por ambiente. Estimativa: 15 a 30 mil tokens em Sonnet 5.5 alto (a testar contra o Haiku 5.5 no Passo 1).

- passo 1: comando no texto (grep -n "<nome>" 00_Fundacao_Cultura_Liquida.md)
- passo 2: pede leitura
- passo 3: comando no texto (curl -s -o /dev/null -w "%{http_code}")
- passo 4: pede leitura
- passo 5: pede leitura

## gerar-grafo

Teto e custo (da habilidade): Script; IA só para o que exige juízo. Medido no piloto (logs, arquivista): 1 execução, 104.796 tokens e 15 chamadas; o cálculo de μ e λ é por script, sem tokens.

- passo 1: pede leitura
- passo 2: pede leitura
- passo 3: pede leitura
- passo 4: pede leitura
- passo 5: pede leitura
- passo 6: pede leitura

## guia-de-liberacao

Teto e custo (da habilidade): Até 10 chamadas web por guia quando é preciso conferir algo novo; 0 quando as normas já estão conferidas. Estimativa: 20 a 50 mil tokens em Sonnet 5.5 alto (a medir no Passo 1).

- passo 0: pede leitura
- passo 1: pede leitura
- passo 2: pede leitura
- passo 3: pede leitura
- passo 4: pede leitura
- passo 5: pede leitura
- passo 6: pede leitura
- passo 7: tem script (validar.py)

## kit-fonte-primaria

Teto e custo (da habilidade): A medir.

- passo 1: pede leitura
- passo 2: pede leitura
- passo 3: pede leitura
- passo 4: pede leitura

## montar-ficha

Teto e custo (da habilidade): Medido no piloto (logs, arquivista): 1 execução (a ficha CL-0001), 111.618 tokens e 18 chamadas.

- passo 1: pede leitura
- passo 2: pede leitura
- passo 3: pede leitura
- passo 4: pede leitura
- passo 5: pede leitura
- passo 6: tem script (validar_acervo.py)
- passo 7: pede leitura

## planejar-aulas

Teto e custo (da habilidade): Uma chamada para o programa e o material e os primeiros blocos; outra para o resto, o kit, a conferência e a montagem (teto de 25 turnos do agente). Grave cada arquivo ao terminar.

- passo 1: pede leitura
- passo 2: tem script (montar_programa.py)
- passo 3: comando no texto (<!-- PR-nnnn -->)
- passo 4: tem script (montar_programa.py)
- passo 5: tem script (montar_programa.py)
- passo 6: pede leitura

## registrar-decisao

Teto e custo (da habilidade): Sem web e sem subagente. Custo só da sessão principal.

- passo 1: pede leitura
- passo 2: pede leitura
- passo 3: pede leitura
- passo 4: comando no texto (confirmada_por_vicente: true)
- passo 5: pede leitura
- passo 6: pede leitura
- passo 7: tem script (validar.py)

## registrar-melhoria

Teto e custo (da habilidade): Sem web e sem subagente. Custo só de quem anota; o script não usa IA.

- passo 1: comando no texto (grep -n)
- passo 2: pede leitura
- passo 3: pede leitura
- passo 4: pede leitura
- passo 5: pede leitura
- passo 6: tem script (registrar_melhoria.py)
- passo 7: tem script (registrar_melhoria.py)
- passo 8: pede leitura

## registrar-termo

Teto e custo (da habilidade): Medido no piloto (logs, arquivista): 3 execuções, 149.782 tokens e 32 chamadas; de 40.097 a 56.779 por execução.

- passo 1: tem script (abonar_termo.py)
- passo 2: pede leitura
- passo 3: pede leitura
- passo 4: pede leitura
- passo 5: tem script (gerar_termo.py)
- passo 6: tem script (mencoes_incidentais.py, validar_acervo.py)
- passo 7: pede leitura

## triagem-juridica

Teto e custo (da habilidade): Sem web quando as normas já estão conferidas (o normal). Até 5 chamadas para conferir uma norma faltante. Medido: 46.107 tokens e 9 chamadas na triagem da política de cópias (K-107); 82.949 tokens e 24 chamadas no parecer do K-124, com 13 consultas à web.

- passo 1: pede leitura
- passo 2: pede leitura
- passo 3: comando no texto (nivel: "não conferido")
- passo 4: pede leitura
- passo 5: pede leitura
- passo 6: tem script (validar.py)

## verificar-fundacao

Teto e custo (da habilidade): Leitura só por `grep -n` e faixas de linhas, nunca o arquivo inteiro. Até 3 passadas por grupo (uma por olhar). Estimativa: 30 a 60 mil tokens por passada em Sonnet 5.5 alto (a medir).

- passo 1: tem script (checar_fundacao.py, comparar_anexos.py, procurar_dado_pessoal.py)
- passo 2: comando no texto (grep -n "D-0nn")
- passo 3: comando no texto (grep -n)
- passo 4: comando no texto (grep -n)
- passo 5: pede leitura
- passo 6: tem script (validar.py)
