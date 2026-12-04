import Std

/-! Discrete parity rounding for mixed crossing pairs in a tripod collar.
Positions are doubled so that a signed walk on an edge of integer weight
crosses zero at an integer position. Only the arithmetic is modeled. -/
namespace CircularParity

def mag (x : Int) : Int := if 0 ≤ x then x else -x
def dist (period a b : Int) : Int := min (mag (a-b)) (period-mag (a-b))
def antipode (half s : Int) : Int := if s < half then s+half else s-half

def UnitWalk (f : Nat → Int) : Prop :=
  ∀ i, -1 ≤ f (i+1) - f i ∧ f (i+1) - f i ≤ 1

theorem walkBounds {f : Nat → Int} (steps : UnitWalk f) (i n : Nat) :
    -(n : Int) ≤ f (i+n)-f i ∧ f (i+n)-f i ≤ (n : Int) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have step := steps (i+n)
    change -((n : Int)+1) ≤ f ((i+n)+1) - f i ∧ f ((i+n)+1) - f i ≤ (n : Int)+1
    omega

theorem closeWalk {f : Nat → Int} (steps : UnitWalk f) {i j : Nat} (h : i ≤ j) :
    -((j : Int)-i) ≤ f j - f i ∧ f j - f i ≤ (j : Int)-i := by
  have b := walkBounds steps i (j-i)
  have heq : i + (j-i) = j := by omega
  rw [heq] at b
  omega

def spansZero (x y : Int) : Prop := (x ≤ 0 ∧ 0 ≤ y) ∨ (y ≤ 0 ∧ 0 ≤ x)

theorem discreteZero {f : Nat → Int} (steps : UnitWalk f) (n : Nat)
    (ends : spansZero (f 0) (f n)) : ∃ s, s ≤ n ∧ f s = 0 := by
  induction n with
  | zero =>
    exact ⟨0, by omega, by unfold spansZero at ends; omega⟩
  | succ n ih =>
    by_cases earlier : spansZero (f 0) (f n)
    · obtain ⟨s, hs, hz⟩ := ih earlier
      exact ⟨s, by omega, hz⟩
    · have h := steps n
      refine ⟨n+1, by omega, ?_⟩
      unfold spansZero at earlier ends
      omega

theorem oppositeDistance (L s t : Int) (hL : 0 ≤ L)
    (hs : 0 ≤ s ∧ s ≤ 2*L) (ht : 0 ≤ t ∧ t ≤ 2*L) :
    dist (2*L) t (antipode L s) + dist (2*L) t s = L := by
  unfold dist antipode mag
  repeat' split <;> omega

theorem circleEnvelope {f : Nat → Int} {L : Nat} (steps : UnitWalk f)
    (endpoints : f (2*L) = -f 0) :
    ∃ r : Int, 0 ≤ r ∧ r ≤ 2*(L : Int) ∧ ∀ t : Nat, t ≤ 2*L →
      dist (2*(L : Int)) t r ≤ (L : Int) - mag (f t) := by
  have crossing : spansZero (f 0) (f (2*L)) := by unfold spansZero; omega
  obtain ⟨s, hs, zero⟩ := discreteZero steps (2*L) crossing
  refine ⟨antipode L s, ?_, ?_, ?_⟩
  · unfold antipode; split <;> omega
  · unfold antipode; split <;> omega
  · intro t ht
    have anti := oppositeDistance L s t (by omega) (by omega) (by omega)
    have envelope : mag (f t) ≤ dist (2*(L : Int)) t s := by
      by_cases order : s ≤ t
      · have a := closeWalk steps order
        have b := closeWalk steps ht
        have c := closeWalk steps (Nat.zero_le s)
        unfold dist mag
        repeat' split <;> omega
      · have a := closeWalk steps (i:=t) (j:=s) (by omega)
        have b := closeWalk steps hs
        have c := closeWalk steps (Nat.zero_le t)
        unfold dist mag
        repeat' split <;> omega
    omega

theorem parityLoss (a b L x : Int) (total : a+b=L) (signed : a-b=x) :
    L - mag x = 2*min a b := by
  unfold mag
  split <;> omega

-- One sign per unit of outgoing weight. Repeating an edge's sign its weight
-- times represents positive integer weights without changing any input gap.
def sign (isEven : Nat → Bool) (i : Nat) : Int := if isEven i then 1 else -1

def evenMass (isEven : Nat → Bool) : Nat → Int
  | 0 => 0
  | n+1 => evenMass isEven n + (if isEven n then 1 else 0)

def signedMass (p : Nat → Bool) (n : Nat) : Int := 2 * evenMass p n - n

theorem signedStep (p : Nat → Bool) (n : Nat) :
    signedMass p (n+1) = signedMass p n + sign p n := by
  unfold signedMass sign
  simp only [evenMass]
  split <;> omega

def parityWalk (p : Nat → Bool) (L n : Nat) : Int :=
  2 * signedMass p (n/2) - signedMass p L +
  (if n%2=0 then 0 else sign p (n/2))

theorem parityWalkEven (p : Nat → Bool) (L n : Nat) :
    parityWalk p L (2*n) = 2*signedMass p n - signedMass p L := by
  have div : 2*n/2=n := by omega
  have rem : 2*n%2=0 := by omega
  simp only [parityWalk, div, rem, ite_true, Int.add_zero]

theorem parityUnit (p : Nat → Bool) (L : Nat) : UnitWalk (parityWalk p L) := by
  intro i
  have size : -1 ≤ sign p (i/2) ∧ sign p (i/2) ≤ 1 := by unfold sign; split <;> omega
  unfold parityWalk
  by_cases evenI : i%2=0
  · have div : (i+1)/2=i/2 := by omega
    have rem : ¬ (i+1)%2=0 := by omega
    simp only [div, rem, evenI, ite_false, ite_true]
    omega
  · have div : (i+1)/2=i/2+1 := by omega
    have rem : (i+1)%2=0 := by omega
    simp only [div,rem,evenI,ite_false,ite_true,signedStep]
    omega

-- For even incoming shift, mismatches are odd outgoing units in the prefix
-- plus even outgoing units in the suffix. Odd incoming shifts complement it.
def mismatch (p : Nat → Bool) (L t : Nat) (incomingEven : Bool) : Int :=
  let miss := (t : Int) + evenMass p L - 2*evenMass p t
  if incomingEven then miss else (L : Int)-miss

theorem mixedParityBound (p : Nat → Bool) (L : Nat) :
    ∃ r : Int, 0 ≤ r ∧ r ≤ 2*(L : Int) ∧ ∀ t : Nat, t ≤ L → ∀ phase : Bool,
      dist (2*(L : Int)) (2*(t : Int)) r ≤ 2*mismatch p L t phase := by
  have anti : parityWalk p L (2*L) = -parityWalk p L 0 := by
    rw [parityWalkEven]
    simp [parityWalk,signedMass,evenMass] <;> omega
  obtain ⟨r, hr0, hrL, env⟩ := circleEnvelope (L:=L) (parityUnit p L) anti
  refine ⟨r,hr0,hrL,?_⟩
  intro t ht phase
  have bound := env (2*t) (by omega)
  rw [parityWalkEven] at bound
  have cast : ((2*t : Nat) : Int) = 2*(t : Int) := by omega
  rw [cast] at bound
  unfold mag signedMass at bound
  unfold mismatch
  cases phase <;> simp only [Bool.false_eq_true, ite_false, ite_true] <;> split at bound <;> omega

#print axioms mixedParityBound
#print axioms circleEnvelope
#print axioms parityLoss
end CircularParity
