"""Implied-belief sensitivity map and stated beliefs under the model of record.

Two exhibits of the calibration section are computed here.

Implied-belief map (`implied_belief_map`). Inverting the closed-form allocation
rule of Proposition 1(i), lambda(phi) = (phi / (1 - phi))^(1 - alpha) (r - mu_H),
maps any training share phi in (0, 1) into the constant arrival rate lambda that
rationalizes it, together with the implied expected waiting time 1/lambda, the
horizon switch probability P(tau <= T) = 1 - exp(-lambda T), and the exact
faith-based survival threshold phi_tilde(lambda) of Proposition 2(ii). The rule
uses only r > mu_H and does not require the interior-capacity condition (A2).

Stated beliefs (`stated_beliefs`). A statement that the switch arrives with
probability p within T years maps into a constant arrival rate by
P(tau <= T) = 1 - exp(-lambda T), so lambda = -ln(1 - p) / T
(`lambda_from_probability`). `STATED_BELIEFS` lists the statements; only
those with a cite key in `paper/references.bib` enter the paper, while the
others (``cite_key=None``) wait for a source (TO_VERIFY.md).
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

from ..models.duopoly import DuopolyModel
from ..models.parameters import ModelParameters
from ..models.piecewise_option import solve_single_firm
from .data import CalibrationData, get_baseline_calibration

#: Grid of training shares for `@tbl-belief-map`.
BELIEF_MAP_SHARES: tuple[float, ...] = (
    0.20,
    0.30,
    0.40,
    0.50,
    0.60,
    0.70,
    0.80,
    0.90,
    0.95,
)

#: Horizon (in years) for the switch probability column of `@tbl-belief-map`.
BELIEF_MAP_HORIZON: float = 10.0


def phi_star_closed_form(lam: float, r: float, mu_H: float, alpha: float) -> float:
    """phi* = rho / (1 + rho), rho = [lambda / (r - mu_H)]^(1 / (1 - alpha))."""
    rho = (lam / (r - mu_H)) ** (1.0 / (1.0 - alpha))
    return rho / (1.0 + rho)


def lambda_from_phi(phi: float, r: float, mu_H: float, alpha: float) -> float:
    """Closed-form inverse of Proposition 1(i): arrival rate rationalizing phi.

    lambda(phi) = (phi / (1 - phi))^(1 - alpha) (r - mu_H).
    Requires 0 < phi < 1, r > mu_H, and 0 < alpha < 1; does not require (A2).
    """
    if not 0.0 < phi < 1.0:
        msg = f"phi must be in (0, 1), got {phi}"
        raise ValueError(msg)
    if r <= mu_H:
        msg = f"r must exceed mu_H, got r={r}, mu_H={mu_H}"
        raise ValueError(msg)
    if not 0.0 < alpha < 1.0:
        msg = f"alpha must be in (0, 1), got {alpha}"
        raise ValueError(msg)
    return (r - mu_H) * (phi / (1.0 - phi)) ** (1.0 - alpha)


def lambda_from_probability(p: float, horizon: float) -> float:
    """Constant arrival rate at which the switch arrives by ``horizon`` w.p. p.

    P(tau <= T) = 1 - exp(-lambda T), so lambda = -ln(1 - p) / T.
    """
    if not 0.0 < p < 1.0:
        msg = f"p must be in (0, 1), got {p}"
        raise ValueError(msg)
    if horizon <= 0.0:
        msg = f"horizon must be positive, got {horizon}"
        raise ValueError(msg)
    return -math.log1p(-p) / horizon


# ----------------------------------------------------------------------
# Implied-belief map
# ----------------------------------------------------------------------


def implied_belief_map(
    params: ModelParameters | None = None,
    shares: Sequence[float] = BELIEF_MAP_SHARES,
    horizon: float = BELIEF_MAP_HORIZON,
) -> list[dict[str, float]]:
    """Map training shares into implied arrival rates, timelines, and phi_tilde.

    Args:
        params: Model parameters; defaults to baseline ``ModelParameters()``.
        shares: Training shares phi in (0, 1) to invert.
        horizon: Horizon T (in years) for the switch probability P(tau <= T).

    Returns:
        List of dicts with keys ``phi``, ``lam``, ``expected_years``,
        ``p_horizon`` (probability in (0, 1)), and ``phi_tilde``.
    """
    if horizon <= 0.0:
        msg = f"horizon must be positive, got {horizon}"
        raise ValueError(msg)
    p = ModelParameters() if params is None else params
    duopoly = DuopolyModel(p, leverage=0.0)
    rows: list[dict[str, float]] = []
    for phi in shares:
        lam = lambda_from_phi(phi, p.r, p.mu_H, p.alpha)
        rows.append({
            "phi": float(phi),
            "lam": float(lam),
            "expected_years": 1.0 / lam,
            "p_horizon": -math.expm1(-horizon * lam),
            "phi_tilde": float(duopoly.faith_threshold_exact(lam=lam)),
        })
    return rows


# ----------------------------------------------------------------------
# Stated beliefs
# ----------------------------------------------------------------------


@dataclass(frozen=True)
class StatedBelief:
    """A public statement of the probability p of the switch within T years.

    Attributes:
        speaker: Who made the statement.
        statement: Short paraphrase or quotation.
        p: Probability stated.
        horizon: Years from the statement.
        cite_key: Key in `paper/references.bib`; None when the statement
            has no source there yet (it then stays out of the paper).
    """

    speaker: str
    statement: str
    p: float
    horizon: float
    cite_key: str | None

    @property
    def lam(self) -> float:
        return lambda_from_probability(self.p, self.horizon)


#: Statements mapped into lambda. The Amodei statements are from the
#: transcript of `amodei2026dwarkesh` (references/interview_transcript.md):
#: "within ten years ... I'm at 90%"; "99%, 95%--that all this will happen in
#: 10 years"; and "a hunch--this is more like a 50/50 thing--that it's going to
#: be more like one to two, maybe more like one to three" years. The same
#: interview describes a long-run roughly equal training-inference split. The
#: Hassabis statements have no source in the bibliography or the Zotero library
#: (checked 2026-11-18) and are kept for when one is added (TO_VERIFY.md).
STATED_BELIEFS: tuple[StatedBelief, ...] = (
    StatedBelief(
        "Amodei",
        'Ten-year timeline: "I\'m at 90%"',
        0.90,
        10.0,
        "amodei2026dwarkesh",
    ),
    StatedBelief(
        "Amodei",
        '"Strong view" of ten years: 95%',
        0.95,
        10.0,
        "amodei2026dwarkesh",
    ),
    StatedBelief(
        "Amodei",
        '"Strong view" of ten years: 99%',
        0.99,
        10.0,
        "amodei2026dwarkesh",
    ),
    StatedBelief(
        "Amodei",
        '"Hunch", 50/50: one to three years',
        0.50,
        3.0,
        "amodei2026dwarkesh",
    ),
    StatedBelief(
        "Amodei",
        '"Hunch", 50/50: one to two years',
        0.50,
        2.0,
        "amodei2026dwarkesh",
    ),
    StatedBelief(
        "Hassabis",
        "about 50% by the end of the decade (Davos, January 2026)",
        0.50,
        4.0,
        None,
    ),
    StatedBelief(
        "Hassabis",
        "AGI in five to ten years, read as the median",
        0.50,
        10.0,
        None,
    ),
    StatedBelief(
        "Hassabis",
        "AGI in five to ten years, read as the median",
        0.50,
        5.0,
        None,
    ),
)

#: Stylized equal training-inference split discussed in `amodei2026dwarkesh`
#: for a long-run equilibrium in which the "country of geniuses" already exists.
REPORTED_TRAINING_SHARE = 0.50


def stated_beliefs(
    calibration: CalibrationData | None = None,
    beliefs: tuple[StatedBelief, ...] = STATED_BELIEFS,
    sourced_only: bool = True,
) -> list[dict[str, Any]]:
    """Each statement's lambda, the allocation phi*(lambda) it implies, and
    the baseline arrival rate implied by an even split of compute.

    phi* is the closed form of Proposition 1(i) at the baseline parameters.
    ``lambda_reported_share`` inverts ``REPORTED_TRAINING_SHARE`` at the
    baseline parameters (r - mu_H = 0.06).
    """
    calibration = calibration or get_baseline_calibration()
    c = calibration
    lam_even = lambda_from_phi(REPORTED_TRAINING_SHARE, c.r, c.mu_H, c.alpha)
    rows = []
    for b in beliefs:
        if sourced_only and b.cite_key is None:
            continue
        lam = b.lam
        rows.append({
            "speaker": b.speaker,
            "statement": b.statement,
            "p": b.p,
            "horizon": b.horizon,
            "cite_key": b.cite_key,
            "lam": lam,
            "expected_years": 1.0 / lam,
            "phi_star": phi_star_closed_form(lam, c.r, c.mu_H, c.alpha),
            "lambda_reported_share": lam_even,
        })
    return rows


# ----------------------------------------------------------------------
# Units (review comment C6)
# ----------------------------------------------------------------------

#: Anthropic's reported 2025 compute spending, $B (press reports of draft IPO
#: prospectus, September 2026).
ANTHROPIC_COMPUTE_2025 = 7.33


def normalization_example(spend: float = ANTHROPIC_COMPUTE_2025) -> dict[str, float]:
    """Monetary unit m of the calibration section's dollar illustration.

    m is the dollar value of one unit of value in the normalized model
    (c = 1), chosen so that the leader's outlay at first investment,
    I(K_L) = K_L^gamma at the cached baseline equilibrium (ell = 0), equals
    ``spend``. It converts values without re-solving anything, unlike a
    change of the cost scale c, which moves K by 1/kappa and X by
    1/kappa^(1 - alpha), kappa = c^(1/(gamma - 1)), and scales every value
    by 1/kappa (`tests/test_calibration.py::TestUnits`).

    Returns:
        Dict with ``I_leader`` and ``I_follower`` (normalized outlays),
        ``m`` ($B per unit), ``follower_dollars`` ($B), and ``I_single`` and
        ``m_single`` for the precommitted-scale single firm instead.
    """
    from ..models.duopoly import cached_equilibrium

    params = ModelParameters()
    record = cached_equilibrium(lam=params.lam)
    I_L = params.c * record["K_L"] ** params.gamma
    I_F = params.c * record["K_F"] ** params.gamma
    K_s = solve_single_firm(params).precommitted.K
    I_s = params.c * K_s**params.gamma
    m = spend / I_L
    return {
        "I_leader": I_L,
        "I_follower": I_F,
        "m": m,
        "follower_dollars": m * I_F,
        "I_single": I_s,
        "m_single": spend / I_s,
    }


# ----------------------------------------------------------------------
# Exhibits
# ----------------------------------------------------------------------


def _pct(x: float, digits: int = 2) -> str:
    return f"{100.0 * x:.{digits}f}"


def _sig(x: float, digits: int = 2) -> str:
    """Fixed-point string with ``digits`` significant figures."""
    if x == 0.0 or not math.isfinite(x):
        return f"{x}"
    places = max(digits - 1 - math.floor(math.log10(abs(x))), 0)
    return f"{x:.{places}f}"


def format_implied_belief_map(rows: Sequence[dict[str, float]]) -> str:
    """Markdown body (header and rows) of `@tbl-belief-map`."""
    lines = [
        "| $\\phi$ | $\\lambda$ (per year) | $1/\\lambda$ (years) "
        "| $P(\\tau \\le 10)$ (\\%) | $\\tilde{\\phi}(\\lambda)$ |",
        "|--:|--:|--:|--:|--:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['phi']:.2f} | {row['lam']:.3f} "
            f"| {row['expected_years']:.1f} | {_pct(row['p_horizon'], 1)} "
            f"| {row['phi_tilde']:.3f} |"
        )
    return "\n".join(lines)


def format_stated_table(rows: Sequence[dict[str, Any]]) -> str:
    """Markdown body of `@tbl-stated-beliefs` (sourced statements only)."""
    lines = [
        "| Statement | $p$ | $T$ (years) | $\\lambda$ | $1/\\lambda$ "
        "(years) | $\\phi^*(\\lambda)$ |",
        "|:--|--:|--:|--:|--:|--:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['statement']} | {row['p']:.2f} | {row['horizon']:.0f} "
            f"| {row['lam']:.3f} | {row['expected_years']:.1f} "
            f"| {row['phi_star']:.3f} |"
        )
    return "\n".join(lines)


def main() -> None:  # pragma: no cover - console report
    print(format_implied_belief_map(implied_belief_map()))
    print()
    print(format_stated_table(stated_beliefs()))
    print()
    print(normalization_example())
    print()
    for row in stated_beliefs(sourced_only=False):
        print(
            f"{row['speaker']}: {row['statement']} -> lam {row['lam']:.4f} "
            f"({row['expected_years']:.1f} yrs), phi* {row['phi_star']:.4f}; "
            f"50/50 -> lam {row['lambda_reported_share']:.4f} "
            f"[{row['cite_key']}]"
        )


if __name__ == "__main__":  # pragma: no cover
    main()
