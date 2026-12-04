# A protected path can force arbitrarily many crossings on one pair

## Convention

Fix the tripod feet and the cyclic ordering of the three holes U,V,W. For distinct endpoints at V write I for an edge from U to V and O for an edge from V to W. Write the linear endpoint order from the foot as <. Observation 20 of [Gutowski et al., Appendix B.1](https://arxiv.org/html/2612.05732v1#A2.SS1) gives

    cr(I,O) = |δ(O) − δ(I) − [I < O]|.

Here δ denotes the shift at V. The other two holes do not enter this mixed-pair formula.

## Construction

Fix k ≥ 2. Take k+1 incoming edges I₀,…,Iₖ and k+1 outgoing edges O₀,…,Oₖ, all with distinct vertices. Use the order

    I₀, O₀, I₁, O₁, …, Iₖ, Oₖ

at V. The orders of the other endpoint sets are arbitrary. Protect the k+1 pairs (Iⱼ,Oⱼ) and the k pairs (Iⱼ₊₁,Oⱼ). A protected pair must be disjoint.

All these requirements can be met simultaneously. Assign δ(Iⱼ)=j, δ(Oⱼ)=j+1 at V and zero at the other two holes. The mixed-pair formula gives zero for every protected pair.

Conversely, in every tripod assignment preserving those pairs, the first family requires δ(Oⱼ)=δ(Iⱼ)+1 and the second requires δ(Oⱼ)=δ(Iⱼ₊₁). Thus δ(Oₖ)−δ(I₀)=k+1 and the end-pair (I₀,Oₖ) crosses exactly k times. By Lemma 18(i),(ii), straightening any drawing into tripod form preserves all its disjoint pairs and never increases the number of crossings of a pair in different tubes. Every drawing respecting the protected pairs therefore has at least k crossings between I₀ and Oₖ.

At k=4 the example has ten edges, nine protected pairs and a pair forced to cross at least four times. No absolute upper bound on the pair multiplicity can hold with the entire original noncrossing set protected. The same holds for some inclusion-maximal feasible protected set, by extending the finite path constraints to maximality. This is compatible with Theorem 17, whose hypothesis already bounds the multiplicities of its input drawing.

## Implication for crossing penalties

The path distinguishes arbitrary pair penalties from weights on single edges. Set the penalty of a protected pair to W = binom(2k+2,2)+k and every other pair to 1. The constructed drawing has total pair cost at most binom(2k+2,2). Any drawing violating a protected constraint has ordinary crossing cost at least W. In a drawing preserving them all, the forced pair alone contributes at least k−1 beyond that drawing's pair cost. Thus the minimum ordinary cost exceeds the minimum pair cost by at least k−1.

The paper assumes each pair cost has the form wₑw_f. The heavy-path argument uses a different model. For b ≥ a+2 the disjoint diagonal pairs IₐOₐ and I_bO_b and the two forced crossing chords IₐO_b and I_bOₐ satisfy the identity

    (w_Ia w_Oa)(w_Ib w_Ob) = (w_Ia w_Ob)(w_Ib w_Oa).

Consequently at least one of these unavoidable chords costs at least the cheaper of the two diagonal pairs. A proof for the conjectured model may have to replace some currently protected pairs. A global weighted separation would have to compare full optima under factorable weights.

## Literature boundary

The cited paper itself constructs obstructions to its averaging moves in Appendix B.3. Its Lemma 18 and Observation 20 immediately imply the path calculation. This is an internal obstruction to a proposed proof strategy; it does not claim priority, settle the stated conjecture, or earn a result/impact score.
