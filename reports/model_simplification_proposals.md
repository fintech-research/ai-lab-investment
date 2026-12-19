# Model Simplification Proposals: *Investing in Artificial General Intelligence*

**Date:** 2026-12-19 (revised after independent technical reviews by Astra [`gpt-6.3-astra`] and Fable [`claude-fable-5-2`])
**Scope:** Structural and modular options to simplify the theoretical model in `paper/_model.qmd`, `paper/_calibration.qmd`, and `paper/_valuation.qmd` while preserving the paper's core economic takeaways.
**Context:** Following the November 2026 model-of-record revision (`#171`–`#200`), the manuscript stands at 42 pages (blind, 1.5 spacing; *Management Science*'s 32-page cap applies to invited revisions) with a 120-page Internet Appendix, four cached numerical grids, and ~800 tests. All numerical checks below were verified against the paper's baseline parameters ($r=0.12$, $\mu_L=0.01$, $\mu_H=0.06$, $\sigma=0.25$, $\lambda=0.10$, $\alpha=0.40$, $\gamma=1.50$, $c=1$, $\delta=0.03$) and the repository's 4,096 Sobol draws.

---

## Executive Summary

The paper has **four memorable economic takeaways**: (1) the closed-form training–inference split $\phi^*(\lambda)$, (2) *faith-based survival* (optimism lowers the shutdown/default boundary when training is high enough, and installed value is concave in $\lambda$), (3) *Dario's dilemma* (pessimism is far costlier in expected value via under-training, while extreme optimism multiplies near-term survival risk), and (4) *competition pulls investment forward of AGI* even when a single firm would wait.

The model feels overly complicated because it stacks **four heavy continuous-time frameworks simultaneously**—joint timing-and-scale real options with linear operating costs plus convex capex, exact piecewise Poisson regime switching, a numerical Tullock duopoly entry game, and full Leland debt pricing with double-capped liquidation recovery—and because fixing the earlier pure-power approximation introduced epicycles (two single-firm benchmarks, two debt conventions, two default-boundary reductions, and a retired approximation kept alongside the exact model).

Below are **seven distinct simplification pathways**, incorporating mathematical stress-tests and alternative architectures from both independent reviews:

1. **Pathway 1 — Surgical Pruning:** Replace the full levered game and `net_with_shutdown` recovery with unlevered shutdown ($\ell=0$) plus a compact financing/coupon sensitivity, retire the pure-power ghost benchmark, and streamline the four assigned archetypes. *Endorsed by both reviewers as the immediate first step.*
2. **Pathway 2 — Fix the Cost & Waiting Primitives (Keep Continuous-Time Real Options):** Cure the lower `(A2)` bound by adding a **fixed setup cost $F$ alongside existing variable operating cost** ($\Theta(K) = F + \delta K/r + cK^\gamma$, rather than replacing $\delta K$ with $f_0$ alone, which reverses overbuilding risk), and optionally add a late-entry wedge $\kappa < 1$. *High rewrite cost; keeps all numerical solvers.*
3. **Pathway 3 — "Window Closes at AGI" ($F_H = 0$) + Fixed Overhead $f_0$:** Treat AGI as a takeoff/lock-in event (uninvested firms miss the post-AGI market). Single-firm policies become 100% closed form and admissibility hits 100%, **but** the paper becomes a different economic story in which extreme optimism destroys value ($-272\%$) and moderate optimism is no longer cheap ($26.5\%$).
4. **Pathway 4 — Fixed Cluster Size ($K = 1$):** Removes `(A2)` and guarantees a finite pre-switch trigger for all $\lambda > 0$, **but** retains the two-branch piecewise HJB and reverses optimist tail risk (optimists wait longer and become safer) unless combined with additional primitives. *Dominated.*
5. **Pathway 5 — Two-Stage Entry ("Invest Now vs. Wait for AGI") + Continuous-Time Post-Entry Survival *(Prototype Required)*:** Drop continuous-time pre-entry optimal stopping ($X^*$) while keeping continuous-time GBM and shutdown ($X_D$) after entry. The simplest linear-cost version ($\gamma = 1$) fails four stress tests (internal wait-vs.-invest inconsistency, nil absolute PDs at baseline $s_{\text{opex}} = 0.20$, cost separability breaking shared hardware, and H-regime ill-posedness). A **modified P5** retaining $\gamma > 1$, integrating shutdown into entry choice, and using one internally consistent calibration is promising, but must be prototyped and verified before any rewrite.
6. **Pathway 6 — Scope Split (Single-Firm Core + Demoted or Separate Duopoly):** Focus the manuscript on Allocation + Faith-Based Survival + Dario's Dilemma, turning the duopoly into an illustrative extension or a standalone companion paper.
7. **Pathway 7 — Installed-Firm-First + Allocation-Only Dilemma Proposition *(Zero New Primitives — Strongest Low-Risk Restructure)*:** Lead with the exact, `(A2)`-free closed forms (Proposition 1(i), Proposition 2, Corollary 1, plus a **new closed-form Allocation-Only Dilemma Proposition** built on `strategic_reductions.md` §3.1), drop the precommitted single-firm benchmark to the appendix, and keep the cached unlevered entry game as a compact numerical second half carrying Takeaway 4 and the leader's full dilemma and tail risk.

**Bottom-line recommendation:** **Prune and restructure first (Pathway 1 + Pathway 7)**—mostly deletion and reframing, with zero new primitives—before considering a full structural rewrite. If a deeper redesign is still desired afterward, prototype **Modified P5** (with $\gamma > 1$ and consistent abandonment rights) or **Modified P2** ($F + \delta K/r + cK^\gamma$) in code first and require every headline result to coexist under one single calibration before touching the manuscript.

---

## 1. Diagnosis: Core Takeaways vs. Epicyclic Complexity

### 1.1 The Four Takeaways Worth Protecting

1. **The training–inference allocation margin ($\phi^*$):** Compute is a scarce shared asset split between current cash flow (inference, regime $L$) and future capability (training, regime $H$). The optimal split $\phi^* = \rho/(1+\rho)$ with $\rho = (\lambda/(r-\mu_H))^{1/(1-\alpha)}$ is closed-form, scale-independent, and strictly increasing in the perceived AGI arrival rate $\lambda$.
2. **Faith-based survival and asymmetric news sensitivity:** Ongoing fixed commitments create an endogenous shutdown/default boundary $X_D$ even without debt. Optimism about $\lambda$ lowers $X_D$ whenever training exceeds an exact threshold ($\phi > \tilde{\phi}$), while installed firm value is strictly increasing and concave in $\lambda$ for $\phi > \underline{\phi}$ (bad timeline news hurts more than equal good news helps).
3. **Dario's dilemma (expected value vs. survival risk):** Investing on a mistaken belief about $\lambda$ creates an asymmetric trade-off. Pessimism is far costlier in expected value (primarily because under-allocating to training forfeits post-AGI upside), whereas extreme optimism sharply multiplies near-term shutdown/distress risk (heavy training starves pre-switch cash flow while fixed commitments continue).
4. **Strategic entry ahead of AGI:** Even when waiting for AGI is attractive on a standalone basis, competitive pressure in the post-AGI market pulls investment forward into the pre-AGI regime, and the early entrant bears the resulting distress exposure.

### 1.2 Where the Complexity Actually Lives (Audit)

| Complexity Layer | Current Footprint | Core Pain Points | Marginal Payoff for Takeaways |
|:---|:---|:---|:---|
| **1. Piecewise L-regime HJB & dual single-firm benchmarks** | `_model.qmd` §2.3, `piecewise_option.py` (73 KB), IA-A & IA-B | Unrestricted single firm waits at baseline (waiting margin $1.077$), forcing *two* single-firm benchmarks (precommitted vs. scale chosen at switch) plus the retired pure-power rule as a third ghost model; non-monotone triggers/capacities. | **Low.** Artifact of fixing the pure-power error while keeping zero penalty for waiting until AGI ($\kappa = 1$). |
| **2. Linear opex $\delta K$ + convex capex $cK^\gamma$ in continuous-time scale choice** | `_model.qmd` §2.2–2.3, `robustness.py`, IA-D & IA-E | Produces the narrow `(A2)` window ($1 < \frac{\alpha\beta_H}{\beta_H-1} < \gamma$): only **46.8%** (1,917/4,096) of the $\pm 25\%$ Sobol box is admissible; $K^*$ spans 24 orders of magnitude; $+24$ elasticities; 3 of 4 lab archetypes' WACCs fail `(A2)`. | **Low.** Only needed to pin down an interior $K_H^*$ without a fixed setup cost $F$. |
| **3. Exact numerical Tullock duopoly entry game** | `_model.qmd` §2.4 & §2.6, `preemption_exact.py` + `preemption_levered.py` + `duopoly.py` (272 KB), 4 JSON caches | ~1 hr compute on 8 workers; 800-word Proposition 3 with 3 numerical parts; unproved uniqueness, unsolved symmetric mixed equilibrium; fragile dependence on post-switch race selection $W$ (Nov 30 review C4); unintuitive $39\times$ follower scale and 107-year delay. | **Medium.** Delivers Takeaway 4, but via the paper's heaviest and most referee-vulnerable machinery. |
| **4. Full Leland debt, par vs. fair coupon, double-capped `net_with_shutdown` recovery, coupled vs. single boundary** | `_model.qmd` §2.5, `_valuation.qmd` §4.3, `preemption_levered.py`, IA-B & IA-H | Two debt conventions everywhere (par subsidy distorts scale by 70%, vanishing to $<1\%$ under fair pricing); fair-coupon inner loops; intricate double-capped recovery formula with its own boundary $X_I$. | **Low (with caveat).** $\delta K/r$ is 12–23$\times$ the coupon claim, recovery is $\le 5\%$, and fair debt moves $X_L, K_L$ by $<1\%$ and dilemma losses by $\le 0.1$ pp. However, fair debt at $\ell = 0.40$ still triples 5-yr PD ($0.16\% \to 0.47\%$) and lowers leader distance ($4.8 \to 4.3$), so a compact financing sensitivity remains informative. |
| **5. Multi-variant Dario's dilemma grid** | `_valuation.qmd` §4.2, `belief_mismatch.py`, `duopoly_dilemma.json` (172 KB) | Must track 3 error metrics $\times$ 3 reference demands $X_0$ $\times$ 4 model variants $\times$ 2 debt conventions $\times$ 2 tail-risk definitions; percentages depend on arbitrary $X_0 = X^*/2$. | **High core insight, bloated presentation.** 60–75% of the loss comes from $\phi$ alone, whose exact rankings can be proved analytically (`strategic_reductions.md` §3.1). |
| **6. Stylized 4-archetype calibration with assigned $\hat{\phi}$** | `_calibration.qmd`, `archetypes.py`, IA-C | Judgmentally assigned $\hat{\phi}$, 3/4 WACCs violate `(A2)`, Anthropic's implied $\lambda$ contradicts Amodei's stated timeline by 3–7$\times$; forces 6 defensive disclaimers across the paper. | **Low.** Creates more referee friction than empirical credibility. |

---

## 2. Seven Distinct Ways to Simplify the Model

### Pathway 1: Surgical Pruning (Keep the Model Core, Cut Redundant Machinery)

**Core idea:** Keep the exact piecewise single-firm and duopoly equations as they stand, but remove the layers that add heavy notation and referee friction while contributing little to the four takeaways.

**What changes:**
1. **Focus the core model on unlevered shutdown ($\ell = 0$) plus a compact financing sensitivity—not a full levered game with liquidation recovery.**
   - Proposition 2's shutdown boundary $X_D = \frac{\beta_L^-}{\beta_L^- - 1} \frac{\delta K/r}{A_{\text{eff}}}$ already exists without debt, with the exact same closed-form thresholds $\underline{\phi}$ and $\tilde{\phi}$.
   - **Right economic framing:** Rather than claiming AI labs are purely equity-financed (the Introduction cites non-cancellable compute commitments exceeding $\$500$B), frame $\delta K$ directly as the **debt-like fixed commitment** (take-or-pay power, leases, and operating obligations), and note in one paragraph (plus a compact sensitivity table) that adding a fixed coupon $C_D$ simply shifts the numerator from $\delta K$ to $\delta K + C_D$—raising $X_D$ (for instance, cutting leader distance from $4.8$ to $4.3$ and raising 5-yr PD from $0.16\%$ to $0.47\%$ at $\ell = 0.40$ under fair pricing) without materially altering policies ($<1\%$) or dilemma losses ($\le 0.1$ pp).
   - Drop par-debt comparative statics (and their 70% subsidy artifact), the double-capped `net_with_shutdown` recovery equation (`eq-recovery`) and its separate boundary $X_I$, and the full levered duopoly cache.
2. **Retire the "pure-power approximation" ghost model from the main text.** Drop `eq-trigger-phi`, the dotted curve in `fig-investment-dilemma`, and the nested pure-power game from main-text prose; a reader does not need to learn a flawed rule the paper does not use.
3. **Streamline Section 3 (Calibration).** Replace the four named archetypes' assigned $\hat{\phi}$ and WACC table with a concise $\phi^* \leftrightarrow \lambda$ sensitivity map (keeping the real-world capex figures in the Introduction).

**Important qualifications (flagged by both reviews):**
- Removing debt does **not** eliminate the ~3% gap between Proposition 2's single-boundary reduction and the coupled regime-switching shutdown boundary (that gap survives at $\ell = 0$).
- Removing debt alone does **not** resolve November 30 review comment **C3** (the single-firm benchmark currently omits the shutdown option while the duopoly includes it); that single-firm consistency check should still be completed.
- **Does *not* fix:** The narrow `(A2)` window (46.8% admissibility), the dual single-firm benchmarks, the non-monotone triggers, or the fragile numerical duopoly ($X_L < X_P$, post-switch selection $W$, 39$\times$ follower).
- **Effort:** Low (mostly deletion and prose tightening; almost no new math or code).

---

### Pathway 2: Fix the Cost & Waiting Primitives (Keep Full Continuous-Time Real Options)

**Core idea:** Stay inside the continuous-time Dixit–Pindyck real-options framework with endogenous $(X, K, \phi)$, but modify the technology primitives that caused `(A2)` fragility and the dual single-firm benchmark.

#### Tweak 2a — Cure the lower `(A2)` bound WITHOUT reversing overbuilding risk
- **Why `(A2)` is narrow:** With $\Theta(K) = \delta K/r + c K^\gamma$, cost elasticity lies in $(1, \gamma)$, requiring $1 < q < \gamma$ where $q \equiv \alpha\beta_H/(\beta_H - 1)$. At baseline $q = 1.124$, sitting dangerously close to $1$.
- **Trap to avoid (pure fixed overhead $f_0$, dropping $\delta K$):** Replacing $\delta K/r$ with a fixed overhead $f_0/r$ yields a clean closed form $K_H^* = [q f_0 / (rc(\gamma - q))]^{1/\gamma}$, raises Sobol admissibility from **46.8% (1,917/4,096) to 78.2% (3,203/4,096)**, and makes all four lab archetypes' WACCs admissible ($q = 1.43, 0.97, 0.91, 0.81 < 1.50$). **However**, dropping $\delta K$ makes $X_D \propto K^{-\alpha}$ instead of $K^{1-\alpha}$: **larger capacity installations become *safer* instead of riskier**, reversing the Amodei overbuilding-to-bankruptcy channel!
- **Preferred fix (Astra's modification — setup cost + variable operating cost):** Set
  $$\Theta(K) = F + \frac{\delta K}{r} + c K^\gamma,$$
  adding a fixed setup cost $F > 0$ (e.g., site acquisition, grid interconnect, base research infrastructure) while **retaining** the variable operating cost $\delta K$. Cost elasticity again spans $(0, \gamma)$, removing the lower bound $q > 1$ (same **78.2%** Sobol admissibility and all four WACCs passing), while keeping $X_D \propto (F + \delta K/r)/K^\alpha$ increasing in $K$ once $\delta K/r > \frac{\alpha}{1-\alpha}F$. The post-switch capacity problem remains a monotone scalar equation.

#### Tweak 2b — Add a late-entry / pre-positioning wedge $\kappa \in (0, 1)$
- Multiplying post-switch entrant revenue by $\kappa < 1$ scales Lemma 1's waiting margin by $\kappa^\theta$ ($\theta = \gamma/(\gamma-\alpha) = 1.364$).
- **Nuances flagged by both reviews:**
  - At baseline $\lambda = 0.10$, the critical threshold is $\kappa \approx 0.9468$. However, the waiting margin is hump-shaped in $\lambda$: at $\kappa = 0.945$, the margin is $0.997 < 1$ at $\lambda = 0.10$ but rises back above $1$ at $\lambda = 0.18$ ($1.04$) and $\lambda = 0.30$ ($1.03$). Ensuring a finite single-firm pre-switch trigger across the entire belief grid requires **$\kappa < 0.915$**.
  - A deterministic construction delay $\Delta$ discounts demand-linked revenue by $e^{-(r-\mu_H)\Delta}$ (not $e^{-r\Delta}$), so $\kappa = 0.945$ corresponds to ~11 months (and $\kappa = 0.90$ to ~21 months)—and an asymmetric penalty requires a pre-positioning/capability-stock justification rather than a symmetric construction lag.
  - Because the unrestricted trigger diverges as the waiting margin approaches $1$, $X^*$ becomes sensitive to the uncalibrated parameter $\kappa$, and the repo's existing capability-stock extension (`tbl-capability`) already shows that small $\kappa$ can reverse the equal-log dilemma ranking.

**Assessment:** Both reviewers note that **P2 has a poor cost-benefit ratio unless `(A2)` is your top concern**: it adds one or two uncalibrated primitives ($F$, $\kappa$), retains every piecewise HJB and numerical duopoly solver, and requires re-proving the waiting-margin and single-crossing results.

---

### Pathway 3: "The Window Closes at AGI" ($F_H = 0$) + Fixed Overhead $f_0$ — 100% Closed-Form Single Firm

**Core idea:** Treat AGI as an irreversible takeoff/lock-in event: a firm must build a frontier lab *before* AGI arrives to participate in the post-AGI economy ($F_H(X) = 0$ for an uninvested firm, a standard Dixit–Pindyck obsolescence/deadline hazard), paired with $\Theta(K) = f_0/r + cK^\gamma$.

**Verified analytical gains:**
1. **Exact pure-power HJB:** Equation `(eq-hjb-L)` becomes homogeneous, so $F_L(X) = B_L X^{\beta_L^+}$ is **exact** (zero piecewise ODE, zero dual single-firm benchmark, zero quadrature).
2. **Closed-form single-firm policies:**
   $$\phi^* = \frac{\rho}{1+\rho}, \qquad K^* = \left[\frac{\alpha \beta_L^+ (f_0/r)}{c\,[\gamma(\beta_L^+ - 1) - \alpha \beta_L^+]}\right]^{1/\gamma}, \qquad X^* = \frac{\beta_L^+}{\beta_L^+ - 1} \frac{f_0/r + c(K^*)^\gamma}{g(\phi^*) (K^*)^\alpha}.$$
3. **100.0% admissibility across the entire $\pm 25\%$ Sobol box** (the maximum of $\alpha\beta_L^+/(\beta_L^+ - 1)$ over the box is $0.901 < \gamma_{\min} = 1.125$; all four lab WACCs pass with huge slack).
4. **Almost-global monotonicity in $\lambda$:** Across $\lambda \in [0.02, 0.50]$, $X^*$ falls monotonically from $0.138 \to 0.059$ (note: there is a tiny initial uptick from $0.1356$ at $\lambda \to 0$ to $0.1389$ at $\lambda = 0.01$ before declining).

**Severe trade-offs (verified by both reviews):**
- **Reshapes Dario's dilemma into an "optimism is catastrophic" story:** At $\lambda_{\text{true}} = 0.10$ ($X_0 = X^*/2$, going-concern valuation):
  - Equal levels ($0.02$ vs. $0.18$): pessimist loses **45.8%** vs. optimist **26.5%**—so *"moderate optimism is cheap"* ($1.3\%$ in the current paper) **disappears**.
  - Equal proportions: the optimist already loses more at $\times 1.8$ (**26.5%** vs. **11.8%**), and at $\times 5$ ($\lambda = 0.50$) the optimist jumps in at deeply negative true NPV, losing **272%** of informed option value!
  - Informed 5-year shutdown probability jumps from $0.16\%$ to **$3.5\%$** (and **$37.5\%$** for the far optimist).
- **Duopoly is simpler, not automatically closed form:** While the follower's pre-switch continuation obeys the homogeneous ODE ($F(X) = B_F X^{\beta_L^+}$), the leader still optimizes against an endogenous follower response; second-mover advantage ($X_L < X_P$) stems from the Tullock elasticity wedge $\alpha(2 - s_F)$, not $F_H$, so preemption equilibrium still needs to be solved and verified.
- **Takeaway 4 changes fundamentally:** Because the single firm already *must* enter before AGI, competition can only *accelerate* pre-AGI entry—it no longer explains why labs build before AGI rather than waiting.

**Assessment:** Cleanest analytical redesign **only if** you are willing to reframe the paper around an irreversible technological deadline where extreme optimism (not pessimism) is the primary expected-value hazard.

---

### Pathway 4: Fixed Cluster Size ($K = 1$) — Timing and Allocation Only

**Core idea:** Fix capacity at a single indivisible cluster ($K = 1$, outlay $I$, operating flow $\delta$), keeping continuous-time timing $X^*$, post-switch entry, and $\phi \in [0, 1]$.

**Verified properties and why it is dominated:**
- **Pros:** `(A2)` vanishes (**100%** admissible under `(A1)` alone); single benchmark only; a finite pre-switch trigger exists for every $\lambda > 0$ because $(1+\rho)^{1-\alpha} > \rho^{1-\alpha}$ strictly for all $\rho > 0$ (though uniqueness still requires a verification step).
- **Cons (fatal without extra primitives):**
  1. $F_H$ still has two branches (below and above $X_H^*$), so the **piecewise HJB is not eliminated**.
  2. **Reverses optimist tail risk:** Because optimists cannot scale up $K$ and waiting for AGI is more valuable at higher $\lambda$, $X^*$ is strictly *increasing* in $\lambda$ ($0.311 \to 1.284$). The far optimist waits until more than double the informed trigger, raising its shutdown distance from $30.7$ to $66.0$ and making it dramatically *safer*.
- **Takeaway:** Useful mainly as a diagnostic showing how strongly the distress result depends on endogenous scale $K$ (or a common entry date / carrying-cost structure).

---

### Pathway 5: Two-Stage Entry ("Invest Now vs. Wait for AGI") + Continuous-Time Post-Entry Survival *(Prototype Required)*

**Core idea:** Continuous-time *pre-entry* optimal stopping ($X^*$) generates roughly three-quarters of the technical machinery, while the strongest insights ($\phi^*$, $X_D$, Corollary 1, and Dario's dilemma) come from installed value, scale $K$, and **continuous-time post-entry survival**. Replace continuous-time pre-entry waiting with a binary Stage 1 decision at $t = 0$ (**invest now** choosing $(K, \phi)$, or **wait until AGI arrives** at Poisson time $\tau$), followed by the exact same Stage 2 continuous-time GBM and endogenous shutdown at $X_D$.

#### Why the naive linear-cost ($\gamma = 1$) version fails stress testing
An initial linear-cost prototype ($\theta = c + \delta/r$) gave attractive closed forms—$K^* = (\alpha g(\phi^*) X_0 / \theta)^{1/(1-\alpha)}$, a scale-invariant conditional dilemma loss ($27.8\%$ at $0.02$, $4.7\%$ at $0.18$, $26.6\%$ at $0.50$), and $X_0/X_D = [M \alpha s_{\text{opex}}]^{-1} g(\phi_{\text{inv}}, \lambda_{\text{true}})/g(\phi_{\text{inv}}, \lambda_{\text{inv}})$—but **both reviewers independently caught four structural flaws** that rule out adopting the linear-cost version as written:

1. **Internal wait-vs.-invest inconsistency:** At the proposed $\kappa = 0.85$, the single firm's `Wait/Now` ratio across beliefs is $0.54$ ($\lambda=0.02$), $0.95$ ($0.05$), **$1.092$ ($0.10$)**, **$1.054$ ($0.18$)**, $0.98$ ($0.30$), and $0.91$ ($0.50$). Thus the informed firm and moderate optimist *wait* and incur zero loss and zero pre-switch shutdown risk! The closed-form dilemma table is therefore a **conditional immediate-investment dilemma**, not an unconditional optimal-policy dilemma—reintroducing the exact dual-benchmark tension the paper already suffers from.
2. **Baseline $s_{\text{opex}}$ mismatch:** The paper's baseline ($c=1, \delta=0.03, r=0.12$) implies $s_{\text{opex}} = 0.20$, not $0.50$. At $s_{\text{opex}} = 0.20$, conditional shutdown distances jump to $17.85$ (informed) and $11.55$ (far optimist), collapsing five-year shutdown probabilities to **$0.00007\%$ vs. $0.0027\%$** (making the relative ratio economically nil), and $X_0/X_D$ depends on $c$ through $s_{\text{opex}}$.
3. **Linear costs ($\gamma = 1$) break shared hardware and H-regime well-posedness:**
   - Writing $I = (1-\phi)K$ and $T = \phi K$ under linear cost $\theta K$ makes immediate investment **completely separable into two independent capacity choices**—destroying the shared-hardware interaction emphasized in Remark 2!
   - With $p = 1/(1-\alpha) = 1.667 > \beta_H = 1.553$, $Q_H(p) = +0.0147 > 0$: deferring investment in regime $H$ would have infinite value (admissibility holds only because the two-stage structure artificially forbids post-switch waiting).
4. **Additional gaps:** (a) $K^*$ maximizes perpetual going-concern NPV and bolts on the shutdown option afterward rather than optimizing with abandonment rights; (b) the $\times 5$ log ranking ($27.8\%$ vs. $26.6\%$) reverses at $\alpha = 0.45$ ($35.0\%$ vs. $36.0\%$) and $\lambda_{\text{true}} = 0.05$ ($19.6\%$ vs. $40.7\%$); and (c) in the two-stage Tullock duopoly where $\kappa$ multiplies post-switch revenue $\kappa A_H$ (keeping Tullock shares unmodified), both reviewers obtain **Mutual Wait = 3.80, Leader = 4.66 ($\phi_L = 0.45$), Follower = 8.00**, with simultaneous-entry deviation **3.95**—confirming an asymmetric Nash equilibrium at $\kappa = 0.85$, **but** Takeaway 4 holds only inside a narrow band $\kappa \in (0.806, \approx 0.94)$, role-assignment ambiguity persists, and there is no flip to first-mover advantage at $\kappa = 0.75$ (Follower $5.99$ vs. Leader $4.86$).

#### What a defensible "Modified P5" requires before any rewrite
If you pursue a two-stage redesign, it must satisfy **four non-negotiable design specs** in a standalone prototype first:
1. **Retain convex capex ($\gamma > 1$):** Keeps the shared-hardware interaction (Remark 2), makes regime $H$ well-posed ($\theta = \gamma/(\gamma-\alpha) = 1.364 < \beta_H$), and strengthens the log-error asymmetry ($25.8\%$ vs. $20.8\%$ at $\gamma = 1.5$). Capacity solves one monotone scalar equation.
2. **Integrate the shutdown option into Stage 1 optimization** (exploiting homogeneity where possible rather than bolting shutdown on ex post).
3. **Use one internally consistent calibration** (baseline or explicitly justified $s_{\text{opex}}$) that delivers meaningful absolute distress exposure—not $0.003\%$.
4. **Evaluate Dario's dilemma on the agent that actually invests** (either the duopoly leader in the two-stage game, or under a clean common contracting/procurement date where immediate investment is the benchmark).

**Assessment:** High potential elegance for *Management Science* / *Review of Finance*, **but** do not commit to a full rewrite until a single prototype validates all four ingredients simultaneously.

---

### Pathway 6: Scope Split — Single-Firm Core + Demoted or Separate Duopoly

**Core idea:** The current manuscript glues two full theory papers together: (A) a corporate-finance / risk-management paper on compute allocation, faith-based survival, and belief-mismatch risk, and (B) an IO / dynamic-games paper on a continuous-time regime-switching Tullock entry game (a split flagged in November 30 review comment C23).

**Two variants:**
- **6A (Single-firm core + compact illustrative duopoly):** Make Allocation + Faith-Based Survival + Dario's Dilemma the core 26–30 page paper, and include either the cached unlevered duopoly (see Pathway 7) or a clearly labeled 3-page two-stage duopoly extension (note Astra's caveat: if paired with continuous-time P2, present a two-stage duopoly as an illustrative separate game rather than a direct monopoly-vs.-duopoly comparison, since the opportunity sets differ).
- **6B (Spin off the duopoly):** Drop Takeaway 4 from this paper entirely and develop the continuous-time Tullock entry game—including symmetric mixed strategies and post-switch continuation sensitivity—as a standalone companion paper.

---

### Pathway 7: Installed-Firm-First + Allocation-Only Dilemma Proposition *(Zero New Primitives — Recommended Restructure)*

**Core idea (surfaced by Fable's review, building on `strategic_reductions.md` §3.1):** Much of the paper's apparent complexity comes from **leading with the hardest, least analytical, most `(A2)`-dependent part** (pre-switch continuous-time stopping and dual single-firm benchmarks) before showing the clean closed forms that actually drive the paper. Flip the architecture without inventing a single new primitive.

**Five concrete steps:**
1. **Lead with the exact, `(A2)`-free installed-firm theory (Section 2.1–2.3):**
   - **Proposition 1(i):** Closed-form training fraction $\phi^*(\lambda)$—no timing, no `(A2)`.
   - **Proposition 2:** Unlevered shutdown boundary $X_D$, faith-based survival thresholds $\underline{\phi}, \tilde{\phi}$ (with a 1-paragraph coupon shift $\delta K + C_D$ and compact financing sensitivity per Pathway 1)—no timing, no `(A2)`.
   - **Corollary 1:** Installed going-concern value is strictly increasing and concave in $\lambda$ for $\phi > \underline{\phi}$ (asymmetric sensitivity to AGI timeline news)—no timing, no `(A2)`.
2. **Promote the Allocation-Only Dario's Dilemma to a new exact, closed-form Proposition:**
   - Holding $(X, K)$ fixed, the fractional revenue-value loss from allocating via $\phi^*(\lambda_{\text{inv}})$ when the truth is $\lambda_{\text{true}}$ is simply
     $$\mathcal{L}_{\phi}(\lambda_{\text{inv}}; \lambda_{\text{true}}) = 1 - \frac{g(\phi^*(\lambda_{\text{inv}}), \lambda_{\text{true}})}{g(\phi^*(\lambda_{\text{true}}), \lambda_{\text{true}})},$$
     requiring **no `(A2)`, no $X_0$, no $\kappa$, no $f_0$, and no numerical solver**.
   - **Exact global analytical rankings** (already derived in `strategic_reductions.md` §3.1):
     - *Equal level errors:* Pessimist loses strictly more for **all** $\alpha \le 1/2$ and **all** $\lambda_{\text{true}} > 0$.
     - *Equal errors in expected years:* Optimist loses strictly more for **all** $\alpha \le 1/2$ and **all** $\lambda_{\text{true}} > 0$.
     - *Equal log errors:* Pessimist loses strictly more **if and only if $\lambda_{\text{true}} > r - \mu_H$** ($0.06$ at baseline).
   - **Verified baseline numbers ($\lambda_{\text{true}} = 0.10, \alpha = 0.40$):** **17.7%** at $\lambda_{\text{inv}} = 0.02$, **2.7%** at $0.056$ ($\div 1.8$), **1.0%** at $0.069$ ($+4.4$ yrs), **1.9%** at $0.18$ ($+0.08$ / $\times 1.8$), and **8.5%** at $0.50$ ($\times 5$)—closely matching the paper's full-model allocation components ($24, 1.0, 7.8$ points) while exposing *why* the log ranking flips at $\lambda_{\text{true}} = 0.05 < 0.06$ ($5.3\%$ vs. $23.6\%$ at $0.02$ vs. $0.50$).
3. **Eliminate the dual single-firm benchmark without changing the model:**
   - Keep **only** the unrestricted single firm ("scale chosen at the switch", Lemma 1) in the main text—which waits for AGI at baseline—and move the artificial "precommitted post-switch scale" benchmark to the Internet Appendix.
4. **Present the existing cached unlevered duopoly as a compact, explicitly numerical second half (Section 3):**
   - Carries Takeaway 4 (competition pulls one firm into pre-AGI entry at $X_L$, after completing the C3 single-firm shutdown-rights check) **and** evaluates the full timing+scale+allocation Dario's dilemma and five-year shutdown risk directly on the **duopoly leader**—the firm that *actually* invests before the switch (`48% / 1.8% / 32%` value loss; `0.84%` vs. `8.7%` five-year shutdown risk at $\lambda_{\text{inv}} = 0.50$).
5. **Apply Pathway 1's cleanups:** Drop the pure-power ghost benchmark, drop the levered duopoly game and double-capped recovery formula (keeping a compact financing sensitivity), and condense the assigned archetypes.

**Why this works so well:**
- **Zero new primitives, zero new solvers, zero broken takeaways.**
- Leads with **four exact, closed-form, `(A2)`-free Propositions/Corollaries**—immediately establishing top-journal analytical stature for *Management Science*, *JFQA*, and *Review of Finance*.
- Eliminates the dual single-firm benchmark, cuts the levered-game bloat, and confines numerical dependence (`(A2)`, cached grids, Proposition 3 caveats) cleanly to the second half of the paper.

---

## 3. Additional Alternatives Worth Keeping in Mind

Both reviewers noted four other standard modeling devices from the finance/OR/IO literature if you ever want a fresh start:

1. **Common contracting date with convex capex ($\gamma > 1$):** Model Stage 1 as a scarce procurement/power-interconnect window at $t=0$ with $\gamma > 1$ (one scalar capacity equation), retaining shared-hardware coupling without continuous-time entry timing (Astra).
2. **Reduced-form post-switch competition discount + two-stage Tullock microfoundation:** Prove analytically when a post-switch competitive rent discount induces early commitment, then supply a compact two-stage Tullock game as microfoundation rather than making a continuous-time equilibrium the technical centerpiece (Astra).
3. **Incremental investment (Pindyck 1988; Grenadier 2002):** Replaces lumpy irreversible scale (removing `(A2)` and yielding tractable $n$-firm competition), at the cost of a regime-switching barrier policy (Fable).
4. **Reduced-form preemption hazard (Lambrecht & Perraudin 2003):** Models rival entry as an exogenous Poisson arrival rather than an endogenous game—a much cheaper route to Takeaway 4, and a softer version of Pathway 3 (Fable).

---

## 4. Orthogonal "Mix-and-Match" Cuts

| Modular Cut | Compatible With | What It Saves | What It Costs |
|:---|:---|:---|:---|
| **Drop levered entry game & `net_with_shutdown` recovery; keep unlevered shutdown + 1-paragraph coupon sensitivity** | **All pathways (1–7)** | ~30% of notation, par-debt subsidy artifact, fair-coupon solver loops, `eq-recovery` / $X_I$, ~25+ appendix pages | Drops full credit-spread tables (preserves testable financing-shift mechanism via $\delta K + C_D$; note 3% single-vs.-coupled boundary gap stays at $\ell = 0$) |
| **Drop pure-power ghost benchmark from main text** | **All pathways (1–7)** | Removes third parallel model and repetitive defensive disclaimers | Zero economic loss |
| **Replace 4 assigned archetypes with a $\phi^* \leftrightarrow \lambda$ sensitivity table** | **All pathways (1–7)** | Eliminates 6 disclaimers, WACC-inadmissibility embarrassment, and Amodei contradiction | Less company-name flavor in Section 3 (keep capex facts in Intro) |
| **Promote allocation-only dilemma to a closed-form Proposition** | **All pathways (1–7)** | Exact, `(A2)`-free, $X_0$-free proof of level/year/log asymmetry | Must state the exact log cutoff ($\lambda_{\text{true}} > r - \mu_H$) rather than claiming unconditional log asymmetry |
| **Add setup cost $F$ alongside $\delta K$ ($\Theta(K) = F + \delta K/r + cK^\gamma$)** | **Pathway 2 (continuous-time)** | Cures `(A2)` lower bound (46.8% $\to$ 78.2% Sobol admissibility; 4/4 lab WACCs pass) *without* reversing overbuilding risk | Adds one uncalibrated parameter $F$; keeps numerical solvers |

---

## 5. Side-by-Side Comparison Matrix

| Criterion | Current Model | **P1:** Surgical Pruning | **P2 (mod.):** $F+\delta K/r+cK^\gamma$ & $\kappa$ | **P3:** Window Closes ($F_H=0$) | **P4:** Fixed $K=1$ | **P5 (mod.):** Two-Stage ($\gamma>1$) | **P6:** Scope Split | **P7:** Installed-First + P1 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **T1: Closed-form $\phi^*$** | Yes | Yes | Yes | Yes | Yes | Yes | Yes | **Yes (lead)** |
| **T2: Faith-based survival & Cor. 1** | Yes | Yes | Yes | Yes | Yes | Yes | Yes | **Yes (lead)** |
| **T3a: Dilemma EV asymmetry** | Yes (num.) | Yes (num.) | Unverified\* | **Broken\*\*** | Yes | Conditional / TBD | Yes | **Closed form ($\phi$) + Leader (full)** |
| **T3b: Optimist tail-risk spike** | Yes | Yes | Preserved with $F$\* | Yes (37.5% vs 3.5%) | **No** | Needs cal. check | Yes | **Yes (Leader: 8.7% vs 0.84%)** |
| **T4: Competition pulls entry before AGI** | Yes (num.) | Yes (num.) | Modified | Changed (accelerates) | Yes | Window in $\kappa$ (TBD) | Optional (6A/6B) | **Yes (cached unlevered game)** |
| **Single-firm benchmarks in main text** | **2** (+ ghost) | **2** | 1 (for $\kappa < 0.915$) | 1 | 1 | 1 (if consistent) | 1 | **1 (unrestricted only)** |
| **$\pm 25\%$ Sobol Admissibility** | 46.8% | 46.8% | **78.2%** | **100%** | **100%** | High (needs $Q_L(\theta)<0$) | 46.8–100% | **100% (Core) / 46.8% (Entry)** |
| **Core Analytical Tractability** | Piecewise num. | Piecewise num. | Piecewise 1D | **Closed form** | Piecewise 1D | 1D scalar | Mixed | **4 exact closed-form results** |
| **Duopoly Tractability** | Heavy cache (~1 hr) | Cached unlevered | Heavy cache | 1D/num. preemption | 1D num. | 2-stage (seconds) | Compact or omitted | **Cached unlevered (existing)** |
| **New Primitives Added** | 0 | **0** | 1–2 ($F, \kappa$) | 1 ($F_H=0, f_0$) | 0 (drops $K$) | 1 ($\kappa$, drops $X^*$) | 0–1 | **0** |
| **Rewrite & Code Effort** | — | **Low** | High | Medium–High | Medium | High (prototype first) | Medium | **Low–Medium** |

\* Under P2 with pure fixed overhead $f_0$ (dropping $\delta K$), larger $K$ becomes *safer*, reversing overbuilding risk; adding $F$ alongside $\delta K$ avoids that reversal, though $\kappa < 0.915$ can still weaken the equal-log dilemma ranking.
\*\* Under P3 ($F_H = 0$), moderate optimism costs 26.5% (not 1.3%), the log ranking reverses even at $\times 1.8$, and extreme optimism loses 272%.

---

## 6. Recommended Next Steps (Three Decision Profiles)

### Option 1 — Strongest Near-Term Path *(Recommended Default: Low Risk, Zero New Primitives)*
**Execute Pathway 1 + Pathway 7 (Installed-Firm-First Restructure):**
1. Lead Section 2 with the four exact, `(A2)`-free closed forms: **Proposition 1(i) ($\phi^*$)**, **Proposition 2 (unlevered shutdown $X_D$, $\underline{\phi}, \tilde{\phi}$ + one-paragraph coupon sensitivity)**, **Corollary 1 (installed-value concavity)**, and the new **Closed-Form Allocation-Only Dilemma Proposition** (claiming exact level/year rankings and the $\lambda_{\text{true}} > r - \mu_H$ log cutoff).
2. Move the precommitted-scale single-firm benchmark, the pure-power ghost model, the levered duopoly/recovery machinery, and the assigned archetypes out of the main text (keeping only the unrestricted single firm + the cached unlevered duopoly as a crisp, explicitly numerical Section 3 that delivers Takeaway 4 and the leader's full dilemma and tail risk).
3. Complete the single-firm shutdown-rights check (November 30 review C3) and apply the prose/organization tightening from `reports/organization_and_writing_review_20261204.md`.

*Why:* Delivers the biggest jump in readability, analytical authority, and referee resilience for *Management Science*, *JFQA*, and *Review of Finance* with mostly deletion and reframing—avoiding the trap of introducing new primitives that create a new round of epicycles.

### Option 2 — Structural Redesign *(Prune First, Prototype Second)*
If you want to eliminate the continuous-time piecewise HJB and cached Green's-function duopoly altogether, **prototype before rewriting the paper**:
- **For a corporate-finance / strategic-commitment paper (Modified P5 + P6A):** Build a self-contained script with convex capex ($\gamma > 1$), endogenous post-entry shutdown integrated into Stage 1 optimization, baseline $s_{\text{opex}}$, and a fully specified two-stage Tullock game. Commit to a rewrite *only* if one single calibration simultaneously produces optimal competitive early entry, meaningful absolute distress exposure, and the claimed belief-mismatch rankings.
- **For a continuous-time real-options paper (P1 + Modified P2):** Prototype $\Theta(K) = F + \delta K/r + cK^\gamma$ (and test whether $\kappa < 0.915$ preserves the dilemma rankings) before modifying the manuscript.

### Option 3 — Technological Lock-In Reframe *(Only If Willing to Change the Story)*
Adopt **Pathway 3 ($F_H = 0$ + $f_0$)** *only* if you explicitly want a paper about an irreversible AGI entry deadline where **extreme optimism** (premature negative-NPV entry and high shutdown risk) is the dominant expected-value error rather than pessimism.
