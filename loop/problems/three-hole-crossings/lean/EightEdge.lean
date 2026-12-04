import Std

/-! The fixed (4,3,1) matching in small-cores.md. Unused incidence coordinates
are never read. Endpoints are numbered 0 through 7 in the three input orders. -/
namespace EightEdge

abbrev Drawing := List (List Int)
abbrev Pair := Nat × Nat

def orders : List (List Nat) := [[0,1,2,3,7],[0,1,2,3,4,5,6],[7,4,5,6]]
def tube (e : Nat) : Nat := if e<4 then 0 else if e<7 then 1 else 2
def corrected (x : Drawing) (h e f : Nat) : Int :=
  let row := orders[h]!
  let i := row.idxOf e
  let j := row.idxOf f
  x[h]![j]! - x[h]![i]! + (if j<i then 1 else 0)

def multiplicity (x : Drawing) (p : Pair) : Nat :=
  let (e,f) := p
  let a := tube e
  let b := tube f
  if a=b then
    let u := corrected x a e f
    let v := corrected x ((a+1)%3) e f
    min (u.natAbs+(v-1).natAbs) ((u-1).natAbs+v.natAbs)
  else if (a+1)%3=b then (corrected x b e f-1).natAbs
  else (corrected x a f e-1).natAbs

def pairs : List Pair :=
  (List.range 8).flatMap fun i => ((List.range 8).filter (i<·)).map (i,·)

def original : Drawing := [[0,1,0,0,0],[3,3,0,1,2,3,4],[0,0,0,0]]
def alternatives : List Drawing :=
  [[[0,1,0,0,0],[1,1,0,1,2,1,2],[0,0,0,0]],
   [[0,0,0,0,0],[2,2,0,1,2,3,3],[0,0,0,0]],
   [[0,1,0,0,0],[1,1,0,0,0,1,2],[0,0,0,0]],
   [[0,1,0,0,0],[1,1,0,1,2,3,2],[0,0,0,0]]]

def added (x y : Drawing) : List Pair :=
  pairs.filter fun p => multiplicity x p == 0 && multiplicity y p != 0
def largest (x : Drawing) : Nat := (pairs.map (multiplicity x)).foldl max 0
def excess (x : Drawing) : Nat := (pairs.map (fun p => multiplicity x p-3)).sum

set_option maxRecDepth 8192 in
theorem rows :
    largest original = 5 ∧ alternatives.map largest = [3,3,3,3] ∧
    alternatives.map (added original) =
      [[(4,5)],[(0,1),(5,6)],[(2,3),(3,4)],[(5,6)]] ∧
    alternatives.map (fun x => added x original) =
      [[(0,4),(1,4),(2,5),(3,6)],[(0,5),(1,5),(1,7),(4,6)],
       [(2,5),(3,5)],[(0,4),(1,4),(3,6)]] := by decide

theorem oneChoice (a z b c d e f g : Nat) :
    d*e ≤ (a+z)*d+b*e+c*f ∨
    a*z+e*f ≤ (a+z)*e+z*g+d*f ∨
    b*c+c*d ≤ b*e+c*e ∨
    e*f ≤ (a+z)*d+c*f := by
  by_cases h : e ≤ a+z
  · have gain := Nat.mul_le_mul_right d h
    rw [Nat.mul_comm e d] at gain
    exact Or.inl (by omega)
  by_cases j : e ≤ c
  · have gain := Nat.mul_le_mul_right f j
    exact Or.inr (Or.inr (Or.inr (by omega)))
  by_cases k : d ≤ e
  · have l := Nat.mul_le_mul_left b (show c ≤ e by omega)
    have r := Nat.mul_le_mul_left c k
    exact Or.inr (Or.inr (Or.inl (by omega)))
  · have l : a*z ≤ (a+z)*e := Nat.mul_le_mul (by omega) (by omega)
    have r := Nat.mul_le_mul_right f (show e ≤ d by omega)
    exact Or.inr (Or.inl (by omega))

def localMoves : List Drawing :=
  [[[0,1,0,0,0],[3,3,1,1,2,3,4],[0,0,0,0]],
   [[0,1,0,0,0],[3,3,1,2,3,3,4],[0,0,0,0]]]

set_option maxRecDepth 8192 in
theorem localRows :
    excess original = 4 ∧ localMoves.map excess = [2,1] ∧
    localMoves.map (added original) = [[(2,3)],[(4,5)]] ∧
    localMoves.map (fun x => added x original) = [[(2,4)],[(3,5),(4,6)]] := by decide

def raiseAtV (x : Drawing) (edges : List Nat) : Drawing :=
  x.set 1 ((List.range 7).map fun i => x[1]![i]! + if edges.contains i then 1 else 0)

def descents : List (Drawing × Drawing) :=
  let left := raiseAtV original [2]
  let right := raiseAtV original [2,3,4]
  let twice := raiseAtV left [2]
  [(left, twice), (left,raiseAtV left [2,3,4,5]), (twice,raiseAtV twice [3]),
   (right,raiseAtV right [2]), (right,raiseAtV right [2,3,4,5])]

set_option maxRecDepth 8192 in
theorem descentTree :
    descents.map (fun (x,y) => (excess x,excess y)) = [(2,1),(2,0),(1,0),(1,0),(1,0)] ∧
    descents.map (fun (x,y) => added x y) =
      [[(2,4)],[(5,6)],[(3,4)],[(2,3)],[(4,6),(5,6)]] ∧
    descents.map (fun (x,y) => added y x) =
      [[(2,5)],[(0,5),(1,5),(4,6)],[(3,5)],[(2,4),(2,5)],
       [(0,4),(0,5),(1,4),(1,5),(3,6)]] := by decide

#print axioms descentTree
#print axioms rows
#print axioms oneChoice
#print axioms localRows
end EightEdge
