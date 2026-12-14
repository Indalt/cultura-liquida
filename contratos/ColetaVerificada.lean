/-
  Contrato da coleta verificada do Cultura Líquida.

  Fixa a regra que todo lote de leitura tem de manter: cada Proposição chega, sem salto,
  até uma Evidência, um Trecho localizado por script na Fonte, a Fonte com link e a Entrada
  de onde ela veio; e pessoa aparece só por código.

  Base no próprio projeto: princípio 1 da Fundação (transparência e rastreabilidade),
  princípio 10 (a quarentena não descarta) e o valor `normalizacao_e_limiar`
  de `esquemas/valores-provisorios.json` (trecho abaixo do limiar não é completado).

  Os fatos são medidos no disco por `scripts/conferir_coleta.py`, nunca declarados por quem leu.
  Uso: lean --run contratos/ColetaVerificada.lean fatos.json
-/
import Lean.Data.Json
open Lean

structure Fatos where
  proposicoesSemEvidencia     : Nat  -- Proposição sem nenhuma Evidência
  evidenciasCitadasAusentes   : Nat  -- Proposição cita Evidência que não existe
  evidenciasSemVolta          : Nat  -- Evidência citada aponta para outra Proposição
  evidenciasOrfas             : Nat  -- Evidência cuja Proposição não existe
  evidenciasSemTrecho         : Nat  -- Evidência cujo Trecho não existe
  trechosSemFonte             : Nat  -- Trecho cuja Fonte não existe
  trechosNaoLocalizadosEmUso  : Nat  -- Trecho em uso que não foi localizado acima do limiar
  trechosSemHashOuTexto       : Nat  -- Trecho em uso sem texto exato ou sem hash
  fontesSemLink               : Nat  -- Fonte sem endereço para conferir
  fontesComEntradaAusente     : Nat  -- Fonte que cita Entrada inexistente
  fontesComEntradaEmBruto     : Nat  -- Fonte cuja Entrada ainda consta como bruta
  entradasExtraidasSemFonte   : Nat  -- Entrada marcada como extraída sem Fonte gravada
  pessoasComNome              : Nat  -- registro de pessoa com nome em vez de só código
  entradasEmBruto             : Nat  -- fila ainda não lida (informativo, não é defeito)
  entradasLidas               : Nat  -- Entradas já tratadas (informativo)
  deriving Repr, FromJson, ToJson

namespace Fatos

def proposicaoTemEvidencia (f : Fatos) : Bool :=
  f.proposicoesSemEvidencia == 0 && f.evidenciasCitadasAusentes == 0 && f.evidenciasSemVolta == 0
def evidenciaTemOrigem (f : Fatos) : Bool :=
  f.evidenciasOrfas == 0 && f.evidenciasSemTrecho == 0
def trechoLocalizadoNaFonte (f : Fatos) : Bool :=
  f.trechosSemFonte == 0 && f.trechosNaoLocalizadosEmUso == 0 && f.trechosSemHashOuTexto == 0
def fonteRastreavel (f : Fatos) : Bool :=
  f.fontesSemLink == 0 && f.fontesComEntradaAusente == 0 && f.fontesComEntradaEmBruto == 0
def entradaCoerente (f : Fatos) : Bool := f.entradasExtraidasSemFonte == 0
def pessoaSoPorCodigo (f : Fatos) : Bool := f.pessoasComNome == 0

def regras (f : Fatos) : List (String × Bool) :=
  [ ("toda proposicao tem evidencia que volta para ela", proposicaoTemEvidencia f),
    ("toda evidencia tem proposicao e trecho",           evidenciaTemOrigem f),
    ("todo trecho em uso foi localizado na fonte",       trechoLocalizadoNaFonte f),
    ("toda fonte tem link e entrada de origem",          fonteRastreavel f),
    ("entrada extraida tem fonte gravada",               entradaCoerente f),
    ("pessoa aparece so por codigo",                     pessoaSoPorCodigo f) ]

/-- Oráculo executável: a coleta está verificada só se todas as regras valem. -/
def coletaVerificada (f : Fatos) : Bool :=
  proposicaoTemEvidencia f && evidenciaTemOrigem f && trechoLocalizadoNaFonte f &&
  fonteRastreavel f && entradaCoerente f && pessoaSoPorCodigo f

/-! ## O que o oráculo garante (provado pelo kernel) -/

theorem coleta_sse_todas_as_regras (f : Fatos) :
    coletaVerificada f = (regras f).all (·.2) := by
  simp [coletaVerificada, regras, Bool.and_assoc]

theorem nunca_aprova_proposicao_sem_evidencia (f : Fatos) (h : coletaVerificada f = true) :
    f.proposicoesSemEvidencia = 0 ∧ f.evidenciasCitadasAusentes = 0 := by
  simp [coletaVerificada, proposicaoTemEvidencia] at h
  omega

theorem nunca_aprova_trecho_nao_localizado (f : Fatos) (h : coletaVerificada f = true) :
    f.trechosNaoLocalizadosEmUso = 0 ∧ f.trechosSemFonte = 0 := by
  simp [coletaVerificada, trechoLocalizadoNaFonte] at h
  omega

theorem nunca_aprova_fonte_sem_link (f : Fatos) (h : coletaVerificada f = true) :
    f.fontesSemLink = 0 := by
  simp [coletaVerificada, fonteRastreavel] at h
  omega

theorem nunca_aprova_pessoa_com_nome (f : Fatos) (h : coletaVerificada f = true) :
    f.pessoasComNome = 0 := by
  simp [coletaVerificada, pessoaSoPorCodigo] at h
  omega

/-- A fila ainda não lida não é defeito: ler mais ou menos Entradas não muda o veredito,
    só o que for gravado muda. -/
theorem fila_nao_lida_nao_conta (f : Fatos) (b l : Nat) :
    coletaVerificada { f with entradasEmBruto := b, entradasLidas := l } = coletaVerificada f := by
  rfl

/-! ## Testemunhas anti-vacuidade -/

def integra : Fatos :=
  { proposicoesSemEvidencia := 0, evidenciasCitadasAusentes := 0, evidenciasSemVolta := 0,
    evidenciasOrfas := 0, evidenciasSemTrecho := 0, trechosSemFonte := 0,
    trechosNaoLocalizadosEmUso := 0, trechosSemHashOuTexto := 0, fontesSemLink := 0,
    fontesComEntradaAusente := 0, fontesComEntradaEmBruto := 0, entradasExtraidasSemFonte := 0,
    pessoasComNome := 0, entradasEmBruto := 3173, entradasLidas := 34 }

theorem testemunha_positiva : coletaVerificada integra = true := by decide
theorem testemunha_negativa_trecho :
    coletaVerificada { integra with trechosNaoLocalizadosEmUso := 1 } = false := by decide
theorem testemunha_negativa_pessoa :
    coletaVerificada { integra with pessoasComNome := 1 } = false := by decide

end Fatos

def main (args : List String) : IO UInt32 := do
  let some caminho := args.head? | do
    IO.eprintln "uso: lean --run contratos/ColetaVerificada.lean fatos.json"; return 2
  let texto ← IO.FS.readFile caminho
  match Json.parse texto >>= fromJson? (α := Fatos) with
  | .error e => IO.eprintln s!"fatos invalidos: {e}"; return 2
  | .ok f =>
    for (nome, ok) in f.regras do
      IO.println s!"{if ok then "PASSA   " else "REPROVA "} {nome}"
    IO.println s!"fila: {f.entradasEmBruto} Entradas por ler, {f.entradasLidas} ja tratadas"
    let ok := f.coletaVerificada
    IO.println s!"VEREDITO {if ok then "COLETA VERIFICADA" else "COLETA COM FALHA"}"
    return (if ok then 0 else 1)
