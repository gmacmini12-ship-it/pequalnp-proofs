# faithful python port of the Lean replay (natOptimized etc.)
from functools import lru_cache
M64=(1<<64)-1; M32=(1<<32)-1
GOAL=18446744069414584320; NGOAL=4294967295
def sep(w): return ((w>>32)^w)&M32
def cuts(ws):
    v=0
    for w in ws: v|=sep(w)
    return v
def ops(x,y): return [x&y, x|y, x&(M64-y), y&(M64-x)]
def singles(ws):
    # Lean: singles [] = [], singles (a::r) = (a,r) :: (singles r).map (fun (b,s) => (b, a::s))
    if not ws: return []
    a,r=ws[0],ws[1:]
    return [(a,r)]+[(b,[a]+s) for (b,s) in singles(r)]
def pairs(ws):
    if not ws: return []
    a,r=ws[0],ws[1:]
    return [(a,b,s) for (b,s) in singles(r)]+[(b,c,[a]+s) for (b,c,s) in pairs(r)]
def dispatch(extra,nxt,a,b,r):
    base=cuts(r)
    for w in ops(a,b):
        v=sep(w)|base
        if v==M32 and nxt(extra,[w]+r): return True
        if extra!=0:
            if (v|sep(a))==M32 and nxt(extra-1,[w,a]+r): return True
            if (v|sep(b))==M32 and nxt(extra-1,[w,b]+r): return True
        if extra>=2 and (v|sep(a)|sep(b))==M32 and nxt(extra-2,[w,a,b]+r): return True
    return False
def optimized(k,extra,ws):
    if ws==[GOAL] or ws==[NGOAL]: return True
    if k==0: return False
    return any(dispatch(extra,lambda e,w: optimized(k-1,e,w),a,b,r) for (a,b,r) in pairs(ws))
def sublists(l):
    res=[[]]
    for x in l: res=res+[s+[x] for s in res]
    return res
def replay(n,roots):
    for ws in sublists(roots):
        if len(ws)<=n+1 and cuts(ws)==M32 and optimized(n,n+1-len(ws),ws): return True
    return False
