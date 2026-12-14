# Decisões da frente legal (CLV02, 14/12/2026)

Questões legais ainda não tratadas: K-010 (o que o site pode publicar, sob qual licença e com qual aviso), K-201 (F-0003), K-203 (F-0024), K-204 (F-0025), K-205 (F-0032), K-206 (F-0033), K-208 (F-0034) e a parte de LGPD e consentimento do K-008. Cada precedente é copiado literalmente do arquivo citado. Cada fonte legal foi lida na página oficial em 14/12/2026 (`clv02/legal/conferencia-normas-legal.json`, com os fragmentos lidos). O `python3 scripts/politica_publicacao.py decisoes clv02/decisoes/legal.md` confere os dois. Os atos que só Vicente pode dar estão em `clv02/legal/atos-vicente.md`.

### Insumo 1 — K-010: o que o site publica, sob qual licença e com qual aviso
- Pendência ou divergência encontrada: o K-010 junta as decisões para publicar (caminho na Lei 13.123, licença do acervo, enquadramento na Res. CNS 510, lugar e visibilidade do repositório), e o K-118 (site) espera por ele (`trilhas/planejamento/quadro.md`, K-010 e K-118).
- Decisão aplicada: a política de publicação `publicacao-0.1` (`esquemas/politica-publicacao.json`) é o contrato com a frente produto e tem seis chaves.
  - (a) Status publicável: só `publicada`. A ficha montada não sai sozinha; marcá-la como publicada é a decisão de Vicente.
  - (b) Campos proibidos: nenhum campo de dado pessoal nem de contexto de fala (`pessoa`, `antes`, `depois` etc.) sai no site. O site os omite.
  - (c) Licença CC-BY-4.0 para os textos, as fichas e os dados do projeto. Os trechos de terceiros seguem a regra da fonte, e a restrição comunitária vale acima de todas. O projeto não cobra nem vende, e "não comercial" é vago. A licença é valor provisório (`licenca_acervo`) até Vicente confirmar.
  - (d) Aviso legal curto: o que o site não é (rótulo, norma, selo de IG, orientação jurídica ou sanitária, autorização de produção) e o canal de retirada e de direitos.
  - (e) Fontes legais, cada uma com conferência.
  - Enquadramento: documentação cultural feita com informação de acesso público ou de domínio público, fora do sistema CEP/CONEP enquanto não houver entrevista (P48).
  - Indicação geográfica "Piauí" da cajuína (IP no INPI): o site pode citá-la como fato, com a fonte, e nunca a usa como selo ou rótulo, porque o uso é dos produtores do lugar.
  - O registro de bebida é para quem produz ou vende, e o projeto não faz nenhum dos dois. O CDC não se aplica enquanto não houver remuneração.
  - Grupos (tiers) e o modo de expor a ferramenta não são questão legal e ficam com o produto (K-118).
  - O `scripts/politica_publicacao.py` (`conferir`, `registro`, `clb`) impõe tudo isso.
- Precedente documental: `00_Fundacao_Cultura_Liquida.md` — "o site só publica fichas aprovadas"; `esquemas/valores-provisorios.json` — "'publicada' existe e não se usa no piloto: fica com Vicente, na decisão de publicar (K-010)."; `00_Fundacao_Cultura_Liquida.md` — "trechos de terceiros, que mantêm a regra da própria fonte; e a restrição comunitária, que vale acima de todas"; `00_Fundacao_Cultura_Liquida.md` — "Tiers são grupos de interesse, não monetização"; `00_Fundacao_Cultura_Liquida.md` — "se o projeto se apresenta como pesquisa ou como documentação cultural independente decide se a Res. CNS 510/2016 o alcança"
- Fonte legal: Lei 9.610/1998, arts. 29 e 46, III, https://www.planalto.gov.br/ccivil_03/leis/l9610.htm; CC BY 4.0, resumo da licença, https://creativecommons.org/licenses/by/4.0/; Res. CNS 510/2016, art. 1º, parágrafo único, II e III, https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2016/resolucao-no-510.pdf; Lei 9.279/1996, arts. 176, 177 e 182, e Lei 8.918/1994, art. 1º (URLs na conferência); INPI, ficha técnica da IG "Piauí", https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/Piau.pdf; Lei 8.078/1990, arts. 2º e 3º, § 2º, https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm
- Artefatos afetados: `esquemas/politica-publicacao.json`; `scripts/politica_publicacao.py`; `esquemas/valores-provisorios.json` (`licenca_acervo`); `clv02/legal/conferencia-normas-legal.json`; `testes/clv02-legal/`.

### Insumo 2 — K-201 (F-0003): até onde o Git público já é publicação
- Pendência ou divergência encontrada: falta definir até onde o que está no Git público equivale a publicação e que parte de obra de terceiros está coberta por citação (`trilhas/2026-10-17_verificacao/falta-F-0003.json`).
- Decisão aplicada: o Git público é publicação. Vale para ele e para o site o padrão da F-0003 que Vicente aceitou na D-043 (3): links, localizadores, citações curtas com autor e origem, fatos e metadados. O conhecimento tradicional em detalhe fica na pasta local, e dado pessoal nunca entra, salvo o nome do autor citado. O código passa a impor o padrão:
  - Trecho com mais de 500 caracteres (valor `citacao_curta`; o maior hoje tem 465) não sai e reprova em `acervo`.
  - Trecho de Fonte sem o nome do autor, ou marcado por Falta não liberada, não sai (`registro`).
  - Conjunto de citações de uma mesma obra (insumo 85): cada Trecho só aparece ligado à sua Proposição. O site não monta lista de textos por obra, para que a soma não substitua a obra.
  - A F-0003 passa a `liberado`, com esta decisão como comprovante.
- Precedente documental: `trilhas/decisoes/D-043.json` — "Padrão da F-0003, aceito: vão ao Git público links, localizadores, citações curtas com autor e origem, fatos e metadados"; `00_Fundacao_Cultura_Liquida.md` — "o que entra no Git é publicação aberta, e o legado e os dados pessoais de terceiros ficam fora"; `trilhas/insumos-planejamento.md` — "uma regra para o conjunto de citações de uma mesma obra, antes de publicar"
- Fonte legal: Lei 9.610/1998, art. 46, caput, III e VIII, e art. 7º, II, https://www.planalto.gov.br/ccivil_03/leis/l9610.htm
- Artefatos afetados: `trilhas/2026-10-17_verificacao/falta-F-0003.json` (caminho liberado); `esquemas/valores-provisorios.json` (`citacao_curta`); `scripts/politica_publicacao.py` (`registro`, `acervo`).

### Insumo 3 — K-203 (F-0024): outras bebidas de caju e a Lei 13.123
- Pendência ou divergência encontrada: o que a F-0024 marca além da cajuína (o caoi ou caoim, o vinho de caju; CL-0002 e CL-0004) espera a decisão de publicar (`acervo/faltas/F-0024.json`; `trilhas/planejamento/quadro.md`, K-203).
- Decisão aplicada: a Falta fica.
  - O site retém por código cada registro que ela marca (`scripts/politica_publicacao.py`, que lê `onde_aparece` das Faltas não liberadas), e as candidatas não se publicam.
  - Divulgar esse resto pede, antes, o cadastro no SisGen e, se a origem for identificável, o consentimento prévio. Se não for identificável, a origem tem de ser indicada na divulgação.
  - São atos de Vicente, descritos em `clv02/legal/atos-vicente.md` (ato 4).
- Precedente documental: `trilhas/decisoes/D-047.json` — "Na F-0024, o que é da cajuína (CL-0001) se libera, com esta decisão como comprovante."; `00_Fundacao_Cultura_Liquida.md` — "e vem antes da divulgação de resultados (art. 12, §2º; oficial)"
- Fonte legal: Lei 13.123/2015, art. 2º, II e III; art. 9º, caput e § 2º; art. 10, II; art. 12, caput, I e § 2º, https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/L13123.htm
- Artefatos afetados: `acervo/faltas/F-0024.json` (nota); `clv02/legal/atos-vicente.md`; `scripts/politica_publicacao.py`.

### Insumo 4 — K-204 (F-0025): o nome do autor na Fonte
- Pendência ou divergência encontrada: o nome do autor das Fontes não consta no registro, e a regra não diz se a instituição vale como autor (`acervo/faltas/F-0025.json`). O valor `fonte_no_git` mandava a referência sem nome de pessoa, com calibração no K-010.
- Decisão aplicada:
  - A Fonte ganha o campo opcional `referencia.autores`, com o nome do autor como está impresso na obra (`esquemas/fonte.schema.json`).
  - A instituição só vale como autor na obra de autoria institucional.
  - O valor `fonte_no_git` foi recalibrado (calibração K-010).
  - Trecho de Fonte sem autor não sai no site, e o `autoria` lista as Fontes que faltam (34 hoje).
  - Preencher o nome depende da leitura da página de cada obra, que fica para a rotina, sem gasto agora. Por isso a F-0025 passa a `em andamento`.
  - Licença ausente (insumo 64): a Falta de licença é por obra e só vale para uso além da citação curta.
- Precedente documental: `trilhas/decisoes/D-042.json` — "o nome do autor citado não é dado pessoal a barrar"; `acervo/faltas/F-0025.json` — "A regra de Vicente (D-042) deixa sem Falta o trecho curto com autor e origem"; `esquemas/valores-provisorios.json` — "K-010 (decisões para publicar)"
- Fonte legal: Lei 9.610/1998, art. 46, III, e art. 24, II, https://www.planalto.gov.br/ccivil_03/leis/l9610.htm
- Artefatos afetados: `esquemas/fonte.schema.json`; `esquemas/valores-provisorios.json` (`fonte_no_git`); `acervo/faltas/F-0025.json` (caminho em andamento); `scripts/politica_publicacao.py` (`autoria`).

### Insumo 5 — K-205 (F-0032): falas de pessoas citadas no registro do Iphan
- Pendência ou divergência encontrada: as falas de detentores, guardadas por papel e código, ainda deixam a pessoa reencontrável no documento de origem pela soma de lugar, papel e dado biográfico (`acervo/faltas/F-0032.json`).
- Decisão aplicada: liberada com condições, impostas por código.
  - A fala vem de documento público do Iphan, feito para ampla divulgação, e o projeto a usa com a mesma finalidade de documentação.
  - No site, a pessoa aparece só pelo papel. O código P-nnnn e os campos `antes` e `depois` (onde estavam idade e ano) são campos proibidos e o site os omite. Não há página nem agregação por pessoa.
  - Dado sensível e dado de criança ou adolescente não saem.
  - O canal de retirada e de direitos fica no aviso legal e no aviso de privacidade. O projeto é de pequeno porte, dispensado de encarregado, e por isso mantém o canal.
  - A F-0032 passa a `liberado`, com esta decisão como comprovante.
- Precedente documental: `acervo/faltas/F-0032.json` — "o que permite reencontrar a pessoa no documento de origem"; `trilhas/decisoes/D-042.json` — "o dado de acesso público segue a LGPD, art. 7º, §3º"; `00_Fundacao_Cultura_Liquida.md` — "com dispensa do encarregado se houver canal de contato (art. 11)"
- Fonte legal: LGPD, art. 5º, I e II; art. 6º, III; art. 7º, § 3º; art. 11, caput e I; art. 18, https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm; Res. CD/ANPD 2/2022, art. 11, § 1º (URL na conferência); Decreto 3.551/2000, art. 6º, II (URL na conferência)
- Artefatos afetados: `acervo/faltas/F-0032.json` (caminho liberado); `esquemas/politica-publicacao.json` (`campos_proibidos`); `clv02/legal/aviso-de-privacidade.md`; `scripts/politica_publicacao.py`.

### Insumo 6 — K-206 (F-0033): o uso ritual atribuído ao povo Tremembé
- Pendência ou divergência encontrada: o uso e o preparo ritual que a fonte atribui ao povo Tremembé, que ela nomeia, são conhecimento tradicional de origem identificável (`acervo/faltas/F-0033.json`).
- Decisão aplicada: a Falta fica, mantida com o porquê.
  - O detalhe segue na pasta local. O site retém TR-0504, TR-0505 e PR-0412, e a CLB não é a do piloto.
  - Publicar o detalhe pede o consentimento prévio informado do povo, que pode ser negado, e o cadastro no SisGen antes da divulgação. Se houver restrição de costume, ela vale acima de tudo.
  - Os atos são de Vicente (`clv02/legal/atos-vicente.md`, ato 5).
- Precedente documental: `trilhas/decisoes/D-042.json` — "de origem identificável, o detalhe não se aprofunda nem sai da pasta local"; `trilhas/decisoes/D-043.json` — "o que estiver marcado como conhecimento tradicional em detalhe espera numa pasta local, fora da pasta versionada, até o K-010"
- Fonte legal: Lei 13.123/2015, art. 2º, II; art. 9º, caput e § 1º; art. 12, § 2º, https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/L13123.htm; Decreto 5.753/2006 (Convenção de 2003), art. 13, d, ii (URL na conferência)
- Artefatos afetados: `acervo/faltas/F-0033.json` (nota); `clv02/legal/atos-vicente.md`.

### Insumo 7 — K-208 (F-0034): os termos do Internet Archive
- Pendência ou divergência encontrada: os Terms of Use do Internet Archive não foram lidos, e a F-0034 apontava para um guia a preparar (`acervo/faltas/F-0034.json`).
- Decisão aplicada:
  - A página dos termos foi aberta de novo em 14/12/2026 e continua só com JavaScript. O robô não a lê e não a contorna.
  - O guia `G-termos-internet-archive` foi feito e a F-0034 passou a apontar para ele.
  - A leitura no navegador e a decisão ficam com Vicente (`clv02/legal/atos-vicente.md`, ato 6). Até lá a Falta barra agora, como antes.
- Precedente documental: `acervo/faltas/F-0034.json` — "a saída é Vicente ler os termos no navegador"
- Fonte legal: Internet Archive, Terms of Use, https://archive.org/about/terms.php (não lido: só JavaScript)
- Artefatos afetados: `trilhas/2026-12-14_CLV02-legal/guias/G-termos-internet-archive.json`; `acervo/faltas/F-0034.json` (guia e nota).

### Insumo 8 — K-008: LGPD e consentimento de quem contribui (fase 2)
- Pendência ou divergência encontrada: a porta de contribuição da fase 2 pede LGPD e consentimento e ainda não tinha regra (`trilhas/planejamento/quadro.md`, K-008).
- Decisão aplicada: o registro de consentimento de quem contribui tem campos fixos, e o `scripts/politica_publicacao.py contribuicao` o confere.
  - Forma: por escrito, com cláusula destacada.
  - Finalidades: determinadas, nunca genéricas.
  - Revogável a qualquer momento.
  - Atribuição: por nome, pseudônimo, anônima ou coletiva.
  - Licença: com identificador SPDX. É autorização de uso, não cessão de direitos.
  - Dado sensível: só com consentimento destacado.
  - Criança ou adolescente: nunca.
  - Conhecimento tradicional de origem identificável: só com o consentimento da comunidade, porque quem contribui não consente por ela.
  - O Git guarda só o código do titular. O termo fica na pasta local.
  - O aviso de privacidade (`clv02/legal/aviso-de-privacidade.md`) traz os sete itens que a lei pede, e o `privacidade` o confere.
  - Entrevista (P48) fica fora até nova decisão.
- Precedente documental: `trilhas/planejamento/quadro.md` — "LGPD e consentimento, dados pessoais dos canais, P48 para entrevistas"; `00_Fundacao_Cultura_Liquida.md` — "licença de quem contribui, em texto curto e simples"; `00_Fundacao_Cultura_Liquida.md` — "dado sensível (saúde, religião, origem étnica, comunidade tradicional) vira Falta até haver base legal"
- Fonte legal: LGPD, art. 8º, caput, §§ 1º, 4º e 5º; art. 9º, I a VII; art. 11, I; art. 18, https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm; Lei 9.610/1998, arts. 4º, 29, 49 e 50, https://www.planalto.gov.br/ccivil_03/leis/l9610.htm; Lei 13.123/2015, art. 9º, § 1º, https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/L13123.htm
- Artefatos afetados: `scripts/politica_publicacao.py` (`contribuicao`, `privacidade`); `clv02/legal/aviso-de-privacidade.md`; `testes/clv02-legal/contribuicoes/`.
