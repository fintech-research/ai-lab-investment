import AILabProofs.Proposition1Phi
import AILabProofs.Reductions

set_option linter.style.header false

/-!
# Allocation alone in Dario's dilemma (Proposition 3)

Formalizes the $z$-coordinate closed form and global rankings of Proposition 3
(`paper/_model.qmd`, `eq-allocation-loss`, and `paper/_appendix.qmd`,
`eq-allocation-G`). Both policies earn revenue at the true weight
t = λ_true A_H; only the argument z = λ_invest A_H of the split changes.
The comparison is conditional on common entry demand and capacity and uses
the going-concern payoff of Section 2 and Proposition 1.
-/

namespace AILab.AllocationDilemma

open Real Set

noncomputable section

/-- Elasticity of training odds with respect to the arrival rate. -/
def p (α : ℝ) := 1 / (1 - α)

/-- The two coefficients let us use the same derivative for level errors and
for the two sides of a multiplicative error. -/
def score (α a b t z : ℝ) :=
  (a + b * t * z ^ (p α - 1)) / (a + b * z ^ p α) ^ α

/-- Revenue in units of X K^α / (r - μ_L + λ_true). -/
def G (α t : ℝ) := score α 1 1 t

/-- Fraction of gross revenue value lost, evaluated at the true rate. -/
def loss (α t z : ℝ) := 1 - G α t z / G α t t

variable {α a b t z x y d : ℝ}

private theorem p_gt_one (hα : 0 < α) (h1 : α < 1) : 1 < p α := by
  rw [p, lt_div_iff₀ (by linarith : 0 < 1 - α)]
  linarith

private theorem exponent (h1 : α < 1) : p α * α = p α - 1 := by
  unfold p
  have := (sub_pos.mpr h1).ne'
  field_simp
  ring

theorem G_pos (α : ℝ) (ht : 0 < t) (hz : 0 < z) : 0 < G α t z := by
  unfold G score
  positivity

/-- Substitute Proposition 1's split into the true allocation objective. -/
theorem allocation (h1 : α < 1) (t : ℝ) (hz : 0 < z) :
    (1 - phiStar (1 - α) z) ^ α + t * phiStar (1 - α) z ^ α = G α t z := by
  have hp : 0 < z ^ p α := by positivity
  have hd : 0 < 1 + z ^ p α := by positivity
  have hφ : phiStar (1 - α) z = z ^ p α / (1 + z ^ p α) := rfl
  rw [hφ, show 1 - z ^ p α / (1 + z ^ p α) = 1 / (1 + z ^ p α) by field_simp; ring,
    div_rpow zero_le_one hd.le, one_rpow, div_rpow hp.le hd.le,
    ← rpow_mul hz.le, exponent h1]
  unfold G score
  simp only [one_mul]
  ring

theorem informed (α : ℝ) (ht : 0 < t) : G α t t = (1 + t ^ p α) ^ (1 - α) := by
  unfold G score
  rw [one_mul, one_mul, rpow_sub_one ht.ne', mul_div_cancel₀ _ ht.ne',
    rpow_sub (by positivity : 0 < 1 + t ^ p α), rpow_one]

/-- C is the common positive factor X K^α / (r - μ_L + λ_true). -/
theorem efficiency {C : ℝ} (hC : 0 < C) (h1 : α < 1) (ht : 0 < t) (hz : 0 < z) :
    C * ((1 - phiStar (1 - α) z) ^ α + t * phiStar (1 - α) z ^ α) /
      (C * ((1 - phiStar (1 - α) t) ^ α + t * phiStar (1 - α) t ^ α)) =
    (1 + t * z ^ (p α - 1)) / ((1 + z ^ p α) ^ α * (1 + t ^ p α) ^ (1 - α)) := by
  rw [allocation h1 t hz, allocation h1 t ht, mul_div_mul_left _ _ hC.ne',
    informed α ht, G, score, one_mul, one_mul]
  ring

/-- Net loss is gross loss times a common positive multiplier if informed
net value is positive. No positivity assumption on mistaken net value is needed. -/
theorem net_loss {C D : ℝ} (hC : 0 < C) (ht : 0 < t) (z α : ℝ)
    (hV : 0 < C * G α t t - D) :
    ((C * G α t t - D) - (C * G α t z - D)) / (C * G α t t - D) =
      C * G α t t / (C * G α t t - D) * loss α t z ∧
      0 < C * G α t t / (C * G α t t - D) := by
  have hg := G_pos α ht ht
  refine ⟨?_, div_pos (mul_pos hC hg) hV⟩
  unfold loss
  field_simp
  ring

theorem loss_lt_iff (α x y : ℝ) (ht : 0 < t) :
    loss α t x < loss α t y ↔ G α t y < G α t x := by
  rw [loss, loss, sub_lt_sub_iff_left, div_lt_div_iff_of_pos_right (G_pos α ht ht)]

/-- Differentiate once for all three error metrics. -/
theorem hasDerivAt_score (h1 : α < 1) (ha : 0 < a) (hb : 0 < b) (t : ℝ) (hz : 0 < z) :
    HasDerivAt (score α a b t)
      (a * b * (p α - 1) * (t - z) * z ^ (p α - 2) /
        (a + b * z ^ p α) ^ (1 + α)) z := by
  have hd : 0 < a + b * z ^ p α := by positivity
  have dn := (((hasDerivAt_id' z).rpow_const (p := p α - 1)
    (Or.inl hz.ne')).const_mul (b * t)).const_add a
  have dd := ((((hasDerivAt_id' z).rpow_const (p := p α)
    (Or.inl hz.ne')).const_mul b).const_add a).rpow_const (p := α) (Or.inl hd.ne')
  convert dn.div dd (rpow_pos_of_pos hd α).ne' using 1 <;> try rfl
  rw [rpow_add hd, rpow_one, rpow_sub_one hd.ne',
    show p α - 2 = p α - 1 - 1 by ring, rpow_sub_one hz.ne', rpow_sub_one hz.ne',
    ← exponent h1]
  field_simp
  ring

/-- Weight multiplying t-z in the marginal revenue formula. -/
def weight (α z : ℝ) :=
  (p α - 1) * z ^ (p α - 2) / (1 + z ^ p α) ^ (1 + α)

theorem hasDerivAt_G (h1 : α < 1) (t : ℝ) (hz : 0 < z) :
    HasDerivAt (G α t) ((t - z) * weight α z) z := by
  convert hasDerivAt_score h1 one_pos one_pos t hz using 1 <;> try rfl
  unfold weight
  simp only [one_mul]
  ring

private theorem weight_pos (hα : 0 < α) (h1 : α < 1) (hz : 0 < z) : 0 < weight α z := by
  have := sub_pos.mpr (p_gt_one hα h1)
  unfold weight
  positivity

/-- Every strictly positive mistaken belief has a strictly positive loss
below one, even when the level and horizon rankings can reverse. -/
theorem loss_bounds (hα : 0 < α) (h1 : α < 1) (ht : 0 < t) (hz : 0 < z) (hne : z ≠ t) :
    0 < loss α t z ∧ loss α t z < 1 := by
  have slope {u v : ℝ} (hu : 0 < u) (huv : u < v) :=
    exists_hasDerivAt_eq_slope (G α t) (fun x => (t - x) * weight α x) huv
      (fun _ hx => (hasDerivAt_G h1 t (hu.trans_le hx.1)).continuousAt.continuousWithinAt)
      (fun _ hx => hasDerivAt_G h1 t (hu.trans hx.1))
  have hlt : G α t z < G α t t := by
    rcases hne.lt_or_gt with h | h
    · obtain ⟨c, hc, he⟩ := slope hz h
      rw [eq_div_iff (sub_pos.mpr h).ne'] at he
      exact sub_pos.mp (he ▸ mul_pos (mul_pos (sub_pos.mpr hc.2)
        (weight_pos hα h1 (hz.trans hc.1))) (sub_pos.mpr h))
    · obtain ⟨c, hc, he⟩ := slope ht h
      rw [eq_div_iff (sub_pos.mpr h).ne'] at he
      exact sub_neg.mp (he ▸ mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos (sub_neg.mpr hc.1)
        (weight_pos hα h1 (ht.trans hc.1))) (sub_pos.mpr h))
  have hg := G_pos α ht ht
  exact ⟨sub_pos.mpr ((div_lt_one hg).mpr hlt),
    sub_lt_self _ (div_pos (G_pos α ht hz) hg)⟩

theorem weight_strictAntiOn (hα : 0 < α) (hhalf : α ≤ 1 / 2) :
    StrictAntiOn (weight α) (Ioi 0) := by
  have h1 : α < 1 := by linarith
  have hp := p_gt_one hα h1
  have he : p α - 2 ≤ 0 := by
    rw [sub_nonpos, p, div_le_iff₀ (by linarith : 0 < 1 - α)]
    linarith
  intro x hx y hy hxy
  change 0 < x at hx
  change 0 < y at hy
  have hp0 : 0 < p α := by linarith
  have hn := rpow_le_rpow_of_nonpos hx hxy.le he
  have hd := rpow_lt_rpow (by positivity : 0 ≤ 1 + x ^ p α)
    (add_lt_add_right (rpow_lt_rpow hx.le hxy hp0) 1) (by linarith : 0 < 1 + α)
  have hc := sub_pos.mpr hp
  unfold weight
  exact (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hn hc.le)
    (by positivity)).trans_lt (div_lt_div_of_pos_left (by positivity) (by positivity) hd)

/-- Equal level errors of size d = A_H h. The pessimist loses more. -/
theorem level_errors (hα : 0 < α) (hhalf : α ≤ 1 / 2) (hd : 0 < d) (hdt : d < t) :
    loss α t (t + d) < loss α t (t - d) := by
  rw [loss_lt_iff _ _ _ (hd.trans hdt)]
  exact Reductions.level_ranking hd hdt (fun _ hz => hasDerivAt_G (by linarith) t hz)
    (weight_strictAntiOn hα hhalf)

/-- Reciprocating the weights interchanges training and inference. -/
theorem reciprocal (h1 : α < 1) (ht : 0 < t) (hz : 0 < z) :
    G α t z⁻¹ = t * G α t⁻¹ z := by
  have hφ : phiStar (1 - α) z⁻¹ = 1 - phiStar (1 - α) z := by
    unfold phiStar
    rw [inv_rpow hz.le]
    have hp : 0 < z ^ (1 / (1 - α)) := by positivity
    field_simp
    ring
  rw [← allocation h1 t (inv_pos.mpr hz), ← allocation h1 t⁻¹ hz, hφ, sub_sub_cancel]
  field_simp
  ring

/-- Equal horizon errors of size d = ΔT / A_H. The optimist loses more. -/
theorem year_errors (hα : 0 < α) (hhalf : α ≤ 1 / 2) (ht : 0 < t)
    (hd : 0 < d) (hdt : d < t⁻¹) :
    loss α t (t⁻¹ + d)⁻¹ < loss α t (t⁻¹ - d)⁻¹ := by
  have hi := inv_pos.mpr ht
  have hl := level_errors hα hhalf hd hdt
  rw [loss_lt_iff _ _ _ hi] at hl
  rw [loss_lt_iff _ _ _ ht, reciprocal (by linarith) ht (sub_pos.mpr hdt),
    reciprocal (by linarith) ht (add_pos hi hd)]
  exact mul_lt_mul_of_pos_left hl ht

/-- For p > 2 this derivative changes sign at z^p = (p-2)/(p+1). -/
theorem hasDerivAt_weight (h1 : α < 1) (hz : 0 < z) :
    HasDerivAt (weight α)
      (weight α z * (p α - 2 - (p α + 1) * z ^ p α) / (z * (1 + z ^ p α))) z := by
  have hd : 0 < 1 + z ^ p α := by positivity
  have dn := ((hasDerivAt_id' z).rpow_const (p := p α - 2)
    (Or.inl hz.ne')).const_mul (p α - 1)
  have dd := (((hasDerivAt_id' z).rpow_const (p := p α)
    (Or.inl hz.ne')).const_add 1).rpow_const (p := 1 + α) (Or.inl hd.ne')
  convert dn.div dd (rpow_pos_of_pos hd (1 + α)).ne' using 1 <;> try rfl
  unfold weight
  rw [rpow_sub_one hd.ne', rpow_sub_one hz.ne' (p α - 2), rpow_sub_one hz.ne' (p α)]
  field_simp
  linear_combination (p α - 1) * z ^ p α * exponent h1

/-- When the whole interval lies on the rising side of the weight, the
optimist loses more. This region is nonempty only for α > 1/2. -/
theorem level_reversal (hα : 0 < α) (h1 : α < 1) (hd : 0 < d) (hdt : d < t)
    (hsmall : (p α + 1) * (t + d) ^ p α ≤ p α - 2) :
    loss α t (t - d) < loss α t (t + d) := by
  have ht := hd.trans hdt
  have hp := zero_lt_one.trans (p_gt_one hα h1)
  have hw : StrictMonoOn (weight α) (Ioc 0 (t + d)) := by
    apply strictMonoOn_of_deriv_pos (convex_Ioc 0 (t + d))
      (fun _ hx => (hasDerivAt_weight h1 hx.1).continuousAt.continuousWithinAt)
    intro x hx
    rw [interior_Ioc] at hx
    have hx0 := hx.1
    have hlt := (mul_lt_mul_of_pos_left (rpow_lt_rpow hx0.le hx.2 hp)
      (by positivity : 0 < p α + 1)).trans_le hsmall
    rw [(hasDerivAt_weight h1 hx0).deriv]
    exact div_pos (mul_pos (weight_pos hα h1 hx0) (sub_pos.mpr hlt)) (by positivity)
  let F (x : ℝ) := G α t (t - x) - G α t (t + x)
  have diff (x : ℝ) (hx : x ∈ Icc 0 d) :
      HasDerivAt F (x * (weight α (t + x) - weight α (t - x))) x := by
    have hm := (hasDerivAt_G h1 t (sub_pos.mpr (hx.2.trans_lt hdt))).comp x
      ((hasDerivAt_id' x).const_sub t)
    have hp' := (hasDerivAt_G h1 t (add_pos_of_pos_of_nonneg ht hx.1)).comp x
      ((hasDerivAt_id' x).const_add t)
    convert hm.sub hp' using 1 <;> try rfl
    ring
  obtain ⟨c, hc, he⟩ := exists_hasDerivAt_eq_slope F
    (fun x => x * (weight α (t + x) - weight α (t - x))) hd
    (fun x hx => (diff x hx).continuousAt.continuousWithinAt)
    (fun x hx => diff x (Ioo_subset_Icc_self hx))
  have hc0 := hc.1
  have hcd := hc.2
  have hlt := hw (show t - c ∈ Ioc 0 (t + d) from ⟨by linarith, by linarith⟩)
    (show t + c ∈ Ioc 0 (t + d) from ⟨by linarith, by linarith⟩) (by linarith)
  rw [show F 0 = 0 by simp [F], sub_zero, sub_zero, eq_div_iff hd.ne'] at he
  rw [loss_lt_iff _ _ _ ht, ← sub_pos]
  change 0 < F d
  rw [← he]
  exact mul_pos (mul_pos hc0 (sub_pos.mpr hlt)) hd

/-- Reciprocal version of the reversal on a short expected horizon. -/
theorem year_reversal (hα : 0 < α) (h1 : α < 1) (ht : 0 < t)
    (hd : 0 < d) (hdt : d < t⁻¹)
    (hsmall : (p α + 1) * (t⁻¹ + d) ^ p α ≤ p α - 2) :
    loss α t (t⁻¹ - d)⁻¹ < loss α t (t⁻¹ + d)⁻¹ := by
  have hi := inv_pos.mpr ht
  have hl := level_reversal hα h1 hd hdt hsmall
  rw [loss_lt_iff _ _ _ hi] at hl
  rw [loss_lt_iff _ _ _ ht, reciprocal h1 ht (sub_pos.mpr hdt),
    reciprocal h1 ht (add_pos hi hd)]
  exact mul_lt_mul_of_pos_left hl ht

/-- In factor coordinates the optimistic and pessimistic revenues differ
only by exchanging the two coefficients 1 and t^p. -/
theorem factor_scores (h1 : α < 1) (ht : 0 < t) (hx : 0 < x) :
    G α t (t * x) = score α 1 (t ^ p α) 1 x ∧
    G α t (t / x) = score α (t ^ p α) 1 1 x := by
  unfold G score
  have hp : 0 < x ^ p α := by positivity
  constructor
  · rw [mul_rpow ht.le hx.le, mul_rpow ht.le hx.le, rpow_sub_one ht.ne']
    field_simp
  · rw [div_rpow ht.le hx.le, div_rpow ht.le hx.le,
      show 1 + 1 * (t ^ p α / x ^ p α) = (t ^ p α + 1 * x ^ p α) / x ^ p α by
        field_simp; ring,
      div_rpow (by positivity) hp.le, ← rpow_mul hx.le, exponent h1,
      rpow_sub_one ht.ne']
    field_simp
    ring

/-- On x > 1 both scores decrease. The larger denominator gives a less
negative slope, and the scores coincide at x = 1. -/
theorem score_swap (hα : 0 < α) (h1 : α < 1) (ha : 0 < a) (hab : a < b) (hx : 1 < x) :
    score α b a 1 x < score α a b 1 x := by
  have hb := ha.trans hab
  have hp := p_gt_one hα h1
  let F (y : ℝ) := score α a b 1 y - score α b a 1 y
  have mono : StrictMonoOn F (Ici 1) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici 1)
    · intro y hy
      have hy0 := zero_lt_one.trans_le (mem_Ici.mp hy)
      exact ((hasDerivAt_score h1 ha hb 1 hy0).sub
        (hasDerivAt_score h1 hb ha 1 hy0)).continuousAt.continuousWithinAt
    intro y hy
    rw [interior_Ici, mem_Ioi] at hy
    have hy0 := zero_lt_one.trans hy
    have hpow := one_lt_rpow hy (zero_lt_one.trans hp)
    have hden : b + a * y ^ p α < a + b * y ^ p α := by
      nlinarith [mul_pos (sub_pos.mpr hab) (sub_pos.mpr hpow)]
    have hd := rpow_lt_rpow (by positivity) hden (by linarith : 0 < 1 + α)
    have hn : a * b * (p α - 1) * (1 - y) * y ^ (p α - 2) < 0 :=
      mul_neg_of_neg_of_pos (mul_neg_of_pos_of_neg
        (mul_pos (mul_pos ha hb) (sub_pos.mpr hp)) (sub_neg.mpr hy)) (by positivity)
    change 0 < deriv (score α a b 1 - score α b a 1) y
    rw [((hasDerivAt_score h1 ha hb 1 hy0).sub
      (hasDerivAt_score h1 hb ha 1 hy0)).deriv, sub_pos, mul_comm b a,
      div_lt_div_iff₀ (by positivity) (by positivity)]
    exact mul_lt_mul_of_neg_left hd hn
  have base : F 1 = 0 := by simp [F, score, add_comm a b]
  have h := mono self_mem_Ici (mem_Ici.mpr hx.le) hx
  rw [base] at h
  exact sub_pos.mp h

/-- All three signs for equal proportional errors. x is the common factor e^s. -/
theorem proportional_errors (hα : 0 < α) (h1 : α < 1) (ht : 0 < t) (hx : 1 < x) :
    (loss α t (t * x) < loss α t (t / x) ↔ 1 < t) ∧
    (loss α t (t * x) = loss α t (t / x) ↔ t = 1) ∧
    (loss α t (t / x) < loss α t (t * x) ↔ t < 1) := by
  obtain ⟨hu, hl⟩ := factor_scores h1 ht (zero_lt_one.trans hx)
  have hp := zero_lt_one.trans (p_gt_one hα h1)
  rcases lt_trichotomy t 1 with h | h | h
  · have hpow := rpow_lt_rpow ht.le h hp
    rw [one_rpow] at hpow
    have hlt : loss α t (t / x) < loss α t (t * x) := by
      rw [loss_lt_iff _ _ _ ht, hu, hl]
      exact score_swap hα h1 (by positivity) hpow hx
    grind
  · have he : loss α t (t * x) = loss α t (t / x) := by
      rw [loss, loss, hu, hl, h, one_rpow]
    grind
  · have hlt : loss α t (t * x) < loss α t (t / x) := by
      rw [loss_lt_iff _ _ _ ht, hu, hl]
      exact score_swap hα h1 one_pos (one_lt_rpow h hp) hx
    grind

/-- Equal log errors, including parity and the reversal below the cutoff. -/
theorem log_errors {s : ℝ} (hα : 0 < α) (h1 : α < 1) (ht : 0 < t) (hs : 0 < s) :
    (loss α t (t * exp s) < loss α t (t * exp (-s)) ↔ 1 < t) ∧
    (loss α t (t * exp s) = loss α t (t * exp (-s)) ↔ t = 1) ∧
    (loss α t (t * exp (-s)) < loss α t (t * exp s) ↔ t < 1) := by
  rw [exp_neg, ← div_eq_mul_inv]
  exact proportional_errors hα h1 ht (one_lt_exp_iff.mpr hs)

end

end AILab.AllocationDilemma
