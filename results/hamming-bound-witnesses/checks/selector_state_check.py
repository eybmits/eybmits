"""Exact integer check of the countable Fourier branches before common scalar normalization."""
import random
from math import comb, isqrt
from prefix_product_check import rectangles,sphere_bits
from projection_address_check import syndrome

def walsh(z):
    n=len(z)
    values=list(z)
    stride=1
    while stride<n:
        for k in range(0,n,2*stride):
            for j in range(k,k+stride):
                a,b=values[j],values[j+stride]
                values[j],values[j+stride]=a+b,a-b
        stride*=2
    return values

def main():
    rng=random.Random(2027)
    count=0
    for n in range(3,10):
        for m in range(1,n):
            q=2**m
            # independent pivots, then random columns and a random permutation
            cols=[1<<i for i in range(m)]+[rng.randrange(q) for _ in range(n-m)]
            rng.shuffle(cols)
            v=0
            while sum(comb(n,j) for j in range(v+1))<=q:v+=1
            ball=sum((sphere_bits(n,j) for j in range(v+1)),[])
            f=[0]*q
            for x in ball:f[syndrome(cols,x)]+=1
            excess=[y-1 for y in f]
            X=walsh(excess)
            F=sum(max(0,y) for y in excess)
            rects=[]
            for j in range(v+1):
                B=isqrt(comb(n,j)-1)+1
                rects.extend(rectangles(n,j,B))
            arms=[]
            for l,a,b,r,z in rects:
                for d in (sphere_bits(l,a),[y<<(l+1) for y in sphere_bits(r,z)]):
                    g=[0]*q
                    for x in d:g[syndrome(cols,x)]+=1
                    arms.append(walsh(g))
            denom=2*len(rects)*F
            branches=[[0 for _ in range(q)] for arm in arms]
            for t,x in enumerate(X):
                if x==0:continue
                i=max(range(len(arms)),key=lambda i:abs(arms[i][t]))
                W=arms[i][t]
                assert x*x<=denom*W*W
                # Loading x/W onto the existing W amplitude cancels W exactly.
                assert (W*x) % W==0
                branches[i][t]=(W*x)//W
            post=[sum(row[t] for row in branches) for t in range(q)]
            assert post==X
            assert walsh(post)==[q*e for e in excess]
            count+=1
    print(count,"full-rank small code matrices passed exact branch amplitude and reconstruction checks")
if __name__=='__main__':main()
