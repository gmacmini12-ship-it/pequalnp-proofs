import sys,time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
NI=16; R=int(sys.argv[1]); pts=range(16)
targets=[[bool(p>>v&1) for p in pts] for v in range(4)]
top=[0]
def nv(): top[0]+=1; return top[0]
cl=[];A={};B={};OP={};val={}
for i in range(R):
    g=NI+i; A[i]=[nv() for _ in range(g)]; B[i]=[nv() for _ in range(g)]; OP[i]=nv()  # true=AND
    for X in (A[i],B[i]):
        e=CardEnc.equals(X,1,top_id=top[0],encoding=EncType.seqcounter); top[0]=max(top[0],e.nv); cl+=e.clauses
    for j in range(g):
        for k in range(j+1): cl.append([-A[i][j],-B[i][k]])
# colex
for i in range(R-1):
    g=NI+i
    for b1 in range(g):
        for a1 in range(b1):
            for b2 in range(g):
                for a2 in range(b2):
                    if (b2,a2)<(b1,a1): cl.append([-A[i][a1],-B[i][b1],-A[i+1][a2],-B[i+1][b2]])
for p in pts:
    for i in range(R): val[p,i]=nv()
def V(p,j): return (j==p) if j<NI else val[p,j-NI]
for p in pts:
    for i in range(R):
        y=val[p,i]; g=NI+i; av=nv(); bv=nv()
        for X,w in ((A[i],av),(B[i],bv)):
            for j in range(g):
                x=V(p,j)
                if isinstance(x,bool): cl.append([-X[j], w if x else -w])
                else: cl+=[[-X[j],-x,w],[-X[j],x,-w]]
        o=OP[i]
        cl+=[[-o,-y,av],[-o,-y,bv],[-o,y,-av,-bv],[o,y,-av],[o,y,-bv],[o,-y,av,bv]]
# outputs: each target equals some gate wire
OUT={}
for v in range(4):
    OUT[v]=[nv() for i in range(R)]
    cl.append(OUT[v])
    for i in range(R):
        for p in pts:
            cl.append([-OUT[v][i], val[p,i] if targets[v][p] else -val[p,i]])
# every gate used later or is an output
for i in range(R):
    g=NI+i
    cl.append([X[g] for i2 in range(i+1,R) for X in (A[i2],B[i2])]+[OUT[v][i] for v in range(4)])
s=Cadical153(bootstrap_with=cl); t=time.time(); r=s.solve(); print(R,r,round(time.time()-t,1),flush=True)
if r:
    m=set(x for x in s.get_model() if x>0)
    gates=[('and' if OP[i] in m else 'or', next(j for j,x in enumerate(A[i]) if x in m), next(j for j,x in enumerate(B[i]) if x in m)) for i in range(R)]
    outs=[NI+next(i for i in range(R) if OUT[v][i] in m) for v in range(4)]
    print(gates); print('OUT',outs)
