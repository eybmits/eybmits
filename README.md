# <img src="assets/proofs-in-passing.png" alt="Proofs in Passing" width="100%">

*Conjectures and open problems resolved along the way*

Every so often, a side question in my research leads to a result worth publishing in its own right. I collect those proofs, counterexamples, and algorithms here, and I’ll keep adding to the collection as I write them up.

## Results

| Problem | Result | Why it matters | Proof and further reading |
| --- | --- | --- | --- |
| <a name="binary-collisions-modulo-four"></a>[Binary collisions modulo four](results/mod4-collisions/) | For $n \ge 1$ rows and at least $3n$ columns, matroid intersection finds a binary collision in deterministic polynomial time. | This gives counterexamples to two small-modulus SIS hardness conjectures of Chen et al., B.2 and B.4. | [One-page proof (PDF)](results/mod4-collisions/proof.pdf) · [Conjectures and parameter choices](results/mod4-collisions/#which-conjectures-does-this-refute) |
| <a name="a-short-codeword-at-the-binary-hamming-bound"></a>[Short codewords at the binary Hamming bound](results/hamming-bound-witnesses/) | When a Hamming ball in $n$ binary coordinates contains more words than syndromes, bounded-error quantum search finds a collision in worst-case time $2^{0.0855n+o(n)}$ using that many classical table words readable in superposition. | The search yields a nonzero codeword of weight at most twice the ball’s radius, even if the ball exceeds the syndrome count by a single word. | [Proof (PDF)](results/hamming-bound-witnesses/proof.pdf) · [Interval certificate](results/hamming-bound-witnesses/checks/comparator_certificate.py) · [Witness lemma (Lean)](results/hamming-bound-witnesses/lean/Witness.lean) |
| [X/Z verification of complete graph states](results/complete-graph-xz/) | For every $n\ge2$, attaining the optimal gap $1/2$ requires all $2^{n-1}$ odd X-masks with equal probability. | With five qubits, budgets of 6, 10 and 16 joint settings give exact optimal gaps of $1/3$, $2/5$ and $1/2$. | [One-page proof (PDF)](results/complete-graph-xz/proof.pdf) · [Lean lemmas](results/complete-graph-xz/lean/Kernel.lean) · [Importance 3/10](results/complete-graph-xz/#why-parity-controls-the-gap) |
| [Crossing pairs on a sphere with three holes](results/two-tube-crossings/) | If all edges meet one common boundary circle, the minimum weighted cost of crossing pairs equals the minimum weighted cost of crossing points. | An exact formula separates the two single-color costs from their interaction at the shared boundary. The pair optimum is computable in polynomial time. | [Proof (PDF)](results/two-tube-crossings/proof.pdf) · [Lean parity bound](results/two-tube-crossings/lean/CircularParity.lean) |

[Research loop and problem selection](loop/) · [Research questions in progress](loop/problems/) · [First research session](loop/runs/2026-12-04/pilot.md)
