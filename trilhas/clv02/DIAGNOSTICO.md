# CLV02 — Diagnóstico do Cultura Líquida em 14/12/2026

Feito sobre uma cópia só de leitura do `main` do repositório `Indalt/cultura-liquida` (último commit `c1083659`, rotina diária de 13/12). Nada no repositório foi mudado. Os números abaixo foram medidos nesta data, não copiados dos documentos.

## O que funciona

- **Os testes passam.** `scripts/rodar_testes.py`: **278 OK, 0 FALHA, 3 PENDENTE** (os três do `kit-fonte-primaria`, pendentes por desenho). A trava tem 281 casos, o que bate com 278 + 3.
- **O portão da camada 1 passa** no estado atual do `main` (`scripts/portao.py --testes`): acervo válido (5.143 registros), 3.207 Entradas sem duplicata, 0 dado pessoal em 6.793 arquivos.
- **A coleta sem IA grava.** A rotina diária roda e o acervo cresce; as aulas da cajuína (K-121) estão montadas e esperam só a leitura de Vicente.

## Onde está parado

A promessa da ferramenta, pela D-062, é a **coleta verificada**: o que se coleta é lido, vira Evidência e Proposição, e entra na ficha e no grafo. Essa parte não anda.

| Medida (14/12) | Valor |
|---|---|
| Entradas no total | 3.207 |
| em bruto (nunca lidas) | **3.173** |
| extraídas | 28 |
| em quarentena | 6 |
| em bruto em 29/11 (`sprint-2.md`) | 2.544 |
| novas em bruto de 30/11 a 09/12 | 629 (269 só de 03 a 09/12) |
| último registro do avaliador e do auditor | 14/11 |

A coleta acumula algumas centenas de Entradas por semana e a leitura está parada há um mês.

## A causa

Há duas camadas.

**1. Uma decisão de Vicente que segura o próximo passo.** A D-058 só libera a leitura com IA em escala depois da fila do backlog, e deixou em aberto se a fila precisa estar *montada* ou *resolvida*. O Sprint 2 foi aprovado em 10/12 e começa justamente por isso (O1), mas cada prompt só abre com o pedido de Vicente, e ele pediu antes a D-058 em linguagem simples. Esse texto está pronto nesta pasta: `trilhas/planejamento/rodadas/2026-11-27_K-004/d-058-em-linguagem-simples.md`.

**2. A leitura do jeito que está não alcança a coleta.** Pelo item 132 do backlog, um lote de 15 Entradas custa de 270 a 350 mil tokens ao avaliador e ao auditor, e a rotina foi configurada com 1 lote por rodada, às quintas. A fila por regra do próprio projeto (`scripts/fila_ia.py --resumo`, versão `fila-ia-0.1`) divide as 3.173 Entradas em bruto assim:

| Faixa | O que a regra viu | Entradas |
|---|---|---|
| 1 | forma de Termo de CLB (cajuína, mocororó) | 50 |
| 2 | "bebida" no título | 57 |
| 3 | o insumo (caju) no título | 1.717 |
| 4 | "bebida" ou o insumo só no resumo | 754 |
| 5 | só descritor de processo | 595 |

A inclusão por insumo é critério do projeto, então a faixa 3 também é escopo, e não só as 107 que nomeiam a bebida. As faixas 1 a 3 somam 1.824 Entradas, uns 122 lotes, de 33 a 43 milhões de tokens no custo medido. O item 141 registra que Vicente quer a ferramenta "quase independente de IA"; essa essência não foi confirmada por ele.

Por isso destravar não é ler a fila à mão: é deixar a leitura automática, prevista no desenho, rodar com uma conferência que impede gravar leitura ruim, e medir o custo real de cada lote para decidir o ritmo.

## O que o CLV02 construiu

- **Contrato da coleta verificada** (`contratos/ColetaVerificada.lean`, Lean 4.36.0, sem Mathlib): fixa a regra de que toda Proposição chega, sem salto, a uma Evidência que volta para ela, a um Trecho localizado na Fonte no limiar de 0,9, a uma Fonte com link e à Entrada de origem, e de que pessoa aparece só por código. O kernel prova que o veredito nunca aprova Proposição sem Evidência, trecho não localizado, Fonte sem link ou pessoa com nome, e que a fila ainda não lida não conta como defeito. Tem testemunha positiva e duas negativas, sem `sorry`.
- **O medidor** (`scripts/conferir_coleta.py`): mede no disco os fatos que o contrato julga e roda o veredito (`--veredito`). No acervo de 14/12: **COLETA VERIFICADA**, 427 Proposições, 520 Evidências, 520 Trechos, 34 Fontes, 0 violação.
- **O contrato dentro da leitura automática** (`scripts/portao_camada2.py`, versão `portao-camada2-0.2`): o portão que decide se o lote da rotina com IA se junta ao `main` ganhou a checagem 7, "coleta verificada". O lote que quebra a cadeia não se junta. Sem o Lean no runner, o portão reprova, nunca passa por omissão. O workflow `.github/workflows/rotina-ia-juncao.yml` instala o Lean 4.36.0 com versão e sha256 fixados.
- **Os casos do contrato** (`testes_clv02/teste_coleta_verificada.py`, 5 casos): o acervo atual passa; trecho abaixo do limiar, Proposição sem Evidência, Fonte sem link e pessoa com nome reprovam, cada um na sua regra. Ficam fora de `testes/` porque caso novo na suíte só entra com a confirmação de Vicente (D-059).
- **A D-058 em linguagem simples** (`trilhas/planejamento/rodadas/2026-11-27_K-004/d-058-em-linguagem-simples.md`).

Um achado do teste do portão: numa proposta com um trecho rebaixado para 0,5, o `validar_acervo.py` passa; só a checagem nova reprova. Hoje, o portão da camada 2 deixaria entrar um trecho abaixo do limiar.

## Divergências encontradas

- **Portão da rotina.** O bastão de 10/12 no `RETOMAR.md` diz "verde em 07, 08 e 10/12", e o `sprint-2.md` diz que o portão passa desde 27/11. Mas o commit `5cda8b29` (rotina de 10/12) e o `7da0be61` (rotina de 12/12) dizem "portão: reprova", e o `trilhas/relatorios/rodadas-reprovadas.jsonl` registra as duas datas com "nada da rodada foi gravado". No `main` de hoje o portão passa, então a reprovação veio do que a rotina coletou naqueles dias. A causa está no relatório do Issue #1 e não foi vista aqui.
- **Contagem de testes.** O bastão de 27/11 registra "272 OK, 0 FALHA, 3 PENDENTE"; hoje são 278 OK. Não é erro: entraram casos novos depois (a trava foi de 275 para 281). Fica anotado para ninguém tomar o número antigo como atual.

## O que fica fora deste pedido

- A "versão nova" reorganizada em `01_catalogo`, `02_contratos`, `03_fabrica` e `04_produtos`, e as tarefas T1 a T6 feitas no Colab, vivem fora do GitHub. O repositório não as conhece. Se o CLV02 deve ser essa versão nova, é uma pergunta para Vicente (abaixo).
- A pasta `Jogo/`, que espera a decisão de Vicente sobre pessoas vivas citadas.
- A leitura das aulas da cajuína (K-121), que é de Vicente.

## Próximo passo

Vicente decide o [ABERTO] da D-058 (fila montada ou resolvida) pelo Prompt 1 do `sprint-2.md`; com isso, a rotina com IA volta a ler, e cada lote passa pela checagem da coleta verificada antes de entrar. Nenhum lote foi lido para esta prova, a pedido dele. **Pronto quando:** a decisão está gravada em `trilhas/decisoes/` e passa em `scripts/validar.py decisao`.

## Perguntas que só Vicente responde

1. **Escopo:** o CLV02 é este repositório do GitHub destravado (como está aqui) ou a versão nova reorganizada em quatro pastas que o Colab começou a montar fora do GitHub?
2. **Publicação:** quando estiver de acordo, em qual repositório e pasta o CLV02 entra no GitHub? Nada foi enviado.
