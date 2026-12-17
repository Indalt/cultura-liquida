# Decisões da junção das frentes do CLV02 e do Sprint 2

Itens: o que ficou entre duas frentes ao juntá-las (insumo 128 na rotina com IA; IDs de Execução repetidos) e os
objetivos O1 e O2 do Sprint 2 (`trilhas/planejamento/rodadas/2026-11-27_K-004/sprint-2.md`). Nada rodou com IA;
as agendas seguem desligadas (commit c737699e). Estas decisões ficam aqui, e não em `trilhas/decisoes/`, porque
aquele esquema pede a confirmação de Vicente em cada decisão; aqui ficam as decisões tomadas pela regra e pelo
precedente do próprio projeto, cada uma com o trecho de onde vem.

### Insumo 128 — a rotina com IA grava a Entrada com pessoa citada com código provisório
- Pendência ou divergência encontrada: a frente regras construiu a gravação sem a tabela (`gravar_extracao.py --sem-tabela`, regra R-PES-PROVISORIO), mas a rotina com IA ainda tirava a Entrada com pessoa citada do lote e a deixava em bruto, à espera de uma conversa (`scripts/rotina_ia.py`, `filtrar`, rotina-ia-0.4; `trilhas/clv02/frentes/regras.json`, item 128, lacuna L-PES-2).
- Decisão aplicada: `rotina_ia.py filtrar` (rotina-ia-0.5) deixa a Entrada com pessoa citada no lote e manda gravar com `--sem-tabela`; o workflow `.github/workflows/rotina-ia-gemini.yml` e o pedido ao avaliador trocam `--privado` por `--sem-tabela`; só a Entrada com Evidência de outra CLB fica para a conversa (D-039). O arquivo `fora-pessoa-citada.json` passa a listar as Entradas com código provisório em `com_pessoa_provisoria`, e o relatório do workflow aceita o arquivo novo e o antigo. A ligação do código provisório à tabela continua na máquina local, por `ligar_pessoas.py`.
- Precedente documental: `regras/REGRAS.md` — "a Entrada com fala de pessoa citada grava com `gravar_extracao.py --sem-tabela`"; `trilhas/planejamento/rodadas/2026-11-27_K-004/sprint-2.md` — "128 (Entrada com fala de pessoa citada fica em bruto, porque a tabela código → nome não sai da máquina de Vicente)"
- Artefatos afetados: `scripts/rotina_ia.py`, `.github/workflows/rotina-ia-gemini.yml`, `testes/clv02-juncao/teste_filtrar.py`, `testes/clv02-juncao/casos.json`, `testes/trava-testes.json` (um caso novo), `trilhas/clv02/frentes/regras.json` (item 128)

### IDs de Execução repetidos depois da junção
- Pendência ou divergência encontrada: as frentes relatórios e coleta, cada uma na sua cópia, deram o mesmo número EX-0176 a duas linhas de log de 14/12 (`trilhas/logs/2026-12-14_curador.jsonl` e `trilhas/logs/2026-12-14_script.jsonl`). A frente relatórios avisou desse risco (`trilhas/clv02/frentes/relatorios.json`, item 46).
- Decisão aplicada: a linha da coleta, que nenhum outro arquivo cita, passou a EX-0178, o próximo número livre da faixa da conversa (`registrar_log.py`, `proximo_id`). A linha da frente relatórios, citada no relatório dela, ficou com EX-0176. As duas linhas são de hoje e ainda não foram publicadas. O EX-0038 repetido em `2026-10-24_juridico.jsonl` e `2026-10-24_metadados.jsonl` é anterior ao CLV02 e fica como está, porque a trilha não se limpa; `conferir_execucoes.py` passa sem problema.
- Precedente documental: `trilhas/decisoes/D-059.json` — "não a base (acervo e Entradas) nem a trilha (logs, decisões, insumos, falas), que não se limpam"; `esquemas/valores-provisorios.json` — "Faixa por gravador, para três gravadores ao mesmo tempo nunca colidirem"
- Artefatos afetados: `trilhas/logs/2026-12-14_script.jsonl`

### O1 do Sprint 2 — o [ABERTO] da D-058 (fila montada ou resolvida)
- Pendência ou divergência encontrada: a D-058 manda limpar a lista, montar a fila e só então liberar a operação com IA em escala; ficou em aberto se a liberação espera a fila montada (cada item com destino) ou resolvida (os itens consertados) (`trilhas/decisoes/D-058.json`; `sprint-2.md`, O1).
- Decisão aplicada: as duas leituras ficam cumpridas, pela regra que a D-062 já deu. A fila está montada: cada item tem destino em `trilhas/clv02/TRILHAS.md`. E está resolvida no que impede o O3: os cinco itens da escala (70, 126, 128, 129, 132) foram consertados com teste, com o que o GitHub não deixa fazer daqui dito em `TRILHAS.md`. O resto do backlog não é condição de liberação, porque item do backlog só entra quando impede um objetivo. A liberação em si é ligar `leitura_em_bruto.ligada` e as agendas; isso fica desligado, porque a rodada em escala gasta cota paga de IA, e o CLV02 trabalha sem gastar.
- Precedente documental: `AGENTS.md` — "item do backlog só entra num sprint quando impede um objetivo, salvo obrigação legal ou o que barra agora"; `trilhas/planejamento/rodadas/2026-11-27_K-004/sprint-2.md` — "Em qualquer caso, os cinco da escala (70, 126, 128, 129, 132) são os primeiros lidos, porque tocam o O3"
- Artefatos afetados: `trilhas/clv02/TRILHAS.md`, esta decisão

### O2 do Sprint 2 — o destino de cada item da fila
- Pendência ou divergência encontrada: o O2 pede cada item com destino e o porquê, e os que impedem o O3 marcados (`sprint-2.md`, O2).
- Decisão aplicada: `trilhas/clv02/TRILHAS.md` dá a cada item um de três destinos: resolvido no CLV02 (com o arquivo e o comando que provam), resolvido antes do CLV02 (com a prova), ou aberto, com o que falta e o porquê. Os abertos levam um dos motivos fixos: gasta IA paga, pede a confirmação de Vicente na trava (D-059), depende de configuração do GitHub que só o dono liga, é trabalho de sprint ou módulo futuro (não impede a coleta verificada), ou é obrigação legal que não se decide por precedente.
- Precedente documental: `trilhas/planejamento/rodadas/2026-11-27_K-004/sprint-2.md` — "cada item com destino e o porquê; os que impedem o O3 marcados"; `trilhas/planejamento/rodadas/2026-11-27_K-004/sprint-2.md` — "o resto vira sprints e módulos, programados de uma vez, Bloco 8"
- Artefatos afetados: `trilhas/clv02/TRILHAS.md`
