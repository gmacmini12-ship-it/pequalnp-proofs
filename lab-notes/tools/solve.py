# usage: python3 solve.py UNIT  -> tries to produce a Lean proof file for a one-NOT unit
import sys,os,re,subprocess,time,pickle,json
S='/tmp/claude-0/-home-user/a5f08952-c7e9-5968-82c4-e4cff078c761/scratchpad'
unit=sys.argv[1]; name=unit.replace('-','_')
skel=f'{S}/pequalnp-proofs/lean/PEqualNP/Outside/{name}.lean'
txt=open(skel,encoding='utf-8').read()
m=re.search(r'\(\[([0-9, ]+)\] : List ℕ\)',txt); E=m.group(1).replace(' ','')
os.environ['EDGES']=E
import importlib, g, tree, gen
L,cert=tree.val(tree.F0)
print('LOW',L,flush=True)
es=E.replace(',',' ').split()
budget=int(sys.argv[2]) if len(sys.argv)>2 else 240
procs=[subprocess.Popen(['timeout',str(budget),f'{S}/work/msa',str(L+1),str(s),'3000000']+es,stdout=subprocess.PIPE,text=True) for s in range(1,4)]
wit=None
while procs and wit is None:
    for p in list(procs):
        if p.poll() is not None:
            out=p.stdout.read(); procs.remove(p)
            if 'FOUND' in out:
                wit=[(l.split()[0],int(l.split()[1]),int(l.split()[2])) for l in out.strip().split('\n')[1:]]
                break
    time.sleep(1)
for p in procs: p.kill()
if wit is None: print('NOWITNESS',L+1); sys.exit(2)
# verify witness
for x in range(256):
    v=[bool(x>>j&1) for j in range(8)]
    for op,a,b in wit: v.append(v[a] and v[b] if op=='and' else v[a] or v[b])
    assert v[-1]==g.TT[x]
print('WITNESS',len(wit),wit,flush=True)
gen.build(name,cert,L,wit,skel)
print('WROTE',skel)
