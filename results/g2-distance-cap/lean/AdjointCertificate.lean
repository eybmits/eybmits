import Std

/-!
# Adjoint character arithmetic for finite subgroups of compact G₂

This file checks the class averages of the first four symmetric powers of
the supplied adjoint characters. The class sizes, square/cube power maps and
adjoint character values are extracted by `export.g` from GAP CTblLib 1.3.11.
The indices in the power maps start at zero. Values of the three exceptional
PSL₂(8) characters use u = ζ₉ + ζ₉⁻¹, in the basis 1, u, u².

For an adjoint trace a on g and b, c, d on g², g³, g⁴, Newton's identities
give the following factorial-scaled traces on the symmetric powers:
P₁ = a, P₂ = a²+b, P₃ = aP₂+2ba+2c, P₄ = aP₃+3bP₂+6ca+6d.
Averaging Pₖ therefore gives k! times the trivial-character multiplicity.
The code compares the sums before division. All equalities are checked by
the Lean kernel with `decide` and use only Lean's standard library.

The interpretation of the supplied class data as traces of the finite
subgroups, the classification of those subgroups, and Newton's identities
are mathematical inputs to this finite arithmetic certificate.
-/

namespace AdjointCertificate

set_option maxRecDepth 100000
set_option maxHeartbeats 8000000

/-- Coefficient vector of a + b u + c u², with u³ = 3u − 1. -/
structure Cubic where
  a : Int
  b : Int
  c : Int
  deriving DecidableEq, Inhabited, Repr

def scalar (i : Int) : Cubic := ⟨i, 0, 0⟩
instance (n : Nat) : OfNat Cubic n := ⟨scalar n⟩
instance : Neg Cubic := ⟨fun x => ⟨-x.a, -x.b, -x.c⟩⟩
instance : Add Cubic := ⟨fun x y => ⟨x.a + y.a, x.b + y.b, x.c + y.c⟩⟩
instance : Mul Cubic := ⟨fun x y =>
  let t3 := x.b * y.c + x.c * y.b
  let t4 := x.c * y.c
  ⟨x.a * y.a - t3, x.a * y.b + x.b * y.a + 3 * t3 - t4,
   x.a * y.c + x.b * y.b + x.c * y.a + 3 * t4⟩⟩

/-- Group data shared by all characters on the same table. -/
structure PowerData where
  sizes : List Nat
  square : List Nat
  cube : List Nat

/-- The factor k! is retained, so the computation needs only integers. -/
def scaledTrace (a b c d : Cubic) : List Cubic :=
  let p2 := a * a + b
  let p3 := a * p2 + 2 * b * a + 2 * c
  let p4 := a * p3 + 3 * b * p2 + 6 * c * a + 6 * d
  [a, p2, p3, p4]

/-- A total lookup. The length and range checks below ensure that every
lookup on data accepted by the certificate has an in-range index. -/
def atIndex {α : Type} (fallback : α) : List α → Nat → α
  | [], _ => fallback
  | x :: _, 0 => x
  | _ :: xs, n+1 => atIndex fallback xs n

def contribution (t : PowerData) (ad : List Cubic) (i : Nat) : List Cubic :=
  let sq := atIndex 0 t.square
  let tr := atIndex 0 ad
  (scaledTrace (tr i) (tr (sq i)) (tr (atIndex 0 t.cube i)) (tr (sq (sq i)))).map
    (fun z => scalar (Int.ofNat (atIndex 0 t.sizes i)) * z)

/-- Checks the array dimensions and every index before comparing the four
factorial-weighted class sums with the proposed invariant dimensions. -/
def check (t : PowerData) (ad : List Cubic) (order : Nat)
    (dimensions : List Nat) : Bool :=
  let n := t.sizes.length
  let lhs := (List.range n).foldl
    (fun acc i => List.zipWith (· + ·) acc (contribution t ad i)) [0, 0, 0, 0]
  let rhs := List.zipWith (fun f h => scalar ((order * f * h : Nat) : Int))
    [1, 2, 6, 24] dimensions
  n > 0 && t.sizes.head? == some 1 && ad.head? == some 14 &&
    ad.length == n && t.square.length == n && t.cube.length == n &&
    t.sizes.all (· > 0) && t.sizes.sum == order &&
    (t.square ++ t.cube).all (· < n) && dimensions.length == 4 && lhs == rhs

-- BEGIN CTblLib data, reproduced by export.g

def l27 : PowerData :=
  ⟨[ 1, 21, 56, 42, 24, 24 ],
   [ 0, 0, 2, 1, 4, 5 ],
   [ 0, 1, 0, 3, 5, 4 ]⟩

def l27Ad5 : List Cubic :=
  [14, -2, -1, 2, 0, 0]

def affine : PowerData :=
  ⟨[ 1, 7, 84, 42, 42, 224, 224, 168, 168, 192, 192 ],
   [ 0, 0, 0, 1, 1, 5, 5, 3, 4, 9, 10 ],
   [ 0, 1, 2, 3, 4, 0, 1, 7, 8, 10, 9 ]⟩

def affineAd7 : List Cubic :=
  [14, -2, -2, 2, 2, -1, 1, 0, 0, 0, 0]

def pgl27 : PowerData :=
  ⟨[ 1, 21, 56, 42, 48, 28, 56, 42, 42 ],
   [ 0, 0, 2, 1, 4, 0, 2, 3, 3 ],
   [ 0, 1, 0, 3, 4, 5, 5, 8, 7 ]⟩

def pgl27Ad7 : List Cubic :=
  [14, -2, -1, 2, 0, -2, 1, 0, 0]

def l28 : PowerData :=
  ⟨[ 1, 63, 56, 72, 72, 72, 56, 56, 56 ],
   [ 0, 0, 2, 4, 5, 3, 7, 8, 6 ],
   [ 0, 1, 0, 5, 3, 4, 2, 2, 2 ]⟩

def l28Ad3 : List Cubic :=
  [14, -2, -1, 0, 0, 0, ⟨-1, 1, 1⟩, ⟨1, -1, 0⟩, ⟨3, 0, -1⟩]

def l28Ad4 : List Cubic :=
  [14, -2, -1, 0, 0, 0, ⟨3, 0, -1⟩, ⟨-1, 1, 1⟩, ⟨1, -1, 0⟩]

def l28Ad5 : List Cubic :=
  [14, -2, -1, 0, 0, 0, ⟨1, -1, 0⟩, ⟨3, 0, -1⟩, ⟨-1, 1, 1⟩]

def l213 : PowerData :=
  ⟨[ 1, 91, 182, 182, 156, 156, 156, 84, 84 ],
   [ 0, 0, 2, 2, 5, 6, 4, 8, 7 ],
   [ 0, 1, 0, 1, 6, 4, 5, 7, 8 ]⟩

def l213Ad2 : List Cubic :=
  [14, -2, -1, 1, 0, 0, 0, 1, 1]

def u33 : PowerData :=
  ⟨[ 1, 63, 56, 672, 63, 63, 378, 504, 864, 864, 756, 756, 504, 504 ],
   [ 0, 0, 2, 3, 1, 1, 1, 2, 8, 9, 4, 5, 7, 7 ],
   [ 0, 1, 0, 0, 5, 4, 6, 1, 9, 8, 11, 10, 5, 4 ]⟩

def u33Ad3 : List Cubic :=
  [14, -2, 5, -1, 2, 2, 2, 1, 0, 0, 0, 0, -1, -1]

def g22 : PowerData :=
  ⟨[ 1, 63, 56, 672, 126, 378, 504, 1728, 1512, 1008, 252, 252, 2016, 1512, 1008, 1008 ],
   [ 0, 0, 2, 3, 1, 1, 2, 7, 4, 6, 0, 1, 3, 5, 6, 6 ],
   [ 0, 1, 0, 0, 4, 5, 1, 7, 8, 4, 10, 11, 10, 13, 11, 11 ]⟩

def g22Ad6 : List Cubic :=
  [14, -2, 5, -1, 2, 2, 1, 0, 0, -1, -2, 2, 1, 0, -1, -1]

-- END CTblLib data

/-- Rows in seven-group order. Duplicate adjoint characters on a group are
listed once. Subscripts in constant names are the indices of the degree-seven
characters in GAP's ordinary irreducible-character list for that table. -/
theorem character_averages :
    (check l27 l27Ad5 168 [0, 2, 3, 19] &&
     check affine affineAd7 1344 [0, 1, 0, 4] &&
     check pgl27 pgl27Ad7 336 [0, 2, 0, 13] &&
     check l28 l28Ad3 504 [0, 2, 0, 10] &&
     check l28 l28Ad4 504 [0, 2, 0, 10] &&
     check l28 l28Ad5 504 [0, 2, 0, 10] &&
     check l213 l213Ad2 1092 [0, 1, 0, 5] &&
     check u33 u33Ad3 6048 [0, 1, 1, 2] &&
     check g22 g22Ad6 12096 [0, 1, 0, 2]) = true := by
  decide

#print axioms character_averages

end AdjointCertificate
