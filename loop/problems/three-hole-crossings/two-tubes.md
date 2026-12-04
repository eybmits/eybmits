# An exact formula when one boundary pair carries no edges

Consider a sphere with three open disks removed. Vertices lie on the three boundary circles in prescribed cyclic orders. Each crossing of two edges of weights $w_e,w_f$ costs $w_e w_f$. Write $\mathrm{pcr}$ for the minimum when a pair pays once, and $\mathrm{cr}$ for the minimum when it pays at every crossing.

**Working theorem.** Suppose all edges go from a common boundary $H$ to one of the other two boundaries. The two minima coincide for all positive integer weights and all three prescribed cyclic orders. The remote endpoints may have arbitrary orders. We give an exact formula for a matching, then recover the shared-vertex case. This is a restriction of the conjecture in §6 of the source. [Gutowski, Jilg, Rutter and Wolff, Theorems 2, 4 and 17](https://arxiv.org/html/2612.05732v1#S6)

## The three terms

Call the outgoing tube at $H$ red and the incoming tube blue in the source's cyclic labelling. Write $A_R,A_B$ for the two individual weighted annulus crossing numbers on the restricted endpoint orders. The source's annulus theorem identifies each with its pair crossing number. Let $L=\sum_{a\text{ red}}w_a$. From a fixed boundary gap, read clockwise and assign each blue end $c$ the cumulative red weight $t_c$ passed, taken modulo $L$. For a nonempty red and blue class, let $d_L$ be shorter-arc distance on a circle of circumference $L$. Then

$$
\mathrm{pcr}=\mathrm{cr}
=A_R+A_B+\min_{r\in\mathbb R/L\mathbb Z}\sum_{c\text{ blue}}w_c d_L(t_c,r).
$$

A single occupied tube reduces directly to the annulus. The formula requires two annulus optimizations and a scan of the blue demand positions. A direct scan takes quadratic time in the number of ends, apart from the two annulus computations.

## Why every drawing pays the median term

Take any matching drawing and pass to the source's tripod drawing. Lemma 18 preserves every originally disjoint pair. At the common hole the number of intersections of an incoming blue edge $c$ and an outgoing red edge $a$ is

$$
|\delta_a-\delta_c-[c\text{ precedes }a]|.
$$

Give each red unit of weight sign $+1$ for an even shift and $-1$ for an odd shift. Let $S(t)$ be the signed prefix mass, interpolating linearly across each red edge's weight interval. Set $X(t)=2S(t)-S(L)$. For a blue endpoint at $t$, parity already forces a cost of at least $(L-|X(t)|)/2$ in red weights. Indeed, an even blue shift conflicts with odd units in the prefix and even units in the suffix. An odd shift exchanges the two groups. Their masses sum to $L$ and their difference has magnitude $|X(t)|$. [Observation 20](https://arxiv.org/html/2612.05732v1#A2.SS1)

The function $X$ is 2-Lipschitz and $X(0)=-X(L)$. Extend it by $X(t+L)=-X(t)$. It has a zero $s$ and vanishes at every $s+kL$. Thus $|X(t)|\le2d_L(t,s)$. Taking the antipode $r=s+L/2$ gives $(L-|X(t)|)/2\ge d_L(t,r)$ simultaneously for every blue endpoint. Multiplying by the blue weights and summing proves the mixed lower bound. Independently, deleting the other color and filling its remote hole gives the corresponding annulus lower bound for each same-color contribution. The three terms count disjoint sets of pairs.

For integer weights, doubling the positions turns the interpolation into an integer walk with unit steps. Lean checks the simultaneous distance bound for every sign sequence, prefix and incoming parity in [CircularParity.lean](lean/CircularParity.lean), theorem `mixedParityBound`.

## A drawing attaining all three terms

A minimizing $r$ occurs at a blue demand position. Between successive demand positions each distance function is concave, since its only possible interior corner is a downward corner at the antipode. The sum takes its minimum on such a closed interval at an endpoint. Move the starting gap to a minimizer. Assign shift zero to every red edge, and assign blue edge $c$ shift $-1$ if $t_c\le L/2$, or zero otherwise. The mixed-pair formula now charges exactly the lighter prefix or suffix, with at most one crossing per pair.

Draw the two colors in their two port blocks at $H$. Within a block use decreasing shift, with ties in boundary order. The red sequence is unchanged. The blue sequence is a cyclic rotation, since the $-1$ entries precede all zero entries on the boundary. For a blue pair the corrected shift is 0 or 1, so the two spirals in their preferred port order are disjoint. Thus each color reaches its own tube as an internally disjoint family in its original *cyclic* order.

Carry each block down its strip in parallel. At its far boundary collar place a simple optimal annulus drawing of that color between the arriving ports and the given endpoints. The opposite sides of the strip have reverse boundary readings, exactly as for parallel arcs in the collar of an annulus. Equivalently, on restricting to one color, its central spirals and strip give a crossing-free identification with the original marked boundary up to cyclic rotation. The far collars are disjoint. All same-color crossings now occur in their respective collar, and all mixed crossings occur at $H$.

For a shared boundary vertex, split its incidences into consecutive endpoints in the order of the arcs in a small crossing-free half-disk of a pair-optimal drawing. Conversely, merge any such block with a disjoint fan. Both operations preserve interior crossings. This proves equality for general graphs and gives the minimum of the matching formula over compatible refinements, using the *same* refinement in all three terms.

## Checks and the boundary of the argument

The [independent integer checker](check_two_tubes.py) compares the formula with the full tripod objectives on 47 small cases. It uses rank compression for the pair objective and the fixed-foot ternary domain of Lemma 26 for points. The geometric collar construction and the annulus theorem are written parts of the proof. The Lean file covers its parity lower bound.

With all three tubes active the analogous sum of six separate minima can be strictly low. Take unit edges $a_0,a_1:UV$, $b:VW$, $c:WU$, in clockwise orders $U=(a_0,a_1,c), V=(a_0,a_1,b), W=(b,c)$. All six separate minima vanish. If all mixed pairs were disjoint, the shifts of $a_0,a_1$ would agree at both ends. Their corrected differences would be $(0,0)$, forcing an intersection. Conversely shifts $(0,1,0),(0,0,1),(0,1)$ in the displayed orders give just one crossing. This is the first place the two private collars in the construction cease to be independent.

Earlier work on complete tripartite-circle drawings separates pairs by edge type to count crossings in simple drawings. The parity bound here compares arbitrary pair drawings on a matching with prescribed orders. A priority claim would require further review. [Camacho et al., Journal of Graph Theory](https://doi.org/10.1002/jgt.22763)
