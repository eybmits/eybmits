# First research session · 4 December 2026

The daily intake yielded **81 distinct papers** from 402 returned metadata rows across overlapping queries. Sixty recent selections were submitted on 1–3 December. Twenty came from rotating historical months and one additional historical paper from the watchlist. Six specific questions made the proof shortlist. Two more were screened out when the cited conjectures proved to be settled. [Ranked paper pool](candidates.json) · [Ranked questions, exact source passages and closure evidence](shortlist.json)

| Priority | Candidate | Outcome |
| ---: | --- | --- |
| 82/100 | Fixed-axis X/Z verification on complete graph states | Published the sharp settings bound and attaining protocols. |
| 70/100 | Increasing-pair partitions of permutations | An independent proof attempt found a classification for two chains of odd length. Held for a separate note and comparison to classical equitable coloring. |
| 62/100 | Average-error rigidity of quantum random access codes | Queued. First step is the equality-to-stability estimate in the three-input-bit case. |

## Published result

The complete-graph calculation reduces measurement settings to odd binary masks and the worst-case rejection probability to the largest Walsh bias. An independent reviewer checked that allowing any perfectly complete acceptance rule preserves the upper bound. The proof gives an exact cost for attaining the optimum and two families of sharp intermediate budgets. The source paper already established the positivity threshold of $n$ settings. Prior GHZ and frame results explain much of the endpoint and the classical bound. **Importance 3/10.** [Result, proof and comparison](../../../results/complete-graph-xz/)

Lean checked nine declarations covering the discrete compatibility condition and the Fourier argument. Integer-amplitude reconstruction reproduced the predicted decisions for every setting and every graph-basis state at two through six qubits. An independent syndrome counter verified the proposed protocols at two through nine qubits. The PDF supplies the quantum-projector argument. The source, numerical experiments and formal statements were compared against the same fixed-axis model.

## Next session

Revisit the second-ranked paper. A cross-chain increasing pair leaves two even chains, both of which can be paired internally. Without a cross pair, the two chains must be disjoint increasing blocks in skew order. Test the sharp minimum positive number of pair partitions and compare it with prior matching and equitable-coloring results before adding a separate result entry. [Bouvel, Fertin and Vialette, §5.2](https://arxiv.org/html/2612.05879v1#S5.SS2)

The [subsequent problem selection](problem-selection.md) supersedes this initial next step and records the question chosen for sustained proof work.
