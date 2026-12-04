import Std

/-! The integer clamping identity for the written closing-edge proof. -/
set_option maxHeartbeats 3000000

namespace LightSingleton

/-- The three allowed U-shift windows, in the order they occur along the boundary. -/
inductive Window where
  | low | free | high
  deriving DecidableEq

def Window.level : Window → Int
  | .low => 0
  | .free => 1
  | .high => 2

def clamp (s : Int) : Window → Int
  | .low => 0
  | .high => 1
  | .free => if s ≤ 0 then 0 else 1

def absI (x : Int) : Int := if 0 ≤ x then x else -x

def mult (u v : Int) : Int := max (absI (u + v - 1)) (absI (u-v) - 1)

private theorem annular_exact (u v : Int)
    (hu : u=0 ∨ u=1 ∨ (u= -1 ∧ u+v-1 ≤ -1)) :
    mult u v = absI (u+v-1) := by
  unfold mult absI
  repeat' split <;> omega

theorem clamp_multiplicity (si sj inv : Int) (wi wj : Window)
    (ord : wi.level ≤ wj.level) (hinv : inv=0 ∨ inv=1) :
    let ui := clamp si wi
    let uj := clamp sj wj
    let u := uj-ui
    let v := (sj-uj)-(si-ui)+inv
    mult u v = absI (sj-si+inv-1) := by
  dsimp only
  let u := clamp sj wj-clamp si wi
  let v := (sj-clamp sj wj)-(si-clamp si wi)+inv
  have hs : u+v-1=sj-si+inv-1 := by dsimp [u,v]; omega
  change mult u v=_
  rw [← hs]
  apply annular_exact
  rw [hs]
  dsimp only [u]
  by_cases hi : si ≤ 0 <;> by_cases hj : sj ≤ 0 <;>
    cases wi <;> cases wj <;>
    simp_all [Window.level, clamp] <;> omega

end LightSingleton

#print axioms LightSingleton.clamp_multiplicity
