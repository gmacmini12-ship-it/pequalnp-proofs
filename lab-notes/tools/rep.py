import sys,random,itertools
n=int(sys.argv[1]); mask=int(sys.argv[2]); R=int(sys.argv[3]); iters=int(sys.argv[4]) if len(sys.argv)>4 else 2000000
P=n*n; FULL=(1<<P)-1
IN=[sum(1<<(u*n+v) for v in range(n)) for u in range(n)]+[sum(1<<(u*n+v) for u in range(n)) for v in range(n)]
T=sum(1<<(u*n+v) for u in range(n) for v in range(n) if mask>>(n*u+v)&1)
print('rows',[bin(mask>>(n*u)&((1<<n)-1)) for u in range(n)])
rnd=random.Random(int(sys.argv[5]) if len(sys.argv)>5 else 1)
NI=2*n
def ev(g):
    w=list(IN)
    for op,a,b in g:
        w.append(w[a]&w[b] if op==0 else (w[a]|w[b] if op==1 else FULL^w[a]))
    return w
def cost(g): return bin(ev(g)[-1]^T).count('1')
import math
for rs in range(10**9):
    g=[[rnd.randrange(3),rnd.randrange(NI+i),rnd.randrange(NI+i)] for i in range(R)]
    cur=cost(g)
    for it in range(iters//100):
        Tm=1.5*(1-it/(iters//100))+0.05
        i=rnd.randrange(R); old=list(g[i]); k=rnd.randrange(3)
        if k==0: g[i][0]=rnd.randrange(3)
        else: g[i][k]=rnd.randrange(NI+i)
        c=cost(g)
        if c<=cur or rnd.random()<math.exp((cur-c)/Tm): cur=c
        else: g[i]=old
        if cur==0:
            print('FOUND',g); sys.exit(0)
