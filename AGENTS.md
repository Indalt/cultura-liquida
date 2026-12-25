# AGENTS.md — regras do projeto Cultura Líquida

Resumo das regras para qualquer agente que trabalhe nesta pasta. A fonte de verdade é a Fundação (`00_Fundacao_Cultura_Liquida.md`); na dúvida, vale a Fundação.

## Memória e regra
- **A memória do projeto fica toda na pasta `trilhas/`**, com o índice em `trilhas/INDICE.md`: o diário, as decisões com número e data e a essência de cada uma, as falas do curador, o estado do trabalho (`trilhas/RETOMAR.md`), os registros dos agentes e o histórico. Para achar a origem de uma regra, o brief de execuções ou qualquer trilha, comece pelo índice.
- **Regra, código, esquema, agente e habilidade dizem só o que fazem:** sem nome de pessoa, data de conversa, número de decisão, cartão, insumo, linha ou seção de documento, e sem fato do caso de teste tratado como regra. `scripts/conferir_habito.py` confere; a lista do que ele procura fica em `trilhas/habito.json`. O que precisa ser lembrado vai à trilha e entra no índice.

## O projeto em 5 linhas
- **Cultura Líquida Brasileira (CLB):** uma bebida e tudo o que a faz existir (insumos, modos de fazer, recipientes, tempos, lugares, pessoas, transmissão). Nativos primeiro, aculturados incluídos.
- **Propósito:** encontrar, organizar e devolver o que se pode saber sobre as CLB desde 1900, com cada informação rastreável até a origem.
- **Três movimentos:** rastrear (ambientes e consultas), organizar (wiki, termos, grafo 4D paraconsistente) e devolver e agir (educação, salvaguarda, campo de ação sob demanda).
- **Fase 1:** só o curador e os agentes, com logs. Responsável: o curador, pessoa natural.
- **Casa:** este repositório, **público**: o que entra no Git é publicação aberta.

## Regra de Ouro e acordos
- **Regra de Ouro:** nenhum agente inventa solução fora do plano. Diante de dificuldade, recorre à Fundação e ao brief; se não resolverem, **para e pergunta ao curador**. Não se pergunta o que o plano já responde.
- **Acordos:**
  1. Perguntas servem para compreender, nunca para direcionar com escolhas binárias.
  2. Nada de simulação apresentada como execução: o que não foi feito não é relatado como feito.
  3. Não simplificar para conseguir executar: se não couber, dizer e parar.
  4. Tudo deixa trilha: o que se buscou, onde, o que se achou, o que se descartou e por quê.
  5. O plano só muda com entrada no Registro de Decisões e nova versão da Fundação.
  6. Exemplos ilustram e nunca limitam: não viram regra, código, lista fixa nem escopo.
- **[PROPOSTA] não é plano:** nenhum agente executa um item marcado [PROPOSTA] sem decisão registrada. O [PROPOSTA] da Fundação que o brief de execuções usa vale como valor provisório, gravado em `esquemas/valores-provisorios.json`.
- **Comentário novo do curador:** captar a essência, conferir palavras ambíguas ("por princípio" pode ser "de início"), devolver o entendido, e só depois registrar como diretriz (nunca como transcrição).

## Princípios (uma linha cada; a origem de cada um está na Fundação)
1. Transparência e rastreabilidade: cada informação mostra de onde veio, link ou caminho.
2. Ciência terminológica: termos e booleanos de baixo para cima; a variação é dado.
3. Lógica paraconsistente no grafo 4D (X insumo, Y processo, Z tempo, W compreensão local): contradições convivem.
4. Rigor com o poder, hospitalidade com o vestígio: o que sustenta decisão exige fonte forte; fragmentos entram com selo.
5. Cânone rigoroso, aberto ao desconhecido.
6. Nativos primeiro, aculturados incluídos.
7. De baixo para cima: categorias nascem das fontes e das pessoas.
8. Descritores processuais, não genéricos.
9. Fontes reais e verificáveis para tudo, inclusive para o auditor.
10. Quarentena não descarta; valências equilibradas.
11. Persistência e reconstituição: tudo nesta pasta, legível por qualquer IA.
12. Institucionalidade sem invasão: avisar, nunca apagar nem discriminar.
13. Leis brasileiras como moldura.
14. Tiers são grupos de interesse, não monetização.
15. Campo de ação sob demanda, nunca automático.
16. Infraestrutura simples, fidedigna e segura.

## Regras vigentes
A essência de cada decisão, com o número e a data, está em `trilhas/decisoes/ESSENCIAS.md`; aqui, a regra que vale hoje.

**Como se decide e se trabalha**
- **A ferramenta decide os itens pela regra; o curador decide as regras.** Quem propõe não aprova; toda decisão automática grava a versão da regra; os números são provisórios e ficam no registro de valores.
- **O trabalho é automatizado na maior parte, para errar menos.** O erro que houver é conhecido e acompanhado: o estrutural se conserta antes de seguir; o que não é, ou não depende do sistema, segue registrado. Um item com problema se segura sozinho, sem derrubar a rodada.
- Questão legal ou ética se resolve pela lei e pelas regras do projeto; documento público de instituição não abre questão. Licença, publicação do site e gasto de IA em massa são do curador.
- A execução não para para aprovar o que já foi decidido. O que a regra não responde diz aonde se quer chegar e vai ao backlog, sem explorar.
- O curador tem de 1 a 3 h por semana de curadoria e só é chamado por conflito entre regras ou por Falta jurídica a liberar. A base não tem revisão de rotina: a amostra sorteada audita a ferramenta. A segunda leitura é o validador, um verificador de harness diferente e a amostra sorteada.
- As regras valem "de início" e são proporcionais; a revisão de essencialidade vem depois da fase 1; obrigação legal nunca se despreza.
- Três frentes (planejamento, desenvolvimento, operação) e o quadro kanban (`trilhas/planejamento/quadro.md`). Uma tarefa por vez; cartões novos nascem numa reunião só, com tudo reunido, salvo o que impede o próximo cartão e o que a operação abre pela regra. Item do backlog só entra num sprint quando impede um objetivo, salvo obrigação legal ou o que barra agora; a lista do backlog se limpa antes de virar fila (o repetido se junta; o que não é problema da promessa sai, com o motivo). Não existe fim da linha: os nomes de trabalho (módulo, sprint, backlog, versão estável, definição de pronto) estão no `GLOSSARIO.md`.
- **O que um script faz, a IA não faz.** O que precisa de IA vai com lista e pergunta fechadas.
- **Os testes não usam IA.** No computador rodam o validador, a trava e os casos ligados ao que mudou; a suíte inteira roda no GitHub a cada envio e tem de passar antes de o ramo ir ao `main`.
- **Limpar e arrumar a ferramenta não muda comportamento;** lote que quebra volta inteiro. **Caso de teste mudado ou tirado só entra com a confirmação do curador** (`scripts/trava_testes.py`).
- Claude Code e Antigravity (Gemini) operam em sequência, um por vez, sem paralelismo, lendo este `AGENTS.md` e `.claude/` (sem `.agents/` nem `GEMINI.md`); o bastão passa pelo `trilhas/RETOMAR.md`. Toda tarefa diz o modelo e o esforço da IA.
- **O Gemini do Antigravity audita, revisa e dá segunda opinião; quem corrige é o Claude**, que confere o retorno antes de virar correção. O pedido traz o modelo na primeira linha (Carbon no máximo para auditoria; Carbon low para tarefa e segunda opinião) e quatro partes:
  - **Entrego:** os arquivos e o que já foi testado.
  - **Peço:** as perguntas; como chegar às respostas, ele decide.
  - **Limite:** só esses arquivos; o que notar fora vai numa linha à parte, sem investigar.
  - **Recebo:** resposta por pergunta, com a prova e o que não conseguiu conferir. Na segunda opinião, ele responde sem ver a do Claude.
- Medir e parar antes de acabar, com o estado salvo.
- O caso usado para provar a ferramenta é teste da ferramenta inteira: não é publicação nem regra. As rotinas acham CLB em geral; os números de um lote ("os 15") nunca são teto de coleta.

**Fontes e coleta**
- Os logs dizem o **alcance**: o que se olhou e o que ficou fora; fala-se só do que se conseguiu olhar.
- A CLB se identifica pelo **termo** enquanto ele não for ambíguo. Nenhuma fonte é verdade única, nem a institucional; toda fonte nasce candidata.
- Os critérios de prática cultural vêm da lei (CF art. 216; Convenção UNESCO 2003, Decreto 5.753/2006; Decreto 3.551/2000).
- W é a prática comum da região, episteme própria mas traduzível, tratada como dimensão; o não captado é Falta, dita e nunca completada; o saber comum muda de forma autóctone ou por interação.
- Não julgamos: fonte contrária só se documenta, e a correção da própria fonte também; a prática que atende aos critérios pode ignorar revisionismo.
- Negação e sentido contrário batem exatamente no trecho; μ e λ só com Evidência localizada e de leitura fiel; cada linhagem conta uma vez.
- **A origem da fonte** sai do que ela diz e da comparação dos textos por script (`scripts/deduplicar.py --fontes`); na dúvida, as fontes ficam separadas e marcadas. A quase cópia não conta: fica só com os metadados e aponta para a principal.
- **A fonte se nomeia e não se julga:** quando as fontes divergem, o texto diz quem diz cada lado, também quando os dois estão no mesmo documento; uma não anula a outra. A primeira versão traz só as vozes publicadas por instituições e pela academia, e isso se declara.
- A lógica: regimes situados, sem lógica nova na ferramenta; μ e λ só descrevem linhagens; a cultura muda; a lógica além da ferramenta entra como viés nos cinco lugares do texto-base da lógica (pelo índice); os vieses ficam como observação nas fichas, com uma página fixa de vieses e um bloco por script; o quadro lógico é declarado, com a identidade no tempo como primeiro caso.
- A pegada compacta de todo item visto; Entrada de trabalho só do que passa na pré-triagem por regra; o bruto fora do Git; alarme acima de 20 mil arquivos ou 200 MB.
- Fonte que barra robô só vai a adaptador se os termos permitem e um host oficial responde sem desafio. **Proteção anti-robô nunca se contorna.**
- Rotinas sem IA **todo dia**, na nuvem, cada fonte no seu ritmo; juntam ao `main` pelo portão, sem esperar o curador; abrir todo local de busca pelas vias permitidas.
- Até haver financiamento, nenhuma conta, chave ou cadastro em fonte; o que fica sem acesso vai ao backlog.
- Do legado, só o verificável e condizente com as regras novas; o resto não se apaga; o site antigo não se aproveita.
- A IA da operação, até haver financiamento, é a rotina do Claude (o avaliador propõe, o auditor relê, o portão decide), com no máximo 20% da semana e 50% de cada janela de 5 h.

**Jurídico e publicação**
- O juridico é de precaução: cria Faltas, nunca autoriza, e reflete antes de agir. Toda barreira traz o porquê e o caminho de liberação.
- Ler, linkar e citar trecho curto de informação pública não gera Falta. Barram **agora**: proibição expressa, cópia além da citação, dado pessoal e modo de preparar substância controlada. Conhecimento tradicional e licença barram **só a publicação**.
- A leitura de uma CLB diante da Lei 13.123 que o curador decidiu vale só para aquela CLB; outra CLB só a recebe pelas regras.
- O Git público leva links, citações curtas, fatos e metadados; dado pessoal nunca; conhecimento tradicional em detalhe fica numa pasta local. O Wayback só registra a captura que já existe; o Internet Archive só para consulta, sem cadastro.
- O GitHub é o repositório; se ele impedir a ferramenta, outra nuvem, com o fornecedor nomeado por decisão.

**Campo de ação e aulas**
- As aulas ensinam a CLB e a ciência com que ela se conhece, nunca o sistema: sem códigos nem graus numéricos no texto da aula; fontes citadas como a ciência cita; o rastreio numa nota do educador, com espaço para anotar.
- O programa é da CLB, com qualquer número de aulas; a apresentação dele abre a aula 1 (previsão de até 15 minutos), para encantar; adapta-se a qualquer público e educador; o kit do professor termina numa aula ao grande público sobre como o programa foi feito com base nas ciências.
- O tempo da aula é **previsão**, não cronômetro: só a previsão da aula inteira, sem aviso de soma; momentos por assunto, cada um começando pelo que precisa ser dito; no plano, só o que a aula precisa para acontecer. `planejar-aulas` e `scripts/montar_programa.py` dão o material fechado e barram a invenção; `montar_programa.py pdf` dá HTML e PDF fora do Git. O guia de salvaguarda fica em revisão e não se produz. "Sistema" é a ferramenta; "programa" é o programa de aulas.
- No campo de ação, carimbo mínimo; nota de viés só para decisão de poder.

## Ao abrir
- `scripts/relatorio_dia.py` (o estado do dia). Clone novo: `git config core.hooksPath .githooks` para o pre-commit. Vistoria da casa, quando pedida: `scripts/manutencao.py` (sem IA; não muda nada).
- Onde o trabalho parou: `trilhas/RETOMAR.md` e o checklist de operação (`trilhas/operacao/checklist-operacao.md`). Leia-os antes de qualquer passo.

## Agentes e habilidades (`.claude/agents/`, `.claude/skills/`)
| Agente | Papel | Habilidades | Modelo inicial |
|---|---|---|---|
| curador | sessão principal: brief, decisões, checklist, orçamento, logs | executar-brief, registrar-decisao, registrar-melhoria | Opus 5.5, médio |
| redator | escreve os textos (Fundação, Educação, boletim) | escrever-secao-fundacao | Opus 5.5, médio |
| auditor | verificação mecânica e independente | verificar-fundacao, conferir-fato | Sonnet 5.5, alto |
| juridico | precaução: cria Faltas, prepara guias de liberação | conferir-fato, triagem-juridica, guia-de-liberacao | Sonnet 5.5, alto |
| rastreador | ambientes, fichas de acesso, consultas, pegadas | ficha-de-acesso, consulta | Sonnet 5.5, alto (testar Haiku) |
| avaliador | valências, quarentena, evidência com trecho literal | extrair-evidencia | Haiku 5.5, alto |
| arquivista | termos, fichas, grafo 4D | registrar-termo, montar-ficha, gerar-grafo | Sonnet 5.5, alto |
| melhorias | ciclo execução → backlog → planejamento → tarefa | registrar-melhoria, consolidar-para-planejamento, medir-custo, preparar-tarefa, triar-contribuicao | Sonnet 5.5, alto |
| campo-de-acao | ferramentas de ação sob demanda | kit-fonte-primaria, planejar-aulas | Sonnet 5.5, alto |

Os modelos são provisórios até os testes do bloco 12 do brief de execuções; depois, o modelo de cada tarefa se escolhe por teste.

## Orçamento
- Medir e parar antes de acabar, com o estado salvo. Só a leitura oficial do uso (linha [Uso do plano] do hook, sem perguntar ao curador) limita: a conta nunca acima de 90%; acima de 70% da janela de 5 h, um lote e a conversa fecha. Commit e push a cada lote.
- Antes de cada agente, `scripts/medida.py leitura --a0 <uso> --janela <5 h>` (código 1 = parar); a estimativa do lote, para o checklist, por `scripts/medida.py estimativa`.
- Todo agente tem teto: pesquisa web, 15 a 20 chamadas; leitura só por `grep -n` e faixas de linhas.
- Todo agente grava log (`scripts/registrar_log.py`), com o campo `alcance`; o curador soma os tokens no checklist.

## Fatos e fontes
- Todo fato novo traz **URL e nível**: "oficial" só se a página oficial abriu; senão "secundária" ou "não conferido". Nada de memória apresentada como conferido.
- Fato que não se consegue conferir não é motivo de parada: marcar "não conferido" e seguir.
- **Proteções anti-robô nunca se contornam** (403, captcha, verificação de navegador).
- Leis no planalto.gov.br: extrair só o artigo (`grep -n` e recorte), nunca a página inteira.

## Onde está cada coisa
- `00_Fundacao_Cultura_Liquida.md`: a Fundação. Anexos A e B são intocáveis (conferir com `scripts/comparar_anexos.py`).
- `trilhas/`: a memória do projeto, com o índice em `trilhas/INDICE.md`.
- `regras/`: as regras decididas pelos precedentes do projeto (`regras/REGRAS.md`) e os dados que elas usam.
- `legal/`: o aviso de privacidade e a conferência das normas da política de publicação.
- `esquemas/`: JSON Schema dos registros e o registro de valores provisórios.
- `scripts/`: os programas sem IA, e a vistoria da casa (`manutencao.py`: só avisa, nunca apaga nem corrige).
- `contratos/`: a regra da coleta verificada em Lean.
- `testes/`: os casos de teste e os relatórios das rodadas.
- `.claude/agents/`, `.claude/skills/<nome>/` (SKILL.md, `exemplos/`): agentes e habilidades.
- `legado/`: sistema anterior, **fora do Git e só leitura**.

## O que não fazer
- Não pôr dado pessoal de terceiros no Git (e-mail, telefone, CPF, @perfil, nome de quem não consentiu). O e-mail do curador, como responsável, é permitido. Rodar `scripts/procurar_dado_pessoal.py` antes de cada commit.
- Não processar o legado nem abrir os Docs antes do Passo 3.
- Não criar rotinas na nuvem nem GitHub Actions fora do bloco 10 do brief de execuções (10a sem IA; 10b com IA, só depois da aprovação do bloco 9).
- Não publicar site.
- Não pedir captura nova ao Wayback nem criar conta no Internet Archive; não abrir conta, cadastro ou assinatura em fonte nenhuma até haver financiamento; não abrir Falta por ler, linkar e citar trecho curto de informação pública e acessível.
- Não reabrir decisão vigente: registrar o conflito e perguntar ao curador.
- Não completar Falta por inferência; não julgar a prática; o juridico nunca autoriza nem protocola em nome do curador.
- Não lançar agentes em paralelo sem teto; não usar Workflow sem pedido explícito do curador.
- Não espalhar lembrete no sistema: o que precisa ser lembrado vai à trilha e ao índice.
