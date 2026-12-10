# One-parameter families of submodules are pencils

Vladimir Konyshev asked whether a dimension bound determines the shape of the families of submodules of a finite-dimensional module. The answer is **yes**. If the submodules of each fixed dimension vary in at most one parameter, then every curve component is a full projective line in the Grassmannian’s natural Plücker embedding. Finitely many such lines and finitely many individual submodules cover the entire submodule lattice. This proves Conjecture 1 in the paper. [One-page proof](proof.pdf) · [Konyshev’s conjecture and the converse, §2](https://arxiv.org/html/2612.14763v1#S2)

## What a pencil looks like

A pencil is specified by two fixed submodules, one inside the other, whose dimensions differ by two. Choosing a subspace halfway between them amounts to choosing a line in a two-dimensional vector space. In the pencils constructed here, **every** such choice gives a submodule. Together those choices trace a straight projective line in Plücker coordinates. An arbitrary one-parameter family of subspaces can trace a higher-degree curve.

To construct the pencil, take distinct submodules of the same dimension, called $U$ and $V$. Start with their intersection. In $U$ choose a hyperplane $H$ containing the intersection and the image of $U$ under the algebra’s radical. In $V$ choose a vector $v$ outside the intersection that the radical sends into it. These choices exist because the radical is nilpotent. The radical sends $L=U+kv$ into $H$, so every intermediate subspace is invariant. Through a point belonging to just one curve component, this line must fill the component. This holds even if components in other ranks have larger dimension.

The exchange also moves one dimension closer to $V$. Iterating yields a shortest chain of $r-\dim(U\cap V)$ lines between two $r$-dimensional submodules. The distance is the familiar rank-layer formula for modular lattices. The geometric step establishes that the exchanges give entire invariant lines, which settles the proposed finite description. Ringel earlier established rational connectedness for radical-square-zero local algebras. [Heitzig, Lemma 4.6](https://arxiv.org/html/2611.37094v1#S4.SS4) · [Ringel, §4](https://arxiv.org/abs/1305.4003)

For a nonlocal associative algebra, even a conic can occur. For the representation of one arrow $k^2 \xrightarrow{\mathrm{id}} k^2$, a submodule amounts to a pair of spaces $U\subseteq W\subseteq k^2$. Among submodules of total dimension two, all pairs $(\ell,\ell)$ form a curve, and the remaining point is $(0,k^2)$. Writing $\ell=k(s,t)$ gives Plücker coordinates proportional to $[s^2:st:st:t^2]$ in the four cross terms. This component is a conic even though the submodule varieties in every rank have dimension at most one. The algebra of this quiver has two different simple modules.

## Verification and scope

The paper assumes an algebraically closed field of characteristic zero and a commutative local algebra. The proof works in any characteristic for finite-dimensional local associative algebras over an algebraically closed field with residue field $k$. The statement concerns the reduced submodule varieties.

Lean verifies stability of every intermediate subspace given the two radical-image inclusions, the two-dimensional quotient defining a pencil, and the gain in intersection dimension. The written proof supplies the two subspaces and applies the result to irreducible components. [Lean source](lean/InvariantPencil.lean) · [LaTeX source](proof.tex)

With Lean 4.35.0 and the pinned mathlib revision, run from the Lean directory:

```sh
lake exe cache get
lake env lean InvariantPencil.lean
```
