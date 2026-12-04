#!/usr/bin/env python3
"""Check the two-tube additivity formula with exact integers and the Python stdlib.

Compare three independent quantities: the pair objective over compressed shift
orders, the ordinary objective over the {0,1,2} fixed-foot domain of Lemma 26,
and the two annulus terms plus the weighted circular median. Endpoint orders
are clockwise as seen on all three boundaries of the punctured sphere.

python3 check_two_tubes.py
python3 check_two_tubes.py --instance matching.json

JSON input: {"orders": [[...], [...], [...]], "weights": {"edge-name": 2, ...}}.
The first row is the shared boundary; every named edge must also occur in exactly
one of the two other rows. The direct enumeration is intended for small instances.
"""
import argparse
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path
from random import Random


def compressed(n):
    """Enumerate all ordered partitions, encoded by consecutive ranks starting at 0."""
    if n == 0:
        yield ()
        return
    for prior in compressed(n - 1):
        levels = 1 + max(prior, default=-1)
        for level in range(levels):
            yield prior + (level,)
        for new in range(levels + 1):
            yield tuple(x + (x >= new) for x in prior) + (new,)


def ternary(n):
    return (p for p in product(range(3), repeat=n) if not p or min(p)==0)


def pairs_for(order, group, weights):
    rank = {e:i for i,e in enumerate(order)}
    return [(e,f,rank[f]<rank[e],weights[e]*weights[f])
            for e,f in combinations(group,2)]


def local_signature(shifts, pairs):
    return tuple(shifts[f]-shifts[e]+inv for e,f,inv,_ in pairs)


def leaf_minimum(center, leaf, weights, mode):
    """Return a cache of leaf-completion costs for a fixed center signature."""
    group=tuple(e for e in center if e in leaf)
    pairs=pairs_for(leaf,group,weights)
    masses=[p[3] for p in pairs]
    assignments=compressed(len(leaf)) if mode=='pair' else ternary(len(leaf))
    profiles={local_signature(dict(zip(leaf,v)),pairs) for v in assignments}

    @lru_cache(maxsize=None)
    def cost(shared):
        if mode=='pair':
            # Observation 20 has precisely two disjoint signatures, (0,1) and (1,0).
            return min(sum(w for x,y,w in zip(shared,ys,masses)
                           if not ((x==0 and y==1) or (x==1 and y==0)))
                       for ys in profiles)
        # Equation (8) chooses the preferred clockwise order of the first named
        # tube end; equivalently, take the smaller L1-distance to (0,1) and (1,0).
        # The latter expression is symmetric, so the center may be either end.
        return min(sum(w*min(abs(x)+abs(y-1),abs(x-1)+abs(y))
                       for x,y,w in zip(shared,ys,masses)) for ys in profiles)

    return cost,pairs_for(center,group,weights)


def exact(orders,weights,mode):
    center, red, blue=orders
    red_cost,red_pairs=leaf_minimum(center,red,weights,mode)
    blue_cost,blue_pairs=leaf_minimum(center,blue,weights,mode)
    mixed=[(a,b,center.index(b)<center.index(a),weights[a]*weights[b]) for a in red for b in blue]
    best=None
    for ranks in (compressed(len(center)) if mode=='pair' else ternary(len(center))):
        x=dict(zip(center,ranks))
        # a = UV (outgoing at U); b = WU (incoming at U).
        mixed_cost=0
        for a,b,before,w in mixed:
            abs_diff=abs(x[a]-x[b]-before)
            mixed_cost+=w*(abs_diff!=0 if mode=='pair' else abs_diff)
        if best is not None and mixed_cost>=best: continue
        val=mixed_cost+red_cost(local_signature(x,red_pairs))+blue_cost(local_signature(x,blue_pairs))
        best=val if best is None else min(val,best)
    return best


def annulus(center,leaf,w):
    # After filling the third hole the signed crossing count is the difference of
    # edge shifts plus the two endpoint order corrections minus one (source Eq. 13).
    # At a simple optimum all signed counts lie in {-1,0,1}, giving shift spread <=2.
    edges=sorted(leaf)
    terms=[(i,j,(center.index(edges[j])<center.index(edges[i]))+
                (leaf.index(edges[j])<leaf.index(edges[i]))-1,w[edges[i]]*w[edges[j]])
           for i,j in combinations(range(len(edges)),2)]
    return min(sum(mass*abs(a[j]-a[i]+s) for i,j,s,mass in terms) for a in ternary(len(leaf)))


def median(center,red,w):
    pos=0;marks=[0];demands=[]
    for e in center:
        if e in red:
            pos+=w[e];marks.append(pos)
        else:
            demands.append((pos,w[e]))
    return min(sum(mass*min(abs(t-r),pos-abs(t-r)) for t,mass in demands) for r in marks)


def check(orders,weights):
    if len(orders)!=3: raise ValueError("three cyclic orders required")
    center,red,blue=orders
    if (len(set(center))!=len(center) or len(red)+len(blue)!=len(center)
            or set(red)&set(blue) or set(red)|set(blue)!=set(center)
            or set(weights)!=set(center) or any(type(w) is not int or w<=0 for w in weights.values())):
        raise ValueError("expected a positive-weight matching with the first boundary shared")
    direct=exact(orders,weights,"pair"),exact(orders,weights,"ordinary")
    terms=median(center,red,weights),annulus(center,red,weights),annulus(center,blue,weights)
    if direct!=(sum(terms),sum(terms)):
        raise ValueError(f"mismatch: {orders}, {weights}, direct={direct}, terms={terms}")
    return direct,terms


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--instance",type=Path)
    args=parser.parse_args()
    if args.instance:
        data=json.loads(args.instance.read_text())
        print(check(data["orders"],data["weights"]))
        return
    rng=Random(625459)
    cases=0
    for na,nb,tests in [(0,0,1),(3,0,4),(1,3,6),(2,2,6),(3,2,12),(3,3,10),(4,2,5),(4,3,3)]:
        for i in range(tests):
            r=[f"a{k}" for k in range(na)];b=[f"b{k}" for k in range(nb)]
            center=r+b
            for row in (center,r,b):rng.shuffle(row)
            weights={e:rng.randint(1,11) for e in center}
            check((center,r,b),weights)
            cases+=1
    print(f"{cases} exact two-tube comparisons passed.")

if __name__=="__main__":
    main()
