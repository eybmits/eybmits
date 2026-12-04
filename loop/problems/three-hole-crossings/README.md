# Three-hole crossing numbers · working proofs

The [selected conjecture](../three-hole-crossings.json) asks whether counting each crossing pair once can give a smaller optimum than counting every crossing point. Prescribed boundary orders and positive integer weights are part of the question. The complete conjecture remains open in this investigation. [Source, §6](https://arxiv.org/html/2612.05732v1#S6)

## Results from the first hour

- For arbitrarily many edges, if one pair of holes carries no edges, the two optima agree. The common value is the sum of two ordinary annulus optima and a weighted circular median. [Proof and four-edge boundary example](two-tubes.md)
- For every input with at most seven edges, arbitrary orders and arbitrary positive integer weights, the two optima agree. The finite comparison covers 504 layouts for the four fully occupied seven-edge signatures. A separate direct comparison with simple drawings checked the nontrivial smaller families. An eight-edge example explains how the weights can pay for giving up some disjoint pairs. [Proof, counts and witnesses](small-cores.md)
- Equality also holds when some pair-optimal drawing has a split crossing graph. The argument routes the curves through a disk decomposition whose dual graph has cycle rank two. It uses a fixed-endpoint proof that the canonical tripod arcs realize geometric intersection numbers. [Split condition](split-crossing-graph.md) · [Arc normalization](tripod-geometric-intersection.md)

A path of protected pairs can force arbitrarily many crossings on one other pair. A general proof must allow changes to which pairs cross. With one closing edge, varying its weight exposes an intermediate regime where an optimal drawing sacrifices some base cost and still crosses the closing edge. [Protected path](protected-path.md) · [Heavy closing edge](heavy-singleton.md) · [Light closing edge, proof draft](light-singleton-draft.md) · [Exact intermediate example](singleton-breakpoints.md)

## Reproduction

From this directory, the C++17 and Python checks use their standard libraries.

```sh
c++ -O3 -std=c++17 finite_support.cpp -o /tmp/tripod-support
/tmp/tripod-support 5 1 1
/tmp/tripod-support 4 2 1
/tmp/tripod-support 3 3 1
/tmp/tripod-support 3 2 2
/tmp/tripod-support 4 3 1 0
python3 check_two_tubes.py
/tmp/tripod-support 4 3 1 373 --masks | python3 singleton_profile.py 1 2 4 8 3 5 7
```

With Lean 4.35.0, run the three standard-library files from the toolchain directory.

```sh
cd lean
lean CircularParity.lean
lean TripodArithmetic.lean
lean EightEdge.lean
```

The formal statements cover the parity lower bound, shift compression, sum/difference formula, and exact eight-edge redraws and their arithmetic. The surface topology, two-collar construction, reduction to unit strands, and C++ enumeration have written or executable checks. The draft's independent clamping lemmas use Mathlib and can be replayed from the existing pinned project after its dependencies are installed. [Mathlib pin](../../../results/complete-graph-xz/lean/lakefile.toml)

```sh
# From the repository root
(cd results/complete-graph-xz/lean && lake env lean ../../../loop/problems/three-hole-crossings/lean/LightClamp.lean)
```
