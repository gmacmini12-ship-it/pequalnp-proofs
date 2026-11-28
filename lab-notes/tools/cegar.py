# replay with symbolic tracking: each word paired with full 256-bit tt
from core import sep, cuts, M64, M32, GOAL, NGOAL, sublists
FULL=(1<<256)-1
def ops2(x,y):
    (a,ta),(b,tb)=x,y
    return [(a&b,ta&tb),(a|b,ta|tb),(a&(M64-b),ta&(FULL-tb)),(b&(M64-a),tb&(FULL-ta))]
def wd(l): return [w for w,_ in l]
def pairs(ws):
    res=[]
    for i in range(len(ws)):
        for j in range(i+1,len(ws)):
            res.append((ws[i],ws[j],ws[:i]+ws[i+1:j]+ws[j+1:]))
    return res
def opt(k,extra,ws):
    if len(ws)==1 and ws[0][0] in (GOAL,NGOAL): return ws[0]
    if k==0: return None
    for a,b,r in pairs(ws):
        base=cuts(wd(r))
        for w in ops2(a,b):
            v=sep(w[0])|base
            cands=[]
            if v==M32: cands.append((extra,[w]+r))
            if extra!=0:
                if (v|sep(a[0]))==M32: cands.append((extra-1,[w,a]+r))
                if (v|sep(b[0]))==M32: cands.append((extra-1,[w,b]+r))
            if extra>=2 and (v|sep(a[0])|sep(b[0]))==M32: cands.append((extra-2,[w,a,b]+r))
            for e,nw in cands:
                res=opt(k-1,e,nw)
                if res: return res
    return None
def replay_w(n,roots):
    for ws in sublists(roots):
        if len(ws)<=n+1 and cuts(wd(ws))==M32:
            r=opt(n,n+1-len(ws),ws)
            if r: return r
    return None
