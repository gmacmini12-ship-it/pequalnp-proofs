import random,sys,math
N=7; FULL=(1<<128)-1
IN=[sum(1<<x for x in range(128) if x>>j&1) for j in range(N)]
T=sum(1<<x for x in range(128) if bin(x).count('1')>=4)
base=[('and',6,1),('or',0,3),('and',3,0),('or',7,9),('and',2,10),('and',8,4),('or',8,4),('and',7,9),('or',10,2),('or',5,14),('or',1,6),('or',12,16),('and',15,18),('and',17,13),('and',16,12),('and',19,20),('or',11,22),('or',19,20),('or',21,23),('and',25,24)]
def ev(g):
    w=list(IN)
    for op,a,b in g:
        w.append(w[a]&w[b] if op=='and' else (w[a]|w[b] if op=='or' else FULL^w[a]))
    return w
assert ev(base)[-1]==T
def valid(g):
    R=len(g); out=N+R-1
    used=set()
    for op,a,b in g: used.add(a); used.add(b) if op!='not' else None
    for j in range(R-1):
        if N+j not in used: return False
    nots=[i for i,(op,a,b) in enumerate(g) if op=='not']
    if not any(a>=N for i in nots for (op,a,b) in [g[i]]): return False
    for i in nots:
        a=g[i][1]
        if a>=N and g[a-N][0]=='not': return False
    return True
def cost(g):
    c=bin(ev(g)[-1]^T).count('1')
    if not valid(g): c+=3
    return c
if __name__!="__main__": raise SystemExit
rnd=random.Random(int(sys.argv[1]))
best=None
for restart in range(1000):
    # insert NOT at random position k reading a random earlier gate
    k=rnd.randrange(1,20)
    g=[list(x) for x in base]
    # shift indices >= N+k by 1
    for x in g:
        for t in (1,2):
            if x[t]>=N+k: x[t]+=1
    g.insert(k,['not',N+rnd.randrange(k),0]); g[k][2]=g[k][1]
    g=[tuple(x) for x in g]
    cur=cost(g)
    for it in range(20000):
        Tm=1.0*(1-it/20000)+0.05
        i=rnd.randrange(len(g)); old=g[i]; op,a,b=old
        m=rnd.randrange(3)
        if op=='not':
            a=N+rnd.randrange(i) if i>0 else rnd.randrange(N); b=a
        elif m==0: op='and' if op=='or' else 'or'
        elif m==1: a=rnd.randrange(N+i)
        else: b=rnd.randrange(N+i)
        g[i]=(op,a,b)
        c=cost(g)
        if c<=cur or rnd.random()<math.exp((cur-c)/Tm): cur=c
        else: g[i]=old
        if cur==0:
            print('FOUND',g,flush=True); sys.exit(0)
