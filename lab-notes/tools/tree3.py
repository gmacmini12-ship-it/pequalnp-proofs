import sys,time,pickle,signal,os
import tree
from tree import rs,smp,rel,cst,F0
from tree2 import core_cegar
memo={}
ccache={}
def core(f):
    if f in ccache: return ccache[f]
    R=rel(f); best=(0,None)
    if len(R)<=6:
        for n in range(2,8):
            r=core_cegar(f,n,iters=40)
            if r is None: break
            best=(n,r)
    ccache[f]=best; return best
def val(f):
    if f in memo: return memo[f]
    if cst(f): memo[f]=(0,('zero',)); return memo[f]
    c=core(f); best=(c[0],('core',f,c[1])) if c[1] else (0,('zero',))
    for i in rel(f):
        nf=[not smp(i,c_,f) for c_ in (0,1)]
        if nf[0] and nf[1]:
            a=val(rs(i,0,f)); b=val(rs(i,1,f))
            if 2+min(a[0],b[0])>best[0]: best=(2+min(a[0],b[0]),('two',i,f,a[1],b[1]))
        for c_ in (0,1):
            if nf[c_]:
                a=val(rs(i,c_,f))
                if 1+a[0]>best[0]: best=(1+a[0],('one',i,c_,f,a[1]))
    memo[f]=best; return best
import sys
t=time.time(); v=val(F0); print('bound',v[0],len(memo),round(time.time()-t),flush=True)
pickle.dump(v,open('cert3_'+os.environ.get('EDGES','x').replace(',','')[:20]+'.pkl','wb'))
