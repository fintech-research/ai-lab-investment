import Mathlib

set_option linter.style.header false

/-! Conditional reductions in Internet Appendix A (Proposition IA.1, Lemma 1(ii),
Proposition 4(i), Numerical Finding 1, and analytical dilemma comparisons) and
Internet Appendix F (the follower under fairly priced debt). All integrals,
installed payoffs, and envelope derivatives used as inputs are derived on paper. -/

namespace AILab.Reductions

/-- Once the exercise residual is nonpositive, it is strictly negative further up.
Here p and q denote P/F at the two demands, and r and s denote R. -/
theorem residual_crossing {p q r s l : ℝ} (hp : 0 < p) (hpq : p < q)
    (hrs : r < s) (hl : 0 < l) (h : l - r * p ≤ 0) : l - s * q < 0 := by
  have hr : 0 < r := pos_of_mul_pos_left (by linarith : 0 < r * p) hp.le
  have hmul := mul_lt_mul_of_pos_right hrs hp
  have hmul' := mul_lt_mul_of_pos_left hpq (hr.trans hrs)
  linarith

/-- The increasing part of the integrated residual has no zero if positive.
The decreasing part has at most one. -/
theorem integrated_unique (F : ℝ → ℝ) {a x y : ℝ}
    (lo : ∀ t, 0 < t → t ≤ a → 0 < F t) (hi : StrictAntiOn F (Set.Ioi a))
    (hx : 0 < x) (hy : 0 < y) (fx : F x = 0) (fy : F y = 0) : x = y := by
  have ax : a < x := lt_of_not_ge fun h => (lo x hx h).ne' fx
  have ay : a < y := lt_of_not_ge fun h => (lo y hy h).ne' fy
  exact hi.injOn ax ay (fx.trans fy.symm)

/-- Cancellation of the upper Green moment U from the timing equation. -/
theorem green_cancel (b n L U v l : ℝ) (hv : 0 < v) (hn : n < b) :
    b * (l * (L + U) / (v * (b - n))) -
      l * (n * L + b * U) / (v * (b - n)) = l * L / v := by
  have h : 0 < b - n := sub_pos.mpr hn
  field_simp
  ring

/-- Optional-sampling bound in units of the initial power, after taking expectations. -/
theorem deviation_bound {gain H stopped initial : ℝ} (hH : 0 ≤ H)
    (dom : gain ≤ H * stopped) (sm : stopped ≤ initial) :
    gain ≤ H * initial := dom.trans (mul_le_mul_of_nonneg_left sm hH)

/-- Integrated equity and waiting equations give the leader timing equation.
The correction c is zero at par and A times the debt demand derivative divided
by the debt coupon derivative at a regular fair issue. -/
theorem leader_timing {b v J c G M E W : ℝ}
    (equity : v * E = -G) (wait : v * W = -M)
    (fit : E - W + b * J + c = 0) : v * (b * J + c) = G - M := by
  linear_combination v * fit - equity + wait

/-- Eliminate the coupon derivative from the fair leader inference FOC. -/
theorem fair_marginal {m d A I l CN DN DC : ℝ} (h : DC ≠ 0)
    (issue : DN + DC * CN = l * I)
    (foc : m - d * A - A * CN = (1 - l) * I) :
    m = d * A + (1 - l) * I + A * (l * I - DN) / DC := by
  rw [show l * I - DN = DC * CN by linarith]
  field_simp
  nlinarith [congrArg (fun z : ℝ => z * DC) foc]

/-- Fair H timing in normalized demand gives a quadratic. -/
theorem fair_quadratic (A U f Y h : ℝ) (hh : 0 < h) :
    Y - A * U * f = h * (f - U) * (1 - A * U) ↔
    A * U ^ 2 - (1 + A * (1 - 1 / h) * f) * U + (f - Y / h) = 0 := by
  field_simp
  constructor <;> intro he <;> linarith

/-- On the lower coupon branch the supporting plane has negative weight on log Q. -/
theorem fair_support {A U f Y h : ℝ} (hy : f < Y) (hu : U < f)
    (branch : A * U < 1) (fit : Y - A * U * f = h * (f - U) * (1 - A * U)) :
    f / (f - U) < h := by
  apply (div_lt_iff₀ (sub_pos.mpr hu)).mpr
  apply lt_of_mul_lt_mul_right _ (sub_pos.mpr branch).le
  linarith

/-- A negative quadratic value strictly above a root selects the rationalized
smaller root, proving the discriminant sign as well. -/
theorem fair_root {A U B Z t : ℝ} (ha : 0 < A) (hb : 0 < B) (ht : U < t)
    (root : A * U ^ 2 - B * U + Z = 0) (neg : A * t ^ 2 - B * t + Z < 0) :
    0 < B ^ 2 - 4 * A * Z ∧ U = 2 * Z / (B + Real.sqrt (B ^ 2 - 4 * A * Z)) := by
  have hs : A * (t + U) - B < 0 := by
    apply neg_of_mul_neg_left _ (sub_pos.mpr ht).le
    nlinarith
  have hp : 0 < B - 2 * A * U := by nlinarith
  have disc : B ^ 2 - 4 * A * Z = (B - 2 * A * U) ^ 2 := by
    linear_combination -4 * A * root
  rw [disc, Real.sqrt_sq hp.le]
  exact ⟨sq_pos_of_pos hp, (eq_div_iff (add_pos hb hp).ne').mpr (by nlinarith)⟩

/-- The limiting scale FOC contradicts the lower bound on contest elasticity. -/
theorem scale_limit {q g a r eta k : ℝ} (hq : q < g) (hr : r < 1)
    (lim : a = g - k) (lower : a ≤ eta)
    (foc : eta = q - k + (g - q) * r) : False := by
  nlinarith

/-- Two global coefficient optima ordered by the exponent in log coordinates. -/
theorem contact_order {u v x y p q : ℝ} (h : p < q)
    (hx : v - p * y ≤ u - p * x) (hy : u - q * x ≤ v - q * y) : y ≤ x := by
  by_contra! bad
  nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr bad)]

/-- The indifference equation determines the local mixing intensity. -/
theorem hazard (J F L r : ℝ) (gap : L < F) :
    J + r * (F - L) = 0 ↔ r = -J / (F - L) := by
  rw [eq_div_iff (sub_pos.mpr gap).ne']
  constructor <;> intro h <;> linarith

/-- Ratio inside the positive power comparing marginal log errors.
Here x = exp(p s), y = t^p. -/
theorem log_error (x y : ℝ) (hx : 1 < x) (hy : 0 < y) :
    (x + y) / (1 + y * x) < 1 ↔ 1 < y := by
  have h : 0 < x := by linarith
  rw [div_lt_iff₀ (by positivity : 0 < 1 + y * x)]
  constructor
  · intro hlt
    by_contra! he
    nlinarith [mul_nonneg (sub_nonneg.mpr hx.le) (sub_nonneg.mpr he)]
  · intro he
    nlinarith [mul_pos (sub_pos.mpr hx) (sub_pos.mpr he)]

/-- Identical realized value after role reversal isolates the follower premium. -/
theorem role_loss (L F V : ℝ) (hl : 0 < L) (hf : 0 < F) :
    1 - V / F = (1 - L / F) + L / F * (1 - V / L) := by
  field_simp
  ring

/-- Value of the quadratic at the cutoff used to select the smaller root. -/
theorem fair_cutoff (A f Y h : ℝ) (hh : 0 < h) (hy : f < Y) :
    A * ((1 - 1 / h) * f) ^ 2 -
      (1 + A * (1 - 1 / h) * f) * ((1 - 1 / h) * f) + (f - Y / h) < 0 := by
  have hneg := div_neg_of_neg_of_pos (sub_neg.mpr hy) hh
  linarith only [show A * ((1 - 1 / h) * f) ^ 2 -
    (1 + A * (1 - 1 / h) * f) * ((1 - 1 / h) * f) + (f - Y / h) =
    (f - Y) / h by ring, hneg]

/-- Under par pricing the target elasticity increases with the cost elasticity
and the ratio of equity to its log-demand derivative. -/
theorem par_target {q Q r R g : ℝ} (hq : q ≤ Q) (hg : Q < g)
    (hr : r < R) (hR : R < 1) :
    q + (g - q) * r < Q + (g - Q) * R := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hq) (sub_nonneg.mpr hR.le),
    mul_pos (sub_pos.mpr (hq.trans_lt hg)) (sub_pos.mpr hr)]

/-- Positive error distances have a strictly increasing revenue difference
G(t+s) - G(t-s) when the weight in G'(z) = (t-z)w(z) decreases. -/
theorem level_ranking {G w : ℝ → ℝ} {t s : ℝ} (hs : 0 < s) (ht : s < t)
    (hd : ∀ z, 0 < z → HasDerivAt G ((t - z) * w z) z)
    (hw : StrictAntiOn w (Set.Ioi 0)) : G (t - s) < G (t + s) := by
  let F (x : ℝ) := G (t + x) - G (t - x)
  have diff (x : ℝ) (hx : x ∈ Set.Icc 0 s) :
      HasDerivAt F (x * (w (t - x) - w (t + x))) x := by
    have hp := hx.1
    have hm := hx.2
    have h₁ := (hd (t + x) (by linarith)).comp x ((hasDerivAt_id' x).const_add t)
    have h₂ := (hd (t - x) (by linarith)).comp x ((hasDerivAt_id' x).const_sub t)
    rw [show x * (w (t - x) - w (t + x)) =
      (t - (t + x)) * w (t + x) * 1 - (t - (t - x)) * w (t - x) * (-1) by ring]
    exact h₁.sub h₂
  have mono : StrictMonoOn F (Set.Icc 0 s) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc 0 s)
      (fun x hx => (diff x hx).continuousAt.continuousWithinAt)
    intro x hx
    rw [interior_Icc] at hx
    have hp := hx.1
    have hm := hx.2
    rw [(diff x ⟨hp.le, hm.le⟩).deriv]
    exact mul_pos hp (sub_pos.mpr (hw (show 0 < t - x by linarith)
      (show 0 < t + x by linarith) (by linarith)))
  have result := mono (Set.left_mem_Icc.mpr hs.le) (Set.right_mem_Icc.mpr hs.le) hs
  simpa [F, sub_pos] using result

/-- Recover the leader's training share from the inference marginal condition.
M collects the cost terms, including the coupon response for a fair issue. -/
theorem leader_share {N K M a B : ℝ} (hn : 0 < N) (ha : a < 1) (hm : 0 < M)
    (foc : a * B * N ^ (a - 1) = M) :
    1 - N / K = 1 - (a * B / M) ^ (1 / (1 - a)) / K := by
  have h : a * B / M = N ^ (1 - a) := by
    rw [div_eq_iff hm.ne', ← foc, mul_comm (N ^ (1 - a)), mul_assoc,
      ← Real.rpow_add hn, show a - 1 + (1 - a) = 0 by ring, Real.rpow_zero, mul_one]
  rw [h, ← Real.rpow_mul hn.le, one_div, mul_inv_cancel₀ (sub_pos.mpr ha).ne',
    Real.rpow_one]

/-- The two scale inversions use the same cost identity with different R.
k is K to the power γ - 1. -/
theorem scale_inversion {d c R l U k : ℝ} (hc : 0 < c)
    (hd : 0 < 1 - l - R * U) (h : U * (d + R * c * k) = (1 - l) * c * k) :
    k = d * U / (c * (1 - l - R * U)) := by
  rw [eq_div_iff (mul_pos hc hd).ne']
  linarith

/-- Scale FOC at fixed normalized demand, before using the fair timing equation. -/
theorem fair_scale {f U q g h eta : ℝ} (hh : 0 < h) (hu : U < f)
    (foc : q * f - g * U = h * (q - eta) * (f - U)) :
    eta = q - g / h + (g - q) * f / (h * (f - U)) := by
  have hpos := sub_pos.mpr hu
  field_simp
  linarith

/-- A strict supporting-plane comparison gives uniqueness of an optimum
on any domain, with no convexity hypothesis on that domain. -/
theorem support_unique {α : Type*} {F P : α → ℝ} {x y : α}
    (support : ∀ z, F z ≤ P z) (contact : F x = P x)
    (strict : ∀ z, z ≠ x → P z < P x) (other : F x ≤ F y) : y = x := by
  by_contra h
  exact (strict y h).not_ge (contact ▸ other.trans (support y) : P x ≤ P y)

/-- Below all triggers the common denominator cancels from the loss ratio. -/
theorem loss_ratio (H L U B : ℝ) (hb : B ≠ 0) :
    ((H - L) / B) / ((H - U) / B) = (H - L) / (H - U) := by
  rw [div_div_div_cancel_right₀ hb]

end AILab.Reductions
