# Decisões da frente coleta (CLV02)

Cada bloco diz a pendência, a decisão aplicada, o precedente (copiado literalmente do arquivo citado) e os
artefatos afetados. A prova executável de cada item está em `trilhas/clv02/frentes/coleta.json` e nos casos de
`testes/clv02-coleta/casos.json`.

### Insumo 49 — Entrada retirada sem a chave do item; barreira da ficha mais estreita que o vocabulário
- Pendência ou divergência encontrada: a Entrada retirada só podia guardar id, origem e fundido_em, sem o identificador; o `deduplicar.py` ignorava a retirada, e a coleta seguinte recriava o mesmo item com ID novo. A barreira lida da ficha de acesso pelo `wayback.py` era uma expressão regular própria, mais estreita que as palavras que as fichas usam (DDoS-Guard, "desafio", cf-mitigated) (`esquemas/entrada.schema.json`, `scripts/deduplicar.py`, `scripts/recorte.py`, `scripts/wayback.py`).
- Decisão aplicada: a Entrada retirada pode guardar o identificador (a chave da deduplicação), nunca o conteúdo; o `deduplicar.py` indexa retiradas e fusões, devolve a retirada para a mesma chave e reprova em `--conferir` a Entrada que recria item retirado; o `recorte.py` não cria Entrada para item retirado e deixa só a pegada, com o motivo. A barreira da ficha passou a uma função só (`_coleta.barreira_da_ficha`), com os mesmos sinais do cliente da coleta mais os nomes que o rastreador anota, e exige que a decisão da ficha seja "falta"; ficha aceita que diz "sem desafio" não barra.
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "retirada deixa o ID com a marca "retirado", sem o conteúdo. Assim, todo link e toda trilha continuam válidos."
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "uma Entrada por item, mesmo quando várias Consultas o acham"
- Precedente documental: `AGENTS.md` — "fonte que barra robô só vai a adaptador se os termos permitem e um host oficial responde sem desafio; nunca se contorna proteção."
- Artefatos afetados: `esquemas/entrada.schema.json`, `scripts/deduplicar.py`, `scripts/recorte.py`, `scripts/_coleta.py`, `scripts/wayback.py`, `testes/clv02-coleta/`.

### Insumo 55 (com 45) — Falta de busca sem tipo próprio e nunca encerrada
- Pendência ou divergência encontrada: "busca interrompida por teto" e "total desconhecido" entravam como Falta de tipo "outro", reconhecidas só pelo começo do texto, e ficavam abertas depois que o Recorte se completava; cada rodada que batia no teto podia abrir outra (`esquemas/falta.schema.json`, `scripts/recorte.py`; 51 + 1 Faltas assim no acervo).
- Decisão aplicada: tipo próprio `busca_incompleta` com `subtipo_busca` (os dois nomes da Fundação) e `caminho`; a Falta de busca é uma só por Recorte e subtipo enquanto vale; encerra-se com o campo `encerramento` (data, motivo, quem, versão da regra) quando o Recorte fica "percorrido pela busca" ou "lido por inteiro" (teto) ou quando a fonte passa a informar o total (total desconhecido), sem apagar a Falta. Novo `scripts/faltas_busca.py` (`--conferir`, `--migrar`, `--encerrar`); o `recorte.py` usa as mesmas regras ao fechar a rodada. No acervo: as 52 Faltas antigas passaram ao tipo próprio (texto intacto) e 11 foram encerradas, com log.
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "teto estourado leva a Falta "busca interrompida por teto""
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "Reabrem o Recorte: variante nova, título novo, OCR refeito, novidade no canal da fonte, esquema ou validador novo, Falta resolvida."
- Precedente documental: `AGENTS.md` — "10. Quarentena não descarta; valências equilibradas (P85–P87)."
- Artefatos afetados: `esquemas/falta.schema.json`, `scripts/faltas_busca.py`, `scripts/recorte.py`, `acervo/faltas/` (52 Faltas de busca: tipo e, em 11, encerramento), `trilhas/logs/2026-12-14_script.jsonl`, `testes/clv02-coleta/`.

### Insumo 69 — PDF com mapa de fonte trocado entra no acervo sem aviso
- Pendência ou divergência encontrada: o texto extraído de PDF com mapa de fonte ruim troca letras por sinais ("pedœnculo", "entªo", "Ø"); o Trecho exato era localizado contra esse texto e entrava como "localizado" (`scripts/localizar_trecho.py`; TR-0070 e TR-0071 no acervo).
- Decisão aplicada: valor provisório `troca_caracteres_pdf` (sinais e regra, versão troca-caracteres-0.1); o `localizar_trecho.py` não dá "localizado" onde a janela tem troca (vira "não verificável por máquina", com o caminho da transcrição marcada), a reconferência reprova o Trecho com troca, e o subcomando `varrer` lista os Trechos do acervo com troca; o `ler_fonte.py` avisa no manifesto. O texto não se corrige por inferência. TR-0070 e TR-0071 ficam listados, sem mudar o estado: a mudança pede uma Falta nova e a transcrição marcada, que ficam para a rotina com leitura da imagem.
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "origem do texto lido (fonte, Wayback ou transcrição por IA, marcada e com o link da imagem da página)"
- Precedente documental: `AGENTS.md` — "o não captado é Falta, dita e nunca completada"
- Artefatos afetados: `esquemas/valores-provisorios.json`, `scripts/localizar_trecho.py`, `scripts/ler_fonte.py`, `testes/clv02-coleta/`.

### Insumo 68 (com 130) — o que não se lê nem sempre vira Falta com caminho
- Pendência ou divergência encontrada: cada repositório dá o texto por uma via (DSpace 7 em Angular sem link do PDF, servidor fora, PDF em imagem, agregador que só traz o link de origem); a casca da aplicação ou a página de verificação podia ser gravada como texto da fonte, e a Entrada não lida ficava só no manifesto temporário (`scripts/ler_fonte.py`).
- Decisão aplicada: valor provisório `leitura_fonte` (ler-fonte-0.3). DSpace 7 lido pela API REST do próprio repositório (handle → item → pacote ORIGINAL → primeiro PDF), pelo mesmo cliente; página sem PDF, sem meta da obra e com pouco texto não é texto da fonte; PDF sem texto legível é dito como imagem; nenhum dos dois vai à cópia arquivada; toda Entrada não lida vira Falta "fonte inacessível" com `caminho` (via humana, transcrição marcada, outra via ou repetir), uma só por Entrada enquanto vale, encerrada com trilha quando a leitura acha o texto. Testes só com respostas gravadas, sem rede.
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "O que é barrado vira escavação por pessoa, pedido de acesso à instituição ou a Falta "fonte inacessível"."
- Precedente documental: `AGENTS.md` — "o não captado é Falta, dita e nunca completada"
- Precedente documental: `AGENTS.md` — "fonte que barra robô só vai a adaptador se os termos permitem e um host oficial responde sem desafio; nunca se contorna proteção."
- Artefatos afetados: `esquemas/valores-provisorios.json`, `esquemas/falta.schema.json` (campo `caminho`), `scripts/ler_fonte.py`, `testes/clv02-coleta/fixtures-leitura/`, `testes/clv02-coleta/raiz-leitura/`, `testes/clv02-coleta/casos.json`.

### Insumo 52 — proibição expressa nos termos de uso só como texto livre
- Pendência ou divergência encontrada: a proibição expressa de acesso automatizado barra agora, mas a ficha de acesso a guardava em texto livre e nenhum script a lia; só o robots.txt barrava (`esquemas/ficha-acesso.schema.json`, `scripts/_coleta.py`).
- Decisão aplicada: campo estruturado `proibicao_expressa` na ficha (estado, hosts, trecho, URL e data; hosts, trecho, URL e data obrigatórios quando proíbe); o cliente da coleta lê as fichas e barra o pedido ao host vedado antes do robots.txt, inclusive no destino de redirecionamento (`BloqueioTermos`); o `wayback.py` e o `ler_fonte.py` não consultam cópia nem fonte desse host. As fichas atuais não têm o campo; preenchê-lo fica com quem refaz a ficha.
- Precedente documental: `AGENTS.md` — "barram **agora** proibição expressa, cópia além da citação, dado pessoal e modo de preparar substância controlada"
- Artefatos afetados: `esquemas/ficha-acesso.schema.json`, `scripts/_coleta.py`, `scripts/wayback.py`, `scripts/ler_fonte.py`, `testes/clv02-coleta/raiz-termos/`, `testes/clv02-coleta/casos.json`.

### 17/12/2026 — o filtro local da colheita segue a regra em uso (família do insumo)

- Pendência ou divergência encontrada: na colheita (OAI-PMH e feed), `scripts/recorte.py` filtrava os itens com `casa()` (palavra inteira) antes da pré-triagem. A regra em uso é a pretriagem-0.2 (`trilhas/clv02/decisoes/trava.md`, insumo 58), que segue a família do insumo (caju → cajueiro, cajucultura, cajuína). O item com "cajueiro" no título sumia antes da regra, sem pegada.
- Decisão aplicada: `casa_na_colheita()` aceita a palavra da família como a forma do Termo de insumo (na Consulta mista, ainda com um descritor). O filtro da colheita nunca fica mais estreito que a pré-triagem.
- Precedente documental: insumo 58 e D-031 (inclusão por insumo é critério); D-045 (todo item achado deixa pegada; nada some sem registro).
- Artefatos afetados: `scripts/recorte.py`; caso novo em `testes/coleta/casos.json` com `testes/coleta/raiz-familia/` e `testes/coleta/fixtures/feed-familia/` (sintéticos, host .example); dois casos do leitor de feed de 17/12 mudam de número (a cajuína passa a entrar pela Consulta do caju) e esperam a confirmação na trava.
