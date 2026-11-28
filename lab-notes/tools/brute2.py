from majlib import base,ev,T,N,valid
R=len(base); found=0
for k in range(R+1):
    for src in range(N, N+k):
        g=[list(x) for x in base]
        for x in g:
            for t in (1,2):
                if x[t]>=N+k: x[t]+=1
        g.insert(k,['not',src,src]); notw=N+k
        G=[tuple(x) for x in g]
        for i in range(k+1,len(G)):
            if G[i][0]=='not': continue
            for pos in (1,2):
                h=list(G); op,a,b=h[i]; h[i]=(op,notw,b) if pos==1 else (op,a,notw)
                # second modification: any gate j != k, change op or an input
                for j in range(len(h)):
                    if j==k: continue
                    op2,a2,b2=h[j]
                    cands=[('and' if op2=='or' else 'or',a2,b2)]+[(op2,w,b2) for w in range(N+j)]+[(op2,a2,w) for w in range(N+j)]
                    for c in cands:
                        hh=list(h); hh[j]=c
                        if ev(hh)[-1]==T and valid(hh):
                            print('FOUND',hh,flush=True); found+=1
                            if found>=3: raise SystemExit
print('done',found)
