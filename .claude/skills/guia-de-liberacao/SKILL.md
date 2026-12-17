---
name: guia-de-liberacao
description: "Prepara um guia de liberação assistido para uma Falta jurídica do projeto Cultura Líquida: por que está barrado (norma citada), o que destravaria, quem pode fazer, passo a passo com onde e como preencher, documentos, limites e o que não foi conferido. Use quando o juridico cria uma Falta jurídica ou quando o curador quer destravar uma."
---

# guia-de-liberacao

**Versão do harness:** 0.2.0 · **Quem usa:** juridico · **Rodada:** A (regras) e B (pares reais)

## Objetivo
Barrar não basta: toda Falta jurídica traz o porquê e um caminho de liberação. O guia orienta e prepara; **o curador decide, assina e protocola**.

## Quando usar / quando não usar
- **Usar:** para cada tipo de Falta jurídica recorrente (ordem de provável uso: SisGen e consentimento prévio informado, Lei 13.123; licença de texto, imagem e áudio, Lei 9.610; consentimento e atendimento ao titular, LGPD; registro de bem imaterial no IPHAN, Decreto 3.551 e Res. IPHAN 1/2006).
- **Não usar:** para dizer que algo "está liberado"; para dar parecer; para casos que a lei reserva a profissional habilitado (o guia diz isso e o passo vira "contratar ou consultar").

## Entradas e saídas
- **Entrada:** a Falta (formato `esquemas/falta.schema.json`) ou o tipo de barreira; as conferências já feitas (ex.: `trilhas/2026-10-16_conferencias/lote-C1.json`).
- **Saída:** objeto JSON válido em `esquemas/guia-liberacao.schema.json`: `por_que_barrado` (explicação simples + norma + trecho literal + URL + nível), `o_que_destravaria`, `quem_pode_fazer` (com nível), `passos` (n, o que fazer, onde, como preencher, nível, URL), `documentos`, `exige_profissional`, `limites`, `estado`, `nao_conferido`, `versao`, `data`.

## Passos
0. Leia o `vale_para` da Falta: a que barra **agora** pede o guia antes do ato (a coleta ou a cópia ficam paradas até a liberação); a que barra **só a publicação** pode esperar a decisão de publicar e não chama o curador antes dela. Pergunta fechada "sem Falta pela regra" não tem guia.
1. Parta das normas já conferidas no projeto (C1, Anexo C); só confira de novo se faltar (habilidade `conferir-fato`, com teto).
2. Escreva o porquê em português simples, seguido do trecho literal e da URL.
3. Liste o que destravaria (cadastro, consentimento, licença, parecer, consulta).
4. Escreva os passos na ordem real. Cada passo tem o nível do que afirma: o que é lei pode ser "oficial"; **tela de sistema só é "oficial" se a página oficial do sistema ou o manual atual foi aberto**; senão, "não conferido".
5. Para cada campo de formulário conhecido pela norma, diga como preencher no caso do projeto (sem inventar dado).
6. Liste os limites (nunca autoriza, nunca protocola, revisão profissional quando a lei exige) e o que não foi conferido.
7. Valide: `echo '<json>' | python scripts/validar.py guia-liberacao -`. Termine com o bloco LOG.

## Regras herdadas
Pedido à web: o robô se identifica sempre; nada de cabeçalho de navegador nem de robô escondido; para-se no primeiro desafio, mesmo sem barreira do sistema de permissões.
- **Nível:** "oficial" exige URL e leitura da página oficial; o resto é "secundária" ou "não conferido".
- **Essência:** cria Faltas, nunca autoriza; toda Falta traz o porquê e o caminho, nenhuma obrigação desprezada; biblioteca informativa, não réplica da lei.
- **Dado pessoal:** nenhum dado de terceiro no guia; os modelos de documento ficam com campos em branco para o curador.
- **Anti-robô:** sistemas com login ou bloqueio não se contornam; o passo fica "não conferido".
- **Falta dita:** o guia não fecha a Falta; só o comprovante real muda o estado para "liberado".

## Teto e custo
Até 10 chamadas web por guia quando é preciso conferir algo novo; 0 quando as normas já estão conferidas. Estimativa: 20 a 50 mil tokens em Sonnet 5.5 alto (a medir no Passo 1).

## Critério de parada
Todos os campos do esquema preenchidos, ou teto atingido (o que faltar vai para `nao_conferido`).

## O que não faz
Não autoriza, não protocola, não preenche cadastro em nome do curador, não dá parecer, não publica guia antes de os formulários e prazos serem conferidos no portal oficial.

## Campos do log
`agente: "juridico"`, `habilidade: "guia-de-liberacao"`, `versao_harness`, `entrada_ref` (ID da Falta ou do guia), `acoes` (normas usadas), `resultados` (passos e níveis), `decisoes` (passos sem conferência oficial = `falta`), `erros`.

## Exemplos e validador
- [exemplos/guia-sisgen.json](exemplos/guia-sisgen.json): o SisGen. Cadastro declaratório que pessoa natural pode fazer (Lei 13.123, art. 2º, XII; Decreto 8.772, arts. 22 e 22-A; C1, oficial). As telas não foram conferidas e estão marcadas assim. **Passa.**
- [exemplos/erro-tela-oficial-sem-url.json](exemplos/erro-tela-oficial-sem-url.json): um passo de tela marcado "oficial" sem URL. **Reprova.**
- [exemplos/erro-sem-limites.json](exemplos/erro-sem-limites.json): guia sem a lista de limites (o que o agente não faz). **Reprova.**
- Validador: `scripts/validar.py guia-liberacao`.

**Rodada B:** pares reais em [exemplos/casos-rodada-b.json](exemplos/casos-rodada-b.json), rodados pelo `testes/rodada-b/caso_real.py` sobre uma cópia do acervo do momento; os casos seguem em exemplos/casos.json. Relatório: `testes/relatorio-rodada-B.md`.

## Histórico
- 0.2.0: par real (o guia da Lei 9.610); pedido à web.
- 0.1.1: o passo 0, pelo `vale_para` da Falta (agora ou só a publicação).
- 0.1.0: primeira versão, com o caso SisGen do C1.
