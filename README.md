# Markus Baumann

I'm Markus Baumann, a researcher at LMU Munich and the QAR-Lab.

My research interests span quantum mechanics, quantum information, and quantum computation. I’m especially interested in how quantum systems store information and which problems quantum algorithms can solve efficiently.

Beyond these topics, I work on **AI for scientific research** itself. I use and study AI across the whole research process, from forming hypotheses and designing and running experiments to weighing the evidence and writing up results that others can reproduce. My goal is to find out how far AI can take science, and to make research faster, more transparent and easier to verify.

[Website](https://eybmits.github.io/) · [Google Scholar](https://scholar.google.com/citations?hl=en&user=gjjgrw0AAAAJ) · [LMU profile](https://www.ifi.lmu.de/mvs/de/team/kontaktseite/markus-baumann-eb504667.html) · [QAR-Lab](https://qarlab.de/en/) · [Email](mailto:markus.baumann@campus.lmu.de)

## What I’m currently working on

- **AI for science** — How can we use AI to tackle science’s hardest open problems and make discoveries with lasting impact?
- **Quantum reservoir computing** — On which tasks can quantum reservoirs outperform the best classical methods, and what properties of quantum dynamics could give them that advantage?

## Tackling 100 open problems with AI

[![100 Big but Tractable Open Problems — view the project](https://raw.githubusercontent.com/eybmits/100-big-but-tractable-open-problems/main/assets/100-open-problems.png)](https://github.com/eybmits/100-big-but-tractable-open-problems#readme)

In [**100 Big but Tractable Open Problems**](https://github.com/eybmits/100-big-but-tractable-open-problems#readme), I’ve collected 100 questions I want to solve, from the Erdős–Straus conjecture to the quantum capacity of a noisy channel. I’m exploring how to [coordinate AI agents](https://github.com/eybmits/100-big-but-tractable-open-problems/blob/main/RESEARCH.md) to develop proofs, look for counterexamples and check each other’s reasoning. The [problem tracker](https://github.com/eybmits/100-big-but-tractable-open-problems#all-100-problems) shows which questions remain open, which have been resolved and exactly what [Lean has verified](https://github.com/eybmits/100-big-but-tractable-open-problems/tree/main/lean#readme).

## Conjectures and open problems resolved along the way

[![Proofs in Passing — open the collection](https://raw.githubusercontent.com/eybmits/proofs-in-passing/main/assets/proofs-in-passing.png)](https://github.com/eybmits/proofs-in-passing#readme)

While working on larger projects, I sometimes find a counterexample to a conjecture or an algorithm that settles an open question. Some of these results are too narrow for a paper of their own. I collect them in [**Proofs in Passing**](https://github.com/eybmits/proofs-in-passing#readme) so the next person who runs into the same question can find the proof and use it.

## Short papers and research notes

[![Research Marginalia — open the archive](https://raw.githubusercontent.com/eybmits/research-marginalia/main/assets/research-marginalia.png)](https://github.com/eybmits/research-marginalia#readme)

In [**Research Marginalia**](https://github.com/eybmits/research-marginalia#readme), I share work from projects I’ve set aside, including pilot studies, benchmarks, methods, and negative results. Some of these projects could form the basis of full papers with further work. I’ve documented the findings so others can use them or pick up where I left off. [Browse the papers](https://github.com/eybmits/research-marginalia/tree/main/papers#readme).

## Open Research

| Paper | Main insight | Venue / status |
|---|---|---|
| [Sampling the Excess: Faster Quantum Algorithms for Pigeonhole Equal Subset Sum](https://github.com/eybmits/eybmits/blob/main/papers/sampling-the-excess.pdf) | A quantum algorithm can find the sum two subsets share before finding either subset. Classical tables then recover the pair. | **ICALP 2027** · planned submission |
| [Parity Supervision as a Driver of Generalization in Quantum Generative Modeling](https://arxiv.org/abs/2605.10258) | Training on correlations among bits helped a quantum generator discover unseen high-value states when those correlations matched the structure of the data. | ✓ [QCE ’26](https://qce.quantum.ieee.org/2026/ "Accepted at IEEE QCE 2026, QGDD technical papers") [🏆 2nd](https://qce.quantum.ieee.org/2026/wp-content/uploads/sites/13/2026/08/QCE26-Best-Papers-v19.pdf "Best Paper Award — 2nd place, QGDD track") |
| [Symmetry Alone Is Not an Ansatz: Task-Aligned Interactions in Equivariant Quantum Circuits](https://arxiv.org/abs/2606.20316) | Even when a circuit respects the symmetries of a tic-tac-toe board, it learns better when its gates connect the squares that form winning lines. | ✓ [QCE ’26 workshop](https://qce.quantum.ieee.org/2026/ "Accepted at IEEE QCE 2026, 4th International Workshop on Quantum Machine Learning: From Research to Practice") |
| [Where a Quantum Reservoir Works: A Transferable Operating Band](https://arxiv.org/abs/2606.13284) | A simple memory test can identify useful reservoir settings before training begins, and the same range of settings works across forecasting tasks. | ✓ [QCE ’26 workshop](https://qce.quantum.ieee.org/2026/ "Accepted at IEEE QCE 2026, 4th International Workshop on Quantum Machine Learning: From Research to Practice") |
| [From Quantum Shots to Training Data: Reorganizing Measurement Records in Quantum Machine Learning](https://arxiv.org/abs/2604.28160) | Grouping existing measurements into training examples can improve predictions without a single extra run on the quantum processor. | ✓ [IEEE QAI 2026](https://attend.ieee.org/qai-2026/ "Accepted at IEEE QAI 2026") |
| [Exploiting Symmetry in Quantum Reservoir Computing](https://arxiv.org/abs/2607.01187) | Preserving symmetry through measurement and readout lets a quantum reservoir learn a shared forecasting rule from all sensors on a ring. | ✓ [IEEE QAI 2026](https://attend.ieee.org/qai-2026/ "Accepted at IEEE QAI 2026") |
| [When Can Quantum Extreme Learning Machines Replace Quantum Reservoirs?](https://arxiv.org/abs/2609.31027) | An expressive model can emulate a reservoir from recent inputs alone when the influence of the distant past fades across all input histories. | ✓ [ICAART 2027](https://icaart.scitevents.org/ "Accepted at ICAART 2027") |
| [Can One Hear the Size of a Clock?](https://arxiv.org/abs/2611.10252) | The number and sharpness of a noisy clock’s rhythms reveal a lower bound on the number of hidden states needed to produce them. | [PRL](https://journals.aps.org/prl/ "Physical Review Letters") · under review |
| [The Fundamental Memory Ceiling of Noisy Quantum Reservoirs](https://arxiv.org/abs/2610.26228) | Under depolarizing noise, the supply of fresh qubits at each step sets the longest time a reservoir can remember an input, regardless of its size. | [PRL](https://journals.aps.org/prl/ "Physical Review Letters") · under review |
| [The Form of Dissipation Shapes What a Quantum Reservoir Remembers](https://arxiv.org/abs/2608.14181) | When qubits decay together, stronger dissipation can protect the states that carry memory and keep a record of past inputs alive for longer. | [Quantum](https://quantum-journal.org/) · under review |

✓ Accepted · 🏆 QGDD Best Paper Award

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
