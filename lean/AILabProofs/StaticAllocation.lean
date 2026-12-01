import AILabProofs.Duopoly

set_option linter.style.header false

/-! # Static allocation in the installed Tullock contest (Lemma 2) -/
namespace AILab

/-- With a positive rival, the marginal revenue is the product of a
nonincreasing power and a strictly decreasing function of the denominator. -/
theorem tullock_strictConcave {α c : ℝ} (ha : 0 < α) (hh : 2 * α ≤ 1) (hc : 0 < c) :
    StrictConcaveOn ℝ (Set.Ici 0) (fun x : ℝ => x ^ (2 * α) / (x ^ α + c)) := by
  apply StrictAntiOn.strictConcaveOn_of_deriv (convex_Ici _)
  · apply ContinuousOn.div
    · exact (Real.continuous_rpow_const (by positivity)).continuousOn
    · exact ((Real.continuous_rpow_const ha.le).add continuous_const).continuousOn
    · intro x hx
      exact ne_of_gt (add_pos_of_nonneg_of_pos (Real.rpow_nonneg hx α) hc)
  rw [interior_Ici]
  have slope (u : ℝ) (hu : 0 < u) :
      deriv (fun x : ℝ => x ^ (2 * α) / (x ^ α + c)) u =
        α * u ^ (2 * α - 1) * (1 / (u ^ α + c) + c / (u ^ α + c)^2) := by
    rw [(hasDerivAt_tullock hu hc).deriv,
      show u ^ (2 * α - 1) = u ^ (α - 1) * u ^ α by
        rw [← Real.rpow_add hu]; congr 1; ring]
    field_simp
    ring
  intro x hx y hy hxy
  change 0 < x at hx
  change 0 < y at hy
  rw [slope x hx, slope y hy]
  have hd := add_lt_add_left (Real.rpow_lt_rpow hx.le hxy ha) c
  have hx' : 0 < x ^ α + c := by positivity
  apply mul_lt_mul_of_le_of_lt_of_nonneg_of_pos
  · exact mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_nonpos hx hxy.le (by linarith)) ha.le
  · exact add_lt_add (one_div_lt_one_div_of_lt hx' hd)
      (div_lt_div_of_pos_left hc (by positivity) (pow_lt_pow_left₀ hd hx'.le (by decide)))
  · positivity
  · positivity

/-- Strict concavity survives the two capacity allocations, including the endpoints. -/
theorem staticAllocation_strictConcave {f g : ℝ → ℝ} (hf : StrictConcaveOn ℝ (Set.Ici 0) f)
    (hg : StrictConcaveOn ℝ (Set.Ici 0) g) {K L H : ℝ} (hk : 0 < K) (hl : 0 < L)
    (hh : 0 < H) : StrictConcaveOn ℝ (Set.Icc 0 1)
      (fun p : ℝ => L * f (K * (1-p)) + H * g (K*p)) := by
  refine ⟨convex_Icc _ _, ?_⟩
  intro x hx y hy hxy a b ha hb hab
  have h₁ := hf.2 (show K*(1-x) ∈ Set.Ici 0 from mul_nonneg hk.le (sub_nonneg.mpr hx.2))
    (show K*(1-y) ∈ Set.Ici 0 from mul_nonneg hk.le (sub_nonneg.mpr hy.2))
    (by intro h; apply hxy; nlinarith [mul_left_cancel₀ hk.ne' h]) ha hb hab
  have h₂ := hg.2 (show K*x ∈ Set.Ici 0 from mul_nonneg hk.le hx.1)
    (show K*y ∈ Set.Ici 0 from mul_nonneg hk.le hy.1)
    (fun h => hxy (mul_left_cancel₀ hk.ne' h)) ha hb hab
  simp only [smul_eq_mul] at *
  rw [show a*(K*(1-x))+b*(K*(1-y)) = K*(1-(a*x+b*y)) by linear_combination K * hab] at h₁
  rw [show a*(K*x)+b*(K*y) = K*(a*x+b*y) by ring] at h₂
  nlinarith [mul_pos hl (sub_pos.mpr h₁), mul_pos hh (sub_pos.mpr h₂)]

/-- Two global maximizers of a strictly concave static allocation coincide. -/
theorem staticAllocation_max_unique {f : ℝ → ℝ} (hf : StrictConcaveOn ℝ (Set.Icc 0 1) f)
    {x y : ℝ} (hx : x ∈ Set.Icc 0 1) (hy : y ∈ Set.Icc 0 1)
    (hm : ∀ z ∈ Set.Icc 0 1, f z ≤ f x) (hn : ∀ z ∈ Set.Icc 0 1, f z ≤ f y) : x = y := by
  by_contra h
  have hs := hf.2 hx hy h (show (0 : ℝ) < 1/2 by norm_num)
    (show (0 : ℝ) < 1/2 by norm_num) (by norm_num)
  simp only [smul_eq_mul] at hs
  linarith [hn x hx, hm _ (show (1/2 : ℝ)*x+1/2*y ∈ Set.Icc 0 1 from
    ⟨by linarith [hx.1, hy.1], by linarith [hx.2, hy.2]⟩)]

/-- Existence on the compact interval together with strict concavity gives uniqueness. -/
theorem staticAllocation_existsUnique {f : ℝ → ℝ} (hf : StrictConcaveOn ℝ (Set.Icc 0 1) f)
    (hc : ContinuousOn f (Set.Icc 0 1)) :
    ∃! x, x ∈ Set.Icc (0 : ℝ) 1 ∧ ∀ z ∈ Set.Icc 0 1, f z ≤ f x := by
  obtain ⟨x, hx, hmax⟩ := isCompact_Icc.exists_isMaxOn (Set.nonempty_Icc.mpr zero_le_one) hc
  have hm := isMaxOn_iff.mp hmax
  exact ⟨x, ⟨hx, hm⟩, fun _ hy => staticAllocation_max_unique hf hy.1 hx hy.2 hm⟩

/-- One-use contest revenue including a rival with zero capacity in that use. -/
noncomputable def installedUseRevenue (α v u : ℝ) : ℝ :=
  if v = 0 then u ^ α else u ^ (2 * α) / (u ^ α + v ^ α)

/-- The installed coefficient itself is strictly concave for every nonnegative
pair of rival quantities, including a rival specialized in a single use. -/
theorem installedAllocation_strictConcave {α K L H v w : ℝ} (ha : 0 < α) (hh : 2 * α ≤ 1)
    (hk : 0 < K) (hl : 0 < L) (hH : 0 < H) (hv : 0 ≤ v) (hw : 0 ≤ w) :
    StrictConcaveOn ℝ (Set.Icc 0 1) (fun p : ℝ =>
      L * installedUseRevenue α v (K*(1-p)) + H * installedUseRevenue α w (K*p)) := by
  have useConcave (q : ℝ) (hq : 0 ≤ q) :
      StrictConcaveOn ℝ (Set.Ici 0) (installedUseRevenue α q) := by
    change StrictConcaveOn ℝ (Set.Ici 0) (fun u => installedUseRevenue α q u)
    by_cases h : q = 0
    · simpa [installedUseRevenue, h] using Real.strictConcaveOn_rpow ha (by linarith : α < 1)
    · simpa [installedUseRevenue, h] using
        tullock_strictConcave ha hh (Real.rpow_pos_of_pos (lt_of_le_of_ne hq (Ne.symm h)) α)
  exact staticAllocation_strictConcave (useConcave v hv) (useConcave w hw) hk hl hH

end AILab
