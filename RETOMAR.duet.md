# RETOMAR.duet — Cultura Líquida (culturaliquidav02)

Este arquivo foi escrito em 17/12/2026, quando Vicente pausou o trabalho feito no Claude Duet para continuar no Antigravity. Ele conta, em ordem de tempo, o que foi feito de 14/12 a 17/12, diz onde cada coisa está e o que falta. Não repete a memória do projeto: o mapa dela é o `trilhas/INDICE.md` e o estado de trabalho é o `trilhas/RETOMAR.md`, os dois no ramo de trabalho. Os horários estão em hora de Brasília.

## Passo zero, antes de qualquer outra tarefa deste arquivo

Vicente avisou que pode haver coisas só no computador dele. Por isso, quem retoma no Antigravity faz este passo antes de tudo, nesta ordem.

1. **Sincronizar a cópia local.** Na pasta do projeto no computador, rodar `git fetch --all --prune` e `git status`. Conferir que a cópia está no ramo `main` e que o `main` local é igual ao `origin/main` do GitHub (`git rev-parse main origin/main` dá o mesmo commit). Se a pasta não for uma cópia Git, ou se o `main` local estiver à frente, atrás ou com mudanças não gravadas, anotar isso e não descartar nada: mudança local não gravada é exatamente o que o passo 3 vai integrar.
2. **Comparar o computador com o GitHub e fazer a lista.** Escrever uma lista em duas colunas. Na primeira, o que existe só no computador: arquivos não rastreados (`git status --untracked-files=all`, sem esquecer os que o `.gitignore` esconde, com `git status --ignored`), mudanças não gravadas, commits locais que não estão em nenhum ramo do GitHub (`git log --branches --not --remotes`) e pastas do projeto que estejam fora da pasta do repositório (por exemplo cópias antigas, pastas do Colab baixadas ou pastas do Drive). Na segunda, o que existe só no GitHub: os outros ramos de `Indalt/culturaliquidav02` (`git branch -r`), com destaque para `claude/project-thread-om7nrr`, que tem o trabalho de 17/12, e o que o repositório original `Indalt/cultura-liquida` tem e o `culturaliquidav02` não tem, sobretudo commits de rotina feitos no original depois de 13/12 (clonar o original numa pasta à parte e comparar com `git log` e `diff`, sem mexer nele). Para cada item, dizer o que é e se é sistema (código, esquemas, regras, testes), acervo ou memória. Ignorar o que é só ambiente da máquina, como `.venv/`, `.env` (segredo, nunca entra no Git) e `.saida-testes/`.
3. **Integrar o que existe só no computador.** Trabalhar num ramo novo criado a partir de `claude/project-thread-om7nrr`, nunca direto no `main`. Para cada item que deve entrar, escrever antes o teste que mostra o efeito esperado e vê-lo falhar, depois integrar e rodar a suíte inteira, a trava e a conferência de higiene. Nada é apagado, nem no computador nem no GitHub: o que parecer sobra vai para a lista com a pergunta. Memória vai para `trilhas/`, com uma linha no `trilhas/INDICE.md`; acervo passa pelo `scripts/validar_acervo.py`; segredo nunca entra. Caso de teste travado que mudar espera a confirmação de Vicente. No fim, gravar a lista do passo 2 com o destino de cada item em `trilhas/`, ligada no índice, e só então seguir para o resto deste arquivo.

## Onde está cada coisa

O sistema vive em `github.com/Indalt/culturaliquidav02`. O repositório original, `github.com/Indalt/cultura-liquida`, não foi mexido por este trabalho e serve só de origem.

O ramo principal (`main`) está no commit `74c717d6`, de 14/12, com este arquivo por cima. Ele guarda o estado de 14/12: a reconstrução, as duas ondas de trabalho e a Fundação v0.3.

O trabalho de 17/12 está no ramo `claude/project-thread-om7nrr`, no commit `5388ea3a`, oito commits à frente do principal, tudo já enviado ao GitHub. É nesse ramo que a memória ficou organizada: no principal ainda existem o `RETOMAR.md` e a pasta `clv02/` na raiz, que no ramo passaram para dentro de `trilhas/`. Por isso o trabalho continua a partir do ramo, e não do principal.

O plano de leitura com IA no Colab (cadernos e script de leitura) existe só no armazenamento do Duet, fora do GitHub, porque Vicente ainda não decidiu se ele vai ser usado. Os pacotes antigos de envio que ficaram no Duet estão todos superados pelo que já está no GitHub.

## O que foi feito, em ordem

**14/12/2026.** Vicente pediu que a habilidade de destravar projetos fosse usada no Cultura Líquida, como prova da versão nova. O diagnóstico mostrou o acervo com 3.207 Entradas, a leitura com IA parada desde 14/11 e um custo de leitura (270 a 350 mil tokens por lote de 15 Entradas) que não acompanhava o ritmo da coleta. Foi escrito um contrato formal em Lean para a coleta verificada (`contratos/ColetaVerificada.lean`), com a conferência por script e uma checagem nova no portão da rotina com IA. Vicente disse que não era preciso ler nenhum lote para provar a habilidade, e nenhum foi lido. Ele criou o `culturaliquidav02`, o sistema foi para lá (commit `7951ba46`) e as agendas das rotinas foram desligadas a pedido dele (`c737699e`). Depois ele pediu que tudo fosse resolvido pela habilidade, sem depender de decisão dele, e seis frentes de trabalho (relatórios, coleta, rotinas, regras, achar e casa) foram juntadas até `5d4db594`, com 29 das 38 trilhas resolvidas e 456 testes passando. À noite veio a segunda onda, com outras seis frentes (trava, legal, planejamento, produto, exportar e fundação) e a Fundação v0.3. Vicente confirmou os 11 casos de teste travados que mudaram e, logo depois, a troca de uma palavra num exemplo de teste. O principal chegou a `74c717d6`, com 33 das 38 trilhas resolvidas e 652 testes passando.

**17/12/2026, de madrugada.** Às 01h07 ficaram prontos o plano de leitura com GPU no Colab e a conferência das coletas, sem rodar nada e fora do GitHub; sobre usar o Colab, Vicente respondeu que ainda não decidiu. Ele achou pouco o que tinha sido coletado, lembrou as hemerotecas, a Biblioteca Digital Curt Nimuendajú e o grupo nimuendaju, e pediu que essas fontes fossem incorporadas às buscas de rotina, e não só buscadas uma vez. Às 02h15 entrou o leitor de feed, RSS e Atom (`a7875b94`), e às 02h24 as fontes novas entraram na agenda das rotinas, desligadas até o acesso ser medido (`34570118`).

**17/12/2026, de manhã.** Às 08h26 Vicente mandou enviar o ramo, e ele foi para o GitHub. Às 08h46 pediu a conferência de que a coleta traz o que precisamos, segundo os nossos critérios, inclusive nas automações. A conferência achou um defeito: a colheita filtrava por palavra inteira antes da pré-triagem, e "cajueiro" e "cajucultura" sumiam sem deixar pegada. Foi corrigido às 08h54 (`14718fbb`), e às 08h56 ele confirmou os três casos travados que mudaram (`1f76ea39`). Às 09h01 e às 09h07 ele lembrou que o sistema é para as culturas líquidas brasileiras em geral, que o caju é só o caso para aprovar e que não se cria regra em cima de regra. A regra das consultas gerais passou a tirar tudo do acervo, sem lista fixa do caju. Das 09h14 às 09h23 ele deu a regra de não espalhar pontos de memória pelo sistema, autorizou a limpeza e pediu que ela também limpasse os testes do mesmo hábito. A limpeza foi feita em quatro partes, cada uma com seus testes: os scripts às 09h49 (`7fc6d5ed`), os esquemas, configurações e workflows às 10h10 (`290bb7bf`), os agentes e habilidades às 10h19 (`ebf762c8`) e, às 10h37, a memória reunida em `trilhas/` com o índice, o `AGENTS.md` só com as regras em vigor e as pastas `regras/` e `legal/` na raiz (`5388ea3a`).

**17/12/2026, 12h46.** Vicente pausou o trabalho no Duet para continuar no Antigravity e pediu este arquivo, gravado direto no principal. Às 12h53 acrescentou: "Talvez tenha coisa só no computador. O antigravity tem de analisar isso e continuar integrando as coisas". Daí o passo zero.

## O estado exato no ramo de trabalho

A suíte (`python scripts/rodar_testes.py`) dá 676 casos OK, nenhuma falha e 3 pendentes, que são os do kit de fonte primária e já eram pendentes no original. A trava de testes (`python scripts/trava_testes.py`) dá 679 casos em ordem, e todas as confirmações de Vicente estão em `testes/confirmacoes-testes.jsonl`. A conferência de higiene (`python scripts/conferir_habito.py`, versão 0.3) não acha nada nos scripts, esquemas, ambientes, workflows, agentes, habilidades, regras e arquivos de raiz. O último registro de execução é o EX-0183, em `trilhas/logs/`. A vistoria da casa (`python scripts/manutencao.py`) não pede arrumação e deixa 25 coisas para olhar: ramos de trabalho antigos já juntados ao principal, que o dono pode apagar no GitHub, e caminhos citados em textos antigos que não existem mais.

## As decisões de Vicente, com as palavras dele

- 14/12: "Nada tem de precisar de decisão minha. O acordo é pra vc resolver com a habilidade."
- 14/12: "apenas a leitura das 2544 entradas ficam de fora. o resto nada depende de decisao minha. questoes legais que ainda nao foram tratadas tratar com a leitura das leis e das regras eticas existentes no projeto e fora dele. entao a unica trava que continua é o agsto de ia com leituras que o projeto vai fazer quando ele for executado".
- 14/12, sobre o repositório novo: "Desligar no novo" (as agendas das rotinas).
- 17/12, sobre o Colab: "ainda não decidi".
- 17/12: "Tem de incorporar no cultura líquida. Não apenas fazer buscar. Incorporar para fazer as buscas de rotina."
- 17/12: "Confirmar que as informações poderão ser coletadas como precisamos, as que precisamos e segundo os nossos critérios. Não seguir alienado do que precisamos incluindo as automatizacods".
- 17/12, sobre o grupo nimuendaju: a leitura "tem de ser onsite que deve ser mais informativo que possuidor das bases".
- 17/12: "o CLB é cultura líquida brasileira, já é para falar de cultura líquida de geral do Brasil, e estamos trabalhando no caju para aprovar", e não se cria regra em cima de outra regra.
- 17/12: nada de "pontos de memória no código ou onde o sistema precisa"; a memória pode existir, mas organizada, para que ele "e qualquer outra IA" saibam onde está tudo. E nada de "colocar em codigo fatos que sao efemeros ou apenas mockup ou teate".
- 17/12: "O duet não pode ter esse hábito", e "Essa limpeza deve acontecer em outros projetos se bem sucedido sem quebrar o projeto".
- Regra fixa: nunca fazer algo que ele não autorizou.

## O que falta (pendências não feitas)

1. **O trabalho do ramo ainda não está no principal.** Os oito commits de 17/12 estão no ramo `claude/project-thread-om7nrr` (topo `5388ea3a`), com os testes passando. Levá-los ao `main` depende da palavra de Vicente.
2. **A rede para as fontes novas.** Os endereços www.etnolinguistica.org (Biblioteca Digital Curt Nimuendajú), groups.google.com (o grupo nimuendaju, lido no site) e os das hemerotecas estaduais não abriram no ambiente do Duet. Depois de abertos, os passos fonte a fonte estão em `trilhas/clv02/fontes-novas.md`, na parte "O que falta para ligar": robots.txt e termos, ficha de acesso, uma resposta real gravada para os testes e a linha ligada na agenda. Proteção anti-robô nunca se contorna, e o ritmo é de uma requisição por segundo.
3. **Os atos que só Vicente pode fazer**, listados em `trilhas/clv02/atos-do-curador.md`: confirmar a licença, marcar a primeira CLB como publicada, informar autores de Fontes, o cadastro no SisGen, o consentimento do povo Tremembé se o detalhe for publicado um dia e a leitura dos termos do Internet Archive.
4. **A proteção do principal.** É uma configuração do repositório no GitHub (uma regra que impede envio direto pela identidade da rotina), e só o dono do repositório pode ligá-la nas configurações.
5. **A leitura com IA das Entradas**, travada pelo gasto, por decisão de Vicente. Fica para quando o sistema rodar pelo próprio pipeline. O plano de leitura com GPU no Colab existe só no Duet, fora do GitHub, e ele ainda não decidiu usá-lo.
6. **A limpeza que sobrou.** Ainda há números de cartão e de decisão em comentários de alguns arquivos de teste (como os de `testes/rodada-b`, `testes/nucleo` e `testes/rotinas`), referências de decisão no `GLOSSARIO.md` e guias que moram dentro de `trilhas/2026-10-29_K-109/guias`. Não quebram nada, mas seguem o hábito que Vicente pediu para tirar.

## Como continuar no Antigravity

1. Feito o passo zero, passar para o ramo `claude/project-thread-om7nrr` (ou para o ramo novo do passo zero, se algo foi integrado). Num computador sem cópia, clonar `github.com/Indalt/culturaliquidav02` antes.
2. Rodar `git config core.hooksPath .githooks`, para os ganchos de commit e de envio valerem.
3. Ler o `AGENTS.md`, que tem as regras em vigor, depois o `trilhas/INDICE.md` e o `trilhas/RETOMAR.md`. O bastão entre Claude Code e Antigravity passa pelo `trilhas/RETOMAR.md`, um agente por vez.
4. Conferir o estado com `python scripts/relatorio_dia.py`, `python scripts/rodar_testes.py`, `python scripts/trava_testes.py` e `python scripts/conferir_habito.py`. Os números de cima são a referência.
5. Seguir as regras de sempre: teste escrito antes de mudar o sistema; caso travado só muda com a confirmação de Vicente, gravada com `scripts/trava_testes.py --confirmar`; nada de memória fora de `trilhas/`, nem nome, data de conversa ou fato de teste no código; nenhum envio ao principal sem a palavra dele.
6. Quando Vicente disser, levar o ramo ao principal. Depois, ligar as fontes novas pelos passos de `trilhas/clv02/fontes-novas.md`.
