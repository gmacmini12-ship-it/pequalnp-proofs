import sys,pickle,os
from tree import rs,ind,FULL
from g import E, EDGES
VARS=8
def bit(f,x): return (f>>x)&1
def upd(x,i,b): return (x|(1<<i)) if b else (x&~(1<<i))
def good(f,i,c):
    g=rs(i,c,f)
    a=next(a for a in range(256) if bit(f,upd(a,i,1))!=bit(f,a))
    for b in range(256):
        for d in range(256):
            if bit(g,b)!=bit(g,d): return f'(good_at {a} {b} {d} (by decide +kernel))'
def W(x): return f'{x}#64'
class Gen:
    def term(self,node,fexpr,need):
        kind=node[0]
        if kind=='zero': return '(zero _)'
        if kind=='core':
            _,f,data=node
            if isinstance(data[2],int): cols,roots,_m=data
            else: P,cols,roots=data
            m=need-1
            if m<0: return '(zero _)'
            from core import replay
            assert not replay(m,list(roots)), 'core not strong enough'
            return (f'(CoreSearch.lower (n := {m}) (f := {fexpr}) [{", ".join(str(c) for c in cols)}] '
                    f'[{", ".join(str(r) for r in roots)}] (by decide +kernel) (by decide +kernel) '
                    f'(by unfold CoreSearch.Rep; decide +kernel) (by decide +kernel))')
        if kind=='one':
            _,i,c,f,ch=node
            if need<=0: return '(zero _)'
            fe=f'(rs {i} {"true" if c else "false"} {fexpr})'
            return f'(one (n := {need-1}) {i} {"true" if c else "false"} {good(f,i,c)} {self.term(ch,fe,need-1)})'
        if kind=='two':
            _,i,f,c0,c1=node
            if need<=0: return '(zero _)'
            if need==1:
                fe=f'(rs {i} false {fexpr})'
                return f'(one (n := 0) {i} false {good(f,i,0)} (zero _))'
            return (f'(two (n := {need-2}) {i} {good(f,i,0)} {good(f,i,1)} '
                    f'{self.term(c0,f"(rs {i} false {fexpr})",need-2)} {self.term(c1,f"(rs {i} true {fexpr})",need-2)})')
        raise ValueError(kind)
def build(name, cert, L, witness, out):
    frame=open('frame.lean',encoding='utf-8').read().replace('L_meta_29028',name)
    tgt=' || '.join(f'(x {u} && x {v})' for u,v in EDGES)
    lst='['+', '.join(map(str,E))+']'
    stmt_rhs=(f'decide (∃ i < ({lst} : List ℕ).length / 2, (List.ofFn x).getD (({lst} : List ℕ).getD (2 * i) 0) false = true ∧ '
              f'(List.ofFn x).getD (({lst} : List ℕ).getD (2 * i + 1) 0) false = true)')
    term=Gen().term(cert,'target',L)
    nW=len(witness); out_idx=8+nW-1
    wl=', '.join(f'⟨.{op}, [{a}, {b}]⟩' for op,a,b in witness)
    skel=open(f'../pequalnp-proofs/lean/PEqualNP/Outside/{name}.lean',encoding='utf-8').read()
    stmt=skel[skel.index(f'theorem PEqualNP.Outside.{name} :'):skel.rindex(':= by')]
    s=frame+f'''def target : F := fun x => {tgt}

theorem lm {{n m : ℕ}} {{f : F}} (h : Low n f) (hm : m ≤ n) : Low m f := fun k p => le_trans hm (h k p)

set_option maxRecDepth 16000 in
set_option maxHeartbeats 0 in
theorem lowerBound : Low {L} target := {term}

def witness : List Gate := [{wl}]

theorem witness_ok : ∀ g ∈ witness, (g.op = .and ∨ g.op = .or) ∧ g.inputs.length ≤ 2 := by
  simp [witness]

set_option maxRecDepth 16000 in
set_option maxHeartbeats 0 in
theorem witness_eval : ∀ x : X, Circuit.eval ⟨witness, {out_idx}⟩ (List.ofFn x) = target x := by
  decide +kernel

set_option maxRecDepth 16000 in
set_option maxHeartbeats 0 in
theorem target_eq : ∀ x : X, target x = {stmt_rhs} := by
  decide +kernel

end PEqualNP.Outside.{name}_aux

open PEqualNP.Outside.{name}_aux in
{stmt}:= by
  intro gates o hg _ he
  by_cases hs : {nW} ≤ gates.length
  · exact ⟨witness, {out_idx}, witness_ok, hs, fun x => (witness_eval x).trans (target_eq x)⟩
  · exact ⟨gates, o, all_not_not lowerBound gates o hg (by omega)
      (fun x => (he x).trans (target_eq x).symm), le_rfl, he⟩
'''
    open(out,'w',encoding='utf-8').write(s)
