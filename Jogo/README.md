# Jogo: mockup de "Eles Vivem"

Pasta do jogo que você pretende fazer quando o sistema estiver pronto. Aqui ficam os trabalhos já produzidos, reunidos para virar, aos poucos, um jogo completo. Tudo é **mockup**: versão para testar ideias, não versão verificada. Os dados do projeto Cultura Líquida ainda **não** entram aqui.

## Como ler esta pasta

- **Base de conhecimento:** não verificada. Isso não quer dizer que esteja errada: cada afirmação é hipótese a conferir antes de virar fato no jogo.
- **Protótipo:** jogo jogável no navegador, reformado depois da crítica de essencialização (comunidade contemporânea, sem "aldeia fora do tempo").
- **Design (Stitch):** esqueletos SVG, telas e o sistema de design "Saberes Vivos". Os SVGs são **esqueletos de articulação**, não arte final.
- **Origem:** a conversa original, intacta, para conferir qualquer trecho.

## Estrutura

```
Jogo/
  README.md
  galeria.html                  abrir no navegador: todos os SVGs, a paleta e a lista de telas (funciona sem internet)
  manifesto-assets.json         lista de SVGs (com os grupos de cada um), telas e imagens extraídas
  00_origem/mockup              conversa original, intacta
  01_prototipo/                 eles_vivem_reformado.html (jogo jogável)
  02_base-conhecimento/         explorador_interativo_bebidas_culturas_e_categorias.html
  03_artefatos/                 zip do Stitch + pasta stitch/ (zip extraído, original intacto)
  04_assets/svg/                17 esqueletos SVG com nomes limpos; 04_assets/img/ imagens extraídas das telas
  05_telas-stitch/              18 telas HTML em cópia leve (o PNG de ~1 MB embutido virou arquivo)
  06_jogo/                      JOGO v2: cenario-01-cauim.html (abre com duplo clique, sem internet); src/ tem o modelo; cenas/ recebera os fundos
  scripts/                      importar_stitch.py, gerar_galeria.py, montar_jogo.py (refaz o jogo) e gerar_imagens.py (fundos pelo Nano Banana)
```

## O que foi feito

1. **Conversa original** movida para `00_origem/` sem alteração. Ficaram de fora as respostas finais (acesso ao Stitch, CLI local, roteiro de pastas), como você pediu.
2. **Protótipo extraído** da conversa. Correções mecânicas, todas por falha de cópia ou do código original:
   - `< !DOCTYPE` corrigido para `<!DOCTYPE`.
   - 23 ocorrências de `$ {` corrigidas para `${` nos textos de modelo.
   - **Erro no código original:** o desenho do pote chamava `ctx.ellipse` com um argumento a menos (linha 1360). Isso interrompia o desenho a cada quadro, e o pote e os personagens não apareciam. Corrigido.
   - **Testado no navegador:** abre, entra no território, mostra o pote e os quatro personagens, e o modo Óculos (raio-X) funciona. A partida inteira (colher, cozinhar, receber visitantes, os desfechos) **não foi jogada ponta a ponta**.
3. **Zip do Stitch aberto:** 73 arquivos, 3,1 MB. Os "2 milhões de tokens" vinham de dois HTMLs com uma imagem PNG embutida (1,1 MB e 0,9 MB). Separei as imagens e as telas ficaram leves.
4. **Biblioteca de SVG** com nomes sem acento perdido na exportação (por exemplo `passaros_e_vento`) e a lista dos grupos articuláveis de cada um.

## O que o design cobre

- **Polo I = 12 sistemas** (#01 a #05 e #07 a #13): todos com tela, objetos em SVG e paisagem sonora. O #06 e o #14 ao #27 ficam fora do Polo I.
- **#01 Cauim:** o pote é `pote_e_bolhas_em_camadas` (pote, líquido, tampa de folhas e bolhas em camadas), com o bote do rio e a produtora articulável.
- **As ilustrações das cenas não estão no zip.** Elas ficavam hospedadas no Google (Stitch) e hoje pedem login: só sobraram duas imagens embutidas (a produtora com o cesto de mandioca e a microbiologista). Por isso os fundos precisam ser **gerados de novo** (ver abaixo) ou exportados do Stitch por você.
- **Telas do Stitch** ainda carregam Tailwind, fontes e imagens do Google; servem de referência de design, não vão para o jogo offline.
- **Regras do guia do Stitch usadas no jogo:** 5 planos (fundo, sombra, pessoa, pote, frente), 4 ciclos do personagem (repouso, andar, ofício, servir), objeto na mão separado, fundo e piso limpos, zero texto na arte.

## Jogo v2: cenário #01 Cauim (`06_jogo/cenario-01-cauim.html`)

Abra o arquivo no navegador. Fluxo: **filme de 5 s** (câmera começa no pote e abre a cena; pássaros, bote balançando, crianças brincando; botão "pular") e **o controle passa para a jogadora**.

- **Tocar no chão:** a produtora anda (pernas e braços articulados pelos grupos do SVG, mudando de tamanho com a profundidade).
- **Tocar no pote:** ela mexe o pote (ciclo "ofício"). **Servir:** ciclo "servir" com a cuia na mão.
- **Dia 1 / 3 / 5:** o pote muda de cor e de ritmo de bolhas; o medidor mostra os números do mockup, marcados "mockup · a conferir".
- **Tocar no bote:** ela atravessa o rio.
- **Visitante:** depois de servir o pote nos dois tempos, chega o fiscal pela estrada. O **Óculos** liga o raio-X (cena em cinza com carimbos). As três escolhas do protótipo anterior estão aqui: duas são armadilhas (a produção fica "lacrada", e dá para reconsiderar) e uma abre o caso (#01 e #02) na rede.
- **Som:** começa mudo (botão no topo); água, pássaros e bolhas são sons sintéticos simples, ainda sem gravações.
- **Fundo:** hoje é um cenário vetorial provisório. Se existir `06_jogo/cenas/01_cauim/ambiente_base.png`, ele é desenhado por cima automaticamente.
- **Testado no navegador de automação** (que roda a ~1,5 quadro por segundo, então simulei o tempo): filme, andar, servir, visitante, Óculos, armadilha, reconsiderar e caso aberto funcionam. **Não testado:** toque em celular de verdade, o som e o bote.

### Fundos com o Nano Banana (só Polo I)
`scripts/gerar_imagens.py` lista as 12 cenas com o texto de cada uma e estima o custo (≈ US$ 0,40 no modelo mais barato; preços a conferir na página oficial). Para gerar, falta a **chave da API do Gemini**, que não existe neste computador: ela deve ficar em variável de ambiente (`GEMINI_API_KEY`), nunca em arquivo desta pasta, porque a pasta está num repositório público. O script **não foi testado** contra a API.

## Afirmações do mockup a conferir

Todas **não conferidas**. Cada uma precisa de fonte oficial antes de entrar no jogo como fato. A lista não é completa.

- Trava fiscal de 0,5% ABV para fermentados, com destilado industrial de 40% ABV liberado por ter pago imposto.
- Cauim: menos de 24 h, cerca de 0% ABV e 75 kcal/100 mL; 4 a 5 dias, 4 a 7% ABV e 35 kcal/100 mL.
- Modelo de "cepa única 1883" (Carlsberg) e captura de marca privada, com o caso "Viche" (#10) na Colômbia.
- Armadilha da patrimonialização: insumos +36,7% contra preço travado +8,2%, com 87,3% de evasão juvenil (caso de Singapura, no texto do protótipo).
- Limite de 5 L herdado de leis fiscais coloniais britânicas.
- Os 27 sistemas e as 5 tensões estruturais da base de conhecimento.
- Casos citados no protótipo: Makgeolli sem dono exclusivo (#20), Terroir INAO (#24), Lager Pura 1883 (Dinamarca).

## Pendências

- **Repositório público:** esta pasta está dentro de `c:\Antigravity\Cultura Líquida`, repositório público, e não está no `.gitignore`. **Nada foi commitado.** Antes de qualquer commit, mover o jogo para fora ou ignorar a pasta.
- Chave da API do Gemini para gerar os fundos (e escolher o modelo).
- Os outros 11 cenários do Polo I no mesmo molde do #01 (cada um com seu visitante e sua armadilha).
- Ideias lançadas e não concluídas, a decidir com você: visitantes 2 e 3 (marca privada e vitrine patrimonial, já escritos no protótipo v1), a "Rede" dos 27 sistemas, gestos de preparo da bebida, vozes e línguas locais gravadas.
- Jogar o protótipo v1 inteiro e conferir no celular.
