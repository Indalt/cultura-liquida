# Aviso de privacidade do Cultura Líquida

Versão: privacidade-0.1 (14/12/2026; CLV02, frente legal; K-008 e K-010). Este aviso diz como o projeto trata dado pessoal, como pede a Lei 13.709/2018 (LGPD), art. 9º, I a VII. Ele vale para o repositório público, para o site (K-118) e para quem contribuir na fase 2 (K-008). A conferência das normas está em `clv02/legal/conferencia-normas-legal.json`.

## Finalidade do tratamento

Documentar bebidas e práticas culturais (as CLB) a partir de fontes publicadas e, na fase 2, de contribuições, sem fins comerciais. O projeto só usa dado pessoal quando a documentação precisa dele. Nesse caso guarda o papel de quem fala (por exemplo, "produtora" ou "pesquisador") e não guarda o nome.

- Fase 1 (hoje): o projeto lê documentos de acesso público, como os dossiês e pareceres do Iphan, cuja finalidade legal é a ampla divulgação (Decreto 3.551/2000, art. 6º, II). Usa essas falas com a mesma finalidade de documentação e divulgação (LGPD, art. 7º, § 3º).
- Fase 2 (contribuições): o projeto trata o que a pessoa enviar, só com o consentimento dela, para as finalidades escritas no termo. Não há finalidade genérica (art. 8º, § 4º).

## Forma e duração do tratamento

- No repositório público (Git) e no site: nenhum nome, telefone, e-mail, CPF, endereço nem perfil. Quem fala aparece pelo papel. No Git, a ligação entre falas da mesma pessoa usa um código opaco (P-nnnn), e o site não mostra esse código (`esquemas/politica-publicacao.json`, campo `campos_proibidos`).
- Fora do Git: a tabela que liga o código ao nome e os termos de contribuição ficam numa pasta local, com o responsável pelo projeto.
- Dado sensível (art. 5º, II) não se publica. Na fase 2, só entra com consentimento específico e destacado (art. 11, I).
- Dado de criança ou adolescente não se recebe nem se publica.
- Duração: o dado fica enquanto servir à finalidade, ou até um pedido de retirada ou a revogação do consentimento. O registro retirado fica só com o código, a origem e a marca de retirado, sem o conteúdo (Fundação, l. 585).

## Controlador

O controlador é o responsável pelo projeto, uma pessoa natural (Vicente), que trata o dado sem fins econômicos. O projeto não tem encarregado nomeado. A Res. CD/ANPD 2/2022 (art. 11, § 1º) pede, nesse caso, um canal de comunicação com o titular, e o canal é o contato abaixo.

## Contato do controlador

vicente@dacaatinga.com.br. Por esse e-mail você pede retirada ou correção e exerce qualquer direito da LGPD.

## Uso compartilhado de dados

O projeto não vende, não cede e não compartilha dado pessoal. O repositório público e o site são de acesso aberto, mas não levam dado pessoal (veja "Forma e duração"). Os serviços que hospedam o repositório e o site recebem só o que é público.

## Responsabilidades dos agentes que farão o tratamento

O controlador responde pelo tratamento. Os programas do projeto (scripts e rotinas, inclusive as que usam modelo de IA) trabalham dentro das regras do repositório. O script `scripts/politica_publicacao.py` barra a publicação de registro com campo de dado pessoal, dado sensível, criança ou adolescente, restrição comunitária, pedido de retirada ou Falta jurídica não liberada. O script `scripts/procurar_dado_pessoal.py` procura dado pessoal antes de cada gravação no Git.

## Direitos do titular

Você tem os direitos do art. 18 da LGPD. Pode pedir, a qualquer momento:

- confirmação de que o projeto trata dado seu e acesso a ele (art. 18, I e II);
- correção de dado incompleto, inexato ou desatualizado (III);
- anonimização, bloqueio ou eliminação de dado desnecessário ou excessivo (IV);
- eliminação do dado tratado com o seu consentimento (VI);
- informação sobre a possibilidade de não consentir e sobre o que isso implica (VIII);
- revogação do consentimento (IX; art. 8º, § 5º).

O pedido vai para o contato acima. A retirada se faz pelo campo `retirado` do registro, que tira o conteúdo e deixa só o código e a origem.
