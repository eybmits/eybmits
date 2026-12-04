"""Verify canonical X/Z tests of a complete graph state by integer amplitudes.

The test accepts exactly the outcomes with nonzero target amplitude. No
stabilizer or Fourier formula is used to calculate the rejection probabilities.
Run with Python 3.10+ and no dependencies.
"""

from fractions import Fraction


def graph_basis_state(n, error):
    state = []
    for z in range(1 << n):
        weight = z.bit_count()
        edges = weight * (weight - 1) // 2
        phase = edges + (error & z).bit_count()
        state.append((-1) ** (phase % 2))
    return state


def measure_in_xz(state, n, x_mask):
    """Unnormalised amplitudes after Hadamards on precisely the X sites."""
    out = state.copy()
    for qubit in range(n):
        step = 1 << qubit
        if x_mask & step:
            for block in range(0, len(out), 2 * step):
                for i in range(block, block + step):
                    left, right = out[i], out[i + step]
                    out[i], out[i + step] = left + right, left - right
    return out


def check(n):
    dim = 1 << n
    states = [graph_basis_state(n, e) for e in range(dim)]
    rejected_by = []
    for mask in range(dim):
        rejected_outcomes = [
            i for i, amplitude in enumerate(measure_in_xz(states[0], n, mask))
            if amplitude == 0
        ]
        den = dim * (1 << mask.bit_count())
        rejects = []
        for error, state in enumerate(states):
            out = measure_in_xz(state, n, mask)
            assert sum(a * a for a in out) == den
            num = sum(out[i] ** 2 for i in rejected_outcomes)
            predicted = (mask.bit_count() % 2) * ((mask & error).bit_count() % 2)
            assert num == den * predicted, (n, mask, error)
            rejects.append(num // den)
        rejected_by.append(rejects)

    odd = [s for s in range(dim) if s.bit_count() % 2]

    def uniform_gap(masks):
        return min(Fraction(sum(rejected_by[s][e] for s in masks), len(masks))
                   for e in range(1, dim))

    assert uniform_gap(odd) == Fraction(1, 2)
    if n == 5:
        for b, size, gap in [(1, 6, Fraction(1, 3)), (0, 10, Fraction(2, 5))]:
            support = [s for s in odd if ((s & 3) & ((s >> 2) & 3)).bit_count() % 2 == b]
            assert len(support) == size and uniform_gap(support) == gap
    print(f"n={n}: checked {dim} settings x {dim} graph-basis states")


if __name__ == "__main__":
    for n_qubits in range(2, 7):
        check(n_qubits)
