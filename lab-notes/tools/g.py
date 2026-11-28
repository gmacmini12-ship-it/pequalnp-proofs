import os
E=list(map(int,os.environ.get('EDGES','0,3,1,4,0,5,1,5,3,5,0,6,2,6,3,6,5,6,0,7,1,7,2,7,3,7,4,7').split(',')))
EDGES=[(E[2*i],E[2*i+1]) for i in range(len(E)//2)]
N=8
def f(x): return any(((x>>u)&1) and ((x>>v)&1) for u,v in EDGES)
TT=[f(x) for x in range(256)]
ONES=[(1<<u)|(1<<v) for u,v in EDGES]
MAXI=[x for x in range(256) if not TT[x] and all(TT[x|(1<<j)] for j in range(8) if not (x>>j)&1)]
