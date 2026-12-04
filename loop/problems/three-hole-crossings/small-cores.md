# A finite weighted theorem and an eight-edge obstruction

**Working theorem.** Every prescribed three-boundary input with at most seven original edges has equal pair and point crossing numbers for all positive integer edge weights. The weights can be arbitrarily large. This is a computer-assisted partial result on the selected conjecture. The infinite two-tube family has a [separate written proof](two-tubes.md). The program treats arbitrary cyclic orders when all three tube types occur.

## Which finite problem suffices

For two matching edges in one tube, let $u,v$ be their shift differences at the two ends, each corrected by the endpoint-order bit of Observation 20. The tripod multiplicity is

$$
m(u,v)=\min(|u|+|v-1|,|u-1|+|v|)
=\max(|u+v-1|,|u-v|-1).
$$

The last identity uses integrality. It makes a cap $m\le k$ equivalent to two absolute-value inequalities. A mixed pair at its shared hole has multiplicity $|d-1|$ with the incoming edge first. A **protected set** lists pairs required to be disjoint. Feasibility is downward closed. Every drawing admits a tripod representative preserving all its protected pairs by Lemma 18. [Source formulas](https://arxiv.org/html/2612.05732v1#A2.SS1)

At each hole replace occupied shifts by their ranks, starting at zero. A nonzero integer difference keeps its sign and shrinks toward zero without reaching zero. For any order/port correction in $\{-1,0,1\}$, the absolute corrected difference can only decrease. Taking the sum for each choice of port order, then its minimum, proves the same for $m$. Thus a hole of degree $d$ requires shifts only in $\{0,\ldots,d-1\}$, both with and without a cap. One can translate the minimum to zero. The [Lean arithmetic check](lean/TripodArithmetic.lean) covers the corrected term, the same-tube formula and both cap inequalities. To apply its rank lemma, extend the finite sorted list of occupied integers after its final entry in unit steps.

Suppose a weighted matching has a tripod drawing of multiplicity at most three whose pair cost is as low as the unrestricted optimum. Expand each edge $e$ to $w_e$ parallel unit strands, putting the corresponding endpoints consecutively in opposite orders. Assign each strand the shifts of its parent. Observation 20 gives exactly the original multiplicity between strands of different bundles and zero within a bundle. Theorem 17 now provides a simple unit drawing for the expanded matching at no greater pair cost. Pick one uniform random representative of each bundle independently. The *expected weighted point cost* equals the sum of inter-bundle crossings of the simple drawing. Some choice therefore has point cost at most the original weighted pair optimum. The reverse inequality is immediate. Shared vertices split at the start in their actual boundary incidence order and merge at the end by crossing-free fans. This reasoning uses only bounded tripod drawings for Theorem 17. [Theorem 17](https://arxiv.org/html/2612.05732v1#S6)

## The exhaustive comparison

The [C++17 checker](finite_support.cpp) enumerates a hole's rank-bounded assignments and records its protected mixed pairs and corrected differences for same-tube pairs. It joins the three local tables by Observation 20. For unrestricted enumeration only corrected differences 0 and 1 can allow a disjoint same-tube pair. The cap-three table keeps the actual differences. At fixed endpoint profiles a local option protecting a superset dominates any subset. Taking the downward closure of the complete cap-three table therefore tests exactly which protected sets it can realize.

At boundary $U$ enumerate cyclic two-color words up to rotation and name the edges in the two tubes in order of appearance. At $W$ start at the first already named $WU$ edge and name the previously unnamed $VW$ edges in order of appearance. At $V$ rotate to the first $UV$ edge and enumerate all remaining permutations. This covers all inputs, with some duplicates when a cyclic color word has rotational symmetry. Hole permutations allow the tube sizes to be sorted. All instances of at most seven edges with three occupied tubes embed in one of the displayed seven-edge signatures by adding edges. Equivalently, pad a pair-optimal drawing by new edges of weight tending to zero, use homogeneity to clear denominators, and restrict an optimal point drawing of the padded instance. Both minima on the original instance are then equal. With integer original costs, a sufficiently small positive rational padding weight suffices. The two-tube formula handles the remaining signatures.

| Edges per tube | Layouts after relabeling | Layouts needing an exchange | Maximal protected sets needing an exchange |
|---|---:|---:|---:|
| 5, 1, 1 | 120 | 25 | 54 |
| 4, 2, 1 | 120 | 10 | 25 |
| 3, 3, 1 | 120 | 1 | 10 |
| 3, 2, 2 | 144 | 15 | 26 |
| **Total** | **504** | **51** | **115** |

For each of those 115 sets the program finds two cap-three alternatives. Each alternative can lose old protections only at a single pivot $i$. At that pivot list the weights of neighbors newly protected minus the weights of neighbors losing protection. This gives a linear form $L_i(w)$. Its total protected-weight gain is at least $w_i L_i(w)$, since new protections elsewhere only help. The selected two forms sum to a coefficientwise nonnegative vector. At least one therefore has nonnegative value at every choice of positive weights. Smaller feasible protected sets inherit a certificate from a maximal superset. This is where the factorized cost $w_iw_j$ enters. No sampling of weights is needed.

An independent implementation also compared unrestricted supports directly with *simple* supports for the nontrivial layouts, using integer polynomial certificates. It used the degree-two annular reduction for the $(5,1,1)$ signature. The four complete cap-three reproductions above are the portable check included here.

## The first failed extension

For eight edges use $UV=\{0,1,2,3\},VW=\{4,5,6\},WU=\{7\}$, with clockwise orders $U=(0,1,2,3,7),V=(0,1,2,3,4,5,6),W=(7,4,5,6)$. Give the shifts in those orders. The first row supplies an unrestricted drawing. Each remaining row gives a cap-three alternative.

| Drawing | U | V | W | Largest multiplicity |
|---|---|---|---|---:|
| Original | 01000 | 3301234 | 0000 | 5 |
| 1 | 01000 | 1101212 | 0000 | 3 |
| 2 | 00000 | 2201233 | 0000 | 3 |
| 3 | 01000 | 1100012 | 0000 | 3 |
| 4 | 01000 | 1101232 | 0000 | 3 |

The old protected set has mask 258353249, with bit zero for pair (0,1) and the remaining pairs in lexicographic order. It is unattainable under cap three. The two-pivot test above also fails on this set. Four checked alternatives still rule out a strict weighted advantage for this support.

Write $A=w_0+w_1,b=w_2,c=w_3,d=w_4,e=w_5,f=w_6$. The four changes in *crossing cost* read directly from the rows are $de-Ad-be-cf$, $w_0w_1+ef-Ae-w_1w_7-df$, $c(b+d)-(b+c)e$, and $ef-Ad-cf$. If the first and fourth were positive, then $e>A$ and $e>c$. Positivity of the third would force $d>e$. The second would then be negative. Thus at least one row is as cheap as the original for every positive weight vector. Lean checks the five rows against Observation 20 and proves the four-way inequality for every natural weight vector. [EightEdge.lean](lean/EightEdge.lean)

There is also a local descent from the original row. Use potential $E=\sum_{e<f}\max(0,m_{ef}-3)$, initially 4. At $V$, raising edge 2 by one changes cost by $w_2(w_3-w_4)$ and lowers $E$ to 2. Raising edges 2, 3 and 4 by one changes cost by $w_5(w_4-w_3)-w_4w_6$ and lowers $E$ to 1. One of these two local steps is available at every positive weight vector. A general descent theorem must also account for all outside incidences when the pattern is embedded in a larger graph.

The finite checker also verifies the *whole displayed eight-edge layout*. Among 360 maximal protected sets missed by the cap-three search, 357 have the two-pivot certificate. For the other three it tests every ordering of the eight weights. On each order write every weight as the sum of its nonnegative successive increments. A candidate with at least as large a coefficient for each quadratic monomial in its total protected weight covers that entire order. Each of the 40,320 orders has a cap-three witness for each of the three targets. This last result concerns one eight-edge layout.

For the original shift row the descent can actually finish within three unit shifts of subsets at $V$. If $w_3\le w_4$, start by raising edge 2. When $w_4\le w_5$, raise 2 again and finally 3. The last two changes are $w_2(w_4-w_5)$ and $w_3(w_4-w_5)$. When $w_4>w_5$, instead raise $\{2,3,4,5\}$ in the second step, changing cost by $w_6(w_5-w_4)-(w_0+w_1)w_5$. If $w_3>w_4$, start by raising $\{2,3,4\}$. Now raise 2 when $w_3\le w_4+w_5$, or raise $\{2,3,4,5\}$ otherwise. The respective costs change by $w_2(w_3-w_4-w_5)$ and $w_6(w_4+w_5-w_3)-(w_0+w_1)(w_4+w_5)$. Every branch ends at zero excess. Lean checks the crossing changes and the decrease of excess in `descentTree`.
