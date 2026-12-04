"""Compute the exact mixed-minimal singleton branch using integer threshold cuts.

Input JSON contains three clockwise endpoint orders and positive integer weights,
with the common old cuff first and a single edge joining the last two cuffs.
The single_switch output additionally restricts the auxiliary endpoint to one common placement.
"""

import argparse
from collections import deque
from functools import reduce
from itertools import combinations
import json
from math import gcd
from pathlib import Path


class CutNetwork:
    """Edmonds–Karp maximum flow with the source side of the final minimum cut."""

    def __init__(self, size):
        self.out = [[] for _ in range(size)]

    def add(self, i, j, capacity):
        if i == j or not capacity:
            return
        forward = [j, len(self.out[j]), capacity]
        reverse = [i, len(self.out[i]), 0]
        self.out[i].append(forward)
        self.out[j].append(reverse)

    def minimum(self, source, sink):
        total_flow = 0
        while True:
            parent = [None] * len(self.out)
            queue = deque([source])
            parent[source] = (source, None)
            while queue and parent[sink] is None:
                node = queue.popleft()
                for index, (neighbor, _, capacity) in enumerate(self.out[node]):
                    if capacity and parent[neighbor] is None:
                        parent[neighbor] = (node, index)
                        queue.append(neighbor)
            if parent[sink] is None:
                return total_flow, [entry is not None for entry in parent]

            path = []
            node = sink
            while node != source:
                previous, index = parent[node]
                path.append((previous, index))
                node = previous
            flow = min(self.out[previous][index][2] for previous, index in path)
            for previous, index in path:
                neighbor, reverse_index, _ = self.out[previous][index]
                self.out[previous][index][2] -= flow
                self.out[neighbor][reverse_index][2] += flow
            total_flow += flow


def wing(row, remote, weight, windows, singleton, base_scale):
    """Minimize the annular cost plus the distance of each shift to its window."""
    source = 3 * len(row)
    sink = source + 1
    network = CutNetwork(sink + 1)
    total_weight = sum(weight[edge] for edge in row)
    # This exceeds the cost of a feasible cut, so threshold implications hold.
    hard_capacity = 1 + 5 * (base_scale + singleton) * (1 + total_weight) ** 2

    def threshold(index, level):
        # The source side means sigma[index] >= level. Only 0, 1, 2 need nodes
        # because the four allowed shifts are -1 through 2.
        if level <= -1:
            return source
        if level >= 3:
            return sink
        return 3 * index + level

    for index, edge in enumerate(row):
        lower, upper = windows[index]
        for level in (0, 1):
            network.add(threshold(index, level + 1), threshold(index, level), hard_capacity)
        for level in (0, 1, 2):
            node = threshold(index, level)
            if level <= lower:
                network.add(source, node, singleton * weight[edge])
            if level > upper:
                network.add(node, sink, singleton * weight[edge])

    remote_rank = {edge: index for index, edge in enumerate(remote)}
    for first, second in combinations(range(len(row)), 2):
        offset = int(remote_rank[row[first]] < remote_rank[row[second]])
        pair_cost = base_scale * weight[row[first]] * weight[row[second]]
        # Each separated threshold contributes once to the absolute signed difference.
        for level in range(-1, 4):
            one = threshold(second, level)
            other = threshold(first, level - offset)
            network.add(one, other, pair_cost)
            network.add(other, one, pair_cost)

    cost, source_side = network.minimum(source, sink)
    shifts = tuple(
        -1 + sum(source_side[threshold(index, level)] for level in (0, 1, 2))
        for index in range(len(row))
    )
    return cost, shifts


def source_data(rows, weights):
    if (
        not isinstance(rows, (list, tuple))
        or len(rows) != 3
        or not all(isinstance(row, (list, tuple)) for row in rows)
    ):
        raise ValueError("orders must contain exactly three clockwise endpoint lists")
    if not all(isinstance(edge, str) and edge for row in rows for edge in row):
        raise ValueError("each edge name must be a nonempty string")
    common, left, right = map(tuple, rows)
    if any(len(set(row)) != len(row) for row in (common, left, right)):
        raise ValueError("duplicate endpoint on a boundary circle")
    shared = set(left) & set(right)
    if len(shared) != 1:
        raise ValueError("exactly one edge must join the two remote circles")
    closing = next(iter(shared))
    if len(left) < 2 or len(right) < 2:
        raise ValueError("both old edge classes must be nonempty")
    if set(common) != (set(left) | set(right)) - {closing}:
        raise ValueError("every old edge must occur on the common and exactly one remote circle")
    if (
        not isinstance(weights, dict)
        or set(weights) != set(common) | {closing}
        or any(type(value) is not int or value < 1 for value in weights.values())
    ):
        raise ValueError("weights must give each edge a positive integer")

    def after_closing(row):
        index = row.index(closing)
        return row[index + 1 :] + row[:index]

    return common, after_closing(left), after_closing(right), closing


def cuts(rows, weights):
    common, left, right, _ = source_data(rows, weights)
    for coherent_remote, flexible_remote in ((left, right), (right, left)):
        coherent_edges = set(coherent_remote)
        total = sum(weights[edge] for edge in coherent_remote)
        for start in range(len(common)):
            row = common[start:] + common[:start]
            coherent = []
            flexible = []
            windows = []
            prefix_weight = 0
            mixed_cost = 0
            for edge in row:
                if edge in coherent_edges:
                    coherent.append(edge)
                    prefix_weight += weights[edge]
                else:
                    flexible.append(edge)
                    mixed_cost += weights[edge] * min(prefix_weight, total - prefix_weight)
                    # Below half choose 0, above half choose 1; a tie permits both.
                    doubled = 2 * prefix_weight
                    windows.append((int(doubled > total), int(doubled >= total)))
            yield mixed_cost, (coherent, coherent_remote), (flexible, flexible_remote), windows, row[0]


def branch(rows, weights, singleton=None, base_scale=1, switch_only=False):
    """Return a minimizing witness among all cuts of minimum mixed cost."""
    _, _, _, closing = source_data(rows, weights)
    if singleton is None:
        singleton = weights[closing]
    choices = list(cuts(rows, weights))
    minimum_mixed = min(choice[0] for choice in choices)
    best = None
    for mixed, (coherent, coherent_remote), (flexible, flexible_remote), windows, first in choices:
        if mixed != minimum_mixed:
            continue
        coherent_cost, coherent_shifts = wing(
            coherent, coherent_remote, weights, [(0, 0)] * len(coherent), singleton, base_scale
        )
        options = [windows]
        if switch_only:
            # One switch fixes all ties to a prefix of zeros followed by ones.
            first_switch = windows.count((0, 0))
            last_switch = len(windows) - windows.count((1, 1))
            options = [
                [(0, 0)] * switch + [(1, 1)] * (len(windows) - switch)
                for switch in range(first_switch, last_switch + 1)
            ]
        for flexible_windows in options:
            flexible_cost, flexible_shifts = wing(
                flexible, flexible_remote, weights, flexible_windows, singleton, base_scale
            )
            cost = base_scale * mixed + coherent_cost + flexible_cost
            if best is None or cost < best["cost"]:
                best = {
                    "cost": cost,
                    "mixed": mixed,
                    "coherent": coherent,
                    "flexible": flexible,
                    "first": first,
                    "windows": flexible_windows,
                    "co_sigma": coherent_shifts,
                    "flex_sigma": flexible_shifts,
                }
    return best


def summary(rows, w, compare=True):
    """Report the branch witness, deletion and clean-edge comparisons, and gap test."""
    common, left, right, closing = source_data(rows, w)
    exact = branch(rows, w)

    # A one-unit change in base cost outweighs the entire singleton load.
    scale = 1 + sum(w[edge] for edge in common)
    lexicographic_cost = branch(rows, w, singleton=1, base_scale=scale)["cost"]
    base, load = divmod(lexicographic_cost, scale)
    mixed_gap = reduce(gcd, (w[a] * w[c] for a in left for c in right))
    threshold = base + mixed_gap
    result = {
        "branch": exact,
        "base": base,
        "old_optimum_singleton_load": load,
        "lex_extension": base + w[closing] * load,
        "mixed_gap_threshold": threshold,
        "certified": exact["cost"] <= threshold,
    }

    # Fuse the remote cuffs along a clean closing edge, preserving cyclic order.
    left_order, right_order = tuple(rows[1]), tuple(rows[2])
    i, j = left_order.index(closing), right_order.index(closing)
    fused = left_order[:i] + right_order[j + 1 :] + right_order[:j] + left_order[i + 1 :]
    result["clean"] = wing(common, fused, w, [(0, 0)] * len(common), 0, 1)[0]
    if compare:
        result["single_switch"] = branch(rows, w, switch_only=True)["cost"]
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("instance", type=Path)
    args = parser.parse_args()
    instance = json.loads(args.instance.read_text())
    print(json.dumps(summary(instance["orders"], instance["weights"]), indent=2))
