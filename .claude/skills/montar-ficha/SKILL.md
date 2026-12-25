---
name: montar-ficha
description: Monta a ficha de uma CLB do projeto Cultura Líquida a partir das Proposições e Evidências, com toda frase apontando para as afirmações que a sustentam, a compreensão local (W) antes da tradução e as Faltas à vista.
---

# montar-ficha

**Versão do harness:** 0.2.1 · **Quem usa:** arquivista · **Rodada:** B · **Estado:** exemplos reais.

## Objetivo
Uma ficha que qualquer pessoa leia e possa conferir até a fonte (princípio 1).

## Quando usar / quando não usar
- **Usar:** quando uma CLB situada tiver Proposições com Evidências.
- **Não usar:** para publicar (publicação passa pelo juridico e pelo portão); para preencher lacuna.

## Entradas e saídas [PROPOSTA, contrato no Passo 1]
- **Entrada:** CLB situada, Proposições, Evidências, Faltas.
- **Saída:** cabeçalho (id, termos, X insumos, Y processos, Z períodos com dupla marcação, W compreensão local, territórios, status, avisos) e seções (definição; modo de fazer; ilustração técnica; temporalidade; quem ensina e como se transmite; territórios; tensões; avisos; educação; fontes; como citar). Cada frase com a marca da afirmação que a sustenta (formato definido no Passo 1).

## Passos
1. Junte as Proposições da CLB situada.
2. Escreva primeiro a compreensão local (W), depois a tradução.
3. Tensões (documentação divergente) ficam lado a lado, com quem diz cada lado. A Proposição com `lambda` maior que zero ou com `tensao_interna` (os dois lados na mesma origem, às vezes no mesmo documento) é divergência: a ficha diz "as fontes divergem" e nomeia as fontes, e não a chama de "paracompleto" nem de Falta. Faltas aparecem como tais.
4. Passe a ficha pela `triagem-juridica` antes de qualquer publicação.
5. A ficha liga-se ao conceito do Termo da CLB (`termo`); Proposição de outro termo entra só como menção a outra CLB, com a marca.
6. A camada Educação (`acervo/fichas/educacao/`) segue a regra educacao-0.1 (`validar_acervo.py`, item 14).
7. Termine com o bloco LOG.

## Regras herdadas
Nível de verificação; essência; dado pessoal ("quem ensinou" só com consentimento, senão papel e ID opaco); anti-robô; Falta dita.

## Teto e custo
Medido nos casos reais (logs, arquivista): 1 execução (uma ficha), 111.618 tokens e 18 chamadas.

## Critério de parada
Ficha com todas as seções preenchidas ou marcadas como Falta.

## O que não faz
Não preenche Falta, não escreve frase sem afirmação que a sustente, não publica.

## Campos do log
`agente: "arquivista"`, `habilidade: "montar-ficha"`, `entrada_ref` (ID da CLB situada).

## Exemplos e validador
**Rodada B:** pares reais em [exemplos/casos-rodada-b.json](exemplos/casos-rodada-b.json), rodados pelo `testes/rodada-b/caso_real.py` sobre uma cópia do acervo do momento; o que os casos reais não deram está no [exemplos/LEIA-ME.md](exemplos/LEIA-ME.md). Relatório: `testes/relatorio-rodada-B.md`.

## Histórico
- 0.2.1: passo 3, a divergência nomeia quem diz cada lado, também dentro do mesmo documento.
- 0.2.0: exemplos reais (uma ficha e a sua camada Educação); a ficha ligada ao conceito do Termo; a camada Educação pela regra educacao-0.1; custo medido.
- 0.1.0: papel, formato e passos.
