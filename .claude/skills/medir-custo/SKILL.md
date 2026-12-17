---
name: medir-custo
description: Diz quanto custou e quanto deve custar um trabalho do projeto Cultura Líquida pelo que já foi medido (logs de agentes e tabela da semana da conta), sem rodar IA para medir, e confere os números provisórios do registro contra a medida. Use no fecho de cada lote, antes de abrir um lote grande e na rodada de planejamento.
---

# medir-custo

**Versão do harness:** 0.1.0 · **Quem usa:** agente melhorias; o curador no fecho de lote · **Rodada:** A

## Objetivo
Uma só medida de consumo, sem dupla contagem nem consumo perdido (insumos 15, 136 e 139), e os números provisórios da D-038 e do registro conferidos contra ela (K-005), com o piso dito onde não há medida.

## Quando usar / quando não usar
- **Usar:** no fecho de cada lote (o consumo medido); antes de um lote grande (a estimativa pela última medida); na rodada de planejamento (os números contra a medida).
- **Não usar:** para medir rodando IA (nunca: a medida é a que já está nos logs); para mudar teto ou regra (é de Vicente).

## Entradas e saídas
- **Entrada:** `trilhas/logs/*.jsonl`, as tabelas "Semana da conta" e de horas do curador de `trilhas/operacao/checklist-operacao.md` e `esquemas/valores-provisorios.json`.
- **Saída:** os números lidos pelos scripts, ditos como medida ou como estimativa (P96), no log da sessão.

## Passos
1. **O consumo medido:** `python scripts/medida.py logs` (por medida: lote novo, retomada, agregado do curador à parte, workflow à parte, não medido).
2. **A semana da conta:** `python scripts/medida.py semana --conferir` (só o medido soma; o estimado fica à parte).
3. **O custo por parte de uma execução:** `python scripts/custo_por_parte.py --por habilidade` (agente, leitura e escrita; bytes por token é estimativa dita).
4. **Os números provisórios contra a medida:** `python scripts/calibrar_numeros.py --conferir`; se divergir, a medida mudou e o registro se refaz com `python scripts/calibrar_numeros.py --gravar`, numa sessão de planejamento, com a decisão registrada no relatório dela.

## Regras herdadas
- **Medida ou estimativa** (P96): todo número diz o que é.
- **Alcance** (D-030): o que os logs não mediram (sessão de outra LLM, rotina na nuvem) fica dito como não medido.
- **Sem IA para medir.**

## Teto e custo
Sem web e sem subagente; quatro scripts sem IA.

## Critério de parada
Os números no log; ou um script reprovou (célula ilegível, registro divergente), com o motivo.

## O que não faz
Não muda teto, não troca valor do registro fora de uma sessão de planejamento, não soma o agregado do curador com os subagentes.

## Campos do log
`agente: "melhorias"`, `habilidade: "medir-custo"`, `acoes` (os scripts), `resultados` (os números, cada um com "medido" ou "estimado"), `alcance`.

## Exemplos e validador
Os casos de prova estão em `testes/clv02-planejamento/casos.json` e `testes/clv02-relatorios/casos.json`; `exemplos/` explica onde.
