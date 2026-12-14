# A D-058 em linguagem simples

**Escrito em 14/12/2026**, fora do repositório (pasta CLV02), porque o RETOMAR registra que Vicente "pediu a D-058 em linguagem simples antes do Prompt 1" do `sprint-2.md`. Este texto só explica; não escolhe nada e não muda a decisão. A escolha do [ABERTO] continua sendo o O1 do Sprint 2, com o contraponto da Antigravity antes de ir a Vicente (seção 1 do `sprint-2.md`).

## O que a D-058 diz

Em 20/11, Vicente decidiu três coisas, nesta ordem:

1. **Limpar a lista.** A lista do que foi anotado para consertar na ferramenta (o backlog, que antes se chamava "insumos") tinha uns 85 itens abertos. Primeiro tira-se o que é repetido e o que não atrapalha a ferramenta a cumprir o que promete. Nada se apaga: cada saída fica com o motivo. **Isso já foi feito** em 20/11 (sobraram os 30, mais o 91 e o 131).
2. **Montar a fila.** Com a lista limpa, cada item que sobrou recebe um destino: vai para qual sprint ou módulo, ou se impede algo agora.
3. **Só depois, soltar a IA em escala.** A leitura das Entradas pela rotina do Claude (o avaliador propõe, o auditor relê, o portão decide) só começa depois da fila. A coleta diária sem IA continua como está.

## O que ficou em aberto

A D-058 não diz qual das duas coisas precisa acontecer antes de soltar a IA:

- **Fila montada:** basta cada item ter seu destino escrito. A IA começa a ler logo em seguida, e os itens são consertados depois, cada um no seu sprint.
- **Fila resolvida:** os itens que a fila apontar como necessários precisam estar consertados antes. A IA começa mais tarde, mas sobre uma ferramenta com menos problemas conhecidos.

O que cada leitura muda no Sprint 2: com "montada", o O2 é só escrever o destino de cada item e o O3 vem em seguida; com "resolvida", os itens que o O1 apontar entram no O2 como trabalho, cada um com seu "pronto quando", e o O3 espera por eles.

## Um fato medido que vale para as duas leituras

Medido em 14/12 no `main` (relatório do dia, sem IA):

- há **3.173 Entradas em bruto**, 28 extraídas e 6 em quarentena;
- em 29/11 eram **2.544** em bruto; de 30/11 a 09/12 entraram mais **629** em bruto, 269 delas só na semana de 03 a 09/12;
- o último registro do avaliador e do auditor é de **14/11**.

Pelo item 132 do backlog, um lote de 15 Entradas custou de 270 a 350 mil tokens aos dois agentes, e a rotina ficou configurada com **1 lote por rodada, às quintas**. Nesse ritmo a IA lê perto de 15 Entradas por semana enquanto a coleta traz algumas centenas. Ler as 3.173 de hoje pediria uns 212 lotes, de 57 a 74 milhões de tokens.

Por isso, seja "montada" ou "resolvida", soltar a IA do jeito que ela está configurada não esvazia a fila de Entradas em bruto. O item 141 do backlog já registra que Vicente "deseja a ferramenta quase independente de IA" e que essa fala ainda não teve a essência confirmada. Vale ter isso à mão quando o O1 for decidido.
