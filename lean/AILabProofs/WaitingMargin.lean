import Mathlib

set_option linter.style.header false

/-! # Lemma 1(ii): flexible-scale waiting margin -/

namespace AILab

open MeasureTheory

/-- Multiplying the discounted moment by the normalized scale cost recovers the original cost. -/
theorem waiting_cost (k m γ : ℝ) (hk : 0 ≤ k) (hm : 0 < m) (hγ : γ ≠ 0) :
    (k / m ^ (1 / γ)) ^ γ * m = k ^ γ := by
  rw [Real.div_rpow hk (Real.rpow_nonneg hm.le _), ← Real.rpow_mul hm.le]
  field_simp [hγ, hm.ne']
  simp

/-- Hölder for the discounted measure, applied to capacity growth and the constant one. -/
theorem waiting_moment {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsFiniteMeasure μ]
    {γ q : ℝ} (hq : γ.HolderConjugate q) {f : Ω → ℝ}
    (hf : 0 ≤ᵐ[μ] f) (hLp : MemLp f (ENNReal.ofReal γ) μ) :
    ∫ x, f x ∂μ ≤ (∫ x, f x ^ γ ∂μ) ^ (1 / γ) * μ.real Set.univ ^ (1 / q) := by
  simpa using integral_mul_le_Lp_mul_Lq_of_nonneg hq hf
    (Filter.Eventually.of_forall (fun _ : Ω => zero_le_one)) hLp
    (memLp_const (μ := μ) (1 : ℝ))

/-- Raising the revenue ratio to the positive tail exponent gives the waiting margin. -/
theorem waiting_revenue (a m θ : ℝ) (ha : 0 ≤ a) (hm : 0 < m) (ht : 0 < θ) :
    1 ≤ a * m ^ (1 / θ) ↔ 1 ≤ m * a ^ θ := by
  rw [← Real.rpow_le_rpow_iff (by norm_num : (0:ℝ) ≤ 1)
    (mul_nonneg ha (Real.rpow_nonneg hm.le _)) ht, Real.one_rpow,
    Real.mul_rpow ha (Real.rpow_nonneg hm.le _), ← Real.rpow_mul hm.le]
  simp [ht.ne', mul_comm]

/-- Baseline sign test after substituting the optimal allocation. The variables
are λ, λ+B, D+λ, H, and 1+u^5, respectively. -/
theorem waiting_polynomial (l b d h z : ℝ) (hl : 0 ≤ l) (hb : 0 < b)
    (hd : 0 ≤ d) (hh : 0 < h) (hz : 0 < z) :
    1 ≤ l / b * (d / h) ^ (15 / 11 : ℝ) / z ^ (9 / 11 : ℝ) ↔
      0 ≤ l ^ 11 * d ^ 15 - b ^ 11 * h ^ 15 * z ^ 9 := by
  have hpow (x : ℝ) (hx : 0 ≤ x) (n : ℕ) :
      (x ^ ((n : ℝ) / 11)) ^ (11 : ℕ) = x ^ n := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hx, ← Real.rpow_natCast x n]
    norm_num
  have hz9 := hpow z hz.le 9
  have hd15 := hpow (d/h) (div_nonneg hd hh.le) 15
  push_cast at hz9 hd15
  rw [le_div_iff₀ (Real.rpow_pos_of_pos hz _), one_mul,
    ← pow_le_pow_iff_left₀ (Real.rpow_nonneg hz.le _)
      (mul_nonneg (div_nonneg hl hb.le) (Real.rpow_nonneg (div_nonneg hd hh.le) _))
      (by decide : (11 : ℕ) ≠ 0), mul_pow, hz9, hd15,
    div_pow, div_pow, div_mul_div_comm, le_div_iff₀ (by positivity), sub_nonneg]
  ring_nf

end AILab
