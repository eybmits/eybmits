"""Exact four-list collision search for the Hamming-bound promise.

The tests exhaust all full-rank matrices on up to four columns (up to row basis)
and verify every projected fiber for fixed-weight layers on larger seeded examples.
Python standard library only.
"""
from collections import Counter
from heapq import heapify, heappop, heappush
from itertools import combinations, groupby, product
from math import comb
from random import Random


def square_cells(start, length, weight):
    """Yield (fixed one-bits, first segment, second segment) of each rectangle."""
    size = comb(length, weight)
    if size == 1:
        mask = ((1 << length) - 1) << start if weight else 0
        yield mask, (start, 0, 0), (start, 0, 0)
        return
    for cut in range(1, length + 1):
        for used in range(max(0, weight - (length - cut)), min(weight, cut) + 1):
            if comb(cut, used) ** 2 < size:
                continue
            for bit in (0, 1):
                prev = used - bit
                if not 0 <= prev < cut or comb(cut-1, prev)**2 >= size:
                    continue
                yield (bit << (start+cut-1), (start, cut-1, prev),
                       (start+cut, length-cut, weight-used))


def quarter_cells(n, weight):
    for fixed, left, right in square_cells(0, n, weight):
        for left_fix, a, b in square_cells(*left):
            for right_fix, c, d in square_cells(*right):
                yield fixed | left_fix | right_fix, (a,b,c,d)


def vectors(segment):
    start, length, weight = segment
    for inds in combinations(range(start, start + length), weight):
        yield sum(1 << i for i in inds)


def project(v, columns, mask):
    total = 0
    while v:
        low = v & -v
        total ^= columns[low.bit_length() - 1]
        v -= low
    return total & mask


class Trie:
    def __init__(self, records, bits):
        self.bits = bits
        self.child, self.count, self.words = [[-1,-1]], [0], [[]]
        for label, word in records:
            node = 0
            self.count[node] += 1
            for pos in reversed(range(bits)):
                bit = (label >> pos) & 1
                dest = self.child[node][bit]
                if dest == -1:
                    dest = len(self.count)
                    self.child[node][bit] = dest
                    self.child.append([-1,-1]); self.count.append(0); self.words.append([])
                node = dest
                self.count[node] += 1
            self.words[node].append(word)

    def xor_select(self, shift, rank):
        node = result = 0
        for pos in reversed(range(self.bits)):
            bit = (shift >> pos) & 1
            first = self.child[node][bit]
            n_first = self.count[first] if first >= 0 else 0
            if rank < n_first:
                node = first
            else:
                rank -= n_first
                result |= 1 << pos
                node = self.child[node][1-bit]
        return result, self.words[node][rank]


def sorted_pairs(a, b, bits, shift):
    trie = Trie(b, bits)
    heap = []
    def entry(i, j):
        label, v = a[i]
        value, other = trie.xor_select(label ^ shift, j)
        return value, i, j, v | other
    for i in range(len(a)):
        heap.append(entry(i, 0))
    heapify(heap)
    while heap:
        value, i, j, v = heappop(heap)
        yield value, v
        if j+1 < len(b):
            heappush(heap, entry(i, j+1))


def groups(stream):
    for val, group in groupby(stream, key=lambda e:e[0]):
        count=0
        first=[]
        for _, word in group:
            count+=1
            if len(first)<2:
                first.append(word)
        yield val,count,first


def fiber(n, w, columns, bits, target):
    """Return exact cardinality and up to two distinct witnesses."""
    mask = (1 << bits)-1
    total, examples = 0, []
    for j in range(w+1):
        for fix, factors in quarter_cells(n, j):
            data = [[(project(v,columns,mask),v) for v in vectors(seg)] for seg in factors]
            a,b,c,d = data
            left = groups(sorted_pairs(a,b,bits,target ^ project(fix,columns,mask)))
            right = groups(sorted_pairs(c,d,bits,0))
            x,y = next(left,None),next(right,None)
            while x is not None and y is not None:
                if x[0]<y[0]:
                    x=next(left,None)
                elif x[0]>y[0]:
                    y=next(right,None)
                else:
                    total+=x[1]*y[1]
                    for va,vb in product(x[2],y[2]):
                        if len(examples)<2:
                            examples.append(fix|va|vb)
                    x,y=next(left,None),next(right,None)
    return total,examples


def plwc(columns, m, w):
    n = len(columns)
    volume = 0
    for effective_w in range(w+1):
        volume += comb(n, effective_w)
        if volume > (1 << m):
            break
    else:
        raise ValueError("The Hamming-ball pigeonhole promise is required.")
    target = 0
    for bits in range(1, m+1):
        children_capacity = 1 << (m-bits)
        child_count, _ = fiber(n, effective_w, columns, bits, target)
        if child_count <= children_capacity:
            target |= 1 << (bits-1)
    _, witnesses = fiber(n, effective_w, columns, m, target)
    return witnesses[0] ^ witnesses[1]


def verify():
    rng=Random(4815)
    count=rectangles=0
    for n in range(1,12):
        for w in range(n+1):
            cells=Counter(fix|a|b|c|d for fix,segs in quarter_cells(n,w)
                          for a,b,c,d in product(*(vectors(seg) for seg in segs)))
            assert len(cells)==comb(n,w) and all(k.bit_count()==w and v==1 for k,v in cells.items())
            rectangles+=1
    for n in range(1,9):
        m=min(n,3)
        if n<=4:
            # All systematic matrices for all choices of information coordinates
            # reduce, by row and column relabeling, to matrices of this form.
            families=[(bits,[1<<i for i in range(bits)]+list(tail))
                      for bits in range(n+1) for tail in product(range(1<<bits),repeat=n-bits)]
        else:
            families=[(m,[rng.randrange(1<<m) for _ in range(n)]) for _ in range(2)]
        for bits,cols in families:
            maxw=n if n<=4 else min(3,n)
            for w in range(maxw+1):
                ball=[v for v in range(1<<n) if v.bit_count()<=w]
                if len(ball)>1<<bits:
                    word=plwc(cols,bits,w)
                    assert 0 < word.bit_count() <= 2*w and project(word,cols,(1<<bits)-1)==0
                for pref in range(bits+1):
                    mask=(1<<pref)-1
                    counts=Counter(project(v,cols,mask) for v in ball)
                    for target in range(1<<pref):
                        total, ex=fiber(n,w,cols,pref,target)
                        assert total==counts[target] and len(set(ex))==min(2,total)
                        assert all(v.bit_count()<=w and project(v,cols,mask)==target for v in ex)
                        count+=1
    print(f"{rectangles} disjoint fixed-weight layer partitions; {count} exact projected fibers with witnesses.")
if __name__=="__main__":
    verify()
