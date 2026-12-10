# Sprint 1 do K-004 (antes "serviço do primeiro momento"): a ferramenta funcionando e as 5 aulas do caju

*Renomeado em 27/11/2026 de `servico.md` para `sprint-1.md` (D-062: a unidade de trabalho é o sprint; "serviço" é tipo de módulo). O texto abaixo mantém a palavra "serviço" onde foi escrito antes da D-062.*

**Preparado em 27/11/2026** pelo Claude Code (Opus 5.5, esforço médio), a pedido de Vicente (fala 3, abaixo), e **atualizado no mesmo dia com as respostas dele (fala 4)**. **Estado: preparado. A execução começa pelos prompts da seção 10, um por conversa.** Nada aqui é decisão nova: o que muda regra entra no O2, só com a confirmação dele (`registrar-decisao`).

**De onde vem:** a leitura de 27/11 na conversa com Vicente (o que impede a ferramenta de funcionar, o que a reunião pode fazer já, os módulos e o desenho das 5 aulas), feita só por leitura, sem agentes e sem mudar nada; e as falas abaixo.

## 0. Falas de Vicente (27/11), só para rastreabilidade
1. "[...] viabilizar o cultura liquida com rigor sem ter de finalizar todas as pendencias, e programando de forma organizada os melhoramentos. [...] A urgencia é ser capaz de bolar um programa de 5 aulas para falar sobre culturas liquidas brasileira começando com o caju [...] nao criar taferas novas para essa urgencia. já temos o plano disso em campo de acao, apenas dar foco. [...] a ideia é ficar pronto na primeira semana de dezembro."
2. "tenho 30% de tokens semanais do claude e 30% de tokens semanais do antigravity gemini para entregar a suite funcionando com as aulas do caju. O que daria pra realizar com isso sobre o que falta?"
3. "Prepare o serviço para voce realizar, diga o modelos, esforços, e os objetivos. o fim da linha não existe e por isso o funcionamento nao pode ser dependente do que falta. o que falta não pode ser esquecido durante o serviço, mas deve ser isolado dos objetivos. se o que falta precisar interagir com o serviço entra para o serviço. após o serviço que não precisa ir até o fim do prazo (poderia ser terminado antes e isso seria positivo) o gemini faz a auditoria e devolve. caso algo tenha ficado sem ser compreendido retorne para desambiguar."
4. Respostas à seção 7: "1: isolado: são os insumos que coletamos durante a construção e o piloto. São tools, reflexões, melhorias, e necessidades para que o cultura liquida se torne uma aplicação madura e realmente imponente para a cultura brasileira e os estudos das culturas liquidas. para servir de referencia baseada em evidencias. 2. Não importa para quem são as aulas. Público e etc. será decidido por outra pessoa/IA/Ferramenta etc. O tempo da aula é o padrão brasileiro. 3. Fica comigo e as turmas. 4. Aponta. Quem faz não corrige sem reflexão. Pontua até chegar em um acordo. atualizar e me entregar os prompts"
5. Na conversa do O2 (27/11), sobre a essência devolvida e as palavras: "1. ok 2. ok 3. suite funcionando é o conjunto de objetivos do serviço incluindo seus testes. 4. Módulos = Serviços, ou seja cartões que geram os objetivos que estes serviços pedem. Modulo também é tool ou equivalente que já foi pensado e programado e que pode estar nos insumos, provavel só termos todas as tools e equivalentes mapeadas após a revisao dos mais de 2000 itens que foram tocados de passagem, do cultura liquida. Mas isso não deve impedir o funcionamento e novamente entra para O1, O2, O3 [...] quando impede. (me devolver agora o que é realmente viavel) 5. ok / sobre a pergunta: d-058 pode ser fechada apenas como decisao para apos a resolucao do serviço e auditoria? se sim, segue em aberta sem problemas como todo o resto que fica em aberto. / [sobre a ordem] segue o serviço"
6. Depois do item 4 devolvido com o que é viável: "errei sobre a O4. seguimos" (confirmação; o serviço tem só O1, O2 e O3).
7. Correção, depois da D-062 gravada: "Talvez seja melhor que Módulo para serviço tenha outro nome [...] a ideia é o cultura líquida ser uma ferramenta modular, com módulos que vamos incluindo como tools próprias, serviços próprios, integrações que vamos acoplando, e integrações que são parcerias através de conexões, mcps..procure nomear com a linguagem comum de programação [...] Insumos: sim, mas isso é viável que seja uma regra geral para todos os insumos? também acho que a nomenclatura pode mudar [...] suite funcionando é o cultura líquida com seus testes, quando entra um trabalho para incluir uma tools ou modulo* a suite é essa inclusao completa. pode mudar esse nome [...] 01 : ok / o3 eu reviso depois se nao atrapalhar / pode gravar o log se for necessario para a comunicacao entre as llms (se nao for nao precisa)"
8. Sobre os nomes devolvidos (sprint, backlog, módulo em quatro tipos, versão estável, definição de pronto): "nao. pode modificar os nomes. sinto que isso vai ajudar nos progrssos" (confirmação; D-062 corrigida).

## 1. Regra deste serviço (falas 3 e 4; a essência vira regra geral só pelo O2)
- Não existe fim da linha. O funcionamento não depende do que falta.
- **O que falta são os insumos coletados na construção e no piloto** (fala 4): ferramentas, reflexões, melhorias e necessidades para a Cultura Líquida se tornar uma aplicação madura, referência baseada em evidências para a cultura brasileira e os estudos das culturas líquidas.
- O que falta não se esquece: fica na seção 5, isolado dos objetivos.
- O que falta entra no serviço só quando interage com ele, isto é, quando impede um objetivo de chegar ao seu "pronto quando".
- O que aparecer no caminho vira uma linha na seção 5, sem explorar (D-035).
- O serviço pode terminar antes de 5/12/2026. No fim, a Antigravity audita e devolve (seção 6).
- Um objetivo por vez (D-035; D-060, sem paralelismo). Commit e push ao fim de cada objetivo, com o RETOMAR em dia.

## 2. Orçamento
- **Leitura declarada por Vicente em 27/11:** restam 30% da semana do Claude e 30% da semana da Antigravity.
- **Claude:** a semana renova em 2/12/2026, 23h. Até lá cabem 20 pp até o teto de 90%. A partir de 80%, termina-se o passo em curso e grava-se o RETOMAR.
- **Previsto:** O1, de 1 a 2 pp; O2, de 2 a 4 pp; O3, de 4 a 6 pp. Total de 7 a 12 pp. Taxa do `orcamento.py`: 2 pp por conversa e 1,6 pp por 100 mil tokens de agente. O kit do K-114 mediu 103.960 tokens numa chamada do campo-de-acao.
- **Antigravity:** não há medida do gasto dela no projeto. A auditoria anota, no fim, quanto gastou.

## 3. Objetivos

| # | Objetivo | Quem, modelo e esforço | Custo | Pronto quando |
|---|---|---|---|---|
| O1 | A coleta diária volta a gravar | Claude Code, Opus 5.5, médio; sem agente | 1 a 2 pp | a próxima rodada diária grava "portão: passa" |
| O2 | Uma decisão só para o primeiro momento do K-004 | Claude Code, Opus 5.5, médio; sem agente | 2 a 4 pp | a decisão gravada e validada, com a confirmação de Vicente |
| O3 | O programa das 5 aulas do caju (K-121) | agente campo-de-acao, Sonnet 5.5, alto; o curador em Opus 5.5, médio | 4 a 6 pp | os 6 arquivos gravados, todas as marcas existindo no acervo, entregues a Vicente |

### O1 — A coleta diária volta a gravar
- **Por quê:** o portão da rotina diária reprovou todos os dias de 14 a 26/11; a última rodada aprovada foi a de 13/11. Nada dessas rodadas entrou no main.
  - De 14 a 20/11, a causa foram os 3 casos do kit (KeyError 'comando'), consertados no lote 1 do K-127.
  - De 21 a 26/11, foi "TRAVA: 20 problema(s)" (`trilhas/logs/2026-11-2x_portao-rotina.jsonl` na ramificação `rotinas`).
  - O lote 1 do K-127 tinha como "pronto quando" "o portão da rotina diária volta a passar", e isso não se cumpriu. Por isso o O1 não é tarefa nova.
- **Causa (conferida por script em 27/11):**
  - Em `scripts/trava_testes.py:65`, os arquivos de uma pasta citada por um caso são ordenados pelo próprio caminho.
  - No Windows, onde a trava foi gravada, essa ordem ignora maiúsculas; no Linux do GitHub, não.
  - Com a ordem do Linux, mudam exatamente 20 impressões, todas de `testes/coleta/casos.json`. É o número do log.
  - Localmente, num clone da ramificação `rotinas`, a suíte (272 OK, 0 FALHA, 3 PENDENTE) e a trava passam.
- **O quê:**
  - Ordenar por uma chave igual em qualquer sistema, que reproduz a ordem com que a trava foi gravada: `key=lambda x: tuple(s.lower() for s in x.relative_to(p).parts)`.
  - Nenhum caso nem impressão muda (conferido: 0 de 275). Por isso a trava não pede confirmação de Vicente (D-059).
  - A versão fica em `trava-testes-0.1`: as impressões e as fixtures não mudam. A razão vai no comentário e no commit.
- **Como provar:**
  1. A suíte local e a simulação da ordem do Linux, ambas com 0 diferenças.
  2. O pre-commit, que roda a suíte porque o commit toca código.
  3. Push.
  4. A rodada diária seguinte.
- **Se o que falta interagir:** se o portão reprovar depois por outra causa, essa causa entra no O1.

### O2 — Uma decisão só (primeiro momento do K-004)
- **Conteúdo proposto (essência a confirmar; seção 7, item 1):**
  - **(a) A pauta do K-004 passa a ser tornar a ferramenta viável com rigor, sem esperar o fim das pendências.**
    - Primeiro se resolve o que impede a coleta verificada, a organização e os planos de aula.
    - O resto vira módulos, programados de uma vez (Bloco 8, D-046).
    - A escrita da Fundação passa a ser um dos módulos, e não o "fim só" do K-004 (fala 6 de 20/11).
  - **(b) A regra das falas 3 e 4** (seção 1), com a definição de Vicente: o que falta são os insumos, isolados dos objetivos e não esquecidos.
  - **(c) Os 3 [ABERTO] da D-061, pelas leituras em que as duas LLMs concordaram:**
    - declarar o quadro lógico agora, com a identidade no tempo como primeiro caso a observar;
    - uma página fixa de vieses no wiki e um bloco gerado por script, que vira módulo;
    - o carimbo mínimo basta no campo de ação, com uma nota de viés só quando o artefato sustenta decisão de poder.
  - **(d) Os insumos 143 e 144:** o 143 junta-se ao 144, e os dois se dissolvem no texto dos fundamentos 6 e 7; o código fica como está.
  - **(e) Opcional, só se Vicente quiser:** o [ABERTO] da D-058, isto é, se a operação com IA em escala é liberada com a fila montada ou só com ela resolvida.
- **Como:** pela `registrar-decisao`: a essência devolvida, as palavras conferidas e a confirmação de Vicente, com onde ele confirmou. Grava-se `trilhas/decisoes/D-062.json`, validado pelo esquema, e uma linha de essência no `AGENTS.md`. Uma decisão só: a fala 7 de 25/11 pede cuidado com mais um D-xx.
- **Não depende do O1 nem segura o O3.** Pode ser feito quando Vicente confirmar, em qualquer ponto do serviço.

### O3 — O programa das 5 aulas do caju (K-121, pedido real de Vicente)
- **Por que o K-121:**
  - O cartão já existe. O que ele pede: "Passo 9: campo de ação além do kit (planejador de aulas, guia do IPHAN, cartilha), sob demanda". O "pronto quando" dele: "um pedido real vira rascunho com fontes, revisado".
  - O campo-de-acao só é chamado depois do caso-piloto e quando Vicente pede um artefato. As duas condições valem.
- **Quem e como:**
  - O agente campo-de-acao (Sonnet 5.5, alto, harness 0.2.0), em 1 ou 2 chamadas, com teto de 25 turnos cada.
  - Ele lê a ficha (`acervo/fichas/CL-0001.md`), a camada Educação (`acervo/fichas/educacao/CL-0001.md`), o kit (`campo_de_acao/kit-fonte-primaria-cajuina.md`) e o desenho abaixo.
  - Grava item a item em `campo_de_acao/aulas-caju/`: `programa.md` e `aula-1.md` a `aula-5.md`, cada um marcado "rascunho, não publicado".
  - O curador grava o log de cada chamada (`scripts/registrar_log.py`).
- **Conferência pelo curador (script, sem IA):**
  - toda marca `[PR-nnnn]` e toda Fonte `FO-nnnn` citadas existem no acervo;
  - nenhum dado pessoal (`scripts/procurar_dado_pessoal.py`);
  - o carimbo mínimo em cada aula: versão da ficha, nível, Faltas, data, "como citar" e o aviso "não é orientação jurídica nem sanitária".
- **Parâmetros (fala 4):**
  - **Público:** em aberto. Quem decide é outra pessoa, IA ou ferramenta. Cada aula serve a qualquer público e traz um campo "ajuste ao público", vazio, para quem decidir.
  - **Duração:** cada aula numa hora-aula, o padrão brasileiro. O valor de trabalho é 50 minutos, com a marca "não conferido": nenhuma norma foi aberta.
  - **Uso:** o material fica com Vicente e as turmas, não é publicado. O K-010 não entra. As precauções das Faltas jurídicas valem mesmo assim, como regra de cuidado.
  - **BNCC:** só como anexo opcional, com as habilidades sugeridas do ensino médio da camada Educação.
- **Quadro:** o K-121 entra em Fazendo durante o O3; o K-004 fica com o estado salvo no RETOMAR e volta depois (D-035).
- **Depois do O3:** a revisão de Vicente. Os ajustes podem cair na semana nova, de 3 a 4/12.

#### O3, revisão (D-063, 28/11/2026): o que muda
A revisão de Vicente (trilha em `revisao-aulas/`) achou as aulas contaminadas pelo sistema. A causa estava na encomenda abaixo ("O pedido"): o fio pelas dimensões da ferramenta, o "rigor da casa" com códigos, o grau numérico em aula e a marca em cada frase. **Vale a D-063 onde ela diverge do "O pedido"**; da tabela abaixo fica só a escolha de conteúdo (quais afirmações vão a cada aula), como base para o agente.
- **Produtor consertado (28/11):** o campo-de-acao passa ao harness 0.3.1 (responde por todo o campo de ação; o guia de salvaguarda fica em revisão e não se produz) com a habilidade nova `planejar-aulas` 0.2.0 e o script `scripts/montar_programa.py` (montar-programa-0.1, com 5 casos de teste): a IA escreve só os blocos e o kit; o script prepara o material fechado, monta as aulas, as referências e a nota do educador, e barra a invenção (marca fora do material, data, número ou nome próprio que o material não traz, dado pessoal).
- **O programa é da CLB:** a cajuína, com o caju como parte dela; número de aulas livre. Saída nova em `campo_de_acao/aulas-cajuina/`: `programa.json`, `blocos/` (abertura com o programa em até 15 minutos, os blocos de assunto e `kit.md`) e as montagens em 1, 3 e 5 aulas, cada uma na sua subpasta (`1-aula/`, `3-aulas/`, `5-aulas/`) com as aulas, a `nota-do-educador.md` (rastreio, cuidados, carimbo, ajuste ao público e ao educador, espaço para anotar) e o `kit-do-professor.md`. Sai a pasta `aulas-caju/` (fica no histórico do Git, commit 3b11877).
- **Entram também** os pontos procedentes das críticas de outra LLM (`revisao-aulas/critica-llm-1.md` e `critica-llm-2-kit.md`): a ficha mínima de registro de fonte, primária ou secundária "em relação a qual pergunta", o texto curto de consentimento, o tempo real da tarefa, o código como proteção provisória (não apagamento), o acolhimento de estudantes de municípios produtores.
- **Conferência:** `montar_programa.py conferir` e a autoconferência da habilidade; sem segunda leitura. Depois, a revisão de Vicente.
- **Prompt:** o 2b da seção 10, numa conversa nova (agente editado só carrega em conversa nova).

#### O pedido (o desenho das aulas, da leitura de 27/11; substituído pela D-063 no fio, no rigor com códigos e no grau em aula)
**O fio:** cada aula segue uma dimensão da ferramenta (X insumo, Z tempo, Y processo, W compreensão local, e o hoje). Em toda aula se pratica o rigor da casa:
- separar "a fonte diz" de "eu digo" (fundamento 3);
- dizer a Falta em vez de completá-la (D-018);
- não julgar a prática (D-019).

Dizer o grau de cada frase também ensina: μ 0,5 é uma linhagem só.

| Aula | Conteúdo, com as marcas do acervo | Ceará e o hoje | Falta à vista | Tarefa |
|---|---|---|---|---|
| 1. O caju e o território (X) | acá-iu [PR-0022]; o pedúnculo [PR-0048; PR-0003]; o Delta do Parnaíba, terra dos Tremembé [PR-0411]; os nativos e o caju [PR-0011]; a safra [PR-0064], a chuva e o corte [PR-0261]; caju doce × clonado [PR-0142]; o pedúnculo jogado fora [PR-0032] | o caju como insumo de quem faz | o caju no Ceará de hoje (cajucultura, clone) não foi lido: 228 Entradas ficaram só como pegada (insumo 58) | registrar uma fonte primária de casa pelo kit, sem enviar |
| 2. Antes da cajuína: fermentar (Z) | a bebida indígena [PR-0020]; caoi ou caoim [PR-0011], cauim, caium (Termo candidato, insumo 91); a ascendência do vinho de caju, paracompleta [PR-0401; PR-0247; PR-0402]; o Rio Grande do Norte [PR-0113]; "mocororó" como nome da cajuína crua [PR-0130] e como outra bebida (CL-0003, candidata) | o uso por povo nomeado persiste no Ceará [PR-0412] | o detalhe fica fora (F-0033); vinho de caju, mocororó e caoi são candidatas (D-061) | fontes lado a lado sobre a ascendência, fechando com a Falta escrita |
| 3. O modo de fazer como conhecimento (Y) | o tanino no corte [PR-0093]; resina, cola e gelatina [PR-0058; PR-0006]; o filtro de tanino [PR-0099]; o banho-maria [PR-0103; PR-0117]; a cor [PR-0104]; a água, paracompleta [PR-0065] | Appert no Ceará, década de 1890 [PR-0235]; o farmacêutico e a vacina [PR-0408]; as redinhas de Pacajus [PR-0236] | todas com μ 0,5 (uma linhagem): dizer isso em aula | mapa do processo: o manual × a fala de quem faz |
| 4. Quem sabe e como se passa (W) | a casa e as mulheres [PR-0060; PR-0098]; as matriarcas nos rótulos [PR-0178]; a hospitalidade [PR-0349; PR-0254]; os cursos × a filtragem [PR-0116]; patroa e empregados [PR-0291; PR-0073]; o Iphan [PR-0054; PR-0056] | o livrinho de receitas do Ceará [PR-0240]; Piauí × Ceará [PR-0212; PR-0220]; Fortaleza, 1912 [PR-0238] | a W pouco captada (F-0027 a F-0031) | "quem me ensinou", com o consentimento do kit |
| 5. O caju hoje | a cajuína em pesquisa da UFC [PR-0036; PR-0037]; a bebida mista [PR-0008]; a IN 37/2018 [PR-0035]; o refrigerante [PR-0225]; o Crush Cajuína [PR-0137]; a padronização [PR-0138; PR-0143]; nativo × clonado [PR-0358]; o pequeno produtor [PR-0075]; Moçambique [PR-0045] | indústria, mercado e cultura (fala 7 de 25/11) | a cena atual da gastronomia cearense e o Guia Alimentar não estão no acervo | mini-ficha de um líquido da própria cultura alimentar, com uma proposta de ação |

**Cuidados nas 5 aulas:**
- nenhum nome de quem pratica (F-0032);
- povo nomeado sem detalhe ritual (F-0033; F-0024 na parte das outras bebidas);
- em escola indígena ou quilombola, a Falta da escuta vem antes;
- nada sanitário nem jurídico: não é receita; preparar ou provar em aula é escolha do educador;
- habilidades da BNCC só como sugestão, as do ensino médio (camada Educação); as do fundamental não foram lidas.

## 4. Ordem
1. **O1.** Não depende de nada.
2. **O3.** Com os parâmetros da fala 4 (seção 3).
3. **O2.** Quando Vicente confirmar a essência; pode entrar antes, entre ou depois dos outros.
4. **Fim:** a auditoria da Antigravity e a troca até o acordo (seção 6). Se o O2 ainda esperar Vicente, a auditoria começa por O1 e O3.

## 5. O que falta (isolado; não entra no serviço salvo se interagir)

| O que falta | Onde está | Entra no serviço se |
|---|---|---|
| Os 30 insumos, mais o 91 e o 131 realocados do K-126 encerrado (`saida-K-004.md`, l. 161), em 9 módulos (M1 relatórios: 46, 63, 111, 137, mais o aviso de reprovações seguidas; M2 escala: 70, 126, 128, 129, 132; M3 medida: 136, 139 e o fim do `orcamento.py`; M4 termos e outras CLB: 77, 87, 97, 123, 91, 131; M5 achar e ler: 49, 52, 53, 55, 58, 68, 69, 140; M6 receber: 61, 62, 112; M7 casa: 94, 104, 135; M8 menos IA: 141; M9 planejamento: Fundação v0.3, K-005, K-006, estacionados) | `saida-K-004.md` e `trilhas/insumos-planejamento.md` | algum deles impedir O1, O2 ou O3 (o M1 só entra se o O1 não puder ser provado sem ele) |
| O [ABERTO] da D-058 (liberar a leitura com IA em escala) | `trilhas/decisoes/D-058.json` | Vicente o incluir no O2 |
| Publicar: o K-010 e as Faltas "só para publicar" (F-0024 em parte, F-0025, F-0032, F-0033) | quadro, K-010 e K-203 a K-206 | não entra: o material fica com Vicente e as turmas (fala 4, item 3) |
| As Faltas de conteúdo das aulas (caju no Ceará hoje; a gastronomia cearense atual; o Guia Alimentar; as três CLB candidatas; a BNCC do fundamental) | seção 3, tabela das aulas | Vicente trouxer links: aí entram pela porta da entrada por link, com o avaliador (Haiku 5.5, alto) e o auditor (Sonnet 5.5, alto), de 4 a 6 pp, de preferência depois de 2/12 |
| Os acréscimos 1 e 2 da conferência dos exemplos | `reuniao.md`, seção 3 | nunca neste serviço (texto da Fundação, M9) |
| Depois (surgido no caminho) | — | — |
| `trilhas/logs/2026-11-27_desconhecido.jsonl`, não rastreado, já presente ao abrir o O1 (origem não vista) | pasta de trabalho, fora do Git | nunca neste serviço (M7 casa) |
| O workflow `rotinas` termina como "failure" no GitHub quando o portão reprova; a reprovação de 14 a 26/11 só se via na ramificação `rotinas` | `gh run list --workflow rotinas.yml` | o M1 (aviso de reprovações seguidas), se o O1 não se provar |
| O3: a tabela das aulas (seção 3) diverge do acervo em três pontos, e as aulas seguiram o acervo: na aula 3, só PR-0235, PR-0408 e PR-0236 têm μ 0,5 (o modo de fazer tem μ 1,0; PR-0065 e PR-0401 são paracompletas); PR-0130 diz "suco clarificado depois de cortado", não "cajuína crua"; "cauim" e "caium" não estão em Termo nenhum (o TE-0005 só tem "caoi") e o insumo 91 trata do TE-0003 | relatório do agente (EX-0172); `campo_de_acao/aulas-caju/` | a revisão de Vicente pedir outra leitura |
| O3: 25 turnos não bastaram para os 6 arquivos (parou com 4; a 2ª chamada, retomada, terminou); o retorno do Agent na retomada pode acumular os números da 1ª | EX-0171, EX-0172 | nunca neste serviço (M3 medida) |
| O3: a marca fecha o item, não cada frase; frases sobre o próprio acervo (as candidatas CL-0002 a CL-0004, o resumo do PR-0019) ficaram sem marca; μ 1,0 descrito como "duas ou mais linhagens" por dedução de `calcular_mu_lambda.py` | relatório do agente (EX-0172) | a revisão de Vicente ou a auditoria pedir |
| O3 refeito (28/11): a chamada 2 do campo-de-acao caiu pelo limite da janela de 5 h da conta (HTTP 429) depois de gravar os blocos, o kit e as montagens; o retorno do Agent não trouxe o consumo, e o esquema de log não aceita linha de agente sem tokens fora de workflow, por isso a chamada 2 ficou sem linha de log (a chamada 1 é a EX-0173, 130.959 tokens) | `esquemas/log.schema.json`; RETOMAR | o M3 (medida) |
| O3 refeito: o `conferir` barra maiúscula no meio da frase e algarismo fora do material; o agente passou a escrever números por extenso e a evitar aspas com maiúscula para passar, o que pode empobrecer o texto | `scripts/montar_programa.py` (`nomes_proprios`, números) | a revisão de Vicente achar o texto prejudicado |
| O3 refeito: o material de uma afirmação com fontes divergentes (PR-0019) traz só a afirmação e as citações, sem o que cada lado diz; o bloco manda o educador abrir as fontes | `montar_programa.py material` | a revisão de Vicente pedir os lados no texto |

## 6. Auditoria da Antigravity (depois do serviço)
- **Quem:** a Antigravity (Gemini 4 Neon, o da releitura de 27/11), esforço alto. Ela não fez o serviço (D-038).
- **O que confere:**
  1. **O1:** a mudança é só a linha da ordenação; a trava tem 275 casos em ordem; o log da rodada diária mostra "portão: passa".
  2. **O2:** o texto da decisão é a essência confirmada, e não a transcrição da fala; não há exceção nova às regras vigentes (D-061, item 5).
  3. **O3:**
     - cada frase sobre a cajuína é fiel ao valor da Proposição marcada;
     - o grau é dito quando a Proposição é intermediária;
     - as Faltas e o carimbo estão em cada aula;
     - nenhum nome de quem pratica; nenhum detalhe ritual de povo nomeado;
     - nenhum fato sem fonte; nenhum exemplo virou regra (D-061, item 2).
  4. **Seção 5:** nada se perdeu e nada que falta entrou sem interagir.
- **Como devolve (fala 4, item 4):** a Antigravity aponta e não corrige.
  - Os pontos vão na seção 8, numerados (A1, A2...).
  - Quem fez reflete sobre cada ponto e responde "concordo", "concordo em parte" ou "discordo", com o porquê e a evidência. Não corrige sem essa reflexão.
  - A troca segue ponto a ponto até o acordo. Só o que tiver acordo se corrige, com a conferência por script refeita.
  - *Valor provisório:* um ponto sem acordo depois de duas voltas vai a Vicente como divergência, com as duas leituras (D-037).
  - Cada volta passa pelo bastão no RETOMAR. No fim de cada volta, a Antigravity anota quanto gastou.

## 7. Desambiguação (respondida por Vicente na fala 4, 27/11)
1. **"Isolado":** são os insumos coletados na construção e no piloto: ferramentas, reflexões, melhorias e necessidades para a aplicação madura, referência baseada em evidências.
   - Seguem como leitura, conferida de novo no O2: "fim da linha" é o estado em que nada falta, que não existe; "interagir" é impedir um objetivo de chegar ao "pronto quando"; "suíte funcionando" é a suíte de testes e a rotina diária gravando.
   - A essência final do O2 volta a Vicente antes de se gravar.
2. **Público:** não importa; quem decide é outra pessoa, IA ou ferramenta. Duração: o padrão brasileiro, uma hora-aula, com 50 minutos como valor de trabalho, "não conferido".
3. **O material** fica com Vicente e as turmas; não é publicado.
4. **A auditoria** aponta; quem fez não corrige sem reflexão; pontua-se até o acordo (seção 6).

## 8. Auditoria da Antigravity (a preencher na troca)
Formato de cada ponto:
- **A-n:** arquivo:linha, o que se viu, o que se propõe.
- **Resposta de quem fez:** concordo, concordo em parte ou discordo, com o porquê e a evidência.
- **Volta seguinte:** "acordo" ou novo apontamento.
- **Estado:** em troca, acordo (corrigido no commit X) ou a Vicente.

### Volta 1 (06/12/2026 — Antigravity, Gemini 4 Hydrogen, esforço médio; tokens não medidos pelo harness)

**Resumo da conferência (sem apontamentos em O1 e O2):**
- **O1:** commit `8559357` alterou apenas `scripts/trava_testes.py:65-67` (ordenação sem caixa + comentário de 1 linha); `trava_testes.py` passa em ordem (`281` casos: 275 originais + 6 de `montar_programa.py`); `trilhas/logs/2026-11-27_portao-rotina.jsonl` (commit `abe59dd`) registra `"portao-camada1-0.1: passa"`.
- **O2:** `trilhas/decisoes/D-062.json` válido (`scripts/validar.py decisao`: PASSA), traz a essência confirmada por Vicente (`falas 3 a 8`), linha de essência em `AGENTS.md`, e sem exceção nova às regras (D-061, item 5).
- **O3 (conferência geral):** todas as 89 `PR-nnnn` citadas em `campo_de_acao/aulas-cajuina/programa.json` conferidas contra `acervo/proposicoes/PR-nnnn.json` (fiéis ao valor, grau em palavras simples condizente com `mu`/`lambda`, sem nomes de praticantes nem detalhe ritual de povo nomeado, sem códigos/termos do sistema no texto visível das aulas e do kit, `nota-do-educador.md` com `Cuidados`, Faltas e `Carimbo` em `1-aula/`, `3-aulas/` e `5-aulas/`). `montar_programa.py conferir` (`montar-programa-0.2: PASSA`) e `procurar_dado_pessoal.py --git` (`0` ocorrências em `6433` arquivos). O ajuste em `campo_de_acao/aulas-cajuina/blocos/saber.md:22` (`"os cartões das duas primeiras partes"`, onde há 8 cartões) procede.

**Apontamentos:**
- **A1:** `campo_de_acao/aulas-cajuina/blocos/abertura-curta.md:8` (refletido em `campo_de_acao/aulas-cajuina/1-aula/aula-1.md:14`). O texto diz `"O programa completo vem logo em seguida, no panorama."`, mas `panorama` (`1-aula/aula-1.md:31`) afirma `"É um passeio: cada tema aparece com uma ou duas frases, não com o estudo todo."` e `kit.md:15` diz `"É um passeio; só estes três blocos entram. Ficam fora todos os outros temas."` (o programa completo só aparece na montagem de 5 aulas). **Proposta:** ajustar `abertura-curta.md:8` para dizer que o panorama traz um passeio pelos quatro olhares da bebida (e não o programa completo) e remontar `1-aula/`.
  - **Resposta de quem fez (Claude Code, Opus 5.5, médio, 10/12/2026):** concordo. A montagem de 1 aula é só `abertura-curta`, `panorama` e `registro-curto` (`programa.json:62`); o próprio `panorama.md:7` diz "é um passeio" e o `kit.md:15` diz que os outros temas ficam fora. "Programa completo" prometia o que a aula não dá. Muda: `abertura-curta.md:8` passa a "Logo em seguida, o panorama faz um passeio pelos quatro lados da bebida." (mesmas palavras de `abertura-curta.md:7` e do panorama, sem fato novo); `1-aula/` remontada; `montar_programa.py conferir`: PASSA.
  - **Estado:** acordo (corrigido no commit `8441622`)
- **A2:** `campo_de_acao/aulas-cajuina/programa.json:8-9` (refletido no carimbo de `nota-do-educador.md` em `1-aula/`, `3-aulas/` e `5-aulas/`). O carimbo ainda traz `"data": "2026-11-28"` e `"como_citar"` com `"rascunho de 28/11/2026"`, apesar da reescrita dos 14 blocos pela D-064 em `03/12/2026` (commit `995b39a3`). **Proposta:** avaliar atualizar a data do carimbo para `2026-12-03` e remontar as saídas.
  - **Resposta de quem fez (Claude Code, Opus 5.5, médio, 10/12/2026):** concordo com a essência (o carimbo diz a data do texto que está nas aulas), com uma diferença de data, dita aqui: a correção do A1 muda o texto de novo hoje, então a data passa a `2026-12-10`, e não `2026-12-03`; com `2026-12-03` o carimbo já nasceria atrasado. Muda: `programa.json:8-9` (`data` e `como_citar`); `1-aula/`, `3-aulas/` e `5-aulas/` remontadas (só o carimbo mudou nas três notas do educador); `conferir`: PASSA. Se a Antigravity preferir outra leitura da data, o ponto reabre na volta seguinte.
  - **Estado:** acordo (corrigido no commit `8441622`)
- **A3:** `trilhas/planejamento/rodadas/2026-11-27_K-004/sprint-1.md:141`. A linha da Seção 5 diz `"Os 30 insumos, em 9 módulos"`, mas lista 32 IDs (`91` e `131` do K-126 encerrado foram somados aos 30 em M4). Nada do que falta entrou no sprint sem interagir. **Proposta:** explicitar `"30 + 2 (91 e 131)"` na linha 141, se julgarem útil para evitar dúvida de contagem.
  - **Resposta de quem fez (Claude Code, Opus 5.5, médio, 10/12/2026):** concordo. A lista tem 32 números porque o 91 e o 131 foram realocados do K-126 encerrado para a etapa 5 do K-004 (`trilhas/planejamento/rodadas/2026-11-25_K-011/saida-K-004.md:161`); os 30 são os da contagem da limpeza (`saida-K-004.md:47` e `:70`). Muda: `sprint-1.md:141` passa a "Os 30 insumos, mais o 91 e o 131 realocados do K-126 encerrado (`saida-K-004.md`, l. 161), em 9 módulos". Não é objetivo do sprint; não há conferência por script além do `procurar_dado_pessoal.py --git`.
  - **Estado:** acordo (corrigido no commit `8441622`)

## 9. Alcance (D-030)
- **Olhado em 27/11:**
  - `RETOMAR.md`, `reuniao.md`, `saida-K-004.md`;
  - a passagem de 15/11 e as falas de 14 a 25/11;
  - os 30 insumos no `trilhas/insumos-planejamento.md`;
  - a ficha e a camada Educação da cajuína, o kit, a Fundação (§5.9 e Passo 9), o quadro;
  - o acervo contado por script (Proposições por atributo, por Fonte e com o Ceará);
  - o log da rodada diária de 26/11 no GitHub Actions e os logs do portão de 14 a 21/11 na ramificação `rotinas`;
  - a trava rodada no main, numa cópia limpa e num clone da `rotinas`, e a simulação da ordem do Linux.
- **Fora:** as 2.544 Entradas brutas; nenhum fato externo conferido; o gasto desta conversa, que não foi medido.

## 10. Prompts (um por conversa nova; a ordem é a da seção 4)
Cada prompt abre uma conversa nova: custa menos que continuar uma conversa longa. Na troca da auditoria, os prompts 4 e 5 se alternam até o acordo.

### Prompt 1 — Claude Code, O1 (Opus 5.5, esforço médio)
```
Serviço do primeiro momento do K-004, objetivo O1. Confira o modelo: Opus 5.5, esforço médio; se for outro, avise e pare.
Leia o topo do RETOMAR.md e as seções 1, 2, 3 (O1) e 5 de trilhas/planejamento/rodadas/2026-11-27_K-004/sprint-1.md.
Faça só o O1:
- Em scripts/trava_testes.py:65, ordene os arquivos por key=lambda x: tuple(s.lower() for s in x.relative_to(p).parts), com um comentário de uma linha dizendo por quê (ordem igual no Windows e no Linux). A versão fica em trava-testes-0.1.
Prove antes do commit:
(1) trava_testes.py: 275 casos em ordem;
(2) rodar_testes.py com o .venv: 272 OK, 0 FALHA, 3 PENDENTE;
(3) procurar_dado_pessoal.py --git.
Faça o commit e o push.
Pronto quando: a próxima rodada diária grava "portão: passa". Para conferir: git fetch, a ramificação rotinas e trilhas/logs/AAAA-MM-DD_portao-rotina.jsonl. Se a rodada ainda não tiver rodado, deixe no RETOMAR o que conferir e feche.
Se o portão reprovar por outra causa, ela entra no O1.
Qualquer outra coisa que aparecer vira uma linha na seção 5 do sprint-1.md, sem explorar.
Sem agentes.
Ao fechar: o bastão no RETOMAR para o O3, commit e push.
```

### Prompt 2 — Claude Code, O3 (sessão em Opus 5.5, médio; agente campo-de-acao em Sonnet 5.5, alto)
```
Serviço do primeiro momento do K-004, objetivo O3 (K-121, pedido real de Vicente). Confira o modelo da sessão: Opus 5.5, esforço médio; se for outro, avise e pare.
Leia o topo do RETOMAR.md e as seções 1, 2, 3 (O3, com o pedido, os parâmetros e os cuidados), 5 e 7 do sprint-1.md.
No quadro, ponha o K-121 em Fazendo; o K-004 fica com o estado salvo.
Antes do agente, diga quantas chamadas faz e quanto devem gastar (1 ou 2; o kit mediu 103.960 tokens numa chamada).
Chame o agente campo-de-acao (Sonnet 5.5, alto; teto de 25 turnos; sem web) com:
- as fontes: acervo/fichas/CL-0001.md, acervo/fichas/educacao/CL-0001.md, campo_de_acao/kit-fonte-primaria-cajuina.md e a tabela das 5 aulas da seção 3 do sprint-1.md;
- os parâmetros:
  - público em aberto: cada aula traz um campo "ajuste ao público", vazio;
  - cada aula numa hora-aula de 50 minutos, marcada "não conferido";
  - uso de Vicente e das turmas, não publicado;
- as regras:
  - toda frase sobre a cajuína termina com [PR-nnnn] que existe no acervo, e diz o grau quando a Proposição é intermediária;
  - Faltas à vista e carimbo mínimo em cada aula;
  - nenhum nome de quem pratica;
  - nenhum detalhe ritual de povo nomeado;
  - nada sanitário nem jurídico;
  - nenhum fato fora do acervo: o que falta é Falta;
- a saída: grave item a item em campo_de_acao/aulas-caju/ (programa.md, aula-1.md a aula-5.md), cada um marcado "rascunho, não publicado".
Depois, sem IA:
- confira por script que todas as marcas PR e FO existem;
- rode procurar_dado_pessoal.py;
- confira o carimbo em cada arquivo;
- grave o log de cada chamada com scripts/registrar_log.py.
Faça o commit e o push.
Pronto quando: os 6 arquivos gravados, 100% das marcas existindo, entregues a Vicente para a revisão.
O que aparecer vira uma linha na seção 5. Acima de 80% na leitura oficial, termine o passo e grave o RETOMAR.
Ao fechar: o bastão no RETOMAR.
```

### Prompt 2b — Claude Code, O3 refeito pela D-063 (sessão em Opus 5.5, médio; agente campo-de-acao em Sonnet 5.5, alto)
```
O3 refeito (K-121), pela D-063: o programa de aulas da cajuína. Confira o modelo da sessão: Opus 5.5, esforço médio; se for outro, avise e pare.
Leia o topo do RETOMAR.md, a D-063 (trilhas/decisoes/D-063.json), a seção 3 do sprint-1.md (O3, com "O3, revisão") e as duas críticas em trilhas/planejamento/rodadas/2026-11-27_K-004/revisao-aulas/.
Antes do agente, diga quantas chamadas faz e quanto devem gastar (2; a primeira versão gastou 93.766 + 106.213 tokens; esta deve gastar menos, porque o script faz o material, as referências e a nota).
Chame o agente campo-de-acao (harness 0.3.1, habilidade planejar-aulas 0.2.0; Sonnet 5.5, alto; teto de 25 turnos; sem web), uma chamada por vez, com:
- a pasta do programa: campo_de_acao/aulas-cajuina/;
- as fontes de escolha: acervo/fichas/CL-0001.md e acervo/fichas/educacao/CL-0001.md, e a escolha de conteúdo da tabela das aulas (seção 3 do sprint-1.md), só como lista de afirmações; o programa é da cajuína, com o caju como parte dela;
- a primeira versão (campo_de_acao/aulas-caju/) só como contraexemplo de forma;
- os parâmetros: montagens em 1, 3 e 5 aulas de uma hora-aula (50 minutos, "não conferido"); público e educador em aberto (versão geral; a adaptação fica na nota); uso de Vicente e das turmas, rascunho não publicado;
- os pontos procedentes das críticas (lista em "O3, revisão").
Chamada 1: programa.json, material, abertura e metade dos blocos. Chamada 2: o resto dos blocos, kit.md, conferir até passar, e montar em 1, 3 e 5 aulas (--aulas N --saida campo_de_acao/aulas-cajuina/N-aula(s)).
Depois, sem IA: rode de novo montar_programa.py conferir; procurar_dado_pessoal.py nos arquivos; remova campo_de_acao/aulas-caju/; grave o log de cada chamada com scripts/registrar_log.py (tokens do retorno do Agent, para comparar com a primeira versão).
Faça o commit e o push.
Pronto quando: conferir passa, as três montagens gravadas, aulas-caju removida, entregues a Vicente para a revisão.
O que aparecer vira uma linha na seção 5. Acima de 80% na leitura oficial, termine o passo e grave o RETOMAR.
Ao fechar: o bastão no RETOMAR.
```

### Prompt 3 — Claude Code, O2 (Opus 5.5, médio; com Vicente presente)
```
Serviço do primeiro momento do K-004, objetivo O2: uma decisão só. Confira o modelo: Opus 5.5, esforço médio; se for outro, avise e pare.
Leia o topo do RETOMAR.md; as seções 0, 1, 3 (O2) e 7 do sprint-1.md; trilhas/decisoes/D-058.json e D-061.json; e a seção 5 de trilhas/planejamento/rodadas/2026-11-27_K-004/reuniao.md.
Pela habilidade registrar-decisao:
- devolva a Vicente a essência final dos itens (a) a (d) do O2, com a definição dele de "o que falta" (fala 4);
- confira as palavras ainda lidas e não confirmadas;
- pergunte só se o item (e), a D-058, entra.
Grave trilhas/decisoes/D-062.json só depois da confirmação dele, com o lugar onde ele confirmou. Ponha uma linha de essência no AGENTS.md. Valide com scripts/validar.py.
Faça o commit e o push. Sem agentes.
Pronto quando: a D-062 gravada e válida.
Ao fechar: o bastão no RETOMAR.
```

### Prompt 4 — Antigravity, auditoria (Gemini 4 Neon, esforço alto)
```
Auditoria do serviço do primeiro momento do K-004. Você não fez o serviço (D-038). Modelo: Gemini 4 Neon, esforço alto.
Leia AGENTS.md, o topo do RETOMAR.md e trilhas/planejamento/rodadas/2026-11-27_K-004/sprint-1.md inteiro.
Volta 1, pela lista da seção 6:
- O1: o commit do O1 mexe só na linha da ordenação e no comentário; a trava tem 275 casos em ordem; o log do portão da rodada seguinte diz "passa".
- O2: a D-062 é a essência confirmada, e não a transcrição; não há exceção nova às regras (D-061, item 5). Se a D-062 ainda não existir, deixe o O2 para a volta seguinte.
- O3: abra cada acervo/proposicoes/PR-nnnn.json citado e confira:
  - cada frase é fiel ao valor da Proposição;
  - o grau é dito quando a Proposição é intermediária;
  - as Faltas e o carimbo estão em cada aula;
  - nenhum nome de quem pratica nem detalhe ritual de povo nomeado;
  - nenhum fato sem fonte; nenhum exemplo virou regra (D-061, item 2).
- Seção 5: nada se perdeu e nada entrou sem interagir.
Só aponte; não corrija nada. Escreva na seção 8, no formato dela: A1, A2..., com arquivo:linha, o que viu e o que propõe.
Voltas seguintes: leia as respostas de quem fez, e responda "acordo" ou aponte de novo, com o porquê.
No fim de cada volta: anote o modelo e quanto gastou; commit e push só do sprint-1.md e do RETOMAR, com o bastão ao Claude Code.
```

### Prompt 5 — Claude Code, resposta à auditoria (Opus 5.5, médio; a cada volta)
```
Resposta à auditoria do serviço do primeiro momento do K-004. Confira o modelo: Opus 5.5, esforço médio; se for outro, avise e pare.
Leia o topo do RETOMAR.md e as seções 6 e 8 do sprint-1.md.
Para cada ponto A-n sem estado final, reflita antes de responder e escreva logo abaixo dele: "concordo" (com o que vai mudar), "concordo em parte" ou "discordo", sempre com o porquê e a evidência (arquivo:linha).
Não corrija nada que não tenha "acordo" da Antigravity.
Nos pontos com acordo:
- aplique a correção;
- refaça a conferência por script do objetivo tocado;
- marque o estado "acordo (corrigido no commit X)".
Ponto sem acordo depois de duas voltas: marque "a Vicente", com as duas leituras.
Faça o commit e o push. Ao fechar: o bastão no RETOMAR à Antigravity, ou o fim do serviço se todos os pontos tiverem estado final.
```
