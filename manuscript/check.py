from itertools import product, combinations
from math import gcd

def check(m,n,cycles=()):
    assert m%2 and m>=1 and n>=1 and (cycles or n%2)
    # With cycles, the column graph is the union of the specified cycles.
    if cycles:
        assert m >= 3 and m%2 and n == sum(cycles) and min(cycles) >= 3
        succ={}
        start=0
        for k in cycles:
            for j in range(k):
                succ[start+j]=start+(j+1)%k
            start+=k
    else:
        if m>n: m,n=n,m
        if m==3: m,n=n,m
    vertices=list(product(range(m),range(n)))
    target=2*m if cycles else 1 if m==1 else (m-1)*(n-1)+2
    palette=set(range(target))
    vertex={v:(2*v[0])%m for v in vertices}
    edges={}
    def paint(a,b,c):
        key=tuple(sorted((a,b)))
        assert key not in edges
        edges[key]=c
    if m==1: pass
    elif cycles or n==3:
        if not cycles:
            succ={0:1, 1:2, 2:0}
        for a,b in combinations(range(m),2):
            for x,y in succ.items():
                paint((a,x),(b,y),(a+b)%m)
                paint((a,y),(b,x),m+(a+b)%m)
    else:
        r=(m-1)//2
        perm={1:2,2:3,3:1,4:4}
        for d in range(5,n,2):
            perm[d]=d+1
            perm[d+1]=d
        # Rotate each Walecki cycle to start with its antipodal step.
        for i in range(r):
            cycle=[m-1]+[(i+(-1)**j*((j+1)//2))%(m-1) for j in range(m-1)]
            cycle=cycle[r:]+cycle[:r]
            for d in range(1,n):
                steps=[d,perm[d],-2*d]+[d,-d]*((m-3)//2)
                def step(a,x):
                    return (cycle[a],x),(cycle[(a+1)%m],(x+steps[a])%n)
                if d==4:
                    for a,x in product(range(m),range(n)):
                        u,v=step(a,x)
                        paint(u,v,(u[0]+v[0])%m)
                    continue
                # Record cuts in traversal order before coloring the gaps.
                assert gcd(n,sum(steps))==1
                x=0
                walk=[]
                cuts=[]
                for j in range(m*n):
                    a=j%m
                    u,v=step(a,x)
                    walk.append((u,v))
                    if a==0 and v[1]==(2 if x==0 else 0 if x==n-2 else -x%n):
                        cuts.append(j)
                    x=v[1]
                assert x==0 and len(set(u for u,v in walk))==m*n
                assert len(cuts)==(3 if d==2 else 1)
                first=m+1+2*(i*(n-2)+d-1-int(d>4))
                for j,k in zip(cuts,cuts[1:]+[cuts[0]+m*n]):
                    assert (k-j)%2
                    paint(*walk[j],m)
                    for t in range(j+1,k):
                        paint(*walk[t%(m*n)],first+(t-j-1)%2)
    if cycles:
        allowed=set()
        start=0
        for k in cycles:
            for x,y in combinations(range(start,start+k),2):
                if y-x in (1,k-1):
                    allowed.update([(x,y),(y,x)])
            start+=k
    else:
        allowed={(x,y) for x,y in product(range(n),repeat=2) if x!=y}
    assert set(edges)=={(u,v) for u,v in combinations(vertices,2)
                        if u[0]!=v[0] and (u[1],v[1]) in allowed}
    seen={v:{c} for v,c in vertex.items()}
    for (u,v),c in edges.items():
        assert vertex[u]!=vertex[v] and c not in seen[u] and c not in seen[v]
        seen[u].add(c)
        seen[v].add(c)
    assert set.union(*seen.values())==palette
    assert all(len(s)==target-(m!=1) for s in seen.values())
    assert all(seen[u]!=seen[v] for u,v in edges)
    return len(vertices),len(edges)


if not __debug__:
    raise SystemExit("Run without -O to enable assertions.")

pairs=[(m,n) for n in range(1,26,2) for m in range(1,n+1,2)]
out=[check(m,n) for m,n in pairs]
print(len(pairs),sum(v for v,e in out),sum(e for v,e in out))

def partitions(n,least=3):
    if n==0:
        yield ()
    for j in range(least,n+1):
        for tail in partitions(n-j,j):
            yield (j,)+tail

out=[check(m,n,cycles) for m in range(3,16,2) for n in range(3,16)
     for cycles in partitions(n)]
print(len(out),sum(v for v,e in out),sum(e for v,e in out))
