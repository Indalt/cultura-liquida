# Decisões da frente produto (CLV02, segunda onda): K-118, K-119 e K-120

Cada decisão foi tomada pelo precedente do próprio projeto, sem IA paga e sem ler Entradas. As provas são os
casos de `testes/clv02-produto/casos.json` (rodados por `scripts/rodar_testes.py`) e os comandos ditos em
`clv02/frentes/produto.json`.

### K-118 — site público estático só com fichas aprovadas
- Pendência ou divergência encontrada: o cartão K-118 ("o site publicando sozinho, e só fichas aprovadas",
  `trilhas/planejamento/quadro.md`) e o Passo 6 da Fundação pedem o site gerado do acervo; não havia gerador.
  O que pode sair (estados publicáveis, campos proibidos, licença, aviso) é decidido em paralelo pela frente
  legal, em `esquemas/politica-publicacao.json`, que esta frente não cria.
- Decisão aplicada: `scripts/site_publico.py` (site-publico-0.1, biblioteca padrão) gera o site a partir de
  `acervo/fichas/`, lendo a política por caminho (`--politica`, padrão `esquemas/politica-publicacao.json`) e
  recusando gerar sem ela ou com chave faltando ou a mais. A ficha sai só quando o estado do título está em
  `status_publicaveis` e ela passa na checagem das fichas do `validar_acervo.py` (frase factual sem marca de
  Proposição barra a ficha). Os campos de `campos_proibidos` saem em qualquer nível (dados abertos, tabela de
  Proposições, grafo, Evidências) e na linha da ficha rotulada com o nome deles; os comentários internos da
  ficha não saem. Toda página leva a licença, o aviso legal, as fontes legais e a versão da política, e a
  política de conteúdo do navegador que barra recurso de fora. A saída fica fora do Git (fora do repositório,
  ou em `site-publico/`, posta no `.gitignore`); pasta com arquivos de outro dono não se apaga. `--conferir`
  relê um site pronto contra a política, sem confiar no gerador. O site não foi publicado.
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "o validador reprova toda frase **factual** de ficha sem marcação de Proposição; o site só publica fichas aprovadas; e uma mudança no acervo aparece no site sem intervenção manual."
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "Site estático gerado a partir do acervo e republicado sozinho a cada mudança"
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "**Dados abertos:** exportação das fichas, das Proposições e das Evidências."
- Precedente documental: `esquemas/valores-provisorios.json` — "'publicada' existe e não se usa no piloto: fica com Vicente, na decisão de publicar (K-010)."
- Precedente documental: `AGENTS.md` — "- Não publicar site."
- Precedente documental: `.gitignore` — "# Wiki local do bloco 8 (Quartz e a saída gerada), só na máquina"
- Precedente documental: `AGENTS.md` — "16. Infraestrutura simples, fidedigna e segura."
- Artefatos afetados: `scripts/site_publico.py`, `.gitignore`, `testes/clv02-produto/casos.json`,
  `testes/clv02-produto/teste_produto.py`, `testes/clv02-produto/politica-exemplo.json`,
  `testes/clv02-produto/politica-incompleta.json`, `testes/clv02-produto/raiz/`

### K-118 — de onde se lê o estado da ficha
- Pendência ou divergência encontrada: o registro da CLB (`esquemas/clb.schema.json`) não tem campo de estado;
  o estado editorial (eixo 5) está escrito no título da ficha (`acervo/fichas/CL-0001.md`: "— estado: ficha
  montada").
- Decisão aplicada: o gerador lê o estado do título da ficha ("— estado: <valor>") e só aceita os valores do
  eixo 5 do registro de valores; estado fora do eixo 5, ou ausente, deixa a ficha fora. Estado da política
  fora do eixo 5 vira aviso (nenhuma ficha o terá), para a política da frente legal usar os mesmos nomes.
- Precedente documental: `esquemas/valores-provisorios.json` — "'publicada' existe e não se usa no piloto: fica com Vicente, na decisão de publicar (K-010)."
- Artefatos afetados: `scripts/site_publico.py`

### K-119 — vista navegável do grafo 4D, gerada dos dados
- Pendência ou divergência encontrada: o cartão K-119 pede: tensões lado a lado, "não observada" na matriz e o
  clique da ficha ao grafo e de volta (`trilhas/planejamento/quadro.md`); o grafo existe (`grafo/nos.json`,
  `grafo/arestas.json`, `scripts/montar_grafo.py`), mas a vista navegável ficou fora do K-110 (o quadro diz "a vista navegável (Passo 7)" entre o que ficou fora).
- Decisão aplicada: `scripts/vista_grafo.py` (vista-grafo-0.1) gera HTML com SVG estático, sem script, a partir
  do grafo que existe: Y nas colunas, Z nas linhas, cor pela W (Falta como nó vazio), arestas pelo estado de μ
  e λ e as de tensão em destaque; as tensões lado a lado (a favor e divergente no mesmo lugar, e as duas
  afirmações opostas, por `tensoes_formais.py`; as arestas marcadas com tensão no acervo), cada lado com a
  Evidência e o trecho; a matriz X×Y em que a célula sem Evidência conferida (eixo 3) de trecho localizado
  (eixo 2) diz "não observada" e não vira Falta; a linha do tempo Z e a lista por W (o papel dos filtros numa
  página estática); cada nó leva à Proposição na ficha e a ficha leva ao nó. `--conferir` compara a vista com
  `grafo/` e reprova a vista mexida à mão. A ordem das linhas Z no desenho é só de leitura (primeiro ano ou
  século que o período diz); o período aparece como a fonte o diz.
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "**Pronto quando:** duas Proposições em tensão aparecem juntas, cada uma com sua Evidência; a célula X×Y sem nenhuma Evidência verificada aparece como "não observada", e só vira Falta ou vácuo com indício; e o clique leva da ficha ao grafo e de volta."
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "Assim a visualização é uma leitura dos dados, nunca um desenho feito à mão (P61, P66)."
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "vistas geradas primeiro como páginas e tabelas: matriz X×Y com vácuos, linha do tempo Z, filtros W e rede de nomes;"
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "a vista 4D precisa de componente próprio, porque o Quartz mostra só ligações entre notas (§5.7);"
- Artefatos afetados: `scripts/vista_grafo.py`, `scripts/site_publico.py` (a vista de cada ficha publicada),
  `testes/clv02-produto/raiz/grafo/`, `testes/clv02-produto/casos.json`, `testes/clv02-produto/teste_produto.py`

### K-119 — o que conta como Evidência verificada na matriz
- Pendência ou divergência encontrada: a Fundação fala em "Evidência verificada" sem dizer o campo; no acervo,
  a Evidência tem o eixo 3 ("não conferida", "conferida", "leitura divergente") e o Trecho o eixo 2.
- Decisão aplicada: verificada é a Evidência "conferida" (eixo 3) cujo Trecho está "localizado" (eixo 2); a
  "leitura divergente" e a "não conferida" não fazem a célula observada. A célula só com Elementos sem
  Evidência verificada diz "não observada" e lista esses Elementos, para nada sumir.
- Precedente documental: `esquemas/valores-provisorios.json` — "script e pessoa; confere a nossa leitura, não a prática (D-038)"
- Artefatos afetados: `scripts/vista_grafo.py`

### K-120 — como uma ilustração entra e o validador que barra a sem origem
- Pendência ou divergência encontrada: o cartão K-120 ("cada ilustração com a origem dita, conferida contra a
  ficha", `trilhas/planejamento/quadro.md`) e o §5.8 pedem legenda de origem e estado de validação; não havia
  contrato nem conferência, e a ficha CL-0001 diz a Falta da ilustração.
- Decisão aplicada: a ilustração entra como arquivo `acervo/ilustracoes/IL-nnnn.<svg|png|jpg|jpeg|webp>` e
  registro `IL-nnnn.json` ao lado (`esquemas/ilustracao.schema.json`; prefixo IL no registro de valores e em
  `scripts/_acervo.py`): a CLB, o arquivo e o sha256, a legenda, a origem (tipo, o que e como, autor só por
  código, licença, a Fonte quando reproduz uma, o modelo quando é IA) e a validação. `scripts/ilustracoes.py`
  barra imagem sem registro, registro sem origem ou sem licença, autor fora do código, IA sem o modelo,
  sha256 que não bate, arquivo acima do tamanho de baixa resolução, SVG com script ou recurso de fora,
  conferida pelo próprio autor e conferida contra Proposição de outra CLB; o `validar_acervo.py` (item 15) chama
  a mesma conferência. Só a "conferida contra a ficha" sai no site, com a origem dita na legenda. Nenhuma
  imagem foi gerada (nem por IA).
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "[PROPOSTA] Toda imagem traz legenda de origem (fonte, autor ou IA) e status de validação. Nada na imagem pode contradizer a ficha."
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "**Pronto quando:** cada ilustração diz de onde veio e foi conferida contra a ficha."
- Precedente documental: `AGENTS.md` — "o [PROPOSTA] da Fundação vira valor provisório usado"
- Precedente documental: `AGENTS.md` — "quem propõe não aprova"
- Precedente documental: `esquemas/valores-provisorios.json` — "nenhum guarda dado pessoal: no Git, só códigos opacos"
- Artefatos afetados: `esquemas/ilustracao.schema.json`, `scripts/ilustracoes.py`, `scripts/_acervo.py`,
  `scripts/validar_acervo.py`, `esquemas/valores-provisorios.json` (prefixo IL e valor `ilustracao_tecnica`),
  `scripts/site_publico.py`, `testes/clv02-produto/raiz/acervo/ilustracoes/`, `testes/clv02-produto/esquema/`

### K-120 — o tamanho de "baixa resolução" (valor provisório)
- Pendência ou divergência encontrada: o §5.8 pede ilustração "de baixa resolução" sem número; não há medida
  no projeto.
- Decisão aplicada: sem precedente numérico, o limite fica como valor provisório no registro do projeto
  (`ilustracao_tecnica.tamanho_max_bytes` = 204800, 200 KB, com os formatos), a calibrar quando a primeira
  ilustração real entrar. Mudar o número não apaga nada: a imagem acima dele só é barrada até o registro mudar.
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "Cada item pode ter uma ilustração de baixa resolução"
- Precedente documental: `AGENTS.md` — "o [PROPOSTA] da Fundação vira valor provisório usado"
- Artefatos afetados: `esquemas/valores-provisorios.json`
