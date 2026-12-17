# Fontes novas nas buscas de rotina (17/12/2026)

Entraram na agenda das rotinas, desligadas até o acesso ser medido: AM-0005 (Biblioteca Digital Curt Nimuendajú), AM-0011, AM-0012 e AM-0013 (hemerotecas estaduais) e AM-0070 (grupo de discussão nimuendaju, registrado em 17/12/2026 a pedido de Vicente, fora do catálogo de 15/10). AM-0001 (Hemeroteca Digital Brasileira) segue como via assistida: o portal responde 403 a robôs e essa proteção não se contorna.

O leitor de feed (`scripts/adaptador_feed.py`, RSS e Atom) foi feito para AM-0005 e AM-0070. Seus testes usam páginas sintéticas em endereços `.example`, porque os endereços reais ainda não abriram neste ambiente; nenhuma resposta real foi gravada.

## O que cada fonte entrega para os critérios do projeto (conferido em 17/12/2026, sem acesso às fontes)

A regra que decide o que vira Entrada lê o título e o resumo do item (pretriagem-0.2: forma do Termo, descritor do processo ou palavra da família do insumo). Daqui nenhuma das fontes abriu; o que segue vem do catálogo de 15/10 (Anexo E) e do que se sabe das plataformas, e só a ficha de acesso confirma.

- **Biblioteca Digital Curt Nimuendajú (AM-0005):** o catálogo diz uso em escavação e monitoramento, CC BY 3.0, busca interna com problemas, páginas de "últimos acréscimos" e tags. Um feed, se houver, cobre só o que entra de novo (monitoramento); o acervo que já está lá (escavação) pede ler as listas por tag ou de todas as obras, outro leitor. Os títulos dessas obras raramente nomeiam o caju: o que interessa costuma estar dentro do PDF (vocabulários, relatos). Com a regra atual, o que só aparece no texto da obra fica de fora; ler o texto exige baixar cada documento, e o site diz que os documentos são para pesquisa e ensino.
- **Grupo nimuendaju (AM-0070):** a leitura é no próprio site, no arquivo público do grupo, e informa sem possuir (pedido de Vicente, 17/12/2026): de cada conversa ficam só o título, a data, o link permanente e a obra citada; o texto das mensagens, os anexos e quem escreveu ficam no grupo. Não há via pelas mensagens recebidas por e-mail. A versão atual do Google Groups, até onde se sabe, não publica feed e monta a página com script; se for assim, o leitor é o das páginas públicas do arquivo, feito depois de medir o formato delas, com a opção de não guardar o texto da mensagem.
- **Hemerotecas estaduais (AM-0011, AM-0012, AM-0013):** o catálogo diz uso em escavação. O item é a página de jornal; o título é o nome do jornal, que não traz o caju. Para a regra decidir, o leitor dessas buscas precisa pôr no resumo o trecho do texto da página em volta da palavra (o que a busca no conteúdo devolve); sem esse trecho, tudo ficaria só como pegada.
- **Hemeroteca Digital Brasileira (AM-0001):** segue via assistida (403 com desafio anti-robô; nunca se contorna).
- **As buscas nas fontes pedem a palavra exata** (`ambientes/traducao-consultas.json`, regra termo-0.2): onde a fonte busca por nós, "cajueiro" não volta para uma busca por "caju". A família do insumo só chega pela colheita, que lê tudo e filtra aqui. Pedir a família na busca de cada fonte exige testar de novo a sintaxe de cada uma, com acesso.

## O que falta para ligar

1. Feito em 17/12/2026: Vicente confirmou os três casos travados que mudaram (Anexo E de 69 para 70; dois do leitor de feed com a família do insumo), gravados em `testes/confirmacoes-testes.jsonl`.
2. Abrir na rede os endereços www.etnolinguistica.org, groups.google.com e os das hemerotecas estaduais.
3. Para cada fonte: ler robots.txt e os termos, conferir se há feed, escrever a ficha de acesso, preencher `base` em `ambientes/adaptadores.json` e gravar uma resposta real com `scripts/recorte.py --gravar-fixtures`.
4. Ligar a linha em `ambientes/rotinas.json` com teto e cadência tirados da ficha e refazer `scripts/calibrar_cadencia.py --gravar`.
5. Nas hemerotecas estaduais, escolher pelo protocolo medido o leitor (um por protocolo) ou a via assistida.
6. Levar o ramo de trabalho ao main com a palavra de Vicente.
