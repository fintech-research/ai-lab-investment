# Model Simplification Proposals: *Investing in Artificial General Intelligence*

**Date:** 2026-12-14
**Scope:** Structural and modular options to simplify the theoretical model in `paper/_model.qmd`, `paper/_calibration.qmd`, and `paper/_valuation.qmd` while preserving the paper's core economic takeaways.
**Context:** Following the November 2026 model-of-record revision (`#171`–`#200`), the manuscript stands at 42 pages (blind, 1.5 spacing) with a 120-page Internet Appendix, four cached numerical grids, and ~800 tests. All numerical checks below were verified directly against the paper's baseline parameters ($r=0.12$, $\mu_L=0.01$, $\mu_H=0.06$, $\sigma=0.25$, $\lambda=0.10$, $\alpha=0.40$, $\gamma=1.50$, $c=1$, $\delta=0.03$).

---

## Executive Summary

The paper has **four memorable economic takeaways**: (1) the closed-form training–inference split $\phi^*(\lambda)$, (2) *faith-based survival* (optimism lowers the shutdown/default boundary when training is high enough, and installed value is concave in $\lambda$), (3) *Dario's dilemma* (pessimism is far costlier in expected value via under-training, while extreme optimism multiplies near-term survival risk), and (4) *competition pulls investment forward of AGI* even when a single firm would wait.

The model feels overly complicated because it currently stacks **four heavy continuous-time frameworks simultaneously**—joint timing-and-scale real options with linear operating costs plus convex capex, exact piecewise Poisson regime switching, a numerical Tullock duopoly entry game, and full Leland debt pricing with double-capped liquidation recovery—and because fixing the earlier pure-power approximation introduced epicycles (two single-firm benchmarks, two debt conventions, two default-boundary reductions, and a ghost approximation retained for comparison).

Below are **six distinct simplification pathways**, ordered from surgical pruning (minimal rewrite) to structural redesign (maximum analytical elegance):

1. **Pathway 1 — Surgical Pruning:** Drop Leland debt/recovery (use unlevered shutdown at $\ell=0$), retire the pure-power ghost benchmark, and replace the four assigned archetypes with a clean sensitivity map. *Cuts ~30–40% of notation and appendix weight with minimal re-coding, but keeps the piecewise HJB and numerical duopoly.*
2. **Pathway 2 — Fix Two Technology Primitives:** Keep full continuous-time real options and scale $K$, but replace linear operating cost $\delta K$ in total cost with a fixed overhead $f_0$ (curing the narrow `(A2)` window) and add a modest post-switch build-lag penalty $\kappa < 1$ (curing the dual single-firm benchmark).
3. **Pathway 3 — "Window Closes at AGI" ($F_H = 0$) + Fixed Overhead $f_0$:** Treat AGI as a takeoff/lock-in event (uninvested labs miss the post-AGI market). Every single-firm object ($\phi^*, K^*, X^*$) becomes **100% exact closed form**, admissibility hits **100%**, $X^*$ is monotonically decreasing in $\lambda$, and the duopoly collapses to a tractable Fudenberg–Tirole pre-AGI preemption game—with one important trade-off on extreme-optimist losses.
4. **Pathway 4 — Fixed Cluster Size ($K = 1$):** Drop endogenous scale $K$ and keep continuous-time timing and $\phi$. Eliminates `(A2)` and the dual single-firm benchmark completely, with a finite pre-switch trigger for every $\lambda > 0$—but **breaks** optimist tail risk unless paired with a late-entry penalty $\kappa < 1$.
5. **Pathway 5 — Two-Stage Entry ("Invest Now vs. Wait for AGI") + Continuous-Time Post-Entry Survival *(Highest Elegance-to-Takeaway Ratio)*:** Drop continuous-time *pre-entry* optimal stopping ($X^*$) while keeping continuous-time GBM and endogenous shutdown ($X_D$) *after* entry, with linear total cost $\theta K = (c + \delta/r)K$. **Every single one of the four headline takeaways survives**—$\phi^*$, $K^*$, faith-based survival, and scale-invariant Dario's dilemma become **100% closed form**, admissibility jumps to **100%**, and a two-stage duopoly cleanly reproduces "single firm waits, competition pulls entry forward" without piecewise HJBs, Green's functions, or 107-year follower delays.
6. **Pathway 6 — Scope Split (Single-Firm Core + Demoted or Separate Duopoly):** Focus the manuscript on Allocation + Faith-Based Survival + Dario's Dilemma (paired with Pathway 2 or 5), turning the duopoly into a short 3-page two-stage extension or a standalone companion paper.

---

## 1. Diagnosis: Core Takeaways vs. Epicyclic Complexity

### 1.1 The Four Takeaways Worth Protecting

Strip away all technical scaffolding, and a reader at *Management Science*, *Review of Finance*, or *JFQA* walks away with four core ideas:

1. **The training–inference allocation margin ($\phi^*$):** Compute is a single scarce asset split between current cash flow (inference, regime $L$) and future capability (training, regime $H$). The optimal split $\phi^* = \rho/(1+\rho)$ with $\rho = (\lambda/(r-\mu_H))^{1/(1-\alpha)}$ is closed-form, scale-independent, and strictly increasing in the perceived AGI arrival rate $\lambda$.
2. **Faith-based survival and asymmetric news sensitivity:** Ongoing fixed costs create an endogenous shutdown/default boundary $X_D$ even without debt. Optimism about $\lambda$ lowers $X_D$ whenever training exceeds an exact threshold ($\phi > \tilde{\phi}$), while installed firm value is strictly increasing and concave in $\lambda$ for $\phi > \underline{\phi}$ (bad timeline news hurts more than equal good news helps).
3. **Dario's dilemma (expected value vs. survival risk):** Investing on a mistaken belief about $\lambda$ creates an asymmetric trade-off. Pessimism is far costlier in expected value (primarily because under-allocating to training forfeits post-AGI upside), whereas extreme optimism sharply multiplies near-term shutdown/distress risk (heavy training starves current cash flow while fixed operating costs continue).
4. **Strategic entry ahead of AGI:** Even when waiting for AGI is attractive on a standalone basis, competitive pressure in the post-AGI market pulls investment forward into the pre-AGI regime, and the early entrant bears the resulting distress exposure.

### 1.2 Where the Complexity Actually Lives (Audit)

Most of the paper's 42 + 120 pages and ~800 KB of cached numerical grids come from **six specific complexity layers**, several of which deliver surprisingly little payoff relative to their cost:

| Complexity Layer | Current Footprint | Core Pain Points | Marginal Payoff for Takeaways |
|:---|:---|:---|:---|
| **1. Piecewise L-regime HJB & dual single-firm benchmarks** | `_model.qmd` §2.3, `piecewise_option.py` (73 KB), IA-A & IA-B | Unrestricted single firm waits at baseline (waiting margin $1.08$), forcing *two* single-firm benchmarks (precommitted vs. scale chosen at switch) plus the retired pure-power rule as a third ghost model; non-monotone triggers/capacities. | **Low.** Pure artifact of fixing the pure-power error while keeping zero penalty for waiting until AGI ($\kappa = 1$). |
| **2. Linear opex $\delta K$ + convex capex $cK^\gamma$ in continuous-time scale choice** | `_model.qmd` §2.2–2.3, `robustness.py`, IA-D & IA-E | Produces the razor-thin `(A2)` window ($1 < \frac{\alpha\beta_H}{\beta_H-1} < \gamma$): excludes **53%** of the $\pm 25\%$ Sobol box, causes $K^*$ to span 24 orders of magnitude, gives $+24$ elasticities, and disqualifies 3 of 4 firm archetypes' WACCs. | **Low.** Only serves to pin down an interior $K_H^*$ without introducing a fixed setup/overhead cost $f_0$. |
| **3. Exact numerical Tullock duopoly entry game** | `_model.qmd` §2.4 & §2.6, `preemption_exact.py` + `preemption_levered.py` + `duopoly.py` (272 KB), 4 JSON caches | ~1 hr compute on 8 workers; 800-word Proposition 3 with 3 numerical parts; unproved uniqueness, unsolved symmetric mixed equilibrium; fragile dependence on post-switch race selection $W$ (review comment C4); unintuitive $39\times$ follower scale and 107-year delay. | **Medium.** Delivers Takeaway 4, but via the paper's heaviest and most referee-vulnerable machinery. |
| **4. Full Leland debt, par vs. fair coupon, double-capped `net_with_shutdown` recovery, coupled vs. single boundary** | `_model.qmd` §2.5, `_valuation.qmd` §4.3, `preemption_levered.py`, IA-B & IA-H | Two debt conventions everywhere (par subsidy distorts scale by 70%, vanishing to $<1\%$ under fair pricing); two boundary solvers (3% gap between Prop 2 and exact numerics); intricate recovery formula with its own boundary $X_I$. | **Very Low.** $\delta K/r$ is already 12–23$\times$ the coupon claim; recovery is $\le 5\%$; fair debt moves $X_L, K_L$ by $<1\%$ and dilemma losses by $\le 0.1$ pp; AI labs are mostly equity-financed anyway. |
| **5. Multi-variant Dario's dilemma grid** | `_valuation.qmd` §4.2, `belief_mismatch.py`, `duopoly_dilemma.json` (172 KB) | Must track 3 error metrics $\times$ 3 reference demands $X_0$ $\times$ 4 model variants $\times$ 2 debt conventions $\times$ 2 tail-risk definitions; percentages depend on arbitrary $X_0 = X^*/2$. | **High core insight, bloated presentation.** 60–75% of the loss comes from $\phi$ alone, whose ranking can be proved analytically (`strategic_reductions.md` §3.1). |
| **6. Stylized 4-archetype calibration with assigned $\hat{\phi}$** | `_calibration.qmd`, `archetypes.py`, IA-C | Judgmentally assigned $\hat{\phi}$, 3/4 WACCs violate `(A2)`, Anthropic's implied $\lambda$ contradicts Amodei's stated timeline by 3–7$\times$; forces 6 defensive disclaimers across the paper. | **Low.** Nice motivating illustration, but currently creates more referee friction than credibility. |

---

## 2. Six Distinct Ways to Simplify the Model

### Pathway 1: Surgical Pruning (Keep the Model Core, Cut Redundant Machinery)

**Core idea:** Keep the exact piecewise single-firm and duopoly equations as they stand, but remove the three layers that add massive notation and referee friction while contributing almost nothing to the four takeaways.

**What changes:**
1. **Replace Leland debt & liquidation recovery with unlevered shutdown ($\ell = 0$) in the main model.**
   - Proposition 2's shutdown boundary $X_D = \frac{\beta_L^-}{\beta_L^- - 1} \frac{\delta K/r}{A_{\text{eff}}}$ already exists without debt, with the exact same closed-form thresholds $\underline{\phi}$ and $\tilde{\phi}$.
   - Why this loses almost nothing: at the model's policies, the operating-cost claim $\delta K/r$ is 12–23$\times$ the par coupon claim; liquidation recovery is $\le 5\%$; fairly priced debt moves $X_L, K_L$ by $<1\%$ and Dario's dilemma losses by $\le 0.1$ percentage points; and frontier AI labs are primarily equity/VC-funded rather than public-debt issuers.
   - *Optional light touch:* Keep a single 1-paragraph remark (or 2-page appendix note) observing that adding a fixed coupon $C_D$ simply shifts the numerator from $\delta K$ to $\delta K + C_D$ (lifting $X_D$ linearly), without solving par-vs.-fair coupons, spreads, or `net_with_shutdown` recovery inside the entry game.
2. **Retire the "pure-power approximation" ghost model from the main text.** Drop eq. `(eq-trigger-phi)`, the dotted curve in `fig-investment-dilemma`, and the nested pure-power game from main-text discussions; the reader does not need to learn a flawed approximation the paper does not use.
3. **Streamline Section 3 (Calibration).** Drop the four named archetypes' assigned $\hat{\phi}$ and WACC table (or condense them into a 1-paragraph illustration of the $\phi^* \leftrightarrow \lambda$ map).

**Impact:**
- **Eliminates:** Par-debt subsidy artifacts (Remark 4), fair-coupon inner loops, double-capped recovery `eq-recovery` and $X_I$, credit-spread tables (`tbl-credit-spread`, `tbl-credit-pd`, `fig-credit-risk`), ~30–40% of notation, and ~35 pages of appendix.
- **Preserves:** 100% of Takeaways 1–4 and all existing unlevered numbers.
- **Does *not* fix:** The narrow `(A2)` window (47% admissibility), the dual single-firm benchmarks, the non-monotone triggers, or the fragile numerical duopoly ($X_L < X_P$, post-switch selection $W$, 39$\times$ follower).
- **Effort:** Low (mostly deletion and prose tightening; almost no new math or code).

---

### Pathway 2: Fix the Two Root Technology Primitives (Keep Full Continuous-Time Real Options)

**Core idea:** Stay squarely inside the continuous-time Dixit–Pindyck real-options framework with endogenous $(X, K, \phi)$, but cure the **two specific technology choices** that caused the November 2026 model explosion.

**What changes (two surgical primitive tweaks):**
1. **Replace linear operating cost $\delta K$ in the cost function with a fixed operating overhead $f_0 > 0$** (so total capitalized cost is $\Theta(K) = f_0/r + c K^\gamma$, representing fixed frontier-lab overhead—research team, core infrastructure lease—plus convex compute capex).
   - *Why `(A2)` was so fragile:* With $\Theta(K) = \delta K/r + c K^\gamma$, cost elasticity lies in $(1, \gamma)$, so interior capacity requires $1 < \frac{\alpha\beta_H}{\beta_H - 1} < \gamma$. At baseline $\frac{\alpha\beta_H}{\beta_H - 1} = 1.124$, sitting dangerously close to the lower bound $1$. That lower bound is what kills $r > 0.135$, $\alpha < 0.356$, and 3 of 4 lab archetypes' WACCs.
   - *Verified effect of $\Theta(K) = f_0/r + c K^\gamma$:* Cost elasticity now spans $(0, \gamma)$, so the lower bound $1$ disappears entirely. The condition reduces to $\frac{\alpha\beta_H}{\beta_H - 1} < \gamma$.
     - Closed-form $K_H^*$ becomes even cleaner:
       $$K_H^* = \left[\frac{\alpha \beta_H (f_0/r)}{c\,[\gamma(\beta_H - 1) - \alpha \beta_H]}\right]^{1/\gamma}.$$
     - Admissibility in the $\pm 25\%$ parameter box jumps from **45.9% to 77.6%**.
     - **All four lab archetypes' actual WACCs pass** ($r = 0.10, 0.14, 0.15, 0.18$ give $\frac{\alpha\beta_H}{\beta_H-1} = 1.43, 0.97, 0.91, 0.81$, all strictly below $\gamma = 1.50$).
     - Faith-based survival (Proposition 2, $\underline{\phi}, \tilde{\phi}$) is **100% unchanged**, with $X_D = \frac{\beta_L^-}{\beta_L^- - 1}\frac{f_0/r}{A_{\text{eff}}(\phi, K)}$.
2. **Add a single time-to-build / pre-positioning wedge $\kappa \in (0, 1)$** so that compute installed *after* the switch yields $\kappa A_H$ (for example, $\kappa = e^{-r\Delta}$ for a $\Delta$-year build lag, or late-training effectiveness $\kappa < 1$ as already prototyped in `capability_stock.py`).
   - *Verified effect:* In Lemma 1, the waiting margin becomes $\frac{\lambda}{|Q_L(\theta)|}(\kappa A_H / g(\phi^*))^\theta$. Because the baseline waiting margin at $\kappa = 1$ is only $1.08$ (with $\theta = 1.364$), **any $\kappa < 0.945$ (just a 6% build-lag penalty, roughly 6 months at $r=0.12$) pushes the waiting margin strictly below 1**.
   - Result: **The unrestricted single firm ALWAYS invests before the switch at baseline!** This eliminates the awkward split between "precommitted post-switch scale" and "scale chosen at the switch" in one stroke, lets Dario's dilemma be evaluated on the true unrestricted optimum, and directly answers the dynamic-reallocation critique (C2).

**Impact:**
- **Preserves:** True continuous-time real-options identity, endogenous $(X, K, \phi)$, Takeaways 1–3 cleanly (and Takeaway 4 if duopoly is retained—though note that once the single firm invests pre-switch, competition shifts from "creating pre-switch entry" back to "accelerating pre-switch entry").
- **Trade-off:** The single-firm pre-switch HJB is still piecewise (1D scalar root via incomplete beta functions, `analytical_reductions.md` §2), and if the full continuous-time duopoly is kept, it remains numerical.
- **Effort:** Medium (re-solving `piecewise_option.py` and duopoly cache under $f_0$ and $\kappa$, cleanly simplified if combined with Pathway 1's unlevered shutdown).

---

### Pathway 3: "The Window Closes at AGI" ($F_H = 0$) + Fixed Overhead $f_0$ — 100% Closed-Form Real Options

**Core idea:** Take the pre-positioning primitive to its clean economic limit: **AGI is a takeoff / lock-in event.** A firm must build a frontier lab *before* AGI arrives to compete in the post-AGI economy; an uninvested firm when the switch arrives misses the window ($F_H(X) = 0$, the classic Dixit–Pindyck obsolescence/arrival hazard). Pair this with fixed overhead $\Theta(K) = f_0/r + c K^\gamma$.

**The mathematical payoff (verified numerically at baseline):**
1. **Exact pure-power HJB—zero approximation!** Equation `(eq-hjb-L)` becomes homogeneous:
   $$\tfrac{1}{2}\sigma^2 X^2 F_L'' + \mu_L X F_L' - (r + \lambda) F_L = 0 \implies F_L(X) = B_L X^{\beta_L^+} \quad \text{(exact)}.$$
   No piecewise ODE, no upper branch, no pure-power approximation, no dual single-firm benchmarks, no quadrature.
2. **All three single-firm policies are 100% closed form:**
   $$\phi^* = \frac{\rho}{1+\rho}, \qquad K^* = \left[\frac{\alpha \beta_L^+ (f_0/r)}{c\,[\gamma(\beta_L^+ - 1) - \alpha \beta_L^+]}\right]^{1/\gamma}, \qquad X^* = \frac{\beta_L^+}{\beta_L^+ - 1} \frac{f_0/r + c(K^*)^\gamma}{g(\phi^*) (K^*)^\alpha}.$$
3. **100.0% admissibility across the entire $\pm 25\%$ parameter box** (at baseline $\frac{\alpha\beta_L^+}{\beta_L^+ - 1} = 0.599 \ll \gamma = 1.50$; all four lab archetypes' WACCs pass with massive slack).
4. **Clean, unambiguous comparative statics in $\lambda$:** At baseline ($f_0 = 0.03$), as $\lambda$ rises from $0.02 \to 0.05 \to 0.10 \to 0.18 \to 0.30 \to 0.50$, the trigger $X^*$ falls **monotonically** ($0.138 \to 0.124 \to 0.102 \to 0.083 \to 0.069 \to 0.059$): **optimists unambiguously invest earlier**!
5. **Tractable, closed-form/1D duopoly preemption:** Because an uninvested follower also faces $F_H = 0$, the follower's pre-switch waiting value satisfies the same homogeneous ODE ($F(X) = B_F X^{\beta_L^+}$ exact!). The entire continuous-time entry game collapses from hours of Green's-function numerical grids to a **classic Fudenberg–Tirole / Huisman–Kort pre-AGI preemption game**—eliminating the fragile post-switch race selection $W$ (C4), the $X_L < X_P$ war-of-attrition complication, and the 39$\times$/107-year follower artifact.

**Critical trade-off (verified numerically):**
- Check Dario's dilemma at $\lambda_{\text{true}} = 0.10$, $X_0 = X^*/2$ (without shutdown option in entry NPV):
  - Equal levels ($\lambda_{\text{invest}} = 0.02$ vs. $0.18$): pessimist loses **45.8%** vs. optimist **26.5%** (pessimism still costlier!).
  - Equal proportion $\times 5$ ($\lambda_{\text{invest}} = 0.02$ vs. $0.50$): because the far optimist enters very early ($X^* = 0.059$ vs. $0.102$), it enters at *negative true NPV*, so extreme optimism becomes **even costlier than pessimism** while also driving 5-year shutdown risk up more than $10\times$ (**37.5%** vs. **3.5%** for the informed firm).
- **Assessment:** If you view Dario's dilemma primarily as *"pessimism hurts more for moderate/equal-level errors, while extreme optimism risks premature entry and catastrophic bankruptcy"* (which actually matches Dario Amodei's quote even more literally!), Pathway 3 is extraordinarily clean. If you strictly want pessimism to beat extreme optimism even at $5\times$ in logs, Pathway 3 alters that specific comparison.
- **Effort:** Medium (clean rewrite of `base_model.py` and `duopoly.py`, deleting `piecewise_option.py`, `preemption_exact.py`, and `preemption_levered.py` entirely!).

---

### Pathway 4: Fixed Cluster Size ($K = 1$) — Timing and Allocation Only

**Core idea:** Treat compute investment as a single indivisible cluster of fixed size ($K = 1$, lump cost $I$, operating flow $\delta$), keeping continuous-time timing $X^*$, post-switch entry, and the allocation $\phi \in [0, 1]$.

**What becomes effortless (verified analytically and numerically):**
1. **`(A2)` disappears completely:** Only `(A1)` ($r > \mu_H > \mu_L$) is needed; **100%** of parameter space is admissible.
2. **Single benchmark only:** Post-switch scale is fixed at $K=1$, so the "precommitted vs. scale chosen at the switch" split ceases to exist.
3. **Guaranteed finite pre-switch trigger for every $\lambda > 0$:** Investing before the switch gives revenue slope $\frac{(1+\rho)^{1-\alpha}}{r-\mu_L+\lambda}$, which strictly exceeds the waiting-for-switch slope $\frac{\rho^{1-\alpha}}{r-\mu_L+\lambda}$ for *every* $\rho > 0$ and $\alpha \in (0, 1)$. Thus a unique finite pre-switch trigger $X^*$ always exists and solves one elementary scalar equation (no quadrature, no incomplete beta functions).
4. **Simpler duopoly:** No 2D $(K_L, \phi_L)$ optimization and no $39\times$ follower scale distortion.

**Critical warning — why fixed $K$ alone breaks a core takeaway (verified numerically):**
- At baseline ($I=1, \delta=0.03$), because waiting for AGI becomes *more* valuable when AGI arrives sooner and the firm cannot scale up $K$, the trigger $X^*$ is **strictly increasing in $\lambda$**: $0.311 \to 0.407 \to 0.547 \to 0.732 \to 0.964 \to 1.284$ across $\lambda \in [0.02, 0.50]$.
- Consequences for Dario's dilemma at $\lambda_{\text{true}} = 0.10$:
  - Expected-value losses preserve the asymmetry (29.1% at $0.02$ vs. 0.84% at $0.18$ and 2.19% at $0.50$).
  - **Tail risk completely reverses!** Because the far optimist waits until $X = 1.284$ (more than double the informed trigger $0.547$), its distance to the shutdown boundary $X_{\text{entry}}/X_D$ **rises** from $30.7$ (informed) to $66.0$ (far optimist), making the optimist *dramatically safer*!
- **Lesson:** Fixed $K=1$ **only** preserves Dario's tail-risk takeaway if paired with a window-closing or pre-positioning penalty ($\kappa < 1$ or $F_H = 0$) so that optimists enter *earlier* rather than later—otherwise, removing $K$ removes the very channel through which optimists expose themselves to bankruptcy.

---

### Pathway 5: Two-Stage Entry ("Invest Now vs. Wait for AGI") + Continuous-Time Post-Entry Survival *(Recommended Redesign)*

**Core idea:** Ask what continuous-time *pre-entry* optimal stopping ($X^*$) actually contributes versus what it costs.
- **Cost of pre-entry optimal stopping:** ~75% of the paper's technical complexity—piecewise HJBs, `(A2)` knife-edge, dual single-firm benchmarks, non-monotone humps, arbitrary reference demand $X_0 = X^*/2$, and hours of numerical Green's-function duopoly grids.
- **Where the paper's strongest insights actually live:** Installed value $V_L(X, K, \phi)$, endogenous capacity $K$, allocation $\phi$, and **continuous-time post-entry survival** ($X_D$ under GBM + Poisson switching).

**The simplified architecture:**
- **Stage 1 ($t = 0$, pre-AGI):** At observed initial demand $X_0$, a lab decides whether to **invest now**—choosing continuous capacity $K > 0$ and training fraction $\phi \in [0, 1]$—or **wait until AGI arrives** (at exogenous Poisson rate $\lambda$) and invest at $X_\tau$ with $\phi = 1$ (optionally subject to a modest build-lag/pre-positioning factor $\kappa \in (0, 1]$, e.g., $\kappa = 0.85$).
- **Stage 2 ($t > 0$, post-entry):** Demand follows the exact same regime-switching GBM $dX_t = \mu_s X_t dt + \sigma X_t dW_t$, and an installed lab holds the exact same continuous-time Leland option to shut down at $X_D$ (with perpetual operating cost $\delta K$, and optionally debt coupon $C_D$).
- **Linear cost benchmark ($\gamma = 1$, total unit cost $\theta = c + \delta/r$):** Because revenue $K^\alpha$ is *already* strictly concave ($\alpha < 1$), you do not even need convex capex $\gamma > 1$ to get a unique interior capacity $K^*$! (Convex $\gamma > 1$ remains a trivial 1-equation extension.)

**Every single headline takeaway survives—mostly in closed form and scale-invariant (verified numerically):**

1. **Optimal Training Fraction ($\phi^*$):** Identical closed form to Proposition 1(i):
   $$\phi^*(\lambda) = \frac{\rho}{1+\rho}, \qquad \rho = \left(\frac{\lambda}{r - \mu_H}\right)^{\frac{1}{1-\alpha}}.$$
2. **Optimal Capacity ($K^*$):** **100% closed form**, globally unique, **strictly increasing in $\lambda$** (for $\phi^* > \underline{\phi}$), and **100% admissible** (zero `(A2)` condition!):
   $$K^*(\lambda) = \left(\frac{\alpha \, g(\phi^*, \lambda) \, X_0}{c + \delta/r}\right)^{\frac{1}{1-\alpha}}.$$
3. **Faith-Based Survival & News Concavity (Proposition 2 & Corollary 1):** **100% unchanged and exact.** Moreover, at the firm's own entry policy under belief $\lambda_{\text{invest}}$, the **distance to shutdown at entry is closed-form and completely independent of $X_0$ and $c$**:
   $$\frac{X_0}{X_D} = \frac{1}{M \, \alpha \, s_{\text{opex}}} \cdot \frac{g(\phi_{\text{inv}}, \lambda_{\text{true}})}{g(\phi_{\text{inv}}, \lambda_{\text{inv}})}, \qquad s_{\text{opex}} \equiv \frac{\delta/r}{c + \delta/r}.$$
   One glance at this formula explains *why* extreme optimism drives bankruptcy risk: for $\lambda_{\text{inv}} > \lambda_{\text{true}}$, $g(\phi_{\text{inv}}, \lambda_{\text{inv}}) > g(\phi_{\text{inv}}, \lambda_{\text{true}})$, shrinking $X_0/X_D$ directly!
4. **Dario's Dilemma:** **100% closed form and independent of $X_0$, $c$, and $\delta$** (no arbitrary $X_0 = X^*/2$, no dual benchmarks, no JSON caches, and amenable to exact analytical proofs!):
   $$\frac{\Delta V}{V^*} = 1 - \frac{g(\phi_{\text{inv}}, \lambda_{\text{true}})\, g(\phi_{\text{inv}}, \lambda_{\text{inv}})^{\frac{\alpha}{1-\alpha}} - \alpha \, g(\phi_{\text{inv}}, \lambda_{\text{inv}})^{\frac{1}{1-\alpha}}}{(1-\alpha)\, g(\phi_{\text{true}}, \lambda_{\text{true}})^{\frac{1}{1-\alpha}}}.$$
   Verified baseline numbers ($\lambda_{\text{true}} = 0.10, \alpha = 0.40, s_{\text{opex}} = 0.50$):

   | Belief $\lambda_{\text{inv}}$ | $\phi^*$ | Value Loss ($\gamma = 1$, exact closed form) | Value Loss ($\gamma = 1.5$, at $X_0 = 0.0093$) | Distance $X_0/X_D$ ($\gamma = 1$) | 5-Yr Shutdown Prob ($\gamma = 1$) |
   |:---:|:---:|:---:|:---:|:---:|:---:|
   | **0.02** (pessimist) | 0.138 | **27.8%** | **25.8%** | 6.86 | 0.11% |
   | **0.056** ($\div 1.8$) | 0.468 | **4.8%** | **4.3%** | 7.74 | 0.05% |
   | **0.069** (+4.4 yrs) | 0.559 | **1.9%** | **1.7%** | 7.61 | 0.06% |
   | **0.10** (informed) | 0.701 | **0.0%** | **0.0%** | 7.14 | **0.08%** |
   | **0.18** (+0.08 / $\times 1.8$) | 0.862 | **4.7%** | **3.9%** | 6.08 | 0.23% |
   | **0.50** ($\times 5$, far optimist) | 0.972 | **26.6%** | **20.8%** | **4.62** | **1.03% ($\sim 13\times$)** |

   Every single qualitative takeaway of Numerical Finding 1 survives verbatim: pessimism is ~6$\times$ costlier in levels, still costlier at $\times 5$ in logs (especially with $\gamma=1.5$: 25.8% vs. 20.8%), optimism is slightly costlier in expected years, and the far optimist faces **~13$\times$ higher 5-year shutdown risk**!
5. **Strategic Duopoly ("Single Firm Waits, Competition Pulls Entry Forward"):** Verified in the exact two-stage Tullock game ("Invest at $t=0$ vs. Wait for AGI") with a modest late-entry build-lag penalty $\kappa = 0.85$ (about 1.3 years of time-to-build at $r = 0.12$):
   - **Single firm:** $V_{\text{wait}}/V_{\text{now}} = \frac{\lambda}{|Q_L(p)|}(\kappa A_H / g(\phi^*))^p = \mathbf{1.092} > 1$ (closed form, scale-invariant!) $\implies$ **Single firm WAITS for AGI.**
   - **Duopoly:** Symmetric post-AGI competition cuts each waiting firm's value to **27.5%** of monopoly value (closed form!), so mutual waiting yields $3.80$, whereas investing pre-AGI as leader yields **$5.10 > 3.80$** (with $\phi_L \approx 0.55 < \phi^*$), and following yields **$6.83 > 5.10$**!
   - Result: **Exact asymmetric Nash equilibrium** where one lab builds pre-AGI and the other waits—with **second-mover advantage**, **scale invariance**, **no $X_L$ vs. $X_P$**, **no fragile post-switch race selection $W$**, **no 107-year follower delay**, and **seconds of transparent computation instead of hours of cached Green's functions**! (Even cleaner: at $\kappa = 0.75$, the equilibrium flips transparently from second-mover advantage to first-mover advantage.)

**Trade-off:**
- Gives up continuous-time Dixit–Pindyck *pre-entry* waiting thresholds ($X^*, X_L(\lambda), X_P(\lambda)$). The paper repositions from "strategic real-options timing" to "corporate finance & strategic capacity commitment under regime switching and endogenous survival"—arguably an *even stronger* fit for *Management Science* (Finance), *Review of Finance*, and *JFQA*, where clean closed-form corporate finance models with real-options survival (Leland) are prized over heavy numerical PDEs.
- **Effort:** High (clean rewrite of Section 2 and model modules, but the resulting paper and codebase would shrink by ~60–70%!).

---

### Pathway 6: Scope Split — Make Single-Firm Allocation + Survival + Dilemma the Core Paper

**Core idea:** Right now, the paper glues two full theory papers together: (A) a corporate-finance / risk-management paper on compute allocation, faith-based survival, and belief-mismatch risk, and (B) an IO / dynamic-games paper on a continuous-time regime-switching Tullock preemption game. Even the November 30 reviewers flagged this split (comment C23).

**How it works:**
- Pair with **Pathway 2** (continuous-time real options with $f_0$ and $\kappa < 1$, so the single firm invests pre-switch on its own!) or **Pathway 5** (two-stage entry + continuous-time survival).
- Make **Single-Firm Allocation ($\phi^*$) + Faith-Based Survival ($X_D$) + Dario's Dilemma** the self-contained 28–32 page core manuscript (hitting *Management Science*'s 32-page R&R cap right out of the gate!).
- Handle the duopoly in one of two ways:
  - **6A:** Include a compact 3-page **two-stage duopoly extension** (from Pathway 5) in Section 4/5 to show robustness to competition without any continuous-time preemption PDEs.
  - **6B:** Spin the full continuous-time Tullock entry game off as a **separate companion paper** (*"Preemption and Scale Asymmetry in the Race for AGI"*), where it gets the space needed to properly analyze the symmetric mixed equilibrium and post-switch continuation.

**Trade-off:** Under 6B, you drop Takeaway 4 from this paper (though 6A keeps it cleanly!).

---

## 3. Orthogonal "Mix-and-Match" Simplifications

Several cuts are independent of which core model you choose and can be combined with **any** pathway:

| Modular Cut | Compatible With | What It Saves | What It Costs |
|:---|:---|:---|:---|
| **Drop Leland debt / par-vs-fair / `net_with_shutdown` recovery** (use unlevered shutdown $\ell = 0$ + 1-paragraph coupon shift) | **All pathways (1–6)** | ~35% of notation, 2 debt conventions, 2 boundary reductions, 15+ appendix pages | Drops credit-spread bps tables (which already show recovery $\le 5\%$ and fair debt moving policies $<1\%$) |
| **Drop pure-power ghost benchmark** | **All pathways (1–6)** | Removes third parallel model and defensive disclaimers | Zero economic loss |
| **Replace 4 assigned archetypes with a $\phi^* \leftrightarrow \lambda$ sensitivity table** | **All pathways (1–6)** | Eliminates 6 disclaimers, WACC-inadmissibility embarrassment, and Amodei contradiction | Slightly less concrete company-name flavor in Section 3 (keep real capex figures in Introduction) |
| **Swap $\delta K \to f_0$ in total cost $\Theta(K)$** | **Pathways 2, 3, 6** | Cures `(A2)` lower bound (46% $\to$ 78–100% admissibility); all 4 lab WACCs admissible | Minor re-interpretation: fixed lab overhead $f_0$ instead of per-GPU flow cost $\delta K$ (or small $\delta K$ + $f_0$) |
| **Drop convex capex ($\gamma = 1$, linear unit cost $\theta = c + \delta/r$)** | **Pathway 5 (and 6)** | Exact closed-form $K^*$, scale-invariant Dario's dilemma & $X_0/X_D$, 100% admissibility | Drops "convex supply bottlenecks $\gamma > 1$" (keep as 1-paragraph robustness check—results barely change!) |

---

## 4. Side-by-Side Comparison Matrix

| Criterion | Current Model | **P1:** Surgical Pruning | **P2:** Fix $f_0$ & $\kappa$ | **P3:** Window Closes ($F_H=0$) | **P4:** Fixed $K=1$ | **P5:** Two-Stage + Survival | **P6:** Single-Firm Core (+2-Stage Duo) |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Takeaway 1: Closed-form $\phi^*$** | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| **Takeaway 2: Faith-based survival & Prop 2** | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| **Takeaway 3a: Dilemma EV asymmetry** | Yes (num.) | Yes (num.) | Yes (num.) | Partial\* | Yes | **Yes (closed form!)** | **Yes (closed form!)** |
| **Takeaway 3b: Optimist tail-risk spike** | Yes | Yes | Yes | Yes (strong) | **No\*\*** | **Yes (closed form!)** | **Yes (closed form!)** |
| **Takeaway 4: Competition pulls entry forward** | Yes (fragile) | Yes (fragile) | Modified | Yes (preemption) | Yes | **Yes (clean 2-stage)** | Optional (6A/6B) |
| **Continuous-time entry timing ($X^*$)** | Yes | Yes | Yes | Yes (exact!) | Yes | No (2-stage) | Optional |
| **Endogenous capacity ($K^*$)** | Yes | Yes | Yes | Yes (exact!) | No | Yes (exact!) | Yes |
| **$\pm 25\%$ Box Admissibility** | 46% | 46% | **78%** | **100%** | **100%** | **100%** | **78–100%** |
| **All 4 Archetype WACCs Admissible?** | No (1/4) | No (1/4) | **Yes (4/4)** | **Yes (4/4)** | **Yes (4/4)** | **Yes (4/4)** | **Yes (4/4)** |
| **Single-Firm Tractability** | Piecewise num. (2 benchmarks) | Piecewise num. (2 benchmarks) | Piecewise 1D root (1 benchmark) | **100% closed form** | 1D scalar root | **100% closed form** | **Closed form / 1D** |
| **Duopoly Tractability** | Heavy Green's-fn cache (~1 hr) | Heavy Green's-fn cache (~20 min) | Heavy Green's-fn cache | **Closed-form / 1D preemption** | 1D numerical | **Clean 2-stage (seconds)** | Clean 2-stage or omitted |
| **Target Manuscript Footprint** | 42 pp + 120 pp IA | ~34 pp + 80 pp IA | ~34 pp + 65 pp IA | ~30 pp + 40 pp IA | ~28 pp + 35 pp IA | **~28 pp + 30 pp IA** | **~26–30 pp + 25 pp IA** |
| **Rewrite Effort** | — | Low | Medium | Medium–High | Medium | High | Medium–High |

\* In Pathway 3, equal-level pessimism still loses more (46% vs. 26%), but extreme optimism ($\times 5$) enters at negative true NPV and loses more than pessimism.
\*\* In Pathway 4, fixed $K=1$ with free post-switch entry makes optimists wait longer and become *safer*; pairing it with $\kappa < 1$ or $F_H = 0$ is required to restore optimist tail risk.

---

## 5. Recommended Paths Forward (Depending on Your Goal)

Choose based on which identity and timeline you want for the paper:

### Option A — Maximum Clarity & Top-Journal Polish *(If you are willing to redesign Section 2)*
**Go with Pathway 5 + Pathway 1 pruning** (Two-Stage Entry + Continuous-Time Post-Entry Survival, linear cost $\theta K = (c + \delta/r)K$ as the main model with $\gamma > 1$ as a brief check, unlevered shutdown with a 1-paragraph debt-coupon remark, and the clean two-stage duopoly at $\kappa = 0.85$).
- **Why:** It is the *only* design that preserves **all four headline takeaways** while making $\phi^*$, $K^*$, faith-based survival, scale-invariant Dario's dilemma, and the single-firm waiting criterion **100% closed form**, expanding admissibility to **100%**, and cutting the manuscript + appendix by more than half. Every referee pain point from the November 2026 reviews (C1, C2, C3, C4, `(A2)`, par-debt subsidy, 39$\times$ follower, 107-year delay) disappears structurally rather than through defensive caveats.

### Option B — Keep True Continuous-Time Real Options *(If Dixit–Pindyck entry timing is non-negotiable)*
**Combine Pathway 1 + Pathway 2** (unlevered shutdown only, fixed overhead $f_0$ to cure `(A2)`, modest build-lag $\kappa < 0.945$ so the unrestricted single firm invests pre-switch), and then decide on the duopoly:
- If you want closed-form preemption and don't mind the "AGI takeoff closes the entry window" assumption, adopt **Pathway 3** ($F_H = 0$) instead.
- If you want to avoid multi-hour numerical duopoly solvers and referee comment C4 altogether, adopt **Pathway 6A/6B** (keep a short two-stage duopoly extension or spin off the continuous-time entry game).

### Option C — Fastest Path to Submission *(If you want minimal re-coding)*
**Execute Pathway 1** (strip Leland debt/recovery to unlevered shutdown + 1-paragraph coupon remark, retire the pure-power ghost benchmark, slim down the four archetypes) together with the structural and prose fixes already identified in `reports/organization_and_writing_review_20261204.md`. This will immediately make the manuscript read much more cleanly without changing the underlying unlevered single-firm or duopoly solutions.
