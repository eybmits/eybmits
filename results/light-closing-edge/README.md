# Adding one edge to a three-hole drawing

Draw a weighted graph between three boundary circles, keeping the vertices in their prescribed cyclic orders. Initially all edges run from the first circle to one of the other two. Now add one **closing edge** between those other circles. Can a drawing save money by making the same two edges cross several times, if it only pays once for that pair?

**A sufficiently light closing edge preserves equality of the two minima.** This holds for arbitrarily many old edges, arbitrary boundary orders and shared vertices. The previous two-tube result covered the graph before the closing edge was added. This theorem gives a family with all three boundary pairs occupied. For matchings, a polynomial-time test also certifies some intermediate weights. The unrestricted three-hole conjecture remains open. [Proof (PDF)](proof.pdf) · [LaTeX source](proof.tex) · [Two-tube result](../two-tube-crossings/) · [Original conjecture, §6](https://arxiv.org/html/2612.05732v1#S6)

## What “sufficiently light” means

Color the old edges red or blue according to their destination. Let $W$ be their total weight and let $g$ be the greatest common divisor of the products $w_a w_c$ over a red edge $a$ and a blue edge $c$. Both colors must occur. With positive integer weights, the conclusion holds whenever the closing edge has weight $\lambda$ satisfying $\lambda W\le g$. For any fixed old instance, scaling up its old weights makes this condition hold for any fixed closing weight. Shared vertices are handled by splitting each vertex into consecutive incidences and minimizing over compatible orders.

The stronger test applies to **matchings**. Let $F$ be the old optimum and $M$ the least cost of crossings between red and blue edges. We compute $T(\lambda)$, the best total cost subject to keeping those old red-blue crossing pairs at cost $M$. A simple drawing attains that value. If $T(\lambda)\le F+g$, it is also the exact unrestricted optimum. Any drawing that raises the old mixed cost must spend at least $g$ extra on that part alone.

## Why the test matters

In the nine-edge example, the old optimum is **1381**. Keeping the old drawing optimal while adding the closing edge costs at least **1491** in total. Keeping the new edge completely free of crossings costs **1479**. The best solution spends **1387** on the old edges, then crosses the new edge with just one old edge of weight four. The closing edge weighs 22, so the total is **1475**. This passes the unrestricted certificate threshold of **1481**. [Example input and certificate](checks/balanced-intermediate-witness.json)

The proof uses the equality case of the two-tube bound. Whenever the red-blue cost is minimal, one old edge avoids every edge of the opposite color. Cutting the boundary order there produces two annular calculations. At a tie, each affected edge can choose either of two shifts. A weighted averaging argument shows that these choices admit an optimum with at most one crossing per pair. The resulting integer optimization can be evaluated by minimum cuts. The source paper already computes the minimum cost of crossing **points** on three holes. The certificate proves when a drawing counted by crossing **pairs** cannot do better. [Gutowski et al., Theorem 4](https://arxiv.org/html/2612.05732v1#Thmtheorem4) · [Their earlier untangling theorem](https://arxiv.org/html/2612.05732v1#Thmtheorem17)

## Reproduce the result

Run these commands from this result directory with Python 3 and the pinned Lean toolchain. Both use their standard libraries.

```sh
python3 checks/interval_certificate.py checks/balanced-intermediate-witness.json
python3 checks/verify_interval_wing.py
(cd lean && lean IntervalPivot.lean && lean Clamp.lean)
```

Lean verifies the local integer inequalities for the averaging step, including the paired cost changes, and the clamping identity that recovers within-color crossing counts. The geometric reduction, the summation over all pivots and the reduction to minimum cuts are proved in the PDF. The independent Python checker reconstructs the nine-edge drawing and exhaustively checks small tripod instances. [Pivot lemmas](lean/IntervalPivot.lean) · [Clamping lemma](lean/Clamp.lean) · [Reference checker](checks/verify_interval_wing.py)

The note was developed in an AI-assisted research session. The literature comparison on 4 December 2026 used the three-hole conjecture and its annular predecessor. The new statement concerns the closing edge and the conditions under which the unrestricted pair optimum can be certified. [Gutowski et al.](https://arxiv.org/abs/2612.05732v1) · [Pelsmajer, Schaefer and Štefankovič](https://www.cs.rochester.edu/~stefanko/Publications-new/J16.pdf)
