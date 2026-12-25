@AGENTS.md

# Notas do Claude Code

Claude Code e Antigravity (Gemini) operam os agentes deste projeto em sequência, um por vez, sem paralelismo: pasta única `.claude/`, sem espelho `.agents/` nem `GEMINI.md`; o bastão passa pelo `trilhas/RETOMAR.md` e pelas trilhas.

## Ambiente Windows
- **Python real:** o executável do Python 3.12 instalado na pasta do usuário (AppData, Local, Programs, Python312). O `python` do PATH é um atalho da Microsoft Store e falha (código 49).
- **Ambiente do projeto:** `.venv/Scripts/python.exe` (tem `jsonschema`). Os scripts de `scripts/` rodam com qualquer um dos dois.
- **UTF-8:** usar `PYTHONUTF8=1`; nunca imprimir acentos assumindo cp1252.
- **Buscas que podem não achar nada** (`grep`, `rg`, `ls` de caminho opcional): acrescentar `|| true`.
- **Git Bash e `gh api`:** caminhos de API sem a barra inicial (`repos/...`).
- Não usar `sleep` em primeiro plano.

## Modelos por agente (provisórios até os testes do bloco 12 do brief de execuções)
- **Sessão principal (curador):** `claude-opus-5-5`, esforço médio, sem ultracode. Se o ID do modelo for outro, avisar e parar.
- **Subagentes:** o modelo de cada um na tabela do AGENTS.md; vale o frontmatter (agente editado só carrega numa conversa nova); o arquivista usa Haiku por chamada nas habilidades que passaram (`testes/relatorio-modelos.md`).
- Subagentes **um por vez**, com teto de chamadas declarado no pedido. Sem Workflow sem pedido explícito.
- **Depois de cada Agent:** o curador grava o log completo com `scripts/registrar_log.py` (tokens e chamadas vêm do retorno do Agent) e soma o consumo no checklist. O hook `SubagentStop` grava só uma linha mínima de segurança.

## Commits
- Autor configurado **só neste repositório**, na configuração local do Git ("assinado" = autoria, não GPG).
- Mensagem em português, terminando com a linha de atribuição que o sistema indicar na sessão.
- Antes do commit: `scripts/procurar_dado_pessoal.py --git`. **Push depois de cada commit.**
- **Trava dos testes:** o pre-commit roda o validador, a trava e, quando o commit toca código, esquemas, testes ou harness, os casos ligados ao que mudou (`scripts/rodar_testes.py --mudados`; sem saber quais são, a suíte inteira). A suíte inteira roda no GitHub a cada envio e tem de passar antes de o ramo ir ao `main`. Teste que deixa de passar barra a mudança até ser desfeita ou consertada. Caso de teste mudado ou tirado só entra com `scripts/trava_testes.py --confirmar` (motivo, quem verificou, a confirmação do curador e onde ele confirmou); caso novo entra com `--gravar-novos`. Nunca mudar o teste para ele passar sem essa confirmação.
- A proteção do `main` e quem grava direto nele: pelo índice da memória (`trilhas/INDICE.md`).
