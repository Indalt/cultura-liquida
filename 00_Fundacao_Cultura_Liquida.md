# Cultura Líquida — Documento de Fundação

**Versão 0.3 · 14/12/2026** (substitui a v0.2 de 16/10/2026, que fica no histórico do Git, commit 116cc532; a v0.1 está no commit e868a98) · Responsável: Vicente, pessoa natural (vicente@dacaatinga.com.br)

**Para quem lê:** Vicente e qualquer sessão de IA aberta nesta pasta. Antes de agir, leia o §0: ele diz o que ler em cada sessão.

**Quem escreveu esta versão [VIGENTE]:** a versão nova é da sessão de planejamento de melhorias (D-035). A v0.3 foi escrita no cartão K-004, bloco 9 da reunião de 27/11/2026, a partir da lista `trilhas/planejamento/proxima-versao.md` (V-01 a V-39), dos doze fundamentos (D-061, D-062) e das referências de `trilhas/2026-11-22_logica/base.md` conferidas antes de usar; os agentes e as habilidades do projeto ficam em `.claude/`, com o seu harness (o conjunto de instruções, exemplos e verificações que envolve cada agente), operados pelo Claude Code e pelo Antigravity em sequência (D-060). O bloco 10 conferiu a versão por script (`scripts/checar_fundacao.py`, `scripts/comparar_anexos.py`, `scripts/gerar_anexo_e.py --de-ambientes --conferir`); a trilha da escrita está em `trilhas/2026-12-14_fundacao-v0.3/`. Esta versão vale como texto pronto para a leitura de Vicente; ela não registra aprovação dele.

**O que mudou da v0.2 para a v0.3:**
1. O §2 ganha a regra-mãe (D-038: a ferramenta decide os itens pela regra; Vicente decide as regras), a base sem revisão de rotina (D-037), os doze fundamentos (§2.1), o quadro lógico declarado da voz própria nos cinco lugares (§2.2) e a página fixa dos vieses estruturais (§2.3), pela D-061 e pela D-062.
2. As três frentes e o quadro entram no §0 e no §1 (D-036); com esta versão acaba a exceção das linhas da seção 6A do brief de execuções, e as decisões passam a valer pelo texto e pelos registros (D-034, D-035).
3. A CLB se identifica pelo termo enquanto ele não for ambíguo; nenhuma fonte é verdade única (D-039). Isso fecha a unidade da ficha, que estava [ABERTO].
4. A cota humana passa a servir a conflitos, a Faltas jurídicas a liberar e à auditoria da ferramenta; o trecho abaixo do limiar fica Falta; a quarentena sai pela regra versionada; a amostra sorteada audita a ferramenta (D-037, D-038).
5. Os §5 e §7 contam o que o piloto construiu e testou: rotinas e Actions já na fase 1, a ordem dos passos no piloto, o fim do "único bloqueio", a saída de reserva em outra nuvem (D-031 a D-033, D-048 a D-056), a cópia arquivada só quando já existe (D-043, D-048) e os passos como cartões do quadro.
6. Os §8, §10 e §11 ficam com o que trava, as perguntas como insumos para reavaliar o plano e um teto por frente (D-023, D-036, D-040, D-050); o §9 registra as D-031 a D-067 pela essência.
7. O Anexo C ganha os fatos de 17/10/2026, a BNCC conferida e o C.4 com as referências da lógica e o nível de cada uma; o Anexo D ganha a trilha da v0.2 à v0.3; o Anexo E passa a sair do registro de ambientes (`ambientes/`), com o estado calculado de cada um.
8. Os Anexos A e B seguem intactos.
9. Fora do texto: esta versão foi escrita com a lista da próxima versão como entrada e conferida por script; o `scripts/checar_fundacao.py` volta a cobrar as D-015 a D-064 pela essência (os termos-chave das D-036 a D-064 ficam num arquivo à parte, `essencias-d036-d064.json`, até a junção ser confirmada), e também os doze fundamentos, os cinco lugares, os catorze vieses e a linguagem do domínio. A configuração por frente e o passo corrente no `AGENTS.md` e no `CLAUDE.md` ficam para a sessão que pode editá-los, e a verificação por um harness diferente fica pendente.
10. Acerto de 24/12/2026, antes da leitura de Vicente: cinco pontos em que o texto contradizia o sistema (a Falta F-0003, o nome do autor na Fonte, a proteção do `main`, o tamanho do lote de máquina e a precedência) passam a dizer o que vale hoje, sem mudar nenhuma decisão. O `scripts/checar_fundacao.py --coerencia` passa a comparar os dois lados; o que cada ponto dizia e o que o confirma está em `trilhas/2026-12-14_fundacao-v0.3/leitura-vicente.md`.
11. Acerto de 25/12/2026, também antes da leitura de Vicente: as D-065, D-066 e D-067 entram no §9, e o texto passa a dizer o que elas mudaram na contagem das origens (princípio 3, §2.3 e §6), na quase cópia (§6), na divergência (princípio 3) e no limite das vozes da primeira versão (§2.3). O antes e o depois estão na mesma nota.

**O que mudou da v0.1 para a v0.2** (registro histórico):
1. As decisões de 15 a 17/10 entram pela essência confirmada por Vicente (D-015 a D-030, §9); a D-030 pede que os logs e o que o projeto publica digam o seu alcance, o que de fato se conseguiu olhar e o que ficou de fora, como a ciência preconiza.
2. Governança no §0: legenda das referências Pn, acordo 6 (exemplos não limitam), "[PROPOSTA] não é plano" e registro de comentários pela essência.
3. Rastrear deixa de ser "RSS criados por nós" (RSS é o feed, a lista de novidades que um site publica para quem a assina) e passa ao modelo monitoramento × escavação (§1, §5).
4. A casa do projeto é o repositório público `Indalt/cultura-liquida` (§1, §5.1).
5. Os princípios ganham W como dimensão, a Falta, o "não julgamos" e a reconstituição (§2).
6. O legado segue a D-024: só entra o verificável, o resto não se apaga e o site não é aproveitado (§3); o modelo de dados é reescrito (§6).
7. Os passos ganham fase 1, fase 2 e gatilho (§7); pendências, perguntas e orçamento são atualizados (§8, §10, §11).
8. O Anexo C ganha o C.3 (nível de cada referência); entram os Anexos D (trilha da análise) e E (ambientes candidatos).

## Sumário

0. Como usar este documento
1. O projeto em uma página
2. Princípios (2.1 Os doze fundamentos; 2.2 O quadro lógico declarado; 2.3 Vieses estruturais)
3. Legado: o que existe e o que a análise aprendeu
4. Memória conceitual: cada pedido, seu contexto e seu status
5. Arquitetura proposta
6. Modelo de dados mínimo
7. Passos e ordem
8. Decisões pendentes
9. Registro de Decisões
10. Perguntas abertas para compreender
11. Orçamento e ritmo
- Anexo A — Índice P1–P97 (verbatim)
- Anexo B — Mensagem de 13/10/2026 (verbatim)
- Anexo C — Referências verificadas
  - C.1 Leis e normas brasileiras
  - C.2 Ferramentas e métodos
  - C.3 Nível de verificação de cada referência
  - C.4 Referências do quadro lógico (§2.2) e o nível de cada uma
- Anexo D — Trilha da análise (resumo)
- Anexo E — Ambientes registrados

---

## 0. Como usar este documento

- Este é o primeiro arquivo da pasta e a **fonte de verdade** do projeto. Vale até ser substituído por uma versão posterior anotada no Registro de Decisões (§9).
- **Precedência [VIGENTE]:** com a v0.3, acaba a exceção pela qual o roteiro e o brief de execuções valiam sobre o texto nas linhas da seção 6A do brief (D-034, D-035): vale este texto. As decisões gravadas depois desta versão valem pelos seus registros em `trilhas/decisoes/` até a versão seguinte, que as traz para o texto (D-035, diretriz 5).
- **As três frentes e o quadro [VIGENTE]** (D-036): o projeto anda em três frentes, o **planejamento** de melhorias (sessões curtas e periódicas que leem a memória do planejamento em arquivos, com ferramentas e teto próprios), o **desenvolvimento** (sessões na IDE, um cartão por vez, para construir e corrigir a ferramenta) e a **operação** (a ferramenta trabalha por rotinas e automações, sem depender de sessões, e Vicente acompanha sem precisar da IDE). Toda sessão começa pelo quadro (`trilhas/planejamento/quadro.md`, na fase 1) e pelo estado do planejamento, pega um cartão e o move (A fazer, Fazendo, Concluído). O que cada frente lê: o planejamento, o seu kit em `trilhas/planejamento/`; o desenvolvimento, o cartão, o passo corrente e a retomada; a operação, `ambientes/rotinas.json` e o relatório do dia em `trilhas/relatorios/`.
- **Como ler sem gastar demais:** cada sessão lê §0, §1, §2, o passo corrente em §7, §8 e §9, e o checklist de execução em `trilhas/`. O §4 e os Anexos A, B, D e E são consultados por busca da referência, não lidos inteiros sem necessidade.
- **Legenda das referências [VIGENTE]:** "Pn" é o pedido n de Vicente na conversa original, transcrito no Anexo A; para achá-lo, buscar `#### Pn` (ex.: `#### P38`). "D-nnn" é a decisão n do Registro de Decisões (§9).
- **Marcadores de status:**
  - **[VIGENTE]**: decidido e valendo.
  - **[REFORMULADO 13/10]**: decidido antes e redefinido em 13/10/2026.
  - **[ADIADO]**: decidido para depois.
  - **[PROPOSTA]**: desenho da análise, ainda não aprovado por Vicente.
  - **[PENDENTE]**: decisão a tomar no passo indicado (§8).
  - **[ABERTO]**: precisa ser compreendido antes de decidir (§10).
- **[PROPOSTA] não é plano [VIGENTE]:** nenhum agente executa um item [PROPOSTA]. Um item vira plano um a um, com uma entrada no §9 que traz a essência confirmada por Vicente e a diretriz resultante. Onde a Fundação permite valor provisório, a execução usa o valor e segue (D-034); os números ficam no registro `esquemas/valores-provisorios.json`, com a versão de cada regra, até o K-005 os calibrar (D-038).
- **Regra de Ouro** (P38, mantida): nenhum agente inventa solução fora do plano. Diante de uma dificuldade, recorre a este documento e ao passo corrente; se não resolverem, para e pergunta a Vicente.
- **Acordos de trabalho:**
  1. Perguntas servem para compreender, nunca para direcionar com escolhas binárias (pedido de Vicente em 12/10/2026, na conversa que analisou o legado).
  2. Nada de simulação apresentada como execução (P96): o que não foi feito não é relatado como feito.
  3. Não simplificar para conseguir executar (P79): se algo não couber, dizer e parar.
  4. Tudo o que é feito deixa trilha: o que se buscou, onde, o que se encontrou, o que se descartou e por quê.
  5. O plano só muda com uma entrada no Registro de Decisões e uma nova versão deste documento.
  6. Exemplos ilustram e nunca limitam o trabalho (D-017): uma lista de exemplos nunca vira critério de exclusão, e o que se usa para explicar não entra no sistema, nos códigos, nas listas fixas, nas ferramentas, nos valores, nos testes nem no escopo (D-061).
  7. Não se pergunta o que o plano responde; o que restar diz aonde se quer chegar e é insumo para reavaliar o plano (D-034). O que surge no meio da execução não se explora: anota-se, com destino, para a sessão de planejamento (D-035).
  8. O que ainda não se fez fica no backlog, isolado dos objetivos e sem se esquecer; entra num sprint só quando impede um objetivo de chegar ao seu "pronto quando". A exceção é o que é obrigação legal ou barra agora (dado pessoal, Falta jurídica que vale agora, proibição expressa), que interrompe sempre (D-062).
  9. Quando uma mudança faz um teste deixar de passar, ela só entra depois de verificada e confirmada; os testes nunca se enfraquecem para passar (D-059).
- **Comentário novo de Vicente [VIGENTE]:** registra-se pela essência, nunca como transcrição. Passos: (1) captar o sentido; (2) conferir palavras ambíguas pelo contexto ("por princípio" pode querer dizer "de início"); (3) devolver o entendido e pedir confirmação; (4) só então escrever a diretriz. A fala original fica só na trilha.
- **Trilhas:** o diário de sessão, o checklist, a pesquisa, as conferências e os logs ficam em `trilhas/`, não no Registro de Decisões. O resumo da análise que gerou esta versão está no Anexo D.

---

## 1. O projeto em uma página

**Cultura Líquida Brasileira (CLB):** uma bebida e tudo o que a faz existir: insumos, modos de fazer, técnicas, recipientes, tempos, lugares, pessoas e modos de transmitir. A prioridade são os insumos nativos, sem excluir o que se tradicionalizou na cultura popular (P6).

**Propósito:** encontrar, organizar e devolver o que se pode saber sobre as CLB, a partir de 1900 e com o eixo do tempo elástico para outros períodos (P9, P31), com cada informação rastreável até a origem e com o caminho à vista.

**Quem trabalha [VIGENTE]:** na fase 1, só Vicente e os agentes, com logs; o responsável é Vicente, pessoa natural (D-026). Os agentes ficam em `.claude/` e são operados pelo Claude Code e pelo Antigravity, um de cada vez (D-060). A ferramenta decide os itens pela regra, e Vicente decide as regras (D-038): ele é chamado só por conflito sobre o que está na base ou por Falta jurídica a liberar, e a base não passa por revisão de rotina (D-037). A segunda leitura vem do validador, de um verificador com harness diferente e do auditor; a amostra sorteada audita a ferramenta, não a base, e o que ela acha vai à trilha de melhorias (D-037, D-038).

**Três movimentos, feitos pelas três frentes** (D-036): o planejamento decide o que muda, o desenvolvimento constrói e corrige a ferramenta, e a operação faz os três movimentos todos os dias, por rotinas.

1. **Rastrear** [PROPOSTA quanto ao desenho; detalhe no §5]. Um **ambiente** é um lugar onde se busca (acervo, arquivo, base, site). Cada ambiente recebe dois tipos de trabalho:
   - **monitoramento:** acompanhar o que aparece de novo, de forma automática e barata, por script ou API (interface que um sistema oferece para ser consultado por programas);
   - **escavação:** buscar para trás, a partir de 1900, o que o ambiente já guarda; é assistida e cara, por API quando a fonte permite e por pessoa quando ela barra robôs.

   Cada **Consulta** fica registrada com o seu tipo, inclusive a busca **só por descritores** (sem o nome da bebida), a única que acha o que ainda não tem nome (P3, P5). Um ambiente é dado como exaurido por consulta e período; uma variante nova o reabre. O projeto também fica aberto a receber documentação de outras pessoas (canais no Passo 4). O tratamento com IA roda também por rotina já na fase 1, depois do teste e da aprovação da habilidade (D-032, D-027); hoje é a rotina do Claude do K-113, nos tetos da D-050, até haver cota paga (D-056), e a liberação da IA em escala espera a fila do K-004 (D-058). As rotinas sem IA rodam todo dia (D-048).
2. **Organizar.** Um wiki com glossário de palavras clicáveis que levam à informação completa de cada item. Cada item pode ter uma ilustração de baixa resolução, como um desenho técnico do modo de produzir e das técnicas, para que a visualidade anime a leitura. Termos e booleanos (os operadores de busca E, OU, NÃO) seguem a ciência terminológica, que estuda os termos de uma área a partir do uso. O grafo 4D (X insumo, Y processo, Z tempo, W compreensão local) é organizado pela lógica paraconsistente, que admite contradições sem que o conjunto desabe.
3. **Devolver e agir.** Educação dentro da ficha de cada CLB; pedagogia como ferramenta de planejar aulas; salvaguarda e política dentro das leis brasileiras; tecnologia comunitária que avisa, sem apagar nem discriminar. Os artefatos do campo de ação são feitos sob demanda. Os tiers organizam o que cada grupo de interesse vê primeiro.

**Casa do projeto [VIGENTE]:** o repositório `Indalt/cultura-liquida` no GitHub, na conta Indalt, sincronizado com esta pasta e com commits de Vicente (D-021). O Git é o sistema que guarda o histórico de versões dos arquivos; cada commit é uma gravação desse histórico, com autor e data. O repositório é **público**: o que entra no Git é publicação aberta, e o legado e os dados pessoais de terceiros ficam fora. O Google só entra se for necessário; usar a nuvem para buscas e tratamentos com IA fica a considerar, sem compromisso firme. No futuro, pensar em fechar o repositório e abri-lo só para quem Vicente quiser. Detalhe no §5.1.

**Legado [VIGENTE]:** o sistema anterior, feito com o Gemini no Google Drive entre 10 e 12/10/2026, é legado: só entra no acervo o que for verificável e condizente com as regras novas; o resto não se apaga e fica como está, só leitura (D-024, §3).

---

## 2. Princípios [VIGENTE]

Os princípios valem "de início" e são proporcionais: depois das coletas e verificações da fase 1, há uma revisão de essencialidade (jurídico, colaboração, organização), sem desprezar nenhuma obrigação legal, e toda barreira jurídica traz o porquê e um caminho de liberação assistido, porque o projeto é uma biblioteca informativa com proposições, não uma réplica da legislação; o grafo 4D fica fora dessa revisão (D-025). Onde aparece *Na prática* [PROPOSTA], o princípio está decidido e o desenho ainda não; onde o piloto já construiu e testou o desenho, o texto diz o que existe e onde. O modelo de dados está no §6; a trilha da análise, no Anexo D. Os doze fundamentos do sistema, o quadro lógico declarado e a página fixa dos vieses estão no fim desta seção (§2.1 a §2.3).

1. **Transparência e rastreabilidade** (P90–P93, P97; 13/10). Cada informação mostra de onde veio: o link ou, se não houver, o caminho percorrido (P97). O que o projeto publica diz o seu alcance junto do que afirma: o que de fato se olhou e o que ficou de fora, nunca tudo o que se conhece (D-030). Em 13/10, Vicente levantou a hipótese ("talvez") de que a falta de transparência do legado venha da IA, que entrega sem mostrar como.
   - *Na prática* [PROPOSTA]: trilha completa (busca → ambiente → resultado → documento → trecho literal → afirmação → ficha); localizador em toda fonte (página, URL, link permanente); relatórios com números calculados, nunca narrados.
   - *Custódia do texto da fonte* [PROPOSTA]: o repositório é público (D-021) e o texto de terceiros não entra no Git. Por isso o trecho literal é conferido **no momento da extração**, lendo o texto da fonte; a cópia arquivada no Wayback (o arquivo público de páginas da web; Anexo C) só se lê quando a fonte original não abre, e só se registra a captura que já existe: a fonte sem captura fica com link, trecho, hash e data e a Falta "sem cópia arquivada" (D-043, D-048). No Git ficam só o trecho, um pedaço antes e outro depois, o localizador, o hash do texto lido (uma impressão digital que muda se o texto mudar) e a data. No Git, a Fonte leva o nome do autor da obra, como está impresso nela, porque a citação só vale com autor e origem (Lei 9.610, art. 46, III) e esse nome não é dado pessoal a barrar (D-042); a pessoa citada dentro da obra fica por código. Detalhe no §6.

2. **Ciência terminológica para termos e booleanos** (P3, P23, P24; 13/10). Termos e booleanos seguem a ciência terminológica, e o glossário nasce de baixo para cima (P24). A variação (regional, étnica, histórica, de grafia) é dado, e não ruído: é a leitura da socioterminologia trazida na resposta à P23, que pede um glossário diacrônico, isto é, que acompanha a mudança dos termos no tempo.
   - *Termo como entrada terminológica* [PROPOSTA]: uma entrada terminológica é o registro de um conceito com tudo o que o nomeia. Vai do conceito às designações (os nomes), delas às variantes, cada uma com o seu uso no lugar e no tempo, e às abonações (contextos de uso, cada um com a sua fonte); a definição se constrói a partir das abonações. O termo nasce **candidato** e passa a **atestado** com a primeira abonação cujo trecho foi localizado (princípio 9); os termos do legado entram como candidatos. A estrutura segue o TBX (ISO 30042) e se exporta para SKOS, dois formatos de troca de terminologias e vocabulários (a conferir no Passo 1). Detalhe no §6.
   - A variante linguística, que vai ao glossário, não se confunde com a forma de busca (erro de OCR, a leitura automática de texto em imagem, ou grafia truncada), que só vai ao booleano.
   - [PROPOSTA] Um único registro gera, por script, os booleanos, os links do wiki e o glossário; o link leva à página do termo, que separa os sentidos regionais (P23). As buscas nascem dessa terminologia: termo + variantes + descritores processuais (P3), na sintaxe de cada ambiente. Uma variante nova achada numa fonte gera um booleano novo e uma busca nova. Assim, o glossário vira o motor de busca do sistema.

3. **Lógica paraconsistente para organizar o grafo 4D** (P27–P29; 13/10). Contradições convivem sem trivializar o sistema (Newton da Costa; quase-verdade; arestas de tensão, P29). O detalhe técnico está no Anexo C.
   - **As quatro dimensões:** cada ponto do grafo é um elemento de prática (técnica, uso de insumo, recipiente…) com quatro coordenadas. **X**, matriz material (insumos), e **Y**, matriz operacional (processos e técnicas), vêm da tradução curta; são coordenadas independentes, partidas logicamente, não espaços semânticos (P28). **Z** é o tempo elástico desde 1900 (P9, P31).
   - **W, a compreensão local [VIGENTE]:** W é o modo como se entende o que se coleta: a prática comum da região (o conhecimento compartilhado), e não a de um indivíduo; é uma episteme própria (um modo próprio de conhecer), mas traduzível, e é tratada como dimensão de verdade, não como lista vinda de cima; o que não foi captado é Falta, dita e nunca completada; o saber comum muda de forma autóctone (por dentro da própria comunidade) ou por interação com outras comunidades (D-018).
   - **Falta:** é o registro do que não se sabe ou não se pode dizer (compreensão local não captada, impedimento jurídico, fonte inacessível, trecho não verificável por máquina), com o que falta e por quê. Nenhum agente a preenche por inferência; no wiki, ela aparece como tal. A Falta jurídica vem do agente Jurídico, que é de precaução: cria Faltas e nunca autoriza (D-020). O desenho do registro é [PROPOSTA] (§6).
   - [PROPOSTA] W ganha um registro próprio, **Compreensão local** (designação local, lugar, comunidade, período e fontes), como X tem Insumo e Y tem Processo; os valores nascem dos dados (princípio 7). Uma relação **Transformação** liga compreensões de períodos diferentes, com o tipo (autóctone ou por interação, e com qual comunidade ou conhecimento). A prática de um indivíduo entra no acervo (princípio 10) e passa a ancorar W quando é atestada como prática comum. No wiki, a ficha mostra primeiro a compreensão local e depois a tradução.
   - **Admissão [VIGENTE]:** não julgamos (D-019): a prática que atende aos critérios de prática cultural é admitida como evidência e pode ignorar tentativas de revisionismo; a fonte contrária não corrige, só documenta, e fica anexada sem derrubar a prática admitida; se a própria fonte corrige (a si ou a outra), documenta-se a correção, que nós não aplicamos; não é preciso documentar tudo. [PROPOSTA] O revisionismo deixado de fora deixa uma linha na trilha ("não admitida: revisionismo", acordo 4); o que conta como revisionismo é pergunta aberta (§10).
   - **Critérios de prática cultural [VIGENTE]:** vêm da lei, que os combina em três normas: CF art. 216; Convenção da UNESCO de 2003 (Decreto 5.753/2006, art. 2); Decreto 3.551/2000 (D-022). Os textos e o nível de conferência estão no Anexo C. A continuidade histórica e a relevância nacional do Decreto 3.551/2000 valem para o registro no IPHAN, não para admitir uma prática no acervo; e a Convenção admite, em alguns casos, indivíduos como portadores, de modo que uma prática pode ser cultural sem ser ainda a prática comum que ancora W.
   - **A CLB pelo termo [VIGENTE]:** a CLB se identifica pelo termo enquanto ele não for ambíguo; os lugares, os grupos e os períodos em que ela aparece são dados que as fontes mostram, e um termo ambíguo se desdobra em mais de uma CLB. Nenhuma fonte é verdade única, nem a institucional: o registro do IPHAN é uma fonte com perspectiva institucional que fala sobre a CLB (D-039).
   - [PROPOSTA] Cada critério vira um campo da CLB situada (a bebida, identificada pelo termo, com os lugares, grupos e períodos que as fontes mostram), preenchido com a evidência que o atesta: referência à identidade ou à memória de um grupo; reconhecimento pelo grupo; transmissão entre gerações; recriação, que é a Transformação de W. O critério ainda não atestado vira Falta, nunca recusa (princípio 10). A régua de 4 filtros (P14) continua só para triar as contribuições de pessoas; não define o que é prática cultural.
   - **Proposição e Evidência** [PROPOSTA]: uma **Proposição** é uma afirmação sobre a CLB situada, na forma CLB situada × atributo × valor × período. Ela junta as suas **Evidências**; cada Evidência é um trecho de fonte localizado.
   - **μ e λ por linhagens** [PROPOSTA]: cada Proposição e cada aresta recebe dois graus entre 0 e 1, como na Lógica Paraconsistente Anotada Evidencial Eτ (linha de Newton da Costa e Jair Minoro Abe): **μ**, quanta documentação há a favor, e **λ**, quanta documentação divergente foi registrada. São calculados por script, nunca estimados pela IA, e contados por **linhagens independentes**: uma linhagem é o conjunto de textos que tiram a informação uns dos outros (`deriva_de`) ou da mesma obra, mesmo que ela não esteja no acervo (`linhagem`), e dez textos que copiam o mesmo autor contam como um. A origem sai do que a própria fonte diz, com o trecho que prova, e da comparação dos textos por script; na dúvida, as fontes ficam separadas e marcadas (D-067). Não há peso por tipo de fonte, que faria da epistemologia contemporânea o juiz das outras, o que a P27 rejeita. μ e λ descrevem a documentação; não são veredito.
   - O algoritmo Para-analisador (Da Silva Filho e Abe) calcula o grau de certeza Dc = μ − λ e o grau de contradição Dct = μ + λ − 1. Os quatro estados extremos são nomes da lógica, não juízo sobre a prática: verdadeiro; falso; **inconsistente**, que quer dizer "há documentação divergente", e as duas convivem (P29); **paracompleto**, que é a Falta (P13, P22), acolhida e visível. Entre eles há estados intermediários (tipicamente 12 no total; Anexo C), que dão gradação sem forçar uma decisão.
   - **O que μ, λ e o Para-analisador são [VIGENTE]:** descrição da contagem de linhagens documentais, a favor e divergentes; não são a lógica do sistema, nem instrumento de decisão, nem veredito (fundamento 7, §2.1). O estado "inconsistente" é gatilho para reler as Evidências e as linhagens, nunca veredito sobre a prática ou sobre a fonte (D-062). Só conta a Evidência com trecho localizado e leitura fiel; cada linhagem conta uma vez, e a que tiver Evidência a favor e divergente vira tensão interna sinalizada, sem pesar dos dois lados (D-041). O texto da ficha e das aulas diz, então, "as fontes divergem" e quem diz cada lado, também quando os dois estão no mesmo documento (D-067). O script é `scripts/calcular_mu_lambda.py`, com a regra versionada no registro de valores provisórios.

4. **Rigor com o poder, hospitalidade com o vestígio** (P22, P13). O que sustenta decisões (política, saúde, ensino) exige fonte forte. O rigor recai sobre a documentação e sobre a nossa leitura dela, nunca sobre a prática, que não se julga (princípio 3). Fragmentos e pistas entram com selo próprio e ficam visíveis; o que não se sabe aparece como Falta. Nada disso é descartado nem completado.

5. **Cânone rigoroso, aberto ao desconhecido** (P5). Processos rigorosamente conhecidos, sem excluir os que ainda não são conhecidos (protocolo aberto para processos emergentes).

6. **Nativos primeiro, aculturados incluídos** (P6). Nunca descartar o insumo não nativo que se tornou de uso comum e se integrou à cultura popular. O status botânico-cultural é metadado de cada insumo.

7. **De baixo para cima** (P24). As categorias nascem das fontes e das pessoas, não de uma taxonomia imposta. Grafo-rizoma.

8. **Descritores processuais, não genéricos** (P3). Buscar pelo que se descreve (modo de fazer, insumo, recipiente, tempo, quem ensinou), para não buscar só o que já se conhece.

9. **Fontes reais e verificáveis para tudo** (P90–P92). Vale para a busca, para o processamento e para o próprio auditor. Todo fato traz URL e nível: "oficial" só se a página oficial abriu; senão, "secundária" ou "não conferido". Nada de memória apresentada como conferido. Um fato que não se consegue conferir não para o trabalho: fica marcado e o trabalho segue. Proteções anti-robô (bloqueio, captcha, verificação de navegador) nunca se contornam [VIGENTE]: a fonte que hoje está na via humana por bloqueio de robô só passa a um adaptador quando o juridico confere que os termos de uso não proíbem o acesso automatizado e um teste mostra um host oficial do mesmo serviço sem desafio; não se resolve desafio, não se esconde que é robô e se para no primeiro desafio (D-044; §5.2). Até haver financiamento, a fonte que pede cadastro ou outra intervenção humana para o acesso não se abre, e fica como passo para melhoria (D-049).
   - *Trecho conferido por script* [VIGENTE desde o piloto]: a pergunta "o trecho está no texto?" tem resposta exata e é respondida por script em Python (`scripts/localizar_trecho.py`), não por IA; uma IA conferindo outra repete o que falhou no legado (P62). A conferência roda a cada envio ao GitHub. Uma transcrição feita por IA fica marcada como tal, com o link da imagem da página. As palavras de negação e de sentido contrário têm de bater exatamente; a tolerância de semelhança vale só para OCR e grafia (D-041). Abaixo do limiar de semelhança, o trecho fica Falta "não verificável por máquina", dita e nunca completada, sem ir à revisão de ninguém; a busca assistida pode resolvê-la como fato novo (D-037; leitura A-06 aprovada pela D-038). A cota humana não revisa trechos: serve a conflitos, a Faltas jurídicas a liberar e à auditoria da ferramenta (D-037).
   - A conferência mede a fidelidade da **nossa** leitura (o trecho diz o que afirmamos que ele diz?), não a verdade da prática. Os eixos de status estão no §6. A localização do trecho, o validador e μ e λ nasceram no Passo 1, no piloto; o Passo 2 mantém o seu "pronto quando" (§7).

10. **Quarentena não descarta; valências equilibradas** (P85–P87). Valência é o peso de cada critério na triagem do funil. O que fica no topo do funil e não passa não deixa de servir: permanece em quarentena, com o selo `PENDENTE_JULGAMENTO`, e sai dela pela regra versionada, passando pelo portão e com uma Execução que diz quem aplicou a regra (agente ou script), a versão dela e o motivo; o julgamento de Vicente está na regra, que é sobre a admissão no acervo, não sobre a prática (princípio 3; D-037, D-038). Os agentes podem processar o que está na quarentena quando preenche os critérios, com o selo. Ajustar um critério não zera os outros (P86). Do mesmo modo, o legado que não entra no acervo não se apaga (D-024).

11. **Persistência e reconstituição** (P42). Tudo fica nesta pasta e no repositório `Indalt/cultura-liquida`, sincronizados (D-021), em arquivos legíveis por qualquer IA. Qualquer IA reconstitui o projeto só pela pasta e pelo repositório: se o computador apagar, o trabalho é retomado do início ao fim sem perder nada. O que fica fora do Git por regra (o legado, no Drive e em `legado/`, e os dados pessoais de terceiros) não é reconstituído pelo repositório.
   - *Na prática* [PROPOSTA]: cada sessão começa com `git pull` e termina com commit e `git push`; um mapa de custódia diz o que vive onde; o teste de reconstituição, no Passo 2, confere que se retoma o projeto só pela pasta e pelo repositório.

12. **Institucionalidade sem invasão** (13/10). Compreensão holística: considerar as ciências e as legislações, sem que a institucionalidade invada a dinâmica das relações culturais, a não ser quando essas relações prejudiquem as pessoas. Nesses casos, quando uma CLB causar problemas a quem a realiza, não há apagamento nem discriminação: há um aviso para que mais pesquisas sejam feitas. [PENDENTE] Leitura deste documento, a confirmar com Vicente (§10, pergunta 13): quando o risco já estiver verificado, o caso vai para a cartilha de biossegurança.
    - *Origem:* crítica de Vicente à leitura, atribuída à Escola dos Annales, que trataria qualquer interação com tecnologias sociais ou conhecimentos tradicionais como verdade essencial da epistemologia de uma comunidade.

13. **Leis brasileiras como moldura** (13/10). Salvaguarda e política respeitam as regras e leis do Brasil (Anexo C). Nenhuma obrigação legal é desprezada: o que a lei impede de dizer ou publicar vira Falta jurídica, com o porquê e um caminho de liberação assistido (D-020, D-025).

14. **Tiers são grupos de interesse, não monetização** (13/10). Cada tier mostra o que mais interessa ao grupo organizado nele. Isso pode mudar.

15. **Campo de ação sob demanda** (13/10). Os artefatos são produzidos quando pedidos, nunca automaticamente. A forma dos campos está aberta a melhoria: "campos de ação podem ser melhores e mais realistas" (13/10).

16. **Infraestrutura simples, fidedigna e segura** (13/10). Sem sistema complexo de backend e frontend, a menos que seja impossível cumprir as exigências de outro modo.

17. **A regra-mãe: a ferramenta decide os itens pela regra; Vicente decide as regras [VIGENTE]** (D-038). A estrutura fica fixada: os estados do modelo (candidata; quarentena com o selo `PENDENTE_JULGAMENTO`; os eixos de status do §6), a versão da regra gravada em toda decisão automática e a separação entre quem propõe e quem aprova (quem propõe não aprova; o papel é trocável, e quem fez uma proposta não é quem a aprova). Os números (tamanhos, limiares, filas) são valores provisórios do registro `esquemas/valores-provisorios.json`, até o K-005 os calibrar com o que se mediu. No cartão de conflito, Vicente confere a leitura, nunca a prática. O que sustenta aviso, saúde ou política passa todo pelo auditor, fora da amostra (D-038).

18. **A base não tem revisão de rotina [VIGENTE]** (D-037). É uma base de conhecimento: a revisão humana só acontece quando uma das dimensões acusa conflito sobre o que está na base (uma Proposição em tensão) ou quando uma Falta jurídica pede liberação. A amostra sorteada audita a ferramenta, não a base, e o que ela acha vai à trilha de melhorias. Quem olha a base pode sugerir CLB novas ou mais conhecimento sobre uma CLB (pesquisadores, produtores, indústrias, quem convive com as comunidades, as próprias comunidades e seus membros, associações), e as buscas e escavações também percebem essas sugestões; as diretrizes de admissão seguem valendo.

### 2.1 Os doze fundamentos do sistema [VIGENTE]

Assentados no K-011 e confirmados por Vicente em 26/11/2026 (D-061), com os três pontos que ficaram em aberto fechados em 27/11/2026 (D-062). Os enunciados estão em `trilhas/planejamento/rodadas/2026-11-25_K-011/fundamentos.md`; aqui vão pela essência, e os princípios acima se leem com eles.

1. **O que o sistema faz vai além de buscar, encontrar e devolver.** Buscar pressupõe algo, encontrar é verificar, devolver organizado carrega viés, e o sistema pratica mais atos: acolher, situar, organizar, afirmar na voz própria, agir, proteger, auditar a si mesmo, durar e mudar. Os atos de `trilhas/2026-11-22_logica/base.md` (§2) dão conta no momento, e a lista é aberta (D-017).
2. **O rigor é não dizer mais do que as fontes permitem**, distinguindo o que foi observado, o que é Falta e o alcance da leitura (princípios 1, 4 e 9; D-030).
3. **O sistema fala em duas vozes.** A da atribuição ("a fonte F diz P no trecho T"), em que a lógica comum basta; e a voz própria ("o sistema diz": a ficha, a Educação, as arestas do grafo, as conclusões cruzadas), onde mora a escolha lógica (§2.2).
4. **Os regimes de saber são situados.** As diferenças entre regimes de saber têm lugar, período e compreensão local, e apresentam tensões formais ou políticas, não inconsistência lógica; dentro da ferramenta, resolvem-se situando ou predicando a tensão (D-018, D-019).
5. **A ferramenta não precisa de lógica não clássica nova.** O conflito entre regras, o termo ambíguo ao situar buscas, as afirmações opostas no mesmo contexto e a distância entre a tradução curta e W resolvem-se situando ou predicando a tensão.
6. **Uma lógica não clássica pode valer como regra do sistema na voz própria, sempre declarada como viés.** O sistema é maior que a ferramenta; nos cinco lugares do §2.2, uma lógica não clássica pode valer, sem obrigatoriedade prévia. Hoje o quadro se declara e não vira regra explícita: só vira quando um caso real pedir (D-062). O estado "inconsistente" é gatilho para reler, nunca veredito.
7. **μ e λ descrevem; não decidem.** μ, λ e o Para-analisador descrevem a contagem de linhagens documentais (a favor e divergentes); não são a lógica do sistema, nem instrumento de decisão, nem veredito (princípio 3).
8. **A cultura muda, e a identidade no tempo é uma tensão a observar.** A transformação cultural é onde algo é e não é ao mesmo tempo. A ferramenta lê estados, não a mudança; o código fixo de cada CLB e a identificação pelo termo (D-039) tratam como a mesma coisa, em todo tempo, o que se transmite e se recria, em tensão com a lei (D-022: transmissão e recriação) e com a Transformação de W (D-018). É o primeiro caso que o quadro lógico observa (§2.2).
9. **Todo conhecimento usado é um viés, e se declara.** Declarar o viés não o corrige: diz de onde se vê, e a perspectiva parcial e dita é condição de objetividade. Os vieses estruturais estão na página fixa do §2.3; nas fichas, entram como observação (D-061).
10. **Exemplos e linguagem ilustrativa ficam fora do sistema.** O que se usa para explicar fica só no texto explicativo e não entra no sistema, nos códigos, nas listas fixas, nas ferramentas, nos valores, nos testes nem no escopo (operacionaliza a D-017; D-061).
11. **A cajuína basta para o piloto.** O piloto é o entregue em 14/11/2026 (D-056), só com a cajuína; o que se coletou de outras CLB fica como candidatas (D-039), para o momento das buscas e da assimilação (D-061, que substitui a D-057).
12. **Trabalhar para chegar a algum lugar, sem exceções nem laços de regras e cartões.** Não se abrem exceções às regras vigentes, não se cria uma decisão avulsa a cada fala e não se reinventa o que já está encaminhado (D-034, D-035, D-038, D-046, D-060). O que não impede um objetivo vai ao backlog e não se esquece (D-062).

### 2.2 O quadro lógico declarado da voz própria [VIGENTE]

Declara-se agora o quadro lógico em que o sistema fala na voz própria (D-062, item 4 i). Na voz da atribuição vale a lógica comum; na voz própria, o sistema pede um tratamento não clássico em cinco lugares, e em cada um deles a linha de lógicas paraconsistentes de Newton da Costa e de quem trabalhou com ele tem uma família pronta, sem que isso a torne obrigatória:

| Lugar | O que acontece ali | Família de lógica que o descreve (declaração, não regra) |
|---|---|---|
| **A voz própria** | o sistema afirma por conta própria (ficha, Educação, arestas, conclusões cruzadas) com documentação que diverge | lógicas que admitem contradição sem que o conjunto desabe |
| **O alcance parcial** | o sistema diz o que vale no que se conseguiu olhar, não no todo | quase-verdade (verdade parcial, relativa a uma estrutura) |
| **O rigor com o poder** | o que sustenta aviso, saúde ou política pede mais lastro que o vestígio (princípio 4) | lógicas que marcam quando uma afirmação é bem-comportada |
| **As normas em conflito** | duas normas, ou a lei e a prática, mandam coisas que não cabem juntas | deôntica paraconsistente |
| **A identidade no tempo** | a mesma CLB é e não é a mesma ao se transmitir e se recriar (fundamento 8) | lógicas em que a identidade não vale para todo objeto |

- **Primeiro caso a observar:** a identidade da CLB no tempo, com o código fixo e a prática que muda.
- **O traço que mais combina com o projeto:** nessas lógicas a negação é clássica onde a afirmação é bem-comportada e só deixa de ser onde não é: clássico por padrão, não clássico só onde a documentação obriga.
- **O que é declaração e o que é regra:** hoje é declaração do quadro adotado, um viés dito (§2.3). Vira regra explícita do sistema só quando um caso real pedir, com decisão de Vicente; nada muda no código agora (D-062).
- **De onde vem a leitura:** `trilhas/2026-11-22_logica/base.md` (§3 e §4). As referências e o que se conseguiu conferir de cada uma estão no Anexo C (C.4); o que se diz de cada lógica é leitura do projeto, e só os dados bibliográficos foram conferidos.

### 2.3 Vieses estruturais (página fixa) [VIGENTE]

Esta é a página fixa que o wiki inteiro mostra (D-062, item 4 ii). Ela diz de onde o sistema vê, não o corrige. Ao lado dela, um bloco gerado por script a partir do alcance dos logs dirá o viés de cada rodada; esse bloco é um módulo ainda por fazer, no backlog. Nas fichas, os vieses entram como observação (D-061). No campo de ação basta o carimbo mínimo; uma nota de viés só vai ao artefato que sustenta decisão de poder quando um viés muda o que ele recomenda (D-062, item 4 iii; princípio 4).

| Viés | Efeito no que o sistema devolve | Onde já se diz |
|---|---|---|
| **Lógico:** o quadro de inferência adotado na voz própria | decide o que o sistema se permite concluir | §2.2 |
| **Nominal:** a busca parte de nomes e descritores conhecidos | o que não tem nome conhecido quase não aparece | alcance das Consultas (§5.3) |
| **Do arquivo:** só o escrito, digitalizado, indexado e aberto; sem conta nem cadastro (D-049); robôs barrados (D-044); a primeira versão traz só o que instituições e academia publicaram, inclusive a fala de quem faz citada nessas obras (D-067) | super-representa a academia e a instituição; sub-representa a oralidade e o acervo fechado; as vozes de quem se organiza fora das instituições ainda não estão aqui e ficam para a fase seguinte | Faltas de acesso; aqui; a defesa do projeto |
| **Da língua:** português, termos brasileiros | outras línguas e as grafias indígenas ficam à margem | aqui |
| **Do tempo:** desde 1900; digitalização recente | o recente e o digitalizado pesam mais | princípio 3 (Z) |
| **Do quadro de coordenadas:** X, Y, Z, W e o processo como eixo (P3) | a prática aparece decomposta em insumo e processo | aqui |
| **Da tradução:** da compreensão local para a tradução curta | o que não se traduz some ou vira Falta | W antes da tradução na ficha |
| **Da lei como definição:** os critérios de prática cultural vêm da lei (D-022) | o que é "cultural" é definido por norma do Estado | aqui |
| **Da contagem:** linhagem independente pelo que a fonte diz da sua origem (`deriva_de` e `linhagem`, com a obra que não está no acervo) e pelo texto igual; nenhum peso por tipo de fonte (D-039) | a igualdade entre fontes é uma posição, não neutralidade; a origem que a fonte não diz e o texto não mostra conta como independente, e a dúvida fica marcada sem juntar as fontes | aqui; a marca na Fonte |
| **Da máquina:** leitura por modelos treinados em textos dominantes | erros de leitura fiel que nenhum validador pega | segunda leitura e amostra |
| **Do curador e do caminho:** a cajuína como piloto, a partir do caju; os orçamentos | o que se olhou primeiro molda as categorias | alcance nos logs (D-030) |
| **De valor:** nativos primeiro (princípio 6); não julgar (D-019) | escolhas explícitas de valor | princípios 3 e 6 |
| **Do que é uma CLB:** "uma bebida e tudo o que a faz existir" | um compromisso sobre o que existe, que recorta o mundo | §1 |
| **Da identidade:** cada CLB com um código fixo e identificada pelo termo (D-039) | trata como a mesma coisa, em todo tempo, o que se transmite e se recria | §2.2, fundamento 8 |

---

## 3. Legado: o que existe e o que a análise aprendeu

**Regra [VIGENTE] (D-024):** do legado, só entra no acervo o que for verificável e condizente com as regras novas. O resto **não se apaga**: fica como está, no Drive e em `legado/`, só leitura, o que concilia com o princípio 10 (quarentena não descarta). O site não é aproveitado. O processamento é o Passo 3 (§7). [PROPOSTA] Tratar o legado como mais um ambiente do Registro (§5.2), para que o que ele traz passe pelas mesmas conferências de qualquer fonte; a D-024 decide a regra de entrada e não fala em ambiente.

### 3.1 Onde está

- Google Drive, `Meu Drive/Bebidas nativas brasileiras/`, com as pastas `00_Inbox_Multicanal`, `01_Diretrizes_do_Sistema`, `02_Acervo_e_Conhecimento` e `03_Campo_de_Acao`.
- Fora dessa pasta, na raiz do Meu Drive:
  - o site `Culturas Líquidas Brasileiras.gsite`, que não é aproveitado (D-024);
  - o Apps Script `Projeto sem título.gscript` (10/10, 22:00, provável backend);
  - `grafo_dados_v4.json` e `grafo_dados_v5.json`;
  - `Lote_02_15_Bebidas_Autorizadas_Quarentena.md`.
- Também na raiz, possível acervo de pesquisa anterior [ABERTO]: `alem dos bares.estudo.bebidasalcoolicas.pdf`, `Bebidas Históricas do Brasil – Pesquisa`, `Bebidas Pré-coloniais Sul-Americanas – Artigos`, `Bebidas Brasileiras` e `Roteiro de curta metragem sobre bebidas`.
- Cópia exportada em 16/10 na pasta `legado/` deste projeto, fora do Git e só leitura (§3.5).

### 3.2 Inventário (12/10/2026)

| Item | Quantidade | Observação |
|---|---|---|
| Verbetes (`Wiki_Glossario`) | 45 | um por CLB situada (ex.: Cauim de Mandioca; Cauim de Caju Tremembé) |
| Feed Mestre | 3 versões | `Feed_Mestre`, `Feed_Mestre_Rastreabilidade_Completa_69` e um ".csv" que é Doc; declara 69 bebidas; traz links de rastreamento |
| Extratos de mineração | 5 | Piloto e Lotes 1, 2, 3 e 5 (não há Lote 4) |
| Quarentena | 3 inventários + 2 lotes autorizados | Lotes 01 e 03 na pasta; Lote 02 na raiz |
| Agentes | 5 pastas de habilidades | curador, rastreador, arquivista do grafo 4D, intervenção territorial e auditoria (esta com 3 versões de SKILL e 2 checklists) |
| Grafo | 6 versões de dados + 5 visualizadores | v1, v2, v6 e v7 na pasta; v4 e v5 na raiz; não há v3 |
| Campo de ação | 5 documentos | Dossiê IPHAN do Aluá, Nota técnica sanitária, Plano de aula, Roteiro de oficina, Cartilha de biossegurança |
| Entrada e usuários | 1 formulário + 2 planilhas | respostas do formulário; controle de usuários e tiers |
| Diretrizes e registros | 7 diretrizes + 10 consolidações | Plano Mestre, Protocolo de Rotina, Ciclo Semanal e Lotes 15, Sites e Formulário, Backend, Template de Verbete e Manual de Reconstituição |

### 3.3 O que vale aproveitar

- **Os conceitos** (§2 e §4). São o ativo principal.
- **O conteúdo com links de rastreamento** (verbetes, Feed, extratos, inventários). Vai ao Passo 3 como legado a verificar: passa ao acervo só o que se verifica e condiz com as regras novas; o resto fica onde está, sem apagar (D-024).
- **Os termos do legado**, como candidatos: servem de busca até ganharem abonação (o trecho de fonte que atesta o uso do termo) [PROPOSTA].
- **A régua de 4 filtros** (P14), a recuperar no Passo 3, para triar contribuições de pessoas.
- **O formulário de 8 perguntas** mapeadas aos eixos X, Y, Z e W (P53).
- **Os papéis dos agentes**, como referência; os agentes atuais ficam em `.claude/` (D-029).
- **As varreduras pensadas** (P74, P75). Viram o primeiro Registro de Ambientes.

### 3.4 O que melhorar (análise de 12/10, revisada em 13/10)

A análise viu a estrutura, as datas e o índice da conversa, sem ler o conteúdo dos Docs. As rajadas de criação de arquivos (15 verbetes em 2 minutos; o extrato de mineração criado depois dos verbetes) mostram que a escrita foi feita em lote; os documentos trazem links de rastreamento (Vicente, 13/10). O que faltou foi registrar o percurso entre a busca e o texto. Se os links abrem e sustentam o que o texto afirma é o que o Passo 3 verifica.

1. **Meio errado.** 103 dos 108 arquivos são Google Docs: os ".md", ".json", ".html", ".py" e ".csv" eram Docs com a extensão no nome, e não podiam ser lidos como dados por um programa nem executados. É a causa provável de o HTML mostrar o código (P51) e de o grafo não funcionar (P60; hipótese: o Docs troca aspas retas por curvas e quebra o JSON). → Arquivos reais no repositório (§5.1).
2. **Percurso a verificar.** Só o Passo 3 mostra se o percurso entre a busca e o texto ficou registrado. → Trilha obrigatória (princípio 1).
3. **Plano parado.** O Plano Mestre parou em 10/10 às 18:05, o Manual de Reconstituição às 17:54 e o Template de Verbete às 14:44. As decisões da P46 à P97 ficaram fora do plano, e a Regra de Ouro apontava para um plano defasado. → Este documento e o Registro de Decisões, com versão (§9).
4. **Versões concorrentes.** 3 SKILLs do auditor, 3 Feeds, grafo de v1 a v7, 5 visualizadores com sufixos "(1)", "(2)", "(3)". → Uma fonte de verdade por artefato; o histórico fica no Git, não em cópias.
5. **Componentes fora da pasta.** O site, o Apps Script, o grafo v4/v5 e o Lote 02 estão na raiz. → Tudo no repositório do projeto (D-021).
6. **Rotinas que não rodavam sozinhas.** Nada novo surgiu depois de 11/10 às 16:08. O "Relógio" (P15) não existia como mecanismo, e a cadência mudou três vezes (P84, P94, P95). → Agendamento real (§5.5) e dois parâmetros separados, lote de máquina e cota humana (§4.2); a cota humana serve a conflitos, a Faltas jurídicas a liberar e à auditoria da ferramenta (D-037), e os tamanhos são valores provisórios do registro (D-038).
7. **Auditor igual ao produtor.** A auditoria era feita pelo mesmo modelo que produzia. → Checagens mecânicas por script, verificador com harness diferente e amostra sorteada que audita a ferramenta, lida pelo auditor depois dos scripts (D-026, D-037, D-038).
8. **Contagens divergentes.** 45 verbetes contra 69 bebidas no Feed. → Reconciliar no Passo 3.
9. **Status como pasta.** `A_Processar` guardava o destino vivo do formulário e lotes já consumidos; `Processados` guardava entradas brutas. → Status como campo (§6).
10. **Privacidade.** Se a pasta raiz foi aberta para "Qualquer pessoa com o link" (P55), `Controle_Usuarios_e_Tiers` e `Respostas_Coleta_Cidada_Tier1` ficaram expostas. → Tarefa do Passo 0 (§7). Se o compartilhamento da pasta foi de fato revisto **não foi conferido** nesta execução; essas planilhas não vieram para `legado/` (§3.5).
11. **4D como imagem.** Tentou-se ver quatro dimensões de uma vez. X e Y independentes (P28) pedem uma matriz. → O grafo é 4D nos dados; a interface mostra projeções coordenadas (§5.7).
12. **Campo de ação automático.** Cinco documentos foram gerados em 2 minutos (10/10, 18:41–18:42) sobre uma base ainda não verificada. → Sob demanda e a partir de fichas verificadas; os 5 atuais viram rascunhos.
13. **Tiers que não controlavam acesso.** A janela de cadastro do Sites não restringia nada, e "tier mais caro" sugeria cobrança. → Grupos de interesse (princípio 14); acesso restrito só onde for necessário (§5.9).

### 3.5 Acesso ao conteúdo do legado [RESOLVIDO 16/10]

- O Google Drive para desktop guarda só atalhos dos Docs, e o conteúdo não podia ser lido pelo disco. Em 16/10, o conteúdo foi exportado: o Drive converteu os Docs em .docx, e os arquivos estão em `legado/`, fora do Git (D-021). As planilhas com dados pessoais não vieram e ficam no Drive.
- A conversão para texto é feita por script no Passo 3. Antes dele, nenhum agente lê nem descreve o conteúdo de `legado/`.
- O legado é somente leitura: é fonte, não rascunho.

---

## 4. Memória conceitual: cada pedido, seu contexto e seu status

Cada linha guarda o conceito nas palavras de Vicente (ou em síntese fiel), o lugar de onde veio na conversa e o status em 13/10/2026, atualizado em 16/10 para os pedidos afetados pelas decisões de 15 e 16/10 (P14, P26, P48, P73, P84, P94–P95). O índice completo, verbatim, está no Anexo A; a mensagem de 13/10, verbatim, no Anexo B.

### 4.1 Origem e modo de trabalhar

| Ref | Conceito | Status e destino |
|---|---|---|
| P1 | Condensar tudo sobre bebidas brasileiras (notícias, jornais, revistas, redes sociais) "como se fosse uma espécie de RSS"; o Drive como lugar dos arquivos | [REFORMULADO 13/10] o RSS alimenta o wiki; a casa passa a ser esta pasta (§5) |
| P2 | Plano editável, executado só quando estiver decidido que está pronto | [VIGENTE] |
| P25 | "Falta algo mais de sistematização que de critérios": arquitetura funcional, esquemas de dados, engrenagens, roteiro | [VIGENTE] §5, §6 e §7 |
| P35–P37 | Comandos únicos por etapa; skill de análise de consolidação ao fim de cada etapa; forjar agentes e skills primeiro, como pastas de habilidades (SKILL.md, references/, assets/, scripts/), "e não precisa economizar em tokens" | [VIGENTE] Passo 1. A escassez de 13/10 (cerca de 2% dos tokens semanais; token é a unidade em que se mede o texto lido e escrito por um modelo de IA, e por ela se conta o consumo) é restrição da sessão de fundação; o orçamento do sistema já não está em aberto: há um teto por frente (§11; D-023, D-036, D-040, D-050) |
| P38 | Regra de Ouro: os agentes só põem o sistema de pé conforme o plano; diante de dificuldade recorrem ao plano e param se não a superam | [VIGENTE] §0 |
| P42 | Agentes e habilidades dentro da pasta; o contexto não pode se perder; retomada completa mesmo por outra IA | [VIGENTE] princípio 11 |
| P79 | "Você tem o costume de simplificar para conseguir execução, mas esse não pode ser o caso aqui" | [VIGENTE] acordo de trabalho 3 |
| P96 | Execução real: "NÃO É UMA SIMULAÇÃO" | [VIGENTE] acordo de trabalho 2 |

### 4.2 Busca, ambientes e mineração

| Ref | Conceito | Status e destino |
|---|---|---|
| P3 | Palavras de referência não genéricas: devem carregar o que é descrito, para não buscar só o que já se conhece | [VIGENTE] princípio 8; base dos booleanos (princípio 2) |
| P4 | Matriz de Descoberta: cruzamento de descritores | [VIGENTE]; [PROPOSTA] usá-la para gerar buscas, nunca respostas |
| P5 | Processos rigorosamente conhecidos, sem excluir os ainda não conhecidos | [VIGENTE] princípio 5 |
| P73 | De quanto em quanto tempo o sistema atualiza e o que alimenta o RSS | [REFORMULADO 13/10] rotinas diárias para as entradas e alimentação semanal por ambiente até exaurir (D-012). [REFORMULADO 16/10] o "RSS criado por nós" dá lugar ao modelo monitoramento × escavação [PROPOSTA] (§1, §5). O tamanho do lote: ver P94–P95 |
| P74 | Varrer drives abertos; dados de territórios concedidos; documentação obrigatória e estudos que legitimam a cessão de terras como fonte | [VIGENTE] ambientes do tipo "documento oficial" (Anexo C) |
| P75 | Revistas, sites, jornais, hemerotecas, blogs de não ficção, substacks, "tudo o que a internet pode disponibilizar" | [VIGENTE] Registro de Ambientes |
| P84 | Vicente decide o ritmo e o que entra; o mapeamento prévio pode demorar, "mas não pode acabar até ser exaurido e gravado na pasta de forma organizada" | [VIGENTE] o ritmo e o que entra são de Vicente, que tem de 1 a 3 h por semana de curadoria; os "15" nunca são teto de coleta (D-016). [VIGENTE, D-037 e D-038] a cota humana não revisa a base: serve a conflitos, a Faltas jurídicas a liberar e à auditoria da ferramenta. A fila é a dos cartões de conflito e de Falta jurídica a liberar que esperam uma ação de Vicente; ela passa de uma semana de curadoria quando há mais de 15 desses cartões à espera (leitura A-03). A amostra sorteada fica fora da cota: o auditor a lê, depois dos scripts, com 15 itens por amostra e semente registrada (o número que permite refazer o mesmo sorteio), até o K-005 calibrar (A-04). O que sustenta aviso, saúde ou política passa todo pelo auditor, fora da amostra (§5.5, §11) |
| P88 | Mapeamento persistente e cumulativo, em arquivo próprio | [VIGENTE] Registro de Ambientes |
| P89 | Marcar com tags o que já foi visto, para que, ao olhar o mesmo local e tempo, se pegue o que não foi visto; "um arquivo de todos os critérios menos tempo"; Matriz de Pegadas e Vácuos | [VIGENTE] pegadas e vácuos por ambiente (§6) |
| P94–P95 | Dados brutos são "tudo de um determinado período de acordo com as buscas"; tratamento de 15 em 15, de hora em hora; mineração semanal com o máximo de dados; depois, "serão 15" | [REFORMULADO 13/10] rotinas diárias + alimentação semanal por ambiente até exaurir. Mantida a distinção entre mineração (trazer o máximo de dados brutos) e tratamento (processar em lotes). [VIGENTE] os "15" nunca são teto de coleta (D-016). [VIGENTE, D-038] lote de máquina separado da cota humana (P84), com o número no registro `esquemas/valores-provisorios.json` (valor `lote_maquina`), provisório e tirado do custo medido; as rotinas sem IA rodam todo dia e só gravam quando há novidade (D-048) |

### 4.3 Insumos, cultura e crítica

| Ref | Conceito | Status e destino |
|---|---|---|
| P6 | Nativos prioritários; jamais descartar o não nativo que se tornou de uso comum e se integrou à cultura popular | [VIGENTE] princípio 6 |
| P18 | Críticas acadêmicas atuais: tríade harmônica, fantomas acadêmicos, cientifização extrativista, gourmetização, higienismo | [VIGENTE] como lente de leitura, sujeita à verificação pedida na P20 |
| P19 | Problemas vistos no século XX: higienismo e racismo científico; esnobismo × folclore; desenvolvimentismo; repressão sanitária | [VIGENTE] como lente de leitura, sujeita à verificação pedida na P20 |
| P20 | "Estes pontos são fatos verificáveis? [...] as análises são assim muito discursivas": exigência de evidência não discursiva | [VIGENTE]. As evidências citadas na resposta (manicômios, Josué de Castro, IAA, Lei 5.823/72, Slave Trade Database) passam pela mesma verificação de qualquer fonte |
| 13/10 | Tecnologia comunitária: compreensão holística; ciências e legislações sem invasão institucional, salvo quando a CLB prejudica quem a realiza; aviso em vez de apagamento | [VIGENTE] princípio 12; o papel da cartilha está [PENDENTE] |

### 4.4 Tempo

| Ref | Conceito | Status e destino |
|---|---|---|
| P9 | Glossário vivo com temporalidade desde 1900; dupla marcação temporal | [VIGENTE] eixo Z |
| P31 | Incluir mais períodos e acolher dados de outros períodos: eixo Z elástico, macro-eras dinâmicas | [VIGENTE] |

### 4.5 Grafo e visualização

| Ref | Conceito | Status e destino |
|---|---|---|
| P7 | Grafo de conexões a partir das descobertas, para despertar interação em quem usa | [VIGENTE] |
| P8 | Conexões "apenas de nomes (palavras e seus contextos)": grafo léxico-contextual | [VIGENTE] rede de nomes (§5.7) |
| P10 | "Como se estivesse olhando um gráfico x y z" | [REFORMULADO] por P27 e P28 |
| P11 | O glossário como wiki; o clique leva ao grafo; circuito wiki ↔ grafo | [VIGENTE] Passo 7 |
| P27 | Eixo W: epistemologias temporais em vez de só a contemporânea (contra o presentismo); grafo 4D | [VIGENTE] |
| P28 | "X e Y não são espaços semânticos. São coordenadas independentes, onde a divisão foi partida logicamente": X material, Y operacional | [VIGENTE] |
| P29 | Lógica paraconsistente de Newton da Costa nos grafos: quase-verdade, arestas de tensão | [VIGENTE] princípio 3 |
| P43, P60, P83 | Visualizador 4D; "o grafo não funciona"; não se veem interconexões | problema a resolver no Passo 7 |
| P61, P66 | HTML colado não se atualiza sozinho; dados dentro do HTML são erro conceitual | [VIGENTE] como requisito: a visualização lê dados vivos, nunca embutidos |

### 4.6 Terminologia

| Ref | Conceito | Status e destino |
|---|---|---|
| P23 | Como o glossário é compreendido na ciência terminológica: Wüster × socioterminologia (Cabré, Faulstich); glossário diacrônico | [VIGENTE] princípio 2 |
| P24 | "Não se pode considerar a lógica como algo de cima para baixo" | [VIGENTE] princípio 7 |
| 13/10 | "Ciência terminológica para termos e booleanos" | [VIGENTE] princípio 2 |

### 4.7 Entrada, lacunas e contribuição

| Ref | Conceito | Status e destino |
|---|---|---|
| P12 | Como alimentar: duas portas de entrada e um pipeline de 4 etapas | [REFORMULADO] caixa de entrada multicanal (§5.4) |
| P13 | Quando os critérios não se preenchem: governança de lacunas e "Sala de Fragmentos e Pistas" | [VIGENTE] estado paracompleto (princípio 3) e selo de fragmento |
| P14 | Contribuição de qualquer pessoa: quarentena e régua de 4 filtros | [VIGENTE] a régua tria só as contribuições de pessoas e não define o que é prática cultural, cujos critérios vêm da lei (D-022). Na fase 1 não há contribuições externas (decisão de 16/10; D-026). A régua é recuperada do legado no Passo 3 |
| P22 | "O rigor é fundamental, mas nos vestígios não precisa ter rigor? talvez não?": rigor com o poder, hospitalidade com o vestígio | [VIGENTE] princípio 4 |
| P26 | E-mail e WhatsApp como alternativa a entrar no Drive; funil convergindo para uma caixa | e-mail [VIGENTE] como canal, aberto no Passo 4, depois das precondições (guias e consentimento); na fase 1 não há contribuições externas (D-026). WhatsApp [ADIADO] (P48) |
| P47 | As pessoas também são fonte de dados e fragmentos quando respondem perguntas objetivas | [VIGENTE] |
| P48 | Sem WhatsApp nem áudios por ora; ficam para uma expansão | [ADIADO]. A entrevista feita pelo projeto também é áudio: reabrir a P48 para ela é decisão de Vicente e fica como pergunta (§10). Até lá, entrevista própria e observação de campo ficam fechadas, e o depoimento já gravado em acervo entra por link com marca de tempo, sem republicar o áudio [PROPOSTA]. O protocolo (consentimento registrado, cessão de direitos, áudio fora do Git) e as normas a conferir ficam no §5.4 e no Anexo C |
| P53 | Formulário com perguntas de resposta curta, texto de no máximo 500 caracteres e links: insumos, técnicas (modo de fazer), temporalidade (desde quando) e quem ensinou como eixo epistemológico | [VIGENTE] canal "formulário" (§5.4) |
| P57 | O que entra pelo site entra na ferramenta | [VIGENTE] caixa de entrada única |
| 13/10 | Local aberto para determinados tiers enviarem documentação, sem sistema complexo, mas fidedigno e seguro | [VIGENTE] §5.4 |

### 4.8 Rotinas e governança do fluxo

| Ref | Conceito | Status e destino |
|---|---|---|
| P15 | Auto-atualização: o "Relógio" (rotina agendada) e o "Manual de Operação" (skill) | [VIGENTE] como conceito; precisa de agendamento real (§5.5) |
| P79 | Uma etapa a cada hora até concluir; depois, uma vez por semana | [REFORMULADO 13/10] rotinas diárias + alimentação semanal |
| P85–P86 | Valências equilibradas para um funil qualificado; não ir de valência zero a máxima zerando os outros critérios | [VIGENTE] princípio 10 |
| P87 | Os agentes podem processar a quarentena sem autorização quando o item preenche os critérios; selo `PENDENTE_JULGAMENTO` | [VIGENTE] princípio 10 |
| P90–P92 | Fontes reais e verificáveis; verificação universal; vale também para o auditor e para a busca | [VIGENTE] princípio 9 |
| P93 | O auditor verifica se o encontrado está no lugar certo, se o processado tem o que promete e se o que sobrou no funil é para estar sem processar | [VIGENTE] checagens mecânicas (Passos 2 e 5) |
| P97 | Rastrear a origem de cada informação; quando digital, o caminho; "se não o link, o caminho percorrido" | [VIGENTE] princípio 1 |

### 4.9 Agentes

| Ref | Conceito | Status e destino |
|---|---|---|
| P16 | Quatro agentes funcionais (Rastreador, Avaliador, Arquivista, Redator) com suas skills | ponto de partida do Passo 1 |
| P36 | Skill de análise de consolidação ao fim de cada etapa; forjar antes de executar | [VIGENTE] A consolidação ganha forma na habilidade registrar-melhoria (K-103), que leva o que cada etapa aprendeu à trilha de melhorias, e no agente de melhorias do K-006 (D-036) |
| P62 | "O auditor deixa passar muito": falha mecânica × funcional; planilha não é acervo; os .md são o coração | [VIGENTE] como diagnóstico |

### 4.10 Acesso e públicos

| Ref | Conceito | Status e destino |
|---|---|---|
| P44–P45 | Um link central; cadastro prévio; cada pessoa vê o que é do seu tier | [REFORMULADO 13/10] tiers como grupos de interesse (§5.9) |
| P46 | A ferramenta pode ser usada por qualquer pessoa | [VIGENTE] |
| P47–P48 | Tier 1: aprende como foi pensado e recebe um link para contribuir; Tier 2: ok; Tier 3: ok, e também pode gerar cartilhas; Tier 4, "por ser o tier mais caro": acesso a todos os outros e ao que foi pensado para ele; tiers cumulativos | [REFORMULADO 13/10]: o tier é um grupo de interesse que organiza o que se mostra primeiro, não monetização. Se continuam cumulativos, se há cadastro prévio (P45) e o sentido de "tier mais caro" estão [ABERTO] |

### 4.11 Plataforma (histórico)

| Ref | Conceito | Status e destino |
|---|---|---|
| P49–P59 | O HTML no Drive mostra o código; baixar desintegra; Google Sites com tudo integrado na pasta e manutenção online; formulário e planilha no site; permissões da pasta | histórico. Requisito [VIGENTE]: manutenção simples e online, sem desintegrar |
| P64–P72 | Interação real com tiers e formulário; todos os verbetes, não só 15 (P65); dados fora do HTML; "existe um google wiki?"; não rebaixar a complexidade; dados que não atualizavam | histórico. Requisito [VIGENTE]: a complexidade conceitual fica, a infraestrutura fica simples (princípio 16) |

### 4.12 Campo de ação

| Ref | Conceito | Status e destino |
|---|---|---|
| P17 | Campo de ação político, técnico, metodológico, de organização de aulas: Salvaguarda/Incidência, Pedagogia, Tecnologia Vernacular | [REFORMULADO 13/10] |
| P30 | Dois braços: Memória e Ação | [VIGENTE] |
| P56 | Módulo 4: Dossiê IPHAN, Nota Sanitária, Plano de Aula, Roteiro de Oficina, Cartilha | [REFORMULADO 13/10] sob demanda; os 5 existentes são rascunhos |
| 13/10 | Campos de ação "podem ser melhores e mais realistas"; salvaguarda e política dentro das leis brasileiras; educação no wiki de cada CLB; pedagogia como ferramenta de planejar aulas por CLB ou por conjunto de CLB; tecnologia comunitária com aviso; artefatos do campo de ação sob demanda | [VIGENTE] Passos 6 e 9; o papel da cartilha está [PENDENTE] |

### 4.13 Viabilidade

| Ref | Conceito | Status e destino |
|---|---|---|
| P32 | Consistência do plano e prazo de 4–5 semanas | superado; cada passo tem seu critério de pronto (§7) |
| P33–P34 | Consumo e custo de tokens do Gemini | histórico; o orçamento do novo sistema é o teto por frente do §11 (D-023, D-036, D-040, D-050) |

### 4.14 Execução (histórico)

| Ref | Conceito | Status e destino |
|---|---|---|
| P21, P39–P41, P63, P76–P78, P80–P82, P95 | Integração ao plano; execução dos Módulos 1 a 3; "voltar ao planejado"; protocolos que ficavam vazios ("O agente auditor não funciona mais?"); lotes 1 a 3; auditoria completa | histórico; as lições estão em §3.4 |

---

## 5. Arquitetura proposta [PROPOSTA]

Mantém a complexidade conceitual e simplifica a infraestrutura: nenhum servidor próprio. A casa é o repositório (§5.1); o que é repetitivo roda como código, sem IA; o tratamento com IA roda por rotina já na fase 1, depois do teste e da aprovação da habilidade; o wiki é gerado a partir dos arquivos. O Google só entra se for necessário para os canais de pessoas (D-021; decisão no Passo 4). **O que o piloto já criou [VIGENTE]:** as rotinas e o GitHub Actions entraram no piloto, procurando CLB em geral e não só a do piloto (D-031, D-032): a rotina diária sem IA (`.github/workflows/rotinas.yml`), a junção pelo portão da camada 1 e da camada 2 (`scripts/portao.py`, `scripts/portao_camada2.py`, `.github/workflows/rotina-ia-juncao.yml`) e a rotina com IA (§5.5). O wiki e o kit (o kit de fonte primária para educadores, §5.9) existem só na máquina, sem publicar, até o Passo 6 (D-032). O repositório já é público (D-021): o que está no Git conta como publicação e segue o padrão da Falta F-0003, já liberada com condições (§5.4).

```
AMBIENTES (Registro + novos)                   PESSOAS (fase 2)
  │ Consultas: monitoramento · escavação          │ formulário · e-mail · envio de documentos
  ▼                                               ▼
        CAIXA DE ENTRADA ÚNICA, entrada/ (cada Entrada com ID, canal, data, origem)
                     │ código, sem IA: deduplica, arquiva cópia, checa link
                     ▼
        TRIAGEM por valências + triagem jurídica leve ──► QUARENTENA (não descarta; PENDENTE_JULGAMENTO)
                     │
                     ▼
        EXTRAÇÃO com trecho literal + localizador ──► PROPOSIÇÕES E EVIDÊNCIAS
                     │ portão por camada: validador por script + segunda leitura (auditor); a amostra sorteada audita a ferramenta
                     ▼
        ACERVO, acervo/: termos · fichas CLB · Lugares · grafo 4D anotado (μ, λ)
           │                     │ site gerado (Passo 6)
           │                     ▼
           │   WIKI PÚBLICO: glossário clicável · fichas com prova · ilustração técnica
           │                 matriz X×Y (vácuos) · linha do tempo Z · filtros W
           │                 páginas por lugar · rede de nomes · entradas por tier · RSS de saída
           │
           └──► CAMPO DE AÇÃO, sob demanda: ferramentas por tier ·
                salvaguarda e política · pedagogia · tecnologia comunitária

Laço vivo: termos e variantes novos ──► booleanos novos ──► Consultas novas nos ambientes
```

### 5.1 Casa do projeto e custódia

- **Repositório [VIGENTE]** (D-021): `Indalt/cultura-liquida`, no GitHub, na conta Indalt, que é conta pessoal de Vicente (não há empresa por trás), sincronizado com esta pasta e com commits de Vicente. Arquivos reais (`.md` com cabeçalho YAML, `.csv` ou `.jsonl`, `.yml`); o histórico do Git mostra cada mudança, quando e por quem: é a transparência no tempo.
- **Público [VIGENTE]:** o que entra no Git é publicação aberta, e isso inclui o que está em quarentena, com o seu selo. O legado e os dados pessoais de terceiros ficam fora. Fechar o repositório e abri-lo só para quem Vicente quiser é decisão futura, depois de tudo ajeitado.
- **Regra:** dados pessoais (cadastros, respostas de formulário, contatos, identidade e consentimento de quem envia, a tabela que liga os códigos às pessoas) nunca entram no Git, porque o Git não apaga de verdade o que já registrou (LGPD, a Lei Geral de Proteção de Dados). Também ficam fora o texto integral de terceiros (§2, princípio 1) e o conteúdo que uma comunidade pediu para restringir. Antes de cada commit roda `scripts/procurar_dado_pessoal.py`.
- **Saída de reserva [VIGENTE]** (D-033): o GitHub fica como repositório. Se ele impedir abrigar a ferramenta com o potencial pretendido (rotinas, buscas, tratamento com IA), usa-se outra solução em nuvem para isso, com o GitHub seguindo como repositório. As candidatas levantadas em 17/10/2026 estão no Anexo C (fatos de 17/10).
- **Proteção do `main` [VIGENTE]** (D-021; como está desde 05/11/2026, conferida no GitHub em 24/12): não exige *pull request* nem aprovação; o envio forçado e a exclusão do ramo ficam bloqueados, e o dono grava direto. Ela volta a exigir *pull request* quando houver outra pessoa com escrita (insumo 113; K-008); no plano gratuito, essa exigência só existe em repositório público (oficial, documentação do GitHub, conferida em 15/10; Anexo C). As rotinas nunca gravam direto no `main`: gravam numa ramificação (a única e permanente das rotinas sem IA; uma `claude/...` por proposta da rotina com IA), e a ferramenta junta pelo token próprio das rotinas, só quando o portão passa; a rotina nunca junta a própria proposta (padrão A-10, D-038). Isso é regra das rotinas, não barreira do GitHub: se um envio da rotina com IA chegar ao `main` sem passar pelo portão, o `.github/workflows/rotina-ia-vigia.yml` avisa.
- **O portão por camada [VIGENTE]** (padrão A-10, D-038; D-048): juntar é portão da ferramenta, não revisão da base. Camada 1 (rotinas sem IA): o validador e as checagens por script, com o log (`scripts/portao.py`). Camada 2 (rotina com IA): o validador e a segunda leitura, rodados a partir do `main`, nunca da cópia da proposta (`scripts/portao_camada2.py`). O que falha não entra e vira correção da ferramenta, nunca correção de conteúdo por Vicente. A amostra sorteada audita a ferramenta, fora do portão e fora da cota de Vicente (D-037, D-038); os agentes gravam logs (D-026).
- **O material do piloto:** é de Vicente; o que não pode ir ao Git (texto integral de terceiros, a pasta de conhecimento tradicional, a pasta temporária) fica na máquina dele, fora do repositório, e o mapa de custódia abaixo diz o que vive onde.
- O ritual de sincronização (`git pull` no começo, commit e `git push` no fim) e o teste de reconstituição do Passo 2 estão no princípio 11.

**Mapa de custódia [PROPOSTA]** (custódia é quem guarda cada coisa, e onde):

| O quê | Onde vive | No Git? |
|---|---|---|
| Fundação, trilhas, logs, esquemas, scripts, agentes e habilidades | esta pasta e o repositório | sim |
| Entradas brutas (`entrada/`) e acervo (`acervo/`): termos, fichas, Proposições, Evidências (trecho, contexto curto, localizador, hash e data), Lugares, Registro de Ambientes, fichas de acesso (a ficha que diz como se busca em cada ambiente e com que regras, §5.2), Consultas e arquivos de estado | esta pasta e o repositório | sim |
| Pessoas: só o código opaco (ex.: P-0042) e o papel | esta pasta e o repositório | sim |
| Tabela código → nome, consentimentos, contatos, respostas de formulário, conteúdo restrito por comunidade | lugar com acesso controlado, que Vicente define antes do Passo 4 (o Google só se for necessário); a pessoa citada numa fonte fica por código no Git | não |
| Texto integral e cópias de páginas de terceiros | a própria fonte e, quando já existe, a captura no Wayback (D-043, D-048) | não |
| Legado | Drive e `legado/`, só leitura (D-024) | não |
| Chaves de acesso a serviços (ex.: OpenAlex, Internet Archive) | fora da pasta versionada; onde, a decidir | não |

### 5.2 Registro de Ambientes e ficha de acesso

- **Ambiente** é o lugar onde se busca (§1): um acervo, uma hemeroteca, um periódico, um repositório de teses, um site, um conjunto de documentos oficiais. O sentido de "local (ambiente)" se lê pelo uso que o piloto fez: cada lugar de busca com a sua via de acesso e as suas regras, registrado em `ambientes/AM-*.json` (69 hoje; Anexo E); a pergunta sobre o sentido, que estava em aberto, vira insumo para reavaliar o plano se um caso real pedir outra unidade (D-034).
- [VIGENTE] O mapeamento é persistente e cumulativo, em arquivo próprio (P88), com pegadas e vácuos (P89).
- [VIGENTE desde o piloto] Um arquivo por ambiente, com dois eixos de estado, como no §6, calculados a cada leitura pelo que a ferramenta faz nele (`scripts/estado_ambientes.py`): escavação (proposto → mapeando → minerando → exaurido, sempre por Recorte, a unidade do trabalho de busca, definida abaixo) e monitoramento, que nunca se exaure. Um ambiente descoberto durante o trabalho entra como "proposto". "Exaurido" vale por ambiente × Consulta × período; uma variante nova reabre o ambiente, mas o gatilho só marca "a reabrir", e a reabertura entra na fila por prioridade (§5.5).
- [PROPOSTA] **Matriz de Pegadas e Vácuos** (P89): gerada do registro de execuções, com todos os critérios menos o tempo, para que, ao voltar ao mesmo local e período, se pegue o que ainda não foi visto. Esses são **vácuos de busca**; não se confundem com os **vácuos de conhecimento** da matriz X×Y (§5.7).
- **Legado:** a regra de entrada é [VIGENTE] (D-024); tratá-lo como um ambiente do Registro (Passo 3) é [PROPOSTA], e por isso o Passo 3 não bloqueia o Passo 4, a exceção à ordem dos passos (§7).
- **Ficha de acesso** [PROPOSTA]: cada ambiente ganha uma ficha testada e datada, conferida em cada lugar de execução (navegador, script local, GitHub, rotina do Claude). Ela registra a via permitida, a sintaxe de busca, o texto disponível (OCR, PDF ou nenhum), o padrão de link permanente, os termos de uso, o robots.txt (o arquivo em que cada site diz o que robôs podem ler), os limites de uso, o acesso (aberto, assinado ou físico) e a licença. Nenhuma rotina usa senha institucional de ninguém.
- **Proteção contra robôs nunca é contornada** [VIGENTE] (princípio 9; D-044, D-049). Em 15/10, 8 de 20 sites históricos recusaram o leitor automático (erro HTTP 403, "acesso negado"), e o SIAN pediu captcha (plano, item 13). O que é barrado vira escavação por pessoa, pedido de acesso à instituição ou a Falta "fonte inacessível".
- A tabela dos ambientes registrados, com via de acesso e o estado calculado de cada um, está no Anexo E, gerada de `ambientes/` (`scripts/gerar_anexo_e.py --de-ambientes`); o catálogo da pesquisa de 15/10, com sintaxe, termos e uso, fica na trilha (`trilhas/2026-10-15_pesquisa/`) e na v0.2, no histórico do Git; os textos conferidos, no Anexo C.

### 5.3 Consulta, Recorte e o modelo monitoramento × escavação

O "RSS criado por nós" da v0.1 dá lugar a este modelo (§1). [PROPOSTA] em todos os itens.

- **Consulta:** registrada, com tipo (termo, mista ou só descritores; §1). Um arquivo traduz cada Consulta para a sintaxe de cada ambiente.
- **Recorte:** a unidade do trabalho de busca, ambiente × Consulta × período × lugar de publicação × modo (termo, descritores ou **folheio**, a leitura página a página). Recortes nascem sob demanda, nunca como a grade inteira de combinações. Cada um tem um arquivo de estado (cursor, isto é, o marcador de onde a coleta parou; total informado; total visto; saturação; erros; próxima ação; reserva, com código opaco e prazo) e um teto de chamadas e de divisões da janela; ao estourar, salva o estado e registra a Falta "busca interrompida por teto". Campos no §6.
- **Monitoramento** (o que é novo; automático e barato): onde há feed, usa-se o feed; onde não há, uma Consulta repetida anota só o que ainda não foi visto e publica um feed com as novidades, gerado por script próprio em Python que respeita o robots.txt e espaça os pedidos. Não se usam servidores de RSS de terceiros (RSS-Bridge, RSSHub, changedetection.io, instâncias públicas). **Novidade é um ID ainda não visto, nunca uma data:** o RSS da BDTD só traz o ano, e a Embrapa reescreveu datas antigas em 10/10/2026 (plano, item 14).
- **Escavação** (para trás, a partir de 1900; assistida e cara): por API ou por OAI-PMH (o protocolo em que um programa pede ao acervo "o que mudou desde a data X") quando a fonte permite; por pessoa, em modo assistido que registra a busca manual, quando a fonte barra robôs (na fase 1, a pessoa é Vicente). Nas hemerotecas, sempre com link permanente por página.
- **Adaptadores por protocolo:** um adaptador (o código que conversa com um tipo de fonte) por protocolo, e não por fonte: VuFind (um sistema de catálogo usado por bibliotecas), OAI-PMH, API com cursor, dados abertos (CKAN, um sistema de portais de dados abertos) e modo assistido. O piloto construiu os que as suas fontes pediram (VuFind, OAI-PMH, API com cursor, Tainacan e o modo assistido; `ambientes/adaptadores.json`); como as rotinas procuram CLB em geral (D-032), nascem também os adaptadores que as fontes das rotinas pedirem, por protocolo, e um ambiente novo com protocolo conhecido entra com uma linha de configuração.
- **Regras de busca:**
  - a **resposta saturada**, que bate no limite da fonte, divide a janela e repete; só a passada completa e não saturada conta como pegada;
  - grafias antigas e erros de OCR geram **variantes por família** (ph/f, th/t, y/i, consoantes dobradas, acentos, trema, hífen), sem data de corte; só ficam se renderem ocorrências, cada uma guarda a regra, a norma e a data, e **nunca corrigem o texto da fonte** (normas e níveis no Anexo C);
  - país e idioma **anotam, nunca recortam**;
  - uma Entrada por item, mesmo quando várias Consultas o acham; as descobertas medem o rendimento de cada Consulta;
  - o relatório do funil traz números calculados e é **"inspirado em"** PRISMA, um guia de relato de revisões sistemáticas (secundária; Anexo C), sem alegar conformidade, porque a CLB não é uma revisão e não julga qualidade.
- **Fontes com regra própria** (conferidas em 15/10; níveis e URLs no Anexo C): o RSS de busca do Google Notícias e os feeds do Google Alertas saem, porque o robots.txt e os termos do Google vedam a leitura automática, e os Alertas chegam por e-mail à caixa do projeto; a Meta proíbe a coleta automática, e a do TikTok foi lida só nos termos dos EUA; o YouTube só pela API oficial; postagens e vídeos entram quando uma pessoa manda o link; o Google Acadêmico é só manual; o OpenAlex, com chave grátis, tem orçamento de US$ 1 por dia.
- **Fase 2:** bola de neve (o que cada fonte admitida cita, quem a cita e os assuntos que os catalogadores lhe deram, com o caminho registrado, P97); o piloto não mediu quanto ela rende, e o tamanho de cada rodada se fixa com os números da primeira vez que ela rodar, como valor provisório do registro (D-034, D-038); Wikidata (a base de dados aberta e colaborativa ligada à Wikipédia) como semente de termos candidatos, nunca de abonações; fichas de acesso das demais fontes.

### 5.4 Caixa de entrada e portas de admissão

**[VIGENTE] A fase 1 não recebe contribuições externas** (decisão de 16/10; D-026): trabalham só Vicente e os agentes. O que vem de outras pessoas é desenho para a fase 2 e só abre quando os deveres do degrau 2 (abaixo) existirem.

Canais diferentes, um só registro e um só fluxo:

| Canal | Quando | Como |
|---|---|---|
| Monitoramento e escavação | fase 1 | §5.3; gravam em `entrada/` |
| Link ou documento trazido por Vicente | fase 1 | registro com localizador, pelo mesmo fluxo |
| Formulário público | fase 2 | as 8 perguntas curtas, 500 caracteres e links (P53), mais consentimento, licença de quem contribui e escolha de atribuição (nome, pseudônimo, anônimo ou coletivo); limite de envios |
| E-mail dedicado | fase 1, a partir do Passo 4: só recebe os Alertas do Google (§5.3); fase 2: contribuições de pessoas | um script salva a mensagem e os anexos na caixa; onde fica a conta, Passo 4 |
| Envio de documentos e pasta de leitura por tier | fase 2 | em lugar com acesso controlado, decidido no Passo 4 (o Google só se for necessário; as opções do Drive conferidas estão no Anexo C) |
| WhatsApp e áudios | — | [ADIADO] (P48) |

Toda Entrada recebe ID, canal, data, origem, consentimento (quando há pessoa) e status, e quem contribuiu vê o que aconteceu com o que mandou (devolutiva). As contribuições de pessoas passam pela quarentena e pela régua de 4 filtros da P14, recuperada do legado no Passo 3; a régua tria contribuições e não define o que é prática cultural, cujos critérios vêm da lei (D-022).

**Portas por tipo de evidência [PROPOSTA]:**

| Tipo | Porta | Localizador | Cuidado |
|---|---|---|---|
| Escrito publicado, de arquivo ou oficial | aberta | página, URL | trecho conferido por script, depois por pessoa |
| Oralidade registrada por pesquisa (fala publicada em tese ou etnografia) | aberta | página | a fala de quem pratica fica separada da análise do pesquisador, que aparece como mediação |
| Depoimento gravado em acervo | aberta | `t=início,fim` em segundos (W3C Media Fragments) + transcrição | só quando a fonte é legitimamente pública; termos do acervo; o áudio nunca é republicado: entra o link com marca de tempo |
| Imagem ou foto | aberta | URL | só quando a fonte é legitimamente pública; sem licença, só o link |
| Objeto ou recipiente | aberta | catálogo do acervo | descrição; foto só com licença |
| Relato de contribuinte | fase 2 | ID da Entrada | quarentena + régua da P14 |
| Entrevista feita pelo projeto | fechada | — | é áudio: reabrir a P48 é decisão de Vicente, assim como o enquadramento (§8, §10) |
| Observação de campo | fechada | — | idem; em terra indígena, só com a FUNAI e a comunidade, e o projeto não faz esse trâmite sozinho |

- **Voz no trecho** [PROPOSTA]: cada Evidência registra quem fala (o autor, uma pessoa citada em fala direta, uma instituição, um anúncio). W se ancora na fala de quem pratica; a leitura do repórter, do médico ou do folclorista é a perspectiva da fonte; sem a fala de quem pratica, W fica como Falta. O desenho parte da D-018 (o que não foi captado é Falta), mas ancorar W na fala de quem pratica é proposta, não texto da decisão. Se uma etnografia que descreve a prática como comum basta é pergunta do §10.
- **Papéis de pessoa** [PROPOSTA], como etiquetas simples: contribuinte; detentor ou mestre; quem ensinou (a cadeia de transmissão, P53); quem fala no trecho; mediador (pesquisador ou entrevistador); comunidade (coletivo e sujeito de direitos); colaborador do projeto. Cada papel define o que se registra, o consentimento e a forma de atribuição; no Git ficam só o código opaco e o papel. Colaboradores começam em dois níveis, anônimo e identificado; "de confiança" e "guardião indicado pela comunidade" só existem quando houver pessoa ou comunidade concreta. A declaração de interesse (ex.: quem vende a bebida) é um campo registrado, sem julgar nem excluir (P18; D-019).
- **Cuidados** [PROPOSTA]: o pedido de retirada deixa o registro "havia uma fala retirada", sem o conteúdo; de crianças e adolescentes, nunca imagem, voz nem nome; do YouTube, guarda-se o ID público do vídeo, nunca o canal nem o @; se a fila passar de uma semana de trabalho de curadoria, nenhuma porta nova se abre. A fila é a dos cartões de conflito e de Falta jurídica a liberar que esperam uma ação de Vicente, e ela passa de uma semana quando há mais de 15 desses cartões à espera, até as horas medidas darem outro valor (leitura A-03, D-038; K-005).
- **Portão único** [VIGENTE] (D-037, D-038): nada entra em `acervo/` direto, nem pessoa, nem IA, nem script que produz conteúdo; a máquina grava em `entrada/`. Quem produz propõe (numa ramificação ou por *pull request*, o pedido de inclusão revisável no GitHub), e a junção é o portão da ferramenta, por camada (§5.1), sem revisão de rotina da base. Quem propõe não aprova; o papel de quem aprova é trocável, nunca ocupado por quem propôs, e toda decisão automática grava a versão da regra. O que sustenta aviso, saúde ou política passa todo pelo auditor, fora da amostra (princípio 4). O que as menções incidentais acham de CLB de outro termo vai a um único cartão de lista das CLB candidatas (`scripts/mencoes_incidentais.py`; D-039). As sugestões de pessoas (CLB novas, mais conhecimento) entram na fase 2 pelo quadro e pelos formulários, e a porta de contribuição se organiza pelo quadro (K-008). Na fase 2: quem não usa GitHub manda pelo formulário e um curador faz a proposta; reserva de trabalho com prazo; mutirão de escavação, que respeita os termos de cada fonte e não serve para contorná-los; divergência de leitura posta lado a lado, nunca julgamento da prática; crédito na ficha e no "como citar", do jeito que a pessoa escolheu.

**Degraus jurídicos, do uso individual ao coletivo [PROPOSTA]** (detalhe e níveis no Anexo C). O uso coletivo não tem o mesmo tratamento jurídico do individual: as exceções pensadas para o uso privado deixam de cobrir o caso, e surgem responsáveis.

| Degrau | O que ainda vale | O que começa |
|---|---|---|
| 1. Só Vicente pesquisa | cópia de pequenos trechos, em um só exemplar, para uso privado do copista e sem intuito de lucro (Lei 9.610, art. 46, II; oficial, https://www.planalto.gov.br/ccivil_03/leis/l9610.htm); a LGPD não se aplica a pessoa natural com fins exclusivamente particulares e não econômicos (art. 4º, I; oficial, https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm). Ressalva (Anexo C, L-13): um acervo público não cabe com folga no inciso I, e o art. 46, II não cobre o Git público, que tem muitas cópias e não é uso privado (Falta F-0003, abaixo) | trilha e Faltas, como sempre |
| 2. Outras pessoas enviam (fase 2) | — | licença de quem contribui, em texto curto e simples (arts. 49 e 50 da Lei 9.610, a conferir); o projeto vira **controlador**, quem decide sobre os dados (LGPD, art. 5º, VI): base legal, aviso de privacidade, canal com o titular, segurança e registro das operações (arts. 7º, 18, 37 e 46, a conferir); triagem jurídica leve antes da quarentena; dado sensível (saúde, religião, origem étnica, comunidade tradicional) vira Falta até haver base legal (art. 11, a conferir) |
| 3. O projeto publica | citação curta com autor e origem (art. 46, III; conferido em 15/10) | autorização para o resto (art. 29, a conferir); canal de notificação e retirada; imagem e voz só com autorização de quem aparece e de quem gravou (Código Civil, art. 20, a conferir), e o link só serve quando a fonte é legitimamente pública; Lei 13.123, se o trabalho configurar "acesso" |

- **Só para publicar [VIGENTE]** (D-032): o piloto não é publicação, e o que só vale para publicar não trava a fase 1. Ficam nesse bloco a Lei 13.123 (abaixo), as licenças e o enquadramento; a F-0003, que também estava nele, já foi liberada com condições (abaixo); cada Falta diz se barra agora ou só a publicação (D-042). Ler, localizar e linkar informação pública e acessível, e citar trecho curto com autor e origem, não gera Falta: é regra de precaução de Vicente, não parecer de licitude (D-042). Para o repositório público vale o padrão da F-0003: links, localizadores, citações curtas, fatos e metadados (D-043).
- **Repositório público e degraus** [só para publicar]: com a D-021, o que entra no Git já é publicação aberta, e a obra oral também é protegida (Lei 9.610, art. 7º, II; oficial, C1). Até onde o conteúdo do Git já está no degrau 3 foi a pergunta da **Falta F-0003** (`trilhas/2026-10-17_verificacao/falta-F-0003.json`, criada pelo Jurídico em 17/10). O porquê: a exceção do degrau 1 (art. 46, II) cobre um só exemplar para uso privado, e um Git público tem muitas cópias; a citação (art. 46, III) só vale na medida justificada, com autor e origem. Ela está **liberada com condições** desde 14/12/2026 (`trilhas/clv02/decisoes/legal.md`, Insumo 2), e em 24/12 Vicente confirmou que essas regras valem (D-065): o Git público conta como publicação e segue, como o site, o padrão aceito na D-043, isto é, links, localizadores, citações curtas com autor e origem, fatos e metadados. O `scripts/politica_publicacao.py` confere as condições: o trecho maior que o limite de citação do registro de valores reprova, e o trecho de Fonte sem o nome do autor, ou marcado por Falta não liberada, não sai no site. A liberação cobre só esse padrão: a cópia além da citação continua a pedir licença ou autorização, pelo guia da Lei 9.610 (rascunho em `trilhas/2026-10-29_K-109/guias/`), e as regras de custódia do §5.1 e do princípio 1 continuam a valer. Fechar o repositório é decisão futura de Vicente (D-021; §5.1).
- **Lei 13.123** [só para publicar]: o cadastro no SisGen (o sistema federal em que se cadastra o acesso ao patrimônio genético e ao conhecimento tradicional associado) é declaratório e pode ser feito por pessoa natural (art. 2º, XII, e art. 12, I; oficial, https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13123.htm; Decreto 8.772, art. 22; oficial, https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8772.htm), e vem antes da divulgação de resultados (art. 12, §2º; oficial). O patrimônio genético inclui espécies microbianas (art. 2º, I; oficial); aplicar isso a fermentos é interpretação, não texto de lei, e na dúvida fica Falta. Que quem contribui não consente em nome de uma comunidade é leitura a conferir, não texto de lei: o art. 9º da Lei 13.123 não foi conferido (Anexo C, C.3; Passo 4 ou Jurídico). O caminho para desfazer essas Faltas é decisão de Vicente (§8): não bloqueia a fase 1, bloqueia o que se publica. Para a cajuína, a leitura de Vicente já foi dada: as fontes mostram o saber como público e difundido há muito tempo, nenhuma o atribui hoje a um povo indígena, a uma comunidade tradicional ou a um agricultor tradicional como detentores, e o projeto descreve a prática a partir de fontes públicas, sem pesquisar o patrimônio genético do caju; por isso, não é tratado como conhecimento tradicional associado nem como acesso (D-047).
- **Simplificação possível:** pela Resolução CD/ANPD 2/2022 (oficial, conferida em 15/10), uma pessoa natural pode ser agente de tratamento de pequeno porte, salvo tratamento de alto risco (art. 3º; o art. 4º está a conferir), com dispensa do encarregado se houver canal de contato (art. 11) e prazo em dobro para atender o titular (art. 14).
- **Conteúdo de terceiros:** o projeto que publica contribuições é, provavelmente, provedor de aplicação (Marco Civil, Lei 12.965/2014, art. 19, não conferido, https://www2.camara.leg.br/legin/fed/lei/2014/lei-12965-23-abril-2014-778630-norma-pl.html; decisão do STF de 26/06/2025, Temas 987 e 533, secundária, https://noticias.stf.jus.br/postsnoticias/stf-define-parametros-para-responsabilizacao-de-plataformas-por-conteudos-de-terceiros/, e a tese literal está por ler; Anexo C, L-25), e por isso precisa de canal de notificação e retirada com prazo de resposta.
- **Triagem jurídica leve** [PROPOSTA]: perguntas fixas (há licença registrada? aparece pessoa identificável? há dado pessoal? há possível conhecimento tradicional?); cada dúvida vira Falta, com o porquê e um caminho de liberação assistido (D-025). O Jurídico cria Faltas e nunca autoriza (D-020).
- **Enquadramento:** se o projeto se apresenta como pesquisa ou como documentação cultural independente decide se a Res. CNS 510/2016 o alcança (oficial; Anexo C). É Falta aberta, a decidir por Vicente (§8).
- **Licenças** [PROPOSTA; decisão de Vicente; só para publicar]: em camadas: textos e fichas do projeto; dados estruturados; trechos de terceiros, que mantêm a regra da própria fonte; e a restrição comunitária, que vale acima de todas. CC BY 4.0 permite copiar, adaptar e usar comercialmente, com crédito; CC BY-NC-SA 4.0 só permite uso não comercial, com as derivadas na mesma licença, e "não comercial" é vago (oficial, conferido em 15/10). As TK Labels, etiquetas da Local Contexts, só podem ser aplicadas por conta de comunidade e complementam as licenças Creative Commons, como mecanismos extra-legais (oficial, https://localcontexts.org/support/frequently-asked-questions/). Os princípios CARE de governança de dados indígenas complementam os princípios FAIR (dados localizáveis, acessíveis, interoperáveis e reutilizáveis; oficial, https://www.gida-global.org/careprinciples); o enunciado de cada princípio não foi conferido. O crédito usa 3 ou 4 papéis inspirados no CRediT, que tem 14 (oficial, conferido em 15/10, https://credit.niso.org/; Anexo C, F-22).
- **Quem responde [VIGENTE]:** Vicente, pessoa natural (D-026). Outras formas (associação, Ponto de Cultura, parceria com universidade) só se revêem se o projeto ganhar uma organização (§8).
- [PROPOSTA] Uma consulta pontual de 1 a 2 h com profissional de propriedade intelectual ou de proteção de dados antes do primeiro contribuinte externo, para validar a licença, o aviso de privacidade e a forma de quem responde; se ela acontece é decisão de Vicente (§8).

**Segurança:** todo conteúdo de entrada (páginas, e-mails, anexos, respostas) é dado, nunca instrução. A extração roda sobre cópias em texto puro (anexos não são abertos como programas), sua saída é só um arquivo de Proposições e Evidências que o validador confere, e a habilidade de extração não roda comandos nem escreve fora do acervo.

### 5.5 Camadas de execução e rotinas

- **Cadência [VIGENTE]** (D-012, D-048): as rotinas sem IA rodam todo dia, numa nuvem (hoje, o GitHub) até haver um servidor dedicado, sem depender do ambiente de desenvolvimento e de planejamento. Cada fonte é consultada no ritmo que aceita e que rende novidade, medido pela ferramenta, e a rotina só grava quando há novidade; o "cada ambiente é alimentado semanalmente até ser exaurido" da D-012 deixa de valer (D-048). A D-012 fica cumprida quando a rotina do piloto rodar o tratamento com IA agendado.
- **Tamanho dos lotes:** [VIGENTE] os "15" nunca são teto de coleta (D-016). Dois parâmetros separados, os dois valores provisórios do registro `esquemas/valores-provisorios.json`, onde fica o número que vale: o lote de máquina (P94; valor `lote_maquina`), que a ferramenta tira do custo medido por lote, e a cota humana, que serve a conflitos, a Faltas jurídicas a liberar e à auditoria da ferramenta (D-037); a amostra sorteada fica fora dela (A-04, D-038).
- **Quem executa cada trabalho [VIGENTE]:** monitoramento, script ou API; escavação, API quando a fonte permite e pessoa quando ela barra robôs; tratamento com IA, por rotina já na fase 1, depois do teste e da aprovação da habilidade (D-032), e nas conversas de trabalho.
- **O que a operação usa [VIGENTE]:** a agenda das rotinas em `ambientes/rotinas.json`; o relatório do dia em `trilhas/relatorios/`, levado a Vicente por um Issue do repositório (a notificação do próprio GitHub); a ramificação única e permanente das rotinas sem IA; e os créditos de uso das rotinas do Claude desligados, para que nada siga em excedente cobrado. A IA da operação é a rotina do Claude do K-113, na assinatura de Vicente, nos tetos da D-050, até haver cota paga para a API do Gemini (D-054 a D-056); a liberação da IA em escala espera a fila do K-004 (D-058).

**Duas camadas, sem Google e sem depender do computador ligado [VIGENTE desde o piloto]:**

| Camada | Faz | Quando | Limites conhecidos |
|---|---|---|---|
| 1. **GitHub Actions** (agendamento por cron, a regra de horários de uma tarefa que se repete, e a cada envio), scripts Python, sem IA | buscas em feeds e APIs, deduplicação, registro da captura que já existe no Wayback, checagem de links, validação de trechos, relatório calculado do dia para Vicente; falhas avisam por e-mail nativo | desde o piloto (K-112): a rotina diária e as buscas das fontes automatizadas, procurando CLB em geral (D-032, D-048) | gratuito em repositório público com as máquinas padrão (em privado, 2.000 min/mês no plano Free); cron em UTC (o horário universal de referência, não o de Brasília), intervalo mínimo de 5 min, pode atrasar; em repositório público, os agendamentos são desativados depois de 60 dias sem atividade, e se os commits do próprio workflow contam como atividade não foi conferido; cada tarefa dura até 6 h, 20 simultâneas (oficial, conferido em 17/10; Anexo C, fatos de 17/10) |
| 2. **Rotina do Claude Code na nuvem** | tratamento com IA em lotes e buscas por API já aprovadas; abre proposta numa ramificação `claude/` e nunca grava na versão principal: a ferramenta a junta pelo portão da camada 2 (§5.1; A-10, D-038), e não "para Vicente revisar"; buscas assistidas ficam com pessoas | já na fase 1, depois do teste da rotina (K-113) e da aprovação de cada habilidade (D-032); às quintas, e Vicente pode disparar rodadas a mais (D-050) | em prévia de pesquisa, e os limites podem mudar; gasta a cota da assinatura como as sessões interativas; rede padrão restrita a uma lista de domínios permitidos, configurável; seletor de modelo por rotina; intervalo mínimo de 1 hora; até 100 execuções agendadas por hora por conta e 30 por hora por rotina (oficial, https://code.claude.com/docs/en/routines). Com créditos de uso ligados, a rotina segue em excedente medido ao bater o limite da assinatura: o "sem excedente" vale só para os limites por hora (oficial, conferido em 17/10). A lista exata de domínios padrão não foi conferida |

- **Termos do GitHub Actions** (oficial, conferido em 15/10 e em 17/10; Anexo C): as máquinas do Actions não devem ser usadas em atividades alheias à "production, testing, deployment, or publication" do projeto do repositório, nem como parte de uma aplicação sem servidor; a citação de 17/10 veio por ferramenta que resume a página, e o texto inteiro se relê ao ligar uma rotina nova. Leitura proposta: a coleta produz o conteúdo que o próprio repositório publica, como faz o Flat Data, do GitHub Next. Vicente decide se aceita essa leitura; se não aceitar, ou se o GitHub disser que a coleta está fora dos termos, a saída é a da D-033: outra nuvem abriga as rotinas, as buscas e o tratamento com IA, com o GitHub como repositório, e não "rodar em sessão" (§5.1).
- **A cópia arquivada [VIGENTE]** (D-043, D-048): só se registra a captura que já existe no Wayback; nenhuma captura nova é pedida, e o Internet Archive serve só para consulta, sem cadastro. A fonte sem captura fica com link, trecho, hash e data e a Falta "sem cópia arquivada", dita. A cópia arquivada se lê só quando a fonte original não abre, e a consulta da cópia da página do registro sai das rotinas diárias (`scripts/wayback.py`). O que a documentação de comunidade dizia do Save Page Now 2 (secundária) fica no Anexo C, como histórico.
- **Apps Script não é agendador:** saiu como camada fixa. O Google só fica se for necessário para os canais de pessoas (Passo 4); as cotas conferidas ficam no Anexo C como referência.
- **Guarda de orçamento:** [VIGENTE] medir e parar antes de acabar, com o estado salvo (D-023). O teto vale por frente (§11): o projeto usa até 60 pp do limite semanal da conta, somadas as três frentes, sem levar a conta acima de 90% (D-040), e a ferramenta, com as suas automatizações, até 20% do limite semanal e 50% de cada janela de 5 h (D-050). O teto provisório de 300 mil tokens por semana da D-023 é histórico (D-040). A mecânica: medir o custo de cada lote no caso-piloto; antes de cada lote, comparar o custo esperado com o que resta; nunca lançar agentes em paralelo sem teto de chamadas e de tokens; usar o modelo mais barato que faça bem a tarefa; anotar o uso das rotinas (lido em claude.ai/settings/usage) antes e depois de cada rodada; o teto das rotinas é o da ferramenta (D-050), com os créditos de uso desligados; ao atingi-lo, tudo para com o estado salvo e Vicente é avisado no relatório do dia.
- **Ritual de cada sessão ou rotina [VIGENTE]:** começa com `git pull`, o quadro e o relatório calculado das frentes; grava um ponto de retomada (commit) depois de cada lote; termina atualizando o estado e com `git push`. Não há tela de revisão que Vicente aprove (D-037): cada lote entra no relatório do dia (o que entrou, o que ficou em quarentena, as Faltas novas, as propostas juntadas ou reprovadas pelo portão), e Vicente acompanha por ele. Prioridade: risco (princípio 4) → CLB do caso-piloto → vácuos por região e período → escolha de Vicente.

### 5.6 Acervo

Termos, fichas, Proposições e Evidências, fontes, Lugares e grafo; os campos estão no §6. Nada entra sem passar pelo portão (§5.4). **A unidade da ficha [VIGENTE]** (D-039): a ficha é da CLB identificada pelo termo, enquanto ele não for ambíguo; os lugares, os grupos e os períodos são dados que as fontes mostram, e o termo ambíguo se desdobra em mais de uma CLB, cada uma com a sua ficha. Termos e fichas seguem ligados muitos para muitos, porque uma CLB tem muitas designações.

### 5.7 Wiki público, Lugar e grafo 4D

Site estático gerado a partir do acervo e republicado sozinho a cada mudança (recomendação: Quartz [PENDENTE]; tem ligações entre notas, grafo de notas, busca e RSS, e não tem mapa nativo; oficial, Anexo C). A hospedagem e a publicação ficam para o Passo 6, com a precondição da Lei 13.123 resolvida para o que se publica (§5.4, §8).

**Wiki local, antes do Passo 6 [VIGENTE desde o piloto]** (D-032): o piloto gera o wiki e a camada Educação na máquina, sem publicar; o resultado do Quartz fica só na máquina, fora do Git (bloco 8 do brief de execuções). Primeira versão: fichas com links escritos pelo Arquivista, mais o grafo e a busca nativos do Quartz.

O que o wiki oferece:

- **Glossário clicável:** qualquer termo ou variante no texto vira link para a ficha.
- **Ficha com prova:** cada frase leva à fonte e ao trecho; selo de status (§6); "como citar".
- **Ilustração técnica** do modo de fazer (§5.8).
- **Camada Educação** dentro de cada ficha (13/10): o piloto a fez parte permanente da ficha da cajuína, com as habilidades da BNCC do ensino médio conferidas no PDF oficial (Anexo C); os planos de aula e o kit são do campo de ação, sob demanda (§5.9).
- **Avisos e cartilha** de tecnologia comunitária, produzidos sob demanda (princípio 15), aparecem na ficha quando existirem.
- **Páginas por lugar** e **vistas do grafo 4D** (abaixo).
- **Entradas e ferramentas por tier** (§5.9).
- **Boletim e RSS de saída:** o que entrou e o que mudou na semana.
- **Dados abertos:** exportação das fichas, das Proposições e das Evidências.

**Lugar [PROPOSTA]** (campos no §6):

- **No começo:** UF, município (geocódigo do IBGE), localidade com o nome literal da fonte e bioma derivado da tabela do IBGE de 2024, que dá o bioma predominante de cada município (https://biblioteca.ibge.gov.br/visualizacao/livros/liv102097.pdf; a pesquisa de 15/10 marca este item como oficial numa frente e como não conferido em outra, Anexo C, F-23; 963 municípios estão em mais de um bioma, e há revisão de limites de 2025, secundária). Território tradicional, com o nome que a comunidade usa, e **região cultural**, com o nome dado pelas fontes ou pelas pessoas, só nascem quando uma fonte ou uma comunidade os nomeia (princípio 7).
- **Três lugares por Evidência:** o da prática, que vem do trecho; o da publicação; e o de quem pesquisa. Só o da prática organiza o wiki; sem ele, Falta.
- **Topônimo histórico:** guardado como está na fonte e ligado ao município atual só quando não há ambiguidade, com o ano da divisão territorial usada (a de 2017 não vale para 1930); se for ambíguo, Falta. Todo atributo derivado guarda a fonte, a edição e a data.
- **O lugar não é uma 5ª dimensão:** é a situação da CLB (bebida × lugar × grupo × período) e a âncora de W, o saber comum "da região" (D-018); a transformação de W por interação liga lugares, como na migração.
- **Precisão publicada por registro** (exata, localidade, município, UF, bioma), escolhida pela restrição; por padrão, generalizada para territórios tradicionais, lugares sagrados e onde houver planta.
- **No wiki:** páginas geradas só para UF, município, território e região cultural com pelo menos um registro, cada uma com as CLB, os termos, o "não observado" e as Faltas; o bioma é filtro e contagem, não página. O Passo 6 começa com tabelas por UF e município; o mapa vem depois (Leaflet, uma biblioteca de mapas gratuita, ou SVG estático). Os códigos do IBGE ficam em cópia local; as malhas da FUNAI e do INCRA só entram com a licença confirmada por escrito (a FUNAI declara CC BY-ND 3.0, que proíbe obra derivada; Anexo E).

**Grafo 4D com interações reais [PROPOSTA]** (fora da revisão de essencialidade, D-025):

- **Os dados nascem em 4D desde a fase 1:** cada elemento de prática tem X, Y, Z e W, e as relações têm tipo (sustenta, tensão, transformação de W, correção). Assim a visualização é uma leitura dos dados, nunca um desenho feito à mão (P61, P66).
- **Primeira vista navegável**, gerada por script a partir dos dados do caso-piloto: os nós são os elementos de prática; as arestas, as relações, com as tensões à vista e as Faltas como nós vazios; filtros por Z e por W; a cor mostra o estado. Cada nó e cada aresta leva à ficha e à Evidência: é o circuito wiki ↔ grafo (P11).
- **Outras vistas:** matriz X×Y com os vácuos de conhecimento à mostra (a célula vazia convida contribuição); linha do tempo Z; filtros e cores por W; rede de nomes (P8); se for útil, uma vista 3D com Z em profundidade (P10, P11).
- O Quartz mostra só ligações entre notas (oficial), e não as quatro dimensões; a vista 4D precisa de um componente próprio, que o Passo 6 ou o 7 avalia.
- **O que o grafo dá à pesquisa:** tensões, lacunas por região e período e relações entre bebidas e técnicas que nenhuma ficha mostra sozinha. Se a vista entra já na fase 1 ou fica para o Passo 7 depende da pergunta de pesquisa que Vicente quer responder com ele (§10).

### 5.8 Ilustração técnica de baixa resolução

- Cada item pode ter uma ilustração de baixa resolução, como um desenho técnico do modo de produzir e das técnicas, para que a visualidade anime a pessoa a ler a ficha (13/10; D-014).
- [PROPOSTA] Produzi-la a partir das etapas descritas na ficha, como desenho técnico gerado dos dados (não como fluxograma, que não atende à D-014), para que fique sempre fiel ao texto.
- [PROPOSTA] Toda imagem traz legenda de origem (fonte, autor ou IA) e status de validação. Nada na imagem pode contradizer a ficha.

### 5.9 Tiers como grupos de interesse e ferramentas de ação

- [VIGENTE, 13/10] Cada tier mostra o que mais interessa ao grupo organizado nele. Não é monetização e pode mudar.
- [PROPOSTA] O site é público e inteiro. Cada tier tem duas coisas: o que o grupo vê primeiro e as **ferramentas de ação sob demanda** (princípio 15). Ferramenta não é controle de acesso: é pública, salvo o que já é restrito. Se as entradas continuam cumulativas (P48) e se há cadastro prévio (P45) está [ABERTO].
- [PROPOSTA] Um site estático não tem login. O que for restrito (dados de quem contribui, conhecimento que a comunidade pediu para restringir) fica fora do Git e do site, no lugar com acesso controlado do §5.1.
- **Grupos candidatos e ferramentas** [PROPOSTA; os grupos ilustram e não limitam (D-017), e quais são continua pergunta do §10]:
  - **educadores, inclusive de escolas indígenas e quilombolas:** planejador de aulas por CLB ou por conjunto (D-006); kits de fonte primária; materiais que já existem no eduCAPES e na Embrapa; habilidades da BNCC sugeridas;
  - **comunidades e detentores:** pedido de restrição, correção ou retirada; devolutiva do que o projeto tem sobre elas; inventário participativo (só o link e um resumo; se uma comunidade quiser, ela conduz, e a CLB documenta o que ela entregar, com crédito); a página "o que a lei pede", com as citações literais da CF art. 216 e do Decreto 3.551 e o aviso "não é orientação jurídica" (no lugar do modelo de pedido de registro, descartado por ser quase assessoria jurídica);
  - **pesquisadores:** dados abertos, citação e, na fase 2, o mutirão de escavação;
  - **gestores e legisladores:** kit com as leis existentes (fontes oficiais a conferir no Passo 4) e a moldura legal do Anexo C;
  - **praticantes e produtores:** cartilha de biossegurança só com risco verificado e um profissional revisor identificado (princípio 12); até lá, a ficha mostra a Falta "risco sanitário não verificado" e o link do órgão oficial;
  - **comunicadores:** kit de pauta com fontes conferidas e "como citar".
- **Três jeitos de construir, sem servidor próprio** [PROPOSTA]:
  1. **gerador no navegador**, a partir dos dados publicados das fichas verificadas e de modelos: sem IA, sem servidor e rastreável. É a base;
  2. **IA sob demanda por fila** (pedido → rotina do Claude, dentro da guarda de orçamento → validador → entrega): adiada até haver demanda real;
  3. **"traga sua IA"**: pacote de dados e instruções para a IA que a pessoa já usa, com o aviso dentro do pacote: "saída gerada fora da CLB, não conferida".
- **Regras** [PROPOSTA]: só conteúdo verificado, com as Faltas visíveis; o que é jurídico ou sanitário passa por profissional antes de circular; toda saída leva o carimbo mínimo (fichas com versão, nível, Faltas, data, "como citar" e o aviso "não é orientação jurídica nem sanitária"); nada é guardado automaticamente; a medição de uso é só contagem agregada, sem identificar pessoas; um plano de aula testado pode voltar como contribuição, com crédito.
- **O kit como teste [VIGENTE]** (D-032, D-056): o kit de fonte primária foi feito no fim do piloto (K-114), como teste, sem publicar. A regra do agente campo-de-acao sobre Falta jurídica aberta se lê pelo K-114 (D-038).
- **As aulas [VIGENTE]** (D-063, D-064): as aulas do campo de ação ensinam a bebida e a ciência com que se conhece a bebida; o sistema Cultura Líquida não é assunto delas. O agente do campo de ação responde por todo o campo e carrega uma habilidade para cada ação (os planos de aula, na habilidade planejar-aulas). O programa é da CLB, com qualquer número de aulas, e se adapta a qualquer público e educador; ele se apresenta de forma breve na abertura da aula 1, e o kit do professor explica o programa e termina numa aula para o grande público sobre como ele foi feito com base nas ciências. O tempo da aula é previsão, não cronômetro: a aula leva uma só previsão, a da aula inteira, e os momentos se dividem por assunto. No plano vai só o que é preciso para a aula acontecer. As aulas saem também em HTML e PDF. O que um script pode fazer, o script faz; a IA só escreve a partir de um material fechado, e o script barra o que não está no acervo. O guia de salvaguarda fica em revisão.
- **Começar com 1 grupo e 1 ferramenta** [PROPOSTA]: educadores, com o kit de fonte primária numa página estática, a ferramenta da fase 1 (§7); ampliar só depois de uso real. Antes de qualquer material para escolas indígenas e quilombolas, registra-se como Falta se a comunidade foi ouvida. Os códigos da BNCC vêm de uma tabela estática tirada do PDF do MEC, com a página citada (no Ensino Fundamental, etapa + ano ou bloco de anos + componente + posição, ex.: EF05HI04; não há API oficial do MEC; oficial, conferido em 15/10) e aparecem como "habilidades sugeridas", interpretação da CLB, nunca alinhamento oficial. A LDB art. 26-A e o manual de inventário participativo do IPHAN estão a conferir.

---

## 6. Modelo de dados mínimo [contrato em `esquemas/` desde o piloto; estrutura fixada pela D-038; números provisórios]

Esta seção lista as entidades (os tipos de registro) do sistema: o que cada uma é, os campos mínimos e a ligação com as outras. O contrato saiu no Passo 1, no caso-piloto, em JSON Schema (um arquivo que descreve os campos de um registro e permite a um script recusar o que estiver fora dele), na pasta `esquemas/`, e o validador o confere a cada envio. A estrutura fica fixada (D-038): os estados do modelo (candidata, quarentena com o selo, os eixos abaixo) e a versão da regra gravada em toda decisão automática. Os números (valências e `PENDENTE_JULGAMENTO`, limiar e normalização do trecho, regra de μ e λ, prefixos de ID, marcação frase → Proposição, lote de máquina, fila e semana, tamanho da amostra, estado do Ambiente) são valores provisórios calibrados pelo piloto, num registro único, `esquemas/valores-provisorios.json`, cada um com a sua versão, até o K-005 (D-034, D-038). Os campos abaixo descrevem o modelo; onde divergem do esquema, vale o esquema, e a divergência vai ao backlog. São [VIGENTE] só as regras que Vicente decidiu e que o modelo apenas obedece: a Falta é dita e nunca completada (D-018); não julgamos (D-019); o Jurídico cria Faltas e nunca autoriza (D-020).

**Regras de todo registro [PROPOSTA]:**
- **IDs imutáveis:** cada registro recebe um ID com prefixo do tipo (ex.: F-0001 para Falta, P-0042 para pessoa); o ID nunca muda nem é reaproveitado. Fusão de duplicatas deixa o ID antigo apontando para o novo; retirada deixa o ID com a marca "retirado", sem o conteúdo. Assim, todo link e toda trilha continuam válidos.
- **campos de proteção:** todo registro que toca pessoa, comunidade ou texto de terceiro traz: licença ou regra da fonte; consentimento (só a referência; o termo fica fora do Git, §5.1); restrição comunitária, que vale acima de todas as licenças (§5.4); precisão de lugar publicada (exata, localidade, município, UF ou bioma; generalizada por padrão para territórios tradicionais, lugares sagrados e onde houver planta); marca de dado sensível, que vira Falta até haver base legal; marca de criança ou adolescente, que impede imagem, voz e nome; e o estado de pedido de retirada ("havia uma fala retirada"). Nenhum desses campos guarda dado pessoal: no Git, só códigos opacos.
- **Data e origem em tudo:** quem criou (agente, script ou Vicente), quando, e de qual Execução.

**Busca**
- **Ambiente:** o lugar onde se busca (§5.2). Campos: id · nome · tipo (hemeroteca, periódico científico, repositório de teses, revista, jornal, blog, substack, rede social, documento oficial como RTID, RCID ou Diário Oficial, acervo pessoal, outro) · via e protocolo · ficha de acesso (§5.2) · pegadas e vácuos · **dois eixos de estado:** escavação (proposto → mapeando → minerando → exaurido, sempre por Recorte) e monitoramento, que nunca se exaure · última visita. Liga-se a Consultas, Recortes e Entradas.
- **Consulta:** uma busca nomeada, independente do ambiente. Campos: id · tipo (termo, mista ou só descritores) · Termos e variantes de origem · descritores processuais (P3) · tradução para a sintaxe de cada Ambiente · rendimento (as descobertas que produziu). Nasce dos Termos (princípio 2).
- **Recorte:** a unidade do trabalho de busca, Ambiente × Consulta × período × lugar de publicação × modo (termo, descritores ou folheio). Campos do arquivo de estado: cursor · total informado · total visto · saturação · erros · próxima ação · reserva (código opaco e prazo) · teto de chamadas e de divisões da janela · estado: "percorrido pela busca" (todas as ocorrências informadas abertas e triadas, sem resposta saturada e, quando houver bola de neve, que é da fase 2 (§5.3), com ela fechada; na fase 1, sem bola de neve, bastam as duas primeiras condições) ou "lido por inteiro" (só com folheio). A fonte que não informa o total nunca é dada como exaurida e leva a Falta "total desconhecido"; teto estourado leva a Falta "busca interrompida por teto". Reabrem o Recorte: variante nova, título novo, OCR refeito, novidade no canal da fonte, esquema ou validador novo, Falta resolvida. A cobertura mede o que a busca vê, não o que existe.
- **Execução:** o registro de cada rodada de agente, script ou pessoa (a trilha, acordo 4). Campos: agente ou script · habilidade · versão do harness · modelo · data · Recortes e Consultas usados · resultados · o que foi aceito, descartado ou posto em quarentena, e por quê · saídas · consumo. Os logs seguem `esquemas/log.schema.json`. A **Matriz de Pegadas e Vácuos** (P89) é gerada das Execuções (§5.2).

**Entrada e fonte**
- **Entrada:** cada item que chega, por qualquer canal (§5.4); uma só por item, mesmo que várias Consultas o achem. Campos: id · canal · Ambiente e Recortes que a acharam · data de entrada · URL ou arquivo · captura no Wayback, se já existe (D-043) · pessoa que enviou (código opaco e papel) e consentimento, quando há pessoa · declaração de interesse, sem julgar nem excluir · valências, que medem lastro, trecho localizado e voz, sem peso para a fonte por ser institucional (D-039) · parecer · status no eixo 1 (abaixo). Gera Fontes e Trechos. Em escala, a guarda tem três camadas: a pegada compacta de todo item visto, a Entrada de trabalho só do que passa na pré-triagem por regra ou fica em quarentena, e o bruto fora do Git (D-045).
- **Fonte:** o documento de onde vem a informação. Toda fonte nasce candidata, e nenhuma é verdade única, nem a institucional (D-039); no Git, a Fonte leva o nome do autor da obra, como está impresso nela, ou o da instituição, quando a obra é de autoria institucional (D-042; `trilhas/clv02/decisoes/legal.md`, Insumo 4), e a pessoa citada dentro da obra fica por código. Enquanto falta o nome do autor, a Falta F-0025 segue aberta e o trecho dessa Fonte não sai no site. Campos: id · referência completa, com o autor (`referencia.autores`) · tipo de evidência (as portas do §5.4) · data da fonte · URL, DOI (identificador permanente de um documento digital) ou link permanente · captura no Wayback, se já existe, ou a Falta "sem cópia arquivada" (D-043) · data de acesso · **perspectiva** (de onde a fonte fala: repórter, médico, folclorista, pesquisador, instituição, anúncio, quem pratica) · **`deriva_de`** (as Fontes do acervo que ela copia ou de que tira a informação) · **`linhagem`** (de onde ela tira a informação, com o trecho e a página que provam: inclui a obra que não está no acervo, e a dúvida, marcada com o porquê, não junta as fontes; com `deriva_de`, define as linhagens usadas por μ e λ, princípio 3) · **Correção** (relação com a Fonte que ela corrige, a si mesma ou a outra, e o que corrige; documentada, nunca aplicada por nós, D-019). A obra quase igual a outra não conta como Fonte: fica só com os metadados e o link, e aponta para a Fonte de que é cópia (`fundido_em`; D-067).
- **Trecho:** a passagem literal de uma Fonte, guardada conforme a custódia do princípio 1. Campos: id · Fonte · texto exato · um pedaço antes e outro depois (o seletor de citação da W3C Web Annotation) · localizador (página, URL, ou `t=início,fim` para áudio e vídeo) · hash do texto lido · data da conferência · origem do texto lido (fonte, Wayback ou transcrição por IA, marcada e com o link da imagem da página) · grau de semelhança · status no eixo 2. Abaixo do limiar, vira Falta "não verificável por máquina", dita e nunca completada, sem revisão de ninguém (D-037; A-06).

**Afirmação**
- **Evidência:** um Trecho posto a serviço de uma Proposição. Campos: id · Trecho · Proposição · sentido (a favor ou divergente) · **voz** (quem fala: o autor, uma pessoa citada em fala direta, uma instituição, um anúncio) · três Lugares (o da prática, o da publicação e o de quem pesquisa; só o da prática organiza o wiki, e sem ele há Falta) · critério de prática cultural que atesta, se atesta · status no eixo 3. W só se ancora na fala de quem pratica.
- **Proposição:** uma afirmação sobre a CLB, identificada pelo termo e situada pelos lugares, grupos e períodos que as fontes mostram (D-039), na forma CLB situada × atributo (insumo, processo, recipiente, lugar, época, transmissão, uso, risco…) × valor × período. Campos: id · CLB situada · atributo · valor · período (Z, com a dupla marcação temporal da P9: a data da fonte e o período a que ela se refere) · Evidências · μ e λ, calculados por script e contados por linhagem (Passo 7) · status no eixo 4. A fonte contrária entra como Evidência divergente e não derruba a Proposição (D-019).

**Prática e grafo**
- **CLB situada:** a bebida identificada pelo termo, enquanto ele não for ambíguo, com os lugares, os grupos e os períodos que as fontes mostram como dados (D-039); o termo ambíguo se desdobra em mais de uma CLB. A CLB de outro termo, achada no caminho, nasce candidata e vai ao cartão de lista único das CLB candidatas. Campos: id (código fixo; a identidade no tempo é o primeiro caso que o quadro lógico observa, §2.2) · Termos (muitos para muitos, M:N, porque uma CLB tem muitas designações) · Lugares · grupo ou comunidade · períodos · um campo por critério de prática cultural (referência à identidade ou à memória de um grupo; reconhecimento pelo grupo; transmissão entre gerações; recriação, que é a Transformação de W), cada um com a Evidência que o atesta ou com Falta, nunca recusa (princípio 10) · Elementos de prática · status no eixo 5. A **ficha** do wiki é a página da CLB situada (seções e "como citar" no §5.7): cada frase aponta para as Proposições que a sustentam, com a marcação definida no Passo 1.
- **Elemento de prática:** cada ponto do grafo 4D (uma técnica, um uso de insumo, um recipiente…). Campos: id · CLB situada · X (Insumos) · Y (Processos) · Z (período) · W (uma Compreensão local, ou Falta quando não captada) · Proposições que o sustentam.
- **Insumo** (X) e **Processo** (Y): os registros da tradução curta. Campos: id · nome · variantes (via Termo) · tipo · para o Insumo, o status botânico-cultural (nativo ou aculturado, princípio 6) · Proposições.
- **Compreensão local** (W): o modo como a prática é entendida no lugar, como saber comum (D-018). Campos: id · designação local · Lugar · comunidade · período · Evidências com a fala de quem pratica · se está atestada como prática comum (só então ancora W; a prática de um indivíduo entra no acervo sem ancorar) · a tradução, que a ficha mostra depois da compreensão local. Os valores nascem dos dados (princípio 7).
- **Transformação:** a relação entre duas Compreensões locais de períodos diferentes. Campos: origem · destino · tipo (autóctone ou por interação, e com qual comunidade ou conhecimento) · Lugares envolvidos (a interação pode ligar lugares, como na migração) · Evidências.
- **Aresta:** a ligação entre dois pontos do grafo. Campos: origem · destino · tipo (inclusive a aresta de tensão, P29) · Proposições que a sustentam · Z · W · μ e λ.

**Termo, Lugar e pessoas**
- **Termo:** a entrada terminológica do princípio 2. Campos: id · conceito · designações · variantes, cada uma com o tipo de variação e o uso no lugar e no tempo · formas de busca (OCR, grafia truncada), separadas das variantes e usadas só no booleano · abonações (Evidências com trecho localizado) · definição, construída das abonações · estado (candidato → atestado com a primeira abonação localizada; os do legado entram como candidatos) · relações · booleanos derivados por script. O contrato do Termo entra na 1ª rodada do Passo 1.
- **Lugar:** onde algo acontece, se publica ou se pesquisa (§5.7). Campos: id · nível (no começo: UF, município com geocódigo do IBGE, localidade com o nome literal da fonte, bioma derivado; território tradicional e região cultural só quando uma fonte ou uma comunidade os nomeia; os demais níveis, como região imediata e distrito, quando o uso pedir) · nome como está na fonte · ligação ao município atual, só sem ambiguidade, com o ano da divisão territorial usada e o período de validade do topônimo (ambíguo → Falta) · para todo atributo derivado, fonte, edição e data · precisão publicada (campo de proteção). O Lugar não é uma 5ª dimensão: é a situação da CLB e a âncora de W.
- **Pessoa e papéis:** a pessoa existe no Git só como código opaco; a tabela código → nome fica fora (§5.1). O nome do autor de uma obra citada não é registro de Pessoa: fica na Fonte (acima). Campos: código · papéis, como etiquetas simples (contribuinte; detentor ou mestre; quem ensinou, a cadeia de transmissão da P53; quem fala no trecho; mediador; comunidade, coletivo e sujeito de direitos; colaborador do projeto) · forma de atribuição escolhida (nome, pseudônimo, anônimo ou coletivo) · nível de colaborador (anônimo ou identificado, de início) · referência ao consentimento · declaração de interesse. Cada papel define o que se registra e o consentimento pedido (§5.4).

**Falta**
- **Falta:** o registro do que não se sabe ou não se pode dizer (princípio 3). [VIGENTE] É dita e nunca completada: nenhum agente a preenche por inferência, e o esquema não tem campo de valor (D-018); a Falta jurídica é criada pelo Jurídico, que nunca autoriza (D-020). [PROPOSTA] Campos: id (F-nnnn) · tipo (compreensão local não captada; impedimento jurídico, com o subtipo: direito autoral, conhecimento tradicional, LGPD, dado sensível, imagem e voz, substância controlada, restrição por costume; fonte inacessível; trecho não verificável por máquina; outro, que inclui "total desconhecido", "busca interrompida por teto" e critério de prática cultural não atestado) · o que falta · por quê · onde aparece (ficha, célula, aresta, Recorte) · quem criou e quando · para a Falta jurídica, a norma citada (com URL e nível) e o **caminho de liberação**: o guia assistido (`esquemas/guia-liberacao.schema.json`) e o seu estado (não iniciado, em andamento, liberado), com o comprovante. Resolver uma Falta é um fato novo com fonte, nunca uma inferência, e reabre os Recortes ligados a ela.

**eixos de status [VIGENTE quanto à estrutura, D-038]:** "verificado" misturava coisas diferentes; cada uma vira um eixo, num campo próprio (nunca pasta, §3). Toda mudança automática de eixo grava a versão da regra que a fez:

| Eixo | Onde vive | Valores | Quem define |
|---|---|---|---|
| 1. Fluxo da Entrada | Entrada | bruto → triagem → quarentena ou aceito → extraído | a ferramenta, pela regra versionada; a quarentena sai pela regra, pelo portão e com Execução (princípio 10; D-038) |
| 2. Localização do trecho | Trecho | localizado · não localizado · não verificável por máquina (→ Falta) | script (`scripts/localizar_trecho.py`, desde o Passo 1) |
| 3. Fidelidade da leitura | Evidência | não conferida · conferida · leitura divergente (corrige-se a nossa leitura) | script e pessoa; confere a nossa leitura, não a prática |
| 4. Estado da proposição | Proposição, Aresta | calculado de μ e λ: verdadeiro, falso, inconsistente ("há documentação divergente"; gatilho para reler, nunca veredito), paracompleto (Falta) e intermediários | script; descreve a documentação, não é veredito (fundamento 7) |
| 5. Estado editorial da ficha | CLB situada (ficha) | candidata → admitida → ficha em montagem → ficha montada → publicada (regra `eixo5-0.1` do registro de valores provisórios); a candidata que não passa fica candidata, com a linha "não admitida" na trilha | a triagem, pela regra, com o portão e a amostra; "publicada" é de Vicente e só vem com a decisão de publicar (A-09 b, D-038; D-032) |

**Eixos × selos atuais [PROPOSTA]:**

| Selo usado até aqui | O que passa a ser |
|---|---|
| verificado | eixo 2 = localizado **e** eixo 3 = conferida |
| `PENDENTE_JULGAMENTO` (P87) | eixo 1 = quarentena, processável pelos agentes quando preenche os critérios |
| `NAO_VERIFICADO` | eixo 3 = não conferida |
| fragmento (P13) | Proposição com Evidência, mas com critério ou coordenada em Falta (eixo 4 paracompleto ou intermediário) |
| em tensão (P29) | eixo 4 = inconsistente: as duas documentações convivem, e a tensão é gatilho para reler (D-062) |
| pendente | eixo 1 antes de "extraído", ou eixo 2 = não localizado |

No wiki, o selo mostrado é composto dos eixos, e cada eixo aparece separado na ficha.

---

## 7. Passos e ordem

A ordem segue as dependências do sistema:

1. quem faz (agentes);
2. onde guarda (casa);
3. o que já temos (legado);
4. como entra (ambientes e caixa de entrada);
5. como vira conhecimento (processamento);
6. como se mostra (wiki);
7. como se relaciona (grafo);
8. como se vê (ilustração);
9. como age (campo de ação, sob demanda);
10. como se mantém (governança).

Cada passo entrega algo verificável, com uma exceção à ordem: o Passo 3 (legado) não bloqueia o Passo 4 (§5.2). As fases mudam só a ordem em que as partes de cada passo entram; o conceito fica inteiro.

**A ordem no piloto [VIGENTE]** (D-031, D-032): o caso-piloto atravessou os passos num ciclo só, dos Passos 1, 2, 4 e 5 à parte de fichas do Passo 6, com a cajuína de ponta a ponta. A localização do trecho, o validador e μ e λ nasceram no Passo 1; o Passo 2 mantém o seu "pronto quando". A CLB nova entra pela regra, na operação, e não pelo piloto: o piloto leva só a cajuína, com todas as situações que as fontes mostrarem, e as CLB de outro termo ficam candidatas (A-09 b, D-038, D-039, D-061).

**Os passos como cartões [VIGENTE]** (D-036, D-062): cada passo se faz por cartões do quadro (`trilhas/planejamento/quadro.md`), nas três frentes, e o trabalho anda em sprints, cada um com objetivos, "pronto quando" e prazo. A Cultura Líquida é uma ferramenta modular: um núcleo com módulos acoplados (ferramenta própria, serviço próprio, integração, conector de parceria; lista aberta). Um módulo só conta completo com código, testes, documentação e, quando houver, a rotina rodando (definição de pronto); a versão estável é a Cultura Líquida com todos os seus testes passando.

**Passo corrente:** o piloto foi entregue com o kit (K-114) e o relatório (K-116) e encerrou na cajuína de 14/11/2026 (D-056, D-061). O "único bloqueio" da v0.2, a escolha do caso-piloto, acabou: o caso-piloto é a cajuína (D-031). Agora a ferramenta se torna viável com rigor, sem esperar o fim das pendências: primeiro o que impede a coleta verificada, a organização e os planos de aula; o resto vai ao backlog e aos sprints (D-062).

### Fase 1, fase 2 e gatilho

**Fase 1, para caber em 1 a 3 h de curadoria por semana (D-016):**
- **Pessoas [VIGENTE]:** só Vicente e os agentes, com logs; a segunda leitura vem do validador, de um verificador com harness diferente e do auditor; a amostra sorteada audita a ferramenta (D-026, D-037, D-038). A fase 1 não recebe contribuições externas (§5.4).
- **Fontes [VIGENTE]:** o caso-piloto, com as fontes reais que o piloto achou (34 Fontes no relatório do piloto), e as rotinas procurando CLB em geral (D-032).
- **Máquina [VIGENTE]:** o validador e o GitHub Actions além dele e das buscas do piloto: a rotina diária sem IA, as buscas das fontes automatizadas e a junção pelo portão (§5.1, §5.5); a rotina do Claude, com IA, já na fase 1, depois do teste e da aprovação de cada habilidade (D-032, D-050).
- **Ferramenta [VIGENTE]:** o kit de fonte primária para educadores, feito como teste no fim do piloto, sem publicar (§5.9; D-032). **Lugar:** UF, município, localidade e bioma derivado (§5.7). **Admissão:** as portas escritas no §5.4; o relato de contribuinte espera a fase 2.
- [PROPOSTA] **Jurídico** com regras fixas por script (Passo 1). **Legado** como ambiente (Passo 3; a regra de entrada é a D-024).
- **Dados em 4D desde o início** [PROPOSTA]: cada elemento de prática nasce com X, Y, Z e W (§5.7).

**Fase 2, depois de medir as horas reais [PROPOSTA]:** contribuições externas e os degraus 2 e 3 do §5.4; mutirão, bola de neve, relatório do funil, Wikidata e fichas de acesso das demais fontes (§5.2, §5.3); mapa, território e região cultural (§5.7); outros grupos e ferramentas (§5.9); exportações para SKOS, TBX e PROV (um padrão para registrar a procedência de um dado: de onde veio e por que passos passou), com os campos já compatíveis desde a fase 1 (§6).

**Gatilho** (a condição que abre a fase 2) [PROPOSTA]: as três condições juntas:
1. o caso-piloto foi do bruto à ficha com a trilha completa;
2. as horas reais de 4 semanas couberam em 1 a 3 h;
3. as decisões do degrau 2 do §5.4 (licença, aviso de privacidade, canal com o titular) estão tomadas.

**Revisão de essencialidade [VIGENTE] (D-025):** depois das coletas e verificações da fase 1, as regras jurídicas, de colaboração e de organização são revistas, e fica só o essencial para a biblioteca existir: uma biblioteca informativa com proposições, não uma réplica da legislação. Nenhuma obrigação legal é desprezada, e cada barreira traz o porquê e o caminho assistido. O grafo 4D fica fora dessa revisão.

### Passo 0 — Fundação e uma proteção urgente
- **Estado:** feito e testado, segundo Vicente. Se o compartilhamento do Drive foi de fato revisto não foi conferido nesta execução (§3.4).
- **Ações que ficam com Vicente, sem IA (D-024):**
  - arquivar a implantação "App da Web" do Apps Script (a publicação do script como página, que pode ler as planilhas restritas; Implantar > Gerenciar implantações);
  - despublicar o Google Site, que não é aproveitado.

### Passo 1 — Caso-piloto, harness e testes de modelos
- **Já existe [VIGENTE] (D-029, D-060):** os agentes, as habilidades e o harness ficam em `.claude/`, operados pelo Claude Code e pelo Antigravity, um de cada vez, sem espelho em outra pasta. São 8 agentes (arquivista, auditor, avaliador, campo-de-acao, curador, juridico, rastreador, redator) e 16 habilidades, com a registrar-melhoria (K-103), a planejar-aulas e a verificar-fundacao entre as novas; o agente de melhorias é do K-006 (D-036). O inventário certo é o da pasta, que `scripts/levantar_habilidades.py` lê.
- **Lições de harness [VIGENTE]** (aprendidas no piloto): o log tem a lista exata de campos do seu esquema; o número oficial de tokens é o que o Agent devolve; agente novo só passa a valer numa sessão nova; o teto de chamadas se conta como o harness conta; e o tipo de agente fica preso ao harness em que foi criado.
- **Começou por:** o **caso-piloto**, a cajuína, a partir do caju, o insumo (D-031), levada do bruto à ficha para medir e testar tudo antes de crescer. As fontes decidiram quais adaptadores nasceram primeiro (§5.3).
- **Entregas:**
  - os contratos de dados do §6 como arquivos em `esquemas/`, a começar pelo Termo (princípio 2), Proposição, Evidência, Fonte e Falta;
  - os pares de exemplo reais do caso-piloto para as habilidades da rodada B;
  - o **Jurídico** [PROPOSTA no formato; o papel é VIGENTE, D-020]: regras fixas por script para os casos óbvios (licença, pessoa identificável, dado pessoal, possível conhecimento tradicional, substância controlada), para não depender só da percepção do agente; e os **guias de liberação assistidos** (D-025), em ordem de provável uso: cadastro no SisGen e consentimento prévio informado (Lei 13.123); licença de uso de texto, imagem e áudio de terceiros (Lei 9.610); termo de consentimento e atendimento ao titular (LGPD); pedido de registro de bem imaterial no IPHAN (Passo 9). Cada guia diz por que está barrado, o que destravaria, o passo a passo com os documentos e o estado do caminho. O agente orienta e prepara, e nunca autoriza nem protocola em nome de Vicente. Um guia só é publicado depois de os formulários e prazos serem conferidos no portal oficial.
  - as respostas que travavam contratos: a escala de valências e a unidade da ficha. As duas estão respondidas: a valência mede lastro, trecho localizado e voz, e a ficha é da CLB pelo termo (D-039); os números seguem como valores provisórios do registro, que a execução usa e segue (D-034, D-038).
- **Modelos [VIGENTE] (D-027):** a execução roda em Opus 5.5 com esforço médio e harness, sem ultracode, e os subagentes em Sonnet 5.5 alto, sugestão apoiada em medições; depois, os modelos por tarefa são escolhidos por teste, e esta versão não fixa modelo-alvo. A D-027 se lê como o registro da configuração da v0.2; a configuração de cada frente é a do K-002, e a da operação, a da D-050 (o desenvolvimento em esforço médio, sem ultracode).
- **Testes de modelos** [PROPOSTA]: cada habilidade roda nos modelos candidatos sobre os pares de exemplo reais; fica o mais barato que passar nos validadores. Se falhar, reforça-se o harness primeiro; só se não bastar, sobe-se de modelo. Hipóteses de partida, não decididas: Sonnet 5.5 alto para ajustes e Haiku 5.5 para rotinas. Antes de executar, o agente diz qual é o modelo indicado; se a sessão estiver em outro, avisa e para.
- **Logs:** cada agente grava um registro por execução (`scripts/registrar_log.py`, `trilhas/logs/`), sem dado pessoal: modelo, habilidade, versão do harness, entrada, o que foi aceito, descartado ou posto em quarentena e por quê, tokens, tempo e erros.
- **Custos:** são **medidos** no caso-piloto, não estimados antes de executar (P96, pedido 96 de Vicente, Anexo A; buscar `#### P96`).
- **Pronto quando:** cada habilidade usada no caso-piloto passa nos validadores com os pares reais, no modelo escolhido por teste; o custo medido de cada uma está nos logs; as regras fixas do Jurídico reprovam os casos de teste; e Vicente aprova.
- **Honra:** P16, P36, P37, P38, P42, P62, P96.

### Passo 2 — Casa e esqueleto
- **Já feito (Blocos 1 e 2.5):** o repositório público `Indalt/cultura-liquida`, sincronizado (D-021); o `.gitignore` com `legado/` e tudo o que tiver dado pessoal (§5.1); o ambiente `.venv` com o Python real (o `python` do PATH, no Windows, é um atalho da Microsoft Store) e o `requirements.txt`; os esquemas de log, conferência, Falta, guia de liberação, achado e decisão; os scripts de validação, de busca de dado pessoal, de comparação dos anexos e de log.
- **Falta entregar:**
  - o validador mecânico das fichas, Proposições e Evidências, sobre os contratos do Passo 1, rodado antes de cada commit (rodar a cada envio pelo GitHub Actions entra no Passo 4);
  - o README para humanos;
  - o **teste de reconstituição** (princípio 11): uma sessão nova, só com o repositório, retoma o trabalho do ponto salvo;
  - **sem cópia do Apps Script:** ele deixou de ser agendador (§5.5) e o site não é aproveitado (D-024).
- **Estrutura** (as pastas marcadas nascem no passo em que entram):

```
Cultura Líquida/
  00_Fundacao_Cultura_Liquida.md   este documento
  AGENTS.md  CLAUDE.md             resumo para as sessões de IA
  .claude/agents/  .claude/skills/ agentes e habilidades (D-029)
  esquemas/                        contratos de dados
  scripts/                         validador e rotinas, sem cópia do Apps Script
  testes/                          relatórios dos testes dos validadores
  trilhas/  trilhas/logs/          diário, checklist, conferências e logs
  legado/                          exportação do Drive, só leitura, fora do Git
  ambientes/  entrada/  acervo/  grafo/  campo_de_acao/   nasceram no piloto
  [PROPOSTA] site/                 o wiki publicado (Passo 6); no piloto, o wiki gerado fica na máquina
```

O layout das pastas, a pasta temporária fora do Git (onde o script lê o texto integral das fontes) e a tradução das Consultas (`ambientes/traducao-consultas.json`) seguem o registro de valores provisórios e o mapa de custódia do §5.1.

- **Pronto quando:** uma ficha e uma Proposição de exemplo passam no validador, um exemplo com erro é reprovado, e o teste de reconstituição passa.

### Passo 3 — Legado como ambiente, com verificação
- **Regra [VIGENTE] (D-024):** só entra no acervo o que for verificável e condizente com as regras novas; o resto não se apaga e fica no Drive e em `legado/`, só leitura; o site não é aproveitado. Tratar o legado como mais um ambiente é [PROPOSTA] (§5.2).
- **Antes de começar:** o legado já está em `legado/` (§3.5): o Drive exportou os Docs em .docx, sem as planilhas com dados pessoais, que ficam no Drive; a conversão para texto é feita por script na Etapa A.
- **Etapa A, por script e sem IA:** inventariar 100% do legado e reconciliar 45 verbetes × 69 bebidas; testar todos os links (abrem? há cópia arquivada?); separar os termos e as fontes citadas.
- **Etapa B, com IA** [PROPOSTA]: verificar se o texto é sustentado pela fonte numa amostra sorteada, com semente registrada, lida pelo auditor depois dos scripts e fora da cota de Vicente (D-037, D-038; §11). O restante recebe o selo `NAO_VERIFICADO` até haver orçamento.
- **Semear:** os termos do legado entram como **candidatos**, que servem de busca até ganharem abonação (§3.3); as fontes citadas entram no Registro de Ambientes.
- Recuperar no legado a régua de 4 filtros da P14 (resposta seg.10).
- Nada é descartado: o que não se verifica fica em quarentena, com o motivo.
- **Pronto quando:** um relatório calculado mostra quantos itens há, quantos links abrem e, na amostra, quantos sustentam o texto e quantos ficaram em quarentena, e por quê.
- **Honra:** P42, P85–P87, P90–P93, P97.

### Passo 4 — Ambientes, monitoramento e caixa de entrada
- **Precondições:** antes de abrir qualquer canal de pessoas, os guias do Jurídico (Passo 1) e o termo de consentimento (LGPD) com licença de quem contribui e aviso de privacidade, que são os deveres do degrau 2 (§5.4); a política de cópias arquivadas (Lei 9.610) também passa pelo Jurídico.
- **Fase 1 [VIGENTE desde o piloto]:** Registro de Ambientes (69 em `ambientes/`, Anexo E), fichas de acesso testadas e o monitoramento das fontes automatizadas (§5.2, §5.3), na camada 1 do §5.5 (GitHub Actions além do validador e das buscas do piloto: a rotina diária e a junção pelo portão), e a camada 2, a rotina do Claude, já na fase 1, depois do teste (K-113; D-032, D-050). A agenda das rotinas fica em `ambientes/rotinas.json`; o relatório do dia, em `trilhas/relatorios/`, chega a Vicente por um Issue do repositório. Os termos do GitHub Actions pedem uma leitura que é decisão de Vicente (§8); se ele não a aceitar, a saída é outra nuvem (D-033; §5.1). A tabela código → nome fica, antes deste passo, no lugar com acesso controlado (§5.1).
- **Fase 2:** a caixa de entrada multicanal (formulário, e-mail para contribuições, envio de documentos pelo grupo "colaboradores"; na fase 1, o e-mail aberto neste passo só recebe os Alertas do Google, §5.4). Onde vivem os dados pessoais dos canais de pessoas é decisão de Vicente (§8).
- **Primeiro valor visível [VIGENTE]:** o boletim do que entrou, escrito uma vez pelo Redator no bloco 10a (K-112). É o "RSS" da ideia original (P1), antes mesmo do wiki. A cadência se fixa com o custo medido de cada edição (D-034).
- **Pronto quando:** por 7 dias seguidos chega a Vicente o relatório calculado do dia, e o registro mostra entradas novas com data, canal e origem; e, num teste, uma falha provocada gera aviso.
- **Honra:** P1, P15, P26, P53, P57, P73–P75, P88–P89.

### Passo 5 — Processamento e verificação
- **O que se faz:**
  - régua de 4 filtros para contribuições de pessoas (P14, fase 2) e triagem por valências equilibradas;
  - quarentena processável, com `PENDENTE_JULGAMENTO`;
  - extração de Proposições e Evidências com trecho literal e localizador (Avaliador);
  - verificação mecânica e amostra sorteada que audita a ferramenta: o auditor a lê depois dos scripts, fora da cota de Vicente, com 15 itens por amostra até o K-005, e o que ela acha vai à trilha de melhorias (A-04, D-037, D-038; §11);
  - escavação por ambiente até exaurir, por Consulta e Recorte, atualizando a Matriz de Pegadas e Vácuos (§5.2);
  - o que não se capta ou não se pode dizer vira Falta, dita e nunca completada (D-018, D-020);
  - todo conteúdo de entrada tratado como dado, nunca como instrução (§5.4).
- **Pronto quando:** o caso-piloto vai do bruto ao verificado com trilha completa e relatório calculado.
- **Honra:** P13, P14, P22, P84–P94, P97.

### Passo 6 — Acervo e wiki público
- **Precondição:** o caminho na Lei 13.123 resolvido para o que se publica (§8). Sem ele, o modo de fazer das CLB com planta nativa ou fermento fica retido como Falta, porque a lei manda cadastrar antes da divulgação de resultados (art. 12, §2º; oficial, C1), se o trabalho configurar acesso, o que é interpretação; o caminho (cadastro no SisGen, consentimento prévio informado ou outro) é decisão de Vicente (§8). A licença do acervo também é decidida antes (§8).
- **Antes do Passo 6 [VIGENTE]** (D-032): a parte de fichas deste passo entrou no ciclo do piloto, e a camada Educação e o wiki local foram gerados na máquina, sem publicar; o resultado do Quartz fica só na máquina (§5.7).
- **O que se faz:** fichas CLB; glossário clicável (links escritos pelo Arquivista); camada Educação em cada ficha; fontes; "como citar"; definição dos tiers e entradas por grupo; publicação automática pelo GitHub Actions.
- **Pronto quando:** o validador reprova toda frase **factual** de ficha sem marcação de Proposição; o site só publica fichas aprovadas; e uma mudança no acervo aparece no site sem intervenção manual.
- **Honra:** P9, P11, P46, P61, P65, P66.

### Passo 7 — Grafo 4D paraconsistente e visualizações
- **O que se faz** [PROPOSTA] (fora da revisão de essencialidade, D-025):
  - grafo derivado dos dados 4D que nascem na fase 1, com a anotação (μ, λ) calculada por script (§5.7);
  - vistas geradas primeiro como páginas e tabelas: matriz X×Y com vácuos, linha do tempo Z, filtros W e rede de nomes;
  - a primeira vista navegável pode vir antes, já na fase 1, com os dados do caso-piloto: depende da pergunta de pesquisa de Vicente (§10);
  - a vista 4D precisa de componente próprio, porque o Quartz mostra só ligações entre notas (§5.7);
  - clique da ficha ao grafo e de volta (P11).
- **Pronto quando:** duas Proposições em tensão aparecem juntas, cada uma com sua Evidência; a célula X×Y sem nenhuma Evidência verificada aparece como "não observada", e só vira Falta ou vácuo com indício; e o clique leva da ficha ao grafo e de volta.
- **Honra:** P7, P8, P10, P11, P27–P29, P83.

### Passo 8 — Ilustrações técnicas
- **Pronto quando:** cada ilustração diz de onde veio e foi conferida contra a ficha.

### Passo 9 — Campo de ação, sob demanda
- **Salvaguarda e política:** dentro da moldura legal brasileira (Anexo C).
  - O registro de um bem imaterial no IPHAN segue o Decreto 3.551/2000 e a Resolução IPHAN 001/2006. Que a anuência dos detentores conste do art. 4º, VII, da resolução não foi conferido: só apareceu num resumo de busca, de página não aberta (Anexo C, C.3); conferir no texto oficial antes de qualquer dossiê.
  - O pedido de registro volta como **guia assistido** do Jurídico (Passo 1), com revisão de profissional habilitado.
  - CLB que envolvem substâncias controladas (ex.: o vinho de jurema e a DMT, na Lista F2 da Portaria SVS/MS 344/1998; secundária (13/10), a conferir) pedem análise jurídica própria antes de se publicar o modo de fazer. A Resolução CONAD 1/2010 trata da ayahuasca, não da jurema.
- **Educação:** já está no wiki (Passo 6).
- **Pedagogia:** na fase 1, o kit de fonte primária, feito como teste no fim do piloto, sem publicar (K-114; §5.9); o programa de aulas da CLB, pela habilidade planejar-aulas, com o conteúdo das fichas e um material fechado (D-063, D-064; §5.9) [PROPOSTA: alinhar à LDB, art. 26-A, e à BNCC; Anexo C].
- **Tecnologia comunitária:** quando uma CLB causar problemas a quem a realiza, um aviso pedindo mais pesquisa, sem apagamento nem discriminação. [PENDENTE] Cartilha de biossegurança quando o risco já estiver verificado (§10, pergunta 13).
- A estrutura dos campos está aberta a melhoria (13/10). Os 5 documentos do legado entram como rascunhos a revisar.
- O que for jurídico ou sanitário passa por revisão de profissional habilitado antes de circular.
- **Pronto quando:** um pedido real gera um rascunho com fontes, revisado por Vicente e, quando for o caso, por profissional habilitado.
- **Honra:** P17, P30, P56; 13/10.

### Passo 10 — Governança contínua
- **A governança é a frente de planejamento [VIGENTE]** (D-036): o quadro, o backlog e as rodadas de planejamento, cada uma com o seu teto (§11). O que surge se anota sem explorar e entra num sprint só quando impede um objetivo (D-035, D-062).
- Registro de Decisões em dia, pela essência confirmada (§0).
- Revisão de essencialidade depois da fase 1 (D-025) e revisão periódica dos tiers.
- Devolutiva a quem contribui (fase 2).
- Auditoria periódica: mecânica, por verificador com harness diferente e pela amostra sorteada, que audita a ferramenta e leva o que acha à trilha de melhorias (D-026, D-037, D-038). No fim de cada sprint, a Antigravity audita: aponta, quem fez não corrige sem reflexão, e pontua-se até o acordo (D-062).
- Inclusão de novos ambientes; expansões adiadas (WhatsApp, áudios; D-009).
- **Pronto quando** (contínuo): um checklist mensal é cumprido por 2 meses seguidos. A v0.2 falava em "5 itens" sem listá-los; a lista é esta, e muda pela frente de planejamento: (1) o Registro de Decisões e o §9 em dia; (2) a suíte de testes passando, sem caso mudado sem confirmação (D-059); (3) o relatório do dia chegando, sem falha sem aviso; (4) a amostra sorteada lida e o que ela achou na trilha de melhorias; (5) os tetos das frentes medidos e dentro do limite (§11).

---

## 8. Decisões pendentes

A execução não para para aprovar o que já foi decidido (D-028): para só diante de decisão nova, da regra de orçamento, de bloqueio que só Vicente resolve ou de conflito com decisão vigente. Aqui fica só o que trava, cada item com o padrão que vale enquanto não se decide (D-034); o que só vale para publicar fica no bloco abaixo, porque não trava a fase 1 (D-032).

**O que trava:**

| Decisão | O que trava | Padrão enquanto não se decide | Quando |
|---|---|---|---|
| A liberação da IA em escala [ABERTO da D-058] | a primeira execução em escala da operação | a operação segue com a rotina diária sem IA e a rotina com IA nos tetos da D-050; decide-se depois do sprint em curso e da auditoria (D-062) | depois do sprint em curso |
| Leitura dos termos do GitHub Actions | onde as rotinas rodam | a rotina roda no GitHub com a leitura proposta registrada (§5.5); se Vicente não a aceitar, ou se o GitHub disser que a coleta está fora dos termos, outra nuvem abriga as rotinas (D-033) | ao ligar uma rotina nova |
| Onde vivem os dados pessoais dos canais de pessoas; consulta jurídica pontual antes do primeiro contribuinte | as contribuições externas (deveres do degrau 2, §5.4) | a fase 1 não recebe contribuições externas (D-026) | fase 2 |
| Régua de 4 filtros (P14) | a triagem das contribuições de pessoas | recuperar no legado (resposta seg.10) quando a fase 2 abrir | Passo 3 e fase 2 |
| P48 para entrevistas feitas pelo projeto | a porta das entrevistas e da observação de campo | a porta fica fechada (§5.4); entrevista é áudio (D-009) | fase 2 |
| Modo de expor a ferramenta a quem lê [ABERTO] | a forma do wiki publicado | pensar a partir do conteúdo produzido (fichas da cajuína), já que o site antigo não é aproveitado (D-024); começa por compreender (§10) | antes do Passo 6 |
| Gerador do wiki e componente da vista 4D | a publicação e a vista 4D | Quartz [PENDENTE], só com recursos nativos e só na máquina; a vista 4D pede componente próprio (§5.7) | Passos 6 e 7 |
| Grupos (tiers) | o que cada grupo vê primeiro | começar com educadores (§5.9) | Passo 6 |
| Papel da cartilha de biossegurança | o aviso de tecnologia comunitária com risco verificado | a ficha mostra a Falta "risco sanitário não verificado" e o link do órgão oficial (§5.9; §10) | Passo 9 |
| Forma jurídica do projeto | quem responde | Vicente, pessoa natural (D-026) | se o projeto ganhar uma organização |

**Só para publicar** (não trava a fase 1; D-032, D-042):

| Decisão | O que está em jogo | Quando |
|---|---|---|
| **Caminho na Lei 13.123:** cadastro no SisGen (o sistema federal de cadastro de acesso ao patrimônio genético e ao conhecimento tradicional associado), consentimento prévio informado, consulta ao CGen (o conselho que gere esse patrimônio; os artigos da Res. CGen 47/2025 e uma eventual consulta voluntária: não conferido) ou nenhum por ora | **bloqueia publicar** (o kit e o wiki), não a fase 1 (§5.4); para a cajuína, a leitura de Vicente já está dada (D-047) | antes do Passo 6 |
| Enquadramento (pesquisa ou documentação cultural independente) | se a Res. CNS 510/2016 alcança o projeto (§5.4) | antes do Passo 6 |
| Licença do acervo | em camadas; uso comercial ou não (§5.4) | antes do Passo 6 |

**Decisões que nascem de perguntas do §10:** a pergunta de pesquisa do grafo, o critério de revisionismo e W e etnografia, que agora são insumos para reavaliar o plano (§10).

**Resolvidas desde a v0.1:** formato e local dos agentes (D-029, D-060); onde fica o repositório (D-021); tratamento do Drive (D-024); quem trabalha na fase 1 e quem responde (D-026).

**Resolvidas desde a v0.2:** o caso-piloto, a cajuína (D-031), encerrado nela (D-061); a unidade da ficha, a CLB pelo termo (D-039); a escala de valências, que mede lastro, trecho localizado e voz (D-039), com os números no registro (D-038); o tamanho do lote e o papel da cota (D-037, D-038); as camadas de execução, já no piloto (D-032, D-048, D-050); o teto das rotinas, o da ferramenta (D-050); o orçamento do sistema, por frente (§11; D-023, D-040, D-050); até onde o Git público é publicação, a F-0003, liberada com condições (§5.4; D-043, D-065); e o modo de produzir a ilustração, já escrito no §5.8 (desenho técnico a partir das etapas da ficha).

---

## 9. Registro de Decisões

| ID | Data | Decisão |
|---|---|---|
| D-001 | 13/10/2026 | Construir o novo sistema em paralelo em `C:\Antigravity\Cultura Líquida`. O Drive permanece como está e é fonte a verificar (Passo 3); tratá-lo como legado somente leitura é [PROPOSTA] |
| D-002 | 13/10/2026 | Vicente prevê ("penso eu") que o primeiro trabalho na nova pasta será nos agentes e suas habilidades (Passo 1), em nova sessão |
| D-003 | 13/10/2026 | São princípios: ciência terminológica para termos e booleanos; lógica paraconsistente para o grafo 4D; transparência e rastreabilidade |
| D-004 | 13/10/2026 | Tiers são grupos de interesse, não monetização (pode mudar) |
| D-005 | 13/10/2026 | Campo de ação sob demanda; salvaguarda e política respeitam as leis brasileiras |
| D-006 | 13/10/2026 | Educação fica no wiki de cada CLB; pedagogia é uma ferramenta de planejamento de aulas por CLB ou por conjunto de CLB |
| D-007 | 13/10/2026 | Tecnologia comunitária: quando uma CLB causar problemas a quem a realiza, um aviso para mais pesquisa, nunca apagamento nem discriminação. O papel da cartilha de biossegurança está [PENDENTE] (§10, pergunta 13) |
| D-008 | 13/10/2026 | Infraestrutura simples, sem backend e frontend complexos salvo impossibilidade; fidedigna e segura |
| D-009 | 13/10/2026 | WhatsApp e áudios continuam adiados (P48) |
| D-010 | 13/10/2026 | O wiki é alimentado por RSS criados por nós, nos ambientes pensados e nos que forem descobertos |
| D-011 | 13/10/2026 | Abertura para receber documentação de outras pessoas, de modo fidedigno e seguro |
| D-012 | 13/10/2026 | Entradas processadas por rotinas diárias; alimentação semanal de cada ambiente até ser exaurido |
| D-013 | 13/10/2026 | Caixa de entrada multicanal, aberta a ideias melhores de organização |
| D-014 | 13/10/2026 | Glossário de palavras clicáveis que levam à informação completa, com ilustração de baixa resolução, como um desenho técnico do modo de produzir |
| D-015 | 15–16/10/2026 | A Fundação passa à v0.2, com as melhorias da análise de 15 e 16/10 |
| D-016 | 15–16/10/2026 | Vicente tem de 1 a 3 h por semana para curadoria humana. Os "15" nunca são teto de coleta. A separação em lote de máquina (P94) e cota humana (P84) é [PROPOSTA] |
| D-017 | 15–16/10/2026 | Exemplos ilustram e nunca limitam o trabalho |
| D-018 | 15–16/10/2026 | W é o modo como se entende o que se coleta: a prática comum (conhecimento compartilhado) da região, não a de um indivíduo. É uma episteme própria, mas traduzível, e deve ser tratada como dimensão. O que não foi captado é Falta, dita e nunca completada. O saber comum muda de forma autóctone ou por interação com outras comunidades. O registro próprio de W ("Compreensão local") é [PROPOSTA] |
| D-019 | 15–16/10/2026 | Não julgamos. A fonte contrária não corrige, só documenta; se a fonte corrige, documenta-se a correção. Não é preciso documentar tudo. A prática que atende aos critérios de prática cultural é admitida como evidência e pode ignorar tentativas de revisionismo |
| D-020 | 15–16/10/2026 | O agente Jurídico é de precaução: cria Faltas e nunca autoriza |
| D-021 | 16/10/2026 | GitHub na conta Indalt, sincronizado, com commits de Vicente. O repositório é público: o que entra no Git é publicação aberta, e o legado e os dados pessoais de terceiros continuam fora. A proteção do `main` fica como está, com o dono liberado. Futuro: depois de tudo ajeitado, pensar em fechar o repositório e abrir só para quem Vicente quiser. Google só se for necessário. Considerar a nuvem para buscas e tratamentos com IA, sem compromisso firme |
| D-022 | 15–16/10/2026 | Os critérios de prática cultural vêm da lei: CF art. 216; Convenção da UNESCO de 2003 (Decreto 5.753/2006, art. 2); Decreto 3.551/2000 |
| D-023 | 15–16/10/2026 | Medir e parar antes de acabar, com o estado salvo. Teto provisório de 300 mil tokens por semana em agentes na operação da fase 1 |
| D-024 | 15–16/10/2026 | Do legado, só entra no acervo o que for verificável e condizente com as regras novas. O resto não se apaga: fica como está (Drive e `legado/`, só leitura), o que concilia com o princípio 10. O site não é aproveitado |
| D-025 | 16/10/2026 | As regras valem "de início" e são proporcionais. Depois das coletas e verificações da fase 1, há uma revisão de essencialidade (jurídico, colaboração, organização). Nenhuma obrigação legal é desprezada, e toda barreira jurídica traz o porquê e um caminho de liberação assistido. É uma biblioteca informativa com proposições, não uma réplica da legislação. O grafo 4D fica fora dessa revisão |
| D-026 | 16/10/2026 | Na fase 1 trabalham só Vicente e os agentes, com logs; não há segunda pessoa. A segunda leitura vem do validador, de um verificador com harness diferente e da amostra sorteada. O responsável é Vicente, pessoa natural |
| D-027 | 16/10/2026 | O planejamento rodou em Opus 5.5 com esforço máximo, ultracode e thinking. A execução roda em Opus 5.5 com esforço médio, com harness e sem ultracode, e os subagentes em Sonnet 5.5 alto (sugestão apoiada em medições). Depois, os modelos por tarefa são escolhidos por teste: a v0.2 não fixa modelo-alvo. Harness qualificado |
| D-028 | 16/10/2026 | A execução não para para aprovar o que já foi decidido |
| D-029 | 16/10/2026 | Antes da v0.2, os agentes, suas habilidades e seus harness ficam na pasta do projeto, e a v0.2 é escrita por eles, com logs. Só o Claude Code opera os agentes (pasta `.claude/`, sem espelho `.agents/`). O caso-piloto continua no Passo 1 |
| D-030 | 17/10/2026 | Os logs registram o alcance da ferramenta: o que de fato se olhou e o que ficou de fora. A ferramenta (cada agente ou script e também o projeto inteiro, diante de quem lê o acervo) fala só do que se conseguiu olhar, nunca de tudo o que se conhece, como a ciência preconiza |
| D-031 | 17/10/2026 | O caso-piloto do Passo 1 é a cajuína. O trabalho começa pelo caju, o insumo |
| D-032 | 17/10/2026 | O caso-piloto é realista, mas é teste: tudo o que foi desenvolvido é usado por completo, em cada conversa de trabalho e em cada rotina automática. As rotinas servem para encontrar CLB, todas, e não para trabalhar numa só; o piloto leva uma CLB de ponta a ponta. Piloto não é publicação: não se problematiza agora o que só vale para publicar |
| D-033 | 17/10/2026 | O GitHub fica como repositório. Se ele impedir abrigar a ferramenta com o potencial pretendido (rotinas, buscas, tratamento com IA), usa-se outra solução em nuvem para isso |
| D-034 | 17/10/2026 | Modo de trabalhar: depois do plano executado, não se pergunta o que o plano responde; o que restar diz aonde se quer chegar e é insumo para reavaliar o plano. Onde a Fundação permite valor provisório, a execução usa o valor e segue |
| D-035 | 18/10/2026 | Finalizar a v0.2 é construir e testar no piloto a ferramenta que ela descreve. Durante a execução não se escreve versão nova da Fundação; a versão nova é da sessão de planejamento de melhorias, e o que surgir no meio da execução não se explora: anota-se para essa sessão. Uma tarefa por vez, terminada antes da próxima |
| D-036 | 21/10/2026 | O projeto se organiza em três frentes: planejamento de melhorias (sessões curtas e periódicas que leem a memória em arquivos, com ferramentas e teto próprios), desenvolvimento (sessões na IDE, um cartão por vez) e operação (a ferramenta trabalha por rotinas, sem depender de sessões, e Vicente acompanha sem a IDE). As três seguem o quadro kanban, e cada sessão leva um cartão até Concluído |
| D-037 | 21/10/2026 | É uma base de conhecimento, e ela não passa por revisão de rotina. A revisão humana só acontece quando uma dimensão acusa conflito sobre o que está na base ou quando uma Falta jurídica pede liberação. A amostra sorteada audita a ferramenta, não a base. Quem olha a base pode sugerir CLB novas ou mais conhecimento, e as buscas também percebem essas sugestões; as diretrizes de admissão seguem valendo |
| D-038 | 22/10/2026 | Regra-mãe: a ferramenta decide os itens pela regra; Vicente decide as regras. Vicente aprova os padrões do K-003 (a amostra, a quarentena, a CLB nova vinda de Entrada, a junção das ramificações das rotinas) e as leituras propostas; no cartão de conflito, Vicente confere a leitura, nunca a prática; o que sustenta aviso, saúde ou política passa todo pelo auditor. A estrutura fica fixada (estados do modelo, a versão da regra gravada em toda decisão automática, quem propõe não aprova, com o papel trocável), e os números são provisórios até o K-005 |
| D-039 | 22/10/2026 | A CLB se identifica pelo termo enquanto ele não for ambíguo; lugares, grupos e períodos são dados que as fontes mostram, e um termo ambíguo se desdobra em mais de uma CLB. Nenhuma fonte é verdade única, nem a institucional, e a valência mede lastro, trecho localizado e voz. No piloto, todas as situações da cajuína fazem parte dele, e só CLB de outro termo nasce candidata, num único cartão de lista |
| D-040 | 23/10/2026 | O ritmo se mede em pontos percentuais (pp) do limite semanal da conta: o projeto usa até 60 pp por semana, somadas as três frentes; o desenvolvimento, até 50 pp; o planejamento, o resto; e a conta nunca passa de 90%. A guarda passa a ser não perder trabalho, com commit e push a cada lote. Substitui o teto de 300 mil tokens da D-023 |
| D-041 | 23/10/2026 | Na localização do trecho, as palavras de negação e de sentido contrário têm de bater exatamente, e a tolerância vale só para OCR e grafia. Em μ e λ só conta a Evidência com trecho localizado e leitura fiel; cada linhagem conta uma vez, e a que tem Evidência a favor e divergente vira tensão interna sinalizada. As regras têm versão e recalculam por script |
| D-042 | 24/10/2026 | O juridico reflete antes de agir. Ler, localizar e linkar informação pública e acessível, e citar trecho curto com autor e origem, não gera Falta: é regra de precaução de Vicente, não parecer de licitude. A Falta fica para o que a regra aponta, e cada uma diz se barra agora ou só a publicação |
| D-043 | 24/10/2026 | No piloto, o Wayback só registra a captura que já existe; nenhuma captura nova é pedida. A fonte sem captura fica com link, trecho, hash e data, e a Falta "sem cópia arquivada". Para o repositório público vale o padrão da F-0003: links, localizadores, citações curtas, fatos e metadados |
| D-044 | 24/10/2026 | A fonte na via humana por bloqueio de robô pode passar a um adaptador quando o juridico confere que os termos de uso não proíbem o acesso automatizado e um teste mostra um host oficial do mesmo serviço sem desafio. Não se resolve desafio, não se esconde que é robô e se para no primeiro desafio |
| D-045 | 24/10/2026 | A guarda das Entradas em escala tem três camadas: a pegada compacta de todo item visto; a Entrada de trabalho só do que passa na pré-triagem por regra, sem IA, ou fica em quarentena; e o bruto fora do Git. Um arquivo por Recorte e alarme de tamanho |
| D-046 | 26/10/2026 | O planejamento decide com tudo reunido: os cartões novos nascem numa reunião só, ao fim do desenvolvimento do piloto, com os insumos guardados e o relatório do piloto; até lá, o que surge só se anota |
| D-047 | 30/10/2026 | Leitura de Vicente sobre a cajuína diante da Lei 13.123: as fontes mostram o saber como público e difundido, sem atribuí-lo hoje a detentores; por isso, não é tratado como conhecimento tradicional associado, e o trabalho, que não pesquisa o patrimônio genético do caju, não é tratado como acesso |
| D-048 | 30/10/2026 | As rotinas sem IA rodam todo dia, numa nuvem (hoje, o GitHub), sem depender das sessões. Cada fonte é consultada no ritmo que aceita e que rende novidade, e a rotina só grava quando há novidade. A ferramenta junta o que as rotinas gravaram quando as checagens passam, e Vicente acompanha pelo relatório do dia. O Internet Archive serve só para consulta, sem cadastro |
| D-049 | 05/11/2026 | Até haver financiamento, o projeto não acessa as fontes que pedem intervenção humana para o acesso, como o cadastro; as rotinas configuram só o que é público, gratuito e aberto aos robôs. O que fica sem acesso não se descarta: é passo para melhoria |
| D-050 | 05/11/2026 | A IA da operação é a rotina do Claude Code, na assinatura de Vicente. A ferramenta usa no máximo 20% do limite semanal da conta e 50% de cada janela de 5 horas, e se custar mais o trabalho é calibrado até caber. A rotina com IA roda às quintas |
| D-051 | 08/11/2026 | O K-115 roda antes de o K-112 fechar, desde que isso não implique nos outros cartões |
| D-052 | 08/11/2026 | O K-112 não encurta os 7 dias e fecha com as fontes automatizadas até lá; as outras ficam documentadas, sem segurar o cartão |
| D-053 | 12/11/2026 | O K-115 fica completo, com as onze habilidades, dividido em três cartões: K-115a (avaliador, arquivista e triagem jurídica), K-115b (juridico e rastreador) e K-115c (auditor, redator e o fecho) |
| D-054 | 13/11/2026 | A IA das rotinas passa a ser a API do Gemini, com a chave de Vicente, e o Claude fica para a construção e a manutenção; o teto é de 1 milhão de tokens de entrada e 2 milhões de saída por semana |
| D-055 | 13/11/2026 | A chave do Gemini está no nível gratuito; a parte de raciocínio avançado fica com o Claude, numa rotina em que primeiro o Gemini propõe, depois o Claude faz a segunda leitura, e então o portão decide |
| D-056 | 14/11/2026 | O piloto se entrega com o kit (K-114) e o relatório (K-116); o K-125, o K-115b e o K-115c ficam estacionados, com o estado salvo. Até haver financiamento, a IA da operação é a rotina do Claude do K-113, nos tetos da D-050; o rigor fica como está |
| D-057 | 20/11/2026 | Terminava o piloto com três CLB além da cajuína, já achadas pela regra. Substituída pela D-061: o piloto encerra na cajuína, e as outras CLB ficam candidatas. Fica aqui como registro histórico |
| D-058 | 20/11/2026 | Na correção da ferramenta, a lista do que foi anotado se limpa antes de virar fila: sai o repetido e o que não é problema de fato. Só com a lista limpa se monta a fila, e só depois a ferramenta é liberada para as automatizações em escala [ABERTO: decide-se depois do sprint em curso e da auditoria, D-062] |
| D-059 | 20/11/2026 | Limpar e arrumar a ferramenta é o primeiro passo da correção: fica o que serve à forma final, pelo caminho mais simples. A limpeza tem lista fechada e hora de parar, e nenhum conserto cria problema novo. Quando uma mudança faz um teste deixar de passar, ela só entra depois de verificada e confirmada |
| D-060 | 24/11/2026 | O Antigravity e o Claude Code operam o projeto de forma estritamente sequencial, um por vez, lendo o `AGENTS.md` e os agentes e habilidades de `.claude/`, sem espelho em outra pasta; passam o bastão por registro explícito |
| D-061 | 26/11/2026 | O piloto se encerra na cajuína entregue em 14/11, e o coletado de outras CLB fica como candidatas (substitui a D-057). Exemplos e linguagem ilustrativa ficam só no texto explicativo e nunca entram no sistema, nos códigos, nas listas, nas ferramentas, nos valores, nos testes nem no escopo. Assentam-se os fundamentos do sistema (§2.1) |
| D-062 | 27/11/2026 | Não existe fim da linha: a ferramenta funciona com rigor sem esperar o fim das pendências. Nomes: módulo (o que se acopla ao núcleo), sprint (unidade de trabalho com objetivos, "pronto quando" e prazo), backlog (o que ainda não se fez, isolado e sem se esquecer), versão estável e definição de pronto. Fecham-se os três pontos da D-061: o quadro lógico da voz própria se declara nos cinco lugares (§2.2); os vieses estruturais têm página fixa (§2.3) e bloco gerado; no campo de ação basta o carimbo mínimo |
| D-063 | 28/11/2026 | As aulas do campo de ação ensinam a bebida e a ciência com que se conhece a bebida; o sistema não é assunto delas. O agente do campo de ação carrega uma habilidade para cada ação; o kit do professor explica o programa e termina numa aula sobre como ele foi feito com base nas ciências. O que um script pode fazer, o script faz; a IA só escreve a partir de um material fechado |
| D-064 | 03/12/2026 | O tempo da aula é previsão, não cronômetro: a aula leva uma só previsão, a da aula inteira, e os momentos se dividem por assunto. No plano vai só o que é preciso para a aula acontecer. As aulas saem também em HTML e PDF |
| D-065 | 24/12/2026 | A maior parte do trabalho é automatizada, sem participação de pessoas, para evitar erros. O erro que houver é conhecido e acompanhado: o estrutural se conserta antes de seguir, e um item com problema se segura sozinho, sem derrubar a rodada. As questões legais e éticas se resolvem pelas leis e pelas regras do projeto, e documento público de instituição não abre questão. Seguem com Vicente a licença, a publicação do site e o gasto de IA em massa |
| D-066 | 24/12/2026 | O Gemini do Antigravity audita, revisa e dá segunda opinião; quem corrige é o Claude, que confere o retorno antes. O pedido diz o que se entrega, o que se pede, o limite e o que se espera receber, e deixa ao Gemini o modo de chegar às respostas (altera a D-060 só no papel do Gemini) |
| D-067 | 25/12/2026 | A fonte se nomeia e não se julga: quando as fontes divergem, o texto diz quem diz o quê, e uma não anula a outra. A origem das fontes se confere por script, e a quase cópia não conta como fonte: fica só com os metadados. A primeira versão traz só as vozes publicadas por instituições e pela academia, e isso se declara. A IA só recebe pergunta fechada. Os testes não usam IA: neste computador rodam os ligados à mudança, e a suíte inteira roda no GitHub antes de o ramo ir ao `main` (altera a D-059 só nesse ponto). Vale para o sistema inteiro |

Os registros completos de cada decisão, com a diretriz, as palavras conferidas e o que cada uma substitui, estão em `trilhas/decisoes/`. As decisões gravadas depois desta versão valem pelos seus registros até a versão seguinte (§0).

**Como as entradas antigas se leem hoje:** o legado somente leitura da D-001 foi resolvido pela D-024; o "primeiro trabalho" da D-002 foi feito antes da v0.2 (D-029); os "RSS criados por nós" da D-010 se leem pelo modelo monitoramento × escavação (§1); a D-012 se lê pela D-048 (as rotinas rodam todo dia; o "alimentado semanalmente até ser exaurido" deixa de valer) e fica cumprida quando a rotina do piloto rodar o tratamento com IA agendado (§5.5). As horas de curadoria da D-016 se leem pela D-037: a cota humana serve a conflitos, a Faltas jurídicas a liberar e à auditoria da ferramenta, e não à revisão de rotina; a separação entre lote de máquina e cota é valor provisório do registro (D-038). A segunda leitura da D-026 se lê pela D-037 e pela D-038: a amostra sorteada audita a ferramenta, e o auditor lê todo o que sustenta aviso, saúde ou política. A D-027 se lê como o registro da configuração da v0.2; a de cada frente é a do K-002, e a da operação, a da D-050. A proteção do `main` da D-021 se lê pelo §5.1: desde 05/11/2026 ela não exige *pull request*. O teto da D-023 se lê pela D-040 e pela D-050 (§11). O "só o Claude Code opera os agentes" da D-029 se lê pela D-060, e o papel do Gemini na D-060, pela D-066. Onde os testes rodam, na D-059, se lê pela D-067. A D-057 vale só como histórico, substituída pela D-061. O diário de cada sessão fica em `trilhas/`, não aqui.

---

## 10. Perguntas abertas: insumos para reavaliar o plano

Perguntas servem para compreender, nunca para escolher entre opções (acordo 1). Nenhuma trava a execução: cada uma é um insumo para reavaliar o plano e diz aonde quer chegar; os números do piloto a informam, mas não a respondem, porque a resposta é de Vicente (relatório do piloto, `trilhas/2026-11-14_relatorio-piloto/relatorio-piloto.md`, seção 10). As respondidas saíram daqui e ficam, com a resposta, na trilha desta versão (`trilhas/2026-12-14_fundacao-v0.3/`). A numeração da v0.2 foi mantida, para que as referências antigas continuem achando cada pergunta.

| N.º | Pergunta | Aonde quer chegar | O que o piloto mostrou |
|---|---|---|---|
| 1 | Pense numa pessoa concreta abrindo o wiki pela primeira vez: o que ela procura e o que leva embora? | como quem lê encontra, percorre e entende os limites do que lê; volta antes do Passo 6 | sem número: o wiki é local |
| 2 | Que tipo de item, chegando pelo monitoramento, faria você pensar "é exatamente isso"? | calibrar o monitoramento | 2.578 Entradas, 28 extraídas e 6 em quarentena; 22.872 itens vistos nas pegadas |
| 3 | Quando você diz "um determinado local (ambiente)", o que conta como um ambiente para você? | calibrar o Registro de Ambientes | 69 ambientes; 6 na configuração da rotina, 4 ligados |
| 4 | O que "fidedigno e seguro" precisa garantir para quem envia documentação, e para o acervo? | os deveres dos canais de pessoas; volta na fase 2 | quem envia documentação só existe na fase 2 |
| 5 | Quem são hoje os grupos de cada tier, e o que cada grupo mais precisa encontrar? Como você vê hoje a ideia de tiers cumulativos e de um cadastro prévio (P45)? O que "tier mais caro" (P48) queria dizer? | o que cada grupo vê primeiro no wiki; volta no Passo 6 | sem número |
| 7 | Os links de rastreamento do legado serão testados por script no Passo 3 (D-024). O que você notou quando os usava, e quais mais importam para você? | quais links do legado importam; volta no Passo 3 | sem número: o legado ficou fora |
| 8 | Que relação você tem, ou quer ter, com as comunidades que aparecem nas fichas? | a relação com as comunidades antes de publicar ou de contatar | sem número |
| 11 | Os documentos da raiz do Drive (o PDF "além dos bares" e as pesquisas de 2025–2026) são o seu acervo de pesquisa? | saber se esse acervo entra como ambiente no Passo 3 | sem número: o legado ficou fora |
| 12 | *(relida com a D-037)* A base não passa por revisão de rotina, e a coleta não tem teto. Que ritmo de juízo humano faz sentido para os conflitos, as Faltas jurídicas a liberar e a auditoria da ferramenta, diante da separação entre lote de máquina (P94) e cota (P84)? | o tamanho da cota, que é valor provisório do registro (D-038) | Entradas por mês: 1.006 em outubro e 1.572 em novembro; fila em 14/11: 1 cartão e 7 itens que pedem cartão; horas de Vicente não medidas |
| 13 | No princípio 12, o aviso pede mais pesquisa, e a cartilha de biossegurança só vem quando o risco já foi verificado; enquanto não foi, o risco aparece como Falta, dita e não completada. Como você vê essa leitura, e o que nela não corresponde ao que você quis dizer? | saber em que ponto um aviso vira cartilha; volta no Passo 9 | 18 Proposições de risco; 69 que sustentam aviso, saúde ou política; 44 Faltas |
| 14 | Como você imagina a camada Educação de cada ficha em relação aos artefatos do campo de ação, que são feitos sob demanda? | como a Educação conversa com o campo de ação | 1 camada Educação (CL-0001); 1 kit em rascunho |
| 16 | *(respondida em parte: D-023, D-040, D-050, D-056)* Como você quer distribuir o consumo entre as frentes quando a operação ganhar escala? | o teto de manutenção de cada frente (§11) | pelo menos 6.912.130 tokens de agentes (um piso); pp: desenvolvimento 174 medidos, planejamento 39 |
| 17 | Quem reconhece que uma fonte é tentativa de revisionismo, e por que critério, sem julgar a prática (D-019, princípio 3)? Que casos você tem em mente, sabendo que eles ilustram e não limitam? | um critério para reconhecer revisionismo, alimentado pelos casos que a operação achar | sem número |
| 18 | W se ancora na fala de quem pratica (§5.4). Quando uma etnografia descreve uma prática como comum na região, o que ela precisa mostrar para ancorar W? | o que ancora a compreensão local | 10 compreensões locais; 5 Faltas de compreensão local não captada; 88 Evidências na voz de pessoa citada |
| 19 | Que pergunta de pesquisa você gostaria de responder olhando o grafo 4D? | o que decide a primeira vista e o Passo 7 | 72 nós e 24 arestas; a divisão por eixo não foi medida |
| 20 | No princípio 4, o que sustenta decisão (política, saúde, ensino) exige fonte forte, e não há peso por tipo de fonte. O que faz uma fonte ser forte para você nesses casos? | uma régua de força de fonte para os avisos e para o campo de ação | 34 Fontes, todas escritas publicadas, de arquivo ou oficiais |
| 21 | A entrevista feita pelo projeto é áudio e esbarra na P48 (D-009). O que você espera de uma entrevista própria, e em que momento ela faria sentido? | a porta das entrevistas; volta na fase 2 | sem número |
| 22 | Pensando no que as fichas já produziram, e sabendo que o site antigo não é aproveitado (D-024), como quem lê encontra e percorre esse conteúdo? O que essa pessoa precisa ver da própria ferramenta (o que se olhou e o que ficou de fora, D-030) para entender o que lê? | o modo de expor (§8) | Recortes: 418.775 informados e 383.457 vistos; 35 vácuos de busca; 2.566 Entradas sem cópia no Wayback |

**Respondidas, com a resposta na trilha:** a 6 (a unidade da ficha é a CLB pelo termo, D-039); a 9 (de 1 a 3 h por semana de curadoria humana, D-016, com o papel da cota relido pela D-037); a 10 (se a IA saísse de cena, hoje Vicente só confiaria em buscas humanas, também por não conhecer outras ferramentas, D-050); e a 15 (só o Claude Code operava os agentes, D-029, hoje lida pela D-060).

---

## 11. Orçamento e ritmo

**Um teto por frente [VIGENTE] (D-023, D-036, D-040, D-050):** a guarda da D-023 continua (medir e parar antes de acabar, com o estado salvo), mas o teto passa a ser de cada frente, medido em pontos percentuais (pp) do limite semanal da conta da assinatura, lidos por Vicente (D-040):

| Frente | Teto | De onde vem |
|---|---|---|
| O projeto inteiro | até 60 pp por semana, somadas as três frentes; a conta nunca passa de 90% | D-040 |
| Desenvolvimento | até 50 pp por semana; a conversa não para antes do teto, e a guarda é não perder trabalho (commit e push a cada lote) | D-040 |
| Planejamento | o resto dos 60 pp; por rodada, provisoriamente, 300 mil tokens de agentes | D-036, D-040, D-050 |
| Ferramenta (operação) | a partir do fim do K-113, até 20% do limite semanal e 50% de cada janela de 5 h; se custar mais, o trabalho automatizado é calibrado até caber | D-050, D-056 |

Em 14/11, Vicente suspendeu os tetos de 50 e 60 pp e manteve a linha de 90% (relatório do piloto, seção 5.3). O teto de manutenção do desenvolvimento depois do K-113 segue a D-040 até ser fixado. O Gemini só volta à operação com cota paga, por decisão nova (D-056).

**Cota de juízo [VIGENTE] (D-016, D-037):** Vicente tem de 1 a 3 h por semana de curadoria humana. Ela serve aos conflitos, às Faltas jurídicas a liberar e à auditoria da ferramenta pela amostra sorteada, e não à revisão de rotina da base; o tamanho da cota e a separação entre lote de máquina e cota são valores provisórios do registro (D-038; §4).

**Histórico:** o teto de 300 mil tokens por semana em agentes (D-023, substituído pela D-040) e o de 600 mil tokens de subagentes por janela de uso, que valeu só para a escrita da v0.2, ficam como registro. As medidas dos agentes daquela escrita estão em `trilhas/2026-10-16_execucao-v0.2.md`; as de 15/10, no Anexo D.

**Medidas do piloto** (relatório do piloto, seção 5; números de `dados.json`):

| Medida | Valor |
|---|---|
| Tokens de agentes na produção | pelo menos 6.912.130, em 1.130 chamadas (um piso: há consumos sem linha própria) |
| Teste de modelo, à parte | 2.256.949 tokens (Claude 1.413.955; Gemini 842.994) |
| pp por frente (21/10 a 18/11) | desenvolvimento 174 medidos (178 com 4 estimados); planejamento 39; não atribuídos 4 |
| Semana de 12 a 18/10, antes da tabela em pp | 3.352.741 tokens de agentes |

O desenvolvimento passou de 50 pp nas três semanas medidas, com as suspensões dos tetos registradas por Vicente no checklist.

**Ainda não medido:** os tokens da conversa principal (a única medida dela são os pp lidos por Vicente); as horas reais de curadoria (condição 2 do gatilho da fase 2, §7); os minutos do GitHub Actions; o peso de cada modelo no limite da assinatura; o consumo das rotinas com IA em escala.

**Regras de prudência:**
1. O que é repetitivo vira script, sem IA.
2. Um agente por vez, com teto de chamadas declarado; pesquisa web com 15 a 20 chamadas no máximo.
3. Leitura só dos trechos necessários, por `grep -n` e faixas de linhas; nunca este documento ou o legado inteiros.
4. Todo agente grava log, e o consumo medido entra no checklist da frente.
5. Cada sessão termina com o estado salvo: o que foi feito e verificado, o que ficou pendente, commit e push.

---
## Anexo A — Índice P1–P97 (verbatim)

Texto integral, como Vicente o forneceu em 12/10/2026. Só os níveis de título foram ajustados para caber neste documento.

### Perguntas e Respostas — Sistema de Curadoria de Culturas Líquidas Brasileiras

> Documento índice gerado a partir do histórico completo da conversa.
> Cada entrada vincula a pergunta do usuário (verbatim) à sua resposta
> (localizada por segmento do arquivo-fonte, linha de abertura e síntese).
> FASE 1 — CONCEITUAÇÃO DO PLANO

#### P1 — A ideia inicial (RSS de bebidas brasileiras)
"Vamos criar aqui um sistema para condensar todas as informações sobre
bebidas brasileiras, noticias, artigos de jornais, de revistas, redes
sociais, etc como se fosse uma especie de rss... nas pasta do drive é
local onde vao ficar organizados os arquivos necessarios... como essa
ideia pode ser melhor organizada para que ela se torne um texto para
que o gemini spark possa criar e gerenciar essa ferramenta?"
→ Resposta (seg.1): "O aviso sobre o arquivo decorre do fato de que
'Bebidas nativas brasileiras' consta no seu Google Drive como uma
pasta..." — Os quatro eixos: critérios de curadoria anti-algorítmica,
estrutura de pastas, divisão de funções e texto-mestre.

#### P2 — Plano editável antes da execução
"agora vamos comecar a criar um plano que sera editado e concluido, ou
seja, executado, apenas quando estiver decidido que o plano ta pronto"
→ Resposta (seg.2): "Conforme combinado, nenhuma ação operacional será
executada agora..." — Proposta de Plano em 4 Blocos + pontos de ajuste.

#### P3 — Palavras de referência não genéricas
"as palavras de referencias das bebidas nao podem ser genericas. elas
devem carregar o que é descrito para que nao busquemos apenas o que ja
se conhece"
→ Resposta (seg.3): "Essa diretriz é fundamental para o sistema..." —
Metodologia de busca por descritores descritivos e processuais
(superação do viés canônico).

#### P4 — Integrar a lógica ao plano
"me parece bom. entao o plano todo deve ser editado para integrar a logica"
→ Resposta (seg.4): "Abaixo está a versão integral do plano,
reestruturada do início ao fim..." — Plano Mestre com Matriz de
Descoberta (cruzamento vetorial).

#### P5 — Processos conhecidos vs. desconhecidos
"os processos devem ser rigorosamente os que ja sao conhecidos mas nao
podem excluir os que ainda nao sao conhecidos"
→ Resposta: "Essa diretriz define com muita precisão o rigor
metodológico do sistema..." — Modelo Híbrido: Cânone Rigoroso +
Protocolo Aberto para processos emergentes.

#### P6 — Insumos nativos + tradicionalizados
"os ingredientes prioritarios sao os nativos brasileiros, mas nao pode
em hipotese nenhuma descartar o que nao é nativo com ressalva de que se
tornou de uso comum e se integrou na cultura popular se esse for o caso"
→ Resposta: "Essa diretriz resolve com precisão uma questão histórica e
etnobotânica central..." — Princípio da Aculturação e metadados de
status botânico-cultural.

#### P7 — Grafo de conexões
"uma grafo de conexoes a partir das descobertas pode ser algo util e
pode gerar um interesse de interacao de quem vai usar os resultados do
que coletamos"
→ Resposta (seg.5): "A ideia do grafo de conexões enriquece
profundamente o projeto..." — Novo Módulo: Grafo de Relações Culturais
(nós, arestas, navegação por rotas temáticas).

#### P8 — Plano consolidado com grafo de nomes
"ok, agora vamos retornar ao plano completo com as insercoes que
pensamos e incluir no modolo do grafo conecoes apenas de nomes (palavras
e seus contextos)"
→ Resposta (seg.6): "Aqui está a versão completa e consolidada do Plano
Mestre..." — Grafo léxico-contextual puro (coocorrência de palavras).

#### P9 — RSS de glossário vivo com temporalidade
"entao o rss pode resultar de um glossario vivo com temporalidade?
exemplo, desde 1900?"
→ Resposta (seg.7): "Sim, e essa é uma das transformações mais potentes
para esse projeto..." — Eixo Temporal Retrospectivo e Vivo; dupla
marcação temporal; fontes 1900–presente.

#### P10 — Gráfico X, Y, Z
"entao ficaria como se estivesse olhando um grafico x y z para o grafo?"
→ Resposta (em seg.7): "Exatamente. Essa é uma analogia visual e
estrutural perfeita..." — Os 3 eixos: teia cultural (X,Y) + profundidade
temporal (Z).

#### P11 — Wiki com clique para o grafo
"entao o glossario seria como um wiki e a partir do clique levaria para
o grafo em 3d?"
→ Resposta (em seg.7): "Exatamente. Essa é a mecânica de navegação
ideal..." — Circuito Wiki ↔ Grafo bidirecional.

#### P12 — Como seria alimentado
"me parece que sim, mas voltando a um dos pontos centrais. como seria
alimentado?"
→ Resposta (seg.8): "A alimentação do sistema é a engrenagem que conecta
a busca à atualização do Drive, do Wiki e do Grafo 3D..." — Duas portas
de entrada + pipeline de 4 etapas.

#### P13 — Critérios não preenchidos
"quando todos os criterios nao forem preenchidos ao ser alimentados,
como vamos nos comportar?"
→ Resposta (seg.9): "Em projetos de salvaguarda cultural e acervo
histórico, um relato raramente chega completo..." — Matriz de
Governança de Lacunas + "Sala de Fragmentos e Pistas".

#### P14 — Usuário adiciona relato na pasta
"se um usuario qualquer adicionar na pasta sobre relato algum texto ou
algum dado que ele achou, como assimilar? como podemos julgar se sera
assimilado?"
→ Resposta (seg.10): "Para receber contribuições externas..." — Área de
quarentena + régua de julgamento em 4 filtros.

#### P15 — Auto-atualização
"me parece bom. como a ferramenta vai se atualizar ela mesma? teria de
ter um agente com skills apropriadas?"
→ Resposta (seg.11): "Sim, exatamente. Para que o sistema se mantenha
vivo..." — O "Relógio" (rotina agendada) + o "Manual de Operação"
(skill personalizada).

#### P16 — Quantos agentes e quais skills
"quantos agentes temos no plano e quais as suas skills?"
→ Resposta (seg.12): "No desenho do nosso plano, a arquitetura foi
dividida em 4 Agentes Funcionais..." — Rastreador, Avaliador,
Arquivista, Redator + skills de cada um.

#### P17 — Campo de ação (política, técnica, pedagógica)
"campo de acao que pode ser politica, tecnica, metodologica,
organizacao de aulas e etc. talvez tenha ficado pouco claro, me ajude a
pensar"
→ Resposta (seg.25): "Essa pergunta representa a virada mais importante
de todo o projeto..." — 3 campos: Salvaguarda/Incidência, Pedagogia,
Tecnologia Vernacular.

#### P18 — Críticas acadêmicas atuais
"quais os problemas que estao sendo encontrados, as criticas
academicas, para o que se fala sobre cultura alimentar brasileira
atualmente?"
→ Resposta (seg.13): "Essa análise crítica é indispensável..." — 5
críticas: tríade harmônica, fantomas acadêmicos, cientifização
extrativista, gourmetização, higienismo.

#### P19 — Problemas do século passado (1900–2000)
"estes parecem ser pontos atuais, mas e os pontos do seculo passado?
1900 a 2000? o que era visto como problema?"
→ Resposta (seg.14): "Ao longo do século XX (1900 a 2000)..." — 4
períodos: higienismo/racismo científico; esnobismo vs. folclore;
desenvolvimentismo; repressão sanitária.

#### P20 — São fatos verificáveis?
"estes pontos sao fatos verificaveis? a partir de que estudos ou
analises historicas que nao sejam apenas discursivas? atualmente me
parece que as analises sao assim muito discursivas"
→ Resposta (seg.15): "Sua observação é cirúrgica..." — 5 conjuntos de
evidências: manicômios, Josué de Castro, IAA, Lei 5.823/72, Slave Trade
Database.

#### P21 — Integrar ao plano
"voltemos a integrar no plano"
→ Resposta (seg.16): "Abaixo está o Plano Mestre Integrado, reescrito e
integrado..." — Blocos 1–7 com salvaguardas críticas.

#### P22 — Rigor e vestígios
"ainda nao. o rigor é fundamental, mas nos vestigios nao precisa ter
rigor? talvez nao?"
→ Resposta (seg.17): "Essa provocação atinge o ponto mais profundo e
sensível de todo o projeto..." — Duplo padrão: rigor com o poder,
hospitalidade com o vestígio.

#### P23 — Glossário na ciência terminológica
"como o glossario é compreendido na ciencia terminologica?"
→ Resposta (seg.18): "Na Ciência da Terminologia..." — Wüster vs.
Socioterminologia/Cabré/Faulstich; glossário diacrônico.

#### P24 — Lógica de cima para baixo?
"mas nao se pode considerar a logica como algo de cima para baixo. isso
ta considerado?"
→ Resposta (seg.19): "Você tocou na armadilha mais perigosa..." — 4
princípios de baixo para cima; grafo-rizoma.

#### P25 — Falta sistematização
"me parece que falta algo mais de sistematizacao que de criterios que me
parece que o plano esta se tornando"
→ Resposta (seg.20): "Você tem toda a razão. Focamos muito nos
critérios conceituais..." — Arquitetura funcional, schemas de dados,
3 engrenagens, roteiro de implementação.

#### P26 — E-mail e WhatsApp como entradas
"voltemos a integrar o plano completo. poderia ter um modo de
disponibilizar um e-mail e um numero de whatsapp onde a pessoa poderia
mandar o que encontrou ao inves de ter de entrar no google drive?"
→ Resposta (seg.21): "Essa adição é decisiva para a realidade
brasileira..." — Funil multicanal convergindo para 00_Inbox.

#### P27 — Grafo em 4D (epistemologias temporais)
"o 1 parece ter assumido totalmente a epistemologia contemporanea ao
inves de dispor de epistemologias temporais. isso seria um outro modulo
que nos tragia um grafo em 4d ao inves de 3d?"
→ Resposta (seg.22): "Sua observação é de uma precisão filosófica rara
e expôs uma contradição real: o presentismo..." — Eixo W: 5 matrizes
epistêmicas temporais.

#### P28 — X e Y não são espaços semânticos
"x e y nao sao espaços semanticos. sao coordenadas independentes, onde
a divisao foi partida logicamente"
→ Resposta (seg.23): "Você tem toda a razão, e essa correção é
crucial..." — X = Matriz Material; Y = Matriz Operacional (hipercubo
X,Y,Z,W).

#### P29 — Lógica paraconsistente de Newton da Costa
"e seria possivel dentro de grafos tao complexos admitir a logica
parasintetica do newton?"
→ Resposta (seg.24): "Sim, e essa é uma das conexões teóricas mais
brilhantes possíveis..." — Paraconsistência aplicada: quase-verdade,
arestas de tensão, mandioca brava, sagrado/profano.

#### P30 — Integrar o campo de ação ao plano
"vamos integrar ao plano" (campo de ação: política, pedagogia, técnica)
→ Resposta (seg.26): "Aqui está o Plano Mestre Integralmente Integrado,
seguido de uma análise crítica e sistêmica..." — 2 braços: Memória e
Ação; gargalos A–D mapeados.

#### P31 — Elasticidade temporal e auto-atualização
"um modo do sistema/ferramenta se atualizar esta consolidado? e se
quiser incluir mais periodos? e se aparecer dados de outros periodos?"
→ Resposta (seg.27): "Essa é uma dúvida crucial para a longevidade do
sistema..." — Eixo Z elástico, macro-eras dinâmicas, 3 engrenagens.

#### P32 — Consistência e prazo de lançamento
"ainda há consitencia no geral desse plano? todas as etapas sao
alcancaveis? vamos calcular em quanto tempo podemos lancar essa
ferramenta"
→ Resposta (seg.28): "Sendo rigoroso e honesto com o projeto: sim, há
uma consistência interna muito forte..." — Diagnóstico + 4 fases
(4–5 semanas).

#### P33 — Consumo de tokens
"quantos tokens do gemini pro esse sistema pode consumir no geral para
distribuir em trabalhos por dia ou semana?"
→ Resposta (seg.29): "Para dimensionar o consumo com realismo..." —
~25–30 mil/dia; ~180–220 mil/semana; regras de otimização.

#### P34 — Custo com Gemini 3 Pro
"eiu tenho o gemini 3 pro e para construir o sistema, quanto gastamos e
em quanto tempo?"
→ Resposta (seg.30): "Para construir e colocar de pé o núcleo
funcional..." — ~100–135 mil tokens; 2h–2h30; 4 blocos sequenciais.

#### P35 — Comandos únicos por etapa
"nao é possivel planejar melhor e eu te pedir para programar de tempos
em tempos a partir de comandos unicos para que o plano seja
implementado?"
→ Resposta (seg.31): "Sim, com certeza. Essa é a forma mais
profissional, segura e controlada..." — Roteiro modular com 6 comandos.

#### P36 — Construir agentes/skills primeiro
"para isso talvez o agente de atualizacao do sistema talvez tenha de ter
uma skil de analise de consolidacao para ser feita ao fim de cada etapa
do plano? nao seria melhor comecar a construir os agentes e skills para
depois colocar estes em acao de modo coordenado e integrado?"
→ Resposta (seg.32): "Essa mudança de rota é excelente e muito superior
do ponto de vista de engenharia de sistemas..." — Skill de Análise e
Consolidação como checkpoint; Fase A (forja) → Fase B (execução).

#### P37 — Agentes como pastas de habilidades
"criar todos os agentes com as suas skills como se fossem pastas de
habilidades e nao apenas comandos textuais. isso me parece mais acertado
e nao precisa economizar em tokens"
→ Resposta (seg.34): "Todas as habilidades dos agentes foram
construídas e registradas..." — 5 agentes com SKILL.md, references/,
assets/, scripts/.

#### P38 — Plano atualizado + regra de ouro
"sim. podemos começar com isso e depois trazer o plano atualizado com
as camadas todas estruturadas para que os agentes possam trabalhar com
o unico fim de colocar o sistema funcional e de pe sem inventar
solucoes diferente do que esta no plano. para cada dificuldade que um
agente tenha ele nao pode inventar solucao, ele deve recorrer ao plano
e parar quando as dificuldades nao sao superadas"
→ Resposta (seg.33): "A habilidade mestra curador-bebidas-brasileiras
foi criada e registrada com sucesso..." — Plano Mestre Operacional em 5
camadas + Regra de Ouro.

#### P39 — "executar modulo 1"
→ Resposta (seg.35): "O Módulo 1: Fundação Estrutural no Google Drive
foi executado de ponta a ponta..." — Árvore de diretórios + Ficha de
Consolidação 1.

#### P40 — "executar modulo 2"
→ Resposta (seg.37): "O Módulo 2: Carga Inicial e Mineração do Acervo
Existente (Lote Piloto) foi executado com sucesso..." — 15 bebidas no
Feed + 15 verbetes + Consolidação 2.

#### P41 — "ja fizemos o 1 e o 2?"
→ Resposta (seg.40): "Sim, os Módulos 1 e 2 estão 100% concluídos,
auditados e fisicamente gravados..."

#### P42 — Agentes devem estar na pasta (persistência)
"observei que os proprios agentes nao estao na pasta. eles devem estar
na pasta e com as suas subpastas com as suas habilidades disponiveis
para que nao perder contexto. alias, contexto é algo importante. se
apagar o computador preciso que este trabalho seja retomado por
completo sem perder nada do inicio ao fim mesmo que seja aberto por
outro tipo de IA"
→ Resposta (seg.36): "Você tem toda razão, e essa intervenção foi
indispensável..." — Agentes_e_Habilidades/ + MANUAL_DE_RECONSTITUICAO.

#### P43 — "executar modulo 3 com as atualizacoes"
→ Resposta (seg.44): "O Módulo 3: Construção do Grafo 4D e Visualizador
Web Autônomo foi executado com sucesso..." — grafo_dados.json (41 nós,
4 tensões) + visualizador_4d.html em 2 camadas.

#### P44 — Como será o acesso (4 tiers em um link)
"como sera o acesso? a pessoa clica em um link e tera acesso aos 4
tiers?"
→ Resposta (seg.45): "Sim, exatamente. A experiência mais amigável e
eficiente é a pessoa receber um único link central..."

#### P45 — Cadastro prévio por tier
"a pessoa tem de fazer um cadastro ja de inicio e sera disponibilizado
apenas o que é de seu tier. acho que fica melhor"
→ Resposta (seg.46): "Essa decisão foi excelente e já está plenamente
implementada..." — Modal de cadastro + Controle_Usuarios_e_Tiers.

#### P46 — Revisar o sistema + uso por qualquer pessoa
"antes de seguir vamos revisar se tudo esta de acordo com o plano e
pensar também em como a ferramenta poderia ser utilizada por qualquer
pessoa?"
→ Resposta (seg.41): "Essa pausa é essencial..." — PARTE 1 (revisão de
conformidade 100%) + PARTE 2 (usabilidade universal em 4 perfis).

#### P47 — Pessoas como fonte de dados (tiers interativos)
"COMO DIFERENTES PESSOAS ACESSAM A FERRAMENTA... a ferramenta pode ser
muito util para disponibilizar o que foi agregado, mas as pessoas tb
podem ser fonte de dados e fragmentos quando respondem perguntas
objetivas... 1... 2... 3... 4... como ficaria agora?"
→ Resposta (seg.42): "Com essas quatro diretrizes, a ferramenta deixa de
ser um repositório unilateral..." — 4 níveis operacionais detalhados.

#### P48 — Reajuste dos tiers (sem WhatsApp por hora)
"por hora nao vamos pegar nada do whatsapp e a questao dos audios (ficam
para uma expansão), mas mudar para apenas para no 1 que a pessoa aprenda
como foi pensado de inicio e a disponibilizacao de um link para ela
contribuir caso queira. 2 ok... 3 ok, mas tb podem gerar cartilhas... 4
por ser o tier mais caro... pode ter acesso a todos os outros tier mais
o que foi pensado para ele"
→ Resposta (seg.43): "Com essas definições, a arquitetura de acesso
ganha uma hierarquia em 4 Tiers cumulativos..."

#### P49 — "quero olhar o sistema antes de executar o 4"
→ Resposta (seg.47): "Aqui está o panorama completo da estrutura
construída no Google Drive até o momento..." — links de cada componente.

#### P50 — Link para cadastrar e testar
"e o link de acesso para cadastrar e a testar?"
→ Resposta (seg.48): "Para testar o sistema de cadastro e navegar pelas
diferentes permissões de cada nível..."

#### P51 — HTML mostra o código no Drive
"ao clicar no arquivo html continua a mostrar o codigo"
→ Resposta (seg.49): "Isso acontece porque o Google Drive e os
visualizadores de arquivos em nuvem tratam arquivos .html como documentos
de código-fonte..." — Opção 1 (baixar) e Opção 2 (Apps Script).

#### P52 — Baixar quebra a integração?
"se eu baixar nao vai ter integracao com todo o contexto da ferramenta
completa. poderia ser um modo diverso?"
→ Resposta (seg.50): "Essa observação é precisa: se o arquivo for apenas
baixado como um HTML estático isolado, ele se descola do ecossistema..."
— Modos 1, 2 e 3 (Apps Script / Looker / Sites).

#### P53 — Google Sites integrado + formulário Tier 1
"google sites onde tudo do sistema ficaria integrado na pasta do drive e
possivel de fazer manutencao online... o tier um pode ser interessante
que o formulario seja um padrao de perguntas com respostas curtas. e um
espaço de texto de no maximo 500 caracteres... sugestao para adicionar
links, falar dos insumos, tecnicas (modo de fazer), temporalidade (desde
quando) e quem ensinou como eixo epistemologico?"
→ Resposta (seg.51): "Essa solução é a mais adequada e consistente..."
— Mapeamento das 8 perguntas para os eixos X, Y, Z, W + documento
Estrutura_Google_Sites_e_Formulario_Tier1.

#### P54 — Colocar o site no ar antes do Módulo 4
"antes de terminar o modulo 4 vamos colocar o site no ar para que eu
teste e analise"
→ Resposta (seg.52): "O Formulário Oficial de Coleta Cidadã (Tier 1) já
foi criado..." — passo a passo de publicação no Sites.

#### P55 — "esse e osutros ficaram sem acesso"
→ Resposta (seg.53): "Pela imagem que você enviou, aconteceram dois
detalhes normais..." — Inserir via Incorporar; liberar pasta raiz como
"Qualquer pessoa com o link".

#### P56 — "visualizador ok / proximo"
→ Resposta (seg.54): "O Módulo 4: Braço de Ação Territorial, Pedagogia
e Salvaguarda foi executado e auditado formalmente..." — Dossiê IPHAN,
Nota Sanitária, Plano de Aula, Roteiro de Oficina, Cartilha.

#### P57 — Entrada do site na ferramenta
"pasta compartilhada. agora espero que o que entra no site entre na
ferramenta. quando disse visualizador ok é que faltava a planilha e o
formulario de coleta"
→ Resposta (seg.55): instruções de inserção de Formulário + Planilha no
Sites; planilha receptora Respostas_Coleta_Cidada_Tier1 em A_Processar/.

#### P58 — Formulário inserido pelo botão nativo
"o html foi bem sucedido, o que ficou assim foi o formulario adicionando
da forma como disse"
→ Resposta (seg.56): "Esse erro ('Drive — Desculpe. Não foi possível
publicar o documento') ocorre porque o arquivo foi inserido através do
botão 'Documentos'..." — usar Incorporar código.

#### P59 — "o que falta para que eu possa testar o site?"
→ Resposta (seg.57): "Pelo print, a montagem funcionou exatamente como
planejado..." — pré-visualização (ícone 💻📱) e Publicar.

#### P60 — "o grafo nao funciona"
→ Resposta (seg.58): plano de edição + "O diagnóstico foi exato: na
versão anterior, a área do Tier 4 estava com um ícone estático..."
— Grafo 4D interativo reescrito (hubs W1–W5, cliques, filtros).

#### P61 — HTML fixo não é auto-atualizável
"ok, foi bom olhar algo mesmo que feio e mal feito. era isso que eu
precisava. agora vamos a algo fundamental. colar o html nao torna a
aplicacao/ferramenta auto-atualizavel. sempre que qualquer mudanca ou
dado novo entrar vamos precisar substituir o html?"
→ Resposta (seg.59): "Essa é uma das observações mais importantes e
acertadas sobre o projeto..." — Motor Visual desacoplado + leitura ao
vivo via Google Visualization API.

#### P62 — "o auditor deixa passar muito..."
→ Resposta (seg.60): "Você tem total razão, e a sua crítica é
cirúrgica..." — falha mecânica vs. funcional; planilha ≠ acervo; os .md
são o coração; refundação (Leitor de Markdown / páginas integradas).

#### P63 — "vamos voltar ao que foi planejado como orientado."
→ Resposta (seg.61): "Entendido. Retornamos estritamente ao que está
determinado no Plano Mestre Operacional..." — status dos módulos 1–4 +
próximo passo (Módulo 5).

#### P64 — Interação ainda é do Passo 4
"nao, vamos incluir como ainda do passo 4 o modo como as pessoas vao
interagir com a ferramenta. precisamos ter algo que funcione de verdade
e com a complexidade pedida com tiers de acesso como ja foi dito, com o
formulario e tudo"
→ Resposta (seg.62): plano de edição (código completo, 15 verbetes,
Grafo 4D relacional) + resposta técnica.

#### P65 — "nao sao 15 verbetes, sao todos os verbetes..."
→ Resposta (seg.63): plano ajustado — carregar TODOS os verbetes com
atualização ao vivo a partir do conteúdo processado.

#### P66 — "voce parece estar incluindo dados no html..."
→ Resposta (seg.64): "Você tocou no ponto central: incluir dados dentro
do código HTML é um erro conceitual grave..." — Backend (Apps Script) +
Front-end limpo; funções obterVerbetesWiki, obterGrafo4D,
salvarContribuicaoInbox.

#### P67 — "existe um google wiki?"
"deve haver uma arquitetura ainda melhor com o que temos do google, nao?
existe um google wiki? se tivesse poderiamos alimentar tudo nele a
partir das pastas"
→ Resposta (seg.65): "A sua pergunta vai no ponto exato da arquitetura:
estávamos complicando..." — Arquitetura 1 (Sites nativo), Arquitetura 2
(Docs com abas); comparação.

#### P68 — "nao teriamos a complexidade que pensamos"
→ Resposta (seg.66): "Você tem toda razão. Rebaixar o sistema para uma
simples pasta de arquivos destruiria exatamente aquilo que torna o
projeto único..." — arquitetura definitiva em 3 camadas
(Pastas → Backend Apps Script → App com 4 Tiers).

#### P69 — "vamos testar essa possibilidade, mas nao é um fechamento"
→ Resposta (seg.73): "A possibilidade foi estruturada e está pronta para
teste, mantendo o Passo 4 em aberto..." — Servico_Integracao_Drive_Backend
+ visualizador desacoplado (zero dados embutidos).

#### P70 — "ao finalizar ainda nao teve atualizacao com os dados"
→ Resposta (seg.67/69): "O motivo exato pelo qual os dados não
atualizaram na tela está em dois pontos técnicos da integração..." —
erro de sintaxe |---| e trava CORS; código completo Código.gs corrigido
+ instruções de Implantação (App da Web).

#### P71 — "veja a imagem onde estes erros aparecem e veja se fiz certo"
→ Resposta (seg.69): "Pela imagem que você enviou, a estrutura do projeto
no Google Apps Script..." (análise do print + correções; seg.69 contém
também o código integral backend + frontend, 36 mil caracteres).

#### P72 — "alem dos 15 ficara vivo apos o pass 5?"
→ Resposta (seg.70): "Sim, com certeza. É exatamente para isso que o
Passo 5 (Ativação Contínua) existe..." — após o Módulo 5, novas entradas
refletem ao vivo.

#### P73 — "ok, seguir passo 5" (interrompido) + cadência do RSS
"ok, vamos considerar antes de quanto em quanto tempo é atualizado e o
que alimenta o rss?"
→ Resposta (seg.71): "Essas duas perguntas são fundamentais para definir
a mecânica exata da rotina..." — definição da cadência e das fontes do
RSS.

#### P74 — Definir melhor a varredura (terras, documentação)
"é necessario definir melhor que varredura é essa. poderia varrer drives
da google que sao abertos tb sera que nao existem modos de olhar dados
de territorios concedidos e a partir de alguma documentacao obrigatoria
analisar se há algo sobre a cultura liquida assim como estudos que
legitimam cessao de terras?"
→ Resposta (seg.72): "Essa é uma das intuições metodológicas mais
brilhantes de todo o projeto..." — varredura de titulação fundiária,
processos INCRA/ITERMA, documentação obrigatória como fonte primária.

#### P75 — Ampliar varreduras (revistas, jornais, substacks)
"considere estas varreduras além do que ja tinha sido pensado e
planejado. revistas, sites, jornais, hemerotecas, blogs de nao ficção,
substaks, tudo o que a internet pode disponibilizar sobre o assunto"
→ Resposta (seg.73): protocolo formalizado de varredura em camadas +
atualização da matriz_descritores.md e SKILL.md do rastreador.

#### P76 — "o passo 5 finalizado?"
→ Resposta (seg.73): confirmação do protocolo + artefatos atualizados.

#### P77 — "protocolo parece vazio" / "continua vazio"
→ Resposta (seg.74): novo plano de preenchimento denso e exaustivo do
Protocolo_Rotina_Autonoma_e_Ativacao_Continua.

#### P78 — "Porquê continua vazio sem as instrução? O agente auditor não funciona mais?"
→ Resposta (seg.75): preenchimento da Consolidacao_Etapa_5 + explicação
do mecanismo de auditoria.

#### P79 — Executar primeira rodada (etapa a cada hora)
"Executar a primeira rodasa agora antecipadamente... Sugiro mudar para
uma etapa a cada hora até concluir. E depois rodar novamente uma vez por
semana. Aviso sobre isso muito porque você tem o costume de simplificar
para conseguir execução, mas esse não pode ser o caso aqui."
→ Resposta (seg.76): transferência do bastão + configuração da cadência
horária/semanal.

#### P80–82 — Aprovações de movimentação (renames/move de artefatos)
[confirmações "Permitir" dos lotes 1–3]
→ Respostas (segs.77–82): execuções dos Lotes 1 (Territórios
Fundiários), 2 e 3 (Mídias Não-Ficcionais, Substacks, Diários) — 24
culturas líquidas, consolidações e grafo v4.

#### P83 — Insatisfação com o Lote 1
"parece que a programacao de curadoria e extracao nao foi bem sucedida.
o que tocou para coletar e assimilar tão poucos exemplares? não houve
toque nos artigos cientificos? também estou insatisfeito com os graficos
em 4d - nao parece funcionar bem e nao vejo interconexoes. vamos
analisar isso antes de refazer esse lote 1"
→ Resposta (seg.83): "Esta análise é necessária e precisa..." — dióptrica
da falha; pergunta de direcionamento (motor do grafo vs. recorte
científico).

#### P84 — Governança do fluxo (15/semana, quarentena)
"...posso decidir em que ritmo e o que entra e como mudando para a pasta
a processar... de hora em hora e até 15 por semana... o proprio
mapeamento antes de começar a coletar pode demorar, mas nao pode acabar
até ser exaurido e gravado na pasta de forma organizada"
→ Resposta (seg.84): pausa de extrações superficiais + plano de
mapeamento exaustivo pré-coleta.

#### P85 — Valências equilibradas (não zerar critérios)
"...as valencias devem ser equilibradas para que o funil seja
qualificado. o que fica no topo do funil e nao passa nao quer dizer que
nao serve. isso permanece em quarentena ate que eu analise parece bom?"
→ Resposta (seg.85): "A estratégia desenhada estabelece a arquitetura
metodológica definitiva..." — matriz de valências equilibradas.

#### P86 — "parece que a programacao... valencia zero para valencia maxima"
"não é para sair de valencia zero para valencia maxima e levar os outros
criterios para valencia zero porque eu comentei sobre o que nao vi..."
→ Resposta (seg.86): "A sua leitura é precisa e desmonta dois erros
graves..." — correção do regime de valências.

#### P87 — Agentes podem processar a quarentena sem autorização
"ok, parece bom. mas o que eu quis dizer é que os agentes de curadoria
podem trabalhar sobre o que esta em quarentena mesmo que eu nao
autorize. se o que esta la preenche os criterios já pode processar..."
→ Resposta (seg.87): "Essa regra de governança é clara e resolve o
equilíbrio entre autonomia e soberania..." — processamento autônomo da
quarentena + selo PENDENTE_JULGAMENTO.

#### P88 — Mais 15 buscas + mapeamento persistente
"ok, as buscas ja podem trazer mais 15 enquanto os agentes ja tiraram
exemplares da quarentena - estes mais 15 sao de um mepeamento
persistente, correto? os agentes de buscas estao preenchendo este
mapeamento mesmo?"
→ Resposta (seg.88): "Sim, o mapeamento é cumulativo, formal e
persistente..." — gravado em arquivo próprio, alimentado a cada ciclo.

#### P89 — Catalogação com tags (o que já foi visto)
"a catalogacao nao pode ficar restrita no mapeamento- os agentes devem
encontrar um modo de trazer com tags o que já foi visto para quando
olharem para o mesmo local e tempo pegarem o que nao foi visto.
poderia ser um arquivo de todos os criterios menos tempo? estou
precisando de ajuda para ter assercao nesse momento..."
→ Resposta (seg.89): "A sua proposição de um arquivo com todos os
critérios menos o tempo é..." — Matriz de Pegadas e Vácuos Territoriais.

#### P90 — Fontes reais e verificáveis (suspeita de alucinação)
"as fontes devem ser reais e verificaveis. estou comecando a sentir que
o gemini pode estar preenchendo vacuos inexistentes - a auditoria tb deve
se responsabilizar por isso"
→ Resposta (seg.90): "Você apontou a fragilidade mais perigosa de todo o
processo..." — Protocolo de Verificação Antialucinação da Auditoria.

#### P91 — Verificação universal (não só artigos)
"todas as fontes devem ser reais e verificaveis. nao apenas os artigos,
ok? precisamos encontrar um modo disso nao deixar de ser respeitado"
→ Resposta (seg.91): "Esta é a regra fundamental de integridade de todo
o sistema..." — Diretriz Vinculante de Verificação Universal de Fontes.

#### P92 — Verificação também para o auditor
"ok, agora vamos passar essa verificacao tb para o auditor assim como
para a busca porque algo pode passar de outra forma e o agente auditor
sera convocado vez ou outra."
→ Resposta (seg.92): SKILL_ATUALIZADO_VERIFICACAO_UNIVERSAL +
checklist_auditoria_etapas_atualizado.

#### P93 — Auditor de detalhes funcionais
"ok, mas se o auditor mantem a integridade do sistema, ele deve verificar
se o que foi encontrado esta no lugar certo, se o que foi processado tem
mesmo o que promete, se o que sobrou no funil é pra estar mesmo sem
processar e outros detalhes funcionais?"
→ Resposta (seg.92/93): checklist funcional ampliado do auditor.

#### P94 — Mineração de dados brutos (15 em 15, 1x/sem)
"pronto, agora o conceito de mineracao trazendo dados brutos pode ser
realmente considerado. dados brutos é tudo de um determinado periodo de
acordo com as buscas, tratamento de 15 em 15, de uma em uma hora.
buscas para mais dados brutos como mineracao uma vez por semana parece
ok?"
→ Resposta (seg.94): "Essa estrutura é ideal e resolve com precisão o
equilíbrio entre volume e acuidade..." — esteira semanal + blocos de 15
por hora.

#### P95 — "ok, agora podemos passar a auditoria completa para seguir"
→ Resposta (segs.95–97): auditoria completa; movimentações para
A_Processar/Quarentena_Pareceres; interrupção e ajuste: "uma vez por
semana a mineracao sera de um maximo de dados... serão 15" +
Diretriz_Operacional_Ciclo_Semanal_e_Lotes_15.

#### P96 — Rotina como se fosse domingo 9h (não simulação)
"executar a rotina mais uma vez para olhar o comportamento, mas nao como
teste (NÃO É UMA SIMULAÇÃO). ela deve ser feita como se fosse domingo
9h. sem mudar o agendamento"
→ Resposta (seg.98): execução real do ciclo (BR-LIQ-040 a 054) +
consolidação.

#### P97 — Rastreabilidade da origem de cada bebida
"como seria possivel rastrear de onde veio a informacao verificavel de
cada cultura liquida? ...seria bom que no arquivo onde se organiza as
bebidas possa ter de onde veio a informacao, quando a fonte é digital, o
caminho desta informacao. se nao o link, o caminho percorrido."
→ Resposta (seg.100): "Para garantir que qualquer pessoa consiga rastrear
o percurso de cada [entrada]..." — coluna de rastreabilidade/cadeia de
origem (último trecho legível do arquivo; o arquivo termina com os
artefatos do lote de 12 de out.: Consolidacao_Lote03_69_Bebidas.md,
Feed_Mestre_Completo_Rastreabilidade_69.csv).

---
FIM DO ÍNDICE

---

## Anexo B — Mensagem de 13/10/2026 (verbatim)

> com o que temos é possivel planejar algo melhor e realista? veja, os docs existem e existem links de rastreamento da informacao. talvez a falta de transparencia esteja dentro da llm que entrega sem mostrar como.
>
> o que eu acho importante é que os conceitos dos meus pedidos sejam mantidos junto das contextualizacoes da conversa.
>
> podemos criar uma nova pasta no para trabalhar esse sitema em paralelo, que será construido aqui.
> recomendo a pasta "C:\Antigravity\Cultura Líquida"
>
> abro um novo projeto aqui no antigravity (na pasta indicada) quando voce transferir para lá o primeiro documento de fundacao que será apenas um .md onde vamos delinear os passos e a ordem dos passos de acordo com as necessidades do sistema.
> Penso eu que lá na pasta, o primeiro trabalho será em cima dos agentes e de suas habilidades, mas isso nao será feito agora. apenas quando eu abrir a pasta no caminho indicado, em outra sessao. entao o .md deve conter o contexto necessario.
>
> Wiki alimentado por rss criado por nós nos ambientes pensados e em novos de acordo com a descoberta de novos ambientes, assim como a abertura para receber documentacao de outras pessoas (a ideia do google drive era que existesse um local totalmente aberto para determinados tiers sem ter de criar um sistema complexo e com backend e frontend (ignorar se for impossivel criar de outra forma com estas exigencias), mas que fosse fidedigno e seguro, que se mantisse a ideia de inputs que serão processados por rotinas diarias, a ideia de alimentacao semanal até que as informacoes de um determinado local (ambiente) fosse toda coletada e organizada. por isso um inbox muticanal (talvez tenhamos ideias melhores e mais organizadas com a sua ajuda), que o acervo de conhecimento tenha o glossario de palavras clicaveis para acessar a informacao completa que poderia incluir ilustracoes de baixa resolucao como se fosse um desenho tecnico com o modo de produzir e as tecnicas para que uma visualidade anime a pessoa a ler as informacoes daquele item.
>
> ciencia terminologica para termos e boleanos, logica paraconsistente para organizacao do grafo em 4d são principios
>
> transparencia e rastreabilidade sao principios
>
> organizacao por tier nao é monetizacao, é um modo de mostrar o que pode mais interessa para o grupo que esta organizado naquele tier (a principio, isso pode mudar)
>
> Campos de acao podem ser melhores e mais realistas. salvaguarda e politica poderia respeitar as regras e leis do brasil.
>
> pedagogia e aulas sao coisas parecidas, mas educacao havia pensado para o wiki de cada CLB (Cultura liquida brasileira) e pedagogia para uma ferramenta de planejamento de aulas para cada cutura ou um conjunto de CLB (cultura liquida brasileira)
>
> Tecnologia comunitaria veio da reflexao menos guiada pela (escola do anales que parecia tratar qualquer interacao com as tecnologias sociais ou conhecimentos tradicionais como uma verdade essencial que existiria na epistemologia de uma comunidade) e mais para uma compressao holistica e a necessidade de considerar as ciencias e as legislacoes, mas sem que a institucionalidade invada na dinamicidade das relacoes culturais a nao ser que estas relacoes prejudiquem as pessoas (nestes casos quando uma CLB causar problemas para as pessoas que a realizam não gera um apagamento ou uma discriminacao, mas um aviso para que mais pesquisas serem feitas se isso já foi verificado para a cartilha de biosegurança). estes artefatos do campo de acao serao produzidos sob demanda e nao automaticamente.
>
> temos apenas 2% de tokens semanais (estou usando o opus 5.5max ultracode para planejar, para criar essa primeira parte do plano, portanto, agora, nós vamos primeiro apenas organizar as ideias e passar para a outra pasta para que eu consiga abrir uma nova sessao lá já com uma analise do que pode ser melhorado.

---

## Anexo C — Referências verificadas

Este anexo reúne as leis, normas, ferramentas e métodos que o corpo cita com "Anexo C". O C.1 e o C.2 dizem **o que** cada item diz; o C.3 diz **com que nível** foi conferido, por parte do item, com a URL e a rodada. Cada item tem um código (L-nn para leis e normas, F-nn para ferramentas e métodos) que liga as três tabelas. Os fatos sobre cada fonte de busca (via, sintaxe, termos de uso) estão no Anexo E.

**Rodadas de conferência:**
- **13/10:** dois agentes de checagem, para a v0.1 (o portal do Planalto não abriu).
- **15/10:** a pesquisa da análise que gerou esta versão (`trilhas/2026-10-15_pesquisa/indice.md`, seção 3, e o brief, seção 5), com o lote A de reconferência.
- **16/10:** as conferências do Bloco 2 em `trilhas/2026-10-16_conferencias/`: o lote **C1**, jurídico (SisGen, CGen, IPHAN, Lei 9.610, LGPD), e o lote **C2**, de padrões e serviços (TK Labels, CARE, Flora e Funga, rotinas do Claude Code, Save Page Now).
- **17/10:** os fatos do GitHub e das rotinas do Claude Code em `trilhas/2026-10-17_caminhos/caminhos.md`, seção 4 (todos de nível oficial, com a URL).
- **14/11:** a BNCC do ensino médio, conferida no piloto (`trilhas/2026-11-14_relatorio-piloto/relatorio-piloto.md`).
- **14/12:** as referências do quadro lógico (C.4), para a v0.3.

**Níveis:**
- **oficial:** a página oficial abriu e o trecho foi lido.
- **secundária:** abriu uma fonte não oficial. Na rodada de 13/10, "secundária" cobria também o que foi dito de memória sem abrir o texto oficial; esses itens aparecem como "secundária (13/10)" e são reconferidos no texto oficial antes de qualquer uso.
- **não conferido:** nada abriu, ou não se tentou; o C.3 diz em que passo se confere. Não conferir não para o trabalho: o item segue marcado.
- Quando o nível vale só para uma parte do item, o C.3 diz qual parte.
- Nenhum item deste anexo sustenta, sozinho, um artefato do campo de ação ou um guia do Jurídico: antes, confere-se no texto oficial. O Jurídico é de precaução: cria Faltas e nunca autoriza (D-020).

### C.1 Leis e normas brasileiras

| Código | Tema | O que diz | URL |
|---|---|---|---|
| L-01 | Patrimônio cultural (CF) | Art. 216: o patrimônio cultural brasileiro, material e imaterial, inclui as formas de expressão e os modos de criar, fazer e viver. Art. 215, §1º: proteção das manifestações das culturas populares, indígenas e afro-brasileiras. Um dos três critérios de prática cultural (D-022) | https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm |
| L-02 | Convenção da UNESCO de 2003 | Promulgada pelo Decreto 5.753/2006. Art. 2: definição de patrimônio cultural imaterial, que admite, em alguns casos, indivíduos como portadores; art. 13 conferido junto. Segundo critério da D-022 | https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/decreto/d5753.htm |
| L-03 | Registro de bem imaterial | Decreto 3.551/2000: Registro de Bens Culturais de Natureza Imaterial (Livros dos Saberes, das Celebrações, das Formas de Expressão e dos Lugares) e Programa Nacional do Patrimônio Imaterial (PNPI). A continuidade histórica e a relevância nacional valem para o registro no IPHAN, não para admitir uma prática no acervo. Terceiro critério da D-022 | https://www.planalto.gov.br/ccivil_03/decreto/d3551.htm |
| L-04 | Rito do registro no IPHAN | Resolução IPHAN 1, de 3/8/2006: procedimentos de instauração e instrução do processo de Registro. A página oficial de legislação do IPHAN não indica revogação (conclusão provisória: vigente). Que a anuência dos detentores conste do art. 4º, VII, não foi conferido no texto: só foi citada em resumo de busca (o C1 registra a URL como "apareceu na busca, não aberta"; C.3). A Portaria IPHAN 200/2016 regula o PNPI | https://www.gov.br/iphan/pt-br/patrimonio-cultural/patrimonio-imaterial/legislacoes-e-documentos-de-referencia/resolucao_001_de_3_de_agosto_de_2006-1.pdf/@@display-file/file |
| L-05 | Povos e comunidades tradicionais | Decreto 6.040/2007: institui a Política Nacional de Desenvolvimento Sustentável dos Povos e Comunidades Tradicionais e os define (art. 3º, I) | https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/decreto/d6040.htm |
| L-06 | Patrimônio genético e conhecimento tradicional associado (CTA) | Lei 13.123/2015, arts. 1º, 2º, 4º, 8º, 9º, 10 e 12. O patrimônio genético inclui espécies **microbianas** (art. 2º, I; a palavra "microrganismos" não aparece na lei); acesso é "pesquisa ou desenvolvimento tecnológico realizado sobre amostra" (art. 2º, VIII); o cadastro é **declaratório** (art. 2º, XII) e pode ser feito por **pessoa natural** (art. 12, I); cadastra-se **antes** da divulgação de resultados em meios científicos ou de comunicação, do pedido de propriedade intelectual, da remessa e da comercialização (art. 12, §2º). O CTA de origem identificável pede consentimento prévio informado; o de origem não identificável o dispensa, com repartição de benefícios monetária. Aplicar "microbianas" a fermentos e à microbiota das práticas é interpretação, não texto de lei | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13123.htm |
| L-07 | Regulamento e SisGen | Decreto 8.772/2016: consentimento prévio informado (arts. 12 a 17); a comunidade pode **negar** o consentimento ao acesso a seu CTA de origem identificável (art. 13); o cadastro no SisGen, o sistema federal de cadastro desse acesso, é um formulário eletrônico (art. 22), com módulo próprio para pesquisa sem finalidade de exploração econômica (art. 22-A, incluído pelo Decreto 10.844/2021), e o comprovante sai automático (art. 23). A página oficial do SisGen pede a leitura do Manual antes do uso | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8772.htm ; https://www.gov.br/mma/pt-br/assuntos/bioeconomia/patrimonio-genetico/sisgen |
| L-08 | Base de referência de CTA | Resolução CGen 47, de 4/6/2025 (DOU de 27/8/2025, Seção 1, págs. 107–108): cria a base de dados de referência do CGen, o conselho que gere o patrimônio genético, sobre conhecimentos tradicionais associados | https://www.gov.br/mma/pt-br/assuntos/bioeconomia/patrimonio-genetico/conselho-de-gestao-do-patrimonio-genetico-cgen-1/normas-do-cgen/Resoluo_CGen_n_47_de_04_06_2025_DOU_27_08_2025.pdf |
| L-09 | Consulta livre, prévia e informada | Convenção 169 da OIT: promulgada pelo Decreto 5.051/2004, hoje consolidada no Anexo LXXII do Decreto 10.088/2019 | https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/decreto/d10088.htm |
| L-10 | Territórios quilombolas | Decreto 4.887/2003. O Relatório Técnico de Identificação e Delimitação (RTID), com relatório antropológico, é regulado pela IN INCRA 57/2009 (nenhuma revogação localizada; a IN 128/2022 trata de etapas posteriores) | https://www.legisweb.com.br/legislacao/?id=78048 |
| L-11 | Terras indígenas | Decreto 1.775/1996: procedimento de demarcação, com resumo do relatório da FUNAI publicado no Diário Oficial. Em dezembro de 2025, o STF (ADIs 7582, 7583 e 7586; ADC 87) declarou inconstitucional o marco temporal da Lei 14.701/2023; acórdão publicado em março de 2026 | https://noticias.stf.jus.br (só a página inicial; URL exata a registrar) |
| L-12 | Pesquisa em terra indígena | FUNAI, IN nº 01, de 29/11/1995: ingresso em Terras Indígenas para pesquisa científica; listada entre os atos vigentes | https://www.gov.br/funai/pt-br/centrais-de-conteudo/publicacoes/atos-normativos/atos-normativos-vigentes |
| L-13 | Dados pessoais (LGPD) | Lei 13.709/2018. Não se aplica a pessoa natural com fins exclusivamente particulares e não econômicos (art. 4º, I), nem a fins exclusivamente jornalísticos e artísticos ou acadêmicos (art. 4º, II; nos acadêmicos aplicam-se os arts. 7º e 11; o tachado da alínea b do inciso II não foi conferido, C.3). Um acervo público não cabe com folga no inciso I, e o art. 46, II, da Lei 9.610 não cobre o Git público (§5.4, Falta F-0003). Origem racial ou étnica é dado pessoal sensível (art. 5º, II); o consentimento deve ser específico e destacado (art. 11, I). Controlador é quem decide sobre os dados (art. 5º, VI) | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm |
| L-14 | Agente de pequeno porte | Resolução CD/ANPD 2/2022: pessoa natural pode ser agente de tratamento de pequeno porte (art. 2º, I), salvo tratamento de alto risco (art. 3º), com dispensa do encarregado se houver canal de contato (art. 11) e prazo em dobro para atender o titular (art. 14) | https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022 |
| L-15 | Ética em pesquisa em Ciências Humanas e Sociais | Resolução CNS 510/2016: alcança pesquisa com dados obtidos diretamente dos participantes, informações identificáveis ou riscos maiores que os da vida cotidiana (art. 1º; o parágrafo único diz o que fica fora do sistema dos comitês de ética, CEP/CONEP); a definição de pesquisa inclui valores culturais e saberes (art. 2º, XVI); em comunidades tradicionais, a autorização do líder ou do coletivo não dispensa o consentimento individual (art. 13). Se alcança a CLB depende de como o projeto se apresenta (§8) | https://www.gov.br/conselho-nacional-de-saude/pt-br/acesso-a-informacao/legislacao/resolucoes/2016/resolucao-no-510.pdf |
| L-16 | Pesquisa com povos indígenas | Resolução CNS 304/2000: exige a concordância da comunidade, por organizações indígenas ou conselhos locais, além do consentimento individual (item III.2.4). Sem cláusula de revogação nas partes lidas; diz-se complementar à Res. 196/96, substituída pela 466/2012 | https://www.gov.br/conselho-nacional-de-saude/pt-br/acesso-a-informacao/atos-normativos/resolucoes/2000/resolucao-no-304.pdf |
| L-17 | Direitos autorais | Lei 9.610/1998. Obras orais (conferências, alocuções, sermões) são protegidas (art. 7º, II). Não ofendem direitos autorais a cópia de pequenos trechos, em um só exemplar, para uso privado do copista, sem lucro (art. 46, II), e a citação de passagens para estudo, crítica ou polêmica, na medida justificada, com autor e origem (art. 46, III). Conferidos também os arts. 8º, 41 e 45. Autorização prévia (art. 29) e cessão (arts. 49 e 50) estão a conferir | https://www.planalto.gov.br/ccivil_03/leis/l9610.htm |
| L-18 | Imagem e palavra | Código Civil, art. 20 (divulgação de escritos, da palavra e da imagem sem autorização), e arts. 53 e 54 (associações) | https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm |
| L-19 | Ensino | LDB (Lei 9.394/1996), art. 26-A, incluído pela Lei 10.639/2003 e com redação da Lei 11.645/2008: estudo obrigatório da história e cultura afro-brasileira e indígena no ensino fundamental e médio | https://www.planalto.gov.br/ccivil_03/leis/l9394.htm |
| L-20 | BNCC (Base Nacional Comum Curricular) | Código de habilidade (ex.: EF67EF01): etapa, ano ou bloco de anos, componente curricular e posição na sequência. A BNCC oficial é publicada em PDF; não se achou base oficial aberta nem API do MEC; o projeto independente bncc.dev (CC BY 4.0) se declara verificado contra o MEC, afirmação do próprio projeto | https://www.gov.br/mec/pt-br/cne/arquivos/bncc_ensino_medio.pdf ; https://github.com/bncc-dev |
| L-21 | Bebidas | Lei 8.918/1994: padronização, classificação, registro, inspeção, produção e fiscalização de bebidas (MAPA). Não se localizou norma federal específica para bebidas artesanais em geral; a vigência do Decreto 6.871/2009 está a conferir no MAPA | https://www.planalto.gov.br/ccivil_03/leis/l8918.htm |
| L-22 | Substâncias controladas | DMT na Lista F2 (uso proscrito) da Portaria SVS/MS 344/1998; também é droga para fins da Lei 11.343/2006. A Resolução CONAD 1, de 25/1/2010, trata do uso religioso da ayahuasca, não da jurema; aplicá-la ao vinho de jurema exige análise própria | ambitojuridico.com.br (artigo sobre ayahuasca e a Portaria 344; secundária, 13/10; URL exata a registrar) |
| L-23 | Ortografia (variantes de busca) | Lei 5.765/1971: altera a ortografia de 1943 (trema em certos hiatos átonos, circunflexo diferencial, acentos em advérbios em -mente). Acordo de 1990 promulgado pelo Decreto 6.583/2008, com transição estendida pelo Decreto 7.875/2012 até 31/12/2015 (a obrigatoriedade em 1/1/2016 é dedução). O Formulário Ortográfico de 1943 eliminou th, ph, rh, y e as consoantes dobradas, salvo rr e ss. Antes de 1943, a reforma portuguesa de 1911 não valeu automaticamente no Brasil, o Acordo de 1931 não foi posto em prática e o de 1945 não foi ratificado pelo Brasil | https://legis.senado.leg.br/norma/547641/publicacao/15828548 ; https://www2.camara.leg.br/legin/fed/decret/2012/decreto-7875-27-dezembro-2012-774846-norma-pe.html |
| L-24 | Projetos de lei sobre bebidas como patrimônio | Autógrafo do PL 169/2023 de SC, que declara a Cachaça com Butiá Patrimônio Cultural Imaterial do estado (assinado em 4/7/2024; sanção e número da lei não achados). Há projetos semelhantes no CE (PL 543/2023), no TO (2023) e na PB (PL 1.296/2013), sem aprovação confirmada. Projeto e autógrafo entram como vestígio com estado e só viram "lei" com a publicação no diário oficial achada | https://portalelegis.alesc.sc.gov.br/documentos/Np0Ag ; https://www2.al.ce.gov.br/legislativo/legislacao5/leis2023/pl5432023.pdf |
| L-25 | Conteúdo de terceiros (Marco Civil e STF) | Lei 12.965/2014 (Marco Civil da Internet), art. 19, citado no §5.4 para a responsabilidade de quem publica conteúdo de terceiros; o texto do artigo não foi conferido. Decisão do STF de 26/06/2025 (Temas 987 e 533) que define parâmetros dessa responsabilidade, conhecida só por notícia do próprio STF; a tese literal está por ler | https://www2.camara.leg.br/legin/fed/lei/2014/lei-12965-23-abril-2014-778630-norma-pl.html ; https://noticias.stf.jus.br/postsnoticias/stf-define-parametros-para-responsabilizacao-de-plataformas-por-conteudos-de-terceiros/ |

### C.2 Ferramentas e métodos

As correções da conferência de 15/10 (Google, OpenAlex, termos do GitHub Actions) e as do Bloco 2 (lote C2) já estão no texto de cada linha.

| Código | Tema | O que diz | URL |
|---|---|---|---|
| F-01 | Agentes e habilidades | Agent Skills é um padrão aberto criado pela Anthropic e adotado por várias ferramentas. No Claude Code, habilidades em `.claude/skills/<nome>/SKILL.md` e agentes em `.claude/agents/<nome>.md`. Só o Claude Code opera os agentes deste projeto (D-029); a leitura de 13/10 sobre o Antigravity (`AGENTS.md`, `.agents/rules/`, `.agents/skills/`) fica como registro, sem uso | https://agentskills.io/home ; https://code.claude.com/docs/en/skills ; https://code.claude.com/docs/en/sub-agents ; antigravity.google/docs/rules |
| F-02 | Rotinas do Claude Code | Rotina é uma configuração salva que roda na nuvem da Anthropic por agenda (mínimo de 1 hora), chamada de API ou evento do GitHub. Rede padrão "Trusted" (lista de domínios permitidos), configurável para "Custom" ou "Full"; seletor de modelo por rotina; consome a assinatura como as sessões; 100 execuções agendadas por hora por conta e 30 por hora por rotina, sem excedente; em pré-visualização de pesquisa (os limites podem mudar) | https://code.claude.com/docs/en/routines |
| F-03 | Google: Notícias, Alertas e Acadêmico (**corrige o C.2 da v0.1**) | O robots.txt de news.google.com bloqueia tudo e não libera /rss; o de www.google.com bloqueia /alerts/, com exceções só em /alerts/manage, /alerts/remove e na raiz; os Termos do Google proíbem o acesso automatizado que viole instruções legíveis por máquina, como o robots.txt. Por isso o RSS de busca do Google Notícias e os feeds dos Alertas saem, e os Alertas chegam por e-mail à caixa do projeto. O Google Acadêmico proíbe robôs em /scholar, não tem acesso em lote e mostra até 1.000 resultados: só manual | https://news.google.com/robots.txt ; https://www.google.com/robots.txt ; https://policies.google.com/terms?hl=pt-BR ; https://scholar.google.com/robots.txt |
| F-04 | Google Forms, Drive, Apps Script e Docs | Upload no Forms exige login numa Conta Google e grava numa pasta do Drive do dono (não funciona em drive compartilhado nem com DLP ativo). Pastas do Drive podem ser compartilhadas com um grupo. Apps Script: gatilhos por tempo, 90 min/dia, 20.000 chamadas UrlFetch/dia e 20 gatilhos por usuário por script na conta gratuita; **não é agendador do projeto** (§5.5), e as cotas ficam só como referência. Docs exporta Markdown desde julho de 2024 | https://support.google.com/docs/answer/7322334 ; https://support.google.com/drive/answer/7166529 ; https://developers.google.com/apps-script/guides/services/quotas ; workspaceupdates.googleblog.com (2024/07 e 2026/10) |
| F-05 | OpenAlex (**corrige o C.2 da v0.1**) | Agora cobra: com chave grátis, orçamento de US$ 1 por dia; sem chave, US$ 0,10. Sem chave, a paginação por cursor só entrega a primeira página; os filtros por data de entrada (from_created_date, from_updated_date) são pagos. Guarda texto completo de obras abertas, mas os PDFs mantêm o direito autoral original | https://help.openalex.org/how-to-use-the-api/rate-limits-and-authentication ; https://help.openalex.org/access/example-costs ; https://help.openalex.org/api-entities/works/filter-works ; https://help.openalex.org/access/fulltext/ |
| F-06 | Portas acadêmicas para programas | API (VuFind) na BDTD, no Oasisbr e na LA Referencia; Crossref aberta; OAI-PMH, o protocolo em que um programa pede ao acervo "o que mudou desde a data X", na SciELO, na Embrapa, no eduCAPES e em revistas OJS; dados abertos da CAPES, com lista positiva de campos (identificadores de pessoas descartados antes de gravar). Filtros de país e de idioma viram anotação, não recorte | URLs por ambiente no Anexo E |
| F-07 | Redes sociais | Meta proíbe coletar dados por meios automatizados sem permissão. TikTok: a proibição de scripts foi lida nos termos dos EUA; no Brasil, a Research API só aceita estudos sobre segurança de jovens online. YouTube: só pela API oficial, 100 buscas por dia por padrão, dados apagados ou atualizados depois de 30 dias, sem legendas de vídeos de terceiros; os Termos proíbem o acesso automatizado e o robots.txt bloqueia o RSS de canal e a busca. Postagens e vídeos entram quando uma pessoa manda o link | https://www.facebook.com/terms.php ; https://www.tiktok.com/legal/page/global/terms-of-service/en ; https://developers.tiktok.com/products/research-api/ ; https://developers.google.com/youtube/terms/developer-policies ; https://developers.google.com/youtube/v3/determine_quota_cost ; https://developers.google.com/youtube/v3/docs/captions/download ; https://www.youtube.com/t/terms?hl=pt-BR&gl=BR |
| F-08 | GitHub Actions (**termos: ajusta o C.2 da v0.1**) | Os termos de produtos adicionais dizem que as máquinas do Actions não devem ser usadas em atividades alheias à produção, ao teste, à implantação ou à publicação do projeto do repositório; a leitura de que a coleta produz o que o repositório publica, como no Flat Data do GitHub Next, é proposta para Vicente decidir (§5.5). Cron em UTC, intervalo mínimo de 5 min, pode atrasar; em repositório público, agendamentos desativados depois de 60 dias sem atividade. Plano Free: 2.000 min/mês em repositório **privado**; os minutos em repositório público estão a conferir | https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features ; docs.github.com (billing e eventos de Actions; URL exata não registrada em 13/10) |
| F-09 | GitHub Pages e proteção de ramo | Pages no plano Free exige repositório público. Exigir revisão antes de juntar uma proposta é regra de ramo protegido, que no plano gratuito só existe em repositório público | docs.github.com (Pages; URL exata não registrada em 13/10) ; https://github.com/pricing |
| F-10 | Wayback e Save Page Now | O Wayback Machine é o arquivo público de páginas da web do Internet Archive; o Save Page Now arquiva uma URL sob demanda, com captura datada (alguns sites bloqueiam). A versão 2 (SPN2), segundo documento de comunidade: autenticação por chaves, mas anônimos podem usar com limites menores: 7 capturas por minuto autenticado e 3 anônimo; 30 mil por dia autenticado e 200 anônimo; 5 por dia por URL. O documento se contradiz no teto de dados anônimo e pode estar desatualizado | https://help.archive.org/help/save-pages-in-the-wayback-machine/ ; https://docs.google.com/document/d/1Nsv52MvSjbLb2PCpHlat0gkzw0EvtSgpKHu4mk0MnrA/mobilebasic |
| F-11 | Quartz v4 | Gerador de site estático: wikilinks, backlinks, grafo, busca de texto completo e RSS; sem mapa nativo; hospedagem em GitHub Pages, Cloudflare Pages, Vercel, Netlify e outros | https://quartz.jzhao.xyz/features ; https://quartz.jzhao.xyz/hosting |
| F-12 | Lógica paraconsistente anotada (Eτ) | Na lógica Eτ, cada proposição recebe uma anotação (μ, λ) em [0,1]², com μ o grau de evidência favorável e λ o contrário. O algoritmo Para-analisador calcula Dc = μ − λ e Dct = μ + λ − 1, ambos em [-1, 1]; estados extremos verdadeiro, falso, inconsistente e paracompleto, mais intermediários (tipicamente 12 estados no total). Referências: Abe, Nakamatsu, Aharari e Da Silva Filho (2021); De Carvalho Junior et al. (2024), *Engineering Applications of Artificial Intelligence*; Paraconsistent-Lib (arXiv:2511.20700). A fonte primária de Eτ está a localizar | https://arxiv.org/pdf/2511.20700 |
| F-13 | TBX, SKOS e PROV | TBX (ISO 30042) e SKOS são formatos de troca de terminologias e vocabulários; PROV, de proveniência. A entrada terminológica segue o TBX e se exporta para SKOS (§2, §6); a exportação é da fase 2 | não conferido |
| F-14 | TK Labels (Local Contexts) | Etiquetas com que comunidades indígenas e locais indicam condições próprias de acesso e uso de material cultural. Só podem ser aplicadas por conta de comunidade; complementam as licenças Creative Commons, como mecanismos extra-legais (não exigem ser titular de direito autoral). As Notices são avisos de pesquisadores e instituições, não personalizáveis. A FAQ não diz se as Labels são juridicamente vinculantes | https://localcontexts.org/labels/traditional-knowledge-labels/ ; https://localcontexts.org/support/frequently-asked-questions/ |
| F-15 | Princípios CARE (GIDA) | Princípios de governança de dados indígenas que complementam os FAIR, que ignoram diferenças de poder e contextos históricos. Os nomes dos quatro (Benefício coletivo, Autoridade para controlar, Responsabilidade, Ética) e a publicação em setembro de 2019 vêm de fonte universitária; o enunciado de cada um não foi lido | https://www.gida-global.org/careprinciples ; https://www.auckland.ac.nz/en/research/research-resources/research-data/research-data-policies-ethics-requirements/care-principles-indigenous-data.html |
| F-16 | Licenças Creative Commons | CC BY 4.0 permite copiar, adaptar e usar comercialmente, com crédito. CC BY-NC-SA 4.0 só permite uso não comercial, com as derivadas na mesma licença; "não comercial" é vago | https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc-sa/4.0/ |
| F-17 | PRISMA | PRISMA 2020 (BMJ 2021;372:n71, doi 10.1136/bmj.n71) é um guia de relato de revisões sistemáticas; o PRISMA-ScR (Ann Intern Med 2018;169(7):467-473, doi 10.7326/M18-0850), a extensão para revisões de escopo. A CLB só se diz "inspirada em" PRISMA (§5.3) | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33782057&resultType=core&format=json ; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:30178033&resultType=core&format=json |
| F-18 | Tesauro de Folclore e Cultura Popular Brasileira | Existe: a Portaria CNFCP/IPHAN nº 82/2026 confirma o CNFCP como responsável. Serve de correspondência para os termos, nunca de hierarquia imposta. O acesso online não foi confirmado (o leitor recebeu 403 em 15/10) | https://www.gov.br/iphan/pt-br/unidades-especiais/centro-nacional-de-folclore-e-cultura-popular/PortariaCNFCP.Iphann82de14dejaneirode2026.pdf/@@display-file/file |
| F-19 | Flora e Funga do Brasil | Dados em Darwin Core Archive (um formato padrão de dados de biodiversidade), atualizados semanalmente, com uma coluna "origin" no pacote R florabr; os valores dessa coluna, o termo Darwin Core e a existência de API não foram vistos; o IPT do Jardim Botânico do Rio de Janeiro deu 403 | https://cran.csiro.au/web/packages/florabr/vignettes/getting_started.html ; https://ipt.jbrj.gov.br/jbrj/resource?r=lista_especies_flora_brasil |
| F-20 | Geodados da FUNAI | Terras indígenas por WFS (um serviço padrão de mapas para baixar camadas), com shapefile, KML, CSV e XLSX, atualizados mensalmente. O rodapé do site declara CC BY-ND 3.0, que proíbe obra derivada: guarda-se só a referência, o trecho e o link, e as malhas só entram com a licença confirmada por escrito (§5.7) | https://www.gov.br/funai/pt-br/atuacao/terras-indigenas/geoprocessamento-e-mapas ; https://data.inpe.br/geonetwork/srv/api/records/9f2b8d5a-0a65-4441-b217-8b632c82ebd5 |
| F-21 | Feeds a testar | Substack publica em `/feed` (publicações podem desativar; posts pagos vêm truncados). A testar com requisição direta antes de depender: OAI-PMH da BDTD e link permanente da Hemeroteca Digital (o padrão de link está no Anexo E) | bdtd.ibict.br ; hemerotecadigital.bn.gov.br |
| F-22 | CRediT | Taxonomia de papéis de quem contribui para um trabalho, com 14 papéis; o projeto usa 3 ou 4 inspirados nela (§5.4) | https://credit.niso.org/ |
| F-23 | Biomas do IBGE por município | O IBGE publica, na edição de 2024, o bioma predominante de cada município, com geocódigo; 963 municípios estão em mais de um bioma (interbiomas), e a associação tem só fim estatístico. Base do bioma derivado (§5.7). A pesquisa de 15/10 traz duas marcações deste item, de frentes diferentes (oficial e não conferido; C.3), além do mapa de biomas de 2019 e da revisão de limites de 2025, ambos secundários; qual versão dos limites a tabela de 2024 usa está a conferir | https://biblioteca.ibge.gov.br/visualizacao/livros/liv102097.pdf |

### C.3 Nível de verificação de cada referência

Uma linha por parte de item. "Onde" diz a rodada: 13/10 (v0.1), 15/10 (pesquisa; `indice.md`, seção 3, e brief, seção 5), lote A (reconferência de 15/10), C1 e C2 (16/10). O que está "não conferido" traz o passo em que se confere (§7).

| Código | Parte do item | Nível | URL | Onde |
|---|---|---|---|---|
| L-01 | CF, arts. 215, §1º, e 216 | oficial | https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm | 15/10 |
| L-02 | Decreto 5.753/2006, arts. 2 e 13 | oficial | https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/decreto/d5753.htm | 15/10 |
| L-03 | Decreto 3.551/2000 | oficial | https://www.planalto.gov.br/ccivil_03/decreto/d3551.htm | 15/10 |
| L-04 | Res. IPHAN 1/2006: existência, título, link e ausência de indicação de revogação na página do IPHAN | oficial | https://www.gov.br/iphan/pt-br/patrimonio-cultural/patrimonio-imaterial/legislacoes-e-documentos-de-referencia/resolucao_001_de_3_de_agosto_de_2006-1.pdf/@@display-file/file | C1 |
| L-04 | Res. IPHAN 1/2006, art. 4º, VII (anuência dos detentores) | não conferido no texto (só citada em resumo de busca; o C1 registra a URL como "apareceu na busca, não aberta") | https://www.legisweb.com.br/legislacao/?id=103301 | 15/10; C1; conferir pelo Jurídico antes de qualquer dossiê (Passo 9) |
| L-04 | Res. IPHAN 1/2006: texto dos arts. 2º a 4º no PDF oficial e checagem no DOU | não conferido | (o PDF acima) | C1; conferir pelo Jurídico antes de qualquer dossiê (Passo 9, guias assistidos) |
| L-04 | Portaria IPHAN 200/2016 (PNPI) | secundária (13/10) | gov.br/iphan (ata da 93ª reunião do Conselho Consultivo, 13/6/2019) | 13/10; reconferir no Passo 4 |
| L-05 | Decreto 6.040/2007, art. 3º, I | oficial | https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/decreto/d6040.htm | 15/10 |
| L-06 | Lei 13.123/2015, arts. 1º, 2º, 4º, 8º, 10 e 12 | oficial | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13123.htm | 15/10 |
| L-06 | Lei 13.123/2015, art. 9º (consentimento para o conhecimento tradicional associado; a leitura de que quem contribui não consente em nome de uma comunidade) | não conferido (o C1 não o leu) | (a mesma) | C1; Passo 4 ou Jurídico |
| L-06 | art. 2º, I ("microbianas"), VIII e XII; art. 12, I e §2º | oficial | (a mesma) | C1 |
| L-06 | aplicar "microbianas" a fermentos e microbiota | não conferido (é interpretação, não texto de lei) | — | C1; Falta do Jurídico, resolvida no caminho da Lei 13.123 (§8), antes do Passo 6 |
| L-07 | Decreto 8.772/2016, arts. 12 e 13 | oficial | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8772.htm | 15/10 |
| L-07 | Decreto 8.772, arts. 22, 22-A e 23; página oficial do SisGen | oficial | (a mesma) ; https://www.gov.br/mma/pt-br/assuntos/bioeconomia/patrimonio-genetico/sisgen | C1 |
| L-07 | SisGen: login atual, telas, anexos e o Manual atual | não conferido (só cartilha de 2018, secundária e talvez desatualizada) | https://institucional.ufrrj.br/sisgen/files/2018/05/Cartilha-sobre-o-SisGen.pdf | C1; no guia do SisGen (Passo 1, guias do Jurídico) |
| L-08 | Res. CGen 47/2025: título, data, ementa e publicação | oficial | https://www.gov.br/mma/pt-br/assuntos/bioeconomia/patrimonio-genetico/conselho-de-gestao-do-patrimonio-genetico-cgen-1/normas-do-cgen/Resoluo_CGen_n_47_de_04_06_2025_DOU_27_08_2025.pdf | C1 |
| L-08 | Res. CGen 47/2025: artigos e uma eventual consulta voluntária | não conferido | (a mesma) | C1; no guia do SisGen (Passo 1) |
| L-09 | Convenção 169 da OIT e Decreto 10.088/2019 | secundária (13/10) | https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/decreto/d10088.htm | 13/10; reconferir no Passo 4 |
| L-10 | Decreto 4.887/2003 e IN INCRA 57/2009 | secundária (13/10) | https://www.legisweb.com.br/legislacao/?id=78048 | 13/10; conferir no portal do INCRA no Passo 4 |
| L-11 | Decreto 1.775/1996 e decisão do STF sobre o marco temporal | secundária (13/10) | https://noticias.stf.jus.br (só a página inicial; URL exata a registrar) | 13/10 |
| L-11 | embargos ao acórdão do STF | não conferido | — | 13/10; Passo 4 |
| L-12 | FUNAI, IN nº 01/1995, listada como vigente | oficial | https://www.gov.br/funai/pt-br/centrais-de-conteudo/publicacoes/atos-normativos/atos-normativos-vigentes | 15/10 |
| L-13 | LGPD, art. 4º, I, e art. 4º, II, salvo o tachado da alínea b (linha abaixo) | oficial | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm | C1 |
| L-13 | LGPD, art. 4º, II, b: tachado da redação anterior (MP 869) | não conferido (falta conferência visual) | (a mesma) | C1; Passo 4 |
| L-13 | LGPD, arts. 5º, II, e 11, I | secundária (13/10) | (a mesma) | 13/10; Passo 4 |
| L-13 | LGPD, arts. 5º, VI, 7º, 18, 37 e 46 (deveres do controlador) | não conferido | (a mesma) | §5.4; antes do degrau 2 (Passo 4) |
| L-14 | Res. CD/ANPD 2/2022, arts. 2º, I, 3º, 11 e 14 | oficial | https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022 | 15/10 |
| L-14 | Res. CD/ANPD 2/2022, art. 4º | não conferido | (a mesma) | Passo 4 |
| L-15 | Res. CNS 510/2016, arts. 1º (com o parágrafo único), 2º, XVI, e 13 | oficial | https://www.gov.br/conselho-nacional-de-saude/pt-br/acesso-a-informacao/legislacao/resolucoes/2016/resolucao-no-510.pdf | 15/10 |
| L-16 | Res. CNS 304/2000, item III.2.4, e ausência de revogação nas partes lidas | oficial | https://www.gov.br/conselho-nacional-de-saude/pt-br/acesso-a-informacao/atos-normativos/resolucoes/2000/resolucao-no-304.pdf | 15/10 |
| L-16 | Res. CNS 304/2000: fim do documento e uma eventual substituição pela Res. 580/2018 | não conferido | — | 15/10; pelo Jurídico, no enquadramento (§8) |
| L-17 | Lei 9.610/1998, arts. 8º, 41, 45 e 46, III | oficial | https://www.planalto.gov.br/ccivil_03/leis/l9610.htm | 15/10 |
| L-17 | Lei 9.610/1998, arts. 7º, II, e 46, II | oficial | (a mesma) | C1 |
| L-17 | Lei 9.610/1998, arts. 29, 49 e 50 | não conferido | (a mesma) | Passo 4 (degraus 2 e 3, §5.4) |
| L-18 | Código Civil, arts. 20, 53 e 54 | não conferido | https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm | 15/10; Passo 4 |
| L-19 | LDB, art. 26-A | não conferido (15/10: o Planalto não respondeu em três tentativas; em 13/10, secundária) | https://www.planalto.gov.br/ccivil_03/leis/l9394.htm | Passo 4 |
| L-20 | BNCC: estrutura do código de habilidade | oficial | https://www.gov.br/mec/pt-br/cne/arquivos/bncc_ensino_medio.pdf | 15/10 |
| L-20 | as 7 habilidades do ensino médio da camada Educação da CL-0001 (p. 82, 115, 119, 134 e 137 do PDF) | oficial | https://www.gov.br/mec/pt-br/cne/arquivos/bncc_ensino_medio.pdf | 14/11 (piloto) |
| L-20 | BNCC da educação infantil e do ensino fundamental | não conferido | — | quando a camada Educação usar essas etapas |
| L-20 | BNCC: ausência de base oficial aberta e o projeto bncc.dev | secundária | https://github.com/bncc-dev | 15/10 |
| L-21 | Lei 8.918/1994 | secundária (13/10) | https://www.planalto.gov.br/ccivil_03/leis/l8918.htm | 13/10; Passo 4 |
| L-21 | vigência do Decreto 6.871/2009 | não conferido | — | 13/10; no MAPA, Passo 4 |
| L-22 | Portaria SVS/MS 344/1998 (Lista F2), Lei 11.343/2006 e Res. CONAD 1/2010 | secundária (13/10), a conferir | ambitojuridico.com.br (URL exata a registrar) | 13/10; texto oficial pelo Jurídico antes de publicar qualquer modo de fazer (Passo 6) |
| L-23 | Lei 5.765/1971 | oficial | https://legis.senado.leg.br/norma/547641/publicacao/15828548 | 15/10 |
| L-23 | Decretos 6.583/2008 e 7.875/2012 (a data de 1/1/2016 é dedução) | oficial | https://www2.camara.leg.br/legin/fed/decret/2012/decreto-7875-27-dezembro-2012-774846-norma-pe.html | 15/10 |
| L-23 | Formulário Ortográfico de 1943 | secundária | https://www.correiobraziliense.com.br/cbradar/por-que-pharmacia-era-escrito-com-ph-historia/ | 15/10 |
| L-23 | reforma de 1911 e Acordos de 1931 e 1945 | secundária | https://www.infopedia.pt/$acordo-ortografico | 15/10 |
| L-24 | autógrafo do PL 169/2023 de SC | oficial | https://portalelegis.alesc.sc.gov.br/documentos/Np0Ag | lote A |
| L-24 | sanção e número da lei de SC | não conferido | — | lote A; Passo 4 |
| L-24 | projetos do CE, do TO e da PB | secundária (só resumo de busca) | https://www2.al.ce.gov.br/legislativo/legislacao5/leis2023/pl5432023.pdf | lote A |
| L-25 | Marco Civil (Lei 12.965/2014), art. 19 | não conferido | https://www2.camara.leg.br/legin/fed/lei/2014/lei-12965-23-abril-2014-778630-norma-pl.html | 15/10 (`indice.md`); pelo Jurídico, antes do degrau 3 (Passo 4) |
| L-25 | decisão do STF de 26/06/2025 (Temas 987 e 533) | secundária (a tese literal está por ler) | https://noticias.stf.jus.br/postsnoticias/stf-define-parametros-para-responsabilizacao-de-plataformas-por-conteudos-de-terceiros/ | 15/10 (`indice.md`); pelo Jurídico, antes do degrau 3 (Passo 4) |
| F-22 | CRediT: 14 papéis | oficial | https://credit.niso.org/ | 15/10 (`indice.md`); linha fora da ordem dos códigos, posta aqui junto das outras acrescentadas em 17/10 |
| F-01 | Agent Skills e caminhos do Claude Code | oficial | https://agentskills.io/home ; https://code.claude.com/docs/en/skills ; https://code.claude.com/docs/en/sub-agents | 13/10 |
| F-01 | caminhos do Antigravity (sem uso, D-029) | oficial | antigravity.google/docs/rules ; antigravity.google/docs/skills | 13/10 |
| F-02 | rotinas do Claude Code: rede, modelo, consumo, limites, estado | oficial | https://code.claude.com/docs/en/routines | C2 |
| F-02 | lista exata de domínios do acesso "Trusted" | não conferido | — | C2; no teste da rotina na nuvem (fase 2, §5.5) |
| F-03 | robots.txt de news.google.com (sem /rss) | oficial | https://news.google.com/robots.txt | 15/10; reconferido no lote A |
| F-03 | robots.txt de www.google.com: /alerts/ bloqueado, com exceções | oficial | https://www.google.com/robots.txt | lote A (corrige 15/10) |
| F-03 | caminho exato dos feeds dos Alertas | não conferido | — | lote A; sem necessidade enquanto os Alertas chegam por e-mail |
| F-03 | Termos de Serviço do Google | oficial (uma só conferência; a reconferência não abriu) | https://policies.google.com/terms?hl=pt-BR | 15/10; lote A |
| F-03 | Google Acadêmico: robots.txt e ajuda | oficial | https://scholar.google.com/robots.txt | 15/10 |
| F-04 | upload no Google Forms | oficial (13/10) | https://support.google.com/docs/answer/7322334 | 13/10 |
| F-04 | pastas do Drive compartilhadas com grupo (com grupo de conta gmail pessoal) | não conferido (13/10: "não confirmado") | https://support.google.com/drive/answer/7166529 | testar no Passo 4, se o Google for necessário |
| F-04 | cotas do Apps Script | oficial (13/10) | https://developers.google.com/apps-script/guides/services/quotas | 13/10 (só referência) |
| F-04 | Docs → Markdown | oficial (13/10) | workspaceupdates.googleblog.com (2024/07 e 2026/10) | 13/10 |
| F-05 | OpenAlex: orçamento, paginação, filtros pagos, texto completo | oficial | https://help.openalex.org/how-to-use-the-api/rate-limits-and-authentication ; https://help.openalex.org/access/example-costs ; https://help.openalex.org/api-entities/works/filter-works ; https://help.openalex.org/access/fulltext/ | 15/10; orçamento reconferido no lote A |
| F-06 | portas acadêmicas (API, OAI-PMH, dados abertos) | oficial, por ambiente, com as exceções marcadas no Anexo E | URLs no Anexo E | 15/10 |
| F-07 | termos da Meta | oficial | https://www.facebook.com/terms.php | 15/10; lote A |
| F-07 | termos do TikTok: só os dos EUA | oficial | https://www.tiktok.com/legal/page/global/terms-of-service/en | 15/10; lote A |
| F-07 | termos brasileiros do TikTok | não conferido | — | lote A; Passo 4 |
| F-07 | Research API do TikTok no Brasil | oficial | https://developers.tiktok.com/products/research-api/ | 15/10; lote A |
| F-07 | API e Termos do YouTube (100 buscas, 30 dias, legendas, robots.txt) | oficial | https://developers.google.com/youtube/terms/developer-policies ; https://developers.google.com/youtube/v3/determine_quota_cost ; https://developers.google.com/youtube/v3/docs/captions/download ; https://www.youtube.com/t/terms?hl=pt-BR&gl=BR | 15/10; lote A (corrige os 30 dias) |
| F-08 | termos do GitHub Actions | oficial | https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features | 15/10; lote A |
| F-08 | agendamento: intervalo mínimo de 5 min, em UTC, pode atrasar; em repositório público, desativado após 60 dias sem atividade | oficial | https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows | 17/10 (`caminhos.md`, seção 4) |
| F-08 | se os commits do próprio workflow contam como atividade | não conferido | (mesma página) | 17/10; ao ligar uma rotina nova |
| F-08 | gratuito em repositório público com as máquinas padrão; em privado, 2.000 min/mês no plano Free | oficial | https://docs.github.com/en/billing/managing-billing-for-your-products/about-billing-for-github-actions | 17/10 |
| F-08 | cada tarefa dura até 6 h; 20 simultâneas no plano Free | oficial | https://docs.github.com/en/actions/reference/limits | 17/10 |
| F-08 | termos: as máquinas não servem a atividade alheia à produção, ao teste, à implantação ou à publicação do projeto, nem como aplicação sem servidor; a citação veio por ferramenta que resume a página, e o texto inteiro se relê ao ligar | oficial | https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features | 17/10 |
| F-08 | repositório: ideal abaixo de 1 GB; arquivo acima de 100 MiB bloqueado | oficial | https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github | 17/10 |
| F-08 | rotinas do Claude Code: gastam a cota da assinatura e, com os créditos de uso ligados, seguem em excedente medido ao bater o limite (§5.5) | oficial | https://code.claude.com/docs/en/routines | 17/10 |
| F-08 | Flat Data, do GitHub Next | não conferido | — | Passo 4, se Vicente aceitar a leitura dos termos |

Os fatos de 17/10 fecham duas das quatro linhas que a F-08 tinha neste quadro na v0.2 (o agendamento com a desativação após 60 dias, e os minutos grátis em repositório público); seguem não conferidos o Flat Data e se os commits do workflow contam como atividade. As linhas da F-10 sobre o Save Page Now 2 ficam como histórico: o projeto não faz captura nova e só registra a que já existe (D-043, D-048). As candidatas a saída de reserva da D-033 (Oracle Always Free, Cloudflare R2 e Workers, Render e AWS) estão listadas em `caminhos.md`; nenhuma foi escolhida.

| F-09 | Pages no plano Free exige repositório público | não conferido (aberta em 13/10, URL não registrada; reconferir no Passo 4) | docs.github.com (URL exata a registrar) | 13/10; a hospedagem é do Passo 6 |
| F-09 | proteção de ramo com revisão no plano gratuito só em repositório público | oficial | https://github.com/pricing | 15/10 |
| F-10 | Save Page Now e Wayback: captura sob demanda | oficial (13/10) | https://help.archive.org/help/save-pages-in-the-wayback-machine/ | 13/10 |
| F-10 | SPN2: autenticação, uso anônimo e limites | secundária | https://docs.google.com/document/d/1Nsv52MvSjbLb2PCpHlat0gkzw0EvtSgpKHu4mk0MnrA/mobilebasic | C2 (em 15/10, não conferido) |
| F-10 | documentação oficial atual em archive.org (web.archive.org/save) | não conferido (domínio bloqueado na ferramenta) | https://web.archive.org/save | C2; Passo 4 |
| F-11 | Quartz v4: recursos e hospedagem | oficial (13/10) | https://quartz.jzhao.xyz/features ; https://quartz.jzhao.xyz/hosting | 13/10 |
| F-12 | Eτ, Para-analisador (Dc, Dct), estados extremos e "tipicamente 12" | secundária | https://arxiv.org/pdf/2511.20700 | 13/10 |
| F-12 | fonte primária de Eτ | não conferido | — | Passo 7 (grafo 4D) |
| F-13 | TBX (ISO 30042), SKOS e PROV | não conferido | — | Passo 1 (§2, princípio 2) |
| F-14 | TK Labels: o que são, quem aplica, convivência com CC, Labels e Notices | oficial | https://localcontexts.org/labels/traditional-knowledge-labels/ ; https://localcontexts.org/support/frequently-asked-questions/ | 15/10; C2 |
| F-14 | se as Labels são juridicamente vinculantes; as TK Licenses | não conferido | — | C2; na decisão da licença (§8) |
| F-15 | CARE: página oficial e relação com FAIR | oficial | https://www.gida-global.org/careprinciples | C2 |
| F-15 | nomes dos quatro princípios e data de publicação | secundária | https://www.auckland.ac.nz/en/research/research-resources/research-data/research-data-policies-ethics-requirements/care-principles-indigenous-data.html | 15/10 |
| F-15 | enunciado de cada princípio | não conferido | — | C2; na decisão da licença (§8) |
| F-16 | CC BY 4.0 e CC BY-NC-SA 4.0 | oficial | https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc-sa/4.0/ | 15/10 |
| F-17 | PRISMA 2020 e PRISMA-ScR | secundária | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33782057&resultType=core&format=json | 15/10 |
| F-18 | Tesauro do CNFCP: existência e responsável | oficial | https://www.gov.br/iphan/pt-br/unidades-especiais/centro-nacional-de-folclore-e-cultura-popular/PortariaCNFCP.Iphann82de14dejaneirode2026.pdf/@@display-file/file | 15/10 |
| F-18 | acesso online ao Tesauro | não conferido (403) | — | 15/10; Passo 4 |
| F-19 | Flora e Funga: DwC-A semanal e coluna "origin" | secundária | https://cran.csiro.au/web/packages/florabr/vignettes/getting_started.html | C2 |
| F-19 | valores da coluna de origem, termo Darwin Core e API | não conferido (o IPT deu 403) | https://ipt.jbrj.gov.br/jbrj/resource?r=lista_especies_flora_brasil | C2; quando o caso-piloto usar a Flora (Passo 1) |
| F-20 | geodados da FUNAI e rodapé CC BY-ND 3.0 | oficial | https://www.gov.br/funai/pt-br/atuacao/terras-indigenas/geoprocessamento-e-mapas | lote A |
| F-20 | licença explícita das malhas de terras indígenas | secundária (registros de terceiros) | https://data.inpe.br/geonetwork/srv/api/records/9f2b8d5a-0a65-4441-b217-8b632c82ebd5 | 15/10 |
| F-20 | licença confirmada por escrito pela FUNAI e pelo INCRA | não conferido | — | Passo 6 (§5.7) |
| F-21 | Substack `/feed`, OAI-PMH da BDTD e link permanente da Hemeroteca | não conferido (13/10: "parcial", a testar) | bdtd.ibict.br ; hemerotecadigital.bn.gov.br | Passo 4, na ficha de acesso |
| F-23 | IBGE 2024: bioma predominante por município e 963 municípios interbiomas | oficial numa frente da pesquisa de 15/10 (`indice.md`, linha 164) e não conferido em outra (`indice.md`, linha 227); as duas marcações ficam registradas, sem escolha entre elas | https://biblioteca.ibge.gov.br/visualizacao/livros/liv102097.pdf | 15/10; a conferir antes do uso do bioma derivado (§5.7) |
| F-23 | mapa de biomas do IBGE de 30/10/2019 (1:250.000) | secundária | https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/25798-ibge-lanca-mapa-inedito-de-biomas-e-sistema-costeiro-marinho.html | 15/10 |
| F-23 | Notas metodológicas n. 01/2025, alterações nos limites dos biomas (qual versão a tabela de 2024 usa) | secundária | https://metadadosgeo.ibge.gov.br/geonetwork_ibge/srv/api/records/db2ee491-64e4-443c-8992-6d2881efd5ac | 15/10; a conferir |

### C.4 Referências do quadro lógico (§2.2) e o nível de cada uma

As referências de onde vem a leitura do quadro lógico do §2.2 (`trilhas/2026-11-22_logica/base.md`, §7), conferidas em 14/12/2026. Conferiu-se que cada obra existe e onde saiu; **o conteúdo de nenhuma foi lido**, e o que o §2.2 diz de cada lógica é leitura do projeto. A que não chegou ao nível oficial não serve de apoio a nada no texto e só aparece aqui. A lista, com a mesma redação, está em `trilhas/2026-12-14_fundacao-v0.3/referencias.json`, e o `scripts/checar_fundacao.py --referencias` confere que o nível de cada uma está aqui e que nenhuma não oficial aparece fora deste anexo.

| Referência | Nível | O que se conferiu | Onde | Serve de apoio |
|---|---|---|---|---|
| da Costa (1989), lógicas paraconsistentes e paracompletas | secundária | o catálogo EuDML dá Atti della Accademia Nazionale dei Lincei, Rendiconti, v. 83, n. 1, p. 29-32; a página do periódico não foi aberta | https://eudml.org/doc/289205 | não |
| Mikenberg, da Costa e Chuaqui (1986), verdade pragmática | oficial | Journal of Symbolic Logic 51(1), 201-221, na página da Cambridge | https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/pragmatic-truth-and-approximation-to-truth1/8B59733DC301E8EEA698CA652EEFA97F ; DOI 10.2307/2273956 | sim |
| da Costa e French (2003), Science and Partial Truth | não conferida | só uma resenha (Notre Dame Philosophical Reviews) com Oxford, 272 p., ISBN 019515651X; a página da editora não foi aberta | https://ndpr.nd.edu/ | não |
| Carnielli, Coniglio e Marcos (2007), Logics of Formal Inconsistency | oficial | Handbook of Philosophical Logic, v. 14, na Springer. Correção: o arXiv math/0108036, dado na base como versão anterior, é outro trabalho (A Taxonomy of C-systems, de Carnielli e Marcos) | https://link.springer.com/chapter/10.1007/978-1-4020-6324-4_1 ; DOI 10.1007/978-1-4020-6324-4_1 | sim |
| Belnap, How a computer should think | oficial | a reimpressão de 2019 (Omori e Wansing, orgs., Synthese Library 418), na Springer; a edição original de 1977 só por citações, sem páginas vistas | https://link.springer.com/chapter/10.1007/978-3-030-31136-0_4 ; DOI 10.1007/978-3-030-31136-0_4 | sim |
| da Costa e Carnielli (1986), lógica deôntica paraconsistente | não conferida | só citações de terceiros (Philosophia 16(3/4), 293-305), sem página do periódico | — | não |
| Coniglio, lógicas da inconsistência deôntica | não conferida | só citações de terceiros, que não batem entre si quanto ao ano e ao lugar | — | não |
| da Costa e Krause (1994), Schrödinger logics | não conferida | só um índice (PhilArchive) com Studia Logica 53(4), 533-550, 1994; a página do periódico não foi aberta | — | não |
| McCarthy (1993), Notes on Formalizing Context | oficial | Proceedings of the 13th IJCAI, p. 555-561, na página do IJCAI | https://ijcai.org/proceedings/1993/78 | sim |
| Haraway (1988), Situated Knowledges | oficial | Feminist Studies 14(3), 575-599, pelo registro do DOI | https://www.jstor.org/stable/3178066 ; DOI 10.2307/3178066 | sim |

## Anexo D — Trilha da análise (resumo)

Este anexo diz de onde veio cada versão e onde está cada peça. As propostas completas, com as suas camadas, ficam em `trilhas/`, não aqui. A trilha da v0.1 à v0.2 vem primeiro, como estava; a da v0.2 à v0.3, logo abaixo dela.

### D.1 Da v0.1 à v0.2

- **Origem:** a análise de 15 e 16/10/2026 sobre a v0.1, feita com Vicente, gerou o plano e o brief; Vicente confirmou as essências das D-015 a D-029, e a v0.2 foi escrita pelos agentes de `.claude/` (D-029), um grupo de seções por vez, com logs.
- **`trilhas/2026-10-15_pesquisa/`:**
  - `vamos-planejar-com-as-modular-kurzweil.md`: o plano, com as camadas (corpo, ajustes dos lotes A e B, descartados);
  - `clb-execucao-v0.2-brief.md`: o brief que conduziu a execução (decisões, mapa do Bloco 3, URLs dos textos legais, divergências com o plano);
  - `indice.md`: o índice da pesquisa, com as recomendações e os fatos (afirmação, nível, URL);
  - os JSON da pesquisa (`*.output.json`) e os registros das frentes (`wf_*.journal.jsonl`);
  - `anexo-e-gerado.md`: a tabela do Anexo E, gerada por script.
- **`trilhas/2026-10-16_conferencias/`:** os lotes C1 (jurídico) e C2 (padrões e serviços), em Markdown e JSON, com o nível de cada parte.
- **`trilhas/2026-10-16_execucao-v0.2.md`:** o checklist da execução, com o estado e o consumo de tokens.
- **`trilhas/logs/`:** os logs de cada agente, em JSON Lines (uma linha por chamada).

**Grandes descartados** (a lista completa, com o motivo, está no plano):
- fatia vertical antes do Passo 1 (virou o caso-piloto, dentro do Passo 1);
- "menos agentes", que era simplificação (cada habilidade declara quem a executa; entrou o Jurídico);
- W como matriz da fonte ou como "âncora" num campo (W é dimensão, com Falta quando não captada, D-018);
- regra de evidência contrária que pesava contra a proposição ("não julgamos", D-019);
- consulta jurídica externa antes dos Passos 4 e 6 (agente Jurídico de precaução, D-020);
- critérios de prática cultural criados no caso-piloto (vêm da lei, D-022);
- Apps Script como camada fixa; RSS do Google Notícias e feeds dos Alertas; servidores de RSS de terceiros; coleta automática em Instagram, Facebook e TikTok; contornar a proteção da Hemeroteca;
- modelo de pedido de registro no IPHAN (seria quase assessoria jurídica; virou a página "o que a lei pede");
- conformidade com o PRISMA (virou "inspirado em"); páginas por bioma (o bioma virou filtro); rotina na nuvem gravando direto na versão principal (abre proposta para revisão).

### D.2 Da v0.2 à v0.3

- **17/10/2026, os caminhos:** `trilhas/2026-10-17_caminhos/` (o roteiro, `caminhos.md`, com os fatos do GitHub e das rotinas; o mapa de decisões e perguntas em `mapas/`; a verificação do roteiro em `verificacao/`) e `trilhas/2026-10-17_verificacao/` (as três passadas sobre o texto da v0.2 e a Falta F-0003). Desse período são as D-030 a D-035.
- **17/10 a 14/11, o piloto:** o checklist em `trilhas/2026-10-17_execucao-piloto.md`; uma pasta por cartão (`trilhas/2026-10-22_K-101/` em diante); a manutenção de 14/11 (`trilhas/2026-11-14_manutencao/`); o relatório do piloto, conferido pelo auditor (`trilhas/2026-11-14_relatorio-piloto/relatorio-piloto.md` e `dados.json`); e as falas sobre as outras bebidas (`trilhas/2026-11-14_piloto-outras-bebidas/`).
- **21/10 em diante, o planejamento:** as rodadas em `trilhas/planejamento/rodadas/`, começando pela do K-001 (21/10), com o quadro, o mapa das três frentes e a lista do que muda na próxima versão (`trilhas/planejamento/proxima-versao.md`, itens V-01 a V-39). Desse período são as D-036 a D-064, registradas em `trilhas/decisoes/`.
- **22/11, a lógica:** `trilhas/2026-11-22_logica/base.md`, de onde vêm os fundamentos, o quadro lógico e os vieses do §2 (D-062).
- **25/11, o K-011,** e **20/11 e 27/11, a reunião do K-004:** `trilhas/planejamento/rodadas/2026-11-25_K-011/` e `2026-11-20_K-004/` e `2026-11-27_K-004/`. Os blocos 9 e 10 da reunião de 27/11 pedem esta versão e a conferência dela.
- **14/12, a escrita da v0.3:** `trilhas/2026-12-14_fundacao-v0.3/` (o mapa de cada item V-nn para o trecho do texto, as referências conferidas do C.4 e a nota de leitura para Vicente). A conferência é por script: `scripts/checar_fundacao.py` no modo da v0.3 (decisões D-015 a D-064, os doze fundamentos, os cinco lugares, os catorze vieses, a linguagem do domínio, o mapa e as referências), `scripts/comparar_anexos.py` (Anexos A e B idênticos à v0.2) e `scripts/gerar_anexo_e.py --conferir` (o Anexo E contra `ambientes/`).

## Anexo E — Ambientes registrados

A tabela abaixo lista os 70 ambientes do Registro de Ambientes (`ambientes/`, um arquivo por ambiente), com o código, o nome, o tipo, a via de acesso e o estado de cada um nos dois eixos, monitoramento e escavação, mais o número de Recortes. Ela é **gerada por script**, não escrita à mão: `python3 scripts/gerar_anexo_e.py --de-ambientes` lê `ambientes/` e calcula o estado pela regra de `scripts/estado_ambientes.py` (versão `estado-ambiente-0.1`, no registro de valores provisórios); para regenerá-la, rode o script e substitua a tabela inteira. Esta tabela é a de 17/12/2026, quando entrou o AM-0070 (o grupo de discussão nimuendaju, fora do catálogo de 15/10, a pedido de Vicente): o estado muda a cada rodada das rotinas, e o que vale é o calculado no dia. `python3 scripts/gerar_anexo_e.py --de-ambientes --conferir 00_Fundacao_Cultura_Liquida.md` confere que cada código e nome daqui está no registro, e vice-versa. A tabela da pesquisa de 15/10, que semeou o registro, fica na v0.2 (commit 116cc532) e em `trilhas/2026-10-15_pesquisa/anexo-e-gerado.md`. Os ambientes não são uma lista fechada: exemplos ilustram e nunca limitam (D-017); cada um ganha ficha de acesso testada e datada antes do uso (§5.2).

| Código | Ambiente | Tipo | Via de acesso | Monitoramento | Escavação | Recortes |
|---|---|---|---|---|---|---|
| AM-0001 | Hemeroteca Digital Brasileira (Biblioteca Nacional) | hemeroteca nacional: jornais e revistas digitalizados | via humana: o leitor automático recebeu 403 com desafio do Cloudflare em 15/10 e em 23/10/2026; nunca se contorna | não iniciado | proposto | 0 |
| AM-0002 | Projeto Resgate Barão do Rio Branco (BN) | manuscritos coloniais digitalizados (Arquivo Histórico Ultramarino e outros) | Web gratuita (DocReader). | não iniciado | proposto | 0 |
| AM-0003 | BNDigital — Acervo Digital (BN) | biblioteca digital nacional: obras raras, manuscritos, iconografia, periódicos | Web. O site recusou nosso leitor (403) em 15/10. | não iniciado | proposto | 0 |
| AM-0004 | Biblioteca Brasiliana Guita e José Mindlin (USP) | biblioteca digital: livros, periódicos, folhetos, manuscritos, imagens | Aberto, com PDF de cada item. | não iniciado | proposto | 0 |
| AM-0005 | Biblioteca Digital Curt Nimuendajú (etnolinguistica.org) | biblioteca digital de línguas e culturas indígenas sul-americanas | Aberto. Respondeu ao nosso leitor. | não iniciado | proposto | 0 |
| AM-0006 | Biodiversity Heritage Library (BHL) | biblioteca digital de literatura de biodiversidade, com periódicos brasileiros históricos (secundária) | Aberto; a API exige chave. O site principal recusou nosso leitor (403). | não iniciado | proposto | 0 |
| AM-0007 | Internet Archive | arquivo digital de livros e periódicos, incluindo cópias de outras bibliotecas | Aberto; obras com direitos só por empréstimo. | não iniciado | proposto | 0 |
| AM-0008 | HathiTrust | biblioteca digital de bibliotecas universitárias | Busca aberta; leitura limitada por direitos e por país. Recusou nosso leitor (403). | não iniciado | proposto | 0 |
| AM-0009 | Gallica (Bibliothèque nationale de France) | biblioteca digital nacional da França | Aberto, com APIs SRU e Document. A API SRU recusou nosso leitor (403). | não iniciado | proposto | 0 |
| AM-0010 | Google Livros (Books API) | índice de livros com busca no texto | API com chave ou token; leitura conforme os direitos de cada obra. | não iniciado | proposto | 0 |
| AM-0011 | Hemeroteca Digital Catarinense 'João Chrysóstomo Paiva' | hemeroteca estadual (SC) | Aberto. | não iniciado | proposto | 0 |
| AM-0012 | Arquivo Público Mineiro — Hemeroteca Digital do Triângulo Mineiro e Alto Paranaíba | hemeroteca estadual (MG) | Gratuito, pelo Memorial da Imprensa do SIAAPM. | não iniciado | proposto | 0 |
| AM-0013 | Outras hemerotecas estaduais (SP, ES, PI e demais UF) | arquivos e bibliotecas estaduais | Variado. | não iniciado | proposto | 0 |
| AM-0014 | Acervos de jornais comerciais (Estadão, Folha) | arquivos de imprensa de empresas jornalísticas | Por assinatura. No Estadão, quem não assina vê partes limitadas depois de se cadastrar (segundo o CRL). | não iniciado | proposto | 0 |
| AM-0015 | Arquivo Nacional — SIAN | arquivo nacional: fundos, coleções e documentos digitalizados | Cadastro obrigatório ou login gov.br, com aceite de termos. Captcha ao acesso automatizado (15/10). | não iniciado | proposto | 0 |
| AM-0016 | CNFCP — Acervo Virtual (DocReader Web) | acervo do Centro Nacional de Folclore e Cultura Popular: Biblioteca Amadeu Amaral, Museu Edison Carneiro e arquivo | Aberto; respondeu ao nosso leitor. | não iniciado | proposto | 0 |
| AM-0017 | CNFCP — Tesauro de Folclore e Cultura Popular Brasileira | vocabulário controlado (tesauro) | cnfcp.gov.br/tesauro recusou nosso leitor (403); o estado on-line não foi conferido. | não iniciado | proposto | 0 |
| AM-0018 | Biblioteca Digital do Iphan | repositório institucional: patrimônio material e imaterial, publicações | Aberto; respondeu ao nosso leitor. | não iniciado | proposto | 0 |
| AM-0019 | CRL — Brazilian Government Documents | documentos oficiais seriados digitalizados | digitalcollections.crl.edu; recusou nosso leitor (403). | não iniciado | proposto | 0 |
| AM-0020 | IBGE — Enciclopédia dos Municípios Brasileiros (1957–1964) | obra de referência municipal, em 36 volumes organizados por estado | PDFs na Biblioteca do IBGE: o arquivo liv27295_1.pdf respondeu em 15/10 com mais de 10 MB; o catálogo recusou nosso leitor (403). | não iniciado | proposto | 0 |
| AM-0021 | BDTD — Biblioteca Digital Brasileira de Teses e Dissertações (IBICT) | agregador de metadados de teses e dissertações | API VuFind v1 em JSON (https://bdtd.ibict.br/vufind/api/v1/search), lookfor em UTF-8 percent-encoded; o RSS de busca é vedado pelo robots.txt | ativo | minerando | 19 |
| AM-0022 | Oasisbr (IBICT) | agregador nacional de repositórios (artigos, teses, TCC, anais, livros) | Aberta, com API do VuFind em JSON. Em 15/10/2026 a página inicial pediu verificação de navegador ao robô; a API respondeu. | ativo | minerando | 32 |
| AM-0023 | Catálogo de Teses e Dissertações da CAPES (dados abertos e site) | conjunto de dados oficial (CSV e XLSX por ano) e catálogo na web | Aberta, pelo portal CKAN (software de dados abertos), que tem API. O site catalogodeteses.capes.gov.br não documenta API. | não iniciado | proposto | 0 |
| AM-0024 | CAPES — Detalhes da Produção Intelectual Técnica dos programas de pós-graduação (dados abertos) | conjunto de dados oficial | Aberta, pela API CKAN. | não iniciado | proposto | 0 |
| AM-0025 | SciELO Brasil | biblioteca de periódicos de acesso aberto | Aberta, com OAI-PMH, a API ArticleMeta e um feed Atom por revista. A busca search.scielo.org recusou o robô (HTTP 403). | não iniciado | proposto | 0 |
| AM-0026 | OpenAlex | índice aberto mundial da produção científica, com grafo de citações | Por API. Sem chave, US$ 0,10 por dia; com chave grátis, US$ 1 por dia. A paginação por cursor exige chave. | pausado | mapeando | 1 |
| AM-0027 | Crossref REST API | metadados de obras com DOI | Aberta, sem cadastro. Pôr um e-mail no parâmetro mailto dá acesso ao pool polite, a fila de quem se identifica. | não iniciado | proposto | 0 |
| AM-0028 | Embrapa — Alice (Acesso Livre à Informação Científica) | repositório institucional de produção científica | Aberta, por OAI-PMH. | não iniciado | proposto | 0 |
| AM-0029 | Embrapa — Infoteca-e (Informação Tecnológica em Agricultura) | repositório de publicações técnicas: cartilhas, livros para transferência de tecnologia, programas de rádio e de TV | OAI-PMH em https://www.infoteca.cnptia.embrapa.br/oai/request (colheita e filtro local); a busca por texto do site é vedada ao robô pelo robots.txt e fica na via humana | ativo | exaurido | 6 |
| AM-0030 | LA Referencia | agregador latino-americano de repositórios | Aberta, com API do VuFind. | não iniciado | proposto | 0 |
| AM-0031 | Redalyc | plataforma de revistas de acesso aberto da América Latina | OAI-PMH documentado na página oficial. Não foi testado aqui, porque o endereço é só HTTP e usa um IP. | não iniciado | proposto | 0 |
| AM-0032 | Google Acadêmico | buscador acadêmico | Só manual. O robots.txt (arquivo em que o site diz o que robôs podem acessar) proíbe robôs em /scholar. Não há API nem acesso em lote; os alertas chegam por e-mail. | não iniciado | proposto | 0 |
| AM-0033 | Portal de Periódicos CAPES | portal de acesso a conteúdo assinado e gratuito | O conteúdo assinado só abre nos IPs das instituições participantes ou pelo login CAFe; o gratuito abre para todos, sem login. | não iniciado | proposto | 0 |
| AM-0034 | Boletim do Museu Paraense Emílio Goeldi. Ciências Humanas | periódico-chave (antropologia, arqueologia, história, linguística indígena) | Aberta, na SciELO (conjunto OAI 1981-8122), com feed Atom do último fascículo. | não iniciado | proposto | 0 |
| AM-0035 | Revistas brasileiras em OJS (ex.: Revista de Antropologia, USP) | periódicos em Open Journal Systems, o software de revistas usado por muitas universidades | Aberta, com feed Atom e OAI-PMH próprios do software. | não iniciado | proposto | 0 |
| AM-0036 | ABA — Anais das Reuniões Brasileiras de Antropologia (RBA) | anais de associação científica | Aberta: uma página por edição e PDFs. | não iniciado | proposto | 0 |
| AM-0037 | ANPUH — Anais dos Simpósios Nacionais de História | anais de associação científica | Aberta. A busca é só por título e autor, e não há RSS. | não iniciado | proposto | 0 |
| AM-0038 | eduCAPES | repositório de recursos educacionais | Aberta, por OAI-PMH. | não iniciado | proposto | 0 |
| AM-0039 | Repositórios institucionais das universidades (DSpace, TEDE) | fonte do texto completo de teses e artigos | Aberta na maioria. Os links vêm da BDTD, do Oasisbr e da CAPES. | não iniciado | proposto | 0 |
| AM-0040 | Google Notícias — RSS de busca | agregador de notícias | Feed público sem chave, mas o robots.txt de news.google.com não libera /rss, e os termos do Google proíbem o acesso automatizado que contrarie o robots.txt. | não iniciado | proposto | 0 |
| AM-0041 | Google Alertas — entrega por e-mail | alerta de busca | A ajuda oficial descreve a entrega por e-mail. Segundo fontes secundárias, também existe um feed RSS, mas ele fica sob /alerts/, que o robots.txt bloqueia. Se é preciso conta Google: a testar (as fontes secundárias divergem). | não iniciado | proposto | 0 |
| AM-0042 | GDELT DOC 2.0 API | índice global de notícias (API aberta) | Sem chave, mas limita o ritmo de pedidos: no teste de 15/10, dois de três pedidos receberam 429. | não iniciado | proposto | 0 |
| AM-0043 | Media Cloud | arquivo e índice de notícias | Exige conta (termos de 16/05/2023); a API tem cota padrão de 4.000 pedidos por semana, e alguns métodos aceitam só 2 pedidos por minuto. | não iniciado | proposto | 0 |
| AM-0044 | Feeds próprios de veículos, blogs e portais (por exemplo, a Agência Brasil) | feed RSS/Atom | Feed oficial de cada site; robots.txt e termos conferidos um a um. A Agência Brasil oferece RSS (rss.ebc.com.br), e o rodapé atual diz '© Todos os direitos reservados pela EBC'. | não iniciado | proposto | 0 |
| AM-0045 | Substack | newsletters e blogs | Feed em /feed de cada publicação, segundo a ajuda da Substack vista em resultado de busca (a página respondeu 403 à leitura automática). | não iniciado | proposto | 0 |
| AM-0046 | YouTube Data API v3 | plataforma de vídeo (API oficial) | Chave num projeto do Google Cloud; por padrão, 100 buscas por dia, mais 10.000 unidades diárias para os outros métodos. | não iniciado | proposto | 0 |
| AM-0047 | Busca de podcasts da Apple (Search API) | diretório de podcasts | Aberta, sem chave citada na página; cerca de 20 chamadas por minuto. | não iniciado | proposto | 0 |
| AM-0048 | Podcast Index API e transcrições no RSS (podcast:transcript) | índice aberto de podcasts | Chave e segredo gratuitos, segundo fontes secundárias; o site oficial respondeu 403 à leitura automática. | não iniciado | proposto | 0 |
| AM-0049 | Instagram — busca de hashtag (API oficial) | rede social | Só pela API, com o recurso 'Instagram Public Content Access', e no máximo 30 hashtags únicas a cada 7 dias. Fora disso, os termos da Meta proíbem a coleta automática. | não iniciado | proposto | 0 |
| AM-0050 | Meta Content Library (Facebook, Instagram, Threads, Canais do WhatsApp) | ferramenta de pesquisa em conteúdo público | Exige vínculo com instituição acadêmica ou organização sem fins lucrativos cuja atividade principal seja a pesquisa; não cobra taxas. O pedido é feito pelo Meta Research Tools Manager. | não iniciado | proposto | 0 |
| AM-0051 | TikTok | rede social | Os termos proíbem 'usar scripts automatizados para colher informações dos Serviços'. No Brasil, a Research API só aceita estudos sobre a segurança de jovens online. | não iniciado | proposto | 0 |
| AM-0052 | Wikidata (consulta SPARQL) | base de conhecimento aberta | query.wikidata.org; dados estruturados, inclusive Lexemas, em CC0. O serviço está mais lento desde 2026-05. | não iniciado | proposto | 0 |
| AM-0053 | Wikipédia em português | enciclopédia aberta | API MediaWiki; texto em CC BY-SA 4.0 (e GFDL). | não iniciado | proposto | 0 |
| AM-0054 | Museu da Pessoa | acervo de histórias de vida (oralidade gravada) | O site respondeu 403 à leitura automática em 15/10/2026: a consulta é humana, no navegador. | não iniciado | proposto | 0 |
| AM-0055 | CPDOC/FGV — Programa de História Oral | acervo de história oral | A maior parte do acervo está aberta, em áudio, transcrição ou audiovisual. Só se abrem as entrevistas autorizadas formalmente pelos entrevistados, e o acesso a documentos exige, em regra, cadastro. | não iniciado | proposto | 0 |
| AM-0056 | Missão de Pesquisas Folclóricas (1938) — Discoteca Oneyda Alvarenga, Centro Cultural São Paulo | acervo sonoro e documental | Mais de 20 mil itens guardados pela Discoteca. O acesso online não foi confirmado; a consulta é presencial ou por contato com a Discoteca. | não iniciado | proposto | 0 |
| AM-0057 | Instituto Moreira Salles — Acervo IMS | acervo multimídia (música, fotografia, iconografia, literatura) | Catálogo online com busca; os termos de uso não foram lidos nesta rodada. | não iniciado | proposto | 0 |
| AM-0058 | Cinemateca Brasileira — Filmografia Brasileira e Banco de Conteúdos Culturais | acervo audiovisual | A base Filmografia tem cerca de 56 mil títulos (inclui cinejornais e obras institucionais), e há 6.775 filmes digitais de acesso público. As condições de reprodução são tratadas por atendimento@cinemateca.org.br. | não iniciado | proposto | 0 |
| AM-0059 | Querido Diário (API) | diários oficiais municipais | API REST aberta, JSON, sem chave. Em 3 de 5 chamadas funcionou. Houve 'Internal Server Error' e 'no available server'. A WebFetch falhou por SSL, só o curl funcionou. Documentação Swagger em api.queridodiario.org.br/docs. | não iniciado | proposto | 0 |
| AM-0060 | LexML Brasil | legislação federal, estadual e municipal | Busca web atrás de verificação anti-robô (Senado). A API SRU não foi testada. | não iniciado | proposto | 0 |
| AM-0061 | IPHAN: Banco de Bens Culturais Registrados (BCR) | bens registrados, dossiês e inventários | API REST do Tainacan e páginas HTML, abertas ao robô pelo robots.txt (29/10/2026); sem adaptador no projeto (protocolo novo, parado para Vicente no K-109); via humana até lá | ativo | exaurido | 2 |
| AM-0062 | IPHAN: Inventário Nacional de Referências Culturais (INRC) | inventário de referências culturais | Site aberto em inrc.iphan.gov.br, mas a busca não foi testada. | não iniciado | proposto | 0 |
| AM-0063 | Diário Oficial da União via INLABS | diário oficial federal | Cadastro com e-mail e senha. Entrega XML e PDF por dia. O XML também sai no dados.gov.br. | não iniciado | proposto | 0 |
| AM-0064 | Câmara dos Deputados, dados abertos | proposições e eventos legislativos federais | Arquivos em lote e API RESTful, em CSV, JSON, XML, XLSX e ODS. | não iniciado | proposto | 0 |
| AM-0065 | Senado, dados abertos | proposições e legislação federais | Não aberta nesta rodada. | não iniciado | proposto | 0 |
| AM-0066 | FUNAI: geoprocessamento de terras indígenas | dados de territórios (terras indígenas, aldeias) | WFS aberto em geoserver.funai.gov.br, com download em shapefile, KML, CSV e XLSX. | não iniciado | proposto | 0 |
| AM-0067 | Fundação Cultural Palmares: certificação quilombola | certidões de autodefinição de comunidades quilombolas | Lista de comunidades certificadas numa planilha Google Sheets, atualizada mensalmente, exportável. | não iniciado | proposto | 0 |
| AM-0068 | MAPA: legislação de vinhos e bebidas | normas e registro de bebidas | Página aberta em gov.br com PDFs. A consulta de estabelecimentos registrados não foi encontrada nesta rodada. | não iniciado | proposto | 0 |
| AM-0069 | INCRA (RTID quilombola), ISA (Povos Indígenas no Brasil), Museu do Índio | territórios quilombolas, estudos e acervos indígenas | Não abertos nesta rodada. | não iniciado | proposto | 0 |
| AM-0070 | Grupo de discussão nimuendaju (Google Groups) | lista de discussão por e-mail com arquivo na web, por onde circulam artigos e textos sobre línguas e culturas indígenas | Não conferido: groups.google.com/g/nimuendaju não abriu desta sessão em 17/12/2026 (a rede da sessão não liberava o host). Falta medir o robots.txt, os termos e se o arquivo do grupo é público e publica feed. | não iniciado | proposto | 0 |
