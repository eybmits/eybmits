# The sharp distance cap for G₂ symmetry sectors

**Four is the largest eventual collective-error distance that a finite symmetry of compact G₂ can give on a regular highest-weight ray.** Jan Jakob had already exhibited a symmetry attaining four. Section 8 of his paper asked whether another finite subgroup could do better. The upper bound here answers that question for every finite subgroup. Two further symmetries attain the bound, PSL₂(13) and G₂(2). [Two-page proof](proof.pdf) · [Source paper, §8](https://arxiv.org/html/2612.02314v1#S8)

A sector consists of the states on which the chosen finite symmetry acts by a specified phase. Errors are polynomials in the collective G₂ generators. In an optimal sector all errors of degree at most three are detectable, and at least one error of degree four has nonscalar compression to the code space. This holds for sufficiently large representations on a fixed regular ray, with the finite subgroup and its one-dimensional character fixed. The size at which the conclusion holds can depend on those choices. [Jakob, definition 2.1 and theorem 4.11](https://arxiv.org/html/2612.02314v1#S4.SS4)

## Why four is sharp

Jakob identifies the eventual distance with the first degree in which the subgroup fixes a polynomial on the Lie algebra beyond those fixed by all of G₂. Through degree four, the only nonconstant homogeneous invariants of the full group are the squared norm and its square.

If the subgroup preserves a proper subspace of the natural seven-dimensional representation, the Lie algebra of its stabilizer gives an extra invariant quadratic. If an elementary abelian group of order eight is normal, the adjoint representation splits into seven mutually orthogonal real planes, permuted by the group. The sum of the fourth powers of the seven projected lengths is an invariant quartic. It distinguishes a vector in one plane from an equally long vector divided evenly between two planes. The Cohen–Wales classification leaves six group types, and an exact character average settles each. [Classification, pp. 446–449](https://pure.tue.nl/ws/files/4349393/588252.pdf) · [Torus spectra from Evans and Pugh](https://arxiv.org/abs/1404.1866v4)

| Sharpness witness | Degree 1 | Degree 2 | Degree 3 | Degree 4 |
| --- | ---: | ---: | ---: | ---: |
| Full compact G₂, for comparison | 0 | 1 | 0 | 1 |
| Order-1,344 octonion group in Jakob’s paper | 0 | 1 | 0 | 4 |
| PSL₂(13) | 0 | 1 | 0 | 5 |
| G₂(2) | 0 | 1 | 0 | 2 |

The entries count linearly independent homogeneous invariant polynomials. For each witness the first excess occurs in degree four.

## Reproducing the proof

Run these commands from this result directory, using Python 3.9 or later, GAP 4.16.1 with CTblLib 1.3.11, and Lean 4.35.0.

```sh
python3 checks/molien.py
gap -A -q -b --quitonbreak checks/adjoint.g
cd lean
lean AdjointCertificate.lean
```

The Python calculation expands the symmetric powers at the published torus points with exact cyclotomic traces. GAP independently derives the adjoint characters from every eligible irreducible defining character and checks the class averages against its symmetric-power routine. Lean verifies the four character averages from the supplied class sizes, power maps and adjoint traces for all seven table rows. The kernel reports that the certificate depends on no axioms. The subgroup classification, the two structural arguments and the passage to eventual code distance are covered in the written proof. [Lean certificate](lean/AdjointCertificate.lean) · [GAP export of the Lean input data](lean/export.g) · [LaTeX source](proof.tex)
