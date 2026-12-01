import PEqualNP.Defs

namespace PEqualNP.Outside.L_meta_120232

open PEqualNP.CircuitLowerBounds

def witness : Circuit :=
  ⟨[⟨GateOp.and, [9, 4]⟩, ⟨GateOp.or, [1, 2]⟩, ⟨GateOp.or, [8, 7]⟩, ⟨GateOp.or, [3, 11]⟩, ⟨GateOp.or, [5, 10]⟩, ⟨GateOp.not, [11]⟩, ⟨GateOp.and, [6, 15]⟩, ⟨GateOp.and, [13, 12]⟩, ⟨GateOp.or, [14, 17]⟩, ⟨GateOp.or, [16, 18]⟩], 19⟩

theorem witness_gates : PEqualNP.MetaComplexity.FanInTwo witness := by
  intro g hg
  simp only [witness, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> simp

theorem witness_reads : PEqualNP.MetaComplexity.NestedCover.ReadsBack 10 witness := by
  decide +kernel

theorem witness_represents : PEqualNP.Represents.Represents
    (fun (i : Fin 5) (j : Fin 5) => Nat.testBit 20428195 (5 * i.val + j.val)) witness := by
  decide +kernel

end PEqualNP.Outside.L_meta_120232

theorem PEqualNP.Outside.L_meta_120232 : ∃ C : PEqualNP.CircuitLowerBounds.Circuit,
  PEqualNP.MetaComplexity.FanInTwo C ∧
  PEqualNP.MetaComplexity.NestedCover.ReadsBack 10 C ∧
  C.size ≤ 10 ∧
  PEqualNP.Represents.Represents (fun (i : Fin 5) (j : Fin 5) => Nat.testBit 20428195 (5 * i.val + j.val)) C :=
  ⟨PEqualNP.Outside.L_meta_120232.witness, PEqualNP.Outside.L_meta_120232.witness_gates, PEqualNP.Outside.L_meta_120232.witness_reads, by decide, PEqualNP.Outside.L_meta_120232.witness_represents⟩
