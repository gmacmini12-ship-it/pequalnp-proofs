import sys,time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from g import *
def synth(r):
    rows=ONES+MAXI; top=[0]
    def nv(): top[0]+=1; return top[0]
    n=N; cl=[]
    A={};B={};op={};val={}
    for i in range(r):
        g=n+i
        A[i]=[nv() for _ in range(g)]; B[i]=[nv() for _ in range(g)]; op[i]=nv()
        for X in (A[i],B[i]):
            cl.append(X); e=CardEnc.equals(X,1,top_id=top[0],encoding=EncType.seqcounter); top[0]=max(top[0],e.nv); cl+=e.clauses
        # a < b
        for j in range(g):
            for k in range(0,j+1): cl.append([-A[i][j],-B[i][k]])
    for i in range(r-1):  # used
        cl.append([X[n+i] for i2 in range(i+1,r) for X in (A[i2],B[i2])])
    for t in rows:
        for i in range(r): val[t,i]=nv()
    def V(t,j): return bool((t>>j)&1) if j<n else val[t,j-n]
    for t in rows:
        for i in range(r):
            y=val[t,i]; g=n+i
            # a value / b value via selectors
            av=nv(); bv=nv()
            for (X,w) in ((A[i],av),(B[i],bv)):
                for j in range(g):
                    x=V(t,j)
                    if isinstance(x,bool): cl.append([-X[j], w if x else -w])
                    else: cl.append([-X[j],-x,w]); cl.append([-X[j],x,-w])
            # op true=AND
            cl += [[-op[i],-y,av],[-op[i],-y,bv],[-op[i],y,-av,-bv],
                   [op[i],y,-av],[op[i],y,-bv],[op[i],-y,av,bv]]
        cl.append([val[t,r-1]] if TT[t] else [-val[t,r-1]])
    s=Cadical153(bootstrap_with=cl)
    if not s.solve(): return None
    m=set(x for x in s.get_model() if x>0)
    res=[]
    for i in range(r):
        a=next(j for j,x in enumerate(A[i]) if x in m); b=next(j for j,x in enumerate(B[i]) if x in m)
        res.append(('and' if op[i] in m else 'or',a,b))
    return res
if __name__=='__main__':
    r=int(sys.argv[1]); t=time.time(); res=synth(r); print(r,res,round(time.time()-t,1),flush=True)
    if res:
        # verify on all 256
        w=lambda x: None
        for x in range(256):
            v=[bool((x>>j)&1) for j in range(8)]
            for op,a,b in res: v.append(v[a] and v[b] if op=='and' else v[a] or v[b])
            assert v[-1]==TT[x]
        print('verified')
