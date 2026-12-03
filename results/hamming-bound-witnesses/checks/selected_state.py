"""Small full flag-and-arm state-vector checks for the read-only construction."""
import math
import random
import numpy as np
from prefix_product_check import rectangles, sphere_bits
from projection_address_check import syndrome
from selector_state_check import walsh


def kraw(d,j,a):
    return sum((-1)**b * math.comb(a,b)*math.comb(d-a,j-b)
               for b in range(max(0,j-d+a), min(a,j)+1))


def check(columns,m):
    n,q=len(columns),1<<m
    v=next(v for v in range(n+1) if sum(math.comb(n,j) for j in range(v+1))>q)
    ball=[x for x in range(1<<n) if x.bit_count()<=v]
    counts=np.bincount([syndrome(columns,x) for x in ball],minlength=q)
    E=counts-1
    F=sum(max(int(y),0) for y in E)
    Gamma=1<<(F-1).bit_length()
    X=[]
    for t in range(q):
        j=sum((t & c).bit_count()%2 for c in columns)
        X.append(sum(kraw(n,i,j) for i in range(v+1))-(q if t==0 else 0))
    arm_weights=[]
    fourier=[]
    for j in range(v+1):
        for l,a,p,r,b in rectangles(n,j,math.isqrt(math.comb(n,j)-1)+1):
            for arm in (sphere_bits(l,a),[y<<(l+(p is not None)) for y in sphere_bits(r,b)]):
                labels=[syndrome(columns,z) for z in arm]
                if len(set(labels))!=len(arm):
                    seen={}
                    for z,s in zip(arm,labels):
                        if s in seen:
                            diff=z^seen[s]
                            assert diff and diff.bit_count()<=2*v and syndrome(columns,diff)==0
                            return 'collision',0.
                        seen[s]=z
                N=len(arm)
                # In an injective branch each input label survives in the
                # syndrome register exactly once after erasing its unique inverse.
                spectrum=walsh(np.bincount(labels,minlength=q))
                fourier.append(spectrum)
                arm_weights.append(N)
    W=np.array(fourier)
    X=np.array(X)
    J=len(W)
    L=J//2
    sizes=np.array(arm_weights)
    S=max(sizes)
    B=math.sqrt(2*L*Gamma)
    state=W/np.sqrt(J*q*sizes[:,None])
    assert abs(float(np.sum(state**2))-1)<1e-12
    choices=np.argmax(abs(W),axis=0)
    flags=np.zeros_like(state)
    for t,i in enumerate(choices):
        if X[t]:
            a=X[t]/(B*W[i,t])*math.sqrt(sizes[i]/S)
            assert abs(a)<=1+1e-12
            flags[i,t]=a
    good=state*flags
    bad=state*np.sqrt(np.maximum(0.,1-flags*flags))
    assert abs(float(np.sum(good**2+bad**2))-1)<1e-12
    # After reversible XOR by the selected index on the good sector, only
    # the all-zero arm label remains. Distinct frequencies stay orthogonal.
    good_zero=good[choices,np.arange(q)]
    assert abs(float(np.sum(good_zero**2))-float(np.sum(good**2)))<1e-12
    p=float(good_zero @ good_zero)
    cal=float(E @ E)/(J*S*B*B)
    assert abs(p-cal)<1e-12
    final=np.array(walsh(good_zero))/math.sqrt(q*p)
    tv=float(sum(abs(final**2-E**2/(E@E)))/2)
    assert tv<1e-11
    return 'state',tv


if __name__=='__main__':
    rng=random.Random(7334)
    kinds={'collision':0,'state':0}
    max_tv=0
    for n in range(3,11):
        for m in range(1,min(n,8)):
            for _ in range(5):
                cols=[1<<i for i in range(m)]+[rng.randrange(1<<m) for j in range(n-m)]
                rng.shuffle(cols)
                kind,tv=check(cols,m)
                kinds[kind]+=1
                max_tv=max(max_tv,tv)
    assert min(kinds.values())>0
    print(kinds,'maximum numerical total variation',max_tv)
