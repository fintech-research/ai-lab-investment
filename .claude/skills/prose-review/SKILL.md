---
name: prose-review
description: Prose-focused review of the paper in `paper/` - argument clarity, claim calibration, wording, terminology, and exhibit captions/notes - written as a numbered report under `reports/`. Complements paper-review, which validates results against code and the Lean proofs; this skill never verifies numbers, recomputes anything, or traces exhibits to code. Fans the review out to parallel sub-agents.
---

# Reviewing a paper's prose

Produce a review of how the paper is written, not whether it is right.
The results-focused `paper-review` skill owns correctness; this skill owns
the writing, including exhibit captions and notes.

## Scope boundary

In scope: argument clarity and paragraph structure, claim strength versus
the stated design, wording and compression, terminology and notation
stability in prose, section-specific conventions (title, abstract,
introduction, conclusion), caption and note quality, and the house
conventions (em-dash budget, hard-wrap, abstract citations, blind-review
hygiene, attribution).

Out of scope (paper-review's job): tracing exhibits to code, recomputing
anything, verifying magnitudes, checking the Lean proofs, auditing the
calibration. When the truth of a claim is in doubt, write "check against
exhibit/code" and move on; never let a sub-agent burn time in `src/`,
`lean/`, or `notebooks/`.

## Ground rules

- **Read-only.** No file edits, no pipeline runs.
- **Independence.** List `reports/` to pick a non-colliding filename, but
  do not read existing reports or root-level review files.
- **Specificity.** Every finding gives a location (file and line, or
  section plus a short quote), the issue, a category, and a suggested
  rewrite where possible.

## Build the map

1. Read `paper/AGENTS.md` first: it carries the repo's own writing rules
   (bold pseudo-headings, "Internet Appendix", result labelling, the
   `index.qmd`/`index-blind.qmd` include parity) and those are review
   criteria here, not background.
2. Start from `paper/index.qmd` and follow its `{{< include >}}` chain to
   list the section files in reading order. Note that
   `_introduction.qmd` itself includes `_literature.qmd`, and that
   `_appendix.qmd` (the Internet Appendix, sections A to H) is in scope
   for prose too.
3. Locate caption and note sources: figure and table captions live in the
   `#| fig-cap:` / `#| tbl-cap:` chunk options and Quarto div blocks
   inside the section `.qmd` files, not in a separate fragment
   directory. Figures themselves are PDFs under `paper/figures/`.
4. From the abstract and introduction, write down the paper's defined
   terms and notation: regime labels, trigger and capacity symbols, the
   training fraction, the named results (Propositions 1 to 3, Numerical
   Finding 1, Dario's dilemma), units and horizons. Every sub-agent gets
   this list so terminology checks share a baseline.
5. Resolve the absolute path of the style guide: `reference.md` next to
   the `finance-writing` skill (in this repo,
   `.claude/skills/finance-writing/reference.md`; if the skills are
   installed globally, under `~/.claude/skills/`).

## Fan out (single message, all agents in parallel)

Launch all sub-agents in one message so they run concurrently:

1. **Section agents**, one per section file; merge files under roughly
   120 lines with a neighbor so no agent gets a trivial slice. Prompt
   template:

   > Review the prose of `<absolute path>` (a section of an academic
   > finance paper) against the style guide at `<absolute path to
   > reference.md>`; read the guide first. Judge the writing only: do not
   > verify results, trace numbers to code, or read source code. The
   > paper's defined terms are: `<list>`. Return a numbered list of
   > findings, each formatted as: [category] file:line, "short quote",
   > issue, suggested rewrite. Categories: claim-strength, structure,
   > wording, terminology, grammar. Make no edits. Report only findings
   > you would act on; no praise, no summary of the section.

2. **Captions agent**: every `fig-cap`, `tbl-cap`, and note block across
   figures and tables, checked against the guide's captions section:
   title phrase states the object not the conclusion, notes procedural not
   interpretive, units in the table not the caption, standalone
   readability, terminology identical to the body text, parallel captions
   across related exhibits.
3. **Cross-cutting agent**: reads the whole paper in section order for
   what per-section agents cannot see: terminology drift across sections;
   redundancy across abstract, introduction, and conclusion; repeated
   sentence openings and mechanical transitions; headline numbers quoted
   inconsistently between sections; em-dash count against the budget (at
   most 5 per paper, at most 1 per page, none in the abstract);
   hard-wrapped paragraphs in the source; in-team papers not cited
   third-person author-year; `_appendix.qmd` material referred to as
   "Appendix" rather than "Internet Appendix"; main-text stubs that no
   longer match the Internet Appendix sections they point to (F to H were
   demoted from the main text); `**Bold text.**` pseudo-headings in the
   main-body files.

## Consolidate

- Dedupe: section and cross-cutting agents will overlap; keep one finding
  per underlying issue.
- Order findings by position in the paper and number them sequentially
  (the consolidate-reports skill expects numbered findings).
- Grade each finding: **substantive** (claim too strong, argument
  unclear, structural problem), **wording**, or **minor** (grammar,
  typos, mechanics).
- Drop pure-taste findings with no rule of the guide behind them.

## Output

Single Markdown file at `reports/prose_review_<identifier>.md` (short
lowercase identifier, e.g. `claude`). Skeleton:

- **Executive summary**: overall prose assessment, the 3 to 5 issues that
  matter most, sections ranked by how much rewriting they need.
- **Findings**: abstract first, then section order, then captions and
  notes, then cross-cutting; numbered continuously; each graded and
  formatted as location, quote, issue, suggested rewrite.
- **House-conventions check**: em-dash count, hard-wrap, abstract
  citations, blind-review hygiene, attribution, plus the `paper/AGENTS.md`
  rules (no bold pseudo-headings in the main body, "Internet Appendix"
  naming, result labelling); pass or fail each.

Do not apply fixes as part of the review. If Vincent then asks to fix,
use the finance-writing skill and its parallel per-section edit pattern,
working from the report.
