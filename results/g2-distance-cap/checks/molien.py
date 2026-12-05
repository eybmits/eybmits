"""Low-degree Molien coefficients for adjoint restrictions of compact G2.

Run with Python 3.9+. Torus coordinates and counts are from the class
sums in Evans and Pugh, "Spectral Measures for G2 II: finite subgroups",
https://arxiv.org/pdf/1404.1866v4, sections 4.1–4.7, printed pages
18, 20, 24, 26, 28, 31, 33, respectively. Their Section 2.2, p.6 gives
the torus eigencharacters immediately before (7). Coordinates are (a/n,b/n).

For each group take N to be its exponent. Every character value belongs
to Q(zeta_N), and its class-weighted average is the integer multiplicity
of the trivial representation. Applying normalized field trace therefore
leaves this average unchanged. By transitivity of normalized traces, one
may take the normalized trace individually in each Q(zeta_n). This
justifies the Ramanujan sums even for nonrational class characters.

Different marked embeddings need not be conjugate. Equal-size classes
are interchanged for the two embeddings of the order-1344 group, the
three of PSL(2,8), and the two of PSL(2,13). Evans and Pugh's orbit sums
apply to all such embeddings. Both embeddings of PSL(2,7) and PGL(2,7)
are included separately. We use the class sums, not the rewritten
continuous-measure formulas in their theorems.
"""

from fractions import Fraction
from math import gcd


# Weyl-orbit representatives of the torus of compact G2.
O = (1, 0, 0)
A = (2, 0, 1)
B = (3, 0, 1)
C = (3, 1, 2)
D = (4, 0, 1)
E = (4, 1, 2)
F = (6, 1, 2)
G = (6, 1, 3)
H = (7, 1, 3)
I = (8, 1, 4)
J = (8, 1, 3)
K = (9, 1, 4)
L = (9, 1, 3)
M = (9, 2, 5)
N = (12, 1, 5)
P = (13, 1, 4)
Q = (13, 2, 7)


CASES = [
    ("PSL(2,7) (1)", 168, {O:1, A:21, B:56, E:42, H:48}),
    ("PSL(2,7) (2)", 168, {O:1, A:21, B:56, D:42, H:48}),
    ("2^3.PSL(2,7)", 1344, {O:1, A:91, D:42, E:42, I:168, J:168,
                             H:384, G:224, B:224}),
    ("PGL(2,7) (1)", 336, {O:1, A:49, B:56, G:56, H:48, E:42, J:84}),
    ("PGL(2,7) (2)", 336, {O:1, A:49, B:56, G:56, H:48, D:42, I:84}),
    ("PSL(2,8)", 504, {O:1, B:56, A:63, H:216, K:56, L:56, M:56}),
    ("PSL(2,13)", 1092, {O:1, A:91, B:182, G:182, H:468, P:84, Q:84}),
    ("PSU(3,3)", 6048, {O:1, C:56, A:63, B:672, D:126, E:378, F:504,
                        H:1728, I:1512, N:1008}),
    ("G2(2)", 12096, {O:1, C:56, A:315, B:672, D:378, E:378, F:504,
                      H:1728, I:1512, J:1512, N:3024, G:2016}),
]


def moebius(value):
    """Möbius function for positive integers."""
    if value == 1:
        return 1
    return -sum(moebius(d) for d in range(1, value) if value % d == 0)


def trace_average(n, residue):
    """The normalized field trace of exp(2 pi i residue/n) to Q."""
    ramanujan_sum = sum(
        d * moebius(n // d)
        for d in range(1, gcd(n, residue) + 1)
        if gcd(n, residue) % d == 0
    )
    phi = sum(gcd(k, n) == 1 for k in range(1, n + 1))
    return Fraction(ramanujan_sum, phi)


def symmetric_characters(orbit, degree):
    """Normalized rational traces of Sym^d(ad)(g) for d=0,...,degree."""
    n, a, b = orbit
    # Evans–Pugh, p.6, immediately before (7); the roots occur in pairs.
    roots = (a, b, a - b, a + b, 2*a - b, a - 2*b)
    weights = [0, 0] + [e for root in roots for e in (root, -root)]
    # Coefficients in Z[z]/(z^n-1)[t]/(t^(degree+1)).
    counts = [[0] * n for _ in range(degree + 1)]
    counts[0][0] = 1
    for weight in weights:
        for d in range(1, degree + 1):
            for exponent, coefficient in enumerate(counts[d - 1]):
                counts[d][(exponent + weight) % n] += coefficient
    trace = [trace_average(n, residue) for residue in range(n)]
    return [sum(c*t for c, t in zip(row, trace)) for row in counts]


def invariant_dimensions(order, classes, degree):
    assert sum(classes.values()) == order
    sums = [Fraction(0)] * (degree + 1)
    for orbit, count in classes.items():
        for d, character in enumerate(symmetric_characters(orbit, degree)):
            sums[d] += count * character
    result = [value / order for value in sums]
    assert all(value.denominator == 1 and value >= 0 for value in result)
    return [int(value) for value in result]


if __name__ == "__main__":
    expected = [
        [1, 0, 2, 3, 19], [1, 0, 2, 3, 19], [1, 0, 1, 0, 4],
        [1, 0, 2, 0, 13], [1, 0, 2, 0, 13], [1, 0, 2, 0, 10],
        [1, 0, 1, 0, 5], [1, 0, 1, 1, 2], [1, 0, 1, 0, 2],
    ]
    assert symmetric_characters(O, 4) == [1, 14, 105, 560, 2380]
    for (group, order, classes), reference in zip(CASES, expected):
        dimensions = invariant_dimensions(order, classes, 4)
        assert dimensions == reference, (group, dimensions, reference)
        print(group, dimensions)
