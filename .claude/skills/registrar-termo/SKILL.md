---
name: registrar-termo
description: Registra um Termo do projeto Cultura Líquida como entrada terminológica (conceito, designações, variantes com uso no lugar e no tempo, abonações com fonte, booleanos derivados), nascendo candidato e virando atestado com a primeira abonação localizada.
---

# registrar-termo

**Versão do harness:** 0.2.1 · **Quem usa:** arquivista · **Rodada:** B · **Estado:** contrato em `esquemas/termo.schema.json` (0.2.0); exemplos reais.

## Objetivo
Que o glossário seja o motor de busca: um único registro de Termo gera, por script, os booleanos, os links do wiki e o glossário (princípio 2; plano, item 6).

## Quando usar / quando não usar
- **Usar:** ao achar uma designação ou variante nova numa fonte; ao migrar termos do legado (entram como candidatos, Passo 3).
- **Não usar:** para formas de busca (OCR, grafia truncada), que vão só ao booleano.

## Entradas e saídas
- **Entrada:** designação, fonte e trecho localizado (quando houver).
- **Saída:** Termo no modelo conceito → designações → variantes (tipo de variação: regional, étnica, histórica, grafia antiga; lugar; período) → abonações (Evidências com fonte), exportável para SKOS e TBX; estado candidato ou atestado; booleanos derivados. **Esquema:** `esquemas/termo.schema.json` (0.2.0). Cada designação é um objeto `{"forma":...}`; quando a fonte der a língua, `lingua` (etiqueta BCP 47, como `pt-BR`) e `lingua_fonte` (a Evidência ou a URL que a dá), o mesmo na variante (no TBX, a seção de língua; no SKOS, o rótulo com a etiqueta). Validar: `.venv/Scripts/python.exe scripts/validar.py termo <arquivo>`.

## Passos
1. Procure o conceito existente; se não houver, crie o Termo candidato. Os passos 1, 2, 4 e 6, no que é formal (Termo existente, diferença só de grafia, abonações candidatas em Trecho localizado, forma em mais de um Termo sem a marca), vêm de `scripts/abonar_termo.py --forma...`; o resto fica com a leitura.
2. Separe variante linguística de forma de busca.
3. Dê a língua da designação e da variante **só quando a fonte a der**, com `lingua_fonte`; sem ela, deixe sem língua (a exportação usa `und`). Nunca infira a língua.
4. Ligue a abonação (trecho localizado) e mude para atestado. A Evidência de **leitura divergente** não abona o Termo nem a variante (R-ABON de `clv02/regras/REGRAS.md`): fica visível na Proposição, fora da abonação, como fica fora da conta de μ e λ; o `validar_acervo.py` (item 6) reprova.
5. Gere os booleanos por script (`scripts/gerar_termo.py`, regra termo-0.2) e sinalize ao rastreador a busca nova.
6. **Termo ambíguo**: se a designação nomeia mais de um conceito nas abonações, não escolha um: desdobre (`mencoes_incidentais.py --separadas`, com `ambiguo_com`) e marque "termo ambíguo" nos dois Termos (na variante, no `tipo_variacao`; na designação, na nota); o `validar_acervo.py` (item 12) reprova a forma dividida sem a marca.
7. Termine com o bloco LOG.

## Regras herdadas
Nível de verificação; essência (termos não limitam a busca); dado pessoal; anti-robô; Falta dita.

## Teto e custo
Medido nos casos reais (logs, arquivista): 3 execuções, 149.782 tokens e 32 chamadas; de 40.097 a 56.779 por execução.

## Critério de parada
Termo registrado com estado, variantes e abonações disponíveis.

## O que não faz
Não impõe taxonomia de cima; não trata a variação como ruído; não atesta sem abonação localizada.

## Campos do log
`agente: "arquivista"`, `habilidade: "registrar-termo"`, `entrada_ref` (ID do termo).

## Exemplos e validador
**Rodada B:** pares reais em [exemplos/casos-rodada-b.json](exemplos/casos-rodada-b.json), rodados pelo `testes/rodada-b/caso_real.py` sobre uma cópia do acervo do momento; o que os casos reais não deram está no [exemplos/LEIA-ME.md](exemplos/LEIA-ME.md). Relatório: `testes/relatorio-rodada-B.md`.

## Histórico
- 0.2.1 (CLV02, frente regras): a Evidência de leitura divergente não abona (`validar_acervo.py`, item 6).
- 0.2.0: exemplos reais (dois Termos); passo do termo ambíguo, com a marca nos dois Termos e o desdobramento (`validar_acervo.py`, item 12); custo medido.
- 0.1.1: contrato do Termo 0.2.0 com a língua da designação e da variante só quando a fonte a der, e de onde ela veio; passo 3 novo; booleanos pelo `gerar_termo.py` (termo-0.2).
- 0.1.0: papel, formato e passos.
