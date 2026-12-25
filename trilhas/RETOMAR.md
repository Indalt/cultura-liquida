# RETOMAR — Cultura Líquida

**Como usar (vale para qualquer agente: Claude Code, Antigravity, AGENTES):**
- Três partes, nesta ordem: **Última passagem**, **Em aberto**, **Próximo**. Nada fora delas.
- **Última passagem:** só a mais recente; quem entra **substitui** a anterior (o histórico fica no Git: `git log -p trilhas/RETOMAR.md`). Diz só o que foi **realizado e modificado** (arquivos, commit), sem narrativa.
- **Em aberto:** tudo o que está pendente — pendência, revisão, problema, manutenção, trilha, reunião, ideia — **uma linha por item**: `- [tipo] dd/mm · o quê → onde está o detalhe`. O detalhe nunca vai aqui; fica no arquivo apontado (ou nos registros do próprio agente). Item resolvido **sai** da lista (o porquê vai na mensagem do commit).
- **Próximo:** no máximo 3 linhas.
- **Teto:** 120 linhas e 15 KB; linha de item até 300 caracteres. `python scripts/manutencao.py --olhar retomar` avisa quando passar.

## Última passagem
- **25/12/2026 · Claude Code (Opus 5.6), ramo `linhagens-das-fontes`, fora do `main`:** a correção da Fundação v0.3 (Duet), a contagem das origens e a D-067 estão no mesmo ramo, e a D-067 foi executada: origem e quase cópia por script (`scripts/deduplicar.py --fontes`; nenhum grau mudou), divergência com o nome de quem diz cada lado (`scripts/montar_programa.py`), pre-commit só com os casos ligados ao que mudou (`scripts/rodar_testes.py --mudados`), a rodada de IA dos cinco casos (EX-0189) e a Fundação com as D-065 a D-067 (`trilhas/2026-12-14_fundacao-v0.3/leitura-vicente.md`).

## Em aberto
- [revisão] 25/12 · o conjunto (Fundação, origens, D-067) espera o sim de Vicente para ir ao `main`; o sim não aprova o texto da Fundação → ramo `linhagens-das-fontes`
- [revisão] 25/12 · os cinco casos: 2 contradições (PR-0065, 0401), 2 nenhuma das duas (PR-0019, 0295), 1 sem decisão (PR-0073); a PR-0295 tem o trecho marcado como contrário, e ele diz o mesmo que ela → `trilhas/logs/2026-12-25_general-purpose.jsonl`, EX-0189
- [reunião] 25/12 · FO-0007 e FO-0010: 49 janelas iguais, abaixo de 80, ligadas por prova anterior; separá-las levaria a PR-0006 a "verdadeiro" → `trilhas/logs/2026-12-25_curador.jsonl`, EX-0190
- [reunião] 25/12 · três pontos em que as decisões novas contradizem a Fundação: quem opera o quê, "paracompleto" quando há os dois lados, onde a leitura em massa roda → `trilhas/2026-12-14_fundacao-v0.3/leitura-vicente.md`
- [reunião] 25/12 · divisão do trabalho entre Antigravity e Duet: entendimento devolvido a Vicente; vira decisão só depois do sim → `AGENTS.md`, "Como se decide e se trabalha"
- [pendência] 25/12 · dizer na defesa do projeto que a primeira versão traz só as vozes publicadas por instituições e academia → D-067, item 5; `00_Fundacao_Cultura_Liquida.md`, §2.3
- [duet] 25/12 · `fila_ia.py` não reconhece "família do insumo": 94 Entradas na faixa errada; testes antes → `trilhas/insumos-planejamento.md`, insumo 149
- [duet] 25/12 · conferir-fato: trocar o cabeçalho de navegador pelo que identifica o robô, com o espelho da Câmara → `trilhas/insumos-planejamento.md`, insumo 150
- [reunião] 25/12 · a faixa 2 da fila pega qualquer título com "bebida" (57 obras) → `trilhas/insumos-planejamento.md`, insumo 151
- [reunião] 25/12 · leitura em massa: Colab (Vicente, 24/12) ou rotina do Claude (D-056); acertar antes de qualquer leitura → `trilhas/insumos-planejamento.md`, insumo 152
- [pendência] 24/12 · `montar_casos.py` está atrás do exemplo do RC-0010: rodá-lo desfaz o conserto de 12/11 (a trava pega); pôr nele a mudança antes de regravar → `testes/rodada-b/montar_casos.py`
- [reunião] 24/12 · cada log de agente muda a média medida e reprova `calibrar_numeros.py --conferir`; refazer a medida é do planejamento. Até lá, falta o log completo do auditor da troca de exemplo (Sonnet 5.5, 68.764 tokens, 13 chamadas) → `scripts/calibrar_numeros.py`
- [pendência] 24/12 · a ficha e as aulas da cajuína ainda dizem os graus antigos e, na PR-0065 e na PR-0401, "paracompleto" ou "não bastam"; refazer depois do sim → `acervo/fichas/CL-0001.md`, `campo_de_acao/aulas-cajuina/`
- [pendência] 24/12 · linhagens: 4 obras não abriram nesta leitura (FO-0015, 0017, 0018, 0025) ou não têm trecho usado (FO-0012, 0013, 0016, 0026); conferir quando houver Evidência delas → `acervo/fontes/`
- [reunião] 27/11 · K-004 em Fazendo: do que falta, a leitura da Fundação v0.3 por Vicente (pronta desde 24/12 → `trilhas/2026-12-14_fundacao-v0.3/leitura-vicente.md`) e a 3ª passada do K-005 com medida nova → `trilhas/clv02/TRILHAS.md` seção 2
- [revisão] 10/12 · K-121: leitura de Vicente das aulas da cajuína; com o "de acordo", o par real vai aos exemplos da planejar-aulas → `campo_de_acao/aulas-cajuina/`
- [pendência] 24/12 · autores de 34 Fontes, pela página de cada obra → `trilhas/clv02/conferencia-2026-12-24.md`, achado 22
- [problema] 24/12 · "curador" nomeia a pessoa e o agente, inclusive na trava dos testes → `trilhas/clv02/conferencia-2026-12-24.md`, achados 27 e 28
- [pendência] 24/12 · itens dados como resolvidos que estão em parte: 52, 58, 62, 94, 140, 145 e 148 (scripts prontos que nada usa ainda) → `trilhas/clv02/conferencia-2026-12-24.md`, achados 0 a 6
- [pendência] 24/12 · leitura com IA: lote de prova, depois as faixas 1 e 2 (108 Entradas); o gasto é de Vicente → `trilhas/clv02/conferencia-2026-12-24.md`, achados 18 e 19
- [pendência] 24/12 · etapa que leva Evidência nova a Termo, ficha e grafo → `trilhas/clv02/conferencia-2026-12-24.md`, achado 20
- [pendência] 17/12 · fontes novas (Biblioteca Curt Nimuendajú, grupo nimuendaju, hemerotecas) desligadas até medir o acesso → `trilhas/clv02/fontes-novas.md`
- [pendência] 15/12 · atos de Vicente: licença, publicar a ficha, SisGen só para outras bebidas, termos do Internet Archive → `trilhas/clv02/atos-do-curador.md`
- [manutenção] 24/12 · proteção do main contra envio direto da rotina com IA, antes de ligar a leitura → `trilhas/clv02/conferencia-2026-12-24.md`, achado 14
- [manutenção] 24/12 · quadro: o K-205 ainda está em "A fazer", e a F-0032 já está liberada (D-065, item 3) → `trilhas/planejamento/quadro.md`
- [manutenção] 24/12 · o AGENTES lê `RETOMAR.md` na raiz; este fica em `trilhas/`: ajustar lá → `trilhas/clv02/conferencia-2026-12-24.md`, achado 33
- [problema] 10/12 · fontes da rotina que caem de vez em quando (AM-0021, AM-0022); não depende do sistema, acompanhar → Issue #1
- [pendência] 14/11 · estacionados K-125, K-115b, K-115c → `trilhas/planejamento/quadro.md`
- [trilha] 11/12 · Jogo (frente paralela, fora do quadro): cenários, vozes, teste em celular; base não verificada; imagens esperam chave e teto → `Jogo/README.md`

## Próximo
- Com o sim de Vicente, juntar o ramo ao `main` e refazer a ficha CL-0001 e as aulas da cajuína com os graus e as frases novas.
- Vicente lê a Fundação v0.3. Da sessão: os autores das 34 Fontes (achado 22), que retêm a maior parte das Evidências no site.
- Regras: `AGENTS.md`; mapa: `trilhas/INDICE.md`; o dia: `python scripts/relatorio_dia.py`.
