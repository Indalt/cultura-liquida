# Conferência do CLV02 e junção de prova (24/12/2026)

Feita pelo Claude Code (Opus 5.6) só em cópias: seis agentes conferiram uma parte cada um e um sétimo tentou derrubar os achados importantes (cerca de 1,3 milhão de tokens). As contagens "impede" abaixo são dos agentes; o cético reduziu a duas as que impedem consolidar (o portão que reprova sempre e a agenda desligada), as duas consertadas neste ramo.

**O que este ramo tem:** o ramo de 17/12 do culturaliquidav02, as rotinas de 14 a 23/12 do cultura-liquida (sem conflito) e os consertos: dado pessoal mascarado no título, na citação e na saída do portão; endereço do robô do GitHub e e-mail fictício entre os permitidos; agenda diária religada; 10 Faltas de busca acertadas; LF nos testes; dois casos novos na trava.

**Prova:** a suíte deu 678 OK, 0 FALHA e 3 PENDENTE (os do kit, antigos).

**Achado sem veredito do cético (n. 51), conferido depois:** os números do acervo 4D batem com `data/relatorio_auditoria_forense_147_clbs.json` do clb-coleta-4d (15 de 147 com fonte aprovada; 122 com modo de fazer sintetizado por IA).

**Causa das 9 reprovas de 10 a 22/12:** a mesma Entrada (EN-52175), com um @perfil no resumo; vista nos comentários do Issue #1.

## Resumo por fatia

### backlog-a
Dos 16 itens da fatia, a leitura no código, no dado e nos comandos dá o seguinte.

Ligados ao caminho real no código, mas ainda sem rodada real, porque as rotinas de 14 a 23/12 rodaram com o código antigo:
- 58: a parte da coleta nova.
- 140: o detector de bebidas.
- 61, 49, 55 e 68.

Mecanismo ligado, mas sem nenhum dado real que o acione:
- 52: nenhuma ficha tem o campo da proibição.
- 49: não há nenhuma Entrada retirada.

Ligados pela metade:
- 148: só 2 habilidades receberam script preparatório. O script que monta grafo e ficha não é citado por nenhuma.
- 141: a medida de custo tem habilidade própria, mas o montador de grafo está solto.
- 143/144: o script de tensões só alimenta a vista do grafo.

Avulsos, sem quem os chame fora dos próprios testes:
- 62: transcricao_oral.py.
- 140: alcance_consultas.py.
- 148: levantar_habilidades.py.
- 141: montar_grafo.py.
- fila_clb_candidatas.py.

Texto ou conteúdo:
- 145: o glossário existe, mas a troca de nomes não foi feita.
- 146: feito, com registro de leis conferidas.
- 147: feito só para a cajuína.

Item 94: a limpeza não tirou nada, e o inventário que a prova conta teste sintético como uso.

Nada na fatia impede consolidar. "Resolvido" no TRILHAS.md quer dizer, em vários itens, "há script com teste", não "a ferramenta já faz". Pela minha leitura, passam a "em parte": 58, 140, 148, 62, 94, 145 e 52. O 69 e o 141 já estavam assim.

Antes de juntar, faltam duas coisas: migrar 4 Faltas novas da rotina antiga e encerrar 6 já resolvidas (10 problemas no faltas_busca.py --conferir). Depois, o ganho maior está em ligar os scripts soltos e preencher a proibição nas fichas.
FORA: A suíte inteira (roda à parte) e o resultado dos casos da fatia: rodei comandos avulsos, não o rodar_testes.py; O GitHub: se o rótulo entrada-link existe, se a rotina nova já rodou e por que o portão reprovou de 17 a 22/12; As leis citadas no kit (item 146) e os links das fontes: não abri a internet; O conteúdo pedagógico das aulas e o texto inteiro do kit; Os itens das frentes regras, relatórios, rotinas, trava, exportar, fundação e legal; A autenticidade das confirmações de Vicente em testes/confirmacoes-testes.jsonl; A retirada das referências D-nnn e insumo n dos comentários do código, que notei em fila_ia.py e wayback.py, mas não avaliei

### backlog-b
A maior parte da fatia está feita de verdade: há código, dado e teste, e as provas que rodei passaram. Mas a junção não pode ir ao ar como está, por três motivos.

1. O portão da camada 1 reprovaria todo dia na versão consolidada. A limpeza de 17/12 (commit 290bb7bf) pôs em três workflows o e-mail do robô do GitHub, e a própria busca de dado pessoal o acusa. O validar.yml também falharia.
2. O v02 não resolve o caso da EN-52175. A citação do resumo e o título continuam gravados sem nenhum filtro. O menor conserto é mascarar o dado pessoal na função citacao() do pretriagem.py e no título. Testei a máscara da citação fora do repositório e funcionou.
3. O rotinas.yml da junção está com a agenda diária desligada. Levado assim ao repositório original, para a coleta.

Quando o portão reprova por dado pessoal, ele também perde o próprio log e copia o @perfil para o Issue. Em 23/12 o portão passou no original, mas o defeito continua lá.

Ligado ao caminho real:
- rotina ou relatório do dia: 111, 137, 135, 101 e a vistoria do 104
- validador e conta de μ e λ: 123 e 97
- gravador e rotina com IA: 77 e 128
- portão da camada 2 e workflows: 70 e 129; do 126, a parte que está no repositório
- log e medida: 46 (a recusa de marca errada), 136, 139, logs com 0 e a saída do orcamento.py

Só script chamado por habilidade ou pela suíte: 53, 67, 87 e 112; do 46, a busca de ID reaproveitado. O 63 funciona, mas pede chamada com --execucao ou --data.

Em parte, como o próprio v02 diz: 126, 104, 132 e O3.

As regras 77, 87, 97, 112, 123 e 128, que a pauta do K-004 reservava a Vicente, foram decididas pela IA por precedente e pedem a ratificação dele.
FORA: A suíte inteira, que roda à parte.; O Issue do GitHub, os registros do Actions, os segredos e as regras de proteção do main: sem internet.; O conteúdo da EN-52175, que não está em nenhuma cópia: a causa das reprovações de 17 a 22/12 vem do pedido e bate com a falta de log nesses dias, mas não a vi diretamente.; A confirmação das falas e dos 'Confirmo' de Vicente nas conversas do Duet.; As leis citadas nas regras, não reabertas na fonte oficial.; A rotina com IA de verdade: só vi os testes com dados de exemplo.; O validar_acervo.py no acervo real: passou de 1 minuto, com a máquina ocupada, e o resultado não foi confirmado.; Os itens das frentes achar, casa e coleta, e o resto do TRILHAS.md fora desta fatia.

### ponta-a-ponta
Conferido no junta, por leitura e por execução, sem IA e sem internet.

RESPOSTA CURTA: a cajuína está quase pronta como conteúdo. Ficha, grafo, cálculo dos graus, exportações e aulas rodam e batem. O que não está pronto: (1) o site publica o que a própria política manda reter; (2) a coleta diária do original reprovou em 9 dos 14 commits de rotina de 10 a 23/12, sem gravar o motivo; (3) a leitura com IA nunca rodou de ponta a ponta nesta forma e está desligada; (4) depois da leitura, nada leva a Evidência nova ao Termo, à ficha e ao grafo. A afirmação do Duet sobre o K-118 (o site "gera e confere com a política real" e "retém" os marcados) não se confirma no código.

PASSO A PASSO
- Entrada em bruto: existe e roda. São 3.209 Entradas: 3.175 em bruto, 28 extraídas e 6 em quarentena. A agenda está ligada no original e desligada no v02 e no junta.
- Leitura (avaliador), releitura (auditor) e portão da camada 2: construídos. A leitura está desligada por chave. As 520 Evidências do acervo têm data de 29 e 30/10; não entrou nenhuma depois disso.
- Evidência e Proposição: 520 e 427, contrato válido. Só 80 Evidências estão marcadas como conferidas na segunda leitura.
- Termo, ficha e grafo: prontos para a cajuína, e o recálculo bate. A atualização a partir de Evidência nova não está na rotina.
- Site: o gerador roda, mas hoje sai com 0 fichas, porque a CL-0001 está em "ficha montada". Simulei a publicação numa cópia, e saiu material que a política manda reter.
- Aulas: a conferência passa. Falta a leitura de Vicente.

O QUE FALTA, EM ORDEM, PARA A VERSÃO ESTÁVEL
1. Trabalho da sessão, sem IA: achar por que o portão diário reprova e fazer o motivo ficar gravado. A hipótese mais forte é dado pessoal em Entrada nova do Oasisbr; confirmar no Issue do relatório do dia ou no log do Actions.
2. Ato de Vicente: dizer qual repositório é o oficial e autorizar a junção. Trabalho da sessão: levar o junta para lá e religar a agenda só nele.
3. Trabalho da sessão, sem IA: ligar a política ao site, com teste, e resolver o estado de publicação que hoje mora em dois lugares.
4. Leitura curta de fonte: preencher o autor das 34 Fontes. Isso libera a maior parte dos registros retidos.
5. Ato de Vicente: ler as aulas da cajuína, o que fecha o K-121.
6. Ato de Vicente: autorizar o gasto de IA. Depois, uma rodada de prova com 1 lote e, passando, ligar a chave. As faixas 1 e 2 (108 Entradas) levam cerca de 3 semanas; as faixas 1 a 3 (1.825), cerca de 38.
7. Trabalho da sessão: a etapa que leva Evidência nova a Termo, ficha e grafo.
8. Atos de Vicente, só se quiser o site no ar: mudar a regra "Não publicar site", confirmar a licença CC BY 4.0, marcar a ficha como publicada e escolher a hospedagem. Antes disso, a página precisa de texto para o público.

PODE ESPERAR, sem impedir a versão estável da cajuína: hemerotecas, Biblioteca Curt Nimuendajú e grupo nimuendaju (dependem de medir o acesso), SisGen e consentimento Tremembé (só para outras bebidas), termos do Internet Archive, ilustrações, legado e testes com Gemini.

Meu trabalho não mudou nada nos repositórios. As cópias de prova estão em C:/Users/alqui/AppData/Local/Temp/claude/s/452923926762/scratchpad/fatia_produto.
FORA: O motivo exato das reprovas do portão em dezembro: está no Issue do relatório do dia e no log do GitHub Actions, que exigem internet.; O estado real do gatilho da rotina do Claude na conta da nuvem, e se os segredos ROTINAS_TOKEN e GEMINI_API_KEY existem no repositório que vier a ser o oficial.; A suíte inteira de testes e a trava, que rodam em outra frente.; O contrato em Lean (contratos/ColetaVerificada.lean): não o rodei; só o medidor em Python.; A busca de dado pessoal na árvore inteira (procurar_dado_pessoal.py --git): passou do tempo que dei (quase 2 minutos, com a máquina ocupada) e não deu resultado. Fica sem conferir nesta fatia.; A qualidade do conteúdo da ficha, das aulas e da Fundação v0.3: conferi por script e por trechos, sem leitura completa.; A lista inteira dos 518 registros retidos: vi o total e as 44 primeiras linhas.; O texto das leis citadas pela política: não reabri as fontes oficiais.; A pasta de trabalho de Vicente em C:/Antigravity, com mudanças ainda não gravadas no Git: não a comparei com o junta.

### perdas
Nada do acervo nem das regras se perdeu de forma grave entre a base (c1083659) e o ramo do v02. Só um arquivo foi apagado (scripts/orcamento.py, saída prevista na fala 14/D-060) e três mudaram de lugar em relação à base. As 50 decisões (D-015 a D-064) estão palavra por palavra em trilhas/decisoes/ESSENCIAS.md, e os Anexos A e B estão idênticos.

O v02 serve de base para consolidar, mas não por cópia direta. Antes é preciso:
1. Religar a agenda da rotina diária, que o v02 desligou. Se entrar assim no repositório original, a coleta de todo dia para.
2. Desfazer a troca de "Vicente" por "curador" na trava dos testes. No projeto, "curador" também é o nome do agente da sessão principal, e o teste original recusava justamente essa confirmação.
3. Vicente dizer se aceita a F-0032 (falas de pessoas), que a IA passou para "liberado".
4. Juntar à mão o RETOMAR e o manutencao.py que estão staged no computador. O patch dá conflito e quebra o caso travado "casa limpa", até no original.

Como juntar o RETOMAR: usar o formato curto novo como o único RETOMAR, atualizar os itens que o v02 diz ter fechado e deixar o texto longo do v02 no histórico do Git. O lugar (raiz ou trilhas/) tem de ser um só; a raiz é o que o AGENTES já lê.
FORA: scripts/validar_acervo.py não terminou em 60 segundos e não deu saída: não confirmo se o acervo da junção passa no contrato.; A vistoria completa (manutencao.py) passou do tempo; rodei só os olhares contexto, decisoes, quadro, harness, agenda, retomar e raiz. O olhar 'referencias' não deu saída em 58 segundos.; Não rodei a suíte inteira (roda à parte).; Não li o conteúdo da Fundação v0.3 (641 linhas mudadas); só conferi os Anexos A e B.; Não conferi as mensagens de Vicente no Duet que as confirmações citam: estão fora do repositório.; Não conferi na fonte as leis citadas nas decisões jurídicas do v02.; Das 339 Entradas mudadas pelas rotinas abri uma, e não li os 52 textos das Faltas de busca um a um; comparei por campo.; Não conferi os 33 itens do backlog dados como resolvidos, nem o conteúdo das aulas e do kit que mudaram.; Não abri a pasta C:/Antigravity/Cultura Líquida - versão nova; só vi os nomes no primeiro nível.

### fundacao-legal
A Fundação v0.3 é boa base e pode entrar como texto a aprovar. Os Anexos A e B estão iguais aos da v0.2, o verificador do projeto deu 0 achados e as D-030 a D-064 não mudaram de conteúdo. Mas ela contradiz em cinco pontos o que a própria versão junta faz, e o verificador não pega isso, porque confere presença de termos, não coerência.

O Duet decidiu cerca de 20 regras novas. Quase todas são técnicas, provisórias e reversíveis: Vicente não precisa ver uma a uma. As que mexem em poder dele são poucas: duas Faltas jurídicas foram dadas como liberadas sem ele, a pergunta aberta sobre a IA em escala foi dada por respondida, e o nome "curador" passou a valer ao mesmo tempo para a IA e para Vicente.

O QUE VICENTE PRECISA VER (4 itens):
1. Se aceita a liberação da F-0032 (falas de pessoas no documento do Iphan, no site só pelo papel) e da F-0003 (o Git público segue o padrão de links e citações curtas).
2. Se a licença do acervo é CC BY 4.0, com o projeto apresentado como documentação cultural.
3. Se a regra de conhecimento tradicional para as outras bebidas vale como ficou. Ela parte de uma proposta dele do K-110.
4. A leitura e a aprovação da v0.3, começando pelos §2.1 a §2.3, depois de corrigidas as contradições.
A IA em escala só volta a ele depois da auditoria do sprint, como a D-062 manda.

ANTES DE JUNTAR, sem ele: tratar as agendas das rotinas, que estão desligadas na versão junta; separar os dois sentidos de "curador"; corrigir as contradições da v0.3.

Sobre a base das decisões: a liberação de 14/12 cobre tratar as questões legais lendo as leis. Ela não diz que a IA pode dar uma Falta por liberada, e a D-020 diz que o jurídico nunca autoriza. Por isso trato as duas liberações como proposta a confirmar, não como erro de má-fé.
FORA: Não abri as páginas das leis nem confirmei se a leitura jurídica está certa; vi só que o script bate com os fragmentos guardados em 14/12.; Não rodei a suíte inteira nem testei as regras novas uma a uma; li as decisões, o texto das regras e parte dos dados.; Não li a v0.3 inteira linha a linha: li a maior parte da diferença contra a v0.2 e pulei trechos do §9, do Anexo C, do Anexo D e da tabela do Anexo E.; Das decisões das frentes achar, casa, coleta, exportar, junção, relatórios, rotinas e trava, li o título e o começo de cada decisão aplicada, não cada bloco completo.; Não vi as conversas do Duet; as falas de Vicente de 14 e 17/12 vêm do que RETOMAR.duet.md e os registros transcrevem.; Dos 109 registros de testes mudados, 90 apontam uma única mensagem geral de 17/12 (limpar os testes do mesmo hábito) e 15 apontam um 'Confirmo' específico, de 14 e 17/12. Não conferi se cada mudança cabe nessa autorização; é da fatia de testes.; Não conferi no GitHub a proteção real do main nem o estado das agendas; usei só o que está nos arquivos.

### derivacoes
Nenhuma das outras derivações substitui o candidato (v02 mais as rotinas), e pouca coisa delas vale trazer.

1) 'Versão nova' (Hermes): guardar como origem. A leitura em GPU é real: 288 Entradas lidas, 626 trechos localizados por script e 410 dados como fiéis pelo mesmo modelo. Mas só 36 desses falam de cajuína, vindos de 14 Entradas, e não há texto guardado para conferir. Aproveitar só essas 14 Entradas como prioridade de leitura e a medida de custo.

2) Acervo 4D: aproveitar só nome e link das 15 bebidas com fonte aberta, como candidatas. As outras 132 não servem como dado: 131 estão em quarentena ou sem fonte e 1 é relato de divulgação. Em 122 das 147, o modo de fazer é síntese de IA.

3) Notas do AGENTES: ele se diz parado, mas a nota ainda manda produzir T1 a T6 no caminho antigo. É preciso encerrar isso por escrito para não haver dois agentes em cópias diferentes. A pasta CL01 tem um T2 que essas notas desconhecem: guardar como origem.

4) Habilidades do Duet: ignorar na consolidação. A destravar-projeto é um método geral, útil fora do repositório.

O que impede juntar agora: o RETOMAR.md e a manutencao.py do computador de Vicente têm mudanças não gravadas que o candidato não tem, e ele mexeu nos mesmos arquivos. É preciso salvá-las primeiro.
FORA: Não abri nenhum link na internet: 'fonte aberta' nas 15 bebidas é o que o relatório do acervo 4D registrou, não conferência minha.; Não conferi os trechos da leitura do Colab contra o texto da fonte, porque o texto não foi guardado.; Não abri 'Cultura Liquida - privado' (backup), 'Hub Bebidas Brasileiras', o zip do CL01 nem o Drive.; No CL01 vi só a lista de arquivos e o relatorio-T2.md; não rodei os testes dele nem comparei o exportador com o do candidato.; Não li por inteiro os cerca de 90 textos de retrato, notas e dossiês da 'versão nova', nem as conversas copiadas em 01_catalogo/conversas. Não verifiquei se há dado pessoal neles; convém checar antes de levar qualquer um a repositório público.; O arquivo _pacote_6faca3/relatorio_rodada.json não abriu (acesso negado); não tentei contornar.; Do _agentes_hermes_colab_d1ca1cef.py vi só o começo: é um executor gerado para o Colab, com o projeto embutido, sem sinal de produto próprio.; Não rodei os testes das habilidades (pedem Lean 4.36.0) nem conferi os 33 de 38 itens que o v02 diz ter resolvido: isso é de outra fatia.


## Achados importantes, com o veredito do cético

```
[0] backlog-a | importante | confirmado
  A: 58: as pegadas antigas não reabriram, e o cache que o TRILHAS supõe existir não está no caminho padrão desta máquina. A regra nova só alcança o que for coletado daqui em diante.
  E: reavaliar_pegadas.py --simular: '0 pegada(s) reaberta(s); 7892 sem metadados no cache'. As 29.201 pegadas e as 3.205 Entradas com regra gravada estão em pretriagem-0.1. O cache fica na pasta temporária (scripts/metadados.py:45-46), que no GitHub Actions se perde a cada rodada. Nenhum workflow chama reavaliar_pegadas.py.
  ACAO: Mudar o estado do 58 para 'em parte'. Planejar uma recoleta dos metadados das pegadas 'fora' (sem IA, pelas fontes já abertas) e rodar reavaliar_pegadas.py na mesma execução.
  CET: Rodei reavaliar_pegadas.py --simular: 0 reabertas, 7892 sem metadados no cache. As 29.201 pegadas têm pretriagem-0.1 e nenhum workflow chama o script. Ressalva: o próprio TRILHAS.md:32 diz que reabrir as pegadas reais pede o cache; o exagero está só no rótulo 'resolvido'.
[1] backlog-a | importante | confirmado
  A: 55: juntar as rotinas do original com o código novo deixa 10 problemas nas Faltas de busca, e nem o portão nem a vistoria os vê.
  E: faltas_busca.py --conferir em junta sai com código 1. F-50004, 50008, 50012, 50018, 50026 e 50032 seguem abertas com o Recorte já percorrido. F-50045 a F-50048 têm o tipo antigo 'outro'. scripts/portao.py e scripts/manutencao.py não citam faltas_busca.
  ACAO: Na consolidação, rodar faltas_busca.py --migrar (a simulação passa as 4), encerrar as 6 resolvidas e pôr o --conferir no portão da camada 1.
  CET: faltas_busca.py --conferir saiu com código 1 e 10 problemas (as 6 abertas e as 4 com tipo 'outro'); --migrar --simular passa as 4. Só recorte.py cita o módulo; portão e vistoria não. É limpeza rápida, não impede consolidar. O achado 35 é o mesmo.
[2] backlog-a | importante | confirmado
  A: 52: nenhuma ficha real tem a proibição preenchida. O bloqueio só age nos casos sintéticos.
  E: Contagem em ambientes/AM-*.json: 0 de 70 com proibicao_expressa. trilhas/clv02/decisoes/coleta.md:40 admite que 'as fichas atuais não têm o campo'. A nota do AM-0040 já diz que os termos do Google proíbem o acesso automatizado que contrarie o robots.txt. Nem a habilidade ficha-de-acesso nem o agente rastreador citam o campo.
  ACAO: Preencher o campo nas fichas em uso e nas que já têm proibição conhecida. Acrescentar o campo à habilidade ficha-de-acesso. Até lá, o item está em parte.
  CET: 0 de 70 fichas têm proibicao_expressa, e nem a habilidade ficha-de-acesso nem o rastreador falam em proibição. Além do AM-0040, as fichas AM-0049 (Meta) e AM-0051 já dizem em texto que os termos proíbem coleta automática, sem o campo preenchido.
[3] backlog-a | importante | confirmado
  A: 62: transcricao_oral.py é script avulso. Nenhum agente, habilidade, rotina ou outro script o chama, e ele não transcreve.
  E: grep por transcricao_oral em scripts, .github e .claude: nenhum uso além dele mesmo. Fora disso, só aparece em testes/clv02-casa/casos.json e testes/trava-testes.json. A transcrição tem de vir pronta. As falas de teste são inventadas.
  ACAO: Marcar como em parte. Ligar o script à habilidade extrair-evidencia e fazer uma prova com um depoimento público real. A decisão sobre oralidade (P48) continua com Vicente.
  CET: A busca só acha transcricao_oral no próprio script, em testes/clv02-casa e na trava. O TRILHAS.md:38 marca o item 62 como 'resolvido'.
[4] backlog-a | importante | confirmado
  A: 140: a coleta não foi ampliada para bebidas nativas. Só o detector mudou, e ele lê o que as mesmas 8 Consultas já trazem.
  E: ambientes/consultas tem CO-0001 a CO-0008, e só o CO-0008 mudou, em 1 linha. O insumo pede 'as rotinas achando também CLB nativas'. alcance_consultas.py não é chamado por rotina, relatório nem habilidade, só por testes/clv02-achar/casos.json.
  ACAO: Mudar para 'em parte'. Pôr o alcance no relatório do dia e abrir Consultas pelos termos nativos que as fontes derem, pela regra.
  CET: São 8 Consultas, e o diff desde c1083659 é uma linha: o nome do CO-0008 perdeu 'do piloto'. alcance_consultas só aparece em teste. Ressalva: o RETOMAR.duet.md diz que fontes novas entraram na agenda, mas desligadas.
[5] backlog-a | importante | parcial
  A: 141 e 148: o script que monta grafo e ficha existe, mas nenhuma habilidade ou agente o usa. A IA continuaria fazendo esse trabalho.
  E: montar_grafo não aparece em .claude, e só clb_sem_termo.py o cita. levantar_habilidades.py: 'gerar-grafo: 6 passo(s); pede leitura 6' e 'montar-ficha: 7 passo(s); pede leitura 6'. Na cajuína, montar_grafo --comparar acerta os 34 pares Processo·W do acervo, mas o insumo X só bate em 2 de 34 e há 3 pares a mais.
  ACAO: Citar montar_grafo.py como primeiro passo de gerar-grafo e montar-ficha, com X e a ordem do gesto deixados para a leitura. Corrigir o estado do 148 para 'em parte': só 2 habilidades mudaram e a economia não foi medida.
  CET: O fato está certo: nada em .claude cita montar_grafo, e o --comparar dá 34 pares em comum, 3 a mais e X igual em 2. Mas o TRILHAS.md:34 já marca o 141 como 'em parte'; só o 148 está como 'resolvido'. preparar_extracao e abonar_termo já entraram em duas habilidades.
[6] backlog-a | importante | parcial
  A: 94: a limpeza não tirou nada do código, e a prova é fraca, porque conta teste sintético como uso.
  E: trilhas/2026-11-20_K-127/lista.md, lote 6: 'O que saiu do código: nada'. O inventario.py soma 'testes' aos lugares de uso vivo. Assim, alcance_consultas, levantar_habilidades, transcricao_oral, montar_grafo e fila_clb_candidatas passam sem uso real. O --conferir não terminou em 110 s aqui, com a suíte rodando ao lado.
  ACAO: Separar no inventário 'usado no caminho real' de 'usado só em teste'. Ligar ou retirar os avulsos. Medir o tempo do --conferir com a máquina livre, porque ele está na suíte que o portão diário roda.
  CET: A lista.md:163 diz 'O que saiu do código: nada' e o inventario.py conta testes/ como uso vivo (linhas 3 e 26). Mas a regra escrita do lote era essa, e o orcamento.py saiu do código em outra frente. Não medi o tempo do --conferir.
[7] backlog-b | impede | confirmado
  A: Na junção, o portão da camada 1 reprova sempre, mesmo sem coleta nova: a busca de dado pessoal acusa o e-mail do robô do GitHub que a limpeza de 17/12 pôs nos workflows, e também um e-mail fictício de teste.
  E: `scripts/procurar_dado_pessoal.py --git` em junta: 4 ocorrências em 7.594 arquivos: .github/workflows/entrada-link.yml:47, rotina-ia-juncao.yml:68 e rotinas.yml:61 (o trecho depois de `[bot]` é lido como @perfil) e testes/clv02-higiene/raiz-json-limpa/esquemas/coisa.schema.json:12 (e-mail fictício). A mesma busca em .github, scripts, esquemas e testes/clv02-higiene dá 0 em orig e 0 no main do v02. Origem: commit 290b
  ACAO: Antes de consolidar, pôr o endereço do robô em PERMITIDOS (scripts/procurar_dado_pessoal.py) na forma que o padrão captura, `@users.noreply.github.com`, com o motivo. Pôr o arquivo de teste em FIXTURES_COM_DADO_FICTICIO. Criar um caso na suíte que rode a busca nos workflows reais.
  CET: Passei a função achar nos arquivos: acusa '@users.noreply.github.com' em entrada-link.yml:47, rotina-ia-juncao.yml:68 e rotinas.yml:61, e o e-mail fictício em coisa.schema.json:12. O portao.py e o validar.yml:26 chamam essa busca. O orig não tem essas linhas. Impede mesmo: é defeito novo do ramo de 17/12. A busca completa não terminou em 100 s aqui, com a máquina ocupada.
[8] backlog-b | impede | confirmado
  A: O v02 não resolve o caso da EN-52175: o recorte grava a citação do resumo e o título sem olhar dado pessoal. O @perfil só é visto depois, no portão, que descarta o dia inteiro.
  E: scripts/recorte.py:294-300 grava `titulo` e `citacao_resumo` direto; scripts/pretriagem.py:76 (`citacao`) só corta o texto. Nem recorte, pretriagem, deduplicar ou reavaliar_pegadas chama a função `achar` de procurar_dado_pessoal. Prova em junta com resumo fictício: a citação saiu com o @perfil e o e-mail inteiros, e `achar` acusou os dois. O descarte do dia está em rotinas.yml, passo 'Gravar na ramificação das rotina
  ACAO: Menor conserto: em pretriagem.citacao(), trocar cada ocorrência de `achar(texto)` por '[@perfil omitido]', '[e-mail omitido]' e assim por diante, antes de devolver. Isso cobre recorte, reavaliar_pegadas e migrar_entradas. Fazer o mesmo com o título em recorte.py:298. Testei a máscara da citação fora do repositório: a citação sai mascarada e `achar` devolve lista vazia. Incluir caso de teste com resumo fictício. O nome de pessoa da tabela privada não é coberto por essa troca.
  CET: Testei pretriagem.citacao com texto fictício: o @perfil e o e-mail saíram inteiros, e achar acusou 2. O recorte.py grava título e citação sem filtro. O defeito já existe no original. Não achei a EN-52175 em orig, então a ligação com esse caso fica sem prova minha.
[9] backlog-b | impede | confirmado
  A: O rotinas.yml da junção está com a agenda diária desligada. Levado ao repositório original como está, a coleta de todo dia para.
  E: junta/.github/workflows/rotinas.yml:10-13: `schedule` e `cron` comentados, com o texto 'Agenda desligada neste repositório'. Em orig o `schedule` está ativo (cron 17 9 * * *). Commit c737699e.
  ACAO: Ao consolidar no original, religar o `schedule`. Se a casa passar a ser o v02, ligar lá e desligar no original no mesmo dia, e conferir se o segredo ROTINAS_TOKEN existe no v02 (não dá para ver daqui).
  CET: junta/rotinas.yml tem o schedule comentado e o orig tem o cron '17 9 * * *' ativo. É o mesmo achado dos números 25, 26 e 36: contar uma vez só. O conserto é de poucas linhas e o desligamento foi pedido só para o repositório novo.
[10] backlog-b | importante | confirmado
  A: Quando reprova por dado pessoal, o portão perde o próprio log e copia o @perfil para o Issue do relatório do dia. O defeito está no original e na junção.
  E: scripts/portao.py:53 põe a saída da busca em `erros` e a linha 54 a imprime. scripts/_coleta.py:251-255 recusa o log que tem dado pessoal; simulação: 'SystemExit: log reprovado: dado pessoal de terceiros'. Os 9 dias reprovados de dezembro (10, 12, 15 e 17 a 22) não têm log de portão; os de novembro têm, com motivo rodar_testes ou deduplicar. O passo do Issue em rotinas.yml faz `cat "$T/portao.out"`.
  ACAO: Em portao.py, mascarar o achado (arquivo, linha e tipo, sem o valor) antes de imprimir e de gravar em `erros`. Vicente ou a sessão do cartão deve olhar os comentários do Issue de 10 a 22/12 e apagar o @perfil que tiver saído ali. Não abri o Issue.
  CET: O portao.py põe a cauda da saída em erros e a imprime, o gravar_log recusa log com dado pessoal, e o workflow faz cat do portao.out no Issue. Os 9 dias reprovados de dezembro não têm log de portão; os 19 de novembro têm. O que saiu de fato no Issue não foi visto por ninguém.
[11] backlog-b | importante | confirmado
  A: O portão não reprova sem parar desde 17/12: reprovou de 17 a 22 e passou em 23/12. O defeito não sumiu e deve voltar.
  E: orig, commit 3908c057 (23/12, 'portão: passa'), 2 Entradas novas (EN-52173 e EN-52174) e 596 pegadas. A EN-52175 não aparece em nenhum arquivo de orig nem de junta. No mesmo dia o AM-0022 deu HTTP 502 em RC-50014 e RC-50009 (trilhas/relatorios/rodadas.jsonl). É hipótese, não prova, que a página com o @perfil não tenha sido lida por causa desse erro.
  ACAO: Corrigir a máscara antes da próxima passada completa do AM-0022. Não tratar o 'passa' de 23/12 como conserto.
  CET: O commit 3908c057 (23/12) passou, com 2 Entradas novas, 596 pegadas e HTTP 502 em RC-50014 e RC-50009. A EN-52175 não aparece no orig. O próprio achado se declara hipótese quanto à causa.
[12] backlog-b | importante | parcial
  A: As regras que a pauta do K-004 reservava a Vicente (77, 87, 97, 112, 123, 128) foram decididas pela IA 'pelos precedentes' e já valem no código, sem decisão numerada.
  E: trilhas/planejamento/rodadas/2026-11-27_K-004/reuniao.md:41, 'As regras que só Vicente dá'. trilhas/clv02/decisoes/regras.md diz que foram 'decididas pelos precedentes do projeto'. RETOMAR.duet.md cita falas de Vicente de 14/12 delegando essas decisões, o que não consigo conferir daqui. Em trilhas/decisoes/ não há decisão nova depois da D-064; o que vi mudar nas antigas foi o nome do campo de confirmação.
  ACAO: Mostrar a Vicente as regras em poucas linhas e registrar a ratificação numa decisão numerada. As que mais pesam: R-CT (conhecimento tradicional), R-IH (o que é intervenção humana) e R-PES-JUNCAO (quando dois nomes são a mesma pessoa).
  CET: O fato está certo: a pauta reservava essas regras a Vicente, a regras.md diz 'decididas pelos precedentes' e o registro para na D-064. Mas o RETOMAR.duet.md traz falas dele de 14/12 ('Nada tem de precisar de decisão minha', 'o resto nada depende de decisao minha'), que não dá para conferir aqui. Se forem reais, falta registrar a delegação e informar, não perguntar tudo de novo.
[13] backlog-b | importante | confirmado
  A: Itens 53, 67, 87 e 112: as regras e os scripts existem e passam nos testes, mas nenhum passo automático os chama. Só agem quando o agente jurídico usa a habilidade.
  E: Busca por `triagem_fixa` em scripts/portao*.py, gravar_extracao.py, validar_acervo.py e nos roteiros de ambientes/rotinas-ia: nenhum resultado. `conferir_guias.py` e `via_de_acesso.py` só são citados na SKILL da triagem-juridica e em regras/REGRAS.md. `conferir_normas_triagem.py` e `medir_triagem_fixa.py` só rodam pela suíte.
  ACAO: Consolidar como está, mas não ler 'resolvido' como 'automático'. Antes de ligar a leitura com IA, pôr a triagem fixa (sem IA) como passo do portão da camada 2 ou do gravar_extracao.py.
  CET: triagem_fixa só é citada por clb_sem_termo.py, medir_triagem_fixa.py, a habilidade triagem-juridica, regras e testes. Nenhum portão nem gravar_extracao.py a chama.
[14] backlog-b | importante | confirmado
  A: Item 126: a barreira contra a rotina com IA enviar ao main depende de a própria rotina ligar o gancho e a variável CL_GRAVADOR. O v02 marca 'em parte', e está certo.
  E: scripts/guarda_push.py devolve 0 quando CL_GRAVADOR não é 'rotina-ia'; .githooks/pre-push só vale com core.hooksPath. O teste erro-guarda-push-main reprova o main, como esperado, e o conferir_workflows.py passa em 7 workflows.
  ACAO: Antes de ligar a chave da leitura em bruto, Vicente cria no GitHub a regra de proteção do main, com o caminho da junção liberado.
  CET: O guarda_push.py devolve 0 quando CL_GRAVADOR não é a rotina com IA, e o pre-push depende de core.hooksPath. O TRILHAS.md:66 já diz isso e marca 'em parte'. O conferir_workflows passa em 7. Só pesa quando a leitura com IA for ligada.
[15] ponta-a-ponta | impede | confirmado
  A: O site não aplica a política de publicação registro a registro: publica Evidências que a própria política manda reter, e a conferência do site não acusa. A afirmação do Duet de que o site 'retém' ou 'omite' esses registros é falsa no código.
  E: A função que decide registro a registro, pode_publicar (scripts/politica_publicacao.py:205), só é chamada dentro do próprio politica_publicacao.py; não há chamada em scripts/site_publico.py. A linha 402 e seguintes imprimem 'o site as omite'. Prova numa cópia com a CL-0001 marcada como publicada: dados/CL-0001.json saiu com 249 Evidências, e as 249 são retidas por pode_publicar (mais a PR-0011). site_publico.py --con
  ACAO: Fazer site_publico.py (e a vista do grafo que ele gera) chamar pode_publicar para cada Proposição e Evidência, dizer na página quantas ficaram de fora e fazer o --conferir reprovar registro retido. Escrever antes um teste que falhe hoje. Não marcar a ficha como publicada até lá.
  CET: Refiz numa cópia: o site saiu com 249 Evidências, todas retidas por pode_publicar, e 1 de 170 Proposições também; o --conferir deu 0 problema. A gravidade está alta: impede publicar, não consolidar, porque nenhuma ficha está publicada e o site é proibido. Atenuante: o campo com o texto do Trecho não vai aos dados. Agravante: o código P-0005 saiu numa nota do CL-0001.json, contra a condição da F-0032.
[16] ponta-a-ponta | impede | confirmado
  A: A coleta diária do original está quase parada: de 10 a 23/12 houve 14 commits de rotina e 9 reprovaram no portão, inclusive todos os de 17 a 22/12. Em dia reprovado, nada do que foi coletado é gravado.
  E: git log do orig: reprova em 10, 12, 15, 17, 18, 19, 20, 21 e 22/12; passa em 11, 13, 16 (duas vezes) e 23/12. trilhas/relatorios/rodadas-reprovadas.jsonl: 'nada da rodada foi gravado'. Depois de 13/12, as rodadas gravadas do AM-0022 trouxeram 0 (16/12) e 2 (23/12) Entradas novas, contra 73 em 11/12 e 72 em 13/12 (trilhas/relatorios/rodadas.jsonl). O junta tem o mesmo portão, então a consolidação sozinha não conserta.
  ACAO: Ler o motivo no Issue do relatório do dia ou no log do Actions de 17 a 22/12 (não olhei, por ser internet), consertar a causa e só então contar a coleta como andando.
  CET: O git log do orig mostra 14 commits de rotina de 10 a 23/12, com 9 reprovas (10, 12, 15 e 17 a 22). O AM-0022 trouxe 73, 72, 0 e 2 Entradas novas em 11, 13, 16 e 23/12. Já é problema do original; não é motivo para deixar de consolidar.
[17] ponta-a-ponta | importante | confirmado
  A: Quando o portão reprova por dado pessoal, o motivo se perde: o log do portão também é recusado. É a causa mais provável das reprovas de dezembro, mas não está provada.
  E: Nos 9 commits reprovados de dezembro falta o arquivo portao-rotina; nos reprovados de 05 a 26/11 ele existe (git show --stat de cada um). Reproduzi o mecanismo: uma linha de log do portão com telefone ou e-mail no erro dá 'log reprovado: dado pessoal de terceiros' em Execucao.gravar_log (scripts/_coleta.py:251-255); com erro de deduplicar ou de validar_acervo, o log é aceito. scripts/portao.py copia para o erro o fim
  ACAO: Mascarar o valor na saída que vai ao log do portão, manter arquivo, linha e tipo, e gravar em rodadas-reprovadas.jsonl qual checagem reprovou. Se a causa se confirmar, segurar só a Entrada com dado pessoal, sem derrubar a rodada inteira.
  CET: O mecanismo está no código (portao.py, _coleta.py gravar_log) e a falta do log só em dezembro combina com ele. A causa segue provável, não provada, como o achado diz. Repete o número 10.
[18] ponta-a-ponta | impede | confirmado
  A: A leitura com IA nunca rodou de ponta a ponta na forma atual e está desligada por chave. Das 3.209 Entradas, 3.175 seguem em bruto.
  E: ambientes/rotinas-ia/rotinas.json: leitura_em_bruto.ligada = false. trilhas/rotina-ia só tem consumo-gemini.jsonl, sem pasta de lote. As 520 Evidências têm data de 29/10 (518) e 30/10 (2). TRILHAS.md, linha do O3: 'Não rodou com IA'. O estado do gatilho na conta da nuvem não foi conferido.
  ACAO: Vicente autoriza o gasto. Rodar 1 lote de prova (16 Entradas), conferir log, portão, junção e relatório do dia, e só depois ligar a chave.
  CET: Em rotinas.json, leitura_em_bruto.ligada é false na rotina do Claude, e trilhas/rotina-ia só tem consumo-gemini.jsonl. Impede 'pronto', não impede consolidar. As datas das 520 Evidências eu não reconferi.
[19] ponta-a-ponta | importante | confirmado
  A: No ritmo calculado, ler tudo leva mais de um ano. O alcance da versão estável precisa ser dito: as faixas 1 e 2 cabem em cerca de 3 semanas.
  E: rotina_ia.py dimensionar: 48 Entradas por rodada semanal, cerca de 1,1 milhão de tokens. fila_ia.py --lote 4000: faixa 1 = 51, faixa 2 = 57, faixa 3 = 1717, faixa 4 = 754, faixa 5 = 596. Conta: 108/48 dá cerca de 3 semanas; 1825/48, cerca de 38; 3175/48, cerca de 66.
  ACAO: Propor a Vicente que 'coleta verificada andando' signifique a rotina ligada e as faixas 1 e 2 lidas, com o resto seguindo na fila.
  CET: Rodei os dois scripts: 48 Entradas por rodada, 1.101.592 tokens, e faixas 51, 57, 1717, 754 e 596 (total 3.175). As contas de cerca de 3, 38 e 66 semanas batem. Vale como estimativa, porque a rotina nunca rodou assim.
[20] ponta-a-ponta | importante | confirmado
  A: Falta a etapa que leva Evidência nova a Termo, ficha e grafo. Mesmo com a leitura ligada, a ficha e o grafo da cajuína não se atualizam sozinhos.
  E: ambientes/rotinas-ia/rotina-semanal.md: 'Uma habilidade por rodada; as outras (registrar-termo, montar-ficha e gerar-grafo...) entram uma de cada vez, em rodadas seguintes, quando esta passar'. A habilidade em uso é só extrair-evidencia. O acervo tem 5 Termos, 2 deles atestados.
  ACAO: Depois do primeiro lote aprovado, definir o passo seguinte: o que é por script (cálculo dos graus, grafo, exportações) roda na junção, e a ficha entra como habilidade própria.
  CET: O rotina-semanal.md:7 diz 'Uma habilidade por rodada' e deixa registrar-termo, montar-ficha e gerar-grafo para depois. O acervo tem 5 Termos; não contei quantos são atestados.
[21] ponta-a-ponta | importante | confirmado
  A: O estado de publicação mora em dois lugares, e o guia de Vicente só fala de um. Seguindo o guia, nada sai no site e nenhum erro aparece.
  E: trilhas/clv02/atos-do-curador.md, ato 2: 'campo estado da CLB (acervo/clb/CL-0001.json)'. O site lê o título da ficha em Markdown (scripts/site_publico.py:12 e 327). Teste numa cópia: só com o JSON em 'publicada', saiu '0 ficha(s) publicada(s)... fora: CL-0001 (status 'ficha montada')', código 0; saiu só depois de mudar também o título de acervo/fichas/CL-0001.md.
  ACAO: Usar uma fonte só (o campo da CLB) ou reprovar no validar_acervo.py quando os dois divergem, e corrigir o guia.
  CET: Refiz: só com o JSON da CLB em 'publicada', o site saiu com 0 fichas e código 0; com o título da ficha mudado, saiu 1. O guia do ato 2 só fala do JSON.
[22] ponta-a-ponta | importante | confirmado
  A: As 34 Fontes estão sem nome de autor, e isso retém mais da metade dos registros da cajuína.
  E: scripts/politica_publicacao.py autoria: '34 problema(s)'. scripts/politica_publicacao.py clb CL-0001 --listar: '518 de 941 Proposições e Evidências ficam retidas'. Nas 44 linhas que vi da lista, o motivo é a falta de autor em todas, menos uma marcada pela F-0025. A política cita a Lei 9.610, art. 46, III (não reabri a lei).
  ACAO: Preencher referencia.autores nas 34 Fontes, pela página de cada obra. É leitura curta de fonte e não depende da leitura em massa.
  CET: Nenhuma das 34 Fontes tem referencia.autores, e o comando autoria dá 34 problemas. As retidas que vi têm esse motivo. A linha '518 de 941' não apareceu no recorte que li.
[23] ponta-a-ponta | importante | confirmado
  A: A página pública da ficha ainda é documento interno: está cheia de códigos e diz que não é publicação.
  E: CL-0001.html simulado: 920 marcas PR-nnnn no texto, 'Falta F-0025' em lista e o trecho 'não é publicação: o piloto não publica (D-032); este texto é teste da ferramenta', vindo de acervo/fichas/educacao/CL-0001.md, seção 1.
  ACAO: Antes de publicar, preparar a versão para o público: códigos recolhidos em nota ou link, fontes citadas por nome e a seção 1 da camada Educação reescrita.
  CET: Na simulação, CL-0001.html tem 920 marcas PR-nnnn, cita a F-0025 e traz 'não é publicação', vindo de acervo/fichas/educacao/CL-0001.md:8. Só importa para publicar.
[24] ponta-a-ponta | importante | confirmado
  A: Publicar o site ainda é proibido pela regra do projeto. Faltam a decisão e os atos de Vicente.
  E: AGENTS.md:136 do junta: 'Não publicar site.' trilhas/clv02/atos-do-curador.md, atos 1 e 2: confirmar a licença CC BY 4.0 e marcar a ficha. TRILHAS.md, K-118: hospedagem não feita.
  ACAO: Decisão de Vicente: a versão estável inclui o site no ar, ou basta o site gerado e conferido na máquina? Se for no ar, registrar a decisão nova, a licença e a hospedagem.
  CET: O AGENTS.md:136 da junta diz 'Não publicar site', e os atos do curador seguem por fazer. É decisão de Vicente e não segura a consolidação.
[25] ponta-a-ponta | impede | confirmado
  A: Na versão candidata, a rotina diária e a do Gemini estão sem agenda. Se o junta virar o oficial como está, a coleta para.
  E: junta/.github/workflows/rotinas.yml:12-13 e rotina-ia-gemini.yml com o schedule comentado. No orig, rotinas.yml:10-11 está ativo ('17 9 * * *'). O texto do workflow diz que a agenda roda só no repositório original.
  ACAO: Escolher um repositório oficial (as referências do código já apontam para Indalt/cultura-liquida) e religar a agenda da rotina diária só nele, no mesmo passo da junção.
  CET: É o mesmo fato do número 9, visto nos dois workflows. Contar uma vez só.
[26] perdas | impede | confirmado
  A: O v02 desligou a agenda da rotina diária. Se for levado ao repositório original como está, a coleta de todo dia para, sem erro nenhum.
  E: junta/.github/workflows/rotinas.yml:10-13, com o cron '17 9 * * *' comentado ('Agenda desligada neste repositório'); o mesmo em rotina-ia-gemini.yml:14-17. A vistoria diz: 'nenhum schedule ativo em .github/workflows'. No original o cron está ativo (D-048: rotina todo dia).
  ACAO: Decidir qual repositório fica como casa e religar o cron de rotinas.yml só nele, no mesmo commit da consolidação. Se a casa for o v02, cadastrar antes o ROTINAS_TOKEN e desligar a agenda no original. Manter a do Gemini desligada (D-056).
  CET: É o mesmo fato do número 9. Um detalhe a favor: o comentário no próprio workflow avisa que a agenda está desligada, então não é defeito escondido no código, mas a parada não daria erro.
[27] perdas | impede | parcial
  A: A trava dos testes foi enfraquecida: antes só 'vicente' confirmava mudança de teste; agora vale 'curador', que no projeto também é o nome do agente da sessão principal.
  E: junta/scripts/trava_testes.py: a checagem passou de != 'vicente' para != 'curador'. O caso da base 'confirmação sem Vicente recusada' usava --confirmado-por curador e tinha de reprovar; o caso novo usa 'auditor'. .claude/agents/curador.md: 'Na prática é o papel da sessão principal' e, logo abaixo, 'É quem fala com o curador'. Contraria a D-059.
  ACAO: Voltar a exigir a pessoa responsável na trava e devolver o caso que recusa a confirmação dada pelo agente. No resto dos textos, usar um termo só para a pessoa (por exemplo, 'responsável') e deixar 'curador' só para o agente.
  CET: A troca está no código (trava_testes.py:167, de 'vicente' para 'curador'), e o caso antigo que recusava 'curador' existia. Mas 'impede' é alto: nos dois lados a trava só confere uma palavra digitada, que qualquer agente pode escrever. O dano é de clareza e de regra; importante.
[28] perdas | importante | confirmado
  A: Todo o sistema usa 'curador' para duas coisas: a pessoa que decide e o agente que executa. Isso deixa ambígua a regra 'para e pergunta ao curador'.
  E: junta/AGENTS.md: na Regra de Ouro e nas Regras vigentes, curador = pessoa; na tabela de agentes, 'curador | sessão principal'. O mesmo em registrar-decisao/SKILL.md ('Quem usa: curador' e 'comentário novo do curador'); o campo confirmada_pelo_curador substituiu confirmada_por_vicente em 35 decisões.
  ACAO: Trocar o termo da pessoa por outro em AGENTS.md, habilidades, esquema de decisão e trava, num lote só, sem mudar comportamento, com a confirmação de Vicente para os casos travados.
  CET: No AGENTS.md:13 e 17 o curador é a pessoa, na linha 96 é a sessão principal; em curador.md:18, o agente curador 'é quem fala com o curador'. As 35 decisões têm confirmada_pelo_curador.
[29] perdas | importante | parcial
  A: 90 das 105 confirmações novas de teste se apoiam numa única autorização geral, e não numa confirmação caso a caso.
  E: testes/confirmacoes-testes.jsonl: 90 linhas com confirmado_por 'curador' e a mesma mensagem ('pode fazer a limpeza e, quando ela quebrar teste, limpar o teste do mesmo hábito'); outras 15 com confirmado_por 'vicente' e um 'Confirmo'. As mensagens estão no Duet; não pude conferi-las. Parte das 90 é de casos novos do próprio v02.
  ACAO: Mostrar a Vicente, numa tela, os 38 casos antigos mudados e os 5 tirados, agrupados por motivo, e perguntar se a autorização geral cobre todos. Gravar a resposta na trilha.
  CET: Os números batem: 90 linhas de 'curador' com um único 'onde', 15 de 'vicente', 38 casos antigos mudados e 5 tirados. Mas só 35 das 90 tocam casos antigos, e em 30 delas o motivo gravado é que o caso não mudou, só os arquivos citados. O que Vicente precisa ver é bem menor que 90.
[30] perdas | importante | parcial
  A: A IA passou uma Falta jurídica sobre falas de pessoas (F-0032, LGPD) de 'não iniciado' para 'liberado', com a própria decisão como comprovante. A regra diz que o juridico nunca autoriza.
  E: acervo/faltas/F-0032.json:20-26 ('liberada com as condições do comprovante; se Vicente ler diferente, volta a não iniciado'); trilhas/clv02/decisoes/legal.md:56-66 ('A F-0032 passa a liberado, com esta decisão como comprovante'). O RETOMAR.duet.md cita Vicente em 14/12 pedindo para tratar as questões legais pela leitura das leis. Conflita com D-020 e D-037. O efeito só aparece quando houver site.
  ACAO: Voltar a F-0032 a 'em andamento' até Vicente ler as condições e dizer sim ou não. Juntar a pergunta aos atos em trilhas/clv02/atos-do-curador.md, onde a F-0032 não aparece no trecho que li.
  CET: O fato está certo: F-0032 'liberado' em 14/12, com a decisão da própria IA como comprovante. Mas há fala relatada dele mandando tratar as questões legais pela leitura das leis, então pode haver delegação. Peso extra: a condição 'sem o código P-nnnn' falhou no site simulado.
[31] perdas | importante | confirmado
  A: A mudança staged em scripts/manutencao.py não entra direto no v02: dá conflito na mesma função, porque o v02 mudou o caminho para trilhas/RETOMAR.md.
  E: git apply --check do patch em junta: 'patch failed: scripts/manutencao.py:242'; com --3way, conflito em olhar_retomar. Encaixado à mão numa cópia, funciona: o RETOMAR curto passa ('em ordem') e o do v02 reprova (156 linhas e 42.597 bytes, sem 'Última passagem' nem 'Em aberto').
  ACAO: Juntar à mão: manter a função do v02, acrescentar o bloco de formato e teto e trocar 'RETOMAR.md' pelo caminho escolhido nas mensagens.
  CET: git apply --check na junta falhou em scripts/manutencao.py:242. A função olhar_retomar do v02 é curta e aponta para trilhas/RETOMAR.md. Encaixe à mão é simples.
[32] perdas | importante | confirmado
  A: A mudança staged quebra o caso travado 'casa limpa', já no repositório original, antes de qualquer junção.
  E: Em C:/Antigravity/Cultura Líquida, testes/manutencao/teste_manutencao.py casa-limpa: 'casa limpa: 3 achado(s)' (faltam as três partes); testes/manutencao/casos.json:9 espera '0 achado(s)'. O RETOMAR de mentira do teste só tem o título.
  ACAO: Antes do commit, dar ao RETOMAR do teste as três partes, criar um caso que reprova por formato e confirmar a mudança com Vicente pela trava (D-059).
  CET: Rodei numa cópia: com o manutencao.py do original dá 0 achados; com o que está preparado no computador dá 3 (faltam as três partes). O caso espera 0, então o pre-commit deve barrar.
[33] perdas | importante | confirmado
  A: Há dois RETOMAR em conflito: o curto, na raiz (staged em 11/12), e o longo do v02, em trilhas/. Além deles, há o RETOMAR.duet.md na raiz.
  E: C:/Antigravity/Cultura Líquida/RETOMAR.md (formato de 3 partes); junta/trilhas/RETOMAR.md (42.753 bytes, bastões empilhados); junta/RETOMAR.duet.md (13.532 bytes). A vistoria do v02 acusa um RETOMAR.md na raiz como 'item inesperado'. O AGENTES lê só <projeto>/RETOMAR.md (C:/Antigravity/AGENTES/cli/radiografia.py:77-80): com o arquivo em trilhas/, devolve lista vazia sem avisar.
  ACAO: Ficar com um RETOMAR só, no formato curto. Sugestão: na raiz, porque o AGENTES já o lê ali, ajustando AGENTS.md, CLAUDE.md, README, GLOSSARIO, INDICE e manutencao.py do v02. Se Vicente preferir trilhas/, mudar também o AGENTES. O texto longo fica no Git; o RETOMAR.duet.md vai para trilhas/clv02/ depois de aproveitado.
  CET: RETOMAR.md local com 4,1 KB, junta/trilhas/RETOMAR.md com 41,8 KB e RETOMAR.duet.md com 13,2 KB. O radiografia.py do AGENTES devolve lista vazia se não há RETOMAR.md na raiz do projeto.
[34] perdas | importante | confirmado
  A: O RETOMAR curto ficou velho em relação ao v02: vários itens 'Em aberto' o v02 diz ter fechado, e uma linha aponta para um arquivo que mudou de nome.
  E: Itens do RETOMAR staged: descontinuação do orcamento.py, K-127 e blocos do K-004. trilhas/clv02/TRILHAS.md:63, 91 e 121 os dá como resolvidos. 'Próximo' cita trilhas/2026-10-17_execucao-piloto.md, que no v02 é trilhas/operacao/checklist-operacao.md. Os outros caminhos que testei existem no v02.
  ACAO: Ao juntar, tirar só o que as outras fatias desta revisão confirmarem como feito. Incluir os pendentes do Duet: atos de Vicente, rede das fontes novas, leitura da Fundação v0.3, proteção do main e leitura das Entradas com IA. Corrigir o caminho.
  CET: O RETOMAR local ainda lista orcamento.py, lote do 94 e K-127 em aberto, e o TRILHAS.md:63, 91 e 121 os dá por feitos. O arquivo 2026-10-17_execucao-piloto.md não está em junta; existe trilhas/operacao/checklist-operacao.md.
[35] perdas | importante | confirmado
  A: Na junção de prova, as 4 Faltas novas das rotinas de 14 a 23/12 entraram com o tipo antigo, e a conferência do v02 reprova.
  E: scripts/faltas_busca.py --conferir em junta: código 1, 10 problemas. As últimas linhas mostram F-50045 a F-50048 com tipo 'outro' e F-50018, F-50026 e F-50032 abertas com o Recorte já percorrido (vi 7 dos 10). --migrar --simular corrige as 4 primeiras.
  ACAO: Depois da junção final, rodar faltas_busca.py --migrar e --encerrar, e conferir de novo até dar código 0.
  CET: Mesmo achado do número 1, com os mesmos 10 problemas. Contar uma vez só.
[36] fundacao-legal | impede | confirmado
  A: As agendas das rotinas estão desligadas na versão junta. Se ela virar o main do repositório original como está, a rotina diária sem IA para, contra a D-048 (todo dia).
  E: junta/.github/workflows/rotinas.yml:12-13 e rotina-ia-gemini.yml:16-17 têm o 'schedule' comentado; em orig/.github/workflows/rotinas.yml:10-11 está ativo ('17 9 * * *'). Vicente mandou desligar só no repositório novo ('Desligar no novo', RETOMAR.duet.md).
  ACAO: Ao consolidar no repositório original, manter ativo o agendamento de rotinas.yml. Se a casa passar a ser o v02, religar lá e desligar no original, para nunca haver duas rodando nem nenhuma. A agenda do Gemini não precisa voltar (D-056).
  CET: Mesmo fato do número 9. A fala 'Desligar no novo' está no RETOMAR.duet.md e confirma que o desligamento não era para o original.
[37] fundacao-legal | importante | confirmado
  A: A palavra 'curador' passou a nomear ao mesmo tempo a sessão de IA e Vicente. Some a fronteira entre quem propõe e quem decide, que é o centro da D-038 e da Regra de Ouro.
  E: junta/AGENTS.md:13 'Responsável: o curador, pessoa natural' e :17 'para e pergunta ao curador', mas :96 'curador | sessão principal... | Opus 5.5'. .claude/agents/curador.md:18: o agente curador 'É quem fala com o curador'. O campo das 35 decisões e o esquema (esquemas/decisao.schema.json:7 e 13) agora dizem confirmada_pelo_curador (commit 7fc6d5ed, 17/12).
  ACAO: Trocar por 'responsável' onde se fala de Vicente (atende ao pedido dele de não pôr nome no sistema) e deixar 'curador' só para o agente. Nas D-030 a D-064, devolver o campo original: decisão gravada é trilha e não se limpa (D-059, item 1).
  CET: Mesmo fato do número 28, com o esquema de decisão também mudado. O pedido relatado de 17/12 era tirar memória solta e nomes do código; não achei nele pedido para renomear o campo das decisões gravadas.
[38] fundacao-legal | importante | confirmado
  A: O Duet deu a F-0003 como liberada e citou a D-043 como base, mas a D-043 diz o contrário.
  E: trilhas/2026-10-17_verificacao/falta-F-0003.json: estado 'liberado', 14/12. TRILHAS.md:122: 'a Falta foi liberada pela D-043 (3)'. Texto da D-043, item 3: 'A F-0003 continua aberta (K-201): o padrão orienta a ferramenta até a decisão de lugar e visibilidade do K-010'. O quadro ainda traz o K-201 em 'A fazer' (quadro.md:70).
  ACAO: VICENTE PRECISA VER. Voltar o estado para 'em andamento' até ele confirmar. O padrão (links, citação curta com autor, limite de 500 caracteres no código) pode continuar em uso, porque a D-043 já o aceitou.
  CET: A D-043, item 3, diz 'A F-0003 continua aberta (K-201)', e o TRILHAS.md:122 diz que ela 'foi liberada pela D-043 (3)'. O arquivo está em 'liberado' desde 14/12 e o quadro:70 segue 'A fazer'. A base citada não sustenta a liberação.
[39] fundacao-legal | importante | confirmado
  A: O Duet liberou a F-0032, sobre falas de pessoas citadas no registro do Iphan. É a decisão com mais efeito sobre terceiros, e o jurídico do projeto nunca autoriza (D-020).
  E: acervo/faltas/F-0032.json: estado 'liberado', comprovante legal.md Insumo 5; a nota diz 'se Vicente ler diferente, volta a não iniciado'. O AGENTS.md diz que o juridico 'nunca autoriza' e que o responsável é chamado 'por Falta jurídica a liberar'. O K-205 segue em 'A fazer' (quadro.md:74).
  ACAO: VICENTE PRECISA VER, numa frase: 'as falas do documento público do Iphan podem sair no site só com o papel da pessoa, sem código nem dados que a identifiquem?'. Até ele responder, o estado fica 'em andamento'. Nada está publicado hoje.
  CET: Mesmo fato do número 30. Reforço: publicar hoje quebraria a condição, porque o código P-0005 sai numa nota de Evidência em dados/CL-0001.json do site simulado. O quadro:74 mantém o K-205 em 'A fazer'.
[40] fundacao-legal | importante | confirmado
  A: O Duet deu por resolvida a pergunta aberta da D-058 (quando liberar a IA em escala). A D-062 manda decidir isso só depois do sprint e da auditoria.
  E: trilhas/clv02/decisoes/juncao.md:23, 'as duas leituras ficam cumpridas... O resto do backlog não é condição de liberação'. D-062, item 6: 'só se decide depois do sprint em curso e da auditoria; até lá segue aberto'. A própria v0.3, no §8, ainda a lista como [ABERTO].
  ACAO: Tratar como proposta e manter a chave desligada. Levar a Vicente só depois da auditoria do sprint, junto com o gasto previsto.
  CET: A D-062 diz que o ponto 'só se decide depois do sprint em curso e da auditoria; até lá segue aberto', e a juncao.md o dá por cumprido. Efeito prático pequeno: a própria decisão mantém a chave desligada.
[41] fundacao-legal | importante | parcial
  A: A v0.3 contradiz a versão junta em cinco pontos, e o verificador passa mesmo assim.
  E: (1) l. 565 diz da F-0003 'Nada fica liberado por essa Falta', e o arquivo da Falta diz 'liberado'. (2) l. 682 e 117: 'a Fonte não leva nome de pessoa', mas o valor fonte_no_git agora manda pôr o nome do autor. (3) l. 475: o main 'exige revisão' [VIGENTE]; o orig/CLAUDE.md:27 diz que desde 05/11 não exige pull request nem aprovação. (4) l. 580: lote de máquina de 15; o registro diz 16. (5) l. 59: acabou a exceção da s
  ACAO: Corrigir antes de Vicente ler: nome do autor permitido (D-042), proteção do main como é hoje, lote remetido ao registro sem número no texto, frase da 6A fora do AGENTS.md, e a F-0003 conforme a resposta dele. Fazer num lote só.
  CET: Conferi quatro dos cinco pontos: nome na Fonte (l. 682 contra fonte_no_git), main 'exige revisão' (l. 475 contra CLAUDE.md:27), lote 15 contra 16, e a exceção da 6A (l. 59 contra AGENTS.md:3). O primeiro, sobre a F-0003 na l. 565, não vi inteiro.
[42] fundacao-legal | importante | confirmado
  A: REGRA NOVA: licença CC BY 4.0 para textos, fichas e dados, e o projeto apresentado como documentação cultural fora do sistema de ética em pesquisa. Efeito: qualquer um pode copiar, adaptar e usar comercialmente, com crédito.
  E: esquemas/politica-publicacao.json, campo licenca; valor licenca_acervo 'provisório até o curador confirmar'; atos-do-curador.md, ato 1. A v0.3 a mantém como '[PROPOSTA; decisão de Vicente]'. Não há arquivo LICENSE no repositório.
  ACAO: VICENTE PRECISA VER: é difícil voltar atrás depois de publicar. Até lá, seguir como provisório e não criar o arquivo LICENSE.
  CET: politica-publicacao.json traz CC-BY-4.0, a Fundação l. 571 a mantém como proposta de decisão de Vicente e não há LICENSE. Não conferi a parte sobre ética em pesquisa. Não segura a consolidação enquanto nada se publica.
[43] fundacao-legal | importante | parcial
  A: REGRA NOVA (R-CT): conhecimento tradicional nas outras bebidas. Origem genérica ('os índios') fica no Git com aviso e só trava a publicação; povo nomeado vai para a pasta local e pede consentimento.
  E: regras/REGRAS.md, R-CT; trilhas/clv02/decisoes/regras.md, Insumo 87, com base na proposta de Vicente no K-110. A D-047, item 5, dizia que a regra geral 'é proposta para o planejamento'.
  ACAO: VICENTE PRECISA VER, em duas linhas, porque vale para toda bebida daqui em diante. É fiel à proposta dele e pode seguir em uso enquanto isso.
  CET: A regra R-CT existe em regras/REGRAS.md:20 e em uso na triagem fixa. Não reabri o texto inteiro da regra nem a D-047, item 5, para conferir a leitura feita.
[44] fundacao-legal | importante | confirmado
  A: As regras que Vicente deu em 17/12 já mandam no sistema, mas não encontrei decisão numerada para elas.
  E: O registro para na D-064 (trilhas/decisoes/ e ESSENCIAS.md). A regra 'memória só em trilhas, sem nome, data nem número no código' está no junta/AGENTS.md, seção Memória e regra; as falas que procurei só apareceram em RETOMAR.duet.md. O acordo 5 pede entrada no Registro de Decisões.
  ACAO: Gravar uma decisão só com as falas de 14 e 17/12: autonomia para resolver, agendas desligadas no novo, sistema para as bebidas em geral, memória só em trilhas. Usar a essência que ele já disse.
  CET: trilhas/decisoes termina na D-064, e as falas de 14 e 17/12 estão no RETOMAR.duet.md. A regra da memória só em trilhas já manda no AGENTS.md:6. É a peça que resolveria também os números 12, 30 e 38 a 40.
[45] derivacoes | impede | parcial
  A: O computador de Vicente tem mudanças preparadas e não gravadas que o candidato não tem, e o candidato mudou os mesmos arquivos. Trazer o v02 por cima sem cuidado dá conflito ou perde esse trabalho.
  E: git diff --cached em C:/Antigravity/Cultura Líquida: RETOMAR.md (154 linhas mexidas) e scripts/manutencao.py (18 a mais). Em junta não existe RETOMAR.md na raiz: ele foi para trilhas/RETOMAR.md, com 41,8 KB, longe do formato novo de até 15 KB. A manutencao.py de junta é a versão 0.2, e a busca por '120', '15 KB' e 'teto' nela não achou nada.
  ACAO: Antes de juntar, guardar essas mudanças num ramo próprio. Depois, levar à mão a checagem de formato e teto para a manutencao.py 0.2 e as listas 'Em aberto' e 'Próximo' do RETOMAR local para trilhas/RETOMAR.md.
  CET: As mudanças preparadas existem (RETOMAR.md e 18 linhas em manutencao.py) e o conflito é real. Mas 'impede' é alto: são dois arquivos pequenos, e um ramo de guarda resolve em um passo. É cuidado de ordem, não barreira.
[46] derivacoes | importante | parcial
  A: Há várias linhas do mesmo projeto, e as notas do AGENTES ainda mandam começar a produzir no caminho antigo. Se alguém seguir essa nota, dois agentes trabalham em cópias diferentes.
  E: C:/Antigravity/AGENTES/RETOMAR.md, Próximo Passo 1: 'iniciar imediatamente a entrega dos produtos de T1-T6 no projeto-alvo principal'. RETOMAR.duet.md:67 avisa que o projeto seguiu pelo v02. No disco há 'Cultura Líquida', 'versão nova' (até 13/12), 'CL01' (até 15/12) e 'Cultura Liquida - privado'.
  ACAO: Vicente escolhe uma casa só. Registrar isso no RETOMAR do projeto e no do AGENTES, dizendo que T1-T6 está encerrado ou suspenso e que as outras pastas são origem, só para leitura. Vale a regra já decidida: um agente por vez (D-060).
  CET: As pastas existem e a nota do AGENTES manda iniciar T1 a T6 no projeto-alvo. Mas o título desse passo diz 'aguarda autorização humana explícita', então ninguém começaria sozinho só por segui-la. Escolher uma casa só continua necessário.
[47] derivacoes | importante | confirmado
  A: A leitura por modelo aberto rende pouco para a cajuína: só 36 das 410 Evidências dadas como fiéis falam de cajuína no trecho, e elas vêm de 14 Entradas.
  E: Contagem em leituras.jsonl: nas 410 fiéis, 223 citam caju ou cashew e 36 citam cajuína. Exemplos fora do assunto dados como fiéis: EN-0218 (pH do rúmen de animais) e EN-0309 (ensaio com camarão marinho). O pedido ao modelo proibia o que não fosse da bebida.
  ACAO: Não importar para o acervo. Guardar como origem e usar as 14 Entradas como lista de prioridade para a leitura normal do projeto (avaliador, auditor, portão).
  CET: Recontei em leituras.jsonl: 410 fiéis, 223 com caju ou cashew no trecho e 36 com cajuína, vindas de 14 Entradas. Não abri os exemplos do rúmen e do camarão.
[48] derivacoes | importante | confirmado
  A: O 'fiel' dessa leitura não é segunda leitura independente: é o mesmo modelo. E 141 das 626 localizadas ficaram sem resposta do auditor.
  E: ler_entradas.py linhas 9 a 11 ('o mesmo modelo, outra leitura'). Em leituras.jsonl, 141 com motivo 'sem resposta', 75 recusadas de fato, 410 fiéis e 83 trechos repetidos na mesma Entrada. Há erro entre as aprovadas: em EN-0375, um título de trabalho citado virou proposição.
  ACAO: Tratar o veredito como palpite. Se o caminho do Colab for retomado, usar outro modelo no auditor, blocos menores e uma regra que tire trecho sem relação com a bebida.
  CET: O cabeçalho do ler_entradas.py diz 'o mesmo modelo, outra leitura'. Recontei 626 localizadas, 410 fiéis e 141 'sem resposta'. O caso EN-0375 não abri.
[49] derivacoes | importante | confirmado
  A: O estado 'aceito' dessa leitura pode esconder perda: se a resposta do modelo vier cortada ou malformada, o script a trata como lista vazia e a Entrada sai como 'aceito', sem aviso.
  E: ler_entradas.py: lista_json devolve [] em erro; a saída é limitada a 2.048 fichas; o estado é 'aceito' quando não há Evidência. São 189 'aceito', e 178 deles têm caju no texto. Não dá para saber quantos são perda, porque a resposta bruta não foi guardada.
  ACAO: Não usar esses 189 como 'lido e sem nada'. Eles seguem em 'bruto' no candidato, e é assim que devem ficar. Corrigir isso antes de qualquer nova rodada.
  CET: lista_json (linhas 244-252) devolve [] em qualquer erro, a saída é limitada a 2048 (linha 275) e o estado vira 'aceito' sem Evidência (linha 297). São 189 'aceito', e a resposta bruta não está nos campos.
[50] derivacoes | importante | confirmado
  A: Não foi possível conferir os trechos contra o texto da fonte: a leitura guardou só o hash e 80 caracteres de cada lado. A 'localização' vale pela palavra do script.
  E: Os campos de leituras.jsonl são hash_texto, caracteres e fonte_usada, sem o texto. Não achei o texto dessas fontes nas pastas que olhei, e a tarefa não permite internet. Os 14 trechos que li são legíveis e plausíveis. Só 2 trechos, ambos de EN-0224, batem no começo com trechos do acervo.
  ACAO: Antes de aproveitar qualquer trecho, baixar de novo a fonte e rodar scripts/localizar_trecho.py. Em rodada nova, guardar o texto lido fora do Git.
  CET: Os campos por linha são id, fonte_usada, hash_texto, caracteres, evidencias e modelo, sem o texto lido. A Evidência guarda só o trecho e pedaços curtos de antes e depois.
[51] derivacoes | importante | nao_conferido
  A: O acervo 4D não vale como acervo: 131 das 147 bebidas não têm fonte confirmada, e em 122 o modo de fazer é síntese de IA sem relato humano.
  E: relatorio_auditoria_forense_147_clbs.json: 47 falha de rede ou redirecionamento, 40 DOI trocado, 37 erro 404, 7 sem fonte; 'SINTESE_IA_SEM_RELATO_HUMANO': 122. Exemplo: BR-LIQ-024 (aluá de batata-doce) aponta para artigo sobre Cnidoscolus da Caatinga. Ainda assim, o AGENTS.md do acervo fala em '147 registros auditados'.
  ACAO: Guardar como origem. Os 147 nomes servem, no máximo, como palavras de busca. Nunca levar ao projeto modo de fazer, ano, povo, link ou excerto dos 131.
  CET: Não achei o relatório citado pelo nome nas pastas de C:/Antigravity que percorri com limite de tempo, e o achado não dá o caminho. Pedir o caminho antes de usar os números.

FALTOU:
- Resumo do cético: nenhum achado foi derrubado por inteiro. Impedem de fato a consolidação só dois: o portão que reprova sempre (7) e a agenda desligada (9, repetida em 25, 26 e 36). Os dois são consertos de poucas linhas. O 8, o 10 e o 16 são defeitos que já estão no original e pedem conserto junto. O 15, o 18 e o 23 impedem publicar ou dizer 'pronto', não consolidar. O 27 e o 45 têm gravidade alta demais.
- Achado novo: no site simulado, o código P-0005 aparece em dados/CL-0001.json, dentro da nota de uma Evidência. A Falta F-0032 foi liberada com a condição de não sair código de pessoa. O filtro tira campos, mas não olha o texto livre das notas. Ação: incluir P-nnnn na conferência do site antes de aceitar a liberação.
- Nada do que está no GitHub foi visto: se o validar do ramo de 17/12 está vermelho, o texto do Issue de 10 a 22/12, se o v02 é público, se tem o segredo ROTINAS_TOKEN e como está a proteção do main. Se o Issue mostrou @perfil de terceiro, apagar isso vem antes de consolidar.
- Ninguém trouxe prova de que o conserto do portão basta: falta rodar portao.py --testes inteiro em junta, depois de corrigir os números 1 e 7, e ver PASSA. Em separado, trava (679 casos), deduplicar, conferir_execucoes e conferir_workflows passaram aqui; validar_acervo e a busca de dado pessoal não terminaram no tempo que dei, com a máquina ocupada. O workflow tem teto de 240 minutos.
- A direção da junção não foi decidida nem testada. Levar o ramo do v02 ao main do original parece o caminho natural, porque os dois têm a base comum c1083659, a junção de prova não deixou marca de conflito e só o EX-0038, antigo, está em mais de um arquivo de log. Falta conferir se uma rodada da rotina durante a junção atrapalha: o workflow não junta quando o main andou.
- O computador de Vicente está atrás do GitHub: a cópia local para em 16/12 (dda50416) e o original foi até 23/12. Além dos dois arquivos preparados, há logs não rastreados, e ninguém listou o que o .gitignore esconde (tabela de pessoas, wiki local, legado). Fazer essa lista antes de trocar de base.
- As falas de Vicente de 14 e 17/12 só existem no RETOMAR.duet.md, escrito pela própria IA. Uma confirmação curta dele sobre 'nada precisa de decisão minha' e 'questões legais pela leitura das leis' resolve ou reabre de uma vez os números 12, 30, 38, 39 e 40. É a pergunta que mais muda a decisão.
- Ninguém provou que a rotina nova coleta com a regra pretriagem-0.2 contra as fontes reais. Na junta, as 29.201 pegadas são todas da regra 0.1, ou seja, o código novo ainda não coletou nada gravado. Sugestão: uma rodada à mão no ramo, sem juntar ao main, antes de religar a agenda.
- Não olhei nem vi olhado nas seis fatias: as fontes novas (Biblioteca Curt Nimuendajú, grupo nimuendaju, hemerotecas), que entraram na agenda desligadas e sem acesso medido; a pasta testes_clv02 e a pasta contratos, que somam peso à raiz; e a leitura das aulas da cajuína por Vicente (K-121), que é o produto mais perto de ficar pronto.
```

## Respostas de Vicente (24/12/2026, manhã)

Só por rastreabilidade; o texto de trabalho usa a essência (D-065).

1. Levar a versão consolidada ao main do cultura-liquida, com as coletas novas e os testes repetidos: "Sim, autorizo".
2. O @perfil nos 9 comentários do Issue #1: "se nao fizer sentido pros trabalhos pode omitir". O link da obra fica; o @perfil não serve ao trabalho e foi omitido.
3. A delegação de 14/12: "sim, e essa informacao nao é nova. aqui mesmo decidimos que a maior parte do trabalho é automatizada sem a participação de humanos pra evitar erros e o nosso trabalho é garantir o minimo possivel de erros e se tiver erros que sejam conhecidos e acompanhados, pode ser que os errros nao causem problemas estruturais ou que nao dependam do sistema. verificar se falamos isso mesmo antes, se sim, voce precisa saber mais do que sabe porque a pergunta demonstra desconhecimento sobre o que trabalha".
4. As falas no documento do Iphan: "o documento é do iphan? as questoes legais e eticas ja devem ter sido tratadas, nao se ocupar nisso com documentos publicos ainda mais sobre instituições. refletir tb".

**Verificação pedida:** estava dito. D-037 (a base não tem revisão de rotina), D-038 (a ferramenta decide os itens pela regra; quem propõe não aprova), D-034 (não se pergunta o que o plano responde) e D-042, item 1 (ler, linkar e citar trecho curto de informação pública não gera Falta). As perguntas 3 e 4 não deviam ter sido feitas. O que não se achou escrito antes, com essas palavras, foi a parte dos erros conhecidos e acompanhados: entra na D-065.

**Reflexão sobre a 4:** a F-0032 fica liberada, como estava. O site já mostra a pessoa só pelo papel, pela política em vigor; cumprir isso é conserto de código, não questão a levar a Vicente.
