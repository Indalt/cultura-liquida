@AGENTS.md

# Notas do Claude Code

Claude Code e Antigravity (Gemini) operam os agentes deste projeto em sequência, um por vez, sem paralelismo (D-060, que altera a D-029): pasta única `.claude/`, sem espelho `.agents/` nem `GEMINI.md`; o bastão passa pelo `RETOMAR.md` e pelas trilhas.

## Ambiente Windows
- **Python real:** `C:/Users/alqui/AppData/Local/Programs/Python/Python312/python.exe`. O `python` do PATH é um atalho da Microsoft Store e falha (código 49).
- **Ambiente do projeto:** `.venv/Scripts/python.exe` (tem `jsonschema`). Os scripts de `scripts/` rodam com qualquer um dos dois.
- **UTF-8:** usar `PYTHONUTF8=1`; nunca imprimir acentos assumindo cp1252.
- **Buscas que podem não achar nada** (`grep`, `rg`, `ls` de caminho opcional): acrescentar `|| true`.
- **Git Bash e `gh api`:** caminhos de API sem a barra inicial (`repos/...`).
- Não usar `sleep` em primeiro plano.

## Modelos por agente (provisórios até os testes do bloco 12 do brief de execuções; D-027)
- **Sessão principal (curador):** `claude-opus-5-5`, esforço médio, sem ultracode. Se o ID do modelo for outro, avisar e parar.
- **Subagentes:** o modelo de cada um na tabela do AGENTS.md; vale o frontmatter (agente editado só carrega numa conversa nova); o arquivista usa Haiku por chamada nas habilidades que passaram (`testes/relatorio-modelos.md`).
- Subagentes **um por vez**, com teto de chamadas declarado no pedido. Sem Workflow sem pedido explícito.
- **Depois de cada Agent:** o curador grava o log completo com `scripts/registrar_log.py` (tokens e chamadas vêm do retorno do Agent) e soma o consumo no checklist. O hook `SubagentStop` grava só uma linha mínima de segurança.

## Commits
- Autor configurado **só neste repositório**: `Vicente <vicente@dacaatinga.com.br>` ("assinado" = autoria, não GPG).
- Mensagem em português, terminando com a linha de atribuição que o sistema indicar na sessão.
- Antes do commit: `scripts/procurar_dado_pessoal.py --git`. **Push depois de cada commit.**
- **Trava dos testes (D-059):** o pre-commit roda a suíte quando o commit toca código, esquemas, testes ou harness; teste que deixa de passar barra a mudança até ser desfeita ou consertada. Caso de teste mudado ou tirado só entra com `scripts/trava_testes.py --confirmar` (motivo, quem verificou, Vicente e onde ele confirmou); caso novo entra com `--gravar-novos`. Nunca mudar o teste para ele passar sem essa confirmação.
- A proteção do `main` e quem grava direto nele: `trilhas/2026-12-14_clv02-trava/texto-movido-do-agents.md`.
