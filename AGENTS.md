# AGENTS.md — Investing in Artificial General Intelligence

A real-options model of irreversible compute investment by AI laboratories, with regime-switching demand, a duopoly entry game, endogenous default, and a training-inference allocation. Delivers a closed-form training fraction and post-switch policy, the entry equilibrium at X_L (competition brings investment forward of the switch, with a second-mover advantage at X_L), faith-based survival, and Dario's dilemma (the cost of a mistaken belief about the arrival rate, compared in levels, logs and expected years).

**Status (2026-12-19):** the revision after the four-report review of 2026-11-01 (umbrella #171) and all five follow-up tightening sub-issues under umbrella #240 are implemented: #241 added allocation-only belief mismatch (`AllocationDilemma.lean`), #242 pruned the levered entry game, par-debt subsidy, Remark 4, and double-capped recovery (`eq-recovery`) from the paper to the unlevered shutdown boundary + compact fair-debt financing sensitivity (`tbl-financing`, `valuation.format_financing_table`) while keeping Python credit helpers and slide figures intact, #243 retired the pure-power ghost benchmark from the main text and replaced assigned lab archetypes with `@tbl-calibration` and `@eq-belief-map`/`@tbl-belief-map`, #244 restructured the manuscript installed-firm-first (Section 2 `_model.qmd` + `_calibration.qmd` demoted to §2.5: four `(A2)`-free closed forms, Propositions 1–3 & Corollary 1; Section 3 `_entry.qmd`, renamed from `_valuation.qmd`: numerical timing, scale, and duopoly entry extension with a single unrestricted single-firm benchmark Lemma 1, analytical Proposition 4, Numerical Findings 1–2, exit-rights parity, continuation-$W$ sensitivity `@tbl-continuation-w`, and auxiliary precommitted-scale single-firm policy demoted to Proposition IA.1 in Internet Appendix A), and #245 synced figures, tests, docs, bibliography, and submission materials (followed by moving §3.5 conventions to Internet Appendix B, cutting former Internet Appendix F and G and re-lettering H to F, streamlining Internet Appendix A–E, and tightening the abstract to 150 words; audited blind build: 39-page manuscript — 35 text + 4 references — and 101-page e-companion). Not yet submitted: open items are Vincent's checks in `TO_VERIFY.md`, the eight still-open #220 sub-issues (#225, #226, and #231 addressed in #244 and ready to close once merged to `main`; #228 partially realized via #233 and #241; #227, #229, #230, and #232 still open), and the portal steps of #95. Parts of the closed-form algebra are machine-checked in Lean (scope in `lean/README.md`). The target-journal ladder (Management Science, then JFQA, then Review of Finance, confirmed on 2026-11-19) and the remaining pre-submission checklist live in `submission/README.md`; consult it before making claims about journal fit.

## Commands

All commands use `just` (task runner) and `uv` (Python package manager). `just help` lists every recipe.

- `just check` — lint, format, typecheck (pre-commit + ty)
- `just test` — pytest with coverage (deselects tests marked `slow`); `just test-slow` runs those too (they re-solve equilibria of the exact preemption game, minutes each)
- `just dilemma-grid` — recompute the cached duopoly Dario's dilemma (`models/duopoly_dilemma.json`, about fifteen minutes on 8 workers)
- `just duopoly-grid` — recompute the cached duopoly equilibria behind the paper, reusing the cached rent-equalization triggers (about an hour on 8 workers); `just duopoly-grid-fresh` re-solves those too (several hours)
- `just run-pipeline` — full analysis pipeline (`uv run python -m ai_lab_investment`)
- `just run-sweep` — robustness sweeps of Internet Appendix D and E at the model of record: ±25% one at a time and the joint Sobol sweep (a few minutes; duopoly objects read from the cache). `just sweep-joint-grid` rewrites the cached joint single-firm sweep (`models/robustness_joint.csv`), `just sweep-duopoly-grid [retry|fresh]` solves the duopoly cells missing from `models/robustness_duopoly.json` (resumable; about two hours on 8 workers from scratch)
- `uv run pytest tests/test_file.py::test_name` — single test
- `just render-paper` / `just render-slides` — Quarto builds (output in `_output/`)
- `just build-replication-package` — referee-facing zip (Lean project + equation listing)
- `cd lean && lake build` — kernel-check the Lean proofs (see `lean/README.md`)

Use the Context7 MCP tool to look up library documentation before writing code.

## Architecture

**Pipeline entry point:** `src/ai_lab_investment/__main__.py` → `pipeline.py` (Hydra, `conf/config.yaml`). The pipeline runs four exploratory phases (`phase1_base_model`, `phase2_duopoly`, `phase4_calibration`, `phase5_valuation`) plus the `robustness_sweep` task backing Internet Appendix E, each toggled by a `tasks.*` flag and overridable via CLI (e.g., `tasks.phase2_duopoly=false`). It writes to `RESULTS_DIR`; the *paper* figures are produced separately by `paper/generate_figures.py`.

**Core model hierarchy:**
`models/parameters.py` → `base_model.py` (single firm) → `duopoly.py` (2 firms) → `valuation.py` (credit risk, dilemma)

The duopoly model of record is the entry game in the exact primitives: `DuopolyModel.solve()` (engine in `preemption_exact.py` and `preemption_levered.py`, equilibria cached in `models/duopoly_equilibria.json`, regenerated by `just duopoly-grid`). Its benchmark date of first investment is X_L, the trigger of the firm that leads when its rival follows (issue #200); the rent-equalization trigger X_P is an upper bound on it, and record keys evaluated there carry the prefix `rent_eq_`.

**Two model modes** — important distinction:
- *Simple mode* (no training fraction): `SingleFirmModel.installed_value()`, `optimal_trigger_and_capacity()` — uses combined `A_L`/`A_H` from `parameters.py`. Used for basic H-regime analysis and comparative statics.
- *Full model* (training-inference allocation): `installed_value_with_phi()` uses `_effective_revenue_coeff_single()`, matching paper eq-a-eff. The single-firm entry points `solve()`, `optimal_trigger_capacity_phi()` and `option_value_with_phi()` return the model of record (the exact piecewise problem, `piecewise_option.py`); the former solution is the nested approximation `pure_power_trigger_capacity_phi()` / `pure_power_option_value()` (and `DuopolyModel.pure_power_*` for the reduced-form game), kept so that its error can be reported and the earlier draft's numbers reproduced. Since #184 every paper exhibit is at the model of record and the approximation appears only where it is labelled as such beside the exact object (see `src/AGENTS.md`): the credit exhibits since #179 (`ValuationAnalysis.on_policy_credit`), Dario's dilemma since #180 (`models/belief_mismatch.py`, `ValuationAnalysis.dario_dilemma*`; the earlier version is `pure_power_dilemma*`), the robustness sweeps since #182 (`robustness.py`), the calibration since #183, and the exploratory scale-gap diagnostic retained in code (`capacity_gap_decomposition`, `pure_power=True` for the earlier version).

Paper figures use the full model, except the H-regime illustrations (option value, comparative statics, sample paths), which use the simple H-regime mode.

## IMPORTANT: Figure Generation

All figure logic lives in `src/ai_lab_investment/figures/paper.py` (11 `create_*` functions). `paper/generate_figures.py` is a thin wrapper — it only applies styles and saves output.

- **Never duplicate model computations in `generate_figures.py`**
- If a figure needs new computation, add it to `paper.py` or a model module
- After any change, regenerate: `uv run python paper/generate_figures.py`

## Configuration

- Hydra config: `conf/config.yaml`
- Environment: `.env` (copy from `.env-sample`) — sets `DATA_DIR`, `RESULTS_DIR`, `RESOURCES_DIR`
- File naming: `{name}_UTC{YYYYMMDD_HHMMSS}.ext`; use `get_latest_file()` to retrieve most recent

## Code Style

- Ruff: line length 88, Python 3.13. `assert` allowed in `tests/` (S101 ignored).
- Pre-commit: ruff check (autofix) + ruff format on commit.

## Subdirectory instructions

- Paper writing and figures: `@paper/AGENTS.md`
- Slides: `@slides/AGENTS.md`
- Source code: `@src/AGENTS.md`
- Explainer videos (Manim + Kokoro voiceover): `@video/AGENTS.md`
- Lean/Mathlib proof verification of the closed-form results: `lean/README.md`
- Journal submission materials (cover letter, AI disclosure, replication package): `submission/README.md`

## Other directories

- `notebooks/model_derivation.ipynb` — SymPy checks of the identities behind Propositions 1 to 4, Corollary 1, Lemma 1, and Proposition IA.1, the piecewise L-regime solution, φ̃ and the historical recovery rule, with numerical cross-checks against the model code (10 sections + summary + completeness audit). Symbolic identities only: no equilibrium levels of Numerical Finding 1 and no optimality arguments; residuals are asserted in `tests/test_symbolic_duopoly.py`
- `references/` — literature review, data compendium, and background notes used for calibration
- `docs/` — MkDocs site (`just docs`); `ai_workflow.md` — description of AI use in the project
