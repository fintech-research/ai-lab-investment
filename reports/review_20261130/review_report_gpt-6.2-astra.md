# Independent referee report, 30 November 2026

## Executive summary

**Revise before submission to Management Science.** The training rule survives independent derivation, and the benchmark cache gives the economically interesting ordering that following is worth more than leading while leading is worth more than mutual waiting. My main reservation is the interpretation of the comparison with monopoly. The investment payoff changes in two ways across that comparison. The paper needs a common shutdown convention to attribute the difference to competition alone. A second concern affects the asymmetric-belief game, where the rival's response to alternative policies matters for optimality.

I examined commit `75a668241b13b69da84f222a7359fd9746473516`, matching remote main. I followed the Quarto inclusions in `paper/index.qmd:39` through the introduction and literature, model, calibration, valuation, discussion, conclusion and Internet Appendices A through H, and checked the exhibits in the generated TeX. The review brief follows the economic chain from the separable allocation and switching option to strategic timing, distress and belief mismatch. The independent dimensions are the comparison of feasible policies, equilibrium deviations, pricing and probability conventions, calibration and the selection of robustness draws. The older brief's description of capacity independence in `REVIEW_INSTRUCTIONS.md:24` does not describe the exact pre-switch scale condition in `paper/_model.qmd:102`. I used the manuscript's definitions.

The blind manuscript and e-companion compiled together in a scratch copy to 162 pages. The final LaTeX log contained no undefined references, undefined citations or overfull boxes.

## Part 1. Validation

### Allocation, capacity and proof scope

**1. Pass. Proposition 1 and Internet Appendix A.** From the two terms in installed revenue, the first-order condition gives training odds equal to the power 1/(1−α) of λ/(r−μ_H). Strict concavity and divergent one-sided marginal products give the unique interior allocation. The baseline odds are 2.34 and the fraction is 0.701. For the H-regime scale, writing Θ for operating-cost PV plus outlay, the reduced objective is proportional to K raised to αβ divided by Θ raised to β−1. Its log derivative changes sign where the elasticity of Θ crosses αβ/(β−1). The elasticity rises from 1 to γ, giving precisely (A2). For the post-switch follower the revenue elasticity becomes α(2−s_F), decreasing in its own capacity, while cost elasticity increases, consistent with the uniqueness conditions in Proposition 3(i). See `paper/_model.qmd:90`, `paper/_model.qmd:250`, `lean/README.md:26` and `lean/AILabProofs/Proposition2.lean:291`. Keep the distinction between this calculus and verification of an optimal stopping rule. The metadata and symbolic-duopoly tests passed (64 tests across the two modules). A fresh Lean kernel build was not verified in this checkout, which lacks its Mathlib dependency tree.

### Competition and the option to stop

**2. Has issues, major. Proposition 3 and fig-competition-effect.** The unrestricted single firm can adjust scale when the switch arrives, but its installed reward still subtracts the perpetual operating cost (`paper/_model.qmd:53`, `paper/_model.qmd:112`). The duopolist can abandon installed capacity (`paper/_model.qmd:246`). The caption's final phrase “with the option to stop operating” appears to cover both. The comparison changes the potential downside of installing early as well as the market structure. The no-rival checks use the game without shutdown (`tests/test_preemption_exact.py:338`), and the no-shutdown comparison in Internet Appendix B reports the rent-equalization trigger (`paper/_appendix.qmd:571`), whereas first entry occurs at the assigned leader's trigger. The cache's X_L_no_stop changes the mutual-waiting claim (`src/ai_lab_investment/models/preemption_levered.py:1967`). None of these comparisons isolates shutdown rights for the headline equilibrium. Show one baseline comparison with identical exit rights on both sides, ideally the unrestricted monopolist's waiting margin with coupled shutdown. Until then describe the two economies' policies and narrow the causal attribution in `paper/_introduction.qmd:11`. Whether the result survives could not be verified without running the solver.

**3. Pass. Proposition 3(iii), baseline role ordering.** At first entry the zero-leverage envelope record gives leader value 0.0017861, follower value 0.0019717 and mutual waiting value 0.0016364. The leader gains 9.15% over mutual waiting, while both firms would prefer the follower role. First entry at 0.003364 lies below rent equalization at 0.008570. These are distinct comparisons and the text correctly makes both (`paper/_model.qmd:244`, `paper/_model.qmd:258`, `src/ai_lab_investment/models/preemption_levered.py:1811`). Preserve the qualification about assigned roles and the symmetric post-switch continuation. The numerical global stopping diagnostics could not be verified without running the solver.

### Belief mismatch and counterfactual strategies

**4. Has issues, major. Internet Appendix E, tbl-duopoly-dilemma.** The mistaken leader searches over entry policies in a game whose follower always waits for the switch, at every proposed capacity and allocation (`src/ai_lab_investment/models/belief_mismatch.py:562`, `src/ai_lab_investment/models/belief_mismatch.py:675`). The true-rate evaluation computes the follower's response at the selected policy (`src/ai_lab_investment/models/belief_mismatch.py:788`). This establishes agreement there. The best-response language in `paper/_appendix.qmd:1006` also needs a justification for deviations: a different installed policy could induce pre-switch follower entry and change the leader's ranking. Either establish that the constrained maximization bounds all deviations from above, with equality at the chosen action, or evaluate the informed follower's response over the leader's deviation set. Pending that check, describe the exercise as policy valuation against a rival whose post-entry waiting rule is imposed during optimization. The printed leader losses themselves agree with the cache (47.81%, 1.75% and 31.75%). Their interpretation as equilibrium losses could not be verified without the deviation check.

**5. Has issues, minor. Internet Appendix E, same exhibit.** The cached pessimistic leader trains with 0.01000000002 at belief 0.02 (`src/ai_lab_investment/models/duopoly_dilemma.json:12`). The solver excludes allocations at or below 0.01 (`src/ai_lab_investment/models/preemption_exact.py:1076`). The table acknowledges this explicitly (`paper/_appendix.qmd:1030`), but the 48% loss and 27-fold comparison travel into the body without it (`paper/_valuation.qmd:33`). Check that the loss is stable as the floor approaches zero, or qualify those two magnitudes. A binding bound alone gives no estimate of the size of its effect.

### Credit, timing and the risk comparison

**6. Has issues, major for the abstract. Numerical Finding 1, tbl-dilemma-tail.** The abstract says the optimist is eleven times as likely to reach its shutdown boundary within five years (`paper/index.qmd:27`). The code computes passage under uninterrupted L dynamics from each firm's own entry (`src/ai_lab_investment/models/belief_mismatch.py:164`, `src/ai_lab_investment/models/belief_mismatch.py:444`). The text supplies that qualification at `paper/_valuation.qmd:27`. Each probability is an upper bound on pre-switch shutdown. Their ratio does not inherit that bound. A direct check illustrates the distinction. Inverting the two rounded table probabilities (0.16% and 1.80%) for the log distances and integrating their passage densities times exp(−0.10t) to year five gives approximately 0.104% and 1.204% before the switch, a ratio near 11.6. Neither calculation includes post-switch shutdown. Keep the economic direction and either say “ignoring the switch” in both abstracts or report the switch-adjusted probabilities with their event definition. In particular, these five-year clocks start at entry, whereas the expected-value comparison starts at a common initial demand.

### Calibration and reproducibility

**7. Has issues, minor. Internet Appendix B, numerical verification.** The sentence “The code is in the replication package” at `paper/_appendix.qmd:507` points a referee looking for the equilibrium solver to an archive that ships Lean, equations and cached cells. The archive recipe is explicit at `justfile:169`; the replication README accurately describes its contents at `submission/replication/README.md:34`. Supply the numerical source in the referee archive or correct the sentence and give an anonymous, version-pinned source location usable during review.

**8. Pass on interpretation, could not verify underlying data. Quantitative Calibration and Internet Appendix C.** The archetype exercise holds r at baseline and inverts an assigned allocation. This is a model-implied belief conditional on technology and financing assumptions. It cannot independently validate that belief using the same allocation. The manuscript generally observes this distinction (`paper/_calibration.qmd:13`, `paper/_appendix.qmd:799`). Retain the words “assigned” and “implied.” The primary-source spending inputs and their comparability across firms could not be verified without data access.

## Part 2. Paper quality

### Content

The second-mover advantage at first investment is the strongest reason to read the paper. It gives a precise answer to why a laboratory might invest before a switch while preferring its rival to act first. Proposition 3 explains how the value of waiting for a post-switch race generates this ranking. Issues 2 and 4 distinguish this benchmark result from two stronger counterfactual interpretations.

### Writing quality

#### Grammar, typography and LaTeX

**9. Has issues, minor. Internet Appendix B, discount convention.** The same paragraph asserts that the drift adjustment “yields the correct present value” and that consistency of the WACC and drift premia is unestablished (`paper/_appendix.qmd:503`). Replace the first phrase with “defines the model's valuation functional.” This preserves the equations and removes the contradiction.

#### Flow and consistency

**10. Has issues, minor. Testable Predictions, prediction 1.** “Recovery plays no part” sits immediately before a statement that recovery varies with training (`paper/_discussion.qmd:11`). Recovery can affect spreads even if it accounts for little of the level. State that recovery is small at the policy points. A claim about how much it contributes to the derivative of spreads would require a decomposition.

#### Notation and units

**11. Has issues, minor. Proposition 3 and the discussion.** Demand triggers are repeatedly called dates, for example at `paper/_model.qmd:270` and `paper/_discussion.qmd:14`. A level X_L is distinct from its random first-hitting time; comparisons across λ also change the competing switch clock. Use “demand threshold” for the hump-shaped comparative static. Reserve years and probabilities for explicitly defined passage-time objects such as `src/ai_lab_investment/models/preemption_levered.py:1373`.

### Figures

**12. Pass on exhibit correspondence, with issue 2 applying to the competition caption.** The two main figures and six appendix figures match the eight graphic inclusions in `paper/index.tex:1338` and subsequent inclusions. I inspected the shipped graphical counterparts. Three distinct paths are (a) the two monopoly policies and cached game triggers, including the distinct X_L and X_P lines (`src/ai_lab_investment/figures/paper.py:494`, `paper/_model.qmd:270`), (b) the 121-point single-firm belief grid and role-specific cached losses (`src/ai_lab_investment/figures/paper.py:763`, `paper/_valuation.qmd:29`), and (c) the leverage and allocation slices for spreads, passage probabilities and recoveries (`src/ai_lab_investment/figures/paper.py:425`, `paper/_appendix.qmd:1172`). The H option, comparative statics, belief/value, entry-boundary and scale-gap figures have counterparts at `paper/_appendix.qmd:1068`, `paper/_appendix.qmd:1072`, `paper/_appendix.qmd:672`, `paper/_appendix.qmd:616` and `paper/_appendix.qmd:1102`. Three extra producer outputs, sample paths, firm comparison and timeline, are outside the paper's include chain (`paper/generate_figures.py:90`). Mark these as ancillary if distributing the figure directory.

### Tables

**13. Pass with qualification. Numerical Finding 1 and Internet Appendix A.** The matched comparisons in `paper/_valuation.qmd:21` and `paper/_appendix.qmd:354` use different pessimists depending on the metric. Reflecting 0.18 around 0.10 gives 0.02 in levels, 0.05556 in proportional terms and 0.06923 in expected years. The ordering for equal levels therefore cannot establish an ordering for equal years. The manuscript reports the distinction clearly. Maintain the separate shutdown-enabled valuation in the notes to tbl-dilemma-tail (`paper/_appendix.qmd:391`).

### Robustness

**14. Has issues, minor, with an independently checked remedy. Allocation and Its Thresholds, tbl-joint-sweep.** The main text states that the three allocation quantities have no (A2) requirement but computes their joint ordering only on draws that pass the capacity solver's screen (`paper/_valuation.qmd:7`, `src/ai_lab_investment/robustness.py:562`). Substituting the primitives of each shipped row in `src/ai_lab_investment/models/robustness_joint.csv:1` into the allocation odds and the two threshold formulas (`src/ai_lab_investment/models/duopoly.py:972`) gives 1,894 successes of 1,910 solved draws, exactly the reported 99.2%. The remaining draws have 2,155 successes and 31 reversals. Thus the ordering holds on **4,049 of 4,096 draws, 98.85%**, across the full box. Report both denominators. The conclusion survives and readers can see how much conditioning matters.

### Journal fit

**15. Pass on fit, conditional on revision.** The irreversible allocation of a common resource and the strategic value of waiting fit the project's Management Science target (`submission/README.md:90`, `paper/_introduction.qmd:9`). The strongest submission would lead with the controlled strategic comparison and present credit as a mechanism conditional on the valuation convention. The stylized archetypes do not deliver empirical identification. I would retain the current journal order.

## Summary of issues

**Critical:** None established.

**Major:** 2, unequal shutdown rights in the main competition comparison; 4, follower behavior off the chosen leader policy; 6, event definition in the abstract.

**Minor:** 5, binding policy-search floor; 7, numerical source location; 9, market-pricing wording; 10, recovery wording; 11, thresholds versus dates; 14, denominator for allocation robustness.

## Overall recommendation

Revise the attribution of early entry and the interpretation of asymmetric-belief losses, or supply the missing controlled comparisons. The baseline payoff ordering, training formula and distinction among measures of belief error remain informative independently of those repairs. This static audit verifies selected algebra, cached cells and source paths. It does not independently reproduce every quantitative assertion or certify the equilibrium solvers.
