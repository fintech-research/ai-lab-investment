---
name: consolidate-reports
description: Read several independent AI review reports of the same paper and write one consolidated report — common comments first, each numbered, each assessed on merit, each with suggested fixes. Use when Vincent has multiple reports in a directory (from different agents or models) and wants them merged into one.
allowed-tools: Read, Write, Bash, Glob, Grep
---

**Arguments:** `$ARGUMENTS` — the directory holding the reports, or the round.

My routine: several agents review the same paper independently against
`REVIEW_INSTRUCTIONS.md`, each writing its own report. This consolidates them.

## Read everything first

Read every report in the directory in full, plus the paper itself — you need the
paper to judge whether a comment is actually right. Where the reports came from
a referee or editor letter, read that letter too; comments that address an
explicit referee point outrank comments that do not.

## Structure of the consolidated report

Order by **agreement first, then severity**:

1. Comments flagged by all or most reports — these carry the most weight.
2. Comments flagged by a few.
3. Comments flagged by one, if they survive assessment.

**Number every comment `C1`, `C2`, ...** — I refer to them by number
afterwards ("implement your suggestions for C2, C3 and C4"), so the numbering
must be stable and unambiguous.

For each comment:

- What it is, with file paths, line numbers, and exhibit or section labels.
- **Which reports raised it.**
- **Your own assessment of the merit.** This is the part I actually want. Say
  plainly when a comment is wrong, already addressed, or based on a misreading
  — do not launder every flagged item into a task.
- **One to three concrete suggested actions.** If you have no idea how to
  improve it, say so rather than inventing something.

## Rules

- Verify against the code and the paper, not just against the other reports.
  Reports repeat each other's mistakes.
- Do not fabricate verification. If it needs data this laptop does not have,
  write "could not be verified without data access".
- Note where reports contradict each other, and say which is right.
- Keep it skimmable — I read this to decide what to file as issues.

## Afterwards

Write the consolidated report into the same directory as the inputs, then
commit **all** the reports (the originals I did not write, plus yours) and push.
If I ask for a PDF, render with `pandoc`.

The usual next step is `plan-issues` to turn the accepted comments into an
umbrella issue with sub-issues — expect me to ask for that, and expect me to
accept only some of the comments.
