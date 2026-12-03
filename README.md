# <img src="assets/proofs-in-passing.png" alt="Proofs in Passing" width="100%">

*Conjectures and open problems resolved along the way*

Every so often, a side question in my research leads to a result worth publishing in its own right. I collect those proofs, counterexamples, and algorithms here, and I’ll keep adding to the collection as I write them up.

## Results

| Problem | Result | Why it matters | Proof and further reading |
| --- | --- | --- | --- |
| <a name="binary-collisions-modulo-four"></a>[Binary collisions modulo four](results/mod4-collisions/) | For $n \ge 1$ rows and at least $3n$ columns, matroid intersection finds a binary collision in deterministic polynomial time. | This gives counterexamples to two small-modulus SIS hardness conjectures of Chen et al., B.2 and B.4. | [One-page proof (PDF)](results/mod4-collisions/proof.pdf) · [Conjectures and parameter choices](results/mod4-collisions/#which-conjectures-does-this-refute) |
| <a name="a-short-codeword-at-the-binary-hamming-bound"></a>[Short codewords at the binary Hamming bound](results/hamming-bound-witnesses/) | When a Hamming ball in $n$ binary coordinates contains more words than syndromes, bounded-error quantum search finds a collision in worst-case time $2^{0.0855n+o(n)}$ using that many classical table words readable in superposition. | The search yields a nonzero codeword of weight at most twice the ball’s radius, even if the ball exceeds the syndrome count by a single word. | [Proof (PDF)](results/hamming-bound-witnesses/proof.pdf) · [Interval certificate](results/hamming-bound-witnesses/checks/comparator_certificate.py) · [Witness lemma (Lean)](results/hamming-bound-witnesses/lean/Witness.lean) |
