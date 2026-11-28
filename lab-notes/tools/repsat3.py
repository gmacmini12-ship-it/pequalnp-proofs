import sys,time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
n=int(sys.argv[1]); mask=int(sys.argv[2]); R=int(sys.argv[3])
NI=2*n; pts=[(u,v) for u in range(n) for v in range(n)]
def inval(j,u,v): return (j==u) if j<n else (j-n==v)
T={(u,v):bool(mask>>(n*u+v)&1) for u,v in pts}
top=[0]
def nv(): top[0]+=1; return top[0]
cl=[]; A={};B={};O={};val={}
for i in range(R):
    g=NI+i
    A[i]=[nv() for _ in range(g)]; B[i]=[nv() for _ in range(g)]; O[i]=[nv(),nv(),nv()]  # and, or, not
    for X in (A[i],B[i],O[i]):
        e=CardEnc.equals(X,1,top_id=top[0],encoding=EncType.seqcounter); top[0]=max(top[0],e.nv); cl+=e.clauses
# a<b for and/or ; for not, b==a
for i in range(R):
    g=NI+i; a_,o_,n_=O[i]
    for j in range(g):
        for k in range(j+1):
            cl.append([n_,-A[i][j],-B[i][k]])   # binary: a<b
        cl.append([-n_,-A[i][j],B[i][j]])        # not: b==a
# every gate used later
for i in range(R-1):
    g=NI+i
    cl.append([X[g] for i2 in range(i+1,R) for X in (A[i2],B[i2])])
# colex order between consecutive gates unless gate i+1 reads gate i
for i in range(R-1):
    g=NI+i
    for b1 in range(g):
        for a1 in range(b1+1):
            # gate i choice (a1,b1) (a1<b1 for binary; for not a1==b1)
            for b2 in range(g):          # gate i+1 inputs not using wire g
                for a2 in range(b2+1):
                    if (b2,a2) < (b1,a1):
                        cl.append([-A[i][a1],-B[i][b1],-A[i+1][a2],-B[i+1][b2]])

for p in pts:
    for i in range(R): val[p,i]=nv()
def V(p,j):
    return inval(j,*p) if j<NI else val[p,j-NI]
for p in pts:
    for i in range(R):
        y=val[p,i]; g=NI+i; av=nv(); bv=nv()
        for X,w in ((A[i],av),(B[i],bv)):
            for j in range(g):
                x=V(p,j)
                if isinstance(x,bool): cl.append([-X[j], w if x else -w])
                else: cl+= [[-X[j],-x,w],[-X[j],x,-w]]
        a_,o_,n_=O[i]
        cl+= [[-a_,-y,av],[-a_,-y,bv],[-a_,y,-av,-bv],
              [-o_,y,-av],[-o_,y,-bv],[-o_,-y,av,bv],
              [-n_,y,av],[-n_,-y,-av]]
    cl.append([val[p,R-1]] if T[p] else [-val[p,R-1]])
s=Cadical153(bootstrap_with=cl)
t=time.time(); r=s.solve(); print(R,r,round(time.time()-t,1))
if r:
    m=set(x for x in s.get_model() if x>0); res=[]
    for i in range(R):
        a=next(j for j,x in enumerate(A[i]) if x in m); b=next(j for j,x in enumerate(B[i]) if x in m)
        op=['and','or','not'][next(k for k,x in enumerate(O[i]) if x in m)]
        res.append((op,a,b))
    print(res)
