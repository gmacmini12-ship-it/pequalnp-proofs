import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import PEqualNP.Defs

namespace PEqualNP.Outside.L_gct_137

noncomputable def p (x : ℝ) : ℝ := 200 * x ^ 14 - 200 * x ^ 13 + 25 * x ^ 2 - 25 * x + 6

lemma p_cont : Continuous p := by
  unfold p
  fun_prop

lemma root_down {a b : ℝ} (hab : a < b) (ha : 0 < p a) (hb : p b < 0) :
    ∃ x, a < x ∧ x < b ∧ p x = 0 := by
  obtain ⟨x, hx, hx0⟩ := intermediate_value_Ioo' hab.le p_cont.continuousOn ⟨hb, ha⟩
  exact ⟨x, hx.1, hx.2, hx0⟩

lemma root_up {a b : ℝ} (hab : a < b) (ha : p a < 0) (hb : 0 < p b) :
    ∃ x, a < x ∧ x < b ∧ p x = 0 := by
  obtain ⟨x, hx, hx0⟩ := intermediate_value_Ioo hab.le p_cont.continuousOn ⟨ha, hb⟩
  exact ⟨x, hx.1, hx.2, hx0⟩

lemma v0 : 0 < p 0 := by norm_num [p]
lemma v1 : p (1 / 2) < 0 := by norm_num [p]
lemma v2 : 0 < p (7 / 10) := by norm_num [p]
lemma v3 : p (9 / 10) < 0 := by norm_num [p]
lemma v4 : 0 < p 1 := by norm_num [p]

end PEqualNP.Outside.L_gct_137

theorem PEqualNP.Outside.L_gct_137 : (∃ S : Finset ℝ, 4 ≤ S.card ∧ ∀ x ∈ S, 0 < x ∧ x < 1 ∧ 200 * x ^ 14 - 200 * x ^ 13 + 25 * x ^ 2 - 25 * x + 6 = 0) := by
  obtain ⟨x1, h1a, h1b, h1⟩ := PEqualNP.Outside.L_gct_137.root_down (by norm_num) PEqualNP.Outside.L_gct_137.v0 PEqualNP.Outside.L_gct_137.v1
  obtain ⟨x2, h2a, h2b, h2⟩ := PEqualNP.Outside.L_gct_137.root_up (by norm_num) PEqualNP.Outside.L_gct_137.v1 PEqualNP.Outside.L_gct_137.v2
  obtain ⟨x3, h3a, h3b, h3⟩ := PEqualNP.Outside.L_gct_137.root_down (by norm_num) PEqualNP.Outside.L_gct_137.v2 PEqualNP.Outside.L_gct_137.v3
  obtain ⟨x4, h4a, h4b, h4⟩ := PEqualNP.Outside.L_gct_137.root_up (by norm_num) PEqualNP.Outside.L_gct_137.v3 PEqualNP.Outside.L_gct_137.v4
  have h12 : x1 ≠ x2 := by intro h; linarith
  have h13 : x1 ≠ x3 := by intro h; linarith
  have h14 : x1 ≠ x4 := by intro h; linarith
  have h23 : x2 ≠ x3 := by intro h; linarith
  have h24 : x2 ≠ x4 := by intro h; linarith
  have h34 : x3 ≠ x4 := by intro h; linarith
  refine ⟨{x1, x2, x3, x4}, ?_, ?_⟩
  · have hc : ({x1, x2, x3, x4} : Finset ℝ).card = 4 := by
      rw [Finset.card_insert_of_notMem (by simp [h12, h13, h14]),
        Finset.card_insert_of_notMem (by simp [h23, h24]), Finset.card_pair h34]
    omega
  · intro x hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl | rfl | rfl
    · exact ⟨by linarith, by linarith, h1⟩
    · exact ⟨by linarith, by linarith, h2⟩
    · exact ⟨by linarith, by linarith, h3⟩
    · exact ⟨by linarith, by linarith, h4⟩
