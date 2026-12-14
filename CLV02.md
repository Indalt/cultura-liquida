# CLV02 — o Cultura Líquida com a coleta verificada conferida por contrato

Este repositório é o Cultura Líquida Brasileira a partir do `main` de `Indalt/cultura-liquida` no commit
`c1083659` (rotina diária de 13/12/2026), com todo o histórico, mais o que o CLV02 acrescentou em 14/12/2026.
O repositório de origem não foi alterado.

## O que o CLV02 acrescenta

- `contratos/ColetaVerificada.lean` (Lean 4.36.0, sem Mathlib): a regra da coleta verificada. Toda
  Proposição chega, sem salto, a uma Evidência que volta para ela, a um Trecho localizado na Fonte no
  limiar de `esquemas/valores-provisorios.json`, a uma Fonte com link e à Entrada de origem; pessoa
  aparece só por código. O kernel prova o que o veredito garante; há testemunha positiva e negativas.
- `scripts/conferir_coleta.py`: mede no disco os fatos que o contrato julga e roda o veredito.
- `scripts/portao_camada2.py` (versão `portao-camada2-0.2`): o portão que decide se o lote da rotina com
  IA se junta ao `main` ganhou a checagem 7, "coleta verificada". Sem o Lean, o portão reprova.
- `.github/workflows/rotina-ia-juncao.yml`: instala o Lean 4.36.0 (versão e sha256 fixados) antes do portão.
- `testes_clv02/teste_coleta_verificada.py`: 5 casos do contrato. Ficam fora de `testes/` até Vicente
  confirmar (D-059: caso novo na suíte só entra com a confirmação dele).
- `clv02/DIAGNOSTICO.md` e `clv02/relatorio.json`: onde o projeto estava parado, a causa e o que foi conferido.
- `trilhas/planejamento/rodadas/2026-11-27_K-004/d-058-em-linguagem-simples.md`.

## Como conferir

Da raiz do repositório, com Python 3.12 e as dependências de `requirements.txt`:

    python scripts/rodar_testes.py                          # a suíte do projeto (esperado: 0 FALHA)
    python scripts/portao.py --testes                       # o portão da camada 1
    python scripts/conferir_coleta.py --veredito            # o contrato sobre o acervo (precisa do Lean)
    python testes_clv02/teste_coleta_verificada.py          # os 5 casos do contrato (precisa do Lean)

O Lean 4.36.0 vem do pacote oficial `lean-4.36.0-linux.zip` (releases do `leanprover/lean4`); aponte
`LEAN_BIN` para o executável `bin/lean`.

## Antes de ligar as rotinas aqui

Os workflows vieram junto. `rotinas.yml` (a coleta diária) e `rotina-ia-gemini.yml` têm agendamento e
passam a rodar sozinhos se o GitHub Actions estiver ligado neste repositório. Os segredos não vêm com o
código: `ROTINAS_TOKEN` e `GEMINI_API_KEY` precisam ser cadastrados de novo, e só Vicente decide se e
quando as rotinas passam a rodar aqui em vez de no repositório de origem, para as duas não coletarem em
dobro.
