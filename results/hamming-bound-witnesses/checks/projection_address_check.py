"""Verify exact coverage and bucket-load expectations for toy projected rectangles."""
from itertools import product
from math import comb
from prefix_product_check import rectangles,sphere_bits,placed_suffix

def syndrome(columns,x):
    s=0
    for i,a in enumerate(columns):
        if x>>i&1: s ^= a
    return s

def main():
    valid,pretest=0,0
    for columns in product(range(4),repeat=5):
        n=len(columns)
        if len({syndrome(columns,x) for x in range(1<<n)})<4:
            continue
        for w in (1,2):
            for K in (1,2,4):
                pieces=[rect for j in range(w+1) for rect in rectangles(n,j,K)]
                tables=[]
                for l,a,b,r,z in pieces:
                    table=[(x,syndrome(columns,x)) for x in sphere_bits(l,a)]
                    if len(set(s for _,s in table))!=len(table):
                        pretest+=1
                        break
                    tables.append((l,b,r,z,table))
                else:
                    for l,b,r,z,table in tables:
                        for x,s in table:
                            # All linear maps F_2^2 --> F_2^log(K).
                            loads=[]
                            for projection in product(range(K),repeat=2):
                                h=lambda t:syndrome(projection,t)
                                loads.append(sum(h(t)==h(s) for _,t in table))
                            expected=1+(len(table)-1)/K
                            assert sum(loads)==round(len(loads)*expected)
                    for projection in sorted({(1%K,1%K),(0,1%K),(K-1,1%K)}):
                        h=lambda t:syndrome(projection,t)
                        outputs=[]
                        for target in range(K):
                            for l,b,r,z,table in tables:
                                for y in sphere_bits(r,z):
                                    suffix=placed_suffix(l,b,y)
                                    for x,s in table:
                                        if h(s)==target^h(syndrome(columns,suffix)):
                                            value=x|suffix
                                            assert h(syndrome(columns,value))==target
                                            outputs.append(value)
                        assert len(outputs)==len(set(outputs))==sum(comb(n,j) for j in range(w+1))
                    valid+=1
    print(valid,'toy dictionaries verified;',pretest,'left tables detected a valid full-syndrome collision')
if __name__=='__main__':main()
