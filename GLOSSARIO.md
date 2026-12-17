# Glossário da casa

Os nomes próprios do projeto Cultura Líquida, cada um em palavras simples, com o termo comum de
programação quando ele existe e onde o nome aparece. Este glossário não renomeia nada: arquivos, esquemas
e scripts mantêm os nomes de hoje (a troca no código, quando houver, é limpeza que não muda
comportamento, D-059). Os nomes da D-062 (módulo, sprint, backlog, versão estável, definição de pronto)
valem daqui em diante; os textos antigos ficam como estão. A Falta guarda o nome próprio, porque carrega
um sentido que o termo comum não tem: o que falta é dito e nunca completado.

## "Insumo": dois sentidos, um nome só para cada

Até a D-062, "insumo" queria dizer duas coisas: (1) uma linha da lista do que ainda não se fez, e (2) o
ingrediente de uma bebida, o eixo X do grafo. Daqui em diante:

- **item do backlog** é a linha da lista do que ainda não se fez. O arquivo `trilhas/insumos-planejamento.md`,
  o esquema `esquemas/insumo.schema.json` e o `scripts/registrar_melhoria.py` mantêm o nome antigo; nos
  textos novos, "insumo 61" se lê "item 61 do backlog".
- **insumo**, sozinho, é só o do eixo X: o ingrediente ou a matéria de que a bebida é feita (o caju, a
  gelatina), registrado com código IN-nnnn.

## Os nomes

| Nome | O que é, em palavras simples | Termo comum (programação) | Onde aparece |
|---|---|---|---|
| **Insumo** | No eixo X do grafo: o ingrediente ou a matéria de que a bebida é feita (código IN-nnnn). Nos textos antigos, também a linha do backlog; nos novos, esta se chama "item do backlog". | input (do processo); não há termo de programação para o ingrediente | `acervo/insumos-x/`, `esquemas/insumo-x.schema.json`, `grafo/` |
| **Item do backlog** | Uma linha da lista do que ainda não se fez: um problema ou uma ideia anotada com data, origem e aonde se quer chegar, sem explorar na hora. Antes, "insumo". | backlog item, issue | `trilhas/insumos-planejamento.md`, `esquemas/insumo.schema.json`, `scripts/registrar_melhoria.py`, `.claude/skills/registrar-melhoria/` |
| **Backlog** | A lista inteira dos itens que ainda não se fizeram. Um item só entra num sprint quando impede um objetivo, salvo obrigação legal ou o que barra agora (D-062). | backlog | `trilhas/insumos-planejamento.md` |
| **Cartão** | Uma tarefa do quadro, com código K-nnn, o que se quer e o "pronto quando" (quando ela conta como feita). | issue, ticket, card | `trilhas/planejamento/quadro.md`; a pasta de cada cartão em `trilhas/` (ex.: `trilhas/2026-11-20_K-127/`) |
| **Quadro** | A tabela com todos os cartões e a coluna de cada um (A fazer, Fazendo, Concluído), nas três frentes (D-036). | board, kanban | `trilhas/planejamento/quadro.md` |
| **Frente** | Uma das três linhas de trabalho do quadro: planejamento, desenvolvimento e operação (D-036). | workstream | `trilhas/planejamento/quadro.md` |
| **Sprint** | Um período de trabalho com objetivos, "pronto quando" e prazo; pode terminar antes (D-062). | sprint | `trilhas/planejamento/rodadas/2026-11-27_K-004/sprint-1.md` |
| **Módulo** | O que se acopla ao núcleo da ferramenta: ferramenta própria (script ou habilidade), serviço próprio (como a rotina diária), integração (fonte ou sistema externo) ou conector de parceria (D-062). | module, plugin | `scripts/`, `.claude/skills/`, `.github/workflows/` |
| **Versão estável** | A ferramenta com todos os testes passando (D-062). | stable release, green build | `scripts/rodar_testes.py` |
| **Definição de pronto** | A regra de que um módulo só conta incluído com código, testes, documentação e, quando houver, a rotina rodando (D-062). | definition of done | `trilhas/planejamento/rodadas/2026-11-27_K-004/sprint-1.md` |
| **Suíte** | O conjunto de todos os casos de teste, rodado de uma vez (D-062). | test suite | `scripts/rodar_testes.py`, `testes/` |
| **Caso de teste** | Uma checagem com o resultado esperado ("passa" ou "reprova"), num arquivo `casos.json`. | test case | `testes/nucleo/casos.json`, `.claude/skills/consulta/exemplos/casos.json` (e a pasta de exemplos de cada habilidade) |
| **Trava dos testes** | A checagem que impede mudar ou tirar um caso de teste sem a confirmação de Vicente; caso novo entra livre (D-059). | test lock, snapshot de testes | `scripts/trava_testes.py`, `testes/trava-testes.json` |
| **Bastão** | A vez de trabalhar, passada de uma IA para outra (Claude Code e Antigravity trabalham um de cada vez; D-060). Passa-se escrevendo onde o trabalho parou. | handoff | `trilhas/RETOMAR.md` |
| **Estado salvo** | O registro de onde um trabalho parou, para ser retomado sem perda (D-023). | checkpoint | `trilhas/RETOMAR.md`, `trilhas/2026-11-14_manutencao/retomar-K-125.md` |
| **Estacionado** | Cartão parado de propósito, com o estado salvo, até nova decisão (ex.: K-125, K-115b e K-115c pela D-056). | on hold, parked | `trilhas/planejamento/quadro.md` |
| **Trilha** | O registro do caminho: o que se buscou, onde, o que se achou, o que se descartou e por quê. A trilha não se limpa. | log, histórico, audit trail | `trilhas/` |
| **Log** | Uma linha da trilha gravada por um agente ou script, com o que olhou, o que fez e o alcance. | log | `trilhas/logs/`, `scripts/registrar_log.py`, `esquemas/log.schema.json` |
| **Alcance** | No log, o que se olhou e o que ficou de fora: fala-se só do que se conseguiu olhar (D-030). | scope, coverage | `esquemas/log.schema.json` |
| **Execução** | Uma rodada de um script ou agente, com código EX-nnnn no log. | run | `trilhas/logs/` |
| **Lote** | Uma porção de trabalho feita de uma vez e conferida antes da seguinte (os lotes da limpeza, o lote da rotina com IA). | batch | `trilhas/2026-11-20_K-127/lista.md`, `scripts/rotina_ia.py` |
| **Habilidade** | Um roteiro de trabalho que um agente carrega para uma tarefa (ex.: registrar um termo), com exemplos e casos de teste. | skill | `.claude/skills/` |
| **Agente** | Um papel de IA com as suas habilidades e o seu modelo (curador, auditor, juridico, rastreador...). | agent, subagent | `.claude/agents/` |
| **Falta** | O registro do que falta, dito e nunca completado por inferência (D-018); a Falta jurídica traz o porquê e o caminho de liberação (D-020, D-025). | gap (o nome próprio fica) | `acervo/faltas/`, `esquemas/falta.schema.json` |
| **Cota humana** | O tempo de curadoria de Vicente, de 1 a 3 horas por semana, que nunca é teto de coleta (D-016). | manual review queue | `scripts/fila_curadoria.py` |
| **Fundação** | O documento que diz o que o projeto é e as suas regras; na dúvida, vale ela. | spec, especificação | `00_Fundacao_Cultura_Liquida.md` |
| **Decisão (D-nnn)** | Uma regra confirmada por Vicente, com a essência e a fala de origem. | ADR (registro de decisão de arquitetura) | `trilhas/decisoes/` |
| **Pn** | O pedido n de Vicente na conversa original, transcrito no Anexo A da Fundação. | requisito | `00_Fundacao_Cultura_Liquida.md` |
| **[PROPOSTA], [VIGENTE], [ABERTO]** | Marcas no texto: proposta ainda não decidida; regra em vigor; ponto que ainda espera decisão. | draft, current, open question | `00_Fundacao_Cultura_Liquida.md` |
| **Valor provisório** | Um número ou regra usado enquanto não é calibrado, com a versão e a origem. | config, parâmetro provisório | `esquemas/valores-provisorios.json` |
| **Casa** | Este repositório: a pasta com a ferramenta, a base e a trilha. | repository | `README.md` |
| **Sistema** | A ferramenta Cultura Líquida (scripts, habilidades, rotinas). Nas aulas, "programa" é o programa de aulas, não a ferramenta (D-063). | software, tool | `scripts/` |
| **Vistoria da casa** | A conferência, por script e sem IA, do que está fora do lugar na pasta; só avisa, nunca apaga. | lint, housekeeping check | `scripts/manutencao.py` |
| **Inventário** | A lista, feita por script, de quem usa cada script, esquema e habilidade, para a limpeza (K-127). | dependency inventory | `trilhas/2026-11-20_K-127/inventario.py` |
| **Rotina** | Um trabalho que roda sozinho, na nuvem, num horário (a rotina diária sem IA busca fontes todo dia; D-048). | scheduled job, cron | `scripts/rotina_diaria.py`, `.github/workflows/rotinas.yml` |
| **Portão** | A checagem por script que decide se o que uma rotina trouxe pode se juntar ao ramo principal (camada 1 sem IA; camada 2 para a rotina com IA). Quem propõe não aprova (D-038). | quality gate, CI check | `scripts/portao.py`, `scripts/portao_camada2.py` |
| **Junção** | Juntar a ramificação das rotinas ao ramo principal depois que o portão passa. | merge | `.github/workflows/rotinas.yml` |
| **Segunda leitura** | A releitura por outro agente, que não fez o trabalho, do que sustenta aviso ou decisão (D-026, D-038). | code review, revisão por pares | `.claude/agents/auditor.md` |
| **Ambiente** | Um lugar onde se busca (biblioteca digital, repositório, acervo), com código AM-nnnn e as regras de acesso. | data source | `ambientes/`, `esquemas/ambiente.schema.json` |
| **Ficha de acesso** | O registro de como se entra num ambiente e o que os termos dele permitem. | source profile | `.claude/skills/ficha-de-acesso/`, `esquemas/ficha-acesso.schema.json` |
| **Consulta** | Uma busca feita num ambiente, com os termos usados e o que voltou (CO-nnnn). | query | `.claude/skills/consulta/`, `esquemas/consulta.schema.json` |
| **Pegada** | O registro compacto de todo item visto numa busca, mesmo o que não entrou (D-045). | crawl record | `scripts/pegadas.py`, `esquemas/pegada.schema.json` |
| **Entrada** | Um item recebido na caixa de entrada (EN-nnnn), com canal, data, origem e localizador, antes da triagem. | inbox item | `entrada/`, `esquemas/entrada.schema.json` |
| **Fonte** | O documento, página, gravação ou objeto de onde a informação vem (FO-nnnn). | source | `acervo/fontes/`, `esquemas/fonte.schema.json` |
| **Trecho** | A passagem literal de uma fonte, achada por script, com o localizador (TR-nnnn). | quote, text span | `acervo/trechos/`, `esquemas/trecho.schema.json`, `scripts/localizar_trecho.py` |
| **Localizador** | Onde, na fonte, está o trecho: página, endereço, ou `t=início,fim` em segundos para áudio e vídeo. | locator, anchor | `esquemas/trecho.schema.json` |
| **Evidência** | A leitura de um trecho que apoia ou contraria uma afirmação (EV-nnnn). | evidence | `acervo/evidencias/`, `esquemas/evidencia.schema.json` |
| **Proposição** | Uma afirmação sobre a bebida, com as evidências a favor e contra (PR-nnnn). | claim, assertion | `acervo/proposicoes/`, `esquemas/proposicao.schema.json` |
| **Termo** | Um nome da bebida ou do saber, com as variantes e as fontes que o usam (TE-nnnn). | term, vocabulary entry | `acervo/termos/`, `esquemas/termo.schema.json` |
| **CLB** | Cultura Líquida Brasileira: uma bebida e tudo o que a faz existir (CL-nnnn); o piloto é a cajuína (D-031). | entity | `acervo/clb/`, `esquemas/clb.schema.json` |
| **Ficha** | O texto de uma CLB, em que cada frase traz a marca da proposição que a sustenta. | entity page | `acervo/fichas/` |
| **Grafo 4D** | O mapa das ligações da bebida em quatro eixos: X insumo, Y processo, Z tempo, W compreensão local; contradições convivem. | knowledge graph | `grafo/`, `scripts/calcular_mu_lambda.py` |
| **μ e λ** | Os dois graus de uma afirmação: μ, o quanto as evidências a apoiam; λ, o quanto a contrariam. Calculados por script. | evidence scores | `scripts/calcular_mu_lambda.py` |
| **Quarentena** | O lugar de quem não passou na regra: não se descarta, fica com selo e motivo (princípio 10). | quarantine | `esquemas/entrada.schema.json` |
| **Campo de ação** | O que se devolve sob demanda a partir da base: aulas, kits, guias (princípio 15). | output, aplicação | `campo_de_acao/` |
| **Programa (de aulas)** | Um conjunto de aulas sobre uma CLB, montado por script a partir de blocos (D-063). | curriculum | `campo_de_acao/aulas-cajuina/programa.json`, `scripts/montar_programa.py` |
| **Kit** | O material para o educador: o kit do professor de cada programa e o kit de fonte primária. | toolkit | `campo_de_acao/kit-fonte-primaria-cajuina.md`, `campo_de_acao/aulas-cajuina/` |
| **Piloto** | O teste da ferramenta inteira com uma bebida, a cajuína (D-031, D-032). | pilot | `trilhas/operacao/checklist-operacao.md` |
| **Rodada (de planejamento)** | Uma reunião de planejamento com a sua pauta e as suas saídas (ex.: o K-004). | planning meeting | `trilhas/planejamento/rodadas/` |
