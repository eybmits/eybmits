import Std

/-!
# From a syndrome collision to a short kernel word

`Word n` is a binary word of length `n`. A linear syndrome map preserves
bitwise XOR. If two distinct words in the radius-`w` ball about zero share
a syndrome, their XOR is a nonzero kernel word of weight at most `2 * w`.
-/

namespace ProofsInPassing

inductive Word : Nat → Type where
  | nil : Word 0
  | cons : Bool → Word n → Word (n + 1)

namespace Word

def zero : (n : Nat) → Word n
  | 0 => .nil
  | n + 1 => .cons false (zero n)

def add : Word n → Word n → Word n
  | .nil, .nil => .nil
  | .cons a x, .cons b y => .cons (Bool.xor a b) (add x y)

def weight : Word n → Nat
  | .nil => 0
  | .cons b x => (if b then 1 else 0) + weight x

theorem add_eq_zero_iff (x y : Word n) : add x y = zero n ↔ x = y := by
  induction x with
  | nil => cases y; simp [add, zero]
  | cons a x ih =>
    cases y with
    | cons b y =>
      cases a <;> cases b <;> simp [add, zero, ih]

theorem weight_add_le (x y : Word n) : weight (add x y) ≤ weight x + weight y := by
  induction x with
  | nil => cases y; simp [add, weight]
  | cons a x ih =>
    cases y with
    | cons b y =>
      have tailBound := ih y
      cases a <;> cases b <;> simp [add, weight] <;> omega

/-- The witness conversion used in the binary Hamming-bound search problem. -/
theorem shortKernelWord (syndrome : Word n → Word r)
    (linear : ∀ a b, syndrome (add a b) = add (syndrome a) (syndrome b))
    (x y : Word n) (distinct : x ≠ y) (collision : syndrome x = syndrome y)
    (hx : weight x ≤ w) (hy : weight y ≤ w) :
    ∃ z : Word n, z ≠ zero n ∧ syndrome z = zero r ∧ weight z ≤ 2 * w := by
  refine ⟨add x y, ?_, ?_, ?_⟩
  · exact fun hz => distinct ((add_eq_zero_iff x y).mp hz)
  · rw [linear, collision]
    exact (add_eq_zero_iff _ _).mpr rfl
  · have bound := weight_add_le x y
    omega

end Word
end ProofsInPassing

#print axioms ProofsInPassing.Word.shortKernelWord
