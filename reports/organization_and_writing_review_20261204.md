# Organization and Writing Review: *Investing in Artificial General Intelligence*

**Date:** 2026-12-04
**Scope:** Paper organization, narrative flow, structural balance, main-text/appendix handoffs, and writing quality across `paper/index.qmd`, all main sections (`_introduction.qmd` through `_conclusion.qmd`), and the Internet Appendix (`_appendix-cover.qmd`, `_appendix.qmd`). Code and technical accuracy of derivations/results are explicitly excluded.
**Target venue context:** Top finance/management journals (*Management Science* initial blind submission at 42 pages / 1.5 spacing with a 120-page e-companion, followed by JFQA and Review of Finance).

---

## 1. Executive Summary

This is a clean, intellectually serious, and well-motivated manuscript. At the sentence level, the prose is crisp, direct, and largely free of academic filler: the author uses active voice, explains economic mechanisms clearly, motivates the problem with memorable real-world stakes, and maintains unusual epistemic candor about what is proved analytically versus verified numerically. The Related Literature subsection (`_literature.qmd`) and the Limitations subsection (`_discussion.qmd`) are particularly sharp.

The main weaknesses are **structural and tonal** rather than grammatical—and most appear to be artifacts of thorough revisions and page-cutting passes:

1. **Section 2 (`_model.qmd`) is overloaded and out of sequence.** It accounts for **52% of the entire main text** (7,653 of ~14,700 body words), mixes model setup with 25 "at baseline" quantitative evaluations *before* baseline parameters are defined in Section 3, places the model-wide `Approximations and operating assumptions` table (`@sec-conventions`) *before* the Duopoly and Default sections it summarizes, and nests Default Risk as a detour inside Duopoly.
2. **Defensive, "audit-style" repetition blunts narrative momentum.** Several caveats—most notably the Proposition 3(iii) uniqueness/mixed-strategy/role-selection disclaimers, the "$\hat{\phi}$ is assigned, not estimated" disclaimer, and the exact Dario's dilemma error-matching numbers—are repeated four to six times across the Abstract, Introduction, Propositions, body prose, and Conclusion. The paper sometimes reads like a response-to-referees memo rather than a self-assured journal article.
3. **Propositions and Numerical Findings are overloaded with prose, grid details, and disclaimers.** Proposition 3 runs ~800 words of italicized text (part (iii) alone is a 328-word single paragraph), and Numerical Finding 1 is 239 italicized words. Stripping solver grids and disclaimers out of formal theorem statements into crisp post-proposition remarks will dramatically improve readability without giving up any rigor.
4. **Monolithic paragraphs and "tables narrated in prose."** With only one table in the main text (`@tbl-conventions`), Sections 3 and 4 string long sequences of 4-tuples and numerical comparisons into dense prose—culminating in a single **359-word paragraph** that constitutes the entire Credit Risk subsection (`_valuation.qmd:37`). The Internet Appendix has even steeper walls of text (up to **767 words** in a single paragraph).
5. **Small structural seams in Sections 3, 4, 5, and 6.** Section 3 ends with a near-empty two-paragraph `Baseline Results and Sensitivity` subsection because Section 2 already reported the baseline results; Section 5 opens with an 85-word `Welfare` subsection that merely repeats a caveat from `Policy Implications`, and sandwiches a conjecture inside a numbered list of model predictions; Section 6 repeats the exact numerical recap from the Introduction and introduces two brand-new citations in the very last paragraph of the paper.

The good news is that every one of these issues can be fixed cleanly—and because trimming repetitive caveats and condensing Section 2 saves roughly 1.5–3 pages at 1.5 spacing, the structural improvements are **net page-saving or page-neutral**, preserving (or improving) the 42-page *Management Science* footprint.

---

## 2. Macro-Organization and Structural Architecture

### 2.1 Section Balance

| File / Section | Words | Share of Main Text | Main-Text Exhibits |
|:---|---:|---:|:---|
| `index.qmd` (title, abstract, keywords) | ~250 (abstract) | — | — |
| `_introduction.qmd` (excl. literature) | 1,249 | 8.5% | None |
| `_literature.qmd` (subsection of Sec. 1) | 666 | 4.5% | None |
| `_model.qmd` (Section 2) | 7,653 | **52.1%** | 1 table (`@tbl-conventions`), 1 figure (`@fig-competition-effect`) |
| `_calibration.qmd` (Section 3) | 1,161 | 7.9% | None |
| `_valuation.qmd` (Section 4) | 2,141 | 14.6% | 1 figure (`@fig-investment-dilemma`) |
| `_discussion.qmd` (Section 5) | 1,242 | 8.5% | None |
| `_conclusion.qmd` (Section 6) | 582 | 4.0% | None |
| **Main Text Total (Secs. 1–6)** | **14,694** | **100%** | **1 table, 2 figures** |
| `_appendix.qmd` (Internet Appendix) | 49,075 | *3.3× main text* | All empirical/results tables + 6 figures |

### 2.2 The Five Largest Structural Issues

#### Issue 1: "At baseline" is cited 25 times in Section 2 before the baseline parameters exist
Throughout `_model.qmd`, the reader encounters concrete numbers "at baseline"—$\beta_L^+ \approx 3.01$ (line 45), option premium $2.8$ (line 76), $\phi^* \approx 0.70$ (line 94), $X_H^* \approx 0.0028, K_H^* \approx 0.0067$ (line 100), $X^* \approx 0.0093, K^* \approx 0.0158$ (line 110), waiting margin $1.08$ and cutoff $0.0729$ (line 118), pure-power errors (line 128), $\underline{\phi} \approx 0.18, \tilde{\phi} \approx 0.32$ (line 222), and the entire grid of duopoly triggers, capacities, spreads, and ratios in Proposition 3 and Remark 4 (lines 258–274). Yet the baseline parameter vector ($r=0.12, \mu_L=0.01, \mu_H=0.06, \sigma=0.25, \lambda=0.10, \alpha=0.40, \gamma=1.50, \delta=0.03$) is **never stated in Section 2**; the reader does not learn it until Section 3 (`_calibration.qmd:7–9`), and `@tbl-parameters` sits in the separate e-companion PDF.

- **Consequence:** A sequential reader cannot interpret magnitudes in Section 2 (e.g., why $\lambda = 0.0729$ is below baseline, or why $r_c = 0.05$ is below $r$), and when they reach Section 3's final subsection (`### Baseline Results and Sensitivity`, `_calibration.qmd:23–27`), it has almost nothing left to say ("The baseline policies are those reported in @sec-model").
- **Suggested fix (pick one):**
  - *Option A (lowest disruption):* Add a concise 2–3 sentence "Baseline parameterization" note (or a tiny inline parameter block) at the start of Section 2.3 (`Single-Firm Benchmark`) right before the first baseline number appears, noting that Section 3 motivates each choice. Then fold Section 3's two-paragraph `Baseline Results and Sensitivity` into the end of `Parameters` (for normalization/units) so Section 3 doesn't end on an empty subsection.
  - *Option B (cleaner theory/quantitative separation):* Keep Section 2 focused on analytical structure and qualitative mechanisms (moving numerical baseline tables/values for Proposition 3, Remark 4, and `@fig-competition-effect` into Section 3/4, or introducing baseline parameters right before Section 2.5's numerical entry equilibrium). Option A is much easier to execute and keeps `@fig-competition-effect` right beside Proposition 3.

#### Issue 2: `### Approximations and operating assumptions` (`@sec-conventions`) sits in the middle of Section 2, before half of the objects it discusses
In `_model.qmd`, the subsection order is:
1. Environment
2. Technology
3. Single-Firm Benchmark
4. **Approximations and operating assumptions (`@sec-conventions`, lines 134–161)**
5. Duopoly with Default Risk

Because `@sec-conventions` sits *before* Duopoly and Default, `@tbl-conventions` and lines 158–160 refer to **Proposition 2**, **Proposition 3(iii)**, **Remark 4**, **$X_L, X_P, K_L, \phi_L, X_F^*, K_F$**, **$X_D$**, **par debt at $r_c < r$**, and **"a switch with neither firm installed"**—all before the reader has been introduced to duopoly competition, leverage, or default!

- **Suggested fix:** Move `### Approximations and operating assumptions` (`@sec-conventions`, including `@tbl-conventions`) to the **end of Section 2** (immediately after the Duopoly entry equilibrium and `@fig-competition-effect`). There it acts as a crisp, authoritative summary of all model conventions and a natural transition into Section 3 (Calibration). Also fold the orphaned `#### A closed-form approximation` (`_model.qmd:122–128`)—which currently interrupts the single-firm flow right before Remark 3 to describe an approximation the paper *does not use*—into this end-of-section conventions block (or tighten it to a short remark).

#### Issue 3: Default Risk is nested as a conceptual detour inside Duopoly
`### Duopoly with Default Risk` (`_model.qmd:162–276`) bundles two distinct economic mechanisms under one heading:
- `#### Regime-specific competition` (lines 166–186) — introduces the Tullock duopoly.
- `#### Capital structure and default boundary` + `#### Equity and debt values` (lines 188–232) — introduces leverage, Leland default, shutdown boundaries, faith-based survival (Proposition 2), and liquidation recovery.
- `#### Entry equilibrium` (lines 234–276) — returns to the duopoly entry game (Proposition 3).

Because Proposition 2's closed-form thresholds ($\underline{\phi}, \tilde{\phi}$) are derived in the symmetric-shares/single-firm case and apply even without debt ($\ell = 0$), breaking the duopoly narrative for 45 lines to introduce capital structure and bankruptcy recovery feels like a detour.

- **Suggested fix:** Promote Section 2's architecture to clean, peer `###` subsections—either:
  - `### Environment` → `### Technology` → `### Single-Firm Benchmark` → `### Regime-Specific Competition` (or keep inside Duopoly) → `### Capital Structure and Endogenous Default` → `### Duopoly Entry Equilibrium` → `### Summary of Assumptions and Approximations`.
  Even simply splitting `### Duopoly with Default Risk` into two peer `###` subsections—`### Capital Structure, Default, and Faith-Based Survival` and `### Duopoly Entry Game` (with the Tullock specification either introduced first or right before default if Proposition 2(iv) keeps $K_j$)—will immediately make Section 2's outline legible at a glance.

#### Issue 4: The dual single-firm benchmark is introduced without a clear signposted rationale
The paper maintains two versions of the single-firm benchmark:
- **Scale chosen at the switch** (unrestricted): the firm waits for the switch at baseline, which delivers the sharp contrast with the duopoly (where one firm invests early).
- **Precommitted post-switch scale** (Proposition 1(iii)): yields a finite pre-switch trigger at baseline, so it serves as the benchmark for Dario's dilemma, credit risk at entry, the archetype outputs, and the $64\%$ trigger comparison.

Because the transition between the two benchmarks happens abruptly inside the **Abstract** (sentence 4 uses "scale chosen when the switch arrives"; sentence 7 switches to "precommitted post-switch scale" without explanation) and **Introduction** (Contribution 1 vs. Contribution 3), a first-time reader will wonder why the benchmark keeps changing.

- **Suggested fix:** Give the reader a one-sentence conceptual rationale the first time both appear (in Section 1 or at Proposition 1(iii) / Lemma 1): *the unrestricted firm waits at baseline, which shows that competition drives pre-switch entry; fixing post-switch scale provides a finite pre-switch single-firm benchmark for measuring belief-mismatch losses and credit risk at entry.* In the Abstract, consider softening the jargon ("precommitted post-switch scale") or clarifying in half a clause why that benchmark is used.

#### Issue 5: Main-text vs. Internet Appendix balance ("narrated tables")
Because the `#188` page cut left the main text with only **1 table** (`@tbl-conventions`) and **2 figures**, Sections 3 and 4 are forced to recite multi-column tables inside dense prose paragraphs (e.g., `_calibration.qmd:15–19` reciting four archetypes × four inputs/bands; `_valuation.qmd:37` reciting spreads and default probabilities across three firm types, two debt conventions, and two event definitions). Meanwhile, the single table that *did* remain in the main text (`@tbl-conventions`) is a methodological audit table rather than a model-inputs or main-results table!

- **Suggested fix:** Given the ~40-page target, the author doesn't need to bloat the manuscript, but **re-allocating table budget** is worth serious thought. Trimming the repeated caveats and verbose Propositions (Section 3 below) will save ~2 pages—enough room to include one compact **Baseline Parameters & Archetype Inputs** table in Section 3 (or a compact **Summary of Credit Risk & Dilemma Results** table in Section 4) so readers don't have to reconstruct tables mentally while reading prose.

---

## 3. Cross-Cutting Writing and Flow Patterns

### 3.1 Defensive, "Audit-Style" Prose and Caveat Repetition

A fresh reader notices immediately that the paper speaks with two voices: a confident, crisp economist explaining compelling mechanisms, interrupted repeatedly by a cautious auditor preemptively answering referee objections. Honesty about scope is a major asset—especially at *Management Science*—but **repeating the same disclaimers across every section drains confidence and slows the prose**.

Concrete repetition inventory in the main text:

| Caveat / Fact | Number of Main-Text Appearances | Locations |
|:---|---:|:---|
| Proposition 3(iii) uniqueness / mixed strategies / role selection | **6** | `index.qmd:23`, `_introduction.qmd:11`, `_model.qmd:146`, `_model.qmd:260`, `_model.qmd:266`, `_conclusion.qmd:3` |
| Dario's dilemma full numbers (`32%`, `1.3%`, `13%`, `1.8%`, `0.16%`, `11×`) + metric caveats | **4** | `index.qmd:26–27`, `_introduction.qmd:15`, `_valuation.qmd:21, 27, 31`, `_conclusion.qmd:7` |
| "$\hat{\phi}$ is assigned, not observed/evidence" | **6** | `index.qmd:28`, `_introduction.qmd:15`, `_calibration.qmd:3`, `_calibration.qmd:15`, `_calibration.qmd:17`, `_discussion.qmd:9` |
| "Recovery is at most 5% of the claim" | **5** | `_introduction.qmd:13`, `_model.qmd:232`, `_valuation.qmd:37`, `_discussion.qmd:11`, `_conclusion.qmd:5` |
| Pure-power approximation error / not used in main results | **5** | `_model.qmd:128`, `_model.qmd:136`, `_model.qmd:148`, `_model.qmd:158`, `_valuation.qmd:23` |
| "Without a planner's benchmark, cannot say if early entry is socially optimal" | **2** (within 13 lines!) | `_discussion.qmd:5`, `_discussion.qmd:18` |

**Guiding rule for revision:** State each methodological limitation **once, thoroughly and prominently, where it belongs** (the Proposition 3 caveats right after Proposition 3; the assigned-$\hat{\phi}$ caveat once at the top of `Stylized Firm Archetypes`; the single-boundary/par-debt conventions in the end-of-Section-2 conventions summary). Everywhere else (Abstract, Introduction, Conclusion), use a light, natural qualifier (e.g., *"in a numerically verified equilibrium"*, *"assigned to four archetypes"*) rather than re-listing every caveat clause.

### 3.2 Overloaded Theorem/Finding Statements

Compare how cleanly **Proposition 1(i)** and **Lemma 1** read against **Proposition 2(ii)–(iii)**, **Proposition 3**, and **Numerical Finding 1**:

- **Proposition 3** (`_model.qmd:250–265`) is **~800 words of continuous italics**. Part (iii) alone is a **328-word single paragraph** listing all ten grid points of $\lambda$, the exact scan range ("from $0.03$ times the lower of the single firm's triggers $X_H^*$ and $X^*$ to ten times the higher"), baseline values, ratios at multiple $\lambda$'s, and uniqueness disclaimers—which are then immediately *repeated* in the paragraph below (line 266).
- **Proposition 2(iii)** (`_model.qmd:216`) embeds a defensive rebuttal inside the proposition itself ("This is a mechanical relationship, not a statement about optimality: the single firm's optimal training fraction $\phi^*$ does not involve $\ell$, and in the entry equilibrium at baseline the leader's training fraction moves by less than $0.002$...").
- **Numerical Finding 1** (`_valuation.qmd:21`) is a **239-word italicized paragraph** mixing the core economic finding with grid dimensions ("eleven beliefs between $0.02$ and $0.50$, and reference demands $X^*/4$, $X^*/2$ and $3X^*/4$") and sensitivity at $\lambda_{\text{true}} \in \{0.05, 0.20\}$.

**Recommendation:** Keep italicized Proposition and Numerical Finding statements **tight, structural, and memorable** (ideally 2–4 sentences per part). Move baseline numerical examples, scan bounds, grid lists, and "what is not established" caveats into the normal-font discussion immediately *following* the statement. Readers will actually absorb what Propositions 1–3 prove, and the paper will immediately look more like a published *Management Science* / *Review of Finance* article.

### 3.3 Paragraph Density and Pacing

Several paragraphs in the main text and Internet Appendix exceed 250–350 words (roughly a full double- or 1.5-spaced page without a paragraph break), packing multiple distinct claims and dozens of numbers into a single block:

- **Main text walls of text:**
  - `_valuation.qmd:37` (**359 words**) — the entire `Credit Risk at the Model's Policies` subsection in one paragraph!
  - `_model.qmd:260` (**328 words**) — Proposition 3(iii).
  - `_model.qmd:246` (**314 words**) — `First investment and rent equalization`.
  - `_introduction.qmd:15` (**282 words**) — Contribution 3 in the Introduction.
  - `_model.qmd:226` (**268 words**) — `Equity and debt values`.
  - `_introduction.qmd:11` (**253 words**) — Contribution 1 in the Introduction.
  - `_valuation.qmd:29` (**243 words**) — `@fig-investment-dilemma` caption.
  - `_model.qmd:118` (**210 words**) — post-Lemma 1 discussion.
  - `_model.qmd:220` (**190 words**) — post-Proposition 2 discussion (combines four distinct conceptual experiments).
  - `_conclusion.qmd:7` (**200 words**) — Dario's dilemma recap.
- **Internet Appendix walls of text:**
  - `_appendix.qmd:78` (**767 words**) and `L80` (**435 words**) — Lean formalization scope in two giant paragraphs.
  - `_appendix.qmd:707` (**625 words**), `L504` (**560 words**), `L196` (**560 words**), `L559` (**450 words**), `L998` (**443 words**), `L845` (**440 words**).

Breaking paragraphs over ~150–180 words at logical topic shifts (and using concise bullet lists or a compact summary table for the Lean scope in Appendix A) will make the paper feel far lighter and easier to skim without altering a single substantive claim.

---

## 4. Section-by-Section Editorial Review

### 4.1 Title and Abstract (`paper/index.qmd`, `paper/index-blind.qmd`)

- **Title:** *Investing in Artificial General Intelligence* — crisp, evocative, immediately legible. Keep as is.
- **Abstract (`index.qmd:19–28`, 250 words):**
  - *Strengths:* Covers the full scope of the paper cleanly and gets straight to the research question in sentence 1.
  - *Friction points:*
    1. **Sudden benchmark switch (lines 23 vs. 26):** Line 23 says *"At baseline a single firm that can choose its scale when the switch arrives waits for it..."* and line 26 says *"For a single firm with precommitted post-switch scale, believing the arrival rate is 0.02..."* To a reader who hasn't opened the paper, this sounds like a jarring shift of model assumptions mid-abstract.
    2. **Trailing disclaimer (line 23):** Ending the duopoly sentence with *"; the equilibrium is verified numerically, not shown unique"* dampens the finding's impact and spends 8 precious words of a 250-word budget. Replacing it with *"in a numerically verified duopoly equilibrium, one firm invests before the switch..."* stays completely accurate and reads far better.
    3. **Numeric congestion (lines 26–27):** Listing four rates (`0.02`, `0.10`, `0.50`, implied `0.18`), three percentages (`32%`, `1.3%`, `13%`), three matching rules (levels, proportions, expected years), and an `11×` shutdown probability in two sentences is slightly breathless. Consider streamlining to the core contrast (asymmetric value loss in levels and proportions, symmetric in horizon, reversed tail risk) with at most 2–3 anchor numbers.

### 4.2 Section 1: Introduction and Related Literature (`paper/_introduction.qmd`, `paper/_literature.qmd`)

- **Opening (`_introduction.qmd:3–9`):** Strong motivation and clean conceptual framing. Paragraph 2 (line 5, explaining why the training-inference allocation margin makes AI compute investment economically distinctive) is one of the best paragraphs in the paper.
  - *Minor tweak on line 3:* The opening sentence is **72 words long** and stacks three separate CapEx facts with three lengthy footnotes. Splitting it into two punchy sentences (e.g., pausing after the four hyperscalers' CapEx, then introducing Stargate and Anthropic's non-cancellable commitments) will give the paper's very first sentence much stronger rhythm.
- **Contributions (`_introduction.qmd:11–15`):**
  - Lines 11 (253 words) and 15 (282 words) try to carry too much technical freight too early: exact grid cutoffs (`0.034` and `1.60`), exact comparison baselines ("with values measured at half the informed firm's trigger", "upper bounds that ignore the switch"), and multi-clause caveats ("uniqueness is not shown, the symmetric equilibrium in mixed strategies is not solved, and the assignment of roles is a selection"; "because the allocations are assigned, the exercise is not evidence...").
  - *Suggestion:* Cut each contribution paragraph by ~25–30%, focusing on the **economic mechanism** and the **headline magnitude** only, leaving methodological caveats and secondary metrics to Sections 2–4.
- **Related Literature (`_literature.qmd:1–13`):**
  - Very well organized, balanced across Finance, Real Options, Operations Management, and AI Economics, and capped by an incisive synthesis paragraph (line 13).
  - *One structural fix (`_literature.qmd:9`):* Remove the forward cross-reference to `@eq-default-boundary` before Section 2 defines any equations; say *"the default boundary of Proposition 2"* instead.

### 4.3 Section 2: The Model (`paper/_model.qmd`)

Beyond the macro structural recommendations in Section 2.2 (moving `@sec-conventions` to the end of Section 2, promoting Default Risk to its own `###` subsection, folding `#### A closed-form approximation` into `@sec-conventions`, and introducing baseline parameters before the first "at baseline" evaluation), here are specific flow and writing edits inside `_model.qmd`:

- **Line 5:** *"its units are fixed by the capacity normalization of @sec-calibration, so levels below are relative."* Clean, helpful signpost—especially if paired with a brief baseline parameter box/sentence before line 45.
- **Line 45 (L-regime insufficiency):** Good concise explanation of a subtle point; consider checking whether the reader really needs $\beta_L^+ \approx 3.01$ here *before* $Q_L(\beta)$ is defined on line 86 (just say "the positive root $\beta_L^+$ of the L-regime characteristic equation defined below").
- **Lines 88–108 (Proposition 1):** Well structured overall. Removing the parenthetical `(Internet Appendix A, Step 4)` from inside the theorem statement (line 100) and moving the baseline numbers (`$\rho \approx 2.34$`, `$X_H^* \approx 0.0028$`) to line 110 right after the proof pointer will make Proposition 1 cleaner.
- **Line 118 (after Lemma 1):** 210 words combining proof intuition, baseline margin (`1.08`), cutoff (`0.0729`), one-at-a-time sensitivity, value gap (`2%`), L-regime insufficiency intuition, and the single-lump caveat. Split into two paragraphs: (1) economic intuition of Lemma 1, (2) baseline magnitudes and sensitivity.
- **Lines 122–128 (`#### A closed-form approximation`):** Currently sits awkwardly between Remark 2 and Remark 3. Since the pure-power approximation is *not* used in any main result, giving it a dedicated subsection in the middle of the single-firm benchmark signals false importance. Moving it to the end-of-section conventions subsection (`@sec-conventions`) keeps the reader focused on the model of record.
- **Lines 198, 216, 258 (invisible `Lemma 2`):** Three places cite `Lemma 2`, which is defined only in `Internet Appendix A` (`_appendix.qmd:280`). Add *"Internet Appendix A"* at the first mention (line 198) and ideally at each citation, just as the paper already does for `Corollary 1`.
- **Lines 202–222 (Proposition 2 and discussion):**
  - Trim the defensive clause inside Proposition 2(iii) (`_model.qmd:216`) and move the numerical range (`less than 0.002 between \ell = 0 and \ell = 0.65`) into the discussion below.
  - Split line 220 into two paragraphs: one clearly distinguishing the three comparative-statics experiments (fixed policy vs. fixed belief vs. re-optimized $\phi^*(\lambda)$), and one on the baseline thresholds (combining with line 222) and empirical interpretation.
- **Lines 226–232 (`#### Equity and debt values`):** Line 226 is 268 words and combines equity valuation, entry NPV vs. limited liability, unlevered shutdown continuity, debt value, and liquidation recovery `@eq-recovery`. Splitting right before *"Debt is worth..."* gives equity and debt each a clean, scannable paragraph.
- **Line 246 (`**First investment and rent equalization.**`):** 314 words covering mutual waiting $W(X)$, the leader's trigger $X_L$, the rent-equalization trigger $X_P$, preemption vs. second-mover advantage, and the two equilibrium conditions. Split cleanly into two paragraphs: (1) defining $W(X)$, $X_L$ (`@eq-first-investment`), and $X_P$; (2) contrasting $X_P < X_L$ (standard preemption) with $X_L < X_P$ (second-mover advantage) and stating the two equilibrium conditions.
- **Lines 250–266 (Proposition 3 and caveats):**
  - Shorten Proposition 3(iii) from 328 words to ~90–110 words stating the equilibrium structure and key economic properties ($X_L < X_P$, second-mover advantage, pre-switch entry even where the unrestricted single firm waits). Move the ten-point $\lambda$ grid, exact scan bounds, numerical ratios, and uniqueness/mixed-strategy caveats into the post-proposition paragraph (line 266)—eliminating the verbatim duplication between lines 260 and 266!
- **Line 268 (`Remark 4`):** Currently half italicized and half roman within the same paragraph. Either italicize the whole remark to match Remarks 1–3, or start a new paragraph for *"What survives fair pricing..."*.
- **Lines 274–276 (`**The leader--follower scale asymmetry.**` + orphan line):** The run-in bold label after `@fig-competition-effect` feels tacked on, and line 276 (`@tbl-result-taxonomy in Internet Appendix A...`) is a one-sentence orphan closing Section 2. Integrating line 274 as a short discussion paragraph after `@fig-competition-effect` (without a run-in bold label) and folding the `@tbl-result-taxonomy` pointer into the relocated `@sec-conventions` subsection at the end of Section 2 will give Section 2 a crisp, intentional ending.

### 4.4 Section 3: Quantitative Calibration (`paper/_calibration.qmd`)

- **Overall impression:** Clear, candid, and well-written—especially line 21 contrasting Anthropic's implied belief with Amodei's stated probabilities, which is an engaging empirical bridge.
- **Structural & writing issues:**
  1. **Nearly empty final subsection (`### Baseline Results and Sensitivity`, lines 23–27):** Only 140 words total, opening with *"The baseline policies are those reported in @sec-model."* If baseline policies stay in Section 2, rename/merge lines 25–27 into a short `### Normalization and Sensitivity` subsection (or fold into `### Parameters`) rather than keeping a stub `Baseline Results` heading that points backwards.
  2. **Prose-heavy parameter and archetype listings (lines 7–9, 15–19):** Listing four archetypes' $\hat{\phi}$, $\ell$, WACCs, and implied $\lambda$ bands as parallel comma-separated lists in prose forces readers to cross-index positions mentally (*"in that order"*). If page budget permits (after trimming Section 2/6 repetition), bringing a compact 6-row table of baseline parameters + archetype inputs into Section 3 would be the single highest-value readability upgrade in the paper.
  3. **Three repetitions of "assigned, not observed/evidence"** in lines 3, 15, and 17. State it cleanly once in line 3 and once briefly in the inversion takeaway (line 17).
  4. **Clunky footnote cross-reference (line 7):** `([Footnote \ref{fn:wacc}]...)` looks awkward in source and slightly fussy in PDF; referencing `@sec-model` directly is cleaner.

### 4.5 Section 4: Quantitative Implications (`paper/_valuation.qmd`)

- **Overall impression:** Ordering the three subsections by calibration dependence (line 3) is an excellent editorial framing device—it shows referees immediately that the author understands which claims are rock-solid and which are illustrative.
- **Specific flow & writing issues:**
  1. **`### Credit Risk at the Model's Policies` (line 37) is a single 359-word paragraph.** It bundles setup, debt conventions, three numbered findings ("First...", "Second...", "Third..."), ~25 numerical values, and closing caveats into one solid block of text. Break it into four short paragraphs: a 3-sentence setup, then one short paragraph for each of the three findings (with the closing risk-adjusted caveat folded cleanly at the end).
  2. **Misplaced takeaway paragraph in `### Dario's Dilemma` (lines 31 vs. 33):** Line 31 (*"Moderate optimism is cheap in this calibration, and a belief five times the truth is not..."*) is a natural synthesis paragraph, yet it sits *before* the duopoly Dario's dilemma paragraph (line 33), leaving the subsection to end abruptly on raw percentages (*"without debt the five-year probability is $0.84\%$ for the informed leader and $8.7\%$ at $\lambda_{\text{invest}} = 0.50$"*). Move line 31 to the **end** of `### Dario's Dilemma` (expanding it by half a sentence to encompass the duopoly leader) so the subsection closes on its economic takeaway!
  3. **Long caption on `@fig-investment-dilemma` (line 29, 243 words):** Trim redundant phrases (e.g., exact grid point count `121`, repeated cutoff values already clear from the plot) to bring it closer to ~140–160 words while keeping every curve and marker unambiguously defined.
  4. **Numerical precision and formatting slips:**
     - Line 27: `$11.84$ times` and `$9.56$ times` stand out sharply against `"eleven times"` (Abstract/Intro/line 31) and 2-digit rounding everywhere else. Use `"about twelve times"` / `"nearly ten times"` (or `11.8` / `9.6`) for consistency—and note also the subtle mismatch between "eleven times" (omitting switch, $1.80/0.16 \approx 11.25$) in the Abstract/Intro/line 31 and "$11.84$ times" (before switch, $1.20/0.10$) in line 27; making the distinction explicit in one phrase avoids reader double-takes.
     - Line 37: `"$4.8$ times its shutdown boundary against $6.5$ for the single firm and ten for the follower"` — write `$10$` (or `$10.3$`) instead of spelling out `"ten"` beside `$4.8$` and `$6.5$`.

### 4.6 Section 5: Discussion (`paper/_discussion.qmd`)

- **Overall impression:** Concise, grounded, and genuinely thoughtful. `### Limitations` (lines 20–28) hits the right tone—candid without sounding apologetic.
- **Specific structural & writing issues:**
  1. **`### Welfare and the Timing of Investment` (lines 3–5) is an 85-word negative stub.** Its sole point ("I do not solve a planner's problem, so I cannot say whether early entry is socially optimal") is repeated almost verbatim in `### Policy Implications` (line 18: *"without a planner's benchmark the model cannot say whether that is too early"*). Fold the two unique sentences of line 5 into `### Policy Implications` (or `### Limitations`) and delete the stub subsection so Section 5 opens strongly with `### Testable Predictions`.
  2. **Conjecture buried inside the numbered predictions (`lines 9–14`):** Line 9 introduces *"three directional predictions, to which I add one conjecture,"* yet the numbered list puts the conjecture at **item 2**, sandwiched between Predictions 1, 3, and 4! Move the equity-beta conjecture to the end—either as item 4 explicitly labeled a conjecture, or better yet, as a short standalone paragraph immediately following Predictions 1–3.
  3. **Prediction 3 (line 13, 175 words)** is dense for a single numbered bullet; tightening the final sentence or splitting the cross-lab remark slightly will make it easier to parse.
  4. **`### Policy Implications` (line 18, 168 words):** Covers three separate policy domains (financial stability, competition policy, disclosure) in a single paragraph. Splitting into three concise 2-sentence paragraphs (one per policy topic, starting directly with *"On financial stability, ..."*, *"On competition policy, ..."*, *"On disclosure, ..."*—respecting `paper/AGENTS.md`'s no-bold-heading rule) will make each point stand out cleanly.

### 4.7 Section 6: Conclusion (`paper/_conclusion.qmd`)

- **Overall impression:** The opening paragraph (line 3) and the closing two sentences of line 9 (*"The split between training and inference is the decision through which a belief about the switch becomes a position. In this model a firm that is too pessimistic about the timeline pays mostly in expected value, and one that is far too optimistic pays less in value and more in the risk of stopping."*) are **excellent**—memorable, high-altitude synthesis.
- **Two clear flaws to fix:**
  1. **Excessive numerical/caveat recap in lines 5 and 7:** Line 7 (200 words) re-recites the full suite of Dario's dilemma numbers (`32%`, `1.3%`, `0.10`, `32%` and `13%`, `1.8%`, `0.37%`, `0.16%`) along with technical qualifiers (`"for a single firm with precommitted post-switch scale and values measured at half the informed firm's trigger"`, `"upper bounds that ignore the switch"`). By the Conclusion, the reader wants conceptual synthesis, not a fourth recitation of the exact table inputs. Trim lines 5–7 by ~35–40% to state the three trade-offs qualitatively with at most one headline anchor per trade-off.
  2. **New citations in the final paragraph (line 9):** `@deepseek2025r1` and `@cahn2024gap` appear for the very first time in the closing paragraph of the paper! Introducing new references and empirical episodes (DeepSeek, the AI revenue gap) in the Conclusion breaks standard academic flow. Either introduce them in Section 1 / Section 5 (`Limitations`) or remove the citations from line 9 and keep the final paragraph purely thematic.

### 4.8 Internet Appendix Organization and Main-Text Handoffs (`paper/_appendix-cover.qmd`, `paper/_appendix.qmd`)

- **What works well:**
  - The cover page (`_appendix-cover.qmd`) with its `etoc` appendix-only table of contents and the opening roadmap paragraph (`_appendix.qmd:18`) make the 120-page e-companion dramatically easier to navigate.
  - `@tbl-parameters`, `@tbl-notation`, `@tbl-result-taxonomy`, and `@tbl-domains` are extraordinarily thorough reference tools for referees.
- **Structural & readability improvements:**
  1. **Misplaced numerical section inside Appendix A (`Proofs and Supporting Derivations`):** Lines 364–447 place **Numerical Finding 1 (Dario's dilemma)**—with three large numerical tables (`@tbl-dilemma`, `@tbl-dilemma-pairs`, `@tbl-dilemma-tail`)—inside the *Proofs* section, even though line 366 explicitly states *"Numerical Finding 1 is a computation in the exact problem, not a derivation,"* while the duopoly version of Dario's dilemma lives far away in **Appendix E** (lines 1080–1113)! Moving single-firm and duopoly Dario's dilemma together (either into Appendix B or into a dedicated appendix section) would make the appendix architecture much more intuitive.
  2. **Redundant qualitative discussion tail in Appendix E (lines 1114–1128):** The final eight short blocks of Appendix E (*Alternative regime structure*, *Endogenizing the arrival rate*, *Testable predictions*, *Financing structures beyond public debt and equity*, *Further limitations of the contest specification*, *Regime reversal*, *International dynamics*, *An empirical companion*) heavily duplicate `_discussion.qmd`—in some places nearly sentence-for-sentence (compare `_discussion.qmd:26–28` with `_appendix.qmd:1120–1122`). Prune the verbatim overlaps and keep only genuinely *additional* material (e.g., the three-regime ladder discussion, the empirical companion note, and extra detail not in Section 5).
  3. **Extreme paragraph lengths:** As noted in Section 3.3, `_appendix.qmd` contains multiple 440–767 word paragraphs. The biggest win for referee friendliness is converting the **1,200-word Lean formalization scope** (lines 78–80, currently just two giant paragraphs!) into a **compact 2-column table or bulleted breakdown by Proposition/Lemma** ("Formalized in Lean 4" vs. "Proved on paper / Numerical"). That will take a referee 30 seconds to audit instead of 5 minutes of dense reading.
  4. **Unlettered opening section:** `### Parameters and Notation` sits before `### A. Proofs and Supporting Derivations`. This is fine, though labeling it `### Notation and Parameter Summary` (or making it Appendix A and shifting A–H to B–I, though that requires updating cross-references) is cleaner; keeping it unlettered as a "Reference Tables" front section works well as long as the roadmap sentence (line 18) mentions it explicitly alongside A–H.

---

## 5. Minor Prose, Formatting, and Notation Checklist

A quick-hit list of concrete editorial polish items found across the manuscript:

1. **Theorem-header formatting inconsistency (`_model.qmd:112`):** `**Lemma 1 (Scale chosen at the switch).**` bolds the parenthetical title and period, whereas Assumption 1, Propositions 1–3, and Remarks 1–4 format as `**Proposition 1** (Title).`. Change to `**Lemma 1** (Scale chosen at the switch).`.
2. **Half-italicized Remark 4 (`_model.qmd:268`):** Italicization stops mid-paragraph after `4.3.*`, leaving the rest of the same paragraph in roman font. Either italicize the entire remark or break *"What survives fair pricing..."* into a new paragraph.
3. **Unlocated `Lemma 2` citations (`_model.qmd:198, 216, 258`):** Add `Internet Appendix A` when citing `Lemma 2` (since Lemma 2 is not in the main text), matching the convention already used for `Corollary 1`.
4. **Forward equation reference in Section 1 (`_literature.qmd:9`):** Replace `@eq-default-boundary` with *"the default boundary of Proposition 2"* so Section 1 does not cite a Section 2 equation number.
5. **Cross-section footnote pointer (`_calibration.qmd:7`):** Replace the raw-LaTeX conditional footnote reference with a simple pointer to `@sec-model`.
6. **Number/word parallelism (`_valuation.qmd:37`):** Change `"$4.8$ times its shutdown boundary against $6.5$ for the single firm and ten for the follower"` to `"$4.8$ times its shutdown boundary against $6.5$ for the single firm and $10.3$ for the follower"` (or `$10$`).
7. **Precision consistency (`_valuation.qmd:27`):** `$11.84$ times` and `$9.56$ times` carry four/three significant digits where surrounding prose uses 1–2 (`eleven times`, `1.8%`, `0.16%`). Round to match (`about twelve times` / `nearly ten times`, or `11.8` / `9.6`) and clarify the omit-switch vs. before-switch distinction relative to line 31's "by eleven."
8. **New citations in Conclusion (`_conclusion.qmd:9`):** Move `@deepseek2025r1` and `@cahn2024gap` out of the final paragraph of the Conclusion (into Section 1 or Section 5 `Limitations`).
9. **Minor notation overloading across main text and appendix:**
   - `$g(\phi)$` (allocation factor in Proposition 1) vs. `$g$` (scale-gap index in Internet Appendix G)—already flagged in `@tbl-notation:70`, but renaming the scale-gap index (e.g., $s_{\text{gap}}$ or $\mathcal{G}$) would remove the clash cleanly.
   - `$\kappa$` is used for both the cost-rescaling factor in Internet Appendix C (`_appendix.qmd:908`) and late-training effectiveness in Internet Appendix E (`tbl-capability`). Using a distinct symbol in one of the two appendix blocks eliminates any chance of confusion.
10. **Run-in bold label at end of Section 2 (`_model.qmd:274`):** `**The leader--follower scale asymmetry.**` appears after `@fig-competition-effect` (outside the pre-Proposition 3 setup block where run-in labels are used). Removing the bold pseudo-heading here—or converting it into a clean prose transition—will make the end of Section 2 flow smoothly.

---

## 6. Prioritized Action Plan (Page-Budget Aware)

Because the blind manuscript currently sits at **42 pages** (right at the top of the ~38–42 page target for initial submission, with a 32-page cap on invited revisions), the edits below are ordered to **improve flow while staying net page-neutral or saving 1–2 pages**:

### Tier 1 — High-Impact Structural Moves (Biggest Readability Upgrade)
1. **Move `### Approximations and operating assumptions` (`@sec-conventions` + `@tbl-conventions`) to the end of Section 2**, folding `#### A closed-form approximation` and the orphan `@tbl-result-taxonomy` sentence into it.
2. **Introduce the baseline parameter values before the first "at baseline" evaluation in Section 2** (either via a compact 3-line sentence/box at the top of `Single-Firm Benchmark`, or by moving a tight Baseline Parameters table into the main text) and clean up the stub `### Baseline Results and Sensitivity` heading in Section 3.
3. **Split `### Duopoly with Default Risk` into two peer `###` subsections** so Default Risk / Faith-Based Survival does not interrupt the Duopoly entry-game narrative.
4. **Tighten Proposition 3 and Numerical Finding 1** by moving grid lists, scan bounds, and repeated caveats out of the italicized statements into a single crisp post-statement paragraph.

### Tier 2 — Prose Tightening & Pacing (Net Page Savings: ~1.5–2.5 Pages)
5. **De-duplicate defensive caveats** across the Abstract, Introduction, Model, Calibration, and Conclusion (state each caveat thoroughly *once*, use light qualifiers elsewhere).
6. **Break monolithic paragraphs**: split `_valuation.qmd:37` (359 words) into 4 short paragraphs; split `_model.qmd:118, 220, 226, 246`; trim `_introduction.qmd:11, 15` and `_conclusion.qmd:5–7`.
7. **Fix Section 4–6 structural seams**: move `_valuation.qmd:31` to the end of `Dario's Dilemma`; fold `_discussion.qmd:3–5` (`Welfare`) into `Policy Implications`; move the equity-beta conjecture out of the middle of the numbered predictions list; split `Policy Implications` into three short paragraphs; move `@deepseek2025r1` and `@cahn2024gap` out of the Conclusion's last paragraph.
8. **Optional (using freed page budget):** Add one compact **Baseline Parameters & Archetype Inputs** table in Section 3 so readers don't have to parse parallel 4-tuples in prose.

### Tier 3 — Appendix Navigation & Quick Polish
9. **Convert the 1,200-word Lean scope block** (`_appendix.qmd:78–80`) into a scannable table or structured bullet list; break 450–625 word paragraphs in Appendices A, B, C, and E; relocate Numerical Finding 1 out of Appendix A (Proofs) and prune verbatim overlaps between `_discussion.qmd` and the tail of Appendix E.
10. **Apply the 10-item minor polish checklist** (Section 5 above: Lemma 1/2 formatting, Remark 4 italics, precision consistency, `$10$` vs. `ten`, forward `@eq-default-boundary` in Section 1).
