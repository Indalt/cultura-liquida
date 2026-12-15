---
name: preparar-tarefa
description: Prepara a tarefa de um cartão do quadro do projeto Cultura Líquida para a sessão que vai executá-lo, com o cartão, os insumos ligados, o modelo e o esforço do agente e a estimativa do lote pela medida. Use quando um cartão sai de A fazer para Fazendo.
---

# preparar-tarefa

**Versão do harness:** 0.1.0 · **Quem usa:** agente melhorias · **Rodada:** A

## Objetivo
Que cada tarefa abra com o que precisa dito por script: o cartão como está no quadro, os insumos que ele leva, o modelo e o esforço de quem a executa (D-060: toda tarefa diz modelo e esforço) e a estimativa do lote pela última medida (insumo 16).

## Quando usar / quando não usar
- **Usar:** quando o planejamento passa um cartão para "Fazendo"; quando uma sessão retoma um cartão.
- **Não usar:** para cartão concluído ou encerrado (o script recusa); para decidir a ordem dos cartões (é do quadro).

## Entradas e saídas
- **Entrada:** o ID do cartão; o agente e a habilidade que vão executar.
- **Saída:** o texto da tarefa para a sessão, com os números do script ditos como medida ou estimativa.

## Passos
1. **Leia o cartão e os insumos ligados:** `python scripts/preparar_tarefa.py --cartao K-nnn --agente <agente> --habilidade <habilidade>`.
2. **Confira que o quadro está em ordem:** `python scripts/conferir_quadro.py`.
3. **Escreva a tarefa** com a saída do passo 1: o destino do cartão como critério de pronto, os insumos como escopo, o modelo, o esforço e a estimativa; nada além do que o cartão e os insumos dizem.

## Regras herdadas
- **Uma tarefa por vez** (D-035).
- **Sem explorar:** a tarefa não acrescenta escopo; o que surgir vira insumo.
- **Estimativa dita como estimativa** (P96).

## Teto e custo
Sem web e sem subagente; dois scripts sem IA.

## Critério de parada
A tarefa escrita; ou o script recusou (cartão ausente, concluído ou agente inexistente).

## O que não faz
Não move o cartão no quadro, não escolhe o modelo (vale o frontmatter), não aprova a tarefa.

## Campos do log
`agente: "melhorias"`, `habilidade: "preparar-tarefa"`, `entrada_ref` (o cartão), `resultados` (modelo, esforço, estimativa), `alcance`.

## Exemplos e validador
Os casos de prova estão em `testes/clv02-planejamento/casos.json`; `exemplos/` explica onde.
