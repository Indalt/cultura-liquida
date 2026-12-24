# RETOMAR — Cultura Líquida

**Como usar (vale para qualquer agente: Claude Code, Antigravity, AGENTES):**
- Três partes, nesta ordem: **Última passagem**, **Em aberto**, **Próximo**. Nada fora delas.
- **Última passagem:** só a mais recente; quem entra **substitui** a anterior (o histórico fica no Git: `git log -p trilhas/RETOMAR.md`). Diz só o que foi **realizado e modificado** (arquivos, commit), sem narrativa.
- **Em aberto:** tudo o que está pendente — pendência, revisão, problema, manutenção, trilha, reunião, ideia — **uma linha por item**: `- [tipo] dd/mm · o quê → onde está o detalhe`. O detalhe nunca vai aqui; fica no arquivo apontado (ou nos registros do próprio agente). Item resolvido **sai** da lista (o porquê vai na mensagem do commit).
- **Próximo:** no máximo 3 linhas.
- **Teto:** 120 linhas e 15 KB; linha de item até 300 caracteres. `python scripts/manutencao.py --olhar retomar` avisa quando passar.

## Última passagem
- **24/12/2026, à tarde · Claude no Duet, a pedido de Vicente:** os cinco pontos do achado 41 acertados na Fundação v0.3 (F-0003, autor na Fonte, proteção do `main`, lote de máquina, precedência); a exceção da seção 6A saiu do `AGENTS.md` e do `README.md`; o cartão da F-0003 concluído no quadro. `scripts/checar_fundacao.py` ganhou `--coerencia`, que compara o texto com o sistema (`trilhas/2026-12-14_fundacao-v0.3/coerencia.json`), com cinco casos novos na trava; nenhum caso mudado. O que cada ponto dizia e diz: `trilhas/2026-12-14_fundacao-v0.3/leitura-vicente.md`. Feito direto no GitHub: na cópia do computador, `git pull` antes de trabalhar; este bloco não se repete.

## Em aberto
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
- `python scripts/relatorio_dia.py`; ver se a rotina do dia passou no portão.
- Vicente lê a Fundação v0.3. Da sessão: os autores das 34 Fontes (achado 22), que hoje retêm a maior parte das Evidências no site.
- Regras: `AGENTS.md`; mapa: `trilhas/INDICE.md`.
