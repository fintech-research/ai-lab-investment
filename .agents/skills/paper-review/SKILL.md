---
name: paper-review
description: Referee-grade review of a research paper in the current repo — validation that the code or derivations actually produce what the paper claims, plus a full paper review — written as a numbered report under reports/. Derives its own review brief from the paper and repo on every run rather than relying on REVIEW_INSTRUCTIONS.md. Use when Vincent says "follow the instructions in REVIEW_INSTRUCTIONS.md", "review the paper", "you are <agent name>, this is round N", or asks for a review pass before submission.
allowed-tools: Read, Write, Bash, Glob, Grep, Agent
---

**Arguments:** `$ARGUMENTS` — which paper, which round, and which agent identity
I gave you (e.g. "you are claude-fable-r2, round 005").

Two halves: **validation** (does the code or the derivation faithfully produce
what the paper claims?) and **paper quality** (referee for a top journal).

**Derive the review brief yourself, every run.** Papers change too much
between rounds for a hand-written brief to stay current, so do not rely on a
`REVIEW_INSTRUCTIONS.md`. If one exists, treat it at most as a hint about the
authors' worries: check every section name, exhibit label, appendix letter,
number, and module path it mentions against the `.tex` before using it, and
note in the report when it is stale. If the repo ships a
`review-instructions-writing` skill, apply its method (spine, load-bearing
choices, modules by role, dimensions, report skeleton) in working notes
instead of writing a file. In revise-and-resubmit rounds, find the editor and
referee letters yourself (`reports/`, `letters/`, `rr/`, or ask). A repo may
also ship its own `paper-review` skill with repo specifics; that one wins.

## Ground rules

- **Static review.** I do not have the large datasets on this laptop. Unless the
  session says data is present, do not run the pipeline or recompute exhibits.
  The shipped figure PDFs and `.tex` table fragments are the artifacts under
  review; trace them back to the code that made them. Read-only commands.
  When something cannot be checked without running code, write "could not be
  verified without data access" — **never fabricate verification.**
- **Independence.** List the reports directory to avoid a filename collision,
  but do not read the other agents' reports. I run several agents in parallel
  precisely so the reports are independent; consolidation happens afterwards.
- **Specificity.** Every finding cites a file path, a line number, and a section
  or exhibit label, and gets a suggested fix where one exists. Grade findings
  pass / has issues / could not verify.
- **Assess merit, do not just flag.** A long list of things that turn out to be
  fine is worse than a short list that is right.

## Build the map before judging anything

1. Open the main `.tex` and follow the `\input` chain (sections, figures,
   tables, appendix, internet appendix) to get the *true* section sequence and
   exhibit set. Treat `MANIFEST.md`, `REPRODUCING.md`, and anything under
   `docs/` as hints to verify against the tex, not as truth.
2. From the abstract, introduction, and conclusion, write down the paper's
   **spine**: the handful of mutually reinforcing results the conclusion rests
   on, and the load-bearing methodological choices behind them. The spine gets
   the deepest audit; everything else gets a lighter pass.
3. For each exhibit, locate its producer (`rg` the output filename across the
   source tree) and the analysis module behind it.
4. Collect every number quoted in the abstract, introduction, body, and
   conclusion, and the exhibit cell or exported numbers file it should come
   from. A prose number with no producer is a finding.
5. Turn the spine and load-bearing choices into the review dimensions (one
   per load-bearing choice, one per spine block, plus data construction,
   timing, code quality) and generate the Part 1 report headings from them.
   State this derived brief in a short paragraph at the top of the report.

Also check branch state first (`git fetch`, behind/ahead of `origin/main`).
Compiling the paper and rendering figure PDFs to PNG are fine **in a scratch
copy under `/tmp`**: compile to catch undefined references and overfull
tables, and look at every figure, since prose that misdescribes its figure is
a common finding.

**Fan out.** For an empirical paper, delegate the Part 1 audits to parallel
read-only sub-agents, one per dimension, each with a self-contained prompt
(files and line ranges, claims and numbers to check, static-only rules, "do
not read reports/", required output format). Do the Part 2 reading yourself
meanwhile. Sub-agent findings are leads: re-check every Critical or Major one
yourself against the code or committed artifacts before reporting it.

## Part 1: validation

For empirical papers, audit implementation against claim:

- **Data construction**: sample filters against the attrition table cell by
  cell; data-quality filters; as-of matching; sample-period boundaries;
  provenance claims about what is new versus reused.
- **Methodology**: definitions, sign conventions, units, aggregation level, and
  whether each headline number in the prose traces to the exhibit cell it cites.
- **Strict timing**: anything entering a regression must be lagged strictly
  before the event it predicts. Hunt for leakage paths. On determinants tables,
  right-hand-side variables are lagged (t−1, not t).
- **Static code quality**: silent filters and `dropna` on the path from raw to
  final frame, join boundary handling, caching correctness, seeding of
  bootstraps and simulations, test coverage of load-bearing logic.

For theory and simulation papers:

- Re-derive the propositions independently and check each step, including the
  ones the paper compresses. Check that stated properties match what is proved.
- Where a `proofs/` Lean 4 package exists, confirm it builds and that it is a
  faithful formalisation of the equations in the paper — a green build of the
  wrong statement is the failure mode to look for.
- For calibrations and simulations: are the parameter choices stated, is the
  seeding reproducible, and is the exercise described as illustrative rather
  than as structural estimation?

## Part 2: paper review

- **Content**: motivation, contribution against the literature, institutional
  background, narrative cohesion across the actual section sequence,
  descriptive-versus-causal discipline, whether the abstract stands alone.
- **Writing — three separate passes, reported under separate headings, not
  merged**: (1) grammar, typos, and LaTeX defects with location and fix;
  (2) flow and consistency — do headline numbers agree across abstract, intro,
  body, captions, and conclusion, and do caveats travel with their claims;
  (3) notation — symbols, units, bin and horizon definitions, labels, and sign
  conventions used identically in text, captions, notes, and equations.
- **Overstated claims** are a first-class finding. Flag anywhere the text
  asserts what the evidence only suggests.
- **Figures**: audit every caption block against what the figure shows and what
  the producer computes (binning, weighting, CI method, filters, sample
  period). Trace at least three figures end to end, chosen to exercise
  different data paths. Sweep for orphan figure files no `.tex` references.
- **Tables**: caption and notes against code (denominators, ddof, weighting,
  cutoffs, granularity wording); in-text numbers against cells; internal sanity
  (shares sum, counts consistent, stars match thresholds); cross-table
  definition consistency; orphan fragments. Flag tables that overflow the page
  or break across pages.
- **Robustness**: do the headline conclusions survive the shipped alternative
  cuts? Items deliberately deferred in MANIFEST are limitations, not defects.
- **Journal fit**: contribution significance, rigor of inference, and a target
  journal recommendation with justification.

In a revise-and-resubmit round, add a section walking the editor's and
referees' comments one by one: how the current draft addresses each, or that it
does not yet. The editor's comments outrank the referees'.

## Output

One Markdown file at `<paper>/reports/[round_NNN/]review_report_<identifier>.md`,
where the identifier is the short agent name I gave you (`claude`, `codex`,
`fable`, `claude-fable-r2`).

Skeleton: Executive Summary (verdict on correctness, submission readiness, the
single biggest concern); Part 1 with one heading per audited area; Part 2 with
Content / Writing Quality (three pass subheadings) / Figures / Tables /
Robustness / Journal Fit; Summary of Issues split Critical / Major / Minor;
Overall Recommendation. **Number every issue** so I can refer to them by number
afterwards. Do not pad a section that has nothing material in it.

## What happens next

I usually run several agents, then ask for `consolidate-reports` to merge them,
then `plan-issues` to file the accepted findings. Expect only some of your
findings to be accepted — write them so each can be judged on its own.
