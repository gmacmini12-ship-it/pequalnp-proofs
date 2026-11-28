import itertools,random,sys
from g import EDGES,TT
E=set(frozenset(e) for e in EDGES)
V=range(8)
bics=[]
for a in range(1,256):
    A=[i for i in V if a>>i&1]
    for b in range(a+1,256):
        if a&b: continue
        B=[i for i in V if b>>i&1]
        if all(frozenset((x,y)) in E for x in A for y in B): bics.append((a,b))
def paar(sets,rnd):
    sets=[set(i for i in V if s>>i&1) for s in sets]
    cost=0; nxt=8; gates=[]; wires={i:i for i in V}
    sets=[set(s) for s in sets]
    while True:
        cnt={}
        for s in sets:
            for p in itertools.combinations(sorted(s),2): cnt[p]=cnt.get(p,0)+1
        if not cnt or max(cnt.values())<2: break
        m=max(cnt.values()); cands=[p for p,c in cnt.items() if c==m]; p=rnd.choice(cands)
        gates.append(('or',p[0],p[1])); new=nxt; nxt+=1
        for s in sets:
            if p[0] in s and p[1] in s: s.discard(p[0]); s.discard(p[1]); s.add(new)
    outs=[]
    for s in sets:
        l=sorted(s); w=l[0]
        for x in l[1:]: gates.append(('or',w,x)); w=nxt; nxt+=1
        outs.append(w)
    return gates,outs,nxt
def build(cover,rnd):
    sets=[x for ab in cover for x in ab]
    gates,outs,nxt=paar(sets,rnd)
    out=None
    for i in range(len(cover)):
        gates.append(('and',outs[2*i],outs[2*i+1])); w=nxt; nxt+=1
        if out is None: out=w
        else: gates.append(('or',out,w)); out=nxt; nxt+=1
    return gates
def covers(cover):
    c=set()
    for a,b in cover:
        for x in V:
            if a>>x&1:
                for y in V:
                    if b>>y&1: c.add(frozenset((x,y)))
    return c==E
def check(gates):
    for x in range(256):
        v=[bool(x>>j&1) for j in range(8)]
        for op,a,b in gates: v.append(v[a] and v[b] if op=='and' else v[a] or v[b])
        if v[-1]!=TT[x]: return False
    return True
rnd=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 0)
best=None
edges=list(E)
for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 20000):
    cover=[]; cov=set()
    order=edges[:]; rnd.shuffle(order)
    for e in order:
        if e in cov: continue
        cand=[bc for bc in bics if any((bc[0]>>x&1 and bc[1]>>y&1) or (bc[0]>>y&1 and bc[1]>>x&1) for x,y in [tuple(e)])]
        bc=rnd.choice(cand) if rnd.random()<0.5 else max(cand,key=lambda t:bin(t[0]).count('1')*bin(t[1]).count('1')+rnd.random())
        cover.append(bc)
        for x in V:
            if bc[0]>>x&1:
                for y in V:
                    if bc[1]>>y&1: cov.add(frozenset((x,y)))
    # prune redundant
    for i in range(len(cover)-1,-1,-1):
        if covers(cover[:i]+cover[i+1:]): cover.pop(i)
    for r in range(3):
        g=build(cover,rnd)
        if best is None or len(g)<len(best):
            assert check(g); best=g; print(len(g),cover,flush=True)
print('BEST',len(best),best)
