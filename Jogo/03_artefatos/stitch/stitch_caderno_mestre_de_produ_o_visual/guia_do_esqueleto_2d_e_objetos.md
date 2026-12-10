# Guia do Esqueleto 2D e Objetos por Ambiente

## 1. Papel dos Ativos SVG (Mockups de Esqueleto)

Os ativos vetoriais entregues no canvas funcionam como **esqueletos estruturais 2D** (mockups de articulação), e não como a arte final ilustrada:

- **Personagens e Crianças**: definem os grupos articuláveis (`sombra`, `pernas`, `tronco`, `cabeca`, `bracos`) e o ponto de encaixe da mão (`mao-livre-ancora`) para que o ilustrador aplique a arte final alinhada à perspectiva da cena.
- **Bote, Pássaros e Vento**: definem as caixas de colisão, trajetória de voo, linha d'água e ponto de embarque/desembarque.

## 2. Da Animação Inicial ao 2D Jogável

Cada cena começa com uma **abertura animada** (vento nas folhas, pássaros cruzando, bote balançando, crianças brincando) e passa diretamente para o **modo 2D jogável**, onde a pessoa controla ou toca nos pontos ativos alinhados ao piso real do cenário:

- **Zona caminhável**: faixa de chão limpo onde o personagem se desloca atrás das camadas frontais.
- **Âncora de margem/barco**: ponto exato onde o bote atraca para embarque e desembarque.

## 3. Objetos Autênticos por Ambiente (#01 a #05)

Cada objeto interativo deve refletir fielmente o que pertence àquele território:

- **#01 Cauim**: igaçaba/pote cerâmico bojudinho, cuias de porongo, raiz de mandioca e fogueira.
- **#02 Cachaça**: moenda de cana, dornas de madeira e alambique de cobre com serpentina.
- **#03 Cajuína**: fogão a lenha de barro, tacho de banho-maria, pano de filtragem e garrafas de vidro mudando do amarelo-pálido ao âmbar.
- **#04 Chimarrão e Tereré**: chaleira fumegante, cuia com bomba, guampa gelada e ramos de erva-mate.
- **#05 Aluá**: pote de barro fechado, cascas de abacaxi, rapadura, gengibre e copos de partilha.
