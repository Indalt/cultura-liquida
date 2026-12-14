# Decisões da frente relatorios (CLV02, 14/12/2026)

### Insumo 46 — Execução descartada marcada no log, sem ID reaproveitado
- Pendência ou divergência encontrada: as Execuções EX-0019, EX-0020 e EX-0028 foram descartadas antes do commit, mas nada no log diz isso, e os IDs que elas tinham dado (RC-0001 a RC-0007, F-0004 a F-0008, RC-0008) voltaram a ser emitidos por outra Execução (`trilhas/insumos-planejamento.md`, insumo 46; `trilhas/2026-10-17_execucao-piloto.md`).
- Decisão aplicada: o esquema de log aceita o campo `descarta` (lista de {execucao, motivo, ids_reemitidos}); a marca é uma linha nova, a linha antiga fica como está. `registrar_log.py` recusa marca de Execução que não está nos logs, marca repetida e linha que marca a si mesma. `scripts/conferir_execucoes.py` lê os logs em ordem e aponta ID dado por Execução descartada e usado de novo sem estar em `ids_reemitidos` ("ID reaproveitado"). A linha EX-0176 em `trilhas/logs/2026-12-14_curador.jsonl` marca as três Execuções descartadas do piloto com os IDs reemitidos; a conferência real dá 3 descartadas, 0 ID reaproveitado, 0 problema. Impedir na hora de alocar (no `recorte.py`) é da frente de coleta.
- Precedente documental: `esquemas/valores-provisorios.json` — "Um ID nunca se repete nem se reaproveita; fusão aponta o antigo para o novo (fundido_em) e retirada deixa a marca 'retirado' (l. 585)."; `trilhas/insumos-planejamento.md` — "uma Execução descartada marcada no próprio log, sem apagar a linha e sem ID de registro reaproveitado por outra Execução"; `trilhas/2026-10-17_execucao-piloto.md` — "as saídas foram descartadas antes do commit"
- Artefatos afetados: `esquemas/log.schema.json`, `scripts/registrar_log.py`, `scripts/conferir_execucoes.py`, `trilhas/logs/2026-12-14_curador.jsonl`, `testes/clv02-relatorios/`

### Insumo 63 — relatório do lote conta a triagem do lote
- Pendência ou divergência encontrada: `fila_curadoria.py` conta as Entradas pela Execução que as criou ou pela data; quando a triagem do lote mexe em Entradas antigas, o relatório diz 0 (`trilhas/insumos-planejamento.md`, insumo 63; `trilhas/2026-10-29_K-109/relatorio-lote-1.md`).
- Decisão aplicada: o relatório do lote (`fila_curadoria.py` 0.3) passa a contar, além das criadas, as triadas no lote pela origem de registro das Fontes (Execução ou data do lote): quantas entraram na base, quantas ficaram em quarentena e as Faltas do mesmo dia sem Execução. Com `--conferir`, a Execução do lote que não está nos logs vira problema. No lote real EX-0046 o script dá "Triadas neste lote: 15 (entraram na base 13, em quarentena 2)", o mesmo número do relatório escrito à mão.
- Precedente documental: `trilhas/insumos-planejamento.md` — "o relatório de cada lote dizendo, por script, o que entrou na base, o que ficou em quarentena e as Faltas novas da triagem daquele lote"; `trilhas/2026-10-29_K-109/relatorio-lote-1.md` — "O `fila_curadoria.py` conta as Entradas pela Execução que as criou e não vê a triagem do dia (insumo 63)."
- Artefatos afetados: `scripts/fila_curadoria.py`, `testes/clv02-relatorios/raiz-lote/`, `testes/clv02-relatorios/casos.json`

### Insumo 111 — atraso do main contado com o commit da rodada
- Pendência ou divergência encontrada: o relatório do dia roda antes do commit da própria rodada e diz um commit a menos à frente do main (`trilhas/insumos-planejamento.md`, insumo 111; `RETOMAR.md`).
- Decisão aplicada: sem mexer no workflow (o token da máquina não envia mudança nele), `relatorio_dia.py` 0.4.1 ganha `--commit-da-rodada`: no ramo local `rotinas`, conta `origin/main..HEAD` e soma 1 quando há mudança ainda não gravada, que é o commit que a rodada vai fazer; `rotina_diaria.py` passa a chamar com essa opção. Sem a opção, a conta antiga continua igual. O teste monta um repositório temporário e reprova a conta antiga.
- Precedente documental: `trilhas/insumos-planejamento.md` — "o relatório do dia com o atraso do main contado depois do commit da rodada"; `RETOMAR.md` — "que depende da ordem dos passos no workflow das rotinas"
- Artefatos afetados: `scripts/relatorio_dia.py`, `scripts/rotina_diaria.py`, `testes/clv02-relatorios/teste_ramificacao.py`

### Insumo 137 — estado do Ambiente calculado dos Recortes e da agenda
- Pendência ou divergência encontrada: 69 Ambientes ficam em "não iniciado"/"proposto" e nada calcula o estado a partir dos Recortes (`trilhas/insumos-planejamento.md`, insumo 137).
- Decisão aplicada: valor provisório `estado_ambiente` (regra `estado-ambiente-0.1`) e `scripts/estado_ambientes.py`, que calcula na leitura: monitoramento ativo (ligado na agenda), pausado (na agenda, desligado, com Recorte) ou não iniciado; escavação proposto (sem Recorte), mapeando, minerando ou exaurido (todos os Recortes terminados). Não regrava os arquivos dos Ambientes (nada apaga dado); `--conferir` aponta o que diverge do gravado. O relatório do dia e o relatório do piloto passam a mostrar o estado calculado. Resultado real: 4 ativos, 1 pausado, 64 não iniciados.
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "escavação (proposto → mapeando → minerando → exaurido, sempre por Recorte, a unidade do trabalho de busca, definida abaixo) e monitoramento, que nunca se exaure"; `AGENTS.md` — "o [PROPOSTA] da Fundação vira valor provisório usado"; `trilhas/insumos-planejamento.md` — "o estado de cada ambiente refletindo o que as rotinas fazem, para o relatório do dia e o planejamento lerem sem conferir à mão"
- Artefatos afetados: `esquemas/valores-provisorios.json`, `scripts/estado_ambientes.py`, `scripts/relatorio_dia.py`, `scripts/relatorio_piloto.py`, `testes/clv02-relatorios/raiz-ambientes/`

### Insumo 136 (com 15 e 43) — uma medida única de tokens
- Pendência ou divergência encontrada: a linha do curador soma os subagentes, o Workflow mede de outro jeito, o agente retomado conta a releitura e a tabela da conta mistura medido com estimado (`trilhas/insumos-planejamento.md`, insumos 15, 43 e 136; `trilhas/planejamento/rodadas/2026-11-20_K-004/limpeza/resultado.md`).
- Decisão aplicada: `scripts/medida.py` classifica cada linha de log numa medida (agente, retomada, consumo próprio, agregado do curador, workflow, não medido, zero, teste, hook) e soma só a produção; o agregado do curador e o Workflow aparecem à parte e não somam. O esquema de log ganha `medida` e `retomada_de`, e `registrar_log.py` grava a medida nas linhas novas do curador. A regra vale igual para agente aberto e retomado. Fica parcial: a conversão entre o número do Workflow e o do Agent não tem calibração, e o consumo próprio do curador nas linhas antigas não se recupera sem editar log.
- Precedente documental: `trilhas/insumos-planejamento.md` — "uma única medida de tokens por agente, sem dupla contagem e sem consumo perdido, que o K-005 e a operação possam somar"; `trilhas/planejamento/rodadas/2026-11-20_K-004/limpeza/resultado.md` — "escrever no 136 que a medida única vale igual para agente aberto e retomado."; `trilhas/planejamento/rodadas/2026-11-20_K-004/limpeza/resultado.md` — "Juntar ao 136, mas gravar no 136 a cláusula do Workflow"
- Artefatos afetados: `scripts/medida.py`, `esquemas/log.schema.json`, `scripts/registrar_log.py`, `scripts/relatorio_piloto.py`, `scripts/orcamento.py`, `testes/clv02-relatorios/medida/`

### Insumo 139 — um só leitor da tabela "Semana da conta"
- Pendência ou divergência encontrada: a tabela é lida por duas cópias de `numero()`, uma em `orcamento.py` e outra em `relatorio_piloto.py` (`trilhas/insumos-planejamento.md`, insumo 139).
- Decisão aplicada: `medida.linhas_semana` é o leitor único (pp medido, pp estimado em campo próprio, célula vazia e ilegível separadas); `orcamento.py` e `relatorio_piloto.py` passam a usá-lo e a cópia de `orcamento.py` sai. As saídas que os 6 casos antigos do `orcamento.py` esperam continuam iguais. `medida.py conferir-leitores` prova que os dois scripts leem igual (37 linhas na tabela real).
- Precedente documental: `trilhas/insumos-planejamento.md` — "uma só leitura da tabela da conta, compartilhada pelos scripts, com o estimado num campo próprio"
- Artefatos afetados: `scripts/medida.py`, `scripts/orcamento.py`, `scripts/relatorio_piloto.py`

### Logs com tokens 0 que querem dizer "não medido" (K-004 Bloco 3)
- Pendência ou divergência encontrada: linhas de log gravam tokens 0 para dizer "não medido" porque o esquema não aceita null fora do workflow (`trilhas/planejamento/rodadas/2026-11-27_K-004/reuniao.md`; `trilhas/planejamento/rodadas/2026-11-25_K-011/revisao-claude-26-11.md`).
- Decisão aplicada: o esquema de log aceita `medida: "nao_medido"` com `motivo` obrigatório e tokens e chamadas null; recusa "não medido" sem motivo ou com número. As linhas antigas com 0 não são editadas: o leitor único as conta como "com 0 (não rodou ou sem número)" e as tira da soma e da estimativa do `orcamento.py`.
- Precedente documental: `trilhas/planejamento/rodadas/2026-11-25_K-011/revisao-claude-26-11.md` — "O conserto é no esquema (aceitar null com motivo para sessão de outra LLM)."
- Artefatos afetados: `esquemas/log.schema.json`, `scripts/medida.py`, `scripts/orcamento.py`, `testes/clv02-relatorios/medida/`

### Descontinuação formal do orcamento.py (6 casos da trava) — aberto
- Pendência ou divergência encontrada: tirar o `orcamento.py` de uso exige mudar ou tirar os 6 casos travados dele (`AGENTS.md`).
- Decisão aplicada: não feito. O `orcamento.py` fica, lendo pelo leitor único, e os 6 casos seguem passando sem mudança. A retirada fica aberta até a confirmação de Vicente na trava.
- Precedente documental: `AGENTS.md` — "teste mudado ou tirado só entra com a confirmação de Vicente"; `AGENTS.md` — "sem quebrar testes nem adaptar `orcamento.py` (a descontinuar)"
- Artefatos afetados: nenhum
