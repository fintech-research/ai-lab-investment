# AGENTS.md — slides/

Rules for working in the `slides/` directory. Global rules are in `@../AGENTS.md`.

## Structure

Slides live in `slides/long-form/`. Entry point: `index.qmd`. Output: RevealJS HTML (`_output/ai_lab_investment.html`).

Sections: `_introduction.qmd`, `_model.qmd`, `_calibration.qmd`, `_results.qmd`, `_revealed_beliefs.qmd`, `_conclusion.qmd`. Config: `_quarto.yml`. Styling: `custom.scss`.

## Figures

- Slides use **PNG** figures (not PDF). `slides/long-form/figures/` currently holds tracked PNG copies last refreshed on 2026-10-04, and the slide deck itself predates the model-of-record and #240 revisions.
- **Do not overwrite** the PNGs in `slides/long-form/figures/` until the slide deck text and numbers are updated to match the current paper.
- When updating the slides in a future pass, edit figures in `src/ai_lab_investment/figures/paper.py`, regenerate with `uv run python paper/generate_figures.py` (which writes PDF and PNG to `paper/figures/`), and refresh the slide figures alongside the slide text.

## Slide Writing Style

- Concise bullet points for presentation. Each slide conveys one idea.
- Math notation must match the paper exactly (same variable names, equation labels).
- Use `@fig-name` for figure references; figure IDs must match `paper/figures/fig_*.png`.
