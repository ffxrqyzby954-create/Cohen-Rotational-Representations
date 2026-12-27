"""Exhaustive small support checks and rational walk-rounding examples."""
from itertools import combinations
from collections import Counter
from fractions import Fraction as Q
from math import lcm
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")

def subsets(items):
    for size in range(len(items)+1):
        yield from combinations(items, size)

def connected(edges,n):
    a={0}
    for _ in range(n):
        for x,y in edges:
            if x in a or y in a:
                a.update((x,y))
    return len(a)==n

def components(adj):
    unused=set(adj)
    while unused:
        seen=set()
        stack=[next(iter(unused))]
        while stack:
            v=stack.pop()
            if v in seen:
                continue
            seen.add(v)
            stack.extend(adj[v]-seen)
        unused.difference_update(seen)
        yield seen

def half(edges,loops,n):
    nodes=list(edges)+[(v,v) for v in loops]
    adj={a:set() for a in nodes}
    def join(a,b):
        adj[a].add(b)
        adj[b].add(a)
    for i in loops:
        incident=[e for e in edges if i in e]
        for e in incident[:max(0,len(incident)+3-n)]:
            join((i,i),e)
    if n>=4:
        while True:
            cycle=next((s for s in components(adj) if all(len(adj[e])==2 for e in s)),None)
            if not cycle:
                break
            a=next(k for k in cycle if k[0]==k[1])
            f=next(e for e in edges if a[0] in e and e not in adj[a])
            assert f not in cycle and len(adj[f])<2
            b=adj[a].pop()
            adj[b].remove(a)
            join(a,f)
    order=[]
    for comp in components(adj):
        first=min(comp,key=lambda x:len(adj[x]))
        if len(adj[first])==2:
            assert n==3 and len(comp)==len(nodes)
        nxt=first
        todo=set(comp)
        while todo:
            order.append(nxt)
            todo.remove(nxt)
            if todo:
                nxt=next(iter(adj[nxt]&todo))
    assert set(order)==set(nodes)
    if len(nodes)==2:
        center=next(iter(set(edges[0])&set(edges[1])))
        order=[(center,next(x for x in e if x!=center)) for e in edges]
    word=[u for u,v in order]+[v for u,v in order]
    starts=[u for i,u in enumerate(word) if u!=word[i-1]]
    assert max(Counter(starts).values())<=n-1
    assert not any(all(word[i]==word[(s-i)%len(word)] for i in range(len(word)))
                   for s in range(len(word)))

def test_half():
    for n in range(3,6):
        count=0
        for edges in subsets(list(combinations(range(n),2))):
            if connected(edges,n):
                for loops in subsets(range(n)):
                    half(edges,loops,n)
                    count+=1
        print(n,"states, connected supports with optional loops:",count)

def test_rounding():
    rng=Random(321)
    for _ in range(200):
        h=rng.randint(1,5)
        lengths=[h]+[rng.randrange(h,10) for _ in range(3)]+[1,2]
        w=[rng.randint(4,25) for _ in range(4)]+[Q(1,10**6),Q(1,10**9)]
        m=h*rng.randrange(10000,20000)
        target=[Q(m*x,sum(w)*k) for x,k in zip(w,lengths)]
        frac=[(x/h)%1 for x in target]
        ends=sorted({0,1,*frac[1:]})
        result=[Q(0)]*len(w)
        for left,right in zip(ends,ends[1:]):
            nums=[h*(x//h+int(left<y)) for x,y in zip(target,frac)]
            length_left=m-sum(a*b for a,b in zip(lengths[1:],nums[1:]))
            assert length_left%h==0
            nums[0]=length_left//h
            assert min(nums[:4])>=2 and min(nums)>=0
            assert sum(a*b for a,b in zip(lengths,nums))==m
            for i,x in enumerate(nums):
                result[i]+=x*(right-left)
        assert result==target
    print("Exact expected counts verified in 200 common-threshold examples.")

def partitions(n,k=1):
    if n==0:
        yield ()
    else:
        for i in range(k,n+1):
            for p in partitions(n-i,i):
                yield (i,)+p

def landau():
    g=[1]
    for n in range(1,27):
        g.append(max(lcm(*l) for l in partitions(n)))
        for p in partitions(n):
            D=lcm(*p)
            for h in p:
                assert D//h<=g[n-h]<=g[n-1]
            m=D if 2*D>=g[n-1] else ((g[n-1]+2*D-1)//(2*D))*D
            assert 2*m>=g[n-1] and m<=g[n]
            assert all(m%h==0 and m//h<=g[n-1] for h in p)
    print("Periods checked through n=26:",g)

if __name__=="__main__":
    test_half()
    test_rounding()
    landau()
