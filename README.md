# Markus Baumann

I’m a researcher at [LMU Munich](https://www.ifi.lmu.de/mvs/de/team/kontaktseite/markus-baumann-eb504667.html) and the [QAR-Lab](https://qarlab.de/en/start/). My research spans **quantum algorithms, communication, and memory**. In quantum reservoir computing, I ask how long a noisy system can remember an input and when that memory helps it outperform classical models.

I also study how **AI can help scientists** develop proofs, design experiments, and test ideas. I share my papers, code, and formal proofs here so others can check the results.

[Website](https://eybmits.github.io/) · [Google Scholar](https://scholar.google.com/citations?hl=en&user=gjjgrw0AAAAJ) · [Email](mailto:markus.baumann@campus.lmu.de) · [Papers and code](#papers-and-code) · [Projects and tools](#projects-and-tools)

## Current research

I’m preparing two papers for [ICALP 2027, Track A](https://2027.icalp.org/track-a/).

### The Limits of Quantum Information Reuse: Tight Direct Sums for Hidden Matching

**How many questions can one quantum message answer?** Alice sends one message about $N$ bits. Bob has $k$ ways to pair the positions. For each pairing, he must pick a pair and say whether its bits agree.

With one short message, Bob can answer nine queries with a $2/3$ chance of getting each right. In this protocol, the chance of getting all nine right is just $1/64$.

I prove that any fixed average accuracy above chance costs $\Theta(k\log N)$ qubits, even with prior entanglement, for $1 \le k \le N^{1/2-\varepsilon}$ and fixed $\varepsilon \in (0,1/2)$.

[Preprint · 16 pages](https://github.com/eybmits/eybmits/blob/main/papers/hidden-matching.pdf) · [Example and theorem guide](https://github.com/eybmits/eybmits/blob/main/papers/README.md#hidden-matching)

### Sampling the Excess: Faster Quantum Algorithms for Pigeonhole Equal Subset Sum

*With Claudia Linnhoff-Popien*

**Can we find the sum two subsets share before finding either subset?** Imagine subtracting one from the number of ways to make each sum. Sums that occur exactly once disappear. We use this cancellation to sample a shared sum without listing all the subsets, then recover the pair using classical tables.

With polynomially many qubits, our worst-case running time is $O^\ast(2^{0.281n})$ with ordinary classical memory and $O^\ast(2^{0.22n})$ with quantum random-access classical memory (QRACM). We verified all main results end to end in **Lean 4** within the paper’s computational model.

[Latest PDF · 24 pages](https://github.com/eybmits/eybmits/blob/main/papers/sampling-the-excess.pdf) · [arXiv](https://arxiv.org/abs/2612.10800) · [Code](https://github.com/eybmits/pess-quantum) · [Lean proofs and replay instructions](https://github.com/eybmits/pess-quantum/blob/main/supplement/lean_without_qracm/CHECKPOINT.md)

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

## Papers and code

### Quantum information and memory

| Journal submissions | Main finding |
| --- | --- |
| [Can One Hear the Size of a Clock?](https://arxiv.org/abs/2611.10252)<br>Physical Review Letters · [Code and data](https://github.com/eybmits/can-one-hear-the-size-of-a-clock-code) | The rhythms of a noisy clock and their sharpness reveal a lower bound on how many hidden states the clock needs. |
| [The Fundamental Memory Ceiling of Noisy Quantum Reservoirs](https://arxiv.org/abs/2610.26228)<br>Physical Review Letters · [Code and data](https://github.com/eybmits/fresh-qubits-memory) | Under local depolarizing noise, the supply of fresh qubits per step bounds how long a reservoir can remember an input, regardless of its total size. |
| [The Form of Dissipation Shapes What a Quantum Reservoir Remembers](https://arxiv.org/abs/2608.14181)<br>Quantum · [Code and data](https://github.com/eybmits/what-a-dissipative-quantum-system-remembers) | When qubits decay together, stronger dissipation can protect the states that store a memory and make it last longer. |

### Quantum machine learning

| Accepted conference papers | Main finding |
| --- | --- |
| [When Can Quantum Extreme Learning Machines Replace Quantum Reservoirs?](https://arxiv.org/abs/2609.31027)<br>[ICAART 2027](https://icaart.scitevents.org/) · [Code](https://github.com/eybmits/qrc_vs_qelm) | A sufficiently expressive model can reproduce a reservoir’s output from recent inputs when the influence of the distant past fades uniformly. |
| [From Quantum Shots to Training Data: Reorganizing Measurement Records in Quantum Machine Learning](https://arxiv.org/abs/2604.28160)<br>[IEEE QAI 2026](https://attend.ieee.org/qai-2026/) · [Code](https://github.com/eybmits/adaptive-shot-aggregation) | Regrouping existing measurements into training examples can improve predictions without another run on the quantum processor. |
| [Exploiting Symmetry in Quantum Reservoir Computing](https://arxiv.org/abs/2607.01187)<br>[IEEE QAI 2026](https://attend.ieee.org/qai-2026/) · [Code](https://github.com/eybmits/qrc-symmetry) | Preserving symmetry through measurement and readout lets a reservoir learn one forecasting rule for all sensors on a ring. |
| [Parity Supervision as a Driver of Generalization in Quantum Generative Modeling](https://arxiv.org/abs/2605.10258)<br>[IEEE QCE 2026](https://qce.quantum.ieee.org/2026/) · [Code](https://github.com/eybmits/iqp-generative-modeling)<br>**[QGDD Best Paper Award, 2nd place](https://qce.quantum.ieee.org/2026/wp-content/uploads/sites/13/2026/08/QCE26-Best-Papers-v19.pdf)** | Training on correlations among bits helped a quantum generator discover high-value states outside its training set when those correlations matched the data. |
| [Symmetry Alone Is Not an Ansatz: Task-Aligned Interactions in Equivariant Quantum Circuits](https://arxiv.org/abs/2606.20316)<br>[IEEE QCE 2026 · QML workshop](https://qce.quantum.ieee.org/2026/) · [Code](https://github.com/eybmits/vqml-symmetry) | In our tic-tac-toe experiments, symmetric circuits learned better when their gates connected squares on winning lines. |
| [Where a Quantum Reservoir Works: A Transferable Operating Band](https://arxiv.org/abs/2606.13284)<br>[IEEE QCE 2026 · QML workshop](https://qce.quantum.ieee.org/2026/) · [Code](https://github.com/eybmits/qrc-operating-band) | A memory test identifies useful settings before training. The same range of settings worked across several forecasting tasks. |

## Projects and tools

**[Wolfram S Combinator Challenge](https://github.com/eybmits/pure-s-two-scan-universality)** · My proposed solution to the [challenge](https://www.combinatorprize.org/) simulates Turing machines by parallel innermost S-reduction. The repository includes the paper, Lean proofs, and a runnable example.

| Area | Projects |
| --- | --- |
| Research and teaching | [Research website](https://github.com/eybmits/research-website) · [QRC Learning Platform](https://github.com/eybmits/qrc-learning-platform) · [Spaced-repetition tutor](https://github.com/eybmits/spaced-repetition-tutor) |
| Writing and focus | [German and English writing assistant for macOS](https://github.com/eybmits/writing-assistant-macos) · [100×100 Pomodoro](https://github.com/eybmits/pomodoro-100x100) |
| Experiments and personal tools | [Vibe Shuffle](https://github.com/eybmits/vibe-shuffle) for a study of music and mood · [Longevity Logbook](https://github.com/eybmits/longevity-logbook) for strength training |
