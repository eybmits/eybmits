"""Cross-check finite X/Z verification budget optima by exact graph-basis syndrome counts."""
from fractions import Fraction


def odd_mask(point, n):
    """Restore the parity bit to n-1 parameter bits."""
    return point | ((1 ^ (point.bit_count() & 1)) << (n - 1))


def observed_gap(points, n):
    """Count rejections for each nonzero graph-basis syndrome using n-bit parity checks."""
    masks = [odd_mask(x, n) for x in points]
    assert all(mask.bit_count() % 2 for mask in masks)
    rejection_counts = [
        sum((e & mask).bit_count() & 1 for mask in masks)
        for e in range(1, 1 << n)
    ]
    return Fraction(min(rejection_counts), len(points))


def verify_witness(points, n, expected):
    m = len(points)
    M = 1 << (n-1)
    gap = observed_gap(points, n)
    assert gap == expected and gap <= Fraction(1, 2)
    assert (1 - 2*gap)**2 == Fraction(M-m, m*(M-1))
    return f"{m} settings: gap {gap}"


def main():
    for n in range(2, 10):
        M = 1 << (n-1)
        cases = [
            verify_witness(range(M), n, Fraction(1, 2)),
            verify_witness(range(1, M), n, Fraction(M-2, 2*(M-1))),
        ]
        if n % 2:
            r = (n-1)//2
            N = 1 << r
            for b in (0, 1):
                points = [x for x in range(M) if (((x & (N-1)) & (x >> r)).bit_count() & 1) == b]
                m = (N*N + (-1)**b * N)//2
                assert len(points) == m
                cases.append(verify_witness(points, n, (1-Fraction(N, 2*m))/2))
        print(f"K_{n} | " + " | ".join(cases))


if __name__ == "__main__":
    main()
