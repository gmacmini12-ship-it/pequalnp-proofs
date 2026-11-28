import time,sys
from tree import *
# time replay at varying n on a mid-size restriction
f=F0
for i,c in [(7,0),(6,0)]:
    f=rs(i,c,f)
R=rel(f); print('rel',R)
cols,roots=mkcore(f,R,0)
for n in range(3,9):
    t=time.time(); r=replay(n,roots); print(n,r,round(time.time()-t,1),flush=True)
    if r: break
