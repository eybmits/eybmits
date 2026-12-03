"""Recover close words deterministically by joining two lists on each prefix block.

Run next to four_list_prefix.py. All shell enumeration outside the two small
factors belongs to the independent controls in the second half of the file.
"""
from bisect import bisect_left, bisect_right
from itertools import combinations, product
from math import comb
from random import Random

from four_list_prefix import project, square_cells, vectors


def initial_blocks(n, weight, limit):
    """The first limit shell words, with coordinate zero compared first (0 < 1)."""
    if not 1 <= limit <= comb(n, weight):
        raise ValueError("invalid truncated shell length")
    start = fixed = 0
    while limit < comb(n-start, weight):
        suffix = n-start-1
        zero_count = comb(suffix, weight) if weight <= suffix else 0
        if limit > zero_count:
            if zero_count:
                yield fixed, (start+1, suffix, weight)
            limit -= zero_count
            fixed |= 1 << start
            weight -= 1
        start += 1
    yield fixed, (start, n-start, weight)


def standardize(columns, rows, pivots):
    """Row-reduce prescribed pivot columns, tracking original column positions."""
    order = list(pivots) + [i for i in range(len(columns)) if i not in pivots]
    cols = [columns[i] for i in order]
    for j in range(len(pivots)):
        available = cols[j] >> j
        if not available:
            raise ValueError("dependent pivot columns")
        row = j + (available & -available).bit_length() - 1
        swap = (1 << row) ^ (1 << j)
        if row != j:
            cols = [a ^ swap if ((a >> row) ^ (a >> j)) & 1 else a for a in cols]
        cancel = cols[j] ^ (1 << j)
        cols = [a ^ cancel if (a >> j) & 1 else a for a in cols]
    assert all(cols[i] == 1 << i for i in range(len(pivots)))
    assert all(a < 1 << rows for a in cols)
    return order, cols[len(pivots):]


def fiber(blocks, quotient_columns, bits, target, take=0):
    """Exact count and up to take witnesses via sorted joins. No nested pair scan."""
    mask = (1 << bits)-1
    total, witnesses = 0, []
    for block_fix, suffix in blocks:
        for mid_fix, left, right in square_cells(*suffix):
            fixed = block_fix | mid_fix
            need = target ^ project(fixed, quotient_columns, mask)
            records = sorted((project(x, quotient_columns, mask), x) for x in vectors(left))
            keys = [label for label, _ in records]
            for y in vectors(right):
                key = need ^ project(y, quotient_columns, mask)
                lo, hi = bisect_left(keys, key), bisect_right(keys, key)
                total += hi-lo
                for i in range(lo, min(hi, lo + take - len(witnesses))):
                    witnesses.append(fixed | y | records[i][1])
    return total, witnesses


def witness(columns, rows, pivots, t, w):
    """Apply the deterministic truncated-sphere theorem; return its audit trace."""
    n, p = len(columns), len(pivots)
    free, quotient_bits = n-p, rows-p
    d_min = 2*w+1+int(p == 0)
    denominator = 2*free*d_min - p*free - 4*t*(free-t)
    if denominator <= 0:
        return None
    packing = (2*free*d_min)//denominator
    limit = 2*packing*(1 << quotient_bits)
    if comb(free, t) < limit:
        return None

    order, free_columns = standardize(columns, rows, pivots)
    quotient = [a >> p for a in free_columns]
    blocks = list(initial_blocks(free, t, limit))
    target = 0
    trace = []
    for bits in range(1, quotient_bits+1):
        count, _ = fiber(blocks, quotient, bits, target)
        trace.append((bits, target, count))
        if count <= packing*(1 << (quotient_bits-bits)):
            target |= 1 << (bits-1)
    count, sample = fiber(blocks, quotient, quotient_bits, target, packing+1)
    trace.append((quotient_bits, target, count))
    assert len(sample) == len(set(sample)) == packing+1
    lifted = [project(x, free_columns, (1 << p)-1) | (x << p) for x in sample]
    for u, v in combinations(lifted, 2):
        diff = u ^ v
        if diff.bit_count() <= 2*w:
            original = sum(1 << old for pos, old in enumerate(order) if (diff >> pos) & 1)
            return original, limit, quotient, trace, sample
    raise AssertionError("packing bound failed at overloaded leaf")


# Independent exhaustive checks below.
def exact_shell(n, t):
    masks = [sum(1 << i for i in subset) for subset in combinations(range(n), t)]
    return sorted(masks, key=lambda x: tuple((x >> j) & 1 for j in range(n)))


def simple_syndrome(x, columns):
    y = 0
    for j, label in enumerate(columns):
        if (x >> j) & 1:
            y ^= label
    return y


def check_blocks():
    cases = 0
    for n in range(1, 9):
        for t in range(n+1):
            words = exact_shell(n, t)
            for length in range(1, len(words)+1):
                blocks = list(initial_blocks(n, t, length))
                expanded = [fixed | x for fixed, seg in blocks for x in vectors(seg)]
                assert len(blocks) <= n+1
                assert len(expanded) == length and set(expanded) == set(words[:length])
                cases += 1
    return cases


def families():
    for n in range(2, 6):
        for rows in range(1, min(2, n-1)+1):
            for tail in product(range(1 << rows), repeat=n-rows):
                cols = tuple(1 << i for i in range(rows)) + tail
                yield cols, rows, tuple(range(rows))
    rng = Random(58021)
    for n, rows in [(7, 2), (8, 3), (10, 3), (12, 4)]:
        for _ in range(5):
            basis = [1 << i for i in range(rows)]
            for _ in range(13):
                i, j = rng.sample(range(rows), 2)
                basis[i] ^= basis[j]
            cols = basis + [rng.randrange(1 << rows) for _ in range(n-rows)]
            perm = rng.sample(range(n), n)
            pivot_order = [perm.index(j) for j in rng.sample(range(rows), rows)]
            yield tuple(cols[i] for i in perm), rows, tuple(pivot_order)


def verify():
    block_checks = check_blocks()
    joins = cases = interior = strict_interior = nontrivial = 0
    for cols, rows, basis in families():
        n = len(cols)
        for p in range(rows+1):
            free = n-p
            for t in range(free+1):
                words = None
                for w in range(1, n//2+1):
                    result = witness(cols, rows, basis[:p], t, w)
                    if result is None:
                        continue
                    answer, limit, quotient, trace, sample = result
                    if words is None:
                        words = exact_shell(free, t)
                    labels = [simple_syndrome(x, quotient) for x in words[:limit]]
                    for bits, target, count in trace:
                        assert count == sum((s & ((1 << bits)-1)) == target for s in labels)
                        joins += 1
                    leaf = trace[-1][1]
                    assert set(sample) <= {x for x, s in zip(words[:limit], labels) if s == leaf}
                    assert 0 < answer.bit_count() <= 2*w and simple_syndrome(answer, cols) == 0
                    cases += 1
                    if 0 < p < rows:
                        interior += 1
                        if limit < len(words):
                            strict_interior += 1
                            nontrivial += int(2*w < n)
    assert nontrivial > 0
    print(f"{block_checks} exact lexicographic initial segments.")
    print(f"{cases} verified witnesses and {joins} prefix/leaf counts.")
    print(f"{interior} cases with positive pivot and residual ranks, "
          f"{strict_interior} of them strictly truncated, "
          f"{nontrivial} strictly truncated with 2w<n.")


if __name__ == "__main__":
    verify()
