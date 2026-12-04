import Std

/-! Arithmetic for the tripod crossing formulas of Observation 20.
`u` and `v` are ranks in the strictly increasing list of occupied shifts. -/
namespace Tripod

def mag (z : Int) : Int := if 0 ≤ z then z else -z

def same (a b : Int) : Int :=
  min (mag a + mag (b-1)) (mag (a-1) + mag b)

def bit (p q : Int) : Int := if p < q then 1 else 0

def corrected (x y posX posY : Int) : Int := y - x + bit posY posX

theorem jumpSum (levels : Nat → Int)
    (step : ∀ i, levels i + 1 ≤ levels (i+1)) (u k : Nat) :
    levels u + (k : Int) ≤ levels (u+k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h := step (u+k)
    change levels u + ((k : Int) + 1) ≤ levels ((u+k)+1)
    omega

theorem rankGap (levels : Nat → Int)
    (step : ∀ i, levels i + 1 ≤ levels (i+1)) {u v : Nat} (h : u ≤ v) :
    (v : Int) - u ≤ levels v - levels u := by
  have t := jumpSum levels step u (v-u)
  have heq : u + (v-u) = v := by omega
  rw [heq] at t
  omega

theorem compressedTerm (levels : Nat → Int)
    (step : ∀ i, levels i + 1 ≤ levels (i+1)) (u v : Nat) (k : Int)
    (hk : -1 ≤ k ∧ k ≤ 1) :
    mag ((v : Int) - u + k) ≤ mag (levels v - levels u + k) := by
  by_cases e : u = v
  · subst v
    simp
  · by_cases order : u ≤ v
    · have h := rankGap levels step order
      unfold mag
      split <;> split <;> omega
    · have h := rankGap levels step (u := v) (v := u) (by omega)
      unfold mag
      split <;> split <;> omega

theorem minMono {a b c d : Int} (h : a ≤ c) (k : b ≤ d) :
    min a b ≤ min c d := by omega

theorem compressedSame (a b : Nat → Int)
    (ha : ∀ i, a i + 1 ≤ a (i+1)) (hb : ∀ i, b i + 1 ≤ b (i+1))
    (i j k l : Nat) (s t : Int) (hs : 0 ≤ s ∧ s ≤ 1) (ht : 0 ≤ t ∧ t ≤ 1) :
    same ((j : Int) - i + s) ((l : Int) - k + t) ≤
    same (a j - a i + s) (b l - b k + t) := by
  have a0 := compressedTerm a ha i j s (by omega)
  have a1 := compressedTerm a ha i j (s-1) (by omega)
  have b0 := compressedTerm b hb k l t (by omega)
  have b1 := compressedTerm b hb k l (t-1) (by omega)
  simp only [← Int.add_sub_assoc] at a1 b1
  unfold same
  apply minMono <;> omega

theorem twoSteps (x y z px py pz : Int)
    (hxy : 0 ≤ corrected x y px py ∧ corrected x y px py ≤ 1)
    (hyz : 0 ≤ corrected y z py pz ∧ corrected y z py pz ≤ 1) :
    -1 ≤ corrected x z px pz ∧ corrected x z px pz ≤ 2 := by
  unfold corrected bit at *
  split at hxy <;> split at hyz <;> split <;> omega

theorem capThree (a b : Int) (ha : -1 ≤ a ∧ a ≤ 2) (hb : -1 ≤ b ∧ b ≤ 2) :
    same a b ≤ 3 := by
  unfold same mag
  repeat' split <;> omega

theorem mixedCapTwo (a : Int) (ha : -1 ≤ a ∧ a ≤ 2) : mag (a-1) ≤ 2 := by
  unfold mag
  split <;> omega

-- Integer parity rules out an extra central point of the real relaxation.
theorem sumDifferenceFormula (u v : Int) :
    same u v = max (mag (u+v-1)) (mag (u-v)-1) := by
  unfold same mag
  repeat' split <;> omega

theorem crossingCap {u v k : Int} (hk : 0 ≤ k) :
    same u v ≤ k ↔
      (-k ≤ u+v-1 ∧ u+v-1 ≤ k) ∧ (-(k+1) ≤ u-v ∧ u-v ≤ k+1) := by
  rw [sumDifferenceFormula]
  unfold mag
  repeat' split <;> omega

#print axioms sumDifferenceFormula
#print axioms crossingCap
#print axioms compressedTerm
#print axioms compressedSame
#print axioms twoSteps
#print axioms capThree
#print axioms mixedCapTwo
end Tripod
