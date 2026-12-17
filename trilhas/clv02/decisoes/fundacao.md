# Decisões da frente fundacao (CLV02, 14/12/2026)

Cada bloco diz a pendência, o que se fez, o precedente (cópia exata do arquivo) e os artefatos. Os itens são os blocos 9 e 10 da reunião do K-004 (`trilhas/planejamento/rodadas/2026-11-27_K-004/reuniao.md`). Os números citados saíram dos comandos de `trilhas/clv02/frentes/fundacao.json`.

### Insumo bloco 9 — escrever a Fundação v0.3 no mesmo lugar
- Pendência ou divergência encontrada: a pauta pede a versão nova a partir da lista V-01 a V-39, dos 12 fundamentos e das 9 referências conferidas antes; a Fundação estava na v0.2 (`trilhas/planejamento/rodadas/2026-11-27_K-004/reuniao.md`, bloco 9).
- Decisão aplicada: a v0.3 foi escrita em `00_Fundacao_Cultura_Liquida.md`, no mesmo arquivo e no mesmo padrão (cabeçalho com versão, data, quem escreveu, "O que mudou" e Sumário; marcadores de status; §0 a §11; Anexos A a E). A v0.2 fica no histórico do Git (commit 116cc532), e o "O que mudou da v0.1 para a v0.2" fica no cabeçalho como registro histórico. Cada item V-nn tem um trecho literal no texto, na seção que ele muda, listado em `mapa-v.json`.
- Precedente documental: `trilhas/planejamento/rodadas/2026-11-27_K-004/reuniao.md` — "**Escrever a Fundação** (V-01 a V-39 de `proxima-versao.md`, os 12 fundamentos, as 9 referências da `base.md` §7 conferidas antes)"
- Artefatos afetados: `00_Fundacao_Cultura_Liquida.md`; `trilhas/2026-12-14_fundacao-v0.3/mapa-v.json`.

### Insumo bloco 9 — quem escreveu esta versão
- Pendência ou divergência encontrada: a v0.2 dizia que fora escrita pelos agentes de `.claude/`; a versão nova tem outra origem (`trilhas/planejamento/proxima-versao.md`, V-01).
- Decisão aplicada: o cabeçalho diz que a versão é da sessão de planejamento, escrita no K-004, bloco 9, conferida por script no bloco 10, e que não registra aprovação de Vicente.
- Precedente documental: `trilhas/decisoes/D-035.json` — "Durante a execução não se escreve versão nova da Fundação; versão nova é da sessão de planejamento de melhorias."
- Artefatos afetados: `00_Fundacao_Cultura_Liquida.md` (cabeçalho).

### Insumo bloco 9 — conferir as referências antes de usar
- Pendência ou divergência encontrada: as 9 referências da base da lógica estavam todas sem conferência (`trilhas/2026-11-22_logica/base.md`, §7).
- Decisão aplicada: conferiu-se a existência e os dados bibliográficos de cada obra (a sexta referência tem duas obras, logo 10 linhas); o conteúdo de nenhuma foi lido. Cinco chegaram ao nível oficial (página da editora, do periódico ou do evento); da Costa (1989) ficou secundária (só o catálogo EuDML); da Costa e French (2003), da Costa e Carnielli (1986), Coniglio e da Costa e Krause ficaram não conferidas. As não oficiais ficam com `usar_como_apoio: false`: o rótulo delas só aparece no Anexo C (C.4), e o §2.2 fala só da "linha de lógicas paraconsistentes de Newton da Costa", sem se apoiar em obra. Registrou-se uma correção: o arXiv math/0108036, dado na base como versão das LFIs, é outro trabalho.
- Precedente documental: `trilhas/2026-11-22_logica/base.md` — "só o resumo de busca foi lido, não os textos."
- Artefatos afetados: `trilhas/2026-12-14_fundacao-v0.3/referencias.json`; `00_Fundacao_Cultura_Liquida.md` (Anexo C, C.4; §2.2).

### Insumo bloco 9 — o quadro lógico da voz própria (§2.2)
- Pendência ou divergência encontrada: o [ABERTO] (i) da D-061, regra ou declaração, fechado pela D-062 (`trilhas/decisoes/D-062.json`).
- Decisão aplicada: o §2.2 declara o quadro, numa tabela dos cinco lugares de `base.md` §4, com a identidade da CLB no tempo como primeiro caso a observar, e diz que é declaração, não regra; nada muda no código.
- Precedente documental: `trilhas/decisoes/D-062.json` — "declara-se agora o quadro lógico da voz própria (os cinco lugares de base.md §4), com a identidade da CLB no tempo (código fixo, prática que muda) como primeiro caso a observar; regra explícita só quando um caso real pedir; nada muda no código agora."
- Artefatos afetados: `00_Fundacao_Cultura_Liquida.md` (§2.2).

### Insumo bloco 9 — a página fixa dos vieses (§2.3)
- Pendência ou divergência encontrada: o [ABERTO] (ii) da D-061; a reunião lista nove vieses, e a tabela de `base.md` §5 tem catorze (`trilhas/planejamento/rodadas/2026-11-27_K-004/reuniao.md`, 1.2).
- Decisão aplicada: a página fixa traz os catorze vieses da tabela de `base.md` §5, que contém os nove da reunião; o bloco gerado por script fica como módulo no backlog, e no campo de ação vale o carimbo mínimo.
- Precedente documental: `trilhas/decisoes/D-062.json` — "No wiki inteiro, uma página fixa com os vieses estruturais (texto, vai à escrita da Fundação) e um bloco gerado por script a partir do alcance dos logs (módulo)."
- Artefatos afetados: `00_Fundacao_Cultura_Liquida.md` (§2.3); `scripts/checar_fundacao.py` (`VIESES`).

### Insumo bloco 9 — os doze fundamentos (§2.1)
- Pendência ou divergência encontrada: os fundamentos estavam só nos registros do K-011 e da D-061 (`trilhas/planejamento/rodadas/2026-11-25_K-011/fundamentos.md`).
- Decisão aplicada: o §2.1 traz os doze, numerados, com os pontos 6 e 7 já com a leitura da D-062 (o estado inconsistente é gatilho para reler, nunca veredito).
- Precedente documental: `trilhas/decisoes/D-062.json` — "o 143 junta-se ao 144, e os dois se dissolvem no texto dos fundamentos 6 e 7 (o estado 'inconsistente' é gatilho para reler, nunca veredito)"
- Artefatos afetados: `00_Fundacao_Cultura_Liquida.md` (§2.1).

### Insumo V-35 — o verificador volta a cobrar as decisões novas
- Pendência ou divergência encontrada: `scripts/checar_fundacao.py` só conhecia a v0.2 (D-015 a D-030); a lista pede que cobre as D-031 em diante e que os termos-chave das novas entrem nas essências (`trilhas/planejamento/proxima-versao.md`, V-35).
- Decisão aplicada: o verificador ganhou o modo da v0.3, escolhido pelo cabeçalho do texto (D-015 a D-064, os doze fundamentos, os cinco lugares, os catorze vieses, a linguagem do domínio, `--mapa` e `--referencias`), sem mudar o resultado na v0.1 e na v0.2 gravadas. Os termos-chave das D-036 a D-064 ficaram num arquivo novo, `essencias-d036-d064.json` (o `--essencias` aceita mais de um), porque o `essencias.json` é citado por casos travados e mudá-lo pede a confirmação de Vicente.
- Precedente documental: `scripts/trava_testes.py` — "o conteúdo de cada arquivo ou pasta que ele cita dentro das pastas de teste (testes/,"
- Artefatos afetados: `scripts/checar_fundacao.py`; `.claude/skills/escrever-secao-fundacao/referencias/essencias-d036-d064.json`; `testes/clv02-fundacao/casos.json` e `fixtures/`.

### Insumo V-33 — o Anexo E gerado do registro
- Pendência ou divergência encontrada: o Anexo E era a tabela da pesquisa de 15/10, com os ambientes como candidatos (`trilhas/planejamento/proxima-versao.md`, V-33).
- Decisão aplicada: `scripts/gerar_anexo_e.py --de-ambientes` gera a tabela de `ambientes/` com o estado calculado (regra `estado-ambiente-0.1`), e `--conferir` confere código e nome contra o registro. O Anexo E passou a "Ambientes registrados", com uma tabela só de 69 linhas, o que mantém a contagem do `semear_ambientes.py --conferir`.
- Precedente documental: `trilhas/planejamento/proxima-versao.md` — "gerado de `ambientes/` (bloco 3) com o estado de cada ambiente testado, em vez da pesquisa de 15/10"
- Artefatos afetados: `scripts/gerar_anexo_e.py`; `00_Fundacao_Cultura_Liquida.md` (Anexo E); `testes/clv02-fundacao/fixtures/anexo-e-sem-um.md`.

### Insumo V-29 — as perguntas respondidas saem do §10
- Pendência ou divergência encontrada: o §10 misturava perguntas abertas e respondidas (`trilhas/planejamento/proxima-versao.md`, V-29).
- Decisão aplicada: o §10 virou uma tabela de insumos com "aonde quer chegar" (do mapa de decisões e perguntas de 17/10) e os números do relatório do piloto, mantendo a numeração antiga; as respondidas (6, 9, 10 e 15) ficam listadas no fim da seção, com a decisão que as responde.
- Precedente documental: `trilhas/planejamento/proxima-versao.md` — "a pergunta 12 relida com a D-037; as respondidas vão para a trilha"
- Artefatos afetados: `00_Fundacao_Cultura_Liquida.md` (§10).

### Insumo bloco 10 — conferir e fechar, sem aprovar em nome de Vicente
- Pendência ou divergência encontrada: a pauta do bloco 10 junta a conferência por script e a aprovação de Vicente (`trilhas/planejamento/rodadas/2026-11-27_K-004/reuniao.md`, bloco 10).
- Decisão aplicada: a conferência foi feita por script até passar (`checar_fundacao.py` com 0 achados no modo da v0.3; `comparar_anexos.py` idêntico contra a v0.1 e a v0.2; `gerar_anexo_e.py --conferir` sem problema), e os comandos viraram casos de teste. A aprovação não foi escrita: o cabeçalho diz que a versão não registra aprovação dele, e a nota `leitura-vicente.md` deixa o texto pronto para a leitura.
- Precedente documental: `trilhas/planejamento/rodadas/2026-11-27_K-004/reuniao.md` — "| 10 | **Conferir e fechar:** `checar_fundacao.py`, `comparar_anexos.py`, aprovação de Vicente | script; Vicente aprova |"
- Artefatos afetados: `testes/clv02-fundacao/casos.json`; `trilhas/2026-12-14_fundacao-v0.3/leitura-vicente.md`.
