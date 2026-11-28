import sys, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc
from g import *
def synth(r, rows=range(256)):
    vid=[0]
    def nv(): vid[0]+=1; return vid[0]
    n=N; cl=[]
    # sel[i][j][k]: gate i (index n+i) takes inputs j<k
    sel={}; op={}
    val={}
    for i in range(r):
        g=n+i
        for j in range(g):
            for k in range(j+1,g):
                sel[i,j,k]=nv()
        op[i]=nv()  # true = AND
        cl.append([sel[i,j,k] for j in range(g) for k in range(j+1,g)])
        ss=[sel[i,j,k] for j in range(g) for k in range(j+1,g)]
        enc=CardEnc.atmost(ss,1,top_id=vid[0]); vid[0]=max(vid[0],enc.nv); cl+=enc.clauses
    for t in rows:
        for i in range(r):
            val[t,n+i]=nv()
    def V(t,j):
        if j<n: return ((t>>j)&1)==1
        return val[t,j]
    for t in rows:
        for i in range(r):
            g=n+i; y=val[t,g]
            for j in range(g):
                for k in range(j+1,g):
                    s=sel[i,j,k]; a=V(t,j); b=V(t,k)
                    # AND: y <-> a&b ; OR: y <-> a|b
                    def lit(x): return x
                    for (av,bv) in [(0,0),(0,1),(1,0),(1,1)]:
                        cond=[-s]
                        ok=True
                        for x,xv in ((a,av),(b,bv)):
                            if isinstance(x,bool):
                                if x!=bool(xv): ok=False
                            else: cond.append(-x if xv else x)
                        if not ok: continue
                        res_and=av&bv; res_or=av|bv
                        if res_and==res_or:
                            cl.append(cond+[y if res_and else -y])
                        else:
                            # differ: and=0 or=1 -> y = not op
                            cl.append(cond+[op[i],y]); cl.append(cond+[-op[i],-y])
            pass
        o=n+r-1
        cl.append([val[t,o]] if TT[t] else [-val[t,o]])
    # every gate except output used (symmetry help) optional
    s=Cadical153(bootstrap_with=cl)
    if not s.solve(): return None
    m=set(x for x in s.get_model() if x>0)
    gates=[]
    for i in range(r):
        g=n+i
        for j in range(g):
            for k in range(j+1,g):
                if sel[i,j,k] in m: gates.append(('and' if op[i] in m else 'or',j,k))
    return gates
ROWS=eval(open("rows.txt").read())
if __name__=="__main__":
    for r in map(int,sys.argv[1:]):
        import time; t=time.time()
        print(r, synth(r,ROWS), round(time.time()-t,1), flush=True)
