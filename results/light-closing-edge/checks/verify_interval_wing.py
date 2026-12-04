"""Independent checks of the singleton wing certificate in the original tripod model."""

from itertools import combinations, product
import json
from pathlib import Path
from random import Random

from interval_certificate import branch, source_data, summary


def rank_assignments(row):
    """Enumerate all endpoint shifts with occupied levels 0 through k for some k."""
    for shifts in product(range(len(row)), repeat=len(row)):
        levels = set(shifts)
        if levels == set(range(len(levels))):
            yield dict(zip(row, shifts))


def same(x, y, i, j, r, s):
    """Crossings of two edges in the same tube, with shifts at its two ends."""
    common_difference = x[j] - x[i] + int(r.index(j) < r.index(i))
    remote_difference = y[j] - y[i] + int(s.index(j) < s.index(i))
    return min(
        abs(common_difference) + abs(remote_difference - 1),
        abs(common_difference - 1) + abs(remote_difference),
    )


def mixed(outgoing, incoming, x, r):
    before = int(r.index(incoming) < r.index(outgoing))
    return abs(x[outgoing] - x[incoming] - before)


def direct_cost(orders, weights, point):
    """Return mixed old pair cost, total pair cost, point cost and singleton load."""
    common, left, right = orders
    common_shifts, left_shifts, right_shifts = point
    (closing,) = set(left) & set(right)
    left_edges = [edge for edge in common if edge in left]
    right_edges = [edge for edge in common if edge in right]

    crossings = {
        (a, c): mixed(a, c, common_shifts, common)
        for a in left_edges
        for c in right_edges
    }
    mixed_cost = sum(weights[a] * weights[c] for (a, c), count in crossings.items() if count)
    for edges, remote, shifts in (
        (left_edges, left, left_shifts),
        (right_edges, right, right_shifts),
    ):
        for a, c in combinations(edges, 2):
            crossings[a, c] = same(common_shifts, shifts, a, c, common, remote)

    for edge in left_edges:
        crossings[closing, edge] = mixed(closing, edge, left_shifts, left)
    for edge in right_edges:
        crossings[closing, edge] = mixed(edge, closing, right_shifts, right)

    pair_cost = 0
    point_cost = 0
    load = 0
    for (first, second), count in crossings.items():
        if count:
            pair_weight = weights[first] * weights[second]
            pair_cost += pair_weight
            point_cost += pair_weight * count
            if first == closing:
                load += weights[second]
    return mixed_cost, pair_cost, point_cost, load


def verify_witness(orders, w, record):
    """Rebuild the endpoint shifts and evaluate the witness independently of the cut."""
    common, left, right = map(tuple, orders)
    (closing,) = set(left) & set(right)
    left_edges = set(left) - {closing}
    right_edges = set(right) - {closing}
    witness = record["branch"]

    def rotate_to(row, first):
        index = row.index(first)
        return row[index:] + row[:index]

    common = rotate_to(common, witness["first"])
    left = rotate_to(left, closing)
    right = rotate_to(right, closing)
    common_shifts = {edge: 0 for edge in witness["coherent"]}
    left_shifts = {closing: 0}
    right_shifts = {closing: -1}

    for edge, sigma in zip(witness["coherent"], witness["co_sigma"]):
        remote_shifts = left_shifts if edge in left_edges else right_shifts
        remote_shifts[edge] = sigma
    for edge, sigma, (lower, upper) in zip(
        witness["flexible"], witness["flex_sigma"], witness["windows"]
    ):
        projected = min(upper, max(lower, sigma))
        common_shifts[edge] = projected - int(edge in right_edges)
        remote_shifts = left_shifts if edge in left_edges else right_shifts
        remote_shifts[edge] = sigma - projected

    mixed_cost, pair_cost, point_cost, load = direct_cost(
        (common, left, right), w, (common_shifts, left_shifts, right_shifts)
    )
    assert mixed_cost == witness["mixed"] and pair_cost == point_cost == witness["cost"]
    return load


def test_small():
    rng = Random(464082)
    count = 0
    for left_size, right_size, repeats in ((1, 1, 5), (2, 1, 5), (2, 2, 12)):
        for _ in range(repeats):
            left_edges = [f"a{i}" for i in range(left_size)]
            right_edges = [f"c{i}" for i in range(right_size)]
            common = left_edges + right_edges
            rows = [common, left_edges + ["b"], right_edges + ["b"]]
            for row in rows:
                rng.shuffle(row)
            weights = {edge: rng.randint(1, 5) for edge in common + ["b"]}
            if count % 2 == 0:
                for edge in right_edges:
                    weights[edge] = 2

            # Minimize mixed cost first and pair cost second in the original model.
            assignments = [list(rank_assignments(row)) for row in rows]
            minimum = min(
                direct_cost(rows, weights, point)[:2] for point in product(*assignments)
            )
            witness = branch(rows, weights)
            assert (witness["mixed"], witness["cost"]) == minimum, (rows, weights, witness, minimum)
            verify_witness(rows, weights, {"branch": witness})
            count += 1
    return count


def check_validation():
    rows = [["a", "c"], ["a", "b"], ["b", "c"]]
    weights = {"a": 1, "b": 2, "c": 3}
    invalid_inputs = []
    for index in range(3):
        duplicate = [row.copy() for row in rows]
        duplicate[index].append(duplicate[index][0])
        invalid_inputs.append((duplicate, weights))
    invalid_inputs.extend(
        [
            ([["a"], ["a", "b"], ["b"]], {"a": 1, "b": 1}),
            ([["c"], ["b"], ["b", "c"]], {"c": 1, "b": 1}),
        ]
    )
    for invalid_weight in [0, -1, True, 1.5]:
        invalid_inputs.append((rows, {**weights, "b": invalid_weight}))
    for orders, candidate_weights in invalid_inputs:
        try:
            source_data(orders, candidate_weights)
        except ValueError:
            continue
        raise AssertionError(("accepted invalid input", orders, candidate_weights))
    return len(invalid_inputs)


if __name__ == "__main__":
    path = Path(__file__).with_name("balanced-intermediate-witness.json")
    instance = json.loads(path.read_text())
    weights = instance["weights"]
    report = summary(instance["orders"], weights)
    # Convert returned tuples to lists before comparing with the stored JSON.
    assert json.loads(json.dumps(report)) == instance["evaluation"]
    load = verify_witness(instance["orders"], weights, report)
    assert (
        report["branch"]["cost"],
        report["lex_extension"],
        report["clean"],
        report["single_switch"],
        report["mixed_gap_threshold"],
    ) == (1475, 1491, 1479, 1483, 1481)
    cost = report["branch"]["cost"]
    deletion_cost = cost - load * weights["b"]
    print(f"Nine-edge witness: cost {cost}, singleton load {load}, deletion cost {deletion_cost}.")
    print(
        f"{test_small()} independent exhaustive tripod comparisons passed; "
        f"{check_validation()} malformed inputs rejected."
    )
