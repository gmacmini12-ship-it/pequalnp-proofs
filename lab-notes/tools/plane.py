import itertools
N=17
E=set()
for x3 in range(6):
    for x4 in range(4):
        L = 6 + x3//3 if x4==0 else 8 + (3*x3+(x4-1) if x3<3 else 3*(x4-1)+(x3-3))
        E.add((x3,L))
print(sorted(E), len(E))
adj={v:set() for v in range(N)}
for a,b in E: adj[a].add(b); adj[b].add(a)
# maximal independent sets via Bron-Kerbosch on complement
mis=[]
def bk(R,P,X):
    if not P and not X: mis.append(R); return
    for v in list(P):
        bk(R|{v}, {u for u in P if u not in adj[v] and u!=v}, {u for u in X if u not in adj[v] and u!=v})
        P=P-{v}; X=X|{v}
bk(set(),set(range(N)),set())
print('MIS',len(mis))
import json; json.dump({'E':sorted(E),'mis':[sorted(m) for m in mis]},open('plane.json','w'))
