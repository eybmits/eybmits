"""Exact finite checks for the measured-occupancy simulation and difference-set bound."""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def syndrome(rows, x):
    return sum(((x & row).bit_count() % 2) << i for i, row in enumerate(rows))


def distinct_kernel_families(n, r):
    """Deduplicate kernels, yielding the uniform finite Grassmannian."""
    spaces = set()
    for rows in combinations(range(1, 1 << n), r):
        kernel = frozenset(x for x in range(1 << n) if syndrome(rows, x) == 0)
        if len(kernel) == 1 << (n-r):
            spaces.add(kernel)
    return spaces


def test_kernel_failure_bounds():
    cases = 0
    for n in range(1, 6):
        words = range(1 << n)
        for r in range(1, n+1):
            kernels = distinct_kernel_families(n, r)
            single_probability = Fraction((1 << (n-r))-1, (1 << n)-1)
            for x in words[1:]:
                assert Fraction(sum(x in space for space in kernels), len(kernels)) == single_probability
            for w in range(n+1):
                ball = [x for x in words if x.bit_count() <= w]
                differences = {x ^ y for x, y in combinations(ball, 2)}
                assert differences == {x for x in words if 0 < x.bit_count() <= 2*w}
                assert len(differences) <= comb(len(ball), 2)
                bad_kernels = sum(bool(kernel & differences) for kernel in kernels)
                assert Fraction(bad_kernels, len(kernels)) <= len(differences)*single_probability
                cases += 1
    return cases


def test_simulation():
    cases = 0
    for q in (2, 4, 8, 16):
        for m in range(1, q):
            for a, b in product((0, 1, 2, Fraction(1, 3), 7), repeat=2):
                if a == b == 0:
                    continue
                z = m*a+(q-m)*b
                theta = Fraction(m*(a-b), z) if a >= b else Fraction(0)
                assert 0 <= theta <= 1
                true = [Fraction(a if i < m else b, z) for i in range(q)]
                simulated = [(theta/m if i < m else 0)+(1-theta)/q for i in range(q)]
                distance = sum(abs(x-y) for x,y in zip(true, simulated))/2
                expected = 0 if a >= b else Fraction(m, q)-Fraction(m*a, z)
                assert distance == expected and distance <= Fraction(m, q)
                cases += 1
    return cases


if __name__ == '__main__':
    print('Random-kernel, radius and difference-set checks:', test_kernel_failure_bounds())
    print('Normalized nonlinear weights and simulated mixtures:', test_simulation())
