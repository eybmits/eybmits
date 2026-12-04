import Mathlib.Tactic

/-! Arithmetic lemmas used in the light-singleton proof. Geometry is not formalized. -/
set_option maxHeartbeats 3000000

namespace LightSingleton

/-- The three allowed U-shift windows, in the order they occur along the boundary. -/
inductive Window where
  | low | free | high
  deriving DecidableEq

def Window.lower : Window → Int
  | .low | .free => 0
  | .high => 1

def Window.upper : Window → Int
  | .low => 0
  | .free | .high => 1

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
  apply max_eq_left
  rcases hu with h|h|⟨h,hh⟩ <;> subst u <;> unfold absI <;> split_ifs <;> omega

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

/-- Order-sensitive bound for a right endpoint, given an earlier protected edge. -/
theorem later_distance (a b : Int) (wa wb : Window) (ord : wa.level ≤ wb.level)
    (ha0 : wa.lower ≤ a) (ha1 : a ≤ wa.upper)
    (near1 : b-a ≤ 3) (near2 : a-b ≤ 2) :
    absI (b-clamp b wb) ≤ 3 := by
  cases wa <;> cases wb <;> simp_all [Window.level, Window.lower, Window.upper, absI, clamp] <;>
    split_ifs <;> omega

/-- Bound for a left endpoint when a later edge is protected. -/
theorem earlier_distance (a b : Int) (wa wb : Window) (ord : wa.level ≤ wb.level)
    (hb0 : wb.lower ≤ b) (hb1 : b ≤ wb.upper)
    (near1 : b-a ≤ 3) (near2 : a-b ≤ 2) :
    absI (a-clamp a wa) ≤ 3 := by
  cases wa <;> cases wb <;> simp_all [Window.level, Window.lower, Window.upper, absI, clamp] <;>
    split_ifs <;> omega

end LightSingleton

#print axioms LightSingleton.clamp_multiplicity
#print axioms LightSingleton.later_distance
#print axioms LightSingleton.earlier_distance
