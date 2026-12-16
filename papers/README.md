# Two papers on quantum information

[Markus Baumann](https://github.com/eybmits) · [Hidden Matching](#hidden-matching) · [Equal Subset Sum](#equal-subset-sum)

How much can we learn from a short quantum message? And when searching for two objects, can a quantum algorithm find what they have in common first? These are the questions behind my two papers in preparation for [ICALP 2027, Track A](https://2027.icalp.org/track-a/).

## Hidden Matching

**[The Limits of Quantum Information Reuse: Tight Direct Sums for Hidden Matching](https://arxiv.org/abs/2612.17560)**

Markus Baumann · 16 pages · [arXiv](https://arxiv.org/abs/2612.17560) · [Repository](https://github.com/eybmits/hidden-matching)

Alice holds a string of $N$ bits. Bob has a way of pairing up the positions. Alice sends a single message without seeing Bob’s pairs. Bob gets to choose one of his pairs and must say whether its bits agree.

For example, take the string `0100` and number the positions from zero. If Bob’s pairs are $(0,1)$ and $(2,3)$, he can report either “the first pair differs” or “the second pair agrees.” Both answers are correct.

### What changes with several queries?

Now Bob has $k$ pairings of the same positions. He receives just one message and must give one answer per task. The difference between getting many answers right and getting *all* of them right matters.

With one phase state of $\lceil\log_2 N\rceil$ qubits, my protocol can answer nine queries. Each answer is correct with probability $2/3$, so Bob expects six correct answers. The answers are correlated. The probability that all nine are correct is $1/64$.

For any fixed average accuracy above $1/2$ and fixed $\varepsilon \in (0,1/2)$, the communication cost is $\Theta(k\log N)$ qubits for large $N$ and $1 \le k \le N^{1/2-\varepsilon}$. The lower bound holds even when Alice and Bob share entanglement in advance.

| Where to start | In the [paper](hidden-matching.pdf) |
| --- | --- |
| The model and the bounds for average accuracy, joint success, and several pairs from one matching | Theorems 1–3, pp. 3–4 |
| How a single measurement answers several queries | Proposition 4, pp. 4–5 |
| Why the pairing constraints limit the information Bob can recover | Sections 4–7, pp. 5–11 |
| What changes when the number of queries approaches the square root of the input length | Section 8, p. 11 |

## Equal Subset Sum

**[Sampling the Excess: Faster Quantum Algorithms for Pigeonhole Equal Subset Sum](sampling-the-excess.pdf)**

Markus Baumann and Claudia Linnhoff-Popien · 24 pages · [arXiv](https://arxiv.org/abs/2612.10800) · [Repository](https://github.com/eybmits/pess-quantum)

The linked PDF is the Lean-verified revision submitted to arXiv on 13 December 2026.

Take the four weights $1,2,4,7$. There are sixteen subsets, but their sums range only from zero to fourteen. The sum seven occurs twice, once from $7$ and once from $1+2+4$. Every other sum occurs once.

Subtract one from the count at each sum. In this example the only nonzero entry left is at seven. Our quantum algorithm exploits the Fourier transform of these adjusted counts to sample a shared sum. Classical tables then recover the two subsets.

### What does the memory model change?

| Access to classical memory | Worst-case time for $n$ weights | Paper |
| --- | --- | --- |
| Ordinary reads | $O^\ast(2^{0.281n})$ | Theorem 1.2 |
| Reads in superposition (QRACM) | $O^\ast(2^{0.22n})$ | Theorem 1.3(b) |

Both algorithms use polynomially many qubits and succeed with probability at least $2/3$ on each promised input. The time bounds suppress polynomial factors.

For the sampling idea, start with Section 2 on page 4. Sections 4 and 5 give the two integer algorithms. Appendix E describes what Lean checks, including the computational model and the scope of each proof.

**[Download the Lean 4 proofs (ZIP)](https://raw.githubusercontent.com/eybmits/pess-quantum/main/build/pess-lean.zip)** · [Statement map and replay instructions](https://github.com/eybmits/pess-quantum/blob/main/supplement/lean_without_qracm/CHECKPOINT.md) · [Kernel verification report](https://github.com/eybmits/pess-quantum/blob/main/supplement/lean_without_qracm/MAIN_RESULTS_VERIFICATION.json)
