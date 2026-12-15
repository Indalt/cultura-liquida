# Fundação v0.3 — nota para a leitura de Vicente (14/12/2026)

A v0.3 está escrita no mesmo arquivo de sempre, `00_Fundacao_Cultura_Liquida.md`. A v0.2 continua no histórico do Git (commit 116cc532) e a v0.1 também (commit e868a98). O texto está pronto para você ler. **Ele não registra aprovação sua:** a conferência abaixo foi feita só por script, e a aprovação é sua.

## O que foi conferido por script (bloco 10 do K-004)

| Conferência | Comando | Resultado em 14/12 |
|---|---|---|
| Estrutura, decisões D-015 a D-064 pela essência, os doze fundamentos, os cinco lugares do quadro lógico, os catorze vieses, linguagem do domínio, cada item V-01 a V-39 no lugar certo, referências com o nível | `python3 scripts/checar_fundacao.py 00_Fundacao_Cultura_Liquida.md --essencias .claude/skills/escrever-secao-fundacao/referencias/essencias.json --essencias .claude/skills/escrever-secao-fundacao/referencias/essencias-d036-d064.json --falas .claude/skills/escrever-secao-fundacao/referencias/falas.json --mapa trilhas/2026-12-14_fundacao-v0.3/mapa-v.json --referencias trilhas/2026-12-14_fundacao-v0.3/referencias.json` | 0 achados, versão 0.3 |
| Anexos A e B iguais aos da v0.2 e da v0.1 | `python3 scripts/comparar_anexos.py --commit 116cc532` e `--commit e868a98` | idênticos (694 linhas) |
| Anexo E igual ao registro de ambientes | `python3 scripts/gerar_anexo_e.py --de-ambientes --conferir 00_Fundacao_Cultura_Liquida.md` | confere: 69 ambientes, 0 problema |
| Contagem do Anexo E | `python3 scripts/semear_ambientes.py --conferir` | 69 ambientes; Anexo E: 69 |

O script confere que cada coisa está no texto, no lugar certo e com os termos-chave da decisão. Ele não confere se o texto diz bem o que você quis: isso é a sua leitura.

## Onde olhar primeiro

1. **§2.1, §2.2 e §2.3:** os doze fundamentos, o quadro lógico da voz própria e a página fixa dos vieses (D-061, D-062). É texto novo, e é a parte que mais pede a sua leitura.
2. **§8:** agora só o que trava, cada item com o padrão que vale enquanto não se decide, e um bloco "só para publicar".
3. **§10:** as perguntas viraram insumos com "aonde quer chegar" e os números do piloto; as respondidas (6, 9, 10 e 15) saíram da lista e estão listadas no fim da seção.
4. **§11:** um teto por frente (D-023, D-036, D-040, D-050); o teto de 300 mil tokens por semana e o de 600 mil por janela ficaram como histórico.
5. **Anexo C, C.4:** as referências da lógica. Só os dados bibliográficos foram conferidos, e o conteúdo de nenhuma foi lido. Cinco chegaram ao nível oficial; as outras cinco não servem de apoio a nada no texto e só aparecem no anexo (`referencias.json`).

## O que ficou de fora desta escrita

- A verificação por um harness diferente (a Antigravity), que a pauta do bloco 9 prevê, não foi feita nesta sessão.
- O `AGENTS.md` e o `CLAUDE.md` ainda dizem v0.2 e a exceção da seção 6A; mudar esses arquivos é de outra sessão (V-34).
- Os termos-chave das D-036 a D-064 estão num arquivo à parte (`essencias-d036-d064.json`). Juntá-los ao `essencias.json` muda um arquivo que três casos travados citam, e isso pede a sua confirmação na trava (D-059).
- Do Anexo C: os fatos do lote C3 e a reconferência do mapa de hospedagem não entraram, porque o texto não os usa; a BNCC do infantil e do fundamental segue não lida.
