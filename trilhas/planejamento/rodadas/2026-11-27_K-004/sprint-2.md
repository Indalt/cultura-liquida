# Sprint 2 do K-004: a coleta verificada

**Preparado em 10/12/2026** pelo Claude Code (Opus 5.5, esforço médio), a pedido de Vicente ("sim, preparar mas não executar ainda"), só por leitura, sem agentes e sem mudar nada no sistema. **Estado: aprovado por Vicente em 10/12 ("aprovo"); o prazo depende do tamanho em tokens (seção 7). Cada prompt da seção 10 abre só com o pedido dele** (o plano aprovado não autoriza executar; cada prompt da seção 10 abre só com o pedido dele). Nada aqui é decisão nova: o que muda regra entra no O1, só com a confirmação dele (`registrar-decisao`).

**De onde vem:** a D-062, item 2 ("primeiro se resolve o que impede a coleta verificada, a organização e os planos de aula; o resto vira sprints e módulos, programados de uma vez, Bloco 8") e item 6 (o [ABERTO] da D-058 "só se decide depois do sprint em curso e da auditoria"). O Sprint 1 e a auditoria fecharam em 10/12 (`sprint-1.md`, seção 8, commits `8441622` e `26c1dce`).

## 0. O que se leu para preparar (D-030: só o que se olhou)
- **Coleta:** o relatório do dia no Issue #1 (últimos 6) e `gh run list --workflow rotinas.yml` (8 últimas). A rotina diária sem IA grava todo dia e o portão passa desde 27/11. As execuções vermelhas de 02 a 06/12 foram erro de fonte (AM-0021: HTTP 400 em 5 recortes em 06/12; AM-0022: `recorte.py` código 1 em 04, 05 e 06/12), verdes em 07, 08 e 10/12. A causa dos erros não foi vista.
- **O que falta verificar:** no relatório de 29/11, das 2.578 Entradas, **2.544 estão em bruto**, 28 extraídas e 6 em quarentena. A coleta acumula; a leitura não acompanha.
- **A leitura com IA:** pela D-056, até haver financiamento a IA da operação é a rotina do Claude do K-113 (o avaliador propõe, o auditor relê, o portão decide), nos tetos da D-050 (até 20% da semana e 50% de cada janela de 5 h). Pelo RETOMAR (bastão de 14/11, item 4), ela segue só com a segunda leitura (D-055), sem ninguém propondo; a reconfiguração e a primeira execução em escala esperam a fila (D-058). O último log do avaliador é de 14/11. **Não conferido:** se o gatilho da rotina na nuvem (citado no checklist do piloto, l. 417) ainda está ativo.
- **Custo medido de um lote:** item 132 do backlog: 15 Entradas custaram ao avaliador (Haiku 5.5) de 181.491 a 260.510 tokens e ao auditor (Sonnet 5.5) ao menos 89.320; a sessão da rotina sem medida.
- **O [ABERTO] da D-058:** a liberação da IA em escala espera a fila *montada* ou *resolvida* (D-058; D-062, item 6).
- **Organização:** o wiki local, os Termos e o grafo da cajuína funcionam (`AGENTS.md`, "O piloto já tem"). Não se leu se o grafo e a ficha absorvem Evidência nova sem IA.
- **Planos de aula:** o K-121 está entregue; falta só a leitura de Vicente (fica fora dos objetivos: não pede trabalho do sprint).

## 1. Regra deste sprint (D-062, itens 2 e 3)
- Não existe fim da linha. O funcionamento não depende do backlog.
- O backlog fica isolado na seção 5 e não se esquece; um item entra só quando impede um objetivo de chegar ao seu "pronto quando". Exceção: obrigação legal ou o que barra agora (dado pessoal, Falta jurídica que vale agora, proibição expressa) interrompe sempre.
- O que aparecer no caminho vira uma linha na seção 5, sem explorar (D-035).
- Um objetivo por vez (D-035; D-060, sem paralelismo). Commit e push ao fim de cada objetivo, com o RETOMAR em dia.
- Quem propõe não aprova (D-038): onde o Claude Code propõe, a Antigravity relê antes de ir a Vicente.
- O sprint pode terminar antes do prazo; no fim, a Antigravity audita (seção 6).

## 2. Orçamento
- **Leitura:** nenhuma leitura oficial recente da conta neste preparo; a linha [Uso do plano] é estimativa e não limita (Vicente, 26/11). Vale o teto de 90% da leitura oficial; a partir de 80%, termina-se o passo em curso e grava-se o RETOMAR.
- **Previsto para o desenvolvimento (Claude):** O1, de 2 a 3 pp; O2, de 3 a 5 pp; O3 (preparo e prova da rotina), de 3 a 5 pp. Total de 8 a 13 pp.
- **A operação (O3, a rodada em escala):** não é desenvolvimento; usa o teto próprio da D-050 (até 20% da semana e 50% da janela de 5 h). Pelo item 132, um lote de 15 Entradas custa de 270 a 350 mil tokens só nos dois agentes; o tamanho do lote sai desse teto, não do sprint.
- **Antigravity:** sem medida do gasto dela; cada volta anota quanto gastou.

## 3. Objetivos

| # | Objetivo | Quem, modelo e esforço | Custo | Pronto quando |
|---|---|---|---|---|
| O1 | O [ABERTO] da D-058 decidido | Claude Code, Opus 5.5, médio (leitura); Antigravity, médio (contraponto); Vicente decide | 2 a 3 pp | a decisão gravada e validada, com a confirmação de Vicente e a releitura da Antigravity |
| O2 | A fila do backlog pronta para liberar a leitura (montada, ou resolvida no que o O1 disser) | Claude Code, Opus 5.5, médio (proposta); Antigravity, médio (releitura às cegas); comparação por script, sem IA | 3 a 5 pp | cada item com destino e o porquê; os que impedem o O3 marcados; a comparação sem divergência aberta (ou a divergência com Vicente) |
| O3 | A leitura das Entradas em bruto roda na rotina, com rigor e dentro do teto | Claude Code, Opus 5.5, médio (configuração); na rodada, avaliador Haiku 5.5 alto e auditor Sonnet 5.5 alto | 3 a 5 pp (mais a rodada, no teto da operação) | uma rodada da rotina lê um lote de Entradas em bruto, o avaliador propõe, o auditor relê, o portão da camada 2 passa, a junção leva ao main, e o uso da rodada fica medido no log |

### O1 — O [ABERTO] da D-058 decidido
- **Por quê:** a D-058 manda limpar a lista, montar a fila e só então liberar as automatizações. A limpeza foi feita em 20/11 (os 30, mais o 91 e o 131). Falta dizer se a liberação espera a fila *montada* (cada item com destino) ou *resolvida* (os itens consertados). A D-062, item 6, deixou a decisão para depois do Sprint 1 e da auditoria; as duas fecharam.
- **O quê:**
  1. O Claude Code escreve na seção 8 as duas leituras, cada uma com o que muda no O2 e no O3, o custo e o que fica de fora, sem escolher (perguntas para compreender, não binárias: o que Vicente quer que esteja garantido antes de a IA ler em escala).
  2. A Antigravity faz o contraponto **antes** de ir a Vicente (Bloco 2 da pauta).
  3. Vicente delibera; a essência devolvida e confirmada vira decisão (`registrar-decisao`), que fecha o [ABERTO] sem mudar o resto da D-058.
- **Como provar:** `scripts/validar.py decisao` passa; a linha da decisão no `AGENTS.md`; a Antigravity relê o texto gravado.

### O2 — A fila pronta para liberar a leitura
- **Por quê:** é a condição da D-058, na forma que o O1 fixar.
- **O quê:**
  - Se o O1 disser *montada*: o Bloco 4 da pauta. O Claude Code propõe o destino de cada item (os 30, mais o 91 e o 131, por família da limpeza de 20/11): vai a qual módulo ou sprint futuro, espera a operação, ou impede o O3. A Antigravity relê às cegas, e a comparação é por script, como no K-011 (`rodadas/2026-11-25_K-011/comparar_passo3.py`).
  - Se o O1 disser *resolvida*: o mesmo destino, e os itens que o O1 apontar como condição entram no sprint como trabalho, cada um com o seu "pronto quando".
  - Em qualquer caso, os cinco da escala (70, 126, 128, 129, 132) são os primeiros lidos, porque tocam o O3 (`saida-K-004.md`, l. 97).
- **Como provar:** a comparação por script sem divergência aberta; o que divergir depois de duas voltas vai a Vicente com as duas leituras (D-037).

### O3 — A leitura em bruto roda na rotina
- **Por quê:** é o que falta para a coleta ser **verificada**: 2.544 Entradas esperam leitura.
- **O quê:**
  1. Conferir o estado do gatilho da rotina do Claude do K-113 na nuvem (ativo ou não, o que roda).
  2. Reconfigurá-la para o avaliador propor, o auditor reler e o portão decidir (D-056), com o lote dimensionado pelo teto da D-050 e pelo custo do item 132.
  3. Uma rodada de prova (às quintas, ou disparada por Vicente, D-050), com o portão da camada 2 e a junção.
- **Interações já vistas, para o O2 confirmar:** 128 (Entrada com fala de pessoa citada fica em bruto, porque a tabela código → nome não sai da máquina de Vicente); 129 (as duas camadas na mesma faixa de IDs, guardadas pelo horário e pelo portão); 126 (a rotina grava direto no main); 132 (o custo do lote e a sessão sem medida).
- **Como provar:** o log da rodada (`registrar_log.py`) com tokens e chamadas; `portao_camada2.py` passa; o relatório do dia mostra Entradas que saíram de bruto; a amostra sorteada da rodada (D-037) separada para a auditoria.

## 4. Ordem
1. O1 (sem ele, o O2 não sabe o que é "pronta").
2. O2.
3. O3 (só com a fila pronta, D-058).
4. Fim: a auditoria da Antigravity e a troca até o acordo (seção 6).

## 5. Backlog (isolado; não entra no sprint salvo se interagir)

| Item | Onde está | Entra no sprint se |
|---|---|---|
| Os erros de fonte da rotina diária (AM-0021: HTTP 400; AM-0022: `recorte.py` código 1), de 02 a 06/12, verdes desde 07/12 | Issue #1; `gh run list --workflow rotinas.yml` | voltarem a repetir a ponto de a coleta não gravar (o portão reprovar) |
| O workflow `rotinas` fica vermelho quando uma fonte falha, mesmo com o portão passando (M1) | `.github/workflows/rotinas.yml`; `sprint-1.md`, seção 5 | nunca neste sprint (M1) |
| A medida: a linha do curador soma os subagentes (136); a tabela "Semana da conta" sem leitor único (139); o fim do `orcamento.py` (Bloco 3, com os 6 casos da trava) | backlog; `reuniao.md`, Bloco 3 | o O3 não conseguir provar o uso da rodada sem eles |
| A organização com as Evidências novas (Termos, ficha, grafo) | `grafo/`, `acervo/fichas/` | o O3 gravar Evidência que o grafo e a ficha não absorvem por script |
| A leitura de Vicente das aulas (K-121) | `campo_de_acao/aulas-cajuina/` | não entra: fecha o K-121 com o "de acordo" dele |
| Os demais itens da fila dos 30 | `saida-K-004.md`; `trilhas/insumos-planejamento.md` | o O2 apontar que impedem o O3 |
| Os Blocos 3, 5 a 9 da pauta (a medida, os estacionados, a 3ª passada do K-005, o K-006, os cartões novos, a escrita da Fundação) | `reuniao.md`, seção 4 | nunca neste sprint (Bloco 8: programados de uma vez) |
| Depois (surgido no caminho) | — | — |

## 6. Auditoria da Antigravity (depois do sprint)
- **Quem:** a Antigravity, esforço alto. Ela não fez o sprint (D-038).
- **O que confere:** O1 (o texto da decisão é a essência confirmada, sem exceção nova às regras); O2 (cada destino com porquê, a comparação refeita por script); O3 (a rodada leu o que diz, cada Evidência com trecho literal localizado, o portão passou, o uso medido, a amostra sorteada lida); seção 5 (nada entrou sem interagir).
- **Como devolve:** como no Sprint 1 (`sprint-1.md`, seção 6): aponta e não corrige; quem fez responde "concordo", "concordo em parte" ou "discordo", com porquê e evidência; só o que tiver acordo se corrige; sem acordo depois de duas voltas, vai a Vicente.

## 7. Em aberto para Vicente (antes de executar)
- **Prazo:** o sprint tem prazo (D-062); nenhum foi dito. Sem prazo, segue até o pronto.
- **Aprovação:** dada em 10/12 ("aprovo. depende do tamanho em tokens").

## 8. Leituras e troca (a preencher)
*(O1: as duas leituras do Claude Code, o contraponto da Antigravity e a deliberação de Vicente; depois, a auditoria, no formato do `sprint-1.md`, seção 8.)*

## 9. Alcance (D-030)
- **Olhado:** `RETOMAR.md` (topo e bastão de 14/11), `sprint-1.md`, `reuniao.md` (seção 4), D-050, D-056, D-058, D-062, os itens 46, 63, 70, 111, 126, 128, 129, 132, 136, 137 e 139 do backlog, os 6 últimos relatórios do Issue #1, as 8 últimas execuções do workflow `rotinas`, a lista de workflows e o quadro (K-113, K-125).
- **Fora:** a causa dos erros de fonte; o estado do gatilho da rotina na nuvem; o código de `rotina_ia.py`, `portao_camada2.py` e dos workflows da camada 2; os outros itens do backlog; se o grafo e a ficha absorvem Evidência nova sem IA.

## 10. Prompts (um por conversa nova; só com o pedido de Vicente)

### Prompt 1 — Claude Code, O1, as leituras (Opus 5.5, médio)
```
Sprint 2 do K-004, O1. Confira o modelo: Opus 5.5, esforço médio; se for outro, avise e pare.
Leia o topo do RETOMAR.md, as seções 1, 3 (O1) e 5 do sprint-2.md, a D-058 e a D-062 (item 6).
Escreva na seção 8 do sprint-2.md as duas leituras do [ABERTO] da D-058 ("fila montada" e "fila resolvida"): para cada uma, o que muda no O2 e no O3, o custo e o que fica de fora, com a evidência (arquivo:linha). Não escolha.
Não mude nada além da seção 8 e do RETOMAR. Commit e push. Bastão à Antigravity no RETOMAR.
```

### Prompt 2 — Antigravity, O1, contraponto (médio)
```
Sprint 2 do K-004, O1, contraponto. Leia o topo do RETOMAR.md e as seções 1, 3 (O1) e 8 do sprint-2.md.
Para cada leitura do Claude Code, escreva logo abaixo o contraponto: o que falta, o que está errado e o que se lê diferente, com a evidência (arquivo:linha). Não escolha e não corrija.
Anote quanto gastou. Bastão ao Claude Code no RETOMAR.
```

### Prompt 3 — Claude Code, O1, com Vicente (Opus 5.5, médio)
```
Sprint 2 do K-004, O1, deliberação. Confira o modelo: Opus 5.5, esforço médio.
Leia a seção 8 do sprint-2.md (leituras e contraponto) e apresente a Vicente, em uma tela, o que cada leitura garante e o que custa. Pergunte para compreender o que ele quer garantido antes de a IA ler em escala.
Devolva a essência, confira as palavras ambíguas e, com a confirmação, grave a decisão pela registrar-decisao (valide; linha no AGENTS.md). Commit e push. Bastão à Antigravity para reler o texto gravado.
```

### Prompt 4 — Claude Code, O2, a proposta (Opus 5.5, médio)
```
Sprint 2 do K-004, O2. Confira o modelo. Leia o topo do RETOMAR.md, a decisão do O1 e as seções 3 (O2) e 5 do sprint-2.md.
Proponha o destino de cada item da fila (os 30, mais o 91 e o 131), começando pelos cinco da escala (70, 126, 128, 129, 132), no formato que a comparação por script lê (como rodadas/2026-11-25_K-011/passo3-proposta.jsonl). Marque os que impedem o O3.
Commit e push. Bastão à Antigravity para a releitura às cegas.
```

### Prompt 5 — Antigravity, O2, releitura às cegas (médio)
```
Sprint 2 do K-004, O2, releitura às cegas. Não abra a proposta do Claude Code.
Leia a decisão do O1, a lista dos itens e o backlog; dê o destino de cada item no mesmo formato, num arquivo seu. Anote quanto gastou. Bastão ao Claude Code para a comparação por script.
```

### Prompt 6 — Claude Code, O3 (Opus 5.5, médio; na rodada, avaliador Haiku 5.5 alto e auditor Sonnet 5.5 alto)
```
Sprint 2 do K-004, O3. Confira o modelo. Leia o topo do RETOMAR.md, a fila do O2 e a seção 3 (O3) do sprint-2.md.
Confira o estado do gatilho da rotina do Claude do K-113 e diga o que viu antes de mudar. Reconfigure para o avaliador propor, o auditor reler e o portão decidir (D-056), com o lote dimensionado pelo teto da D-050. A rodada de prova só com o pedido de Vicente.
Depois da rodada: log com tokens e chamadas, portão da camada 2, junção, relatório do dia. Commit e push. Bastão à Antigravity para a auditoria.
```

### Prompt 7 — Antigravity, auditoria (alto) e Prompt 8 — Claude Code, resposta (Opus 5.5, médio)
Iguais aos Prompts 4 e 5 do `sprint-1.md`, com "Sprint 2" e a seção 6 deste arquivo.
