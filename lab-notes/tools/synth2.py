import sys, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc
from g import *
def synth(r, rows):
    top=[0]
    def nv(): top[0]+=1; return top[0]
    n=N; cl=[]; sel={}; op={}; val={}
    pairs={}
    for i in range(r):
        g=n+i; pairs[i]=[(j,k) for j in range(g) for k in range(j+1,g)]
        for jk in pairs[i]: sel[i,jk]=nv()
        op[i]=nv()
    for i in range(r):
        ss=[sel[i,jk] for jk in pairs[i]]
        cl.append(ss)
        enc=CardEnc.atmost(ss,1,top_id=top[0]); top[0]=max(top[0],enc.nv); cl+=enc.clauses
    # every non-output gate used later
    for i in range(r-1):
        g=n+i
        cl.append([sel[i2,jk] for i2 in range(i+1,r) for jk in pairs[i2] if g in jk])
    # symmetry: if gate i+1 doesn't use gate i, then pair(i) < pair(i+1) lexicographically
    for i in range(r-1):
        g=n+i
        for jk in pairs[i]:
            for jk2 in pairs[i]:  # pairs of i+1 not using g are within pairs[i]
                if jk2<=jk:
                    cl.append([-sel[i,jk],-sel[i+1,jk2]])
    # no duplicate gate (same pair and op) - skip
    for t in rows:
        for i in range(r): val[t,i]=nv()
    def V(t,j):
        if j<n: return bool((t>>j)&1)
        return val[t,j-n]
    for t in rows:
        for i in range(r):
            y=val[t,i]
            for jk in pairs[i]:
                s=sel[i,jk]; a=V(t,jk[0]); b=V(t,jk[1])
                for av in (0,1):
                    for bv in (0,1):
                        cond=[-s]; ok=True
                        for x,xv in ((a,av),(b,bv)):
                            if isinstance(x,bool):
                                if x!=bool(xv): ok=False
                            else: cond.append(-x if xv else x)
                        if not ok: continue
                        if (av&bv)==(av|bv): cl.append(cond+[y if av else -y])
                        else: cl.append(cond+[op[i],y]); cl.append(cond+[-op[i],-y])
        cl.append([val[t,r-1]] if TT[t] else [-val[t,r-1]])
    s=Cadical153(bootstrap_with=cl)
    if not s.solve(): return None
    m=set(x for x in s.get_model() if x>0)
    return [('and' if op[i] in m else 'or',)+jk for i in range(r) for jk in pairs[i] if sel[i,jk] in m]
if __name__=='__main__':
    r=int(sys.argv[1]); t=time.time()
    res=synth(r,ONES+MAXI)
    print(r,res,round(time.time()-t,1),flush=True)
