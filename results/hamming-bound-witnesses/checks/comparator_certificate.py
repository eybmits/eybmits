"""Certify the pivot/packing exponents with outward-rounded interval bounds.

Only Python's standard library is required. Decimal logarithms are correctly
rounded. The floats below propose a rational witness that is checked afresh.
"""
from decimal import Decimal as D, getcontext, ROUND_CEILING
from functools import cache
from math import sqrt, comb
from collections import defaultdict
from itertools import combinations, product
import argparse

getcontext().prec = 52


@cache
def entropy_bounds(x):
    if x == 0:
        return D(0), D(0)
    if x == D('.5'):
        return D(1), D(1)
    if not 0 < x < D('.5'):
        raise ValueError(x)
    y = 1-x
    # Round each monotone arithmetic operation outwards. Both coefficients
    # are nonnegative and the negative logarithms are nonnegative.
    def neglog_bounds(t):
        v = -t.ln()
        return v.next_minus(), v.next_plus()
    lx, ux = neglog_bounds(x)
    ly, uy = neglog_bounds(y)
    lo = ((x*lx).next_minus() + (y*ly).next_minus()).next_minus()
    hi = ((x*ux).next_plus() + (y*uy).next_plus()).next_plus()
    den = D(2).ln()
    return (lo/den.next_plus()).next_minus(), (hi/den.next_minus()).next_plus()


def check(bins, b):
    if not 1 <= bins <= 10000000:
        raise ValueError('Use between 1 and 10,000,000 bins')
    denominator = 2*bins
    for prime in (2,5):
        while denominator % prime == 0:
            denominator //= prime
    if denominator != 1:
        raise ValueError('Bin endpoints must be exact finite decimals')
    n_direct = n_pivot = n_poly = 0
    min_volume = D(1)
    min_dist = D(1)
    for i in range(bins):
        low, up = D(i)/(2*bins), D(i+1)/(2*bins)
        rate = entropy_bounds(up)[1]
        if rate <= b:
            n_direct += 1
            continue
        # A logarithmic-dimensional subcode on r+O(log n) coordinates
        # has a nonzero word of weight at most r/2+O(log n).
        if 4*low > rate:
            n_poly += 1
            continue
        # Parameter units throughout are fractions of the original length.
        # Round UP on a decimal grid to make residual redundancy at most b.
        eps = D('.00000001')
        p = ((rate-b)/eps).to_integral_value(rounding=ROUND_CEILING)*eps + eps
        if not 0 < p < entropy_bounds(low)[0]:
            raise AssertionError(('pivot count',i,p))
        d = 1-p
        c = float((low-p/4)/d)
        if c <= 0:
            raise AssertionError(('distance impossible',i,p))
        z0 = (1-sqrt(max(0.,1-4*c)))/2
        z = min(D('.5'), D(format(z0, '.11f'))) - eps
        # p, z, d, low have at most 12 decimal digits each after the point.
        # All rational expressions in the distance row are exact at 52 digits.
        distance_gap = 2*low-p/2-2*d*z*(1-z)
        vol_lo = (d*entropy_bounds(z)[0]).next_minus()
        vol_gap = (vol_lo - (rate-p).next_plus()).next_minus()
        if distance_gap <= 0 or vol_gap <= 0 or rate-p > b:
            raise AssertionError(('packing',i,low,up,p,z,vol_gap,distance_gap))
        min_volume = min(min_volume,vol_gap)
        min_dist = min(min_dist,distance_gap)
        n_pivot += 1
    return n_direct,n_pivot,n_poly,min_volume,min_dist


def finite():
    # Enumerate full-rank matrices in systematic form with up to two rows
    # and up to five columns; all other matrices are row/column equivalent
    # to one of these. For each pivot choice test the shell and all its fibers.
    checks = matching = 0
    for r in range(1,3):
        for n in range(r+1,6):
            for tail in product(range(1<<r),repeat=n-r):
                cols = tuple(1<<i for i in range(r))+tail
                for p in range(r+1):
                    fcols=cols[p:]
                    N=n-p
                    for t in range(0,N+1):
                        buckets=defaultdict(list)
                        for a in combinations(range(N),t):
                            v=0
                            y=0
                            for coord in a:
                                v |= 1<<coord
                                y ^= fcols[coord]
                            full=(v<<p)+(y% (1<<p))
                            buckets[y>>p].append(full)
                            s=0
                            for i in range(n):
                                if (full>>i)&1:
                                    s ^= cols[i]
                            assert s == (y>>p)<<p
                        for w in range(n//2+1):
                            Dmin=2*w+1+int(p==0)
                            den=2*N*Dmin-p*N-4*t*(N-t)
                            if den<=0:
                                continue
                            K=(2*N*Dmin)//den
                            for bucket in buckets.values():
                                M=len(bucket)
                                total=sum((a^b).bit_count() for a,b in product(bucket,repeat=2))
                                assert 2*N*total <= M*M*(p*N+4*t*(N-t))
                                # Greedy maximal matching leaves an independent set.
                                unmatched=[]
                                for v in bucket:
                                    partner=next((x for x in unmatched if (v^x).bit_count()<=2*w),None)
                                    if partner is None:
                                        unmatched.append(v)
                                    else:
                                        unmatched.remove(partner)
                                assert len(unmatched)<=K
                                checks+=1
                            if comb(N,t) >= 2*K*(1<<(r-p)):
                                matching+=1
    return checks,matching


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bins', type=int, default=100000)
    parser.add_argument('--residual-bits',type=D,default=D('.2565'))
    args=parser.parse_args()
    results=check(args.bins,args.residual_bits)
    a,b,c,vg,dg=results
    print(f'{args.bins} equal intervals on [0,1/2].')
    print(f'{a} direct, {b} pivot/packing, {c} logarithmic shortening.')
    print(f'Minimum pivot volume slack {vg:.6E}, distance slack {dg:.6E}.')
    print(f'Quantum exponent <= {args.residual_bits/3}; classical exponent <= {args.residual_bits/2}.')
    print('Finite (fiber checks, dense shell parameter/matrix cases):',finite())
