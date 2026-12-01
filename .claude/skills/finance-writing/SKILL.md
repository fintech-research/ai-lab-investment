---
name: finance-writing
description: Draft or revise academic finance prose - paper sections, abstracts, and exhibit captions/notes - to the house standard - clear economic argument, claims matched to evidence, strong verbs, stable terminology, budgeted em-dashes. Use whenever writing new paper text or rewriting/tightening existing text in a paper directory, or when Vincent pastes a passage to fix. Full style guide in reference.md.
---

# Writing academic finance prose

Apply this skill when drafting or revising paper text: sections, abstract,
introduction, exhibit captions and notes, or isolated passages Vincent
pastes in. The objective is not shorter prose; it is an economic argument
that is easier to understand, evidence that is easier to evaluate, and a
paper that is easier to navigate.

`reference.md` in this directory is the full style guide. Read it before
any substantial job (a full section or more, or a whole-paper pass). For a
paragraph-level touch-up the short form below is enough.

## Procedure (per passage)

1. Identify the passage's function (motivation, result, interpretation,
   robustness, ...) and its principal claim. If the claim is ambiguous,
   flag the ambiguity; do not polish a sentence whose claim is unclear.
2. Check every verb against what the design establishes: documents / is
   associated with / is consistent with / suggests / identifies / causes
   are different claims. Downgrade language stronger than the evidence.
3. Reorganize: main point first; question before answer; result before
   interpretation; a qualification right after the claim it qualifies.
4. Rewrite with concrete nouns (name the variable, not "market
   conditions"), strong verbs (estimate, document, reduce, not "conduct an
   estimation of"), active voice where the actor matters, and the paper's
   established terminology (never vary a term for elegance).
5. Compress: cut ceremonial framing ("it is important to note"), stacked
   hedges (one precise qualification beats three vague ones), and words
   that change nothing. Keep every qualification that carries a real
   limitation.
6. Finance-precision check: units, horizons, samples, benchmarks; return
   type (raw/excess/abnormal, log/arithmetic); price-vs-probability
   language stated with its assumptions; the specific liquidity measure
   named, never "liquidity" as a catch-all.
7. Read for flow: each sentence should create the reason for the next.

## Non-negotiables (house rules)

- One paragraph = one unbroken line in the source; never hard-wrap prose,
  and never reflow paragraphs you are not otherwise changing.
- Em-dashes budgeted: at most 5 constructions per paper, at most 1 per
  page, none in abstracts.
- Never overstate: the fix for a too-strong claim is hedging that claim,
  not adding caveats elsewhere.
- Preserve meaning; never invent claims, citations, mechanisms, numbers,
  or institutional details; never change existing cite keys.
- No citations in abstracts; related in-team papers cited third-person
  author-year only.
- Captions and notes follow the exhibit conventions in reference.md:
  notes procedural not interpretive, units in the table, standalone
  readability.

Repo-specific rules layered on top of the above live in `paper/AGENTS.md`
and override it on conflict. The ones that bite most often: no
`**Bold text.**` pseudo-headings in the main body (they *are* the
convention in `_model.qmd`'s preemption derivation and in
`_appendix.qmd`); `_appendix.qmd` is always "Internet Appendix", never
"Appendix"; cross-references use Quarto syntax (`@eq-`, `@fig-`,
`@tbl-`); results are Propositions 1 to 3 and Numerical Finding 1, and a
numerical finding is never promoted to a proposition; any edit to a
section include must be mirrored between `index.qmd` and
`index-blind.qmd`.

## Parallel delegation

When the job spans several section files ("tighten the whole paper",
"apply the style guide to sections 2 through 5"), fan out sub-agents
instead of working serially:

- One agent per section source file (`_*.qmd` here; `.tex` in LaTeX
  repos), all launched in a single message.
  Each prompt gives the absolute path of its file, the absolute path of
  this skill's `reference.md` (read it first), the specific instruction
  (tighten / rewrite / draft), and the non-negotiables above. Never
  assign two agents to the same file.
- Captions and notes across all exhibits can be one more parallel agent
  when they need work; caption sources often live in the table fragments
  and figure wrappers, not the section files.
- After the agents return, do the cross-section pass yourself, because
  per-section agents cannot see it: terminology drift between sections,
  transitions at section boundaries, duplication across abstract,
  introduction, and conclusion, and the paper-wide em-dash budget.
- For a single section or less, edit directly; delegation is not worth
  the overhead.

## Output behavior

- File edits: minimal diffs; leave untouched text byte-identical.
- Revised text returned in chat: the revised passage first, then a short
  note on substantive or structural changes only, then any claim that
  looks overstated or ambiguous. No commentary on minor wording choices.
