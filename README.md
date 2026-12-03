# <img src="assets/proofs-in-passing.png" alt="Proofs in Passing" width="100%">

*Conjectures and open problems resolved along the way*

Two questions arose while I was working on other problems. In both, the goal is to find distinct inputs with the same image. One has a one-page proof using matroid intersection. The other leads to a quantum search algorithm for short codewords.

## Binary collisions modulo four

For an $n$-row matrix modulo four with $n \ge 1$ and at least $3n$ columns, a deterministic polynomial-time algorithm finds two distinct binary vectors with the same image. This gives counterexamples to Conjectures B.2 and B.4 of Chen et al.

[Read the one-page proof (PDF)](results/mod4-collisions/proof.pdf) · [See the conjectures and parameter choices](results/mod4-collisions/)

## A short codeword at the binary Hamming bound

A parity-check matrix of rank $r$ assigns at most $2^r$ syndromes. If a Hamming ball contains more words than that, two must share a syndrome. For code length $n$, the preprint gives a worst-case quantum algorithm that finds such a pair in $2^{0.0855n+o(n)}$ time with that many classical table words readable in superposition.

The Python certificate checks the numerical inequalities behind the exponent. The Lean proof verifies that a colliding pair yields a short, nonzero codeword. Independent review of the preprint is pending.

[Read the preprint (PDF)](results/hamming-bound-witnesses/preprint.pdf) · [Reproduce the checks](results/hamming-bound-witnesses/#what-you-can-check) · [Inspect the Lean proof](results/hamming-bound-witnesses/lean/Witness.lean)
