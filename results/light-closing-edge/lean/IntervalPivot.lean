import Std

/-! Arithmetic for source-style annular pivots with interval-valued zero sets.
    Topological reductions and the regrouping of the weighted sum are written proofs. -/
namespace IntervalPivot

/-- The nonnegative distance to the integer interval `[l,u]` when `l ≤ u`. -/
def dist (x l u : Int) : Int := max 0 (max (l-x) (x-u))

theorem dist_le (x l u m : Int) : dist x l u ≤ m ↔ 0 ≤ m ∧ l-m ≤ x ∧ x ≤ u+m := by
  unfold dist
  omega

theorem dist_zero (x l u : Int) : dist x l u = 0 ↔ l ≤ x ∧ x ≤ u := by
  unfold dist
  omega

theorem reflect (x l u : Int) : dist (-x) (-u) (-l) = dist x l u := by
  unfold dist
  omega

/-- The pivot e is at 0, f at k+upper(e,f), x at y. All distances in this
    statement are invariant under a common translation of the potentials. -/
theorem moved_partner_decreases (k b y c d g h : Int) (hk : 2 ≤ k)
    (triangle : d ≤ b+h+1)
    (ex : dist y c d ≤ k-1) (fx : dist (y-(k+b)) g h ≤ k) :
    dist (y-(k+b)+(k-1)) g h ≤ k-1 := by
  rw [dist_le] at *
  omega

/-- On moving e towards f, e becomes protected with x whenever f is
    protected with x and x is not another maximum partner of e. If e and f
    were both protected with x, invoking the same result in both directions
    proves that neither pivot can create a crossing in the triple. -/
theorem reciprocal_protection (k b y c d g h : Int)
    (triangle : c ≤ b+g+1)
    (ex : dist y c d ≤ k-1) (fx : dist (y-(k+b)) g h = 0) :
    dist (y-(k-1)) c d = 0 := by
  rw [dist_le] at ex
  rw [dist_zero] at fx ⊢
  omega

/-- Partners of a pivot e cannot occur on opposite sides in signed shift.
    The directed interval bounds close with one unit of slack. -/
theorem opposite_extrema_impossible (k a b t upperFG lowerFG : Int) (hk : 2 ≤ k)
    (span : t = (k+a)+(k+b)) (triangle : upperFG ≤ a+b+1)
    (bound : dist t lowerFG upperFG ≤ k) : False := by
  rw [dist_le] at bound
  omega

/-- The amount k-1 reduces an upper extremal gap to distance exactly one. -/
theorem pivot_near (k b l : Int) (valid : l ≤ b) : dist ((k+b)-(k-1)) l b = 1 := by
  unfold dist
  omega

def hit (x l u : Int) : Int := if l ≤ x ∧ x ≤ u then 0 else 1

/-- The entire paired contribution in the weighted averaging step. A zero
    term signifies that x moved along with the partner of the pivot. -/
theorem paired_changes (k b y c d g h : Int) (hk : 2 ≤ k)
    (td : d ≤ b+h+1) (tc : c ≤ b+g+1)
    (ex : dist y c d ≤ k) (fx : dist (y-(k+b)) g h ≤ k) :
    (if dist y c d = k then 0 else hit (y-b-1) g h - hit (y-k-b) g h) +
    (if dist (y-(k+b)) g h = k then 0 else hit (y-(k-1)) c d - hit y c d) ≤ 0 := by
  unfold dist hit at *
  repeat' split <;> omega

/-- One of the two order indicators in the ordinary annular target kernel. -/
theorem order_triangle (i j k : Int) :
    (if i < k then (1:Int) else 0) ≤ (if i < j then 1 else 0) + (if j < k then 1 else 0) := by
  repeat' split <;> omega

#print axioms moved_partner_decreases
#print axioms reciprocal_protection
#print axioms opposite_extrema_impossible
#print axioms pivot_near
#print axioms paired_changes
#print axioms order_triangle
end IntervalPivot
