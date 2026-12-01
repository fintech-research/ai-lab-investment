# Review report: "Investing in Artificial General Intelligence"

Reviewer: claude-fable-5.2. Round: 2026-11-30 (pre-submission check after the #171 revision was merged). Branch `t3/paper-review-report`, level with `origin/main` (0 behind, 0 ahead, commit 75a6682).

All paths are relative to `/Users/vincentgregoire/.t3/worktrees/ai-lab-investment/t3-ece5de79-b580a5f6fe502da0/`.

## How this review was done

**Derived brief.** I followed the include chain of `paper/index.qmd` (introduction with literature, model, calibration, valuation, discussion, conclusion, then Internet Appendix A to H). The spine is four results: (1) the closed-form training fraction of Proposition 1(i); (2) the entry equilibrium at X_L of Proposition 3, in which competition brings investment forward of the switch; (3) faith-based survival, Proposition 2; (4) Dario's dilemma, Numerical Finding 1. The load-bearing choices are the precommitted post-switch scale, the continuation value W after a switch with neither firm installed, the reference demand X_0 and normalization of the losses, the cached duopoly solutions, and the (A2) window. Part 1 has one heading per item.

**Method.** This was a static review. I read the main text in full and re-derived the closed forms and baseline constants by hand. Four read-only sub-agents audited Internet Appendix A plus Lean, Appendix B plus the entry-game code, Appendix C to H, and the single-firm and dilemma code. I re-checked each Major lead against the code, the caches or the text before reporting it; where I could not, the item says so. I compiled the tracked `paper/index.tex` in a scratch copy and looked at the two main-text figures.

**Not done.**
- No duopoly equilibrium was re-solved, and no grid or exhibit was regenerated.
- The Lean package was not built locally (no `.lake` cache). The CI Lean job is reported green on the head commit, which I did not independently confirm.
- The fast test suite was not run to completion in one pass. Subsets passed (292 tests on the entry-game modules, 191 on calibration, robustness, capability and figures, 65 on credit and Appendix E), and a full run was stopped at 329 passed with no failure.
- Press and filing facts dated after mid-2026 could not be verified.

**`REVIEW_INSTRUCTIONS.md` is stale** (last touched 2026-11-17, content older) and I used it only as a hint. It still describes "K* is independent of φ", "W''' > 0 → underinvestment costlier", a "preemption" duopoly, and a module list without `piecewise_option.py`, `preemption_exact.py`, `preemption_levered.py`, `belief_mismatch.py` and `capability_stock.py`. Update or delete it before the next round.

## Executive summary

**Correctness.** I found no error in a closed form, a proof identity, a Lean statement, or a baseline number. Every single-firm number quoted in the abstract, introduction, body and conclusion reproduces from the code, and every duopoly number matches the cache to the displayed rounding. The paper compiles to 141 pages with no undefined reference or citation.

**Submission readiness.** Close, but I would not submit before addressing issues 1 to 4. They are matters of what the numbers mean and how robust they are, not of arithmetic.

**Biggest concern.** The headline duopoly result ("competition brings investment forward of the switch") rests on a 9% margin of leading over mutual waiting, and that margin depends on how the post-switch continuation W is selected. A sub-agent's calculation on the cached baseline game puts the critical probability of leading the post-switch race at about 0.21; with an even chance, leading at X_L is worth less than mutual waiting. The paper discloses only the extreme case (a firm assured of leading would wait).

**Second concern.** The dilemma losses are scaled by total firm value, of which the option to invest before the switch is only 7.1%. The 32% and 13% losses therefore exceed what a firm loses by never investing before the switch at all, a fact the paper does not report and that changes how Numerical Finding 1 reads.

## Part 1: validation

### 1.1 Closed forms and proofs (Propositions 1 and 2, Corollary 1, Proposition 3(i) and (ii))

**Grade: pass, with minor gaps.**

I re-derived by hand, at baseline:
- Characteristic roots and (A2): β_H = 1.553, option premium 2.81, β_L⁺ = 3.015, (A2) ratio 0.89 inside (0.667, 1), L-regime insufficiency ratio 1.67.
- Proposition 1: K_H* = 0.00673 and X_H* = 0.00278 from `eq-K-H` and `eq-trigger-H`; ρ = 2.343 and φ* = 0.701.
- Proposition 2: Ω = 0.220 and φ̲ = 0.180; the sign condition behind φ̲; the full derivation of φ̃ from ∂ln X_D/∂λ = m − ∂ln A_eff/∂λ, including m = 1/[β_L⁻(β_L⁻ − 1)𝓡].
- Proposition 3(i): the follower's condition and the two end-point conditions for uniqueness. The log-derivative crossing is monotone, so the uniqueness claim is sound.

All match the paper. The sub-agent on Appendix A independently reproduced X* = 0.009258, K* = 0.015784, Γ, the waiting margin 1.077 (unity at λ = 0.0729), φ̃ = 0.322, the crossover λ = 0.0341, and Corollary 1's V′, V″ and asymmetry identity.

Minor gaps are issues 14 to 18 below.

### 1.2 Lean package

**Grade: pass on a static read; build could not be verified locally.**

- No `sorry`, `axiom`, `admit` or `native_decide` in `lean/AILabProofs/`.
- The sub-agent compared each theorem with the paper's equation and found no weakened or vacuous statement.
- The scope claims in `paper/_appendix.qmd:78-80`, `lean/README.md`, `submission/cover-letter.md` and `submission/ai-disclosure.md` match what is proved.
- Nits are in issue 19.

### 1.3 Single-firm model of record and pure-power approximation

**Grade: pass at baseline; has issues in the joint sweep (issue 4) and in one main-text claim (issue 6).**

Reproduced by direct calls (sub-agent; I re-ran the dilemma losses myself):
- Policies: X_H*, K_H*, φ*, X*, K*, X^pp and its 49% / 57% gaps.
- Values: the 2.6% and 6.9% value losses.
- Remark 3: the peaks at λ ≈ 0.13 and 0.19, and the turning points 0.024 and about 0.05.
- Tail: distances 6.46 and 4.12; five-year probabilities 0.156 / 0.371 / 0.345 / 1.795% without debt and 0.467 / 0.705 / 1.03 / 4.29% at ℓ = 0.40 under fair debt.

The code implements `eq-a-eff`, `eq-phi-star`, `eq-trigger-H`, `eq-scale-foc` and the piecewise solution as described. The pure-power approximation does not leak into any exhibit labelled exact.

### 1.4 Entry game and Proposition 3(iii) to (v)

**Grade: numbers pass against the cache; interpretation has issues (issues 1 and 7); re-solution could not be verified without running the solver.**

- Every cell of `tbl-duopoly-beliefs`, `tbl-duopoly-order`, `tbl-spread-entry` and `tbl-duopoly-leverage`, and every Proposition 3 and Remark 4 number in `paper/_model.qmd:250-272`, matches `src/ai_lab_investment/models/duopoly_equilibria.json`.
- I confirmed the baseline record directly: X_L = 0.003364, X_P = 0.008570, K_L = 0.004162, φ_L = 0.6791, L*/W = 1.0915, F/L* = 1.1039, X_F* = 0.0443, K_F = 0.1626, distance 4.80, expected follower entry 107.07 years, leader reaching its boundary before the switch 9.78%.
- The code computes X_L, X_P and W as the text defines them.
- All 45 cached cells carry `equilibrium = 1`; none is flagged failed.
- No test, fast or slow, re-solves X_L at any arrival rate other than 0.10.

### 1.5 Dario's dilemma

**Grade: single-firm numbers pass; interpretation has issues (issues 2 and 3).**

- I re-ran `SingleFirmMismatch` at baseline: losses 32.46% / 1.32% / 13.25% at beliefs 0.02 / 0.18 / 0.50.
- The sub-agents reproduced 4.33%, 1.03%, 40.6%, the decomposition (24.2 + 8.4; 7.8 + 3.9 + 1.5), all of `tbl-dilemma` and `tbl-dilemma-pairs`, and the reference-demand sensitivity.
- Duopoly cells (47.8 / 1.75 / 31.75%; 0.84% / 8.67%) match `duopoly_dilemma.json`; they were not re-solved.
- The ratios quoted in the text follow from the cells (25, 27, 1.5, eleven, nine, five).

### 1.6 Calibration, robustness and credit

**Grade: cells pass; framing has issues (issues 5, 20, 21).**

The Appendix C to H sub-agent recomputed and matched:
- the (A2) window and every cell of `tbl-elasticities`;
- the one-at-a-time and joint sweep counts (2,179 outside, 7 unsolved, 1,910 solved, 99.2%);
- the Sobol draws (seed 182, regenerated and matched to 5e-9);
- `tbl-stated-beliefs`, the implied-belief bands, and the dollar illustration (monetary unit about \$27T, follower outlay about \$1.8T);
- every cell of `tbl-credit-spread` and `tbl-credit-pd`, and the 12-times and 23-times operating-cost ratios (I checked the last two by hand: 11.9 and 23.1).

### 1.7 Code quality, caches and tests

**Grade: has issues (issues 4, 9, 22).** The path from parameters to baseline numbers is clean. The problems are a bound-clamped optimizer that matters only in the joint sweep, cache records with no parameter fingerprint, and the absence of any mechanical tie between the numbers typed into the `.qmd` files and the code.

## Part 2: paper review

### 2.1 Content

**Motivation and contribution.** The allocation margin is a real contribution: a decision that trades current revenue against the value of surviving to a later regime, priced jointly with the stopping decision. The closed-form φ* and the φ̲ and φ̃ thresholds are clean and robust. The paper is unusually candid about what is numerical and what is selected.

**The weak point is the duopoly block** (issues 1, 7, 8). The equilibrium has one small firm investing before the switch and a rival that enters about 107 years later at 39 times the capacity. That is far from the motivating facts in the first paragraph of `paper/_introduction.qmd`, where several firms commit very large capital at the same time. The paper says the magnitude is "not a robust prediction" (`paper/_model.qmd:272`), which is honest, but a referee will ask what the duopoly then explains.

**Descriptive versus causal discipline.** Good. The archetype exercise is consistently described as a scenario map with assigned allocations, and leverage as a stress-test parameter.

**Abstract.** It stands alone and its numbers are correct. It is 250 words; I could not verify the journal's limit, so check it against the Management Science submission guidelines.

**Literature.** The second-mover-advantage and war-of-attrition result is positioned only against Weeds (2002) and Fudenberg and Tirole (1985). `TO_VERIFY.md` already notes that war-of-attrition references are missing from Zotero. Hoppe (2000) on second-mover advantages in technology adoption, Huisman and Kort (2004) on adoption with future improvements, and Grenadier and Weiss (1997) or Farzin, Huisman and Kort (1998) on investment ahead of a Poisson technological arrival are the natural neighbours of an entry game in which waiting for an exogenous arrival is the alternative. None is in `paper/references.bib`.

### 2.2 Writing quality

#### Pass 1: grammar, typos, LaTeX defects

- No em-dash in any `.qmd` file. No undefined reference or citation in the compiled PDF.
- Issue 23 (stale cross-reference), issue 24 (house-rule wording slips) and issue 25 (one overfull table) are the defects found.

#### Pass 2: flow and consistency

- Headline numbers agree across abstract, introduction, Section 4, tables and conclusion: 32% / 1.3% / 13%, 1.8% against 0.16%, 64%, 3.1%, 0.034, 5%.
- Caveats travel with claims almost everywhere. The exceptions are issues 3, 5, 6 and 7.
- The first contribution paragraph of the introduction (`paper/_introduction.qmd:11`) carries Proposition 3, Proposition 1's closed form and the equilibrium caveats in one block. The closed-form allocation, the paper's most robust result, is the sixth sentence of that paragraph. Consider leading with it.

#### Pass 3: notation

- F denotes the option values F_L and F_H in `paper/_model.qmd:68-86` and the follower's value F(X) from line 236.
- L denotes the regime, the leader subscript and the leader's value L(X).
- Δ is r − μ_L + λ in `eq-phi-tilde` and ΔV is the value loss in `paper/_valuation.qmd:17`.
- κ is the cost-scale factor in Internet Appendix C (`paper/_appendix.qmd:846`) and the late-training effectiveness in Appendix E (line 1000).
- h is the news size in Corollary 1 and the capacity objective in the proof of Proposition 1.
- `tbl-notation` has no row for φ̲ or φ̃.
- None of these causes an error. Renaming the follower's value (for example Φ_F) and the loss (for example ℒoss or D) would remove the two collisions a reader meets in the main text.

### 2.3 Overstated claims

Issues 1, 2, 5, 6 and 16 are overstatement findings and are listed in the summary. Elsewhere the calibration of claims is careful; I found no sentence asserting estimation, identification or uniqueness.

### 2.4 Figures

**`fig-competition-effect` (`paper/figures/fig_competition_effect.pdf`): has issues (issue 26).** The solid single-firm line stops near λ = 0.054 while the grey region starts at 0.073, so the figure shows a gap in which a finite trigger exists but nothing is drawn. Otherwise markers, band and legend match the caption and the cache.

**`fig-investment-dilemma` (`paper/figures/fig_investment_dilemma.pdf`): pass with notes (issue 27).** The caption's grids (121 beliefs, thirteen duopoly beliefs) match the producer. The "eleven beliefs" of Numerical Finding 1 is the grid of `tbl-dilemma`, not a contradiction, but the Finding's sentence mentions only that grid.

**Appendix figures.** The sub-agents traced `fig-option-value`, `fig-comparative-statics`, `fig-growth-decomposition`, `fig-credit-risk`, `fig-lambda-option-value` and `fig-default-boundaries` to `src/ai_lab_investment/figures/paper.py` and found captions consistent with producers, apart from the label defects in issue 28. `paper/generate_figures.py` contains no model computation. Three figure files are unreferenced in the paper but used by the slides and documented as such.

### 2.5 Tables

- Cells match producers throughout (Sections 1.4 to 1.6). Additivity and monotonicity claims match cells.
- Only `tbl-archetypes` and `tbl-stated-beliefs` are checked verbatim against generated bodies by a test. Every other table is typed by hand (issue 9).
- `tbl-beliefs` has a 23.7pt overfull row (issue 25).
- `tbl-parameters` status labels are inconsistent with the calibration text (issue 21).

### 2.6 Robustness

Do the headline conclusions survive the shipped alternative cuts?
- **Ordering φ̲ < φ̃ < φ*:** yes. 12 of 12 one-at-a-time, 99.2% of solved joint draws, and 98.9% of all 4,096 draws when the closed forms are evaluated without the (A2) filter (issue 5).
- **Pessimist loses more for equal errors in λ:** yes, in every solved joint draw. For proportional errors at a factor of 1.8: 95.8%. The expected-years ranking holds in 71.9%. The appendix says so.
- **First investment before the switch, below the single firm's trigger:** 48 of 64 joint duopoly draws (75%); all no-deviation checks hold in 47 of 59. The main text states the result "at baseline" and does not give these counts (issue 10).
- **Contest form:** under the arithmetic-mean benchmark there is no post-switch race and the equilibrium of Proposition 3(iii) is not reproduced. The paper states this (`paper/_model.qmd:176`).
- **Continuation W:** not robust to an even-odds assignment of the post-switch leader (issue 1).

### 2.7 Journal fit

The ladder in `submission/README.md` (Management Science, then JFQA, then Review of Finance) is reasonable in order. My assessment:
- **For:** a new allocation margin with closed forms, an unusually transparent treatment of what is analytical and what is numerical, a replication and proof package well above the norm.
- **Against:** the central strategic result is one numerically verified equilibrium under two selections, with a continuation assumption on which existence turns; the calibration is assigned, not estimated; and most quantitative statements are at a single parameter point inside a narrow admissible window (53% of joint draws fall outside (A2)).
- **Recommendation:** Management Science is a fair first attempt, with meaningful desk-rejection risk on the duopoly block. The paper would be a stronger submission if the single-firm allocation, faith-based survival and the dilemma were the stated core and the entry game were presented as a numerical extension (issue 7). JFQA is the more natural home for the paper as it stands.

## Summary of issues

### Critical

None.

### Major

**1. The pre-switch entry result turns on the selection of the continuation value W, and the sensitivity that matters is not reported.** Grade: has issues.
- Where: `paper/_model.qmd:240` (definition of W), `:258` ("leading at X_L is worth 1.09 times the value of mutual waiting"), `:264` (third caveat), `:268` ("Competition is thus what brings investment forward of the switch at baseline"); `paper/_appendix.qmd:523` (*Mutual waiting*).
- What the paper does: W gives each firm the follower's value in the post-switch race, the payoff of the symmetric Fudenberg and Tirole equilibrium. That is a defensible convention.
- Why it matters: existence of X_L needs L* > W, and the margin is 9.15% at baseline (cache `lead_over_wait = 1.0915`) and 4.5% at λ = 0.50. X_L = 0.0034 is nine times the post-switch rent-equalization trigger 0.00037, so a switch almost always finds demand in the region where the two standard conventions (follower's value, or an even chance of leading as in Grenadier and in Weeds) differ most.
- Evidence: a sub-agent evaluated L*, W and the post-switch leader's value on the cached baseline game. L*/W_lead is 0.76 at X_L, and L* over the even-odds average is 0.90 at X_L and 0.95 at X_P, rising above one only near 9 X_L. The implied critical probability of leading the post-switch race is about 0.21. I did not re-run this eight-minute computation; it is consistent with the cache fields `lead_over_wait = 1.0915` and `X_L_roles_kept = inf` for λ ≥ 0.075.
- Related: the paper selects the asymmetric pure-strategy equilibrium before the switch and the symmetric rent-dissipating one after it. The only W sensitivity reported (dropping the option to stop, at most 0.36%) is not the relevant perturbation.
- Fix: report L*/W under W_p = W + p(W_lead − W) for p in {0, 0.25, 0.5} and the critical p, in Proposition 3(iii) or `tbl-domains`. Reword line 268 and the abstract's "because waiting leads to a post-switch race that competes away the rent from leading" to carry "under the rent-dissipating continuation". Qualify "X_P is an upper bound" the same way.

**2. Dilemma losses are scaled by total firm value, of which the pre-switch investment option is 7.1%; the mistaken firms do worse than a firm that never invests before the switch.** Grade: has issues (interpretation; the numbers are correct).
- Where: `paper/_valuation.qmd:15-23` (definition and Numerical Finding 1), abstract, `paper/_introduction.qmd:15`, `paper/_conclusion.qmd:7`.
- Evidence (my run of `SingleFirmMismatch` at baseline): V(λ_true, λ_true) = 0.004277 at X_0 = X*/2, and the value of never investing before the switch is 0.003975, so the pre-switch option is 7.1% of value. The losses at beliefs 0.02 / 0.18 / 0.50 are 4.6 / 0.19 / 1.9 times that premium. The code already returns this as `premium_loss_pct` (`src/ai_lab_investment/models/belief_mismatch.py:359`); the paper does not report it.
- Why it matters: 93% of the informed firm's value at X_0 is the claim on the post-switch policy. A mistaken firm loses 32% or 13% because its single irreversible investment forfeits that claim, not only because its allocation is wrong. "A mistaken belief costs value mainly through the training allocation" is true of the decomposition as constructed, but the size of the loss is a consequence of the one-lump technology, which the paper elsewhere flags as its sharpest simplification.
- The same applies to the pure-power rule: its 2.6% loss exceeds the whole premium of the exact policy at its reference demand, so "small in value" (`paper/_model.qmd:126`) is generous.
- Fix: report the premium share beside the losses and say that the pessimist's and the far optimist's losses exceed it. Add one sentence tying the magnitude to the single-lump assumption. Consider reporting `premium_loss_pct` as a second column in `tbl-dilemma`.

**3. The mistaken leader's 48% loss, and the ratios 27 and 1.5 built on it, rest on a policy at the lower bound of the φ search.** Grade: has issues.
- Where: `paper/_valuation.qmd:33`; `paper/_appendix.qmd:360` (`tbl-dilemma-pairs`), `:389` (`tbl-dilemma-tail`).
- Evidence (my read of `src/ai_lab_investment/models/duopoly_dilemma.json`): the λ_invest = 0.02 policy has `phi = 0.0100000000212`, the bound enforced at `src/ai_lab_investment/models/preemption_exact.py:1076`, and `phi_pre_switch = 0.0001`, the bound at `:707`. Allocation is 44.0 of the 47.8 points. The neighbouring belief 0.03 has φ = 0.185 and a loss of 24.8%.
- With 2α < 1 the marginal value of the first unit of training is unbounded, so the believed optimum cannot sit exactly at a bound: it is in (0, 0.01), or the search missed an interior optimum.
- The caveat appears only in the note to `tbl-duopoly-dilemma` in Internet Appendix E.
- Fix: re-solve that cell with the bound lowered and a multi-start, and report whether 47.8% moves. Otherwise carry the caveat to the main text and the two Appendix A tables, or quote the leader's ratio at a belief with an interior policy. Could not be verified without running the solver.

**4. In the joint sweep, the post-switch capacity is clamped at an optimizer bound in 46 of the 1,910 solved draws, and the "thirteen orders of magnitude" statement is set by the search window.** Grade: has issues.
- Where: `src/ai_lab_investment/models/base_model.py:227` (`bounds=(-15, 15)` in log K, no convergence or bound check); `src/ai_lab_investment/models/piecewise_option.py:87` (`_LOG_K_GRID` upper end 15); `paper/_valuation.qmd:7` ("K* covers almost thirteen orders of magnitude across the solved joint draws"); `tbl-joint-sweep`; `tests/test_robustness.py:433` (pins `q100/q0 > 1e12`).
- Evidence (my read of `src/ai_lab_investment/models/robustness_joint.csv`): 46 solved rows have K_H = 3.059e-07 = e^-15 exactly; one row has K* = 3,269,016 = e^15. The cached K* span is 12.86 orders; the search window is 13.03 orders.
- The sub-agent's direct call at one such draw found the closed form `eq-K-H` gives 3.4e-10 with a higher objective, so the returned point is not the maximum, and everything pre-switch in those draws is built on it. It reports that the lower end of the factor-five ratio range (1.13) and the maxima of the factor-1.8 and horizon ratios come from clamped draws; medians and the qualitative statements are unaffected. I did not re-derive those ranges.
- Fix: compute K_H* and X_H* from the closed forms (keep the optimizer as a cross-check), fail or flag any optimum within tolerance of a bound, regenerate the joint sweep, and restate the affected ranges and the "thirteen orders" sentence.

**5. The allocation thresholds are said not to require (A2), but their reported ranges and counts are conditioned on (A2) and on solver success.** Grade: has issues.
- Where: `paper/_valuation.qmd:7`; Internet Appendix E one-at-a-time paragraph and `tbl-joint-sweep`.
- Evidence: the text gives φ* ∈ [0.59, 0.79] over "the twelve draws that are solved". The closed form at r = 0.09 gives φ* = 0.88 and at r = 0.15 gives 0.54 (my arithmetic); both are ±25% draws excluded only because (A2) fails. Over all 18 draws the sub-agent finds φ* ∈ [0.54, 0.88], φ̲ ∈ [0.08, 0.28], φ̃ ∈ [0.19, 0.45], with the ordering holding in 18 of 18, and in 4,049 of 4,096 joint draws (98.9%).
- The current sentence both understates the range and reports a less general robustness count than is available.
- Fix: report the three closed-form objects over all draws and keep the (A2)-conditional counts for triggers and capacities.

**6. "Waiting is worth about 2% more" is measured at an unstated, low reference demand.** Grade: has issues.
- Where: `paper/_model.qmd:116` ("The amounts at stake are modest"); source `paper/_appendix.qmd:653` (1.741e-3 against 1.703e-3 at X_0 = X^pp/2).
- Evidence: X^pp/2 is about X*/4. The sub-agent computes the gap as 2.2% at X*/4, 6.4% at X*/2 (the paper's own reference demand for the dilemma), 12.4% at 3X*/4 and 20.7% at X*. No test pins the ratio.
- Fix: state the demand level and give the range, or drop "modest".

**7. Proposition 3 packages numerical findings as parts of a proposition, and three of its verification claims are narrower than they read.** Grade: has issues.
- Where: `paper/_model.qmd:248-266`; `paper/_appendix.qmd:311`, `:479`, `:527`, `:588`.
- Parts (iii) to (v) are labelled "Numerical finding" inside a Proposition, while the paper's own convention (`paper/AGENTS.md`, `tbl-result-taxonomy`) reserves propositions for analytical results and uses "Numerical Finding" for the dilemma. A referee will read the label, not the parenthesis.
- The strategies are not an equilibrium of subgames starting above X_P. The appendix says so (`paper/_appendix.qmd:311`); the main text's list of what is not established (`paper/_model.qmd:264`) does not, although the scan it cites runs to ten times X*, well above X_P.
- "The no-deviation conditions hold in every leveraged cell solved" (Remark 4) and "and under leverage" (`tbl-domains`) carry no qualifier for the two fair-debt cells at λ = 0.05, where X_L and X_P are located on fixed 7-point and 5-point scans (disclosed only in the `tbl-spread-entry` note).
- The follower's best response after the leader's entry is checked by a linear complementarity solve at baseline only, in the game without the option to stop; Proposition 3(iii) lists it with the grid-wide checks.
- "A linear complementarity solve between them" (`paper/_model.qmd:264`) works on a spline of the same scanned values, so it removes the threshold-shape assumption but adds no information about L* between scan points.
- Fix: keep (i) and (ii) as Proposition 3 and move (iii) to (v) to a "Numerical Finding 2"; add the subgame caveat as a fourth item at line 264; qualify Remark 4 and the `tbl-domains` row; say "at baseline" for the follower's check; reword the LCP clause as the appendix already does.

**8. The duopoly equilibrium is far from the facts that motivate the paper.** Grade: has issues (content).
- Where: `paper/_introduction.qmd:3` against `paper/_model.qmd:272`.
- The introduction motivates the paper with several firms committing hundreds of billions at once. The equilibrium has one small entrant before the switch and a rival that enters about 107 years later at 39 times the capacity, and under the arithmetic-mean contest the structure does not survive.
- The paper is candid that the magnitude is not robust, but it does not say what feature of the data the duopoly is meant to explain once the scale asymmetry is set aside.
- Fix: state plainly in the introduction that the entry game speaks to whether a first pre-switch investment occurs, not to the observed simultaneous build-out, and that explaining simultaneous investment would need expansion after entry or more than one pre-switch entrant. Consider whether the first contribution should lead with the allocation result (Section 2.2, pass 2).

**9. No mechanical link ties the numbers typed into the paper to the code, the caches carry no parameter fingerprint, and CI never re-solves an equilibrium.** Grade: has issues (reproducibility).
- Where: `pyproject.toml:71` (`addopts = "-m 'not slow'"`); `.github/workflows/ci.yml`; `src/ai_lab_investment/models/duopoly.py:241-261` (`cached_equilibrium` keyed on λ, scale, leverage, debt only); `paper/_variables.yml` (unused for model numbers).
- Only `tbl-archetypes`, `tbl-stated-beliefs` and the front matter are checked against the `.qmd` text by tests. Every other number is paper to test pin by hand, and for the duopoly, test pin to cache; the cache-to-code link is in ten slow tests deselected by default, at baseline only.
- The fair-debt X_P cells are described as re-solved "on a bracket of ±3%" (`paper/_appendix.qmd:588`); the sub-agent found no committed code for that step, so `just duopoly-grid-fresh` would not follow the cache's provenance.
- I found no evidence of staleness: the cache was last written after the last solver change, and rent-equalization residuals are at most 3e-5 in all 45 cells (sub-agent).
- Fix: generate table bodies and a numbers file from the caches and assert verbatim inclusion, as is done for `tbl-archetypes`; store a parameter fingerprint and commit hash in each record; commit the bracket step; add a scheduled CI job for `just test-slow` and one slow test at a non-baseline λ.

### Minor

**10. The main text gives no robustness counts for the entry result.** `paper/_model.qmd:268`, `paper/_valuation.qmd:7`. The result is stated "at baseline"; the joint duopoly subsample (first investment below X* in 48 of 64 draws, all checks in 47 of 59) is only in Internet Appendix E. Fix: one clause with the counts.

**11. Proposition 1's single firm is solved without the shutdown option that Section 4 then prices.** `paper/_model.qmd:102`, `paper/_valuation.qmd:37`. The appendix reports the option is 0.14% of entry NPV at the precommitted-scale policy (`paper/_appendix.qmd:458`), so the effect is small. Fix: one clause in Section 2.3 or `tbl-conventions`.

**12. Time-denominated statements are computed under certainty-equivalent drifts.** `paper/_model.qmd:272` (107 years, 0.4%, 9.8%), `paper/_valuation.qmd:27`. The caveat appears in `paper/_valuation.qmd:37` and `paper/_discussion.qmd:28` but not beside the follower's hitting times. With μ_L = 0.01 and σ = 0.25 the log drift before the switch is negative, which is why the leader reaches its boundary with probability one if the switch never comes (cache `leader_default_no_switch = 1.0`). Fix: add "under the risk-adjusted drift" at line 272.

**13. The "eleven beliefs" grid in Numerical Finding 1 omits the other two grids.** `paper/_valuation.qmd:21`. The duopoly numbers use thirteen beliefs and the figure 121. Fix: name the three grids or point to `tbl-result-taxonomy`.

**14. Proposition 1(ii), "if demand is already at or above X_H*, it invests at once", is not proved.** `paper/_model.qmd:100`, `paper/_appendix.qmd:92-103`. Steps 1 to 4 maximize the option coefficient for a start below the trigger. The sub-agent confirmed the claim numerically at baseline. Proposition 3(i) carries the qualifier "checked with a linear complementarity problem and not proved" for the identical point. Fix: add the short argument or the same qualifier, and adjust the `tbl-result-taxonomy` row.

**15. Proof of Proposition 2(iii): the common-allocation sentence is wrong for a unilateral change in φ_i.** `paper/_appendix.qmd:246`, `tbl-result-taxonomy` at `:407`. Shares are constant in φ_i only if the rival's φ_j moves with it; against a rival at φ_j = 0.5 with equal capacity the maximizer is 0.752, not φ* (sub-agent). Fix: "for the single firm, or against a rival at φ*", and mark single-peakedness in the duopoly as computational.

**16. "Gives up most of what an installed firm is worth" is overstated.** `paper/_valuation.qmd:23`, `paper/_appendix.qmd:373`. At φ = 0.138 under the true rate, A_eff is 82% of its maximum and the post-switch term 52% of its value at φ* (sub-agent). Fix: "forgoes about half of the post-switch term".

**17. Coupled-boundary coefficient C_2 is singular inside the λ grid.** `paper/_appendix.qmd:188`, `:643`; `src/ai_lab_investment/models/duopoly.py:920-928`. Q_L(β_H⁻) vanishes at λ = 0.1236 at baseline and C_2 changes sign there, so "positive because C_2 < 0 at calibration values" is baseline-specific. The product that enters the boundary stays finite (sub-agent). Fix: state the result in terms of the product and guard the division.

**18. Small proof and statement nits.**
- `paper/_appendix.qmd:174`: "understates ... by 19%" is the exact-over-approximate ratio at a re-optimized trigger; at the approximate policy the understatement is 15%.
- `paper/_appendix.qmd:103`: "Both limits require δ > 0"; only the K → 0 limit does.
- `paper/_appendix.qmd:256`: Corollary 1(ii) allows h up to Δ; "bad news of size h" needs h ≤ λ.
- `paper/_model.qmd:212`: the "mild regularity condition" has no stated range; it holds on the whole grid and fails only for λ ≥ 1.81 at baseline.
- `paper/_appendix.qmd:377`: for the other true rates "the pairs built in the same way" hides that the level error is ±0.8 λ_true and the horizon errors are 8.9 and 2.2 years.
- `paper/_model.qmd:130`: φ*(λ) crosses φ̲ at λ = 0.0242 (my arithmetic); "0.025" is a loose rounding, and the turning points are read at one demand level (X = 0.002) that the sentence does not state.
- `paper/_model.qmd:258`: "0.31 at λ = 0.03, 0.39 at baseline and 0.97 at λ = 0.50" suggests a monotone path; the cache has 0.51 at λ = 0.05.
- `paper/_appendix.qmd:590`: the spread difference is said to be largest at low arrival rates; in the cache it peaks at λ = 0.10.

**19. Lean nits.** `.github/workflows/ci.yml:80-92` prints axioms for six theorems without asserting; `net_threshold_phi` restates `faith_threshold` and its docstring asserts φ̃ > φ̲, which no theorem proves; the closed form of m is not formalized. None affects a paper claim.

**20. Calibration sourcing and one overstated sentence.**
- `paper/_appendix.qmd:748`: cloud growth of 37 to 82% "is consistent with a much lower μ_H once the risk premium embedded in r is netted out". No plausible risk premium reconciles those figures with μ_H = 0.06; the argument is that current growth is transitory and μ_H is a perpetual certainty-equivalent drift below r.
- `paper/_appendix.qmd:746`: the `tbl-sources` caption promises URLs in footnotes; many dated figures at `:750`, `:758`, `:787` have neither a key nor a footnote. All are after mid-2026 and could not be verified. The credit-market passage at `:758` feeds no number and could be cut.
- `paper/references.bib`: `amodei2026dwarkesh` carries an annotation in `howpublished` that will print in the reference list.
- `paper/_calibration.qmd:17`: "roughly a factor of two for each archetype"; the ratios are 1.64 to 1.95.

**21. `tbl-parameters` labels.** `paper/_appendix.qmd:22-38`. δ is "Chosen" while `paper/_calibration.qmd:9` calls its level a normalization; μ_L and μ_H list empirical-sounding targets while the text says they are not observed growth; b = 0.30 is "Standard" with no citation. `tbl-notation` lacks φ̲ and φ̃.

**22. Silent fallbacks and code comments.**
- `src/ai_lab_investment/models/piecewise_option.py:471-479` (returns the unpolished root silently), `:254-255` (no bracket is indistinguishable from "never invests").
- The sweep's "waits" classification is the unproved waiting-margin criterion itself, not a per-draw solve.
- The X_P scan's realized upper end is not recorded.
- `src/ai_lab_investment/calibration/data.py:220` and `src/ai_lab_investment/models/parameters.py:62` still say α is "calibrated from" scaling-law exponents.
- `pyproject.toml:4` still describes a template repository.
- None bites at baseline.

**23. Stale cross-reference.** `paper/_appendix.qmd:698`: "which is why @fig-competition-effect plots σ ∈ [0.20, 0.30]". That figure plots triggers against λ; the σ panel is in `fig-comparative-statics`, on [0.20, 0.32].

**24. House-rule wording slips** (rules in `paper/AGENTS.md`).
- "the monopoly case" at `paper/_valuation.qmd:33`; "installed monopolist" at `paper/_appendix.qmd:527`, `:643`, `:1124`; "leader-monopolist" at `:505`.
- Module names in prose at `paper/_appendix.qmd:645`, `:852`, `:872`, `:971`.
- "the code repository" at `:505` and `:645`, where the rule asks for "the replication package".

**25. Overfull table row.** `tbl-beliefs` (compiled `index.tex` line 5466) is 23.7pt too wide; the other overfull boxes are under 8pt. Text page 103 contains only floats.

**26. `fig-competition-effect` gap.** `src/ai_lab_investment/figures/paper.py:530` (`top = 0.05` masks solved points) and `:566` (shading start hard-coded at 0.0729); caption at `paper/_model.qmd:270`. Fix: let the line run off the axis or say in the caption that the trigger exceeds the plotted range between about 0.054 and 0.073; compute the threshold.

**27. `fig-investment-dilemma` notes.** `paper/_valuation.qmd:29`. The factor-1.8 pair quoted in the Finding has no marker although the caption says "the matched pairs"; the kink near 0.046, where the mistaken firm switches to immediate investment, is not explained; panel (b) joins points across the follower's role changes; the image has a large empty band above the bottom legend.

**28. Figure labels.** `src/ai_lab_investment/figures/paper.py:309` (legend "faith threshold φ" lacks the underbar); `:410`, `:474`, `:477`, `:674` (axis "Leverage ℓ (D/I)", while the paper defines ℓ = P/I(K)); the `fig-option-value` caption omits δ and c.

**29. Replication README and the blind submission.** `submission/replication/README.md:34-38`, `:58` name the public repository and SSRN. `submission/cover-letter.md:17` shows the public posting is a known, deliberate choice, so this is a consistency check, not a defect: confirm the journal's policy accepts a referee package that identifies the repository.

**30. `REVIEW_INSTRUCTIONS.md` is stale** (see the top of this report). Fix: regenerate or delete.

## Overall recommendation

Revise before submitting; the revisions are bounded. The algebra, the proofs, the Lean scope and the baseline numbers are in good order. What needs work before a Management Science referee sees it:
1. Report how the entry result depends on the post-switch continuation (issue 1), and move the numerical parts of Proposition 3 out of the proposition (issue 7).
2. Report the dilemma losses against the pre-switch premium and tie their size to the single-lump assumption (issue 2).
3. Resolve the bound-constrained cell behind the leader's 48% (issue 3) and the clamped draws in the joint sweep (issue 4).
4. Fix the two framing sentences in issues 5 and 6.

Issues 3 and 4 need solver runs that I could not perform. The rest are text changes.
