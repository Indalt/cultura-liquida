# Fundação v0.3 — nota para a leitura de Vicente (14/12/2026; atualizada em 24/12/2026)

A v0.3 está escrita no mesmo arquivo de sempre, `00_Fundacao_Cultura_Liquida.md`. A v0.2 continua no histórico do Git (commit 116cc532) e a v0.1 também (commit e868a98). O texto está pronto para você ler. **Ele não registra aprovação sua:** as conferências abaixo são de script e de sessão, e a aprovação é sua.

## O que foi acertado em 24/12/2026, antes da sua leitura

A conferência de 24/12 achou cinco pontos em que o texto dizia uma coisa e o sistema fazia outra (`trilhas/clv02/conferencia-2026-12-24.md`, achado 41). Os cinco foram acertados. Nenhuma decisão sua mudou: o texto passou a contar o que já valia.

| Ponto | O que dizia | O que diz agora | O que confirma no sistema |
|---|---|---|---|
| 1. A Falta F-0003: até onde o repositório público já é publicação (§5, §5.4, §8) | "nada fica liberado por essa Falta", com a decisão pendente no §8 | o Git público conta como publicação; a Falta está liberada com condições (links, localizadores, citações curtas com autor e origem, fatos e metadados), e o item saiu das pendências | `falta-F-0003.json` está "liberado"; a base é a D-043 e o Insumo 2 de `trilhas/clv02/decisoes/legal.md`, que a D-065, confirmada por você em 24/12, pôs em vigor; `scripts/politica_publicacao.py` confere as condições |
| 2. O nome do autor na Fonte (§2, princípio 1; §6) | a Fonte não levava nome de pessoa | a Fonte leva o nome do autor da obra, como está impresso nela; a pessoa citada dentro da obra continua por código | o campo `referencia.autores` de `esquemas/fonte.schema.json` e o valor `fonte_no_git` do registro; D-042 |
| 3. A proteção do ramo principal (§5.1; §9) | exigia revisão | não exige *pull request* nem aprovação; envio forçado e exclusão bloqueados; volta a exigir quando outra pessoa puder gravar | a configuração do GitHub, lida em 24/12, e a mudança que você fez em 05/11 (`trilhas/2026-11-04_K-112/passo-a-passo-juncao.md`) |
| 4. O tamanho do lote de máquina (§4.2, §5.5) | 15 itens | o texto não repete mais o número: aponta o registro, onde ele muda quando a medida muda | o valor `lote_maquina` de `esquemas/valores-provisorios.json` (hoje, 16) |
| 5. Qual texto vale quando há diferença (§0) | a Fundação dizia que a exceção do brief tinha acabado, e o `AGENTS.md` dizia que ainda valia | vale a Fundação, sem exceção, nos três arquivos | a frase saiu do `AGENTS.md` e do `README.md`; tudo o que a exceção cobria já está no texto da v0.3 (`mapa-v.json`) |

Para isso não voltar, o verificador ganhou a parte `--coerencia`: ele compara o texto com o sistema nesses cinco pontos (`coerencia.json`) e reprova se um dos lados mudar sozinho. A conferência antiga só via se as palavras estavam no texto.

## O que foi conferido por script (bloco 10 do K-004; refeito em 24/12)

| Conferência | Comando | Resultado em 24/12 |
|---|---|---|
| Estrutura, decisões D-015 a D-064 pela essência, os doze fundamentos, os cinco lugares do quadro lógico, os catorze vieses, linguagem do domínio, cada item V-01 a V-39 no lugar certo, referências com o nível | `python3 scripts/checar_fundacao.py 00_Fundacao_Cultura_Liquida.md --essencias .claude/skills/escrever-secao-fundacao/referencias/essencias.json --essencias .claude/skills/escrever-secao-fundacao/referencias/essencias-d036-d064.json --falas .claude/skills/escrever-secao-fundacao/referencias/falas.json --mapa trilhas/2026-12-14_fundacao-v0.3/mapa-v.json --referencias trilhas/2026-12-14_fundacao-v0.3/referencias.json` | 0 achados, versão 0.3 |
| O texto e o sistema dizem o mesmo nos cinco pontos | `python3 scripts/checar_fundacao.py --coerencia trilhas/2026-12-14_fundacao-v0.3/coerencia.json` | 0 achados |
| Anexos A e B iguais aos da v0.2 e da v0.1 | `python3 scripts/comparar_anexos.py --commit 116cc532` e `--commit e868a98` | idênticos (694 linhas) |
| Anexo E igual ao registro de ambientes | `python3 scripts/gerar_anexo_e.py --de-ambientes --conferir 00_Fundacao_Cultura_Liquida.md` | confere: 70 ambientes, 0 problema |

O script confere que cada coisa está no texto, no lugar certo e com os termos-chave da decisão, e que os cinco pontos batem com o sistema. Ele não confere se o texto diz bem o que você quis: isso é a sua leitura.

## Onde olhar primeiro

1. **§2.1, §2.2 e §2.3:** os doze fundamentos, o quadro lógico da voz própria e a página fixa dos vieses (D-061, D-062). É texto novo, e é a parte que mais pede a sua leitura.
2. **§8:** agora só o que trava, cada item com o padrão que vale enquanto não se decide, e um bloco "só para publicar".
3. **§10:** as perguntas viraram insumos com "aonde quer chegar" e os números do piloto; as respondidas (6, 9, 10 e 15) saíram da lista e estão listadas no fim da seção.
4. **§11:** um teto por frente (D-023, D-036, D-040, D-050); o teto de 300 mil tokens por semana e o de 600 mil por janela ficaram como histórico.
5. **Anexo C, C.4:** as referências da lógica. Só os dados bibliográficos foram conferidos, e o conteúdo de nenhuma foi lido. Cinco chegaram ao nível oficial; as outras cinco não servem de apoio a nada no texto e só aparecem no anexo (`referencias.json`).

## O que ficou de fora desta escrita

- A verificação por um harness diferente (a Antigravity), que a pauta do bloco 9 prevê, não foi feita nesta sessão.
- Os termos-chave das D-036 a D-064 estão num arquivo à parte (`essencias-d036-d064.json`). Juntá-los ao `essencias.json` muda um arquivo que três casos travados citam, e isso pede a sua confirmação na trava (D-059).
- Do Anexo C: os fatos do lote C3 e a reconferência do mapa de hospedagem não entraram, porque o texto não os usa; a BNCC do infantil e do fundamental segue não lida.
