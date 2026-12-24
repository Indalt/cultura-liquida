# Atos que ficam com Vicente (CLV02, frente legal, 14/12/2026)

Estes passos só Vicente pode dar. Ninguém os dá em nome dele: são cadastros, consentimentos, leituras e decisões que a regra deixa com ele (D-020, D-021; Fundação §8). Cada ato diz o que destrava e onde está o guia. As normas citadas foram lidas na fonte oficial em 14/12/2026 (`legal/conferencia-normas-legal.json`).

## 1. Confirmar a licença do acervo e o enquadramento (K-010)

- **O que é:** confirmar a licença CC BY 4.0 para os textos, as fichas e os dados do próprio projeto. Os trechos de terceiros seguem a regra da própria fonte, e a restrição comunitária vale acima de todas. Confirmar também que o projeto se apresenta como documentação cultural, feita só com informação de acesso público ou de domínio público. Nesse caso o projeto fica fora do registro e da avaliação pelo sistema CEP/CONEP: o art. 1º, parágrafo único, II e III, da Res. CNS 510/2016 trata da pesquisa com informação de acesso público ou de domínio público. Os incisos foram lidos na fonte oficial. A frase que os exclui do sistema só veio resumida pela ferramenta, por isso Vicente a confere ao confirmar.
- **Onde:** se confirmar, nada muda. Se trocar a licença, a troca vai no valor `licenca_acervo` (`esquemas/valores-provisorios.json`) e no campo `licenca` de `esquemas/politica-publicacao.json`. O `scripts/politica_publicacao.py conferir` exige identificador SPDX.
- **Muda o quadro:** se o projeto fizer entrevistas (P48), passa a colher dado de pessoa, e o enquadramento tem de ser revisto antes.

## 2. Marcar a ficha como publicada (K-010, K-118)

- **O que é:** o site só publica a CLB em estado `publicada` (eixo 5). Esse estado é a decisão de publicar, e quem a toma é Vicente.
- **Onde:** nos dois lugares, com o mesmo valor: o campo `estado` da CLB (por exemplo, `acervo/clb/CL-0001.json`) e o título da ficha (`acervo/fichas/CL-0001.md`). Se um só mudar, a ficha não sai e o gerador diz por quê.
- **Antes:** rodar `python3 scripts/politica_publicacao.py clb CL-0001 --listar` para ver quantos registros o site vai omitir e por quê. Hoje a maior parte das omissões vem de Fontes sem o nome do autor (ato 3).

## 3. Preencher o nome do autor de cada Fonte (F-0025, K-204)

- **O que é:** a citação só vale com o nome do autor e a origem (Lei 9.610, art. 46, III). O campo `referencia.autores` da Fonte guarda o nome como está impresso na obra. Na obra de autoria institucional, como o dossiê e os pareceres do Iphan, guarda a instituição.
- **Onde:** o `python3 scripts/politica_publicacao.py autoria` lista as 34 Fontes sem autor. O nome se tira da página da obra, na leitura de fonte da rotina (sem gasto agora).
- **Fecha:** quando a lista ficar vazia, a F-0025 passa a `liberado`.

## 4. Cadastro no SisGen antes de divulgar outra bebida de caju (F-0024, K-203)

- **O que é:** se o trabalho sobre o caoi ou caoim e o vinho de caju (CL-0002 e CL-0004, candidatas) for divulgado, o cadastro vem antes da divulgação de resultados (Lei 13.123, art. 12, caput, I, e § 2º). Se a origem for identificável, é preciso também o consentimento prévio informado (art. 9º). Se a origem não for identificável, o consentimento não é exigido (art. 9º, § 2º), mas a origem tem de ser indicada na divulgação (art. 10, II).
- **Guia:** `trilhas/2026-10-29_K-109/guias/G-sisgen-lei-13123.json` (rascunho; passos 1 a 6). Primeiro passo: registrar, numa linha, se há acesso ou só citação e se a origem é identificável.
- **Enquanto isso:** o site retém cada registro que a F-0024 marca, e as candidatas não se publicam (D-061).

## 5. Consentimento do povo Tremembé, se um dia se quiser publicar o detalhe (F-0033, K-206)

- **O que é:** o detalhe do uso ritual que a fonte atribui ao povo Tremembé é conhecimento tradicional de origem identificável (Lei 13.123, art. 2º, II e III). Para ir além do link e do localizador, é preciso o consentimento prévio informado do povo (art. 9º). A lei aceita como prova, por exemplo, o termo assinado, o registro audiovisual, o parecer do órgão oficial ou o protocolo comunitário (art. 9º, § 1º). O consentimento pode ser negado. É preciso também o cadastro no SisGen antes da divulgação (art. 12, § 2º).
- **Limite:** se houver costume que restrinja o acesso a esse aspecto, ele vale acima de tudo (Convenção de 2003, art. 13, d, ii), e o detalhe não sai.
- **Enquanto isso:** o detalhe fica na pasta local, e o site retém TR-0504, TR-0505 e PR-0412.

## 6. Ler os termos do Internet Archive (F-0034, K-208)

- **O que é:** ler, no navegador, os Terms of Use do Internet Archive sobre acesso automatizado. A página só abre com JavaScript, e o robô não a lê.
- **Guia:** `trilhas/2026-12-14_CLV02-legal/guias/G-termos-internet-archive.json` (passos 1 a 4).
- **Fecha:** a F-0034 passa a `liberado` se os termos não proibirem o acesso identificado e no ritmo da página de robôs, ou fica mantida com o porquê se proibirem.
