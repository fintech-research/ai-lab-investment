# Consolidated review report, round 2026-11-30

Inputs: `review_report_gpt-6.2-astra.md` (Astra, 15 numbered items: 3 major, 6 minor, 6 pass) and `review_report_claude-fable-5.2.md` (Fable, 30 issues: 9 major, 21 minor). Both reviewed commit 75a6682 (main after the #171 revision) independently and statically. Neither re-solved a duopoly equilibrium or built the Lean package locally.

## How to read this

Comments are ordered by agreement first (raised by both reports), then by severity. Each has an ID (C1, C2, ...), the reports that raised it, my own assessment of the merit after checking the paper and the code, and suggested actions. "Verified" means I checked the claim against the source in this pass; "reported" means I rely on the reviewer's computation and did not repeat it.

## Overall picture

The two reports agree on the essentials. Neither found an error in a closed form, a proof identity, a Lean statement or a baseline number. Both reproduced φ* = 0.701, the baseline entry record (X_L = 0.003364, leading worth 1.0915 times mutual waiting, following worth 1.104 times leading), and the single-firm and duopoly dilemma cells. Both compiled the paper with no undefined reference or citation. Both recommend revising before submission, and the revisions they ask for concern how the duopoly and dilemma results are read, plus two places where reported numbers depend on solver bounds. Almost nothing they ask for needs new theory. C1, C4, C8 and C9 need short solver runs; the rest are text or code changes.

The reviewers disagree on framing (C23). Fable would make the single-firm allocation the core and present the entry game as a numerical extension. Astra would lead with the strategic comparison once it is controlled for exit rights (C3).

## Quick index

| ID | Topic | Raised by | My priority |
|---|---|---|---|
| C1 | Mistaken leader's 48% loss sits at the φ = 0.01 search floor | both | High |
| C2 | Report the allocation thresholds over all 4,096 draws, not only (A2)-solved ones | both | Medium (easy) |
| C3 | Single firm and duopoly differ in shutdown rights, which confounds "competition brings investment forward" | both | Medium |
| C4 | Entry at X_L depends on the post-switch continuation W | Fable (major); Astra (flagged as a qualification to keep) | High |
| C5 | Replication package does not contain the numerical code the appendix points to | both | High (cheap) |
| C6 | Five-year boundary probabilities: event definition and measure | both | Medium |
| C7 | `REVIEW_INSTRUCTIONS.md` is stale | both | Low |
| C8 | Joint sweep: K_H clamped at the optimizer bound in 46 draws | Fable | High |
| C9 | Dilemma losses exceed the whole pre-switch option premium | Fable | Medium |
| C10 | Duopoly dilemma imposes the follower's waiting rule during the leader's optimization | Astra | Medium |
| C11 | Proposition 3(iii) to (v) are numerical findings inside a proposition; verification scope | Fable | Medium |
| C12 | "Waiting is worth about 2% more" holds at an unstated low demand | Fable | Medium (easy) |
| C13 | Duopoly equilibrium versus the motivating facts | Fable | Medium |
| C14 | Prose numbers typed by hand; caches have no fingerprint; CI never re-solves | Fable | Medium |
| C15 | Robustness counts for the entry result are missing from the main text | Fable | Low |
| C16 | Overstated or imprecise sentences in the valuation and proof text | Fable | Low |
| C17 | Wording: demand thresholds called dates; recovery; discounting convention | Astra | Low |
| C18 | Proof and statement nits | Fable | Low |
| C19 | Figures: stale cross-reference, plotting gap, labels | Fable | Low |
| C20 | Calibration sourcing and `tbl-parameters` labels | Fable | Low |
| C21 | House-rule wording slips and an overfull table | Fable | Low |
| C22 | Code hygiene and Lean nits | Fable | Low |
| C23 | Literature and framing for the target journal | both (they disagree) | Discuss |

## Comments raised by both reports

### C1. The mistaken leader's 48% loss uses a training fraction at the lower bound of the search

**What.** In the duopoly Dario's dilemma, the mistaken leader with belief 0.02 has `phi = 0.01000000002` in `src/ai_lab_investment/models/duopoly_dilemma.json:12` and `phi_pre_switch = 0.0001`. The search excludes φ ≤ 0.01 (`src/ai_lab_investment/models/preemption_exact.py:1076`, `if ... not (0.01 < phi < 0.99): return _PENALTY`). The caveat appears only in the note to `tbl-duopoly-dilemma` (`paper/_appendix.qmd:1030`, "the training fraction at λ_invest = 0.02 is the lower bound of the search"). It does not travel with the 48% loss, or with the "twenty-seven times" and "1.5 times" ratios, in `paper/_valuation.qmd:33` or in `tbl-dilemma-pairs` and `tbl-dilemma-tail`.

**Raised by.** Astra (5, minor), Fable (3, major).

**Assessment. Valid; verified.** Fable also notes that allocation accounts for 44.0 of the 47.8 points, and that the neighbouring belief 0.03 has an interior φ = 0.185 and a loss of 24.8% (reported). Fable's argument that the true optimum cannot sit exactly at the bound (unbounded marginal value of the first unit of training when 2α < 1) is sound. So either the believed optimum lies in (0, 0.01) or the search missed an interior optimum. The direction of the bias is unknown, so the headline duopoly magnitude is not yet established. It is one cell, and it can be fixed with one solve.

**Actions.**
1. Re-solve that cell with the floor lowered (for example 1e-4) and a multi-start over φ, and report whether 47.8% moves.
2. If it moves materially, re-quote the ratios. If it does not, keep the numbers and add "the policy is at the search floor; lowering it changes the loss by less than x" to the table note.
3. Whatever the result, carry a short qualifier to `paper/_valuation.qmd:33`, or quote the leader's ratio at a belief with an interior policy.

### C2. The allocation thresholds "do not require (A2)", but their ranges and counts are conditioned on it

**What.** `paper/_valuation.qmd:7` says φ*, φ̲ and φ̃ do not require (A2), then reports their ±25% ranges over "the twelve draws that are solved" and the ordering over the 1,910 solved joint draws (99.2%). Draws are excluded because (A2) fails, which is irrelevant to these three closed forms.

**Raised by.** Astra (14), Fable (5). They reached the same number independently: evaluated on all draws, the ordering φ̲ < φ̃ < φ* holds in **4,049 of 4,096 (98.85%)**. Fable adds that over all 18 one-at-a-time draws φ* ∈ [0.54, 0.88] (for example 0.88 at r = 0.09), against the quoted [0.59, 0.79].

**Assessment. Valid.** Two independent computations agree, and the claim follows from the code (`src/ai_lab_investment/robustness.py:562` conditions on solver success). As written, the sentence understates the range and reports a weaker robustness count than the one available. The conclusion is unchanged.

**Actions.**
1. Report the three closed-form objects and the ordering count over all draws (18 one-at-a-time; 4,096 joint). Keep the (A2)-conditional counts for triggers and capacities.
2. Add the unconditional column to `tbl-joint-sweep` and a test that pins 4,049.

### C3. The single firm and the duopoly have different shutdown rights

**What.** The single-firm benchmarks behind the existence comparison (the waiting margin of `paper/_model.qmd:112-116`, `fig-competition-effect`) carry no option to stop operating. The duopolists can stop (`paper/_model.qmd:246`), and the figure caption says "with the option to stop operating". The sentence "Competition is thus what brings investment forward of the switch" (`paper/_model.qmd:268`, also `paper/_introduction.qmd:11` and the abstract) therefore compares economies that differ in exit rights as well as in market structure.

**Raised by.** Astra (2, major), Fable (11, minor).

**Assessment. Valid in principle; probably small in practice, but the paper does not show this.** The magnitudes in the paper point to a small effect. The shutdown option is 0.14% of entry NPV at the precommitted-scale policy and 0.25% at the pure-power trigger (`paper/_appendix.qmd:458`). The single firm's waiting value exceeds the best pre-switch investment by 28% at X^pp/2 and by 8% at 10³X^pp (`paper/_appendix.qmd:653`). The waiting margin is an asymptotic criterion as demand grows, and the shutdown term vanishes in that limit. An option worth tenths of a percent should not close a gap of 8 to 28%. In the game, though, the option lowers X_P by 4.3%, so it is not negligible there. Astra is right that the cached `X_L_no_stop` (0.003395 at baseline) changes only W, not the leader's claim, so no shipped computation isolates exit rights in the headline comparison. I rate this medium rather than major because the fix is cheap and very likely confirms the claim.

**Actions.**
1. Run one baseline check: the single firm with scale chosen at the switch, with the coupled shutdown option, and report its waiting margin (or that no finite trigger appears).
2. Until then, add a clause at `paper/_model.qmd:268` saying the single-firm benchmark has no option to stop and that the option is worth 0.14% of entry NPV there. Make the figure caption say which curves include it.

### C4. The pre-switch entry result depends on the selection of the post-switch continuation W

**What.** W gives each firm the follower's value in the post-switch race (`paper/_model.qmd:240`; `paper/_appendix.qmd:523`). Existence of X_L needs L* > W, and the margin is 9.15% at baseline (`lead_over_wait = 1.0915` in the cache; verified) and about 4.5% at λ = 0.50. The paper discloses only the extreme alternative: a firm assured of leading the post-switch race would wait at every λ ≥ 0.075 (`paper/_model.qmd:264`; cache `X_L_roles_kept = inf`, verified).

**Raised by.** Fable (1, major). Astra (3) verified the same baseline ordering and passed it, but asked that "the qualification about assigned roles and the symmetric post-switch continuation" be kept, so both reports identify W as the assumption the result rests on.

**Assessment. Valid, and the most likely referee objection to the duopoly block.** The selection is standard: in the symmetric Fudenberg and Tirole equilibrium of a preemption race the rent is dissipated and each firm gets the follower's value. The weak point is consistency, not the convention itself. Before the switch the paper selects an asymmetric pure-strategy equilibrium with known roles. After the switch it selects the symmetric, rent-dissipating one. A referee can ask why roles are known in one regime and not in the other, and the answer decides existence. Fable reports that its sub-agent puts the critical probability of leading the post-switch race at about 0.21, so even odds would remove entry at X_L. I did not reproduce that number (Fable did not re-run it either; it is about an eight-minute computation). It is consistent with the cached extreme case, but treat it as unverified. Fable is also right that the only W sensitivity reported (dropping the option to stop, at most 0.36%) is not the relevant one.

**Actions.**
1. Compute L*/W_p at baseline for W_p = W + p(W_lead − W), p ∈ {0, 0.25, 0.5}, and the critical p. Report it in Proposition 3(iii) or `tbl-domains`, plus at one low and one high λ if cheap.
2. Reword `paper/_model.qmd:268` and the abstract clause "because waiting leads to a post-switch race that competes away the rent from leading" so that it carries "under the rent-dissipating continuation". Qualify "X_P is an upper bound" the same way.
3. Add one sentence justifying the mixed selection (for example, that pre-switch roles are fixed by the history of entry while no history exists at the switch), or acknowledge it as a selection.

### C5. The replication package does not contain the code the appendix points to

**What.** `paper/_appendix.qmd:507`: "The code is in the replication package." The archive recipe (`justfile:169-177`) ships the README, the equation listing, the Lean project and the four caches under `numerics/`. It ships no Python source. Separately, `submission/replication/README.md` names the public repository and SSRN, which identifies the author in a package that goes to referees.

**Raised by.** Astra (7), Fable (29, and 9 on provenance: the ±3% bracket step used for the fair-debt X_P cells is not in committed code).

**Assessment. Valid; verified (the recipe copies no `src/`).** As it stands the appendix sentence is false. Fable is right that the public posting is a deliberate choice (`submission/cover-letter.md:17`). Whether Management Science's double-blind policy accepts a referee package that names the repository has to be checked against its guidelines. The missing bracket step means `just duopoly-grid-fresh` would not reproduce the cache's provenance (reported, not checked).

**Actions.**
1. Add an anonymized snapshot of `src/`, `pyproject.toml`, `uv.lock` and the `just` recipes to the archive, or change the sentence to point to where the code is.
2. Commit the bracket step for the fair-debt X_P cells.
3. Add to `TO_VERIFY.md`: confirm the Management Science policy on a referee package that names a public repository.

### C6. Five-year boundary probabilities: what event, and under which measure

**What.** The abstract says the optimist at 0.50 is "eleven times as likely as an informed firm to reach its shutdown boundary within five years" (`paper/index.qmd:27`). The body (`paper/_valuation.qmd:27`) qualifies each probability as a first passage under the L-regime drift that ignores the switch, and so an upper bound on the pre-switch probability. The abstract does not carry the qualifier. Each clock starts at the firm's own entry. All time-denominated statements (the follower's 107 years, 0.4%, 9.8% at `paper/_model.qmd:272`) use the certainty-equivalent drifts.

**Raised by.** Astra (6, major for the abstract), Fable (12, minor).

**Assessment. Valid as wording; the number survives.** Astra inverted the rounded table probabilities and discounted by the switch hazard. The switch-adjusted probabilities are about 0.104% and 1.204%, a ratio near 11.6, so "eleven times" stands (reported). The point that matters more, which Fable raises and Astra does not, is that these are probabilities under the risk-adjusted drift and not physical probabilities. With μ_L = 0.01 and σ = 0.25 the log drift is negative. That is the only reason the leader reaches its boundary with probability one if the switch never comes. The paper notes this elsewhere (`paper/_valuation.qmd:37`, `paper/_discussion.qmd:28`), but not beside these numbers.

**Actions.**
1. In both abstracts, make the five-year claim "ignoring the switch" or "before the switch". Astra's numbers show the ratio is robust, so adding the qualifier costs nothing.
2. Add "under the risk-adjusted drift" at `paper/_model.qmd:272` and in the `tbl-dilemma-tail` note.

### C7. `REVIEW_INSTRUCTIONS.md` is stale

**Raised by.** Fable (30), Astra (in its brief: the "K* is independent of φ" description no longer matches `paper/_model.qmd:102`).

**Assessment. Valid, low stakes.** It still describes a "preemption" duopoly, "W''' > 0", and a module list without `piecewise_option.py`, `preemption_exact.py`, `preemption_levered.py` or `belief_mismatch.py`. The `paper-review` skill no longer depends on it.

**Action.** Delete it, or replace it with a pointer to `AGENTS.md` and `submission/README.md`.

## Comments raised by one report

### C8. Joint sweep: the post-switch capacity is clamped at the optimizer bound in 46 draws

**What.** `src/ai_lab_investment/models/base_model.py:227` optimizes log K over `bounds=(-15, 15)` with no check for a solution at the bound. In `src/ai_lab_investment/models/robustness_joint.csv`, 46 of the 1,910 solved rows have K_H within 4e-6 (relative) of e^-15 (verified). One row has K* at e^15. The cached K* span is 12.86 orders of magnitude, so "K* covers almost thirteen orders of magnitude" (`paper/_valuation.qmd:7`) is set by the search window. `tests/test_robustness.py:433` pins `q100/q0 > 1e12`, which locks in the artifact.

**Raised by.** Fable (4, major).

**Assessment. Valid; verified for the clamping.** I did not reproduce Fable's further claims. These are that at one such draw the closed form `eq-K-H` gives 3.4e-10 with a higher objective, and that the lower end of the factor-five ratio range (1.13) and some maxima in `tbl-joint-sweep` come from clamped draws. They are plausible, because a pre-switch solution built on a non-optimal K_H is wrong in those draws. Medians and the qualitative statements should be unaffected, since 46 is 2.4% of the solved draws.

**Actions.**
1. Compute K_H* and X_H* from the closed forms (`eq-K-H`, `eq-trigger-H`) and keep the optimizer as a cross-check. Raise or flag any optimum within tolerance of a bound.
2. Regenerate the joint sweep (`just sweep-joint-grid`), restate the affected ranges, and either rewrite the "thirteen orders" sentence or report it as a lower bound.
3. Replace the `> 1e12` pin with one on the new value.

### C9. The dilemma losses exceed the whole value of the option to invest before the switch

**What.** Losses are reported as a share of total firm value at X_0 = X*/2 (`paper/_valuation.qmd:15-21`). Fable's run of `SingleFirmMismatch` gives V = 0.004277 at X_0 and a value of 0.003975 for never investing before the switch. The pre-switch option is therefore 7.1% of value, and the 32%, 1.3% and 13% losses are 4.6, 0.19 and 1.9 times it. The code already returns this ratio as `premium_loss_pct` (`src/ai_lab_investment/models/belief_mismatch.py:360`, verified to exist); the paper does not report it.

**Raised by.** Fable (2, major).

**Assessment. Valid and important for interpretation; the numbers are correct.** The pessimist and the far optimist do worse than a firm that simply waits for the switch. Their single irreversible lump of capacity locks in a bad allocation and forfeits the claim on the post-switch policy, which is 93% of the informed firm's value. So "a mistaken belief costs value mainly through the training allocation" is true of the decomposition, but the size of the loss is a product of the one-lump technology, which the paper itself calls its sharpest simplification (`paper/_model.qmd:116`). A referee who computes the premium will read the 32% differently. I did not re-run the 7.1% myself. The field exists and Fable reports running it directly.

**Actions.**
1. Report the premium share next to the losses, and add `premium_loss_pct` as a column in `tbl-dilemma`.
2. Add one sentence tying the size of the losses to the single-lump assumption, and noting that the pessimist's and far optimist's losses exceed the value of the option to invest early.
3. The same logic applies to "small in value" for the pure-power rule (`paper/_model.qmd:126`): its 2.6% loss is about a third of the 7.1% premium. Consider "modest relative to firm value".

### C10. Duopoly dilemma: the follower's waiting rule is imposed during the mistaken leader's optimization

**What.** The mistaken leader optimizes in `_rival_waits_game` (`src/ai_lab_investment/models/belief_mismatch.py:562-580`), where the follower never enters before the switch, for every candidate policy. The informed follower's response is checked only at the chosen policy ("Rival's margin" in `tbl-duopoly-dilemma`). `paper/_appendix.qmd:1006` calls this a best response.

**Raised by.** Astra (4, major).

**Assessment. Valid in logic, likely fixable with an argument rather than a computation.** A deviation the leader considers could, in principle, induce the follower to enter before the switch. If so, the leader's ranking over deviations is computed against the wrong rival. A one-paragraph bound probably settles it. The leader's revenue is lower at every date at which the follower is installed, and operating costs and outlay are unchanged, so its value is pointwise no higher when the follower enters earlier. The constrained maximum is then an upper bound on every deviation's true value, with equality at the chosen action, where the check shows the follower waits. That is the argument Astra asks for. It needs care with the leader's stopping option, which also depends on the rival's capacity.

**Actions.**
1. Add the bound argument to `paper/_appendix.qmd:1006` (and check it against the stopping option).
2. If the argument does not go through, use Astra's wording: "policy valuation against a rival whose post-entry waiting rule is imposed during optimization".

### C11. Proposition 3 contains numerical findings, and three verification claims are narrower than they read

**What.** Parts (iii) to (v) of Proposition 3 (`paper/_model.qmd:258-262`) are labelled "Numerical finding" inside a proposition, while the paper uses "Numerical Finding 1" for the dilemma (`tbl-result-taxonomy`). Fable also lists three scope gaps. First, the strategies are not an equilibrium of subgames that start above X_P. The appendix says so at `paper/_appendix.qmd:311`; the main-text list of what is not established (`paper/_model.qmd:264`) does not. Second, "the no-deviation conditions hold in every leveraged cell solved" (Remark 4) has no qualifier for the two fair-debt cells at λ = 0.05, which are located on fixed 7- and 5-point scans. Third, the follower's best response after entry is checked by LCP at baseline only, yet it is listed with the grid-wide checks.

**Raised by.** Fable (7, major).

**Assessment. Partly valid.** The scope gaps are real and easy to close; each is a clause. The relabelling is a judgment call. The current labels are explicit, and moving (iii) to "Numerical Finding 2" would make the main strategic result a numerical finding in name too, which may read as weaker. On balance I agree with Fable that a Management Science referee will read the word "Proposition" and object to what follows it. That argues for the relabelling, but it is your call.

**Actions.**
1. Add the above-X_P subgame caveat as a fourth item at `paper/_model.qmd:264`. Qualify Remark 4 and the `tbl-domains` row for the two scanned cells. Write "at baseline" for the follower's LCP check.
2. Decide on the relabelling: Proposition 3 = (i) and (ii), and Numerical Finding 2 = the current (iii) to (v).

### C12. "Waiting is worth about 2% more" is measured at an unstated reference demand

**What.** `paper/_model.qmd:116`: "The amounts at stake are modest: ... waiting is worth about 2% more". The source is `paper/_appendix.qmd:653` (1.741e-3 against 1.703e-3, a 2.2% gap at X_0 = X^pp/2, about X*/4; verified). Fable's sub-agent finds 6.4% at X*/2, the dilemma's reference demand, and 20.7% at X* (reported).

**Raised by.** Fable (6, major).

**Assessment. Valid.** The demand is not stated, and it differs from the reference demand used in Section 4. "Modest" may not survive at X*/2.

**Actions.** State the demand level and give the range at X*/4, X*/2 and 3X*/4 (matching the dilemma's grid), or drop "modest". Pin the ratio in a test.

### C13. The duopoly equilibrium is far from the facts that motivate the paper

**What.** The introduction (`paper/_introduction.qmd:3`) motivates the paper with several firms committing very large amounts at once. In the equilibrium, one small firm invests before the switch, and its rival enters about 107 years later at 39 times the capacity (`paper/_model.qmd:272`).

**Raised by.** Fable (8, major).

**Assessment. Valid but partly addressed.** `paper/_model.qmd:272` already says that the leader is a small, early entrant and that the leadership claims concern the timing margin only. What is missing is the same statement where the motivation is set up. A referee reads the introduction first and the caveat forty paragraphs later.

**Actions.** State in the introduction's contribution paragraph that the entry game speaks to whether and when a first pre-switch investment occurs, not to the simultaneous build-out, and that matching that would require expansion after entry or several pre-switch entrants.

### C14. Prose numbers are typed by hand, caches carry no parameter fingerprint, and CI never re-solves an equilibrium

**What.** Only `tbl-archetypes`, `tbl-stated-beliefs` and the front matter are checked against the `.qmd` by tests. All other numbers go from paper to test pin by hand. `cached_equilibrium` (`src/ai_lab_investment/models/duopoly.py:241-261`) is keyed on λ, scale, leverage and debt only. Slow tests are deselected (`pyproject.toml:71`), and none re-solves X_L at a λ other than 0.10.

**Raised by.** Fable (9, major).

**Assessment. Valid. Lower priority for submission, but it breaks your global rule** ("numbers quoted in prose must trace to a generated exhibit or an exported numbers file"). Fable found no evidence of a stale cache: it was written after the last solver change, and the residuals are at most 3e-5. The risk is to future revisions, not to the current numbers.

**Actions.**
1. Export a numbers file (or `_variables.yml` entries) from the caches and code, and use it for prose numbers, at least those in the abstract, introduction and conclusion.
2. Store a parameter hash and commit SHA in each cache record, and assert it on load.
3. Add a scheduled CI job for `just test-slow`, plus one slow test at a non-baseline λ.

### C15. The main text gives no robustness counts for the entry result

**What.** The entry result is stated "at baseline". The joint duopoly subsample (first investment below X* in 48 of 64 draws; all no-deviation checks in 47 of 59) appears only in Internet Appendix E.

**Raised by.** Fable (10).

**Assessment. Valid, cheap.** **Action.** Add one clause with the counts at `paper/_model.qmd:268`.

### C16. Overstated or imprecise sentences

- `paper/_valuation.qmd:23` ("a firm that trains with 14% of its capacity gives up most of what an installed firm is worth"). At φ = 0.138, A_eff is 82% of its maximum, and the post-switch term is about half its value at φ* (Fable 16). **Valid**, and it follows from the power form. Fix: "forgoes about half of the post-switch term".
- `paper/_appendix.qmd:246` (Proposition 2(iii) proof): "in the monopoly and common-allocation cases the contest shares are constant in φ_i" holds only along a common allocation, not for a unilateral change in φ_i (Fable 15). **Valid as wording.** The conclusion is stated correctly two sentences later ("relative to the maximizer ... which is φ* in the symmetric and monopoly cases"), and Proposition 3(ii) makes φ* a critical point against a rival at φ*. Fix: "for the single firm, or against a rival at φ*".
- `paper/_appendix.qmd:748`: cloud growth of 37 to 82% "is consistent with a much lower μ_H once the risk premium ... is netted out" (Fable 20). **Valid**: no plausible premium closes that gap. Make the argument that current growth is transitory instead.
- `paper/_calibration.qmd:17`: "roughly a factor of two"; the ratios are 1.64 to 1.95 (Fable 20). Minor.

### C17. Wording: demand thresholds called dates; recovery; discounting convention

- Demand triggers are called "dates" (`paper/_model.qmd:244` "an upper bound on its date"; the `fig-competition-effect` caption, "upper bound on the date of first investment"; `paper/_discussion.qmd:14`) (Astra 11). **Valid**: X_L is a threshold, not a hitting time, and its hitting time also competes with the switch clock. Fix: "demand threshold" or "demand level at first investment".
- `paper/_discussion.qmd:11`: "Recovery plays no part: ... it is at most 5% of the claim and rises with φ" (Astra 10). **Valid**: the sentence contradicts itself. Fix: "recovery is small at the model's policies".
- `paper/_appendix.qmd:503`: "yields the correct present value" sits beside the admission that WACC and drift consistency is not established (Astra 9). **Valid nit.** Fix: "defines the model's valuation functional".

### C18. Proof and statement nits (Fable 14, 17, 18)

- Proposition 1(ii), "if demand is already at or above X_H*, it invests at once" (`paper/_model.qmd:100`), is not proved in `paper/_appendix.qmd:92-103`. Proposition 3(i) carries the qualifier "checked with an LCP, not proved" for the same point. Either add the short argument or use the same qualifier, and update `tbl-result-taxonomy`. **Valid.**
- C_2 in the coupled boundary is singular at λ = 0.1236 at baseline (`paper/_appendix.qmd:188`, `:643`; `src/ai_lab_investment/models/duopoly.py:920-928`), so "positive because C_2 < 0 at calibration values" is specific to the baseline. The product that enters the boundary stays finite (reported). State it in terms of the product and guard the division.
- Small items, each a one-word or one-number fix: "understates by 19%" (15% at the approximate policy) at `paper/_appendix.qmd:174`; "Both limits require δ > 0" (only one does) at `:103`; "bad news of size h" needs h ≤ λ at `:256`; the unstated range of the "mild regularity condition" at `paper/_model.qmd:212`; "0.025" against 0.0242 at `paper/_model.qmd:130`; the `X_L/X_P` sequence at `:258` skips the 0.51 at λ = 0.05; and the spread-difference peak at `paper/_appendix.qmd:590` (λ = 0.10, not low λ). I did not check each against the code; all are reported by Fable.

### C19. Figures (Fable 23, 26, 27, 28)

- **Stale cross-reference, verified:** `paper/_appendix.qmd:698` says "which is why @fig-competition-effect plots σ ∈ [0.20, 0.30]". That figure plots triggers against λ; the σ panel is in `fig-comparative-statics`. Fix the reference.
- `fig-competition-effect` has a visible gap: the solid line stops near λ = 0.054 while the grey region starts at 0.073 (`src/ai_lab_investment/figures/paper.py:530` masks at `top = 0.05`; `:566` hard-codes 0.0729). Let the line run off the axis or explain the gap in the caption, and compute the threshold instead of hard-coding it.
- `fig-investment-dilemma`: the factor-1.8 pair has no marker; the kink near 0.046 is unexplained; panel (b) joins points across role changes; there is a large empty band above the legend.
- Labels: "faith threshold φ" lacks the underbar (`paper.py:309`); "Leverage ℓ (D/I)" while the paper defines ℓ = P/I(K) (`:410`, `:474`, `:477`, `:674`).

### C20. Calibration sourcing and `tbl-parameters` labels (Fable 20, 21)

- `tbl-sources` promises URLs in footnotes, but several dated figures at `paper/_appendix.qmd:750`, `:758`, `:787` have neither a citation key nor a footnote. The credit-market passage at `:758` feeds no number and could go.
- In `paper/references.bib`, `amodei2026dwarkesh` has an annotation in `howpublished` that will print in the reference list. Fix it in Zotero, without changing the key.
- In `tbl-parameters`, δ is "Chosen" while the text calls it a normalization, μ_L and μ_H list empirical-sounding targets, and b = 0.30 is "Standard" with no citation. `tbl-notation` lacks φ̲ and φ̃.

### C21. House-rule wording slips and layout (Fable 24, 25)

- "Monopoly" wording: "the monopoly case" at `paper/_valuation.qmd:33`, "installed monopolist" at `paper/_appendix.qmd:527`, `:643`, `:1124`, and "leader-monopolist" at `:505`. Module names appear in prose at `paper/_appendix.qmd:645`, `:852`, `:872`, `:971`, and "the code repository" at `:505`, `:645` should be "the replication package" (see also C5).
- The `tbl-beliefs` row is overfull by 23.7pt. Use `\resizebox` per house style. One text page contains only floats.
- Astra reported no overfull boxes in its blind build (162 pages), while Fable reports this one in the identified build (141 pages). They built different documents, so the two reports do not contradict each other. Check the identified build.

### C22. Code hygiene and Lean nits (Fable 19, 22)

- Silent fallbacks: `src/ai_lab_investment/models/piecewise_option.py:471-479` returns the unpolished root, and at `:254-255` a missing bracket cannot be told apart from "never invests". Log or raise on both.
- Comments still say α is "calibrated from" scaling-law exponents (`src/ai_lab_investment/calibration/data.py:220`, `src/ai_lab_investment/models/parameters.py:62`), and `pyproject.toml:4` still describes a template.
- Lean: the CI step at `.github/workflows/ci.yml:80-92` prints axioms without asserting them; the `net_threshold_phi` docstring asserts φ̃ > φ̲, which no theorem proves; m is not formalized. None of these affects a paper claim. Make CI fail on unexpected axioms.

### C23. Literature and framing for the target journal

**Literature (Fable).** The second-mover-advantage and war-of-attrition result is positioned only against Weeds (2002) and Fudenberg and Tirole (1985). Fable suggests Hoppe (2000) on second-mover advantages in technology adoption, Huisman and Kort (2004), and Grenadier and Weiss (1997) or Farzin, Huisman and Kort (1998) on investment ahead of a Poisson technological arrival. None is in `paper/references.bib`, and `TO_VERIFY.md` already notes that the war-of-attrition references are missing from Zotero. **Valid.** These are the natural neighbours, and a Management Science referee in real options will expect at least Huisman and Kort. Verify the metadata in Zotero before adding.

**Framing: the reports disagree.** Fable would make the closed-form allocation, faith-based survival and the dilemma the stated core, and present the entry game as a numerical extension. It thinks JFQA is the more natural home as the paper stands. Astra would keep the journal order and lead with the strategic comparison, once C3 is controlled. My view: the disagreement is really about C3 and C4. If the W sensitivity (C4) shows entry at X_L survives an even chance of leading the post-switch race, Astra's framing holds and the duopoly is a strength. If entry needs the probability of leading to stay below about 0.21, Fable's reframing is the safer submission. Run C4 before deciding. Separately, Fable's point that the closed-form allocation, the paper's most robust result, is the sixth sentence of the first contribution paragraph (`paper/_introduction.qmd:11`) is worth acting on either way.

## Contradictions between the reports

- **Severity of the shutdown asymmetry (C3):** Astra rates it major, Fable minor. The magnitudes in the paper support Fable's rating, but Astra is right that nothing shipped isolates it. One baseline check settles it.
- **φ floor (C1):** Astra rates it minor (it is disclosed in a table note), Fable major (the headline duopoly number rests on it). I side with Fable, because the number travels to the main text without the caveat.
- **Overfull boxes:** not a contradiction; the reviewers built different documents (C21).

## What neither report could verify

- No duopoly equilibrium was re-solved. C1, C4 and C8 need solver runs, and C3 needs one single-firm run.
- The Lean package was not built locally by either reviewer. Fable reports CI green on the head commit.
- Press and filing facts dated after mid-2026 (calibration sources) could not be checked.

## Suggested grouping for issues

If you file these with `plan-issues`, a natural split is:

1. **Solver runs (blocked on compute):** C1, C4, C8, plus the check in C3.
2. **Main-text interpretation:** C3 (text), C6, C9, C11, C12, C13, C15.
3. **Replication and reproducibility:** C5, C14, C7.
4. **Appendix and proof polish:** C2, C10, C16, C17, C18.
5. **Exhibits and style:** C19, C20, C21, C22.
6. **Literature and framing decision:** C23, after group 1.
