# Texto que saiu do AGENTS.md e do CLAUDE.md em 14/12/2026 (CLV02, frente trava)

O AGENTS.md e o CLAUDE.md, carregados em toda conversa e em todo agente, passavam do limite da vistoria da casa
(`scripts/manutencao.py`, olhar `contexto`: 24.000 caracteres, registro de valores `vistoria_casa`). Como no
`trilhas/2026-11-14_manutencao/passo-corrente-ate-2026-11-14.md`, o texto que saiu está aqui, sem mudança, e o
AGENTS.md aponta para cá. Nenhuma regra vigente saiu: a conta em pp da seção "Orçamento" já não valia (os tetos
de 50 e 60 pp suspensos em 14/11; as limitações por uso estimado retiradas em 26/11; o script da conta fora do
uso no CLV02, fala 14 de Vicente e D-060), e o resto é detalhe que o registro de valores (`orcamento`), a
habilidade `executar-brief` e o brief de execuções já guardam.

## A seção "Orçamento" até 14/12/2026

## Orçamento (D-023; D-040)
- Medir e parar antes de acabar, com o estado salvo. O teto é em pontos percentuais (pp) do limite semanal da conta, que Vicente lê: o projeto até 60 pp por semana (três frentes), o desenvolvimento até 50, o planejamento o resto; a conta nunca acima de 90%. No fim do K-113, o teto de manutenção do K-002.
- Ao abrir, Vicente informa o uso semanal e o da janela de 5 h; acima de 70% na janela de 5 h, só um lote e fecha. Commit e push a cada lote.
- Antes de cada agente, a conta da conversa (brief, seção 0) por `scripts/orcamento.py --a0 <uso> --janela <5 h> --agente <a> --habilidade <h> --medidos-conversa <tokens>`: 2 pp da conversa principal + 1,6 pp por 100 mil tokens de agente, até a folga da semana; a conversa não para antes do teto. Uma linha por conversa na tabela "Semana da conta" do checklist do piloto.
- Todo agente tem teto: pesquisa web, 15 a 20 chamadas; leitura só por `grep -n` e faixas de linhas.
- Estimativa do lote: a última medida do mesmo agente com a mesma habilidade; sem medida, 96.520 tokens (medidos: 31 a 160 mil).
- Todo agente grava log (`scripts/registrar_log.py`); o curador soma os tokens no checklist.
- O log registra o **alcance da ferramenta** (campo `alcance`: o que se olhou e o que ficou fora): fala só do que se conseguiu olhar, não de tudo o que se conhece. (D-030)

## Do "Passo corrente" (a linha do orçamento)

- **Orçamento:** D-040 (o projeto até 60 pp por semana; o desenvolvimento até 50). Em 14/11, Vicente suspendeu os tetos de 50 e 60 pp e manteve a linha de 90% da conta; em 26/11, retirou as limitações por uso estimado (só a leitura oficial limita). A semana da conta vai de 11/11 a 18/11/2026, 23h; a leitura de uso vem da linha [Uso do plano] do hook, sem perguntar a Vicente.

## Da seção "Agentes e habilidades" (o parágrafo depois da tabela)

Os modelos são provisórios até os testes do bloco 12 do brief de execuções (D-027). Avaliador, arquivista e campo-de-acao recebem o modelo no frontmatter no bloco 1 e só são chamados nos blocos do brief que os usam (4, 7, 8 e 11).

## Do CLAUDE.md: a seção "Modelos por agente" até 14/12/2026

A seção ficou com a sessão principal, as regras dos subagentes e o log; os modelos de cada agente, que repetiam a
tabela do AGENTS.md, saíram de lá.

## Modelos por agente (provisórios até os testes do bloco 12 do brief de execuções; D-027)
- **Sessão principal (curador):** `claude-opus-5-5`, esforço médio, sem ultracode. Se o ID do modelo for outro, avisar e parar.
- **redator:** Opus 5.5, médio. **auditor, juridico, rastreador:** Sonnet 5.5, alto.
- **avaliador:** Haiku 5.5, alto (trocado no K-115a). **arquivista, campo-de-acao:** Sonnet 5.5, alto; o arquivista usa Haiku por chamada nas habilidades que passaram (`testes/relatorio-modelos.md`). Vale o frontmatter; agente editado só carrega numa conversa nova.
- Subagentes **um por vez**, com teto de chamadas declarado no pedido. Sem Workflow sem pedido explícito.
- **Depois de cada Agent:** o curador grava o log completo com `scripts/registrar_log.py` (tokens e chamadas vêm do retorno do Agent) e soma o consumo no checklist. O hook `SubagentStop` grava só uma linha mínima de segurança.

## Do CLAUDE.md: a proteção do `main` (seção "Commits")

- A proteção do `main` (desde 05/11/2026) não exige pull request nem aprovação; push forçado e exclusão seguem bloqueados; administradores dispensados. O dono e a rotina (`ROTINAS_TOKEN`, só Contents) gravam direto, sem aviso. Volta a exigir pull request quando houver outra pessoa com escrita (insumo, K-008).
