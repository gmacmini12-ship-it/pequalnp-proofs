import sys, time, itertools
from functools import lru_cache
from core import replay, M64
from g import TT
FULL=(1<<256)-1
F0=sum(1<<x for x in range(256) if TT[x])
def rs(i,c,f):
    g=0
    for x in range(256):
        y = (x|(1<<i)) if c else (x&~(1<<i))
        if (f>>y)&1: g|=1<<x
    return g
def ind(i,f): return rs(i,0,f)==rs(i,1,f)
def cst(f): return f==0 or f==FULL
def smp(i,c,f): return ind(i,f) or cst(rs(i,c,f))
def rel(f): return [i for i in range(8) if not ind(i,f)]
def mkcore(f, R, mode):
    Z=[]; O=[]
    for a in range(1<<len(R)):
        x=sum(1<<R[j] for j in range(len(R)) if (a>>j)&1)
        (O if (f>>x)&1 else Z).append(x)
    allp=[(z,o) for z in Z for o in O]
    allp.sort(key=lambda p: (bin(p[0]^p[1]).count('1'), p))
    if len(allp)>32:
        if mode==0: P=allp[:32]
        else:
            import random; rnd=random.Random(mode); P=sorted(rnd.sample(allp,32))
    else:
        P=allp+[allp[0]]*(32-len(allp)) if allp else None
    if P is None: return None
    pts=[p[0] for p in P]+[p[1] for p in P]
    cols=[]
    for j in range(8):
        w=sum(1<<k for k in range(64) if (pts[k]>>j)&1)
        cols.append(w)
    roots=[]
    for w in cols:
        if w in (0,M64): continue
        if w not in roots: roots.append(w)
    return cols, roots
def core_bound(f, maxn=5):
    R=rel(f)
    if len(R)>6: return 0,None
    best=(0,None)
    for mode in [0]:
        c=mkcore(f,R,mode)
        if c is None: continue
        cols,roots=c
        n=0
        while n<=maxn and not replay(n,roots): n+=1
        # replay(n-1) false -> Low n
        if n>best[0]: best=(n,(cols,roots,n-1))
    return best
memo={}
def val(f, depth=0):
    if f in memo: return memo[f]
    if cst(f): memo[f]=(0,('zero',)); return memo[f]
    best=core_bound(f)
    bestc=(best[0],('core',f,best[1])) if best[1] else (0,('zero',))
    R=rel(f)
    for i in R:
        nf=[not smp(i,c,f) for c in (0,1)]
        if nf[0] and nf[1]:
            a=val(rs(i,0,f),depth+1); b=val(rs(i,1,f),depth+1)
            v=2+min(a[0],b[0])
            if v>bestc[0]: bestc=(v,('two',i,f,a[1],b[1]))
        for c in (0,1):
            if nf[c]:
                a=val(rs(i,c,f),depth+1)
                if 1+a[0]>bestc[0]: bestc=(1+a[0],('one',i,c,f,a[1]))
    memo[f]=bestc
    return bestc
if __name__=='__main__':
    t=time.time()
    v=val(F0)
    print('bound',v[0], 'memo',len(memo), round(time.time()-t,1))
    import pickle; pickle.dump(v,open('cert.pkl','wb'))
