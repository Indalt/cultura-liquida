# RETOMAR — Cultura Líquida

**Como usar (vale para qualquer agente: Claude Code, Antigravity, AGENTES):**
- Três partes, nesta ordem: **Última passagem**, **Em aberto**, **Próximo**. Nada fora delas.
- **Última passagem:** só a mais recente; quem entra **substitui** a anterior (o histórico fica no Git: `git log -p trilhas/RETOMAR.md`). Diz só o que foi **realizado e modificado** (arquivos, commit), sem narrativa.
- **Em aberto:** tudo o que está pendente — pendência, revisão, problema, manutenção, trilha, reunião, ideia — **uma linha por item**: `- [tipo] dd/mm · o quê → onde está o detalhe`. O detalhe nunca vai aqui; fica no arquivo apontado (ou nos registros do próprio agente). Item resolvido **sai** da lista (o porquê vai na mensagem do commit).
- **Próximo:** no máximo 3 linhas.
- **Teto:** 120 linhas e 15 KB; linha de item até 300 caracteres. `python scripts/manutencao.py --olhar retomar` avisa quando passar.

## Última passagem
- **25/12/2026 · Claude Code (Opus 5.6), ramo `linhagens-das-fontes`, fora do `main`:** registrada a D-067 (fonte nomeada, quase cópia só com metadados, vozes da primeira versão, IA com pergunta fechada, testes), com as falas em `trilhas/2026-11-22_logica/falas-vicente.md`. Nenhum código mudou. O commit anterior do ramo (d8915c92) traz a contagem das origens: Proposições em "verdadeiro" de 52 para 9, Arestas de 6 para 4; suíte no GitHub: 688 OK, 3 pendentes.

## Em aberto
- [pendência] 25/12 · executar a D-067: script das origens e das quase cópias, frase da divergência, testes no commit, página de vieses e a rodada de IA dos 5 casos (PR-0019, 0065, 0073, 0295, 0401) → `trilhas/decisoes/D-067.json`
- [revisão] 24/12 · linhagens: falta o de acordo de Vicente para juntar ao `main` → ramo `linhagens-das-fontes`, campo `linhagem` em `acervo/fontes/`
- [pendência] 24/12 · `montar_casos.py` está atrás do exemplo do RC-0010: rodá-lo desfaz o conserto de 12/11 (a trava pega); pôr nele a mudança antes de regravar → `testes/rodada-b/montar_casos.py`
- [reunião] 24/12 · cada log de agente muda a média medida e reprova `calibrar_numeros.py --conferir`; refazer a medida é do planejamento. Até lá, falta o log completo do auditor da troca de exemplo (Sonnet 5.5, 68.764 tokens, 13 chamadas) → `scripts/calibrar_numeros.py`
- [pendência] 24/12 · linhagens: a ficha e as aulas da cajuína ainda dizem os graus antigos ("fontes independentes concordam"); refazer depois do de acordo → `acervo/fichas/CL-0001.md`, `campo_de_acao/aulas-cajuina/`
- [pendência] 24/12 · linhagens: 4 obras não abriram nesta leitura (FO-0015, 0017, 0018, 0025) ou não têm trecho usado (FO-0012, 0013, 0016, 0026); conferir quando houver Evidência delas → `acervo/fontes/`
- [reunião] 27/11 · K-004 em Fazendo: do que falta, a leitura da Fundação v0.3 por Vicente e a 3ª passada do K-005 com medida nova → `trilhas/clv02/TRILHAS.md` seção 2
- [revisão] 10/12 · K-121: leitura de Vicente das aulas da cajuína; com o "de acordo", o par real vai aos exemplos da planejar-aulas → `campo_de_acao/aulas-cajuina/`
- [pendência] 24/12 · Fundação v0.3: corrigir as contradições com o sistema antes da leitura de Vicente → `trilhas/clv02/conferencia-2026-12-24.md`, achado 41
- [pendência] 24/12 · autores de 34 Fontes, pela página de cada obra → `trilhas/clv02/conferencia-2026-12-24.md`, achado 22
- [problema] 24/12 · "curador" nomeia a pessoa e o agente, inclusive na trava dos testes → `trilhas/clv02/conferencia-2026-12-24.md`, achados 27 e 28
- [pendência] 24/12 · itens dados como resolvidos que estão em parte: 52, 58, 62, 94, 140, 145 e 148 (scripts prontos que nada usa ainda) → `trilhas/clv02/conferencia-2026-12-24.md`, achados 0 a 6
- [pendência] 24/12 · leitura com IA: lote de prova, depois as faixas 1 e 2 (108 Entradas); o gasto é de Vicente → `trilhas/clv02/conferencia-2026-12-24.md`, achados 18 e 19
- [pendência] 24/12 · etapa que leva Evidência nova a Termo, ficha e grafo → `trilhas/clv02/conferencia-2026-12-24.md`, achado 20
- [pendência] 17/12 · fontes novas (Biblioteca Curt Nimuendajú, grupo nimuendaju, hemerotecas) desligadas até medir o acesso → `trilhas/clv02/fontes-novas.md`
- [pendência] 15/12 · atos de Vicente: licença, publicar a ficha, SisGen só para outras bebidas, termos do Internet Archive → `trilhas/clv02/atos-do-curador.md`
- [manutenção] 24/12 · proteção do main contra envio direto da rotina com IA, antes de ligar a leitura → `trilhas/clv02/conferencia-2026-12-24.md`, achado 14
- [manutenção] 24/12 · o AGENTES lê `RETOMAR.md` na raiz; este fica em `trilhas/`: ajustar lá → `trilhas/clv02/conferencia-2026-12-24.md`, achado 33
- [problema] 10/12 · fontes da rotina que caem de vez em quando (AM-0021, AM-0022); não depende do sistema, acompanhar → Issue #1
- [pendência] 14/11 · estacionados K-125, K-115b, K-115c → `trilhas/planejamento/quadro.md`
- [trilha] 11/12 · Jogo (frente paralela, fora do quadro): cenários, vozes, teste em celular; base não verificada; imagens esperam chave e teto → `Jogo/README.md`

## Próximo
- Executar a D-067 no ramo; com o de acordo de Vicente, juntar ao `main` e refazer a ficha e as aulas da cajuína.
- Corrigir as contradições da Fundação v0.3 (achado 41); depois, os autores das 34 Fontes, que retêm a maior parte das Evidências no site.
- Regras: `AGENTS.md`; mapa: `trilhas/INDICE.md`; o dia: `python scripts/relatorio_dia.py`.
