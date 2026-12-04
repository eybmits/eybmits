import Mathlib.Basic.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Walsh transforms on the binary cube. Coordinates enumerate the odd X-masks after dropping
one parity bit. The transform is unnormalised. -/
namespace CompleteGraphXZ

def Cube : Nat → Type
  | 0 => Unit
  | n+1 => Bool × Cube n

def zero : (n : Nat) → Cube n
  | 0 => ()
  | n+1 => (false, zero n)

def total : (n : Nat) → (Cube n → ℝ) → ℝ
  | 0, f => f ()
  | n+1, f => total n (fun a => f (false, a)) + total n (fun a => f (true, a))

def walsh : (n : Nat) → (Cube n → ℝ) → Cube n → ℝ
  | 0, f, _ => f ()
  | n+1, f, (b,a) =>
      if b then walsh n (fun x => f (false,x)) a - walsh n (fun x => f (true,x)) a
      else walsh n (fun x => f (false,x)) a + walsh n (fun x => f (true,x)) a

theorem walsh_add (n : Nat) (f g : Cube n → ℝ) (a : Cube n) :
    walsh n (fun x => f x + g x) a = walsh n f a + walsh n g a := by
  induction n with
  | zero => rfl
  | succ n ih =>
    obtain ⟨b,a⟩ := a
    cases b <;> simp only [walsh, Bool.false_eq_true, ite_false, ite_true]
      <;> rw [ih, ih] <;> ring

theorem walsh_sub (n : Nat) (f g : Cube n → ℝ) (a : Cube n) :
    walsh n (fun x => f x - g x) a = walsh n f a - walsh n g a := by
  induction n with
  | zero => rfl
  | succ n ih =>
    obtain ⟨b,a⟩ := a
    cases b <;> simp only [walsh, Bool.false_eq_true, ite_false, ite_true]
      <;> rw [ih, ih] <;> ring

theorem inversion (n : Nat) (f : Cube n → ℝ) (a : Cube n) :
    walsh n (walsh n f) a = 2^n * f a := by
  induction n with
  | zero => simp [walsh]; rfl
  | succ n ih =>
    obtain ⟨b,a⟩ := a
    cases b <;> simp only [walsh, Bool.false_eq_true, ite_false, ite_true]
      <;> rw [walsh_add, walsh_sub, ih, ih, pow_succ] <;> ring

theorem total_add (n : Nat) (f g : Cube n → ℝ) :
    total n (fun x => f x + g x) = total n f + total n g := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [total]; rw [ih, ih]; ring

theorem parseval (n : Nat) (f : Cube n → ℝ) :
    total n (fun a => (walsh n f a)^2) = 2^n * total n (fun x => (f x)^2) := by
  induction n with
  | zero => simp [walsh, total]
  | succ n ih =>
    let f0 : Cube n → ℝ := fun x => f (false,x)
    let f1 : Cube n → ℝ := fun x => f (true,x)
    change total n (fun a => (walsh n f0 a + walsh n f1 a)^2) +
           total n (fun a => (walsh n f0 a - walsh n f1 a)^2) = _
    rw [← total_add]
    have h : (fun a => (walsh n f0 a + walsh n f1 a)^2 +
                       (walsh n f0 a - walsh n f1 a)^2) =
             (fun a => ((walsh n f0 a)^2 + (walsh n f1 a)^2) +
                       ((walsh n f0 a)^2 + (walsh n f1 a)^2)) := by
      funext a
      ring
    rw [h, total_add, total_add, ih, ih, pow_succ]
    change _ = _ * (total n (fun a => (f0 a)^2) + total n (fun a => (f1 a)^2))
    ring

theorem walsh_at_zero (n : Nat) (f : Cube n → ℝ) : walsh n f (zero n) = total n f := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [zero, walsh, Bool.false_eq_true, ite_false, total, ih]

theorem total_scale (n : Nat) (c : ℝ) (f : Cube n → ℝ) :
    total n (fun x => c * f x) = c * total n f := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [total, ih]; ring

theorem total_const (n : Nat) (c : ℝ) :
    total n (fun _ => c) = 2^n * c := by
  induction n with
  | zero => simp [total]
  | succ n ih => simp only [total, ih, pow_succ]; ring

theorem total_mono (n : Nat) (f g : Cube n → ℝ) (h : ∀ a, f a ≤ g a) :
    total n f ≤ total n g := by
  induction n with
  | zero => exact h ()
  | succ n ih => exact add_le_add (ih _ _ (fun x => h (false,x))) (ih _ _ (fun x => h (true,x)))

noncomputable def occupied (v : ℝ) : ℝ := if v = 0 then 0 else 1

/-- Reciprocal support bounds the squared mass of every normalized distribution. -/
theorem mass_bound (n : Nat) (p : Cube n → ℝ) (m : ℝ) (hm : 0 < m)
    (hnorm : total n p = 1) (hs : total n (fun x => occupied (p x)) ≤ m) :
    1 ≤ m * total n (fun x => (p x)^2) := by
  have point (x : Cube n) :
      0 ≤ m^2 * (p x)^2 + ((-2*m) * p x + occupied (p x)) := by
    by_cases hz : p x = 0
    · simp [occupied, hz]
    · simp only [occupied, ite_eq_right hz]
      nlinarith [sq_nonneg (m*p x - 1)]
  have h := total_mono n _ _ point
  rw [total_const, total_add, total_add, total_scale, total_scale, hnorm] at h
  by_contra! hfail
  nlinarith [mul_lt_mul_of_pos_left hfail hm]

/-- The indicator of the zero frequency is written recursively for convenient reduction. -/
def spike : (n : Nat) → Cube n → ℝ
  | 0, _ => 1
  | n+1, (b,a) => if b then 0 else spike n a

theorem spike_zero (n : Nat) : spike n (zero n) = 1 := by
  induction n with
  | zero => rfl
  | succ n ih => simpa [spike, zero] using ih

theorem spike_off (n : Nat) (a : Cube n) (ha : a ≠ zero n) : spike n a = 0 := by
  induction n with
  | zero => exact by cases a; exact (ha rfl).elim
  | succ n ih =>
    obtain ⟨b,a⟩ := a
    cases b
    · exact ih a (fun e => ha (Prod.ext rfl e))
    · rfl

theorem total_spike (n : Nat) : total n (spike n) = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change total n (spike n) + total n (fun _ => 0) = 1
    rw [ih, total_const]; ring

/-- Squared support-versus-bias inequality. The domain has M=2^n elements.
If each nontrivial squared Walsh coefficient is ≤ B² then M ≤ m(1+(M−1)B²). -/
theorem budget_bound (n : Nat) (p : Cube n → ℝ) (m B : ℝ) (hm : 0 < m)
    (hnorm : total n p = 1) (hs : total n (fun x => occupied (p x)) ≤ m)
    (hb : ∀ a, a ≠ zero n → (walsh n p a)^2 ≤ B^2) :
    (2:ℝ)^n ≤ m * (1 + ((2:ℝ)^n - 1)*B^2) := by
  have point (a : Cube n) :
      (walsh n p a)^2 ≤ B^2 + (1-B^2)*spike n a := by
    by_cases h : a = zero n
    · subst a; rw [spike_zero, walsh_at_zero, hnorm]; ring_nf; rfl
    · rw [spike_off _ _ h, mul_zero, add_zero]; exact hb _ h
  have he := total_mono n _ _ point
  rw [parseval, total_add, total_const, total_scale, total_spike] at he
  have lower := mass_bound n p m hm hnorm hs
  have hM : 0 ≤ (2:ℝ)^n := pow_nonneg (by norm_num : (0:ℝ) ≤ 2) _
  nlinarith [mul_le_mul_of_nonneg_left lower hM, mul_le_mul_of_nonneg_left he hm.le]

/-- The flat, self-dual quadratic Walsh sign supplies sharp intermediate budgets. -/
def bits : Nat → Nat
  | 0 => 0
  | r+1 => bits r + 2

def bent : (r : Nat) → Cube (bits r) → ℝ
  | 0, _ => 1
  | r+1, (b,c,x) => (if b && c then -1 else 1) * bent r x

theorem walsh_scale (n : Nat) (k : ℝ) (f : Cube n → ℝ) (a : Cube n) :
    walsh n (fun x => k*f x) a = k * walsh n f a := by
  induction n with
  | zero => rfl
  | succ n ih =>
    obtain ⟨b,a⟩ := a
    cases b <;> simp only [walsh, Bool.false_eq_true, ite_false, ite_true]
      <;> rw [ih, ih] <;> ring

theorem bent_transform (r : Nat) (a : Cube (bits r)) :
    walsh (bits r) (bent r) a = 2^r * bent r a := by
  induction r with
  | zero => simp [bits, walsh, bent]
  | succ r ih =>
    obtain ⟨b,c,a⟩ := a
    cases b <;> cases c <;>
      simp only [bits, bent, walsh, Bool.and_self, Bool.and_false, Bool.and_true,
        Bool.false_eq_true, ite_false, ite_true,
        walsh_scale, ih, pow_succ] <;> ring

theorem walsh_spike (n : Nat) (a : Cube n) : walsh n (spike n) a = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    obtain ⟨b,a⟩ := a
    have hz : walsh n (fun _ => 0) a = 0 := by
      have e := walsh_scale n 0 (fun _ => 1) a
      simpa only [zero_mul] using e
    cases b <;> simp only [walsh, spike, Bool.false_eq_true, ite_true, ite_false, hz, ih,
      sub_zero, add_zero]

theorem walsh_one (n : Nat) (a : Cube n) :
    walsh n (fun _ => 1) a = 2^n * spike n a := by
  have e := inversion n (spike n) a
  have h : walsh n (spike n) = fun _ => 1 := funext (walsh_spike n)
  rwa [h] at e

/-- Zero bias at every nontrivial frequency forces the uniform probability at every point. -/
theorem uniform_rigidity (n : Nat) (p : Cube n → ℝ) (hnorm : total n p = 1)
    (hflat : ∀ a, a ≠ zero n → walsh n p a = 0) (x : Cube n) : 2^n * p x = 1 := by
  have eqspike : walsh n p = spike n := by
    funext a
    by_cases h : a = zero n
    · subst a; rw [walsh_at_zero, hnorm, spike_zero]
    · rw [hflat _ h, spike_off _ _ h]
  rw [← inversion, eqspike, walsh_spike]

/-- On interleaved bits this equals (-1)^(u·v), where u and v contain
the first and second bit of each pair. The sign s=+1 or -1 selects a level. -/
noncomputable def level (r : Nat) (s : ℝ) (x : Cube (bits r)) : ℝ := (1 + s * bent r x) / 2

theorem bits_eq (r : Nat) : bits r = 2*r := by
  induction r with
  | zero => rfl
  | succ r ih => simp [bits, ih, Nat.mul_succ]

theorem bent_sign (r : Nat) (x : Cube (bits r)) : bent r x = 1 ∨ bent r x = -1 := by
  induction r with
  | zero => exact Or.inl rfl
  | succ r ih =>
    obtain ⟨b,c,a⟩ := x
    rcases ih a with h | h <;> cases b <;> cases c <;> simp [bent, h]

theorem bent_at_zero (r : Nat) : bent r (zero (bits r)) = 1 := by
  induction r with
  | zero => rfl
  | succ r ih => simpa [bits, zero, bent] using ih

theorem level_is_indicator (r : Nat) (s : ℝ) (hs : s = 1 ∨ s = -1) (x : Cube (bits r)) :
    level r s x = 0 ∨ level r s x = 1 := by
  rcases hs with rfl | rfl <;> rcases bent_sign r x with h | h <;> norm_num [level, h]

theorem level_transform (r : Nat) (s : ℝ) (a : Cube (bits r)) :
    walsh (bits r) (level r s) a = (2^(bits r)*spike (bits r) a + s*2^r*bent r a)/2 := by
  have h : level r s = fun x => (1/2:ℝ)*(1 + s*bent r x) := by funext x; unfold level; ring
  rw [h, walsh_scale, walsh_add, walsh_scale, walsh_one, bent_transform]
  ring

theorem level_count (r : Nat) (s : ℝ) : total (bits r) (level r s) = (2^(2*r)+s*2^r)/2 := by
  rw [← walsh_at_zero, level_transform, spike_zero, bent_at_zero, bits_eq]
  ring

theorem level_off_zero (r : Nat) (s : ℝ) (hs : s = 1 ∨ s = -1) (a : Cube (bits r))
    (ha : a ≠ zero (bits r)) : (walsh (bits r) (level r s) a)^2 = ((2:ℝ)^r/2)^2 := by
  rw [level_transform, spike_off _ _ ha]
  rcases hs with rfl | rfl <;> rcases bent_sign r a with h | h <;> rw [h] <;> ring

/-- For the complete graph, an indexed stabilizer product D can be measured with X at S and
Z elsewhere iff D lies inside S and every vertex of S sees an even number of neighbors in D. -/
def compatible {V : Type} [DecidableEq V] (S D : Finset V) : Prop :=
  D ⊆ S ∧ ∀ i ∈ S, (D.erase i).card % 2 = 0

theorem compatible_iff {V : Type} [DecidableEq V] (S D : Finset V) :
    compatible S D ↔ D = ∅ ∨ (D = S ∧ S.card % 2 = 1) := by
  constructor
  · intro ⟨hsub, hpar⟩
    by_cases h : D = ∅
    · exact Or.inl h
    · obtain ⟨i, hi⟩ := Finset.nonempty_iff_ne_empty.mpr h
      have h0 := hpar i (hsub hi)
      have hpos := Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr h)
      rw [Finset.card_erase_of_mem hi] at h0
      have h1 : D.card % 2 = 1 := by omega
      have eq : D = S := Finset.Subset.antisymm hsub (by
        intro j hj
        by_contra hn
        have hbad := hpar j hj
        rw [Finset.erase_eq_of_notMem hn] at hbad
        omega)
      exact Or.inr ⟨eq, eq ▸ h1⟩
  · rintro (rfl | ⟨rfl, h⟩)
    · simp [compatible]
    · refine ⟨fun _ h => h, ?_⟩
      intro i hi
      rw [Finset.card_erase_of_mem hi]
      omega

#print axioms compatible_iff
#print axioms inversion
#print axioms parseval
#print axioms budget_bound
#print axioms uniform_rigidity
#print axioms bent_transform
#print axioms level_is_indicator
#print axioms level_count
#print axioms level_off_zero

end CompleteGraphXZ
