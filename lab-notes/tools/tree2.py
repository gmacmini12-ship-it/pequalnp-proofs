import sys,time,random,pickle
from tree import rs,ind,cst,smp,rel,F0,FULL
from core import replay, M64
from cegar import replay_w
VARTT=[sum(1<<x for x in range(256) if (x>>j)&1) for j in range(8)]
def build(P):
    pts=[p[0] for p in P]+[p[1] for p in P]
    cols=[sum(1<<k for k in range(64) if (pts[k]>>j)&1) for j in range(8)]
    roots=[];rt=[]
    for j,w in enumerate(cols):
        if w in (0,M64) or w in [r for r,_ in roots]: continue
        roots.append((w,VARTT[j]))
    return cols,roots
def core_cegar(f,n,iters=60,seed=0):
    """try to find 32 pairs such that replay(n-1) is false -> Low n"""
    R=rel(f)
    Z=[];O=[]
    for a in range(1<<len(R)):
        x=sum(1<<R[j] for j in range(len(R)) if (a>>j)&1)
        (O if (f>>x)&1 else Z).append(x)
    if not Z or not O: return None
    rnd=random.Random(seed)
    allp=[(z,o) for z in Z for o in O]
    allp.sort(key=lambda p:(bin(p[0]^p[1]).count('1'),rnd.random()))
    P=[allp[0]]
    for it in range(iters):
        PP=(P*32)[:32]
        cols,roots=build(PP)
        r=replay_w(n-1,roots)
        if r is None:
            # confirm with faithful replay
            if not replay(n-1,[w for w,_ in roots]): return PP,cols,[w for w,_ in roots]
            print('mismatch!'); return None
        g=r[1]
        # orientation: word==GOAL means tt is 1 on ones; else complement
        if r[0]!=sorted([GOAL_,NGOAL_])[0] and r[0]==NGOAL_: g=FULL^g
        bad=[(z,o) for (z,o) in allp if ((g>>z)&1)==((g>>o)&1)]
        if not bad: return None  # program genuinely computes f: bound impossible
        if len(set(P))>=32:
            return None
        bad.sort(key=lambda p:(bin(p[0]^p[1]).count('1'),rnd.random()))
        P.append(bad[0])
    return None
from core import GOAL as GOAL_, NGOAL as NGOAL_
