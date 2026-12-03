"""Independent finite checks of prefix partitioning, capped joins and full witnesses."""
from itertools import combinations, product
from collections import Counter
from math import comb
from random import Random


def sphere(n,t):
    words=[sum(1<<i for i in positions) for positions in combinations(range(n),t)]
    return sorted(words,key=lambda x: tuple((x>>i)&1 for i in range(n)))


def prefix_blocks(n,t,last):
    prefix=ones=0
    for i in range(n):
        if last>>i&1:
            yield prefix, i+1, t-ones
            prefix |= 1<<i
            ones+=1
    yield last,n,0


def check_segments():
    count=0
    for n in range(10):
        for t in range(n+1):
            words=sphere(n,t)
            for u,last in enumerate(words,1):
                blocks=list(prefix_blocks(n,t,last))
                assert len(blocks)<=n+1
                got=[pre | x<<start for pre,start,w in blocks if w<=n-start
                     for x in sphere(n-start,w)]
                assert got==words[:u] and len(set(got))==u
                count+=1
    return count


def check_capped_joins():
    count=0
    for u,v,cap in product(range(27),range(27),range(1,16)):
        pairs=[(x,y) for x in range(min(cap,u)) for y in range(min(cap,v))][:cap]
        assert len(set(pairs))==min(cap,u*v)
        count+=1
    return count


def value(mask, cols):
    ans=0
    for i,col in enumerate(cols):
        if mask>>i&1:
            ans^=col
    return ans


def check_end_to_end():
    rng=Random(11903)
    tests=0
    heavy=0
    for n in range(4,16):
        for r in range(1,min(5,n)):
            for p in range(r+1):
                N=n-p
                Q=1<<(r-p)
                for t in range(0,N//2+1):
                    shell_size=comb(N,t)
                    for w in range(1,n//2+1):
                        Dmin=2*w+1+(p==0)
                        den=2*N*Dmin-p*N-4*t*(N-t)
                        if den<=0:
                            continue
                        K=2*N*Dmin//den
                        size=2*K*Q
                        if shell_size < size:
                            continue
                        cols=[1<<i for i in range(r)]+[rng.randrange(1<<r) for _ in range(n-r)]
                        words=sphere(N,t)[:size]
                        full=[x<<p | (value(x,cols[p:]) & ((1<<p)-1)) for x in words]
                        syndromes=[value(x,cols)>>p for x in full]
                        target=0
                        for j in range(1,r-p+1):
                            mask=(1<<j)-1
                            child=sum((s & mask)==target for s in syndromes)
                            if child<=K*(Q>>j):
                                target |= 1<<(j-1)
                            assert sum((s & mask)==target for s in syndromes)>K*(Q>>j)
                        chosen=[x for x,s in zip(full,syndromes) if s==target][:K+1]
                        win=next(x^y for x,y in combinations(chosen,2) if (x^y).bit_count()<=2*w)
                        assert win and value(win,cols)==0
                        heavy+=max(Counter(syndromes).values())>K+1
                        tests+=1
    return tests,heavy


if __name__=='__main__':
    print('Lexicographic initial shell segments:',check_segments())
    print('Capped Cartesian witness joins:',check_capped_joins())
    print('Full pivot-to-witness runs, runs with heavy fiber:',check_end_to_end())
