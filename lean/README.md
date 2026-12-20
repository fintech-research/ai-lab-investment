# Lean proof verification (`AILabProofs`)

Machine-checked formalization of closed-form steps in *Investing in Artificial General Intelligence* (issue #100, restated for the model of record in issue #186). Every theorem here is verified by the Lean 4 kernel against [Mathlib](https://github.com/leanprover-community/mathlib4); none relies on `sorry`, and each depends only on Lean's three standard axioms (`propext`, `Classical.choice`, `Quot.sound`).

What the package proves is algebra and single-variable calculus *conditional on* the objects the paper derives from the stopping problems: the HJB equations, the functional forms of the value functions, the exercise payoffs, and value matching and smooth pasting. A theorem stated as an identity under hypotheses proves that identity and nothing more. In particular, no theorem here proves that a candidate policy is optimal in a stopping problem, that an equilibrium exists or is unique, or any number quoted in the paper. Kernel-checked and `sorry`-free means there are no gaps in the formal proofs; it does not mean there are no economic hypotheses, and the hypotheses of each theorem are part of its statement.

## Audit against the current paper (issue #186)

Status key:

- **current**: states algebra the current paper uses, with the paper result named;
- **current, restated**: statement unchanged, but its docstring or the previous README attached it to a result that the model of record changed, and the attribution is corrected;
- **nested approximation**: true algebra about the nested pure-power game or approximation, which the paper keeps as a reported approximation (Internet Appendix B), not about the model of record;
- **no current use**: true, kept for the nested game or historical financing specifications, but no statement of the current paper uses it;
- **new**: added in issue #186.

No theorem was false; none was deleted. No theorem needed new hypotheses: where the previous statement was weaker than the paper's use (`K_foc` does not show that its right-hand side is positive), the missing step is a new theorem.

### Proposition 1, Lemma 1, and Proposition IA.1 (single firm)

| File | Theorem | Paper result | Status |
|:-----|:--------|:-------------|:-------|
| `EulerODE.lean` | `hasDerivAt_rpow_fst`, `hasDerivAt_rpow_snd` | `F' = βX^{β-1}`, `F'' = β(β-1)X^{β-2}` | current |
| | `euler_operator_rpow`, `rpow_solves_euler_iff` | `X^β` solves the homogeneous Euler equation iff `Q(β) = 0` (eq-hjb-L, eq-beta-H) | current |
| `CharacteristicRoots.lean` | `charPoly_betaPlus`, `charPoly_betaMinus` | the quadratic-formula roots solve `½σ²β(β-1)+μβ-ρ=0` | current |
| | `betaPlus_gt_one`, `betaMinus_neg` | `β_H > 1`, `β_L⁺ > 1`, `β_L⁻ < 0` | current |
| | `lt_betaPlus_of_charPoly_neg`, `betaH_lt_betaPlus_L` | `β_L⁺ > β_H` (remark on the pure-power form) | current |
| `Proposition1Phi.lean` | `hasDerivAt_alloc`, `alloc_foc_ratio`, `ratio_eq_closed_form`, `alloc_foc_closed_form` | Prop 1: the allocation first-order condition has the unique interior root `φ* = ρ/(1+ρ)` (eq-phi-star) | current |
| | `phiStar_lt_phiStar`, `weight_ratio`, `phiStar_increasing_lam`, `phiStar_increasing_muH` | Prop 1: `φ*` increasing in `λ` and `μ_H`, independent of `μ_L` | current |
| `Proposition1.lean` | `trigger_from_boundary_conditions` | Lemma 1(i), Step 1: value matching and smooth pasting give `X = β/(β-1)·Θ/(aK^α)` (eq-trigger-H) | current, restated (it is the post-switch trigger, not the pre-switch `X*`) |
| | `npv_at_trigger` | Lemma 1(i), Step 2: NPV at the trigger is `Θ/(β-1)` | current, restated |
| | `hasDerivAt_A_eff_K` | Lemma 1(i), Step 4: the revenue coefficient drops out of the capacity condition | current, restated (holds for `K_H*`, not for the pre-switch `K*`) |
| | `K_foc_reduced`, `K_foc` | Lemma 1(i): eq-foc-K is equivalent to the closed form for `K^{γ-1}` (eq-K-H) | current, restated (an equivalence only; positivity and optimality are below) |
| `Capacity.lean` | `capRoot_pos`, `KHstar_pos`, `KHstar_rpow`, `KHstar_foc` | Lemma 1(i): under (A2) the right-hand side of eq-K-H is positive, so `K_H* > 0` is well defined and solves eq-foc-K | new |
| | `foc_numerator_eq`, `foc_numerator_pos_iff`, `foc_numerator_neg_iff`, `hasDerivAt_logCapObj` | Lemma 1(i), Step 4: the log-derivative of the capacity objective is positive below `K_H*` and negative above | new |
| | `logCapObj_lt_KHstar`, `capObj_lt_capObj_KHstar` | Lemma 1(i), Step 4: `K_H*` is the unique global maximiser of the reduced objective `h(K) = (aK^α)^β/Θ(K)^{β-1}` on `(0, ∞)` | new |
| | `exerciseElasticity_formula`, `exerciseElasticity_strictAntiOn`, `exerciseElasticity_zero`, `exerciseElasticity_atTop`, `exerciseElasticity_eq_beta_iff` | Lemma 1(i), Step 4: elasticity at the static optimum given the envelope and scale FOC, strict decrease in capacity, endpoint limits and unique crossing at the entry scale. `charPoly_nonpos_below_root` checks the polynomial sign used above the trigger. The stochastic verification is outside Lean. | new |
| `PreSwitch.lean` | `particular_power_iff` | eq-particular-C: `ΓX^{β_H}` solves the forced L-regime equation iff `Γ = -λB_H/Q_L(β_H)` | new |
| | `charPoly_L_at_H_root`, `charPoly_L_at_H_root_neg`, `particular_coeff_pos` | `Q_L(β_H) = (μ_L-μ_H)β_H - λ < 0`, so `Γ > 0` (remark on the pure-power form) | new |
| | `particular_affine` | eq-option-L-upper: the affine particular solution `λp_H X/(r+λ-μ_L) - λq_H/(r+λ)` | new |
| | `premium_value_matching`, `hasDerivAt_premium_coeff`, `premium_foc_iff` | Prop IA.1, Step 7, eq-premium: value matching by construction; the first-order condition in the trigger is smooth pasting | new |
| | `hasDerivAt_payoff_K`, `scale_foc_iff` | Prop IA.1: the first-order condition in capacity is eq-scale-foc | new |

The accompanying Lemma 1(ii) uses `WaitingMargin.lean`. Theorems `waiting_cost`, `waiting_moment` and `waiting_revenue` establish the convex-cost normalization, Hölder bound for a finite discounted measure and equivalence of the revenue comparison to the margin condition. After substituting the baseline allocation, `waiting_polynomial` clears the fractional powers and gives the polynomial sign test.

### Proposition 2, Proposition 4(iii), Corollary 1, and first-passage / historical credit identities

| File | Theorem | Paper result | Status |
|:-----|:--------|:-------------|:-------|
| `Proposition2.lean` | `equity_value_matching`, `hasDerivAt_equity`, `default_smooth_pasting_iff` | eq-equity, eq-default-boundary: value matching holds by construction and smooth pasting `E'(X_D) = 0` is equivalent to `X_D = β/(β-1)·N/A` | new |
| | `revenue_at_boundary` | at `X_D` revenue covers `β_L⁻/(β_L⁻-1)` of the fixed claims | no current use (prose cut with recovery section, #242) |
| | `shutdown_boundary_pos`, `boundary_continuous_coupon` | the zero-coupon boundary is the positive shutdown boundary, and the boundary is continuous in the coupon | new |
| | `XD_increasing_leverage` | Prop 2(i): `X_D` strictly increasing in the linear fixed-claim numerator (e.g., an exogenous coupon `C_D ≥ 0` at a given `A_eff`) | current, restated (#242) |
| | `share_decreasing_rival`, `XD_decreasing_in_Aeff` | Prop 4(iii): `X_D` increasing in rival capacity | current |
| | `hasDerivAt_A_eff` | Prop 2(ii) and Corollary 1: `∂A_eff/∂λ = (b(r-μ_L)-a)/(r-μ_L+λ)²` | current |
| | `A_eff_deriv_pos` | eq-faith-condition makes the derivative positive | current |
| | `faith_threshold` | eq-phi-underbar: `(φ/(1-φ))^α > q ⟺ φ > φ̲` | current |
| | `phiUnder_strictMono_q`, `phiUnder_strictMono_alpha`, `phiUnder_strictMono_r`, `phiUnder_strictAnti_muH`, `phiUnder_strictMono_muL` | Prop 2(ii): `φ̲` increasing in `α`, `r`, and `μ_L`, decreasing in `μ_H` | new |
| | `oddsPow_strictMonoOn`, `phiUnder_mem`, `oddsPow_phiUnder` | `φ̲ ∈ (0,1)` and `(φ/(1-φ))^α` increasing, equal to `q` at `φ̲` | new |
| | `net_threshold_rearrange`, `net_threshold_gt_faith` | Prop 2(ii), eq-phi-tilde: net-condition rearrangement and strict ordering φ̃ > φ̲ when the denominator is positive. Apply `faith_threshold` at q̃ for the odds equivalence | current |
| | `faith_scalar_identity` | Prop 2(ii): clearing the positive denominator of the log derivative gives the scalar sign test at the optimal revenue ratio | current |
| | `pure_power_hazard_cutoff` | Prop 2(ii): power inequality for the revenue-channel cutoff at `φ*` | current |
| `CharacteristicRoots.lean` | `markup_mem_Ioo`, `betaMinus_strictAnti_rho`, `markup_strictAnti`, `markup_betaMinus_increasing_lam` | Prop 2(ii) markup channel: `β_L⁻/(β_L⁻-1) ∈ (0,1)` and increasing in `λ` | current |
| | `markup_semiElasticity`, `markup_semiElasticity_pos` | Prop 2(ii), eq-phi-tilde: given the paper’s expression for dM/dλ, division by M yields 1/[β(β−1)R] > 0 for β < 0 and R > 0 | current |
| `Credit.lean` | `killed_passage_exponent`, `passage_zero_rate`, `passage_zero_rate_cdf`, `passage_limit_exponent_nonpos` | Internet Appendix F (`eq-passage-switch`): completing the square, the zero-rate square root and CDF reduction, and sign of the infinite-horizon exponent. The hitting density, independent killing argument and CDF limits are outside Lean. | current |
| `Credit.lean` | `inference_share_iff_foc` | historical recovery identity: the inference business earns the firm's revenue per unit of capacity iff the allocation first-order condition holds (`φ = φ*`) | no current use (recovery rule no longer displayed, #242) |
| | `inference_boundary_eq_shutdown`, `inference_value_eq_frac` | historical recovery identity: at `φ*`, `X_I` equals the firm's shutdown boundary and `Λ = (1-φ*)U` | no current use (recovery rule no longer displayed, #242) |
| | `gross_inference_at_boundary_pos_iff` | historical recovery identity: at `φ*`, without the shutdown option the inference business has positive net value at `X_D` iff `C_D > (1-M)/M·δK` | no current use (recovery rule no longer displayed, #242) |
| `Corollary1.lean` | `hasDerivAt_A_eff_deriv`, `A_eff_second_deriv_neg`, `hasDerivAt_V_lam`, `hasDerivAt_V_lam_deriv` | eq-installed-lambda: `V' = XG/Δ²`, `V'' = -2XG/Δ³` | new |
| | `V_lam_strictMonoOn`, `V_lam_strictConcaveOn`, `V_lam_strictAntiOn`, `V_lam_strictConvexOn`, `V_lam_const` | Corollary 1(i): the sign of `G` fixes monotonicity and curvature on all of `λ ≥ 0` | new |
| | `faithGap_pos_iff`, `faithGap_neg_iff`, `corollary1_i` | Corollary 1(i): increasing and strictly concave on `λ ≥ 0` iff `φ > φ̲` | new |
| | `news_asymmetry`, `news_asymmetry_pos_iff` | Corollary 1(ii): the news identity `2h²XG/(Δ(Δ-h)(Δ+h))` and its sign | new |
| | `hasDerivAt_faithGap_phi`, `faithGap_deriv_pos`, `faithGap_strictMonoOn`, `semiElasticity_eq`, `semiElasticity_lt`, `ratio_strictMonoOn` | Corollary 1(iii): `∂G/∂φ > 0`, and the semi-elasticity of `A_eff` in `λ` increases in `φ` at a common belief | new |

### Proposition 3: allocation-only belief mismatch (issues #241, #244)

[`AllocationDilemma.lean`](AILabProofs/AllocationDilemma.lean) uses namespace `AILab.AllocationDilemma` and formalizes the $z$-coordinate results of Proposition 3 in Section 2.4 (`@eq-allocation-loss` and `@eq-allocation-G` in Internet Appendix A). In the single-firm going-concern problem write `p = 1/(1-α)`, `t = λ_true A_H` and `z = λ_invest A_H`. Both policies are valued at the truth. The gross revenue value is `C G α t z` with common `C = X K^α / (r-μ_L+λ_true) > 0`. The definition `loss α t z = 1 - G α t z / G α t t` holds demand and capacity fixed.

| Theorems | Kernel-checked scope |
|---|---|
| `G_pos`, `allocation`, `informed`, `efficiency` | Positivity, substitution of Proposition 1's `phiStar`, informed score `(1+t^p)^(1-α)`, and closed-form efficiency after cancellation of any common positive factor. |
| `net_loss`, `loss_lt_iff`, `loss_bounds` | A common cost gives the positive multiplier `C G(t)/(C G(t)-D)` when informed net value is positive. Gross loss reverses the ordering of revenues and lies strictly between zero and one for positive mistaken weights. |
| `hasDerivAt_score`, `hasDerivAt_G`, `weight_strictAntiOn`, `level_errors` | The derivative of the two-coefficient score and its specialization `G'(z) = (t-z)w(z)`. For `0 < α ≤ 1/2` the weight strictly decreases, so the pessimist loses more at every common level distance `0 < d = A_H h < t`. Uses `Reductions.level_ranking`. |
| `reciprocal`, `year_errors` | `G_t(1/z) = t G_{1/t}(z)`. For `0 < α ≤ 1/2` the optimist loses more at every common horizon distance `0 < d = ΔT/A_H < 1/t`. |
| `hasDerivAt_weight`, `level_reversal`, `year_reversal` | Exact weight derivative and sufficient conditions for the opposite strict rankings when `(p+1)(u+d)^p ≤ p-2`, with `u=t` for levels and `u=1/t` for years. No classification of intervals straddling the maximum of the weight is assumed or proved. |
| `factor_scores`, `score_swap`, `proportional_errors`, `log_errors` | Exchange the two score coefficients at reciprocal factors and compare the resulting derivatives. For every `0 < α < 1` and factor `x > 1` (including `x = exp s`, `s > 0`), the pessimist loses more iff `t > 1`, equally iff `t = 1`, and less iff `t < 1`. |

The conversion from arrival rates to these dimensionless weights is by substitution; equivalence with the $\phi$-form of `@eq-allocation-loss` is checked symbolically in `symbolic_duopoly.allocation_only_loss_identities`. The proofs take the going-concern payoff and the split of Proposition 1 as inputs. They do not optimize capacity, model a stopping decision, or verify the averaged decomposition of policy losses.

### Proposition 4 and Numerical Finding 1 (duopoly)

Lemma 2 in Internet Appendix A uses `StaticAllocation.lean`. Theorems `tullock_strictConcave`, `staticAllocation_strictConcave` and `staticAllocation_max_unique` with `staticAllocation_existsUnique` prove strict concavity on the nonnegative quantity domain with positive rival quantity, strict concavity of the weighted allocation on the closed unit interval, and existence and uniqueness of the maximizer for a continuous objective. The combined theorem `installedAllocation_strictConcave` includes zero rival quantities via Mathlib’s real-power theorem.

| File | Theorem | Paper result | Status |
|:-----|:--------|:-------------|:-------|
| `Duopoly.lean` | `contest_share_scale_invariant`, `share_role_invariant`, `hasDerivAt_tullock` | Prop 4(ii): at a common allocation the shares coincide across regimes and the contest derivative factors as `αu^{α-1}s(2-s)`, so a common allocation is a critical point iff it is `φ*` | current, restated (this derivative supplies the common-split first-order condition of Lemma 2; the equilibrium `φ_L < φ*` is Numerical Finding 1(ii)) |
| | `tullock_elasticity`, `followerFoc_iff`, `followerShare_strictMonoOn`, `costElasticity_strictMonoOn`, `followerFocD_strictAntiOn`, `followerFoc_unique` | Prop 4(i), eq-follower-foc: the follower's revenue elasticity is `α(2-s_F)`, the log-derivative of its option coefficient is strictly decreasing, so the condition has at most one root (also the nested game's follower condition, with the leverage-adjusted cost) | new |
| | `follow_sub_lead`, `follower_condition_of_leader`, `lead_value_ge_payoff` | Verification of Numerical Finding 1(i), eq-values-before-entry: `V_follow - V_lead = [F(X_L) - L*(X_L)](X/X_L)^β`; the follower's condition follows from the leader's when `F(X_L) ≥ L*(X_L)`; if `X_L` maximizes `h` then `V_lead ≥ L*` | new |
| | `A_eff_follower_separable` | Internet Appendix B, nested game: separable follower coefficient at a common allocation | nested approximation |
| | `preemption_exists` | Internet Appendix B, nested game: existence of its rent-equalization trigger by the intermediate value theorem, given the endpoint signs (the upper one computed) | nested approximation (does not apply to `X_L` or `X_P` of Numerical Finding 1) |
| | `unique_crossing` | generic: a strictly concave `G` with `G(a) < 0 < G(b)` has a unique zero | no current use (written for the nested game at `ℓ = 0` without the option to stop) |

`Basic.lean` holds the shared `ModelParams` structure and elementary positivity lemmas.

Results are stated for abstract reals with the relevant sign hypotheses, so each theorem holds for every parameter value satisfying them, not only the baseline calibration. The Lean names and the paper's equation labels are cross-referenced in each file's module docstring.

## What is not formalized

- The stochastic-calculus derivation of the HJB equations (eq-hjb-L and the equity and debt equations), and every optimal-stopping verification argument: that smooth pasting characterizes the optimal investment or default rule, and that a candidate value function is the value function. Value matching, smooth pasting and the functional forms of the value functions are inputs.
- Proposition 1: that `φ*` is the maximiser of `g` (the Inada limits and strict concavity of Step 5). The package proves that `φ*` is the unique interior critical point.
- Proposition IA.1 as a whole: ODE uniqueness (that a solution of the homogeneous equation vanishing at the origin is a multiple of `X^{β_L⁺}`), the value and slope matching at `X_H*` that pin `(A_1, G_1, G_2)`, existence or uniqueness of a solution of the two-region system, and the single maximum in capacity. The package proves the particular solutions and that the first-order conditions are smooth pasting and eq-scale-foc.
- The stochastic stopping-time comparison, tail limit, threshold optimality and rational root isolation in Lemma 1(ii).
- Proposition 2: the single-boundary reduction itself and the sign and size of its bias, that eq-equity solves the continuation ODE, the reduced stopping verification, the commitment-training substitution remark, the large-hazard asymptotics, the baseline root isolation, the derivative dM/dλ itself, the limit as m → 0, and the calibrated magnitudes of `m` and `φ̃`. The comparative statics of `φ̲` and the smooth-pasting algebra of the boundary are formalized.
- Financing sensitivity and first-passage probabilities: the fair-coupon solver, all first-passage hitting probabilities, and the hitting-density / independent-killing derivation behind `eq-passage-switch`.
- Proposition 4(i): existence of a root of eq-follower-foc (the signs of the log-derivative at the two ends of `(0, ∞)`), and the global optimization with the option to stop. The conditional algebra for the latter (including fair debt in Internet Appendix F) is listed under additional reductions.
- Lemma 2: the endpoint marginal limits and numerical static best responses. The equilibrium leader's allocation in Numerical Finding 1(ii) is numerical.
- Numerical Finding 1: `X_L`, `X_P`, the no-deviation conditions, the mutual-waiting value `W`, existence and uniqueness of equilibrium, and every number. The lemmas on eq-values-before-entry take the values and the maximization as given.
- Corollary 1 with the option to stop: unlevered value with the shutdown option, equity with a coupon, and the duopoly leader, all numerical in the paper.
- The full finite-error policy comparisons with endogenous timing and scale in Numerical Finding 2 (Dario’s dilemma), the coupled-ODE and piecewise-stopping computations of Internet Appendix B, the calibration, and every robustness exercise.

## Building

Requires [`elan`](https://github.com/leanprover/elan) (Lean toolchain manager); the toolchain version is pinned in `lean-toolchain`.

```bash
cd lean
lake exe cache get   # download prebuilt Mathlib oleans (first time only)
lake build           # kernel-checks every proof
```

To confirm soundness (no `sorry`, only standard axioms):

```bash
printf 'import AILabProofs\n#print axioms AILab.capObj_lt_capObj_KHstar\n' | lake env lean --stdin
# 'AILab.capObj_lt_capObj_KHstar' depends on axioms: [propext, Classical.choice, Quot.sound]
```

### Additional reductions in Internet Appendices A and F

`Reductions.lean` (namespace `AILab.Reductions`) uses local scalar notation.
The following map gives the precise scope of the additional checks.

| Theorems | Checked step and inputs |
|---|---|
| `residual_crossing`, `integrated_unique`, `green_cancel` | Proposition IA.1 and Lemma 1(ii). Sign persistence given increasing R and P/F, uniqueness given positivity then strict decrease of the integrated residual, and upper-moment cancellation given the Green value and derivative. |
| `scale_inversion`, `par_target`, `fair_scale`, `fair_quadratic`, `fair_support`, `fair_cutoff`, `fair_root` | Proposition 4(i) (with exit) and Internet Appendix F (fair-debt follower). Scale inversion, fair scale condition, monotone target comparison at par, fair timing FOC equivalence, negative support weight, sign at the cutoff, and discriminant and smaller-root formula. |
| `support_unique`, `scale_limit`, `contact_order` | Uniqueness under a strict upper support, contradiction at the limiting elasticity given the scale condition and bounds, and ordering of contact demands given the two maximizing inequalities in log coordinates (Internet Appendix F). |
| `deviation_bound`, `leader_timing`, `leader_share`, `fair_marginal`, `hazard` | Numerical Finding 1 (Internet Appendix A). Bound after optional sampling, timing identity given integrated equations and smooth fit, inversion of the inference condition for the training share, elimination of the fair coupon derivative, local intensity given indifference. |
| `level_ranking`, `log_error`, `loss_ratio`, `role_loss` | Analytical comparisons for Dario's dilemma (Internet Appendix A). Equal-level ranking from a specified derivative and decreasing weight, comparison of the base of the log-error ratio with one, cancellation of the common loss denominator, and role-switch loss identity for a common realized value. |

The paper derives the inputs, including the beta integrals, other derivative formulas,
shape bounds and stochastic inequalities. The supporting-plane and stopping
arguments, the leader policy, and the Taylor expansion and numerical loss
rankings remain outside Lean. No result here certifies a numerical search.
