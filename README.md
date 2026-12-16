# Markus Baumann

I'm Markus Baumann, a researcher at LMU Munich and the QAR-Lab.

My research interests span quantum mechanics, quantum information, and quantum computation. I’m especially interested in how quantum systems store information and which problems quantum algorithms can solve efficiently.

Beyond these topics, I work on **AI for scientific research** itself. I use and study AI across the whole research process, from forming hypotheses and designing and running experiments to weighing the evidence and writing up results that others can reproduce. My goal is to find out how far AI can take science, and to make research faster, more transparent and easier to verify.

[Website](https://eybmits.github.io/) · [Google Scholar](https://scholar.google.com/citations?hl=en&user=gjjgrw0AAAAJ) · [LMU profile](https://www.ifi.lmu.de/mvs/de/team/kontaktseite/markus-baumann-eb504667.html) · [QAR-Lab](https://qarlab.de/en/) · [Email](mailto:markus.baumann@campus.lmu.de)

## What I’m currently working on

- **AI for science** — How can we use AI to tackle science’s hardest open problems and make discoveries with lasting impact?
- **Quantum reservoir computing** — On which tasks can quantum reservoirs outperform the best classical methods, and what properties of quantum dynamics could give them that advantage?

## Research with AI

<table>
<tr>
<td width="40%"><a href="https://github.com/eybmits/100-big-but-tractable-open-problems"><img src="https://raw.githubusercontent.com/eybmits/100-big-but-tractable-open-problems/main/assets/100-open-problems.png" alt="100 Big but Tractable Open Problems" width="100%"></a></td>
<td>I study how <a href="https://github.com/eybmits/100-big-but-tractable-open-problems/blob/main/RESEARCH.md">teams of AI agents</a> can develop proofs and challenge each other’s reasoning on <a href="https://github.com/eybmits/100-big-but-tractable-open-problems">100 open problems</a>, from number theory to quantum communication.</td>
</tr>
<tr>
<td><a href="https://github.com/eybmits/proofs-in-passing"><img src="https://raw.githubusercontent.com/eybmits/proofs-in-passing/main/assets/proofs-in-passing.png" alt="Proofs in Passing" width="100%"></a></td>
<td><a href="https://github.com/eybmits/proofs-in-passing">Proofs in Passing</a> collects short proofs, counterexamples, and algorithms that grew out of side questions in larger projects.</td>
</tr>
<tr>
<td><a href="https://github.com/eybmits/research-marginalia"><img src="https://raw.githubusercontent.com/eybmits/research-marginalia/main/assets/research-marginalia.png" alt="Research Marginalia" width="100%"></a></td>
<td>In <a href="https://github.com/eybmits/research-marginalia/tree/main/papers#readme">Research Marginalia</a>, I share pilot studies, benchmarks, and negative results with enough detail for others to continue the work.</td>
</tr>
</table>

## Open Research

| Paper (arXiv) | Main insight | Venue / status | GitHub |
|---|---|---|:---:|
| [Can One Hear the Size of a Clock?](https://arxiv.org/abs/2611.10252) | The number and sharpness of a noisy clock’s rhythms reveal a lower bound on the number of hidden states needed to produce them. | [PRL](https://journals.aps.org/prl/ "Physical Review Letters") · under review | [:octocat:](https://github.com/eybmits/can-one-hear-the-size-of-a-clock-code "eybmits/can-one-hear-the-size-of-a-clock-code") |
| [The Fundamental Memory Ceiling of Noisy Quantum Reservoirs](https://arxiv.org/abs/2610.26228) | Under depolarizing noise, the supply of fresh qubits at each step sets the longest time a reservoir can remember an input, regardless of its size. | [PRL](https://journals.aps.org/prl/ "Physical Review Letters") · under review | [:octocat:](https://github.com/eybmits/fresh-qubits-memory "eybmits/fresh-qubits-memory") |
| [Sampling the Excess: Faster Quantum Algorithms for Pigeonhole Equal Subset Sum](https://arxiv.org/abs/2612.10800) | A quantum algorithm can find the sum two subsets share before finding either subset. Classical tables then recover the pair. | **ICALP 2027** · planned submission | [:octocat:](https://github.com/eybmits/pess-quantum "eybmits/pess-quantum") |
| [The Limits of Quantum Information Reuse: Tight Direct Sums for Hidden Matching](https://arxiv.org/abs/2612.17560) | With one short quantum message, each of nine answers has a 2/3 chance of being right, yet the chance of getting all nine right is just 1/64. | **ICALP 2027** · planned submission | [Notes](https://github.com/eybmits/eybmits/tree/main/papers#hidden-matching "Hidden Matching paper and notes") |
| [Exploiting Symmetry in Quantum Reservoir Computing](https://arxiv.org/abs/2607.01187) | Preserving symmetry through measurement and readout lets a quantum reservoir learn a shared forecasting rule from all sensors on a ring. | ✓ [IEEE QAI 2026](https://attend.ieee.org/qai-2026/ "Accepted at IEEE QAI 2026") [🏆 #1 of all papers](https://github.com/eybmits/qrc-symmetry#news "Best Paper Award — ranked #1 of all papers, IEEE QAI 2026") | [:octocat:](https://github.com/eybmits/qrc-symmetry "eybmits/qrc-symmetry") |
| [Parity Supervision as a Driver of Generalization in Quantum Generative Modeling](https://arxiv.org/abs/2605.10258) | Training on correlations among bits helped a quantum generator discover unseen high-value states when those correlations matched the structure of the data. | ✓ [QCE ’26](https://qce.quantum.ieee.org/2026/ "Accepted at IEEE QCE 2026, QGDD technical papers") [🏆 2nd](https://qce.quantum.ieee.org/2026/wp-content/uploads/sites/13/2026/08/QCE26-Best-Papers-v19.pdf "Best Paper Award — 2nd place, QGDD track") | [:octocat:](https://github.com/eybmits/iqp-generative-modeling "eybmits/iqp-generative-modeling") |
| [From Quantum Shots to Training Data: Reorganizing Measurement Records in Quantum Machine Learning](https://arxiv.org/abs/2604.28160) | Grouping existing measurements into training examples can improve predictions without a single extra run on the quantum processor. | ✓ [IEEE QAI 2026](https://attend.ieee.org/qai-2026/ "Accepted at IEEE QAI 2026") | [:octocat:](https://github.com/eybmits/adaptive-shot-aggregation "eybmits/adaptive-shot-aggregation") |
| [Symmetry Alone Is Not an Ansatz: Task-Aligned Interactions in Equivariant Quantum Circuits](https://arxiv.org/abs/2606.20316) | Even when a circuit respects the symmetries of a tic-tac-toe board, it learns better when its gates connect the squares that form winning lines. | ✓ [QCE ’26 workshop](https://qce.quantum.ieee.org/2026/ "Accepted at IEEE QCE 2026, 4th International Workshop on Quantum Machine Learning: From Research to Practice") | [:octocat:](https://github.com/eybmits/vqml-symmetry "eybmits/vqml-symmetry") |
| [Where a Quantum Reservoir Works: A Transferable Operating Band](https://arxiv.org/abs/2606.13284) | A simple memory test can identify useful reservoir settings before training begins, and the same range of settings works across forecasting tasks. | ✓ [QCE ’26 workshop](https://qce.quantum.ieee.org/2026/ "Accepted at IEEE QCE 2026, 4th International Workshop on Quantum Machine Learning: From Research to Practice") | [:octocat:](https://github.com/eybmits/qrc-operating-band "eybmits/qrc-operating-band") |
| [When Can Quantum Extreme Learning Machines Replace Quantum Reservoirs?](https://arxiv.org/abs/2609.31027) | An expressive model can emulate a reservoir from recent inputs alone when the influence of the distant past fades across all input histories. | ✓ [ICAART 2027](https://icaart.scitevents.org/ "Accepted at ICAART 2027") | [:octocat:](https://github.com/eybmits/qrc_vs_qelm "eybmits/qrc_vs_qelm") |
| [The Form of Dissipation Shapes What a Quantum Reservoir Remembers](https://arxiv.org/abs/2608.14181) | When qubits decay together, stronger dissipation can protect the states that carry memory and keep a record of past inputs alive for longer. | [Quantum](https://quantum-journal.org/) · under review | [:octocat:](https://github.com/eybmits/what-a-dissipative-quantum-system-remembers "eybmits/what-a-dissipative-quantum-system-remembers") |

✓ Accepted · 🏆 Best Paper Award (IEEE QAI 2026; QCE ’26 QGDD track)

## Projects

| Project | Focus |
|---|---|
| [Wolfram S Combinator Challenge](https://github.com/eybmits/pure-s-two-scan-universality) | My proposed solution to the [$20,000 challenge](https://www.combinatorprize.org/) simulates Turing machines by parallel innermost S-reduction, with proofs in Lean. |
| [Vibe Shuffle](https://github.com/eybmits/vibe-shuffle) | Browser-based study comparing sensor-guided and random song selection using listeners' ratings of mood fit. |
| [Longevity Logbook](https://github.com/eybmits/longevity-logbook) | Terminal-first training logbook with editable strength programming. |
| [100x100 Pomodoro](https://github.com/eybmits/pomodoro-100x100) | Minimal Pomodoro tracker for repeated focused work sessions. |

## Documentation and tools

| Project | Focus |
|---|---|
| [Research Website](https://github.com/eybmits/research-website) | Public website and research identity hub. |
| [QRC Learning Platform](https://github.com/eybmits/qrc-learning-platform) | Learning site for Quantum Reservoir Computing concepts and flashcards. |
| [Spaced-Repetition Tutor](https://github.com/eybmits/spaced-repetition-tutor) | Spaced-repetition and LLM tutoring loops for learning workflows. |
| [macOS Writing Assistant](https://github.com/eybmits/writing-assistant-macos) | Sentence-level German and English correction with fast undo. |
