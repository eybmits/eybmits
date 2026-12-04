"""Read a single layout's --masks output and price its final edge by a parameter.

Pass all other edge weights in numeric edge-label order on the command line.
The returned segments use exact fractions. Each entry is (start, intercept, slope).
"""
from fractions import Fraction
from itertools import combinations
import sys


def envelope(intercepts):
    pieces = []
    for slope, cost in sorted(intercepts.items(), reverse=True):
        while pieces:
            previous_start, previous_cost, previous_slope = pieces[-1]
            start = Fraction(cost - previous_cost, previous_slope - slope)
            if previous_start is None or start > previous_start:
                break
            pieces.pop()
        pieces.append((start if pieces else None, cost, slope))
    active = max(i for i, (start, _, _) in enumerate(pieces)
                 if start is None or start <= 0)
    return [(Fraction(0), *pieces[active][1:]), *pieces[active + 1:]]


def main():
    weights = tuple(map(int, sys.argv[1:]))
    if not weights or min(weights) <= 0:
        raise SystemExit("Supply the positive weights of all edges except the last.")
    singleton = len(weights)
    prices = []
    for i, j in combinations(range(singleton + 1), 2):
        prices.append((0, weights[i]) if j == singleton else (weights[i] * weights[j], 0))
    minima = {"pair": {}, "cap": {}}
    for line in sys.stdin:
        kind, mask_text = line.split()
        protected = int(mask_text)
        if protected < 0 or protected >> len(prices):
            raise ValueError("mask outside the input pair index")
        intercept = slope = 0
        for bit, (a, b) in enumerate(prices):
            if not (protected & (1 << bit)):
                intercept += a
                slope += b
        values = minima[kind]
        if slope not in values or intercept < values[slope]:
            values[slope] = intercept
    if not all(minima.values()):
        raise SystemExit("Expected both unrestricted and capped support masks.")
    results = {kind: envelope(values) for kind, values in minima.items()}
    for kind, pieces in results.items():
        print(kind, " ".join(f"({start}, {base}, {load})" for start, base, load in pieces))
    if results["pair"] != results["cap"]:
        raise SystemExit("The envelopes differ. Check the encoding and the witness independently.")


if __name__ == "__main__":
    main()
