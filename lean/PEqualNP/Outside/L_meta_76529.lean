import PEqualNP.Defs

namespace PEqualNP.Outside.L_meta_76529

open PEqualNP.CircuitLowerBounds

def witness : Circuit :=
  ⟨[⟨GateOp.or, [4, 8]⟩, ⟨GateOp.or, [5, 9]⟩, ⟨GateOp.or, [7, 11]⟩, ⟨GateOp.or, [0, 13]⟩, ⟨GateOp.or, [11, 6]⟩, ⟨GateOp.or, [9, 12]⟩, ⟨GateOp.or, [0, 2]⟩, ⟨GateOp.or, [3, 15]⟩, ⟨GateOp.and, [17, 18]⟩, ⟨GateOp.and, [14, 15]⟩, ⟨GateOp.or, [16, 19]⟩, ⟨GateOp.and, [12, 22]⟩, ⟨GateOp.or, [20, 1]⟩, ⟨GateOp.or, [23, 21]⟩, ⟨GateOp.or, [10, 24]⟩, ⟨GateOp.or, [26, 25]⟩], 27⟩

theorem witness_gates : PEqualNP.MetaComplexity.Monotone2 witness := by
  intro g hg
  simp only [witness, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> simp

theorem witness_reads : PEqualNP.MetaComplexity.NestedCover.ReadsBack 12 witness := by
  decide +kernel

theorem witness_represents : PEqualNP.Represents.Represents
    (fun (i : Fin 6) (j : Fin 6) => Nat.testBit 58943721470 (6 * i.val + j.val)) witness := by
  decide +kernel

end PEqualNP.Outside.L_meta_76529

theorem PEqualNP.Outside.L_meta_76529 : ∃ C : PEqualNP.CircuitLowerBounds.Circuit,
  PEqualNP.MetaComplexity.Monotone2 C ∧
  PEqualNP.MetaComplexity.NestedCover.ReadsBack 12 C ∧
  C.size ≤ 21 ∧
  PEqualNP.Represents.Represents (fun (i : Fin 6) (j : Fin 6) => Nat.testBit 58943721470 (6 * i.val + j.val)) C :=
  ⟨PEqualNP.Outside.L_meta_76529.witness, PEqualNP.Outside.L_meta_76529.witness_gates, PEqualNP.Outside.L_meta_76529.witness_reads, by decide, PEqualNP.Outside.L_meta_76529.witness_represents⟩
