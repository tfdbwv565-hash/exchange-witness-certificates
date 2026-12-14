import Std

namespace ExchangeCore

universe u v
variable {Policy : Type u} {Constraint : Type v}

def Solves (holds : Constraint → Policy → Prop) (family : Constraint → Prop)
    (policy : Policy) : Prop :=
  ∀ c, family c → holds c policy

def OneTolerant (holds : Constraint → Policy → Prop) (n : Nat)
    (combine : (Fin n → Policy) → Policy) : Prop :=
  ∀ inputs c, (∀ i j, ¬ holds c (inputs i) → ¬ holds c (inputs j) → i = j) →
    holds c (combine inputs)

/-- Deletion witnesses yield a contradiction to a one-tolerant combiner. -/
theorem deletion_witnesses_impossible (holds : Constraint → Policy → Prop)
    (n : Nat) (combine : (Fin n → Policy) → Policy)
    (tolerant : OneTolerant holds n combine) (family : Constraint → Prop)
    (selected : Fin n → Constraint) (distinct : Function.Injective selected)
    (repairs : ∀ i, ∃ p, Solves holds (fun c => family c ∧ c ≠ selected i) p) :
    ∃ p, Solves holds family p := by
  classical
  let inputs : Fin n → Policy := fun i => Classical.choose (repairs i)
  refine ⟨combine inputs, ?_⟩
  intro c hc
  apply tolerant inputs c
  intro i j hi hj
  have sameI : c = selected i := by
    apply Classical.byContradiction
    intro h
    exact hi (Classical.choose_spec (repairs i) c ⟨hc, h⟩)
  have sameJ : c = selected j := by
    apply Classical.byContradiction
    intro h
    exact hj (Classical.choose_spec (repairs j) c ⟨hc, h⟩)
  exact distinct (sameI.symm.trans sameJ)

/-- A violation at most one index can be avoided by two distinct agreeing indices. -/
theorem agrees_twice (holds : Constraint → Policy → Prop) (c : Constraint)
    {n : Nat} (inputs : Fin n → Policy) (out : Policy) (i j : Fin n)
    (distinct : i ≠ j) (first : inputs i = out) (second : inputs j = out)
    (fewBad : ∀ a b, ¬ holds c (inputs a) → ¬ holds c (inputs b) → a = b) :
    holds c out := by
  classical
  apply Classical.byContradiction
  intro h
  apply distinct
  exact fewBad i j (by simpa [first] using h) (by simpa [second] using h)

#print axioms deletion_witnesses_impossible
#print axioms agrees_twice

end ExchangeCore
