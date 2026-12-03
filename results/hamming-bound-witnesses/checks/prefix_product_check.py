"""Exhaustive small checks of balanced constant-weight rectangles and selected Fourier arms."""
from math import comb, isqrt
import random

def choose(n, w):
    return comb(n, w) if 0 <= w <= n else 0

def rectangles(n, w, threshold):
    N=choose(n,w)
    if N <= threshold:
        return [(n, w, 0, 0, 0)] # whole sphere as left factor, no pivot
    if threshold==1:
        return [(0, 0, None, n, w)]  # empty left factor and no pivot bit
    out=[]
    for t in range(1,n+1):
        for a in range(t+1):
            for b in (0,1):
                left=choose(t-1,a-b)
                right=choose(n-t,w-a)
                if 0 < left < threshold <= choose(t,a) and right:
                    out.append((t-1,a-b,b,n-t,w-a))
    return out

def placed_suffix(left_length,pivot,suffix):
    if pivot is None:
        return suffix << left_length
    return (pivot << left_length) | (suffix << (left_length+1))

def sphere_bits(n,j):
    return [i for i in range(1<<n) if i.bit_count()==j]

def main():
    rng=random.Random(777)
    cases=0
    for n in range(1,13):
        for j in range(n+1):
            total=comb(n,j)
            for threshold in sorted({1,2,max(1,isqrt(total)), max(1,isqrt(total)+1), max(1,total//3),total}):
                cells=rectangles(n,j,threshold)
                seen=set()
                for l,a,b,r,z in cells:
                    L,R=comb(l,a),comb(r,z)
                    assert L<=threshold and R<=max(1,n*total/threshold)
                    for x in sphere_bits(l,a):
                        for y in sphere_bits(r,z):
                            word=x | placed_suffix(l,b,y)
                            assert word not in seen
                            seen.add(word)
                assert seen==set(sphere_bits(n,j))
                for _ in range(2):
                    u=rng.randrange(1<<n)
                    signed=lambda v: 1-2*((v&u).bit_count()%2)
                    full=sum(signed(x) for x in seen)
                    rectsum=0
                    biggest=0
                    for l,a,b,r,z in cells:
                        A=sum(signed(x) for x in sphere_bits(l,a))
                        B=sum(signed(x<<(l+(b is not None))) for x in sphere_bits(r,z))
                        rectsum+= A * signed((b or 0)<<l) * B
                        biggest=max(biggest,abs(A),abs(B))
                    assert full==rectsum
                    assert abs(full)<=len(cells)*biggest**2
                cases+=1
    print(f"{cases} exact spheres/thresholds checked for coverage, disjointness, list sizes and Walsh products")
if __name__=='__main__': main()
