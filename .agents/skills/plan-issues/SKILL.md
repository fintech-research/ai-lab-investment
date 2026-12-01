---
name: plan-issues
description: Turn a review, report, plan document, or discussion into a GitHub umbrella issue with one labelled sub-issue per logical task. Use when Vincent asks to create an umbrella issue, break work into sub-issues, file a plan on GitHub, or turn report findings into trackable issues.
allowed-tools: Read, Write, Bash, Glob, Grep
---

**Arguments:** `$ARGUMENTS` — the source (a report path, an issue number, "your
recommendations", "our discussion").

I plan in GitHub issues, not in chat. Convert the source into a tracked plan.

## Structure

1. **One umbrella issue** stating the goal and the sequence, with a comment
   explaining the context (which revision round, which referee letter, which
   review report this came from).
2. **One sub-issue per logical task**, properly linked as sub-issues of the
   umbrella — not just mentioned in a checklist. Order them by dependency.
3. Group related items into a single issue rather than filing near-duplicates.
   Two issues about the same table are one issue.
4. Consider a milestone when the work is a full revision round.

## Sub-issue content

Each sub-issue must be self-contained enough to hand to an agent with no
conversation context: which files, which table or figure by name and label,
which section, what "done" looks like. If a task came from a review comment,
quote the comment and say **"first assess whether the comment is valid"** —
several are not, and I do not want changes made on autopilot.

## Labels

Create labels as needed. Always apply:

- a label per paper or component in multi-paper repos
- **a label for tasks blocked on data I do not have yet** (e.g. `data-needed`,
  `silicon-data`) so those can be skipped cleanly
- a label for work deliberately deferred (scaling, post-MVP)

Say which tasks are unblocked and which are waiting on data.

## After filing

Report the umbrella number and the sub-issue list. Then ask whether to start
implementing, unless I already said to proceed — in which case go straight into
the `issue-to-pr` loop, one sub-issue at a time, each on its own branch, merged
by PR before moving on.

## When the source is a plan document

If I point you at a `.md` or `.tex` plan (mine, a co-author's, or your own
earlier report), read it fully first and reconcile it against the current state
of the repo. Flag anything in the plan that is already done or no longer
applies instead of filing it.
