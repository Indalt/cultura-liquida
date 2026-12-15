# Regras decididas pela frente regras do CLV02 (14/12/2026)

As regras que a reunião do K-004 (bloco 2) deixou para Vicente dar, decididas pelos precedentes do projeto, como Vicente delegou. Não ficam em `trilhas/decisoes/` (que pede a confirmação dele): ficam aqui, com a origem, no registro de valores provisórios quando são número ou lista, e no código ou na habilidade que as aplica. O registro de cada decisão, com o trecho literal do precedente, está em `clv02/decisoes/regras.md`. As lacunas formais estão em `clv02/regras/lacunas.json`.

## R-TF — Listas da triagem fixa conferidas e medidas (insumo 53)

1. Toda norma citada por um caso ou por um aviso de `esquemas/triagem-fixa.json` tem conferência na fonte oficial, registrada em `clv02/regras/conferencia-normas-2026-12-14.json` (referência, URL, fragmentos lidos, resultado). O `scripts/conferir_normas_triagem.py` reprova a norma sem conferência ou com fragmento lido que não está no trecho guardado. A norma conferida antes (K-105, K-124) aponta a conferência anterior.
2. A Lista E segue a atualização oficial e atual do Anexo I da Portaria SVS/MS 344/1998 (RDC Anvisa 985/2025, atualização n. 96), e não a cópia de 2022: entram *Mitragyna speciosa*, *Papaver somniferum* e *Salvia divinorum*.
3. A lista de conhecimento tradicional pega as formas que faltavam: `indio*` e `indigena*` (índio, índios, indígena, indígenas).
4. As listas se medem no acervo pelo `scripts/medir_triagem_fixa.py` (quantos Trechos e Proposições cada palavra pega), com a medida gravada; a medida não muda a lista sozinha. Valor provisório: `listas_triagem_fixa`.
5. Versão da regra: `triagem-fixa-0.3.1`.

Origem: insumo 53; D-042 (a triagem fixa e as barreiras); "Leis no planalto.gov.br: extrair só o artigo" (AGENTS.md).

## R-ALC — Bebida alcoólica: aviso, não Falta (insumo 67)

1. O registro que fala de bebida que pode ser alcoólica **e** traz o modo de preparar recebe um **aviso**, não uma Falta: a bebida alcoólica não está entre o que a D-042 faz Falta, e o modo de preparar só barra agora na substância controlada (Lei 11.343, art. 33).
2. O aviso diz a lei com o trecho conferido (Decreto 12.709/2025, art. 11, II, que define bebida alcoólica; ECA, art. 81, II, que proíbe a venda a criança ou adolescente) e o que fazer em cada uso (educação, pesquisa, campo de ação, publicação). Sem o modo de preparar, não há aviso.
3. O aviso não barra ato nenhum, não pede liberação e não diz "pode". Aviso com norma incompleta não sai: o script recusa.
4. Aplicam: `scripts/triagem_fixa.py` (bloco `avisos` da regra; a linha final diz "N aviso(s)") e a pergunta 9 da habilidade triagem-juridica.

Origem: insumo 67; D-042; a proposta de Vicente do insumo 87 (avisar da lei em cada uso).

## R-CT — Regra geral do conhecimento tradicional para as CLB seguintes (insumos 87, 66, 90, 124)

1. **Aviso sempre.** Em todo trecho de possível conhecimento tradicional, o juridico avisa da lei e do que fazer em cada uso (educação, pesquisa, campo de ação, publicação), sem barrar a descrição do saber público. A lei do aviso: Lei 13.123, art. 2º, II; art. 9º, caput e § 2º; art. 10, II.
2. **Atribuição genérica ou histórica** ("os nativos", "os índios", "foi desenvolvida pelos indígenas"), sem povo, comunidade ou agricultor tradicional nomeado como detentor hoje: o detalhe fica no Git; a Falta é só para publicar (a letra b da pergunta 2 da triagem-juridica, que fica), com o aviso; sem detentor que se possa vincular, a origem é não identificável (art. 2º, III) e o acesso independe de consentimento (art. 9º, § 2º), mas a origem se indica em toda publicação (art. 10, II).
3. **Povo, comunidade ou agricultor tradicional nomeado como detentor:** Falta só para publicar; o detalhe vai à pasta local (D-043, 3); o consentimento prévio informado vem antes do campo de ação (art. 9º, caput).
4. **A D-047 fica como está:** vale só para a cajuína; a atribuição histórica de origem (o TR-0031) não é atribuição "hoje" a povo como detentor, que é a premissa da D-047.
5. **Guia:** a Falta de conhecimento tradicional aponta o guia real `G-sisgen-lei-13123`; o `scripts/conferir_guias.py` reprova a Falta que aponta guia que não existe ou que só existe como exemplo. O exemplo travado `falta-conhecimento-tradicional.json` fica como estava, e o exemplo novo `falta-ct-guia-real.json` mostra o guia real.
6. Separar o caso 2 do caso 3 é leitura de sentido: fica no contrato da triagem-juridica (pergunta 2, letras d, e, f), sem lista de nomes de povos no código (lacuna L-CT-1).

Origem: proposta de Vicente no K-110 (item d); D-047, diretrizes (2), (4) e (5); D-043 (3); D-042.

## R-PES-JUNCAO — Quando formas de um nome são a mesma pessoa (insumo 77)

1. Uma forma se junta ao nome de uma pessoa (o mesmo código) só quando:
   a. é parte do nome: as palavras da forma, fora os tratamentos (Dona, Seu, Mestre, Tia...), estão todas no nome; ou
   b. a fonte liga as duas formas num trecho que traz as duas (no arquivo de rótulos, fora do Git: `juncao_fonte`, forma → trecho).
2. Idade, data, município ou papel iguais não juntam pessoas. Sem o trecho, são dois rótulos e dois códigos.
3. Quem confere: o `scripts/gravar_extracao.py` (e o `scripts/ligar_pessoas.py`), que reprova a junção sem base e nada grava; o trecho de base fica no arquivo de rótulos e na tabela local, nunca no Git. Regra `pessoas-0.1`; valor provisório `pessoas_juncao`.

Origem: insumo 77; o código opaco e a tabela fora do Git (valor `tabela_codigo_nome`); a regra de ouro (nada se completa por palpite).

## R-PES-PROVISORIO — A Entrada com pessoa citada segue sem a tabela (insumo 128)

1. Sem a tabela código → nome (que fica na máquina de Vicente), a Entrada com fala de pessoa citada grava com `gravar_extracao.py --sem-tabela`: um código P-nnnn **provisório por Entrada e rótulo**, com a nota "código provisório por Entrada (pessoas-0.1)", só código e papéis; nenhum nome é lido da tabela nem gravado.
2. A ligação ao código da tabela se faz na máquina local, com `scripts/ligar_pessoas.py` e o arquivo de ligação fora do Git: o código entra na tabela; o mesmo nome noutro código fica anotado na tabela local; a nota do Git perde a marca de provisório, sem nome.
3. O código provisório não é código da tabela: a regra "Rotinas não criam código de pessoa" (valor `tabela_codigo_nome`) segue para o código da tabela. Valor provisório: `pessoas_codigo_provisorio`.
4. A rotina com IA ainda deixa a Entrada para a conversa (lacuna L-PES-2, da frente das rotinas); a junção no Git de dois provisórios da mesma pessoa é a lacuna L-PES-1.

Origem: insumo 128; valor `tabela_codigo_nome`; D-032.

## R-SEMTERMO — Proposição cujo trecho não nomeia termo e cujo contexto aponta outra CLB (insumo 97)

1. Quem lê o contexto (avaliador ou curador) declara a CLB que ele aponta e onde leu (`base`, obrigatória); o contexto pode ficar na pasta local.
2. A decisão é pelo trecho, igual às Evidências separadas "sem termo" (a5-31 a a5-34 do K-111): o nome não se infere do contexto.
   a. o trecho nomeia um Termo da CLB (ou um Termo relacionado que não é de outra CLB, como o insumo): **fica**;
   b. o trecho nomeia o Termo da CLB que o contexto aponta: **vai a ela** (D-039);
   c. o trecho não nomeia termo: **sem termo**: sai da conta da CLB sem ir à outra, e fica visível.
3. Aplica: `scripts/clb_sem_termo.py` (regra `clb-sem-termo-0.1`). A PR-0412, pela declaração em `clv02/regras/declaracao-contexto-outra-clb.json`, dá "sem termo". A marca se grava no acervo com `scripts/clb_sem_termo.py --marcar` e a conta de μ e λ a respeita (a lacuna L-SEMTERMO-1 fechou na segunda leva do CLV02; a PR-0412 está marcada).

Origem: insumo 97; K-111 (a5-31 a a5-34); D-039.

## R-ABON — Evidência de leitura divergente não abona o nome (insumo 123)

1. A Evidência de "leitura divergente" não abona o Termo nem a variante: fica visível na Proposição, fora da abonação, como fica fora da conta de μ e λ (D-041).
2. Aplica: `scripts/validar_acervo.py`, item 6 (reprova); contrato na habilidade registrar-termo (passo 4).

Origem: insumo 123; D-041.

## R-IH — Alcance de "intervenção humana" na D-049 (insumo 112)

1. Critério único, literal da D-049: o que **a fonte** pede para abrir o acesso.
2. **Espera financiamento** (passo para melhoria, D-049 (3)): a fonte pede conta, login ou chave, mesmo grátis (o caso da caixa de e-mail que receberia os Alertas do Google); ou pede que uma pessoa da instituição conceda o acesso (o pedido de acesso a uma instituição, D-048, item 4).
3. **Segue o plano:** a fonte não pede nada: a busca à mão numa página pública (via humana da D-044), a entrada por link de Vicente, a leitura dos termos no navegador (K-208).
4. Aplica: `scripts/via_de_acesso.py` com `esquemas/intervencao-humana.json` (regra `intervencao-humana-0.1`); valor provisório `intervencao_humana`.

Origem: insumo 112; D-049; fala de Vicente de 05/11/2026; D-044; K-110 (entrada por link).

## R-TERMOS — A fonte cujos termos de uso o robô não lê (insumo 109)

1. Sem página oficial de acesso automatizado do mesmo serviço (documentação para desenvolvedores, API ou página de bots): Falta que barra agora o acesso automatizado, porque sem ler os termos não se descarta proibição expressa (D-042); a fonte segue pela via humana (D-044) e a pessoa lê os termos no navegador (K-208).
2. Com página oficial que permite, com o endereço registrado: vai à rotina pelas regras dessa página (como a OpenAlex no K-112). Página oficial que proíbe: via humana.
3. Aplica: `scripts/via_de_acesso.py`. A F-0034 segue até o K-208 (lacuna L-IH-1).

Origem: insumo 109; D-042, diretriz (1); D-044; triagem do K-112 (Internet Archive e OpenAlex).
