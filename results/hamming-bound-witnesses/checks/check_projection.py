"""Enumerate kernel moments and optimum affine label probabilities."""
from fractions import Fraction as F
from collections import Counter
from itertools import product


def xor_columns(columns, mask):
    out = 0
    for i, col in enumerate(columns):
        if (mask >> i) & 1:
            out ^= col
    return out


def check_projected_labels():
    checks = 0
    ensembles = 0
    for n in range(2, 5):
        left = [0] + [1 << i for i in range(n//2)]
        right = [0] + [1 << i for i in range(n//2,n)]
        size = len(left)+len(right)
        for m in range(1,n+1):
            q = 1 << m
            if m == n:
                # All invertible maps are relabelings of syndromes in these checks.
                maps = [list(range(1<<n))]
            else:
                maps = []
                for cols in product(range(q),repeat=n):
                    images = [xor_columns(cols, mask) for mask in range(1 << n)]
                    if len(set(images)) == q:
                        maps.append(images)
            plant_pair_counts = [Counter(v[x^y] for x in left for y in right) for v in maps]
            for hist in plant_pair_counts:
                mean = sum(F(z,z) for z in hist.values())/(len(left)*len(right))
                assert mean <= F(q,len(left)*len(right))
            kernel = 1 << (n-m)
            p1 = F(kernel-1,(1<<n)-1)
            p2 = p1*F(kernel-2,(1<<n)-2) if kernel>1 else F(0)
            for xstar,ystar in product(left,right):
                target = xstar^ystar
                summed_second = 0
                stats = set()
                for v in maps:
                    counts = Counter([v[x] for x in left]+[v[target]^v[y] for y in right])
                    fstar = counts[v[xstar]]
                    summed_second += (fstar-2)**2
                    hist = tuple(sorted(counts.values()))+(0,)*(q-len(counts))
                    stats.add((hist,fstar))
                assert F(summed_second,len(maps)) == (size-2)*p1+(size-2)*(size-3)*p2
                for f,fstar in stats:
                    varsum = sum(z*z for z in f)-F(size*size,q)
                    if not varsum:
                        continue
                    if q >= 2*size:
                        assert varsum >= F(size,2)
                    centered = fstar-F(size,q)
                    leverage = F(1,q)+centered**2/varsum
                    baselines = [F(-3,4), F(0), F(1), F(3,2), F(21)]
                    if centered:
                        optimum = F(size,q)-varsum/(q*centered)
                        baselines.append(optimum)
                    for baseline in baselines:
                        prob = (fstar-baseline)**2/sum((z-baseline)**2 for z in f)
                        assert prob <= leverage
                        if centered and baseline == optimum:
                            assert prob == leverage
                    checks += 1
                ensembles += 1
    return ensembles,checks


if __name__ == '__main__':
    print('Projection ensembles and affine probability checks:', check_projected_labels())
