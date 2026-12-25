---
name: gerar-grafo
description: Gera o grafo 4D paraconsistente do projeto Cultura Líquida (pontos com X, Y, Z e W; arestas com as afirmações que as sustentam) e calcula por script os graus de evidência μ e λ por linhagens independentes, mais Dc e Dct.
---

# gerar-grafo

**Versão do harness:** 0.2.2 · **Quem usa:** arquivista · **Rodada:** B · **Estado:** exemplos reais.

## Objetivo
Um grafo em que contradições convivem sem trivializar o sistema (princípio 3): μ e λ descrevem quanta documentação há a favor e quanta divergente foi registrada; não são veredito.

## Quando usar / quando não usar
- **Usar:** no Passo 7, com conteúdo verificado; em testes, num caso real.
- **Não usar:** para estimar μ e λ por IA; antes de haver Evidências com linhagem.

## Entradas e saídas [PROPOSTA, contrato no Passo 1]
- **Entrada:** Proposições, Evidências, com a origem de cada Fonte (`deriva_de` e `linhagem`), Compreensões locais, Transformações.
- **Saída:** pontos (elemento de prática com X, Y, Z, W), arestas (origem, destino, tipo, afirmações, Z, W, μ, λ), e os graus Dc = μ − λ e Dct = μ + λ − 1; estado (verdadeiro, falso, inconsistente = há documentação divergente, paracompleto = Falta, e intermediários).

## Passos
1. Agrupe as Evidências por linhagem independente (dez textos que copiam o mesmo autor contam como um).
2. Calcule μ e λ por script, sem peso por tipo de fonte ([PROPOSTA] do plano, item 3).
3. Calcule Dc e Dct e o estado.
4. Coordenada W não captada = Falta (paracompleto à vista).
5. **Y pelos Processos registrados**: o Y de cada Elemento é um Processo que já existe em `acervo/processos/` e que a Proposição sustenta; um Elemento por Processo, na ordem do gesto; a etapa da fonte sem Processo registrado não vira Elemento nem Processo novo: fica dita na nota (o Processo novo é do registro de termos e processos, não do grafo). O X vem do Insumo registrado que as Proposições do mesmo gesto dizem (leia todas as dadas, não só a principal). O Z e o X de cada Elemento vêm de Proposição que os diga; o Z é o do gesto descrito, não o da história contada; sem ela, Falta.
6. Termine com o bloco LOG.

## Regras herdadas
Nível de verificação; essência (o grafo 4D fica fora da revisão de essencialidade); dado pessoal; anti-robô; Falta dita.

## Teto e custo
Script; IA só para o que exige juízo. Medido nos casos reais (logs, arquivista): 1 execução, 104.796 tokens e 15 chamadas; o cálculo de μ e λ é por script, sem tokens.

## Critério de parada
Grafo gerado e conferido pelos scripts.

## O que não faz
Não estima graus por IA, não julga, não esconde a contradição nem a Falta.

## Campos do log
`agente: "arquivista"`, `habilidade: "gerar-grafo"`, `entrada_ref` (commit dos dados).

## Exemplos e validador
**Rodada B:** pares reais em [exemplos/casos-rodada-b.json](exemplos/casos-rodada-b.json), rodados pelo `testes/rodada-b/caso_real.py` sobre uma cópia do acervo do momento; o que os casos reais não deram está no [exemplos/LEIA-ME.md](exemplos/LEIA-ME.md). Relatório: `testes/relatorio-rodada-B.md`.

## Histórico
- 0.2.2: o par das linhagens passa da PR-0016 à PR-0021: a leitura das Fontes mostrou que as duas da PR-0016 vêm da mesma origem, e o exemplo que passa precisa de duas origens de fato.
- 0.2.1: passo 5 com o Y pelos Processos registrados (um Elemento por Processo) e o X pelas Proposições do mesmo gesto, depois que a prova `gg-pr0042-cadeia` em Haiku 5.5 fez um Elemento por etapa do fluxograma (12, com 3 sem Y) e deixou o X em Falta.
- 0.2.0: exemplos reais (PR-0016 e PR-0065); Z e X do Elemento por Proposição que os diga; custo medido.
- 0.1.0: papel, formato e passos.
