---
name: consolidar-para-planejamento
description: Junta os insumos abertos do projeto Cultura Líquida por cartão e confere o quadro com o mapa das três frentes antes de uma sessão de planejamento, sem explorar nenhum insumo. Use antes de cada rodada de planejamento e no fecho de cada etapa (P36).
---

# consolidar-para-planejamento

**Versão do harness:** 0.1.0 · **Quem usa:** agente melhorias · **Rodada:** A

## Objetivo
Que a sessão de planejamento abra com os insumos abertos já juntados pelo cartão que os leva e com o quadro e o mapa conferidos, sem ninguém reler a tabela inteira à mão (insumos 10 e 18; P36, a consolidação ao fim de cada etapa).

## Quando usar / quando não usar
- **Usar:** antes de cada rodada de planejamento; no fecho de uma etapa da execução; quando o quadro ou o mapa mudaram.
- **Não usar:** para anotar um insumo novo (é a `registrar-melhoria`); para decidir o destino de um insumo (é do planejamento); para mudar o quadro.

## Entradas e saídas
- **Entrada:** `trilhas/insumos-planejamento.md`, a seção 6 de `trilhas/planejamento/mapa-tres-frentes.md` e `trilhas/planejamento/quadro.md`.
- **Saída:** uma página de trabalho com os insumos abertos agrupados por cartão e o resultado da conferência; nenhum arquivo do projeto muda.

## Passos
1. **Confira o quadro e o mapa:** `python scripts/conferir_quadro.py`. Se reprovar, a lista de problemas é o primeiro item da página e vira insumo (passo 4); não conserte o quadro.
2. **Junte os insumos por cartão:** para cada cartão em "A fazer" ou "Fazendo", `python scripts/preparar_tarefa.py --cartao K-nnn` dá os insumos que o mapa aponta para ele.
3. **Diga o custo do que já rodou:** `python scripts/medida.py logs` (o consumo medido, sem dupla contagem) e `python scripts/calibrar_numeros.py` (os números provisórios contra a medida).
4. **Anote o que a consolidação mostrar** (cartão sem insumo, insumo sem cartão, divergência do quadro) com `python scripts/registrar_melhoria.py <arquivo>` (habilidade `registrar-melhoria`).

## Regras herdadas
- **Sem explorar** (D-035): juntar não é propor solução.
- **Quem propõe não aprova** (D-038): a página é proposta para a sessão de planejamento.
- **Dado pessoal:** nada de terceiros na página.
- **Falta dita:** o que não se conferiu fica dito no alcance do log (D-030).

## Teto e custo
Sem web e sem subagente. Os quatro passos são scripts sem IA; o custo é só a leitura das saídas, uma vez por rodada.

## Critério de parada
A página gravada, com a conferência e os insumos por cartão; ou um script recusou, com o motivo no log.

## O que não faz
Não muda o quadro, o mapa nem a tabela de insumos; não fecha insumo; não decide cartão novo (D-046).

## Campos do log
`agente: "melhorias"`, `habilidade: "consolidar-para-planejamento"`, `entrada_ref` (a rodada), `acoes` (os scripts rodados), `resultados` (cartões e insumos contados; problemas da conferência), `alcance`.

## Exemplos e validador
Os casos de prova estão em `testes/clv02-planejamento/casos.json` (conferir-quadro e a estrutura deste agente); `exemplos/` explica onde.
