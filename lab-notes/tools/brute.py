from majlib import base,ev,T,N,valid
import itertools
R=len(base); sols=[]
for k in range(R+1):            # position to insert NOT gate (becomes gate index k)
    for src in range(N, N+k):   # NOT reads an earlier gate (wire index before insertion)
        g=[list(x) for x in base]
        for x in g:
            for t in (1,2):
                if x[t]>=N+k: x[t]+=1
        g.insert(k,['not',src,src])
        notw=N+k
        for i in range(k+1,len(g)):
            if g[i][0]=='not': continue
            for pos in (1,2):
                h=[tuple(x) for x in g]; op,a,b=h[i]
                h[i]=(op,notw,b) if pos==1 else (op,a,notw)
                if ev(h)[-1]==T and valid(h): sols.append(h)
print(len(sols))
for s in sols[:3]: print(s)
