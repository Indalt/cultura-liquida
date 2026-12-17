# Decisões da frente planejamento (CLV02, 14/12/2026)

Cada bloco diz a pendência, o que se fez, o precedente (cópia exata do arquivo) e os artefatos. Os números citados saíram dos comandos indicados em `trilhas/clv02/frentes/planejamento.json`. Nenhum modelo de IA foi chamado e nenhuma Entrada foi lida.

### Insumo K-005 — m e k da conversa principal ficam provisórios
- Pendência ou divergência encontrada: a 3ª passada do K-005 pede os números da D-038 e do registro calibrados pela medida (`trilhas/planejamento/quadro.md`, cartão K-005; bloco 6 da reunião do K-004). O ajuste pp = m + k × tokens ÷ 100 mil nas 17 conversas de desenvolvimento com A0, A1, pp e tokens lidos dá m ≈ 7,22 e k ≈ 0,44, com resíduo máximo de 16,78 pp.
- Decisão aplicada: o ajuste só calibra quando todo resíduo cabe no erro da leitura (±1 pp), o critério com que a 1ª passada aceitou o seu; não cabe, então `orcamento.conversa_principal_pp` (2) e `orcamento.pp_por_100mil_tokens` (1,6) ficam provisórios, cada um com o bloco `medida` (situação "sem medida", motivo, fonte, comando) e, para a conversa principal, o piso medido: 2,00 pp, o menor pp de 4 conversas de desenvolvimento sem agentes.
- Precedente documental: `trilhas/planejamento/rodadas/2026-10-23_K-005/relatorio.md` — "Os resíduos (0,24; −1,07; 0,60) cabem no ±1 das leituras."
- Artefatos afetados: `scripts/calibrar_numeros.py`; `scripts/medida.py` (`ler_tokens`, A0, A1 e tokens em `linhas_semana`); `esquemas/valores-provisorios.json` (`orcamento.medida`); `testes/clv02-planejamento/calibrar/`.

### Insumo K-005 — erro da leitura de ±1 pp
- Pendência ou divergência encontrada: o critério de "cabe no erro" precisa de um número; nenhum valor do registro o dá (`esquemas/valores-provisorios.json`).
- Decisão aplicada: `ERRO_LEITURA_PP = 1.0` em `scripts/calibrar_numeros.py`, a precisão de cada leitura inteira da conta.
- Precedente documental: `trilhas/planejamento/rodadas/2026-10-23_K-005/relatorio.md` — "Cada leitura é inteira: cada diferença tem ±1 pp."
- Artefatos afetados: `scripts/calibrar_numeros.py`.

### Insumo K-005 — estimativa do lote sem medida: medida, sem troca
- Pendência ou divergência encontrada: `orcamento.estimativa_sem_medida` vale 96.520 tokens, "a média dos 10 lotes Sonnet dos logs" na 1ª passada; a mesma regra sobre os logs de hoje dá 100.728 tokens. Um caso travado (`.claude/skills/executar-brief/exemplos/casos.json`, D-059) espera o texto "96.520 tokens, rastreador/consulta sem medida".
- Decisão aplicada: a medida fica gravada no bloco `medida` (valor medido 100.728, troca false, com o porquê); o valor segue 96.520. Trocar muda um caso travado, o que esta frente não está autorizada a fazer; vai em "para_o_orquestrador".
- Precedente documental: `trilhas/planejamento/rodadas/2026-10-23_K-005/relatorio.md` — "a última medida do mesmo agente com a mesma habilidade, tirada dos logs; sem medida, **96.520 tokens** (a média dos 10 lotes Sonnet dos logs)"
- Artefatos afetados: `esquemas/valores-provisorios.json` (`orcamento.medida.estimativa_sem_medida`); `scripts/calibrar_numeros.py`.

### Insumo K-005 — lote de máquina trocado pelo medido (15 → 16)
- Pendência ou divergência encontrada: `lote_maquina` vale 15 e diz que se calibra no K-005 com o custo medido por lote; o registro já tem `lote_rotina_ia` (dimensionar-0.1), tirado do custo medido do avaliador e do auditor nas rodadas de 13/11/2026, com lote 16, que `rotina_ia.py dimensionar --conferir` confere.
- Decisão aplicada: `lote_maquina` passa a 16, com o bloco `medida` (situação "medido", troca true, fonte `lote_rotina_ia`). O registro sobe para a versão 0.6.0.
- Precedente documental: `esquemas/valores-provisorios.json` — "K-005, com o custo medido por lote"
- Artefatos afetados: `esquemas/valores-provisorios.json` (`lote_maquina`); `scripts/calibrar_numeros.py`.

### Insumo K-005 — amostra, fila da curadoria e valências seguem provisórias, com o piso
- Pendência ou divergência encontrada: os 15 itens da amostra e os 15 cartões da semana de curadoria são números da D-038 provisórios até o K-005; os logs medem só o custo de 2 leituras de amostra (76.033 e 86.715 tokens); a tabela "Horas de Vicente" tem 0 de 2 semanas com horas; nenhum log mede a escala de valências.
- Decisão aplicada: os três ficam provisórios, cada um com o bloco `medida` dizendo o que se mediu (o piso: leituras e tokens da amostra; semanas na tabela e semanas com horas) e o motivo; nenhum número inventado.
- Precedente documental: `trilhas/decisoes/D-038.json` — "Os números destes padrões e leituras (por exemplo, os 15 itens da amostra e os 15 cartões da semana de curadoria) são provisórios até o K-005."
- Artefatos afetados: `esquemas/valores-provisorios.json` (`amostra_sorteada.medida`, `fila_curadoria.medida`, `escala_valencias.medida`).

### Insumo K-006 — modelo do agente de melhorias
- Pendência ou divergência encontrada: o agente novo (`.claude/agents/melhorias.md`) precisa de modelo e esforço no frontmatter; o cartão K-006 não os diz.
- Decisão aplicada: Sonnet 5.5, esforço alto, como os subagentes do projeto; a linha do agente na tabela do AGENTS.md vai em "para_o_orquestrador" (a manutenção acusa "agente melhorias fora da tabela do AGENTS.md").
- Precedente documental: `AGENTS.md` — "**D-027:** execução em Opus 5.5 médio, subagentes em Sonnet 5.5 alto; depois, o modelo de cada tarefa escolhido por teste."
- Artefatos afetados: `.claude/agents/melhorias.md`.

### Insumo K-006 — as habilidades do ciclo, com triar-contribuicao
- Pendência ou divergência encontrada: o bloco 7 da reunião fala em três habilidades (consolidar, medir-custo, preparar-tarefa); o cartão cita também a triagem na fase 2.
- Decisão aplicada: quatro habilidades novas no formato de `registrar-melhoria` (consolidar-para-planejamento, medir-custo, preparar-tarefa, triar-contribuicao), cada uma com `exemplos/` e passos que apontam scripts existentes; o agente lista as cinco. A estrutura é conferida por `testes/clv02-planejamento/conferir_melhorias.py`.
- Precedente documental: `trilhas/planejamento/quadro.md` — "(consolidar-para-planejamento, preparar-tarefa, medir-custo; triar-contribuicao na fase 2)"
- Artefatos afetados: `.claude/skills/consolidar-para-planejamento/`, `.claude/skills/medir-custo/`, `.claude/skills/preparar-tarefa/`, `.claude/skills/triar-contribuicao/`; `scripts/preparar_tarefa.py`; `testes/clv02-planejamento/conferir_melhorias.py`; `testes/clv02-planejamento/claude-erro/`.

### Insumo 18 — conferência do quadro e do mapa a cada rodada
- Pendência ou divergência encontrada: a checagem do mapa mora na trilha do K-001 e rodou uma vez (`trilhas/insumos-planejamento.md`, insumo 18).
- Decisão aplicada: `scripts/conferir_quadro.py` (conferir-quadro-0.1) confere cartões únicos, cada K da seção 6 do mapa no quadro (o cartão-mãe vale pelos sub-cartões) e a sincronia entre a tabela de insumos e o título da seção 6; a habilidade consolidar-para-planejamento o chama. O `checar_mapa.py` do K-001 fica como registro daquela rodada.
- Precedente documental: `trilhas/insumos-planejamento.md` — "um script do planejamento, com caso que passa e caso que reprova, que confere o mapa e o quadro a cada rodada; cartão K-006"
- Artefatos afetados: `scripts/conferir_quadro.py`; `testes/clv02-planejamento/raiz/`, `testes/clv02-planejamento/quadro-erro/`.

### Insumo K-007 — o critério do gatilho da fase 2
- Pendência ou divergência encontrada: o K-007 pede avaliar o gatilho; as três condições estão na Fundação como [PROPOSTA], sem regra executável.
- Decisão aplicada: `gatilho_fase2` entra no registro (gatilho-fase2-0.1) e `scripts/gatilho_fase2.py` o confere: (1) CL-0001 em "ficha montada" ou "publicada" com o arquivo da ficha; (2) as últimas 4 semanas da tabela "Horas de Vicente", lidas por `medida.py`, todas medidas e nenhuma acima de 3 h; (3) licença, aviso de privacidade e canal com o titular apontando D-nnn VIGENTES e confirmadas. No projeto hoje: condição 1 atende, 2 não medida, 3 não atende; o gatilho está fechado.
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "2. as horas reais de 4 semanas couberam em 1 a 3 h;"
- Artefatos afetados: `scripts/gatilho_fase2.py`; `scripts/medida.py` (`horas_semanas`); `esquemas/valores-provisorios.json` (`gatilho_fase2`); `testes/clv02-planejamento/raiz/`, `testes/clv02-planejamento/gatilho/`, `testes/clv02-planejamento/decisoes-sem-confirmacao/`, `testes/clv02-planejamento/raiz-fechada/`.

### Insumo K-007 — "couberam em 1 a 3 h" lido como teto de 3 h
- Pendência ou divergência encontrada: uma semana com menos de 1 h cabe ou não? A Fundação não diz piso de horas.
- Decisão aplicada: só o teto de 3 h reprova; semana com célula "não informado" conta como não medida, não como zero.
- Precedente documental: `AGENTS.md` — "**D-016:** Vicente tem 1 a 3 h por semana de curadoria; os "15" nunca são teto de coleta."
- Artefatos afetados: `scripts/gatilho_fase2.py`; `esquemas/valores-provisorios.json` (`gatilho_fase2.teto_horas_semana`).

### Insumo K-007 — as decisões do degrau 2 ficam em aberto no registro
- Pendência ou divergência encontrada: licença, aviso de privacidade e canal com o titular são da frente legal e do K-010; nenhuma D-nnn as toma hoje.
- Decisão aplicada: `gatilho_fase2.degrau2` fica com os três campos null; a condição 3 sai "não atende" até alguém gravar as D-nnn. Esta frente não escreve decisão.
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "3. as decisões do degrau 2 do §5.4 (licença, aviso de privacidade, canal com o titular) estão tomadas."
- Artefatos afetados: `esquemas/valores-provisorios.json` (`gatilho_fase2.degrau2`).

### Insumo K-008 — triagem de contribuição por script, sem abrir canal
- Pendência ou divergência encontrada: o K-008 desenha a porta pelo quadro (Issues, formulários, tokens próprios, LGPD e consentimento). LGPD e consentimento são da frente legal; abrir formulário de issue agora abriria um canal na fase 1.
- Decisão aplicada: só a parte de código: `scripts/triar_contribuicao.py` (triar-contribuicao-0.1) recusa com o gatilho fechado, recusa dado pessoal pelos padrões do pre-commit, confere o alvo (cartão ou insumo) e devolve o insumo proposto validado no esquema de insumo, para quem não o propôs gravar. Não se criou formulário em `.github/` nem nada de tokens, LGPD ou consentimento.
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "**[VIGENTE] A fase 1 não recebe contribuições externas** (decisão de 16/10; D-026)"
- Artefatos afetados: `scripts/triar_contribuicao.py`; `.claude/skills/triar-contribuicao/`; `testes/clv02-planejamento/contribuicao/`.

### Insumo K-008 — o caso de teste com e-mail fictício
- Pendência ou divergência encontrada: provar que a triagem recusa dado pessoal pede uma fixture com e-mail fictício, que `procurar_dado_pessoal.py --git` acusaria.
- Decisão aplicada: o caminho `testes/clv02-planejamento/contribuicao/erro-dado-pessoal.json` entra em `FIXTURES_COM_DADO_FICTICIO`; só a varredura de arquivos o pula, e a função `achar()` usada pela triagem continua acusando.
- Precedente documental: `scripts/procurar_dado_pessoal.py` — "# Casos de teste que DEVEM conter um dado pessoal fictício para provar que o registrar_log.py o recusa."
- Artefatos afetados: `scripts/procurar_dado_pessoal.py`; `testes/clv02-planejamento/contribuicao/erro-dado-pessoal.json`.

### Insumo K-009 — a fila e o gatilho da revisão de essencialidade
- Pendência ou divergência encontrada: a revisão é "depois das coletas e verificações da fase 1"; hoje 3.173 de 3.207 Entradas estão em bruto.
- Decisão aplicada: fica pronta a fila e o critério, não a revisão: `scripts/essencialidade.py` (essencialidade-0.1) lista as regras de organização (valores do registro), as listas da triagem fixa e as barreiras jurídicas (Faltas impedimento_juridico), marca quem cita norma (obrigação legal possível) e reprova barreira sem porquê ou caminho; o gatilho é nenhuma Entrada em "bruto", lido só pelo campo de estado.
- Precedente documental: `AGENTS.md` — "**D-025:** as regras valem "de início" e são proporcionais; revisão de essencialidade depois da fase 1; obrigação legal nunca se despreza; toda barreira jurídica traz porquê e caminho de liberação."
- Artefatos afetados: `scripts/essencialidade.py`; `esquemas/valores-provisorios.json` (`essencialidade`); `testes/clv02-planejamento/essencialidade/`.

### Insumo K-207 — a fila das CLB candidatas, sem leitura
- Pendência ou divergência encontrada: o cartão pede cada CLB candidata vista; ver cada uma pede ler Entradas ou buscar fontes, o que esta onda não faz.
- Decisão aplicada: `scripts/fila_clb_candidatas.py` (fila-clb-candidatas-0.1) lê a lista de `trilhas/planejamento/clb-candidatas.md` e devolve a fila na ordem (com CL primeiro, depois mais Entradas, depois o nome) e o próximo passo de cada uma, para o pipeline do projeto; linha que não se lê reprova o `--conferir`. Hoje: 27 candidatas, 3 com CL, 0 linhas ilegíveis.
- Precedente documental: `trilhas/planejamento/quadro.md` — "cada CLB candidata vista, sem pressa; nenhuma chamada a Vicente"
- Artefatos afetados: `scripts/fila_clb_candidatas.py`; `esquemas/valores-provisorios.json` (`fila_clb_candidatas`); `testes/clv02-planejamento/clb/`.
