"""Revealed beliefs methodology for inferring AI timeline beliefs.

The core insight: a firm's observable investment decision (when it invests
and how much capacity it builds) is a deterministic function of model
parameters including lambda (the arrival rate of transformative AI).
All parameters except lambda are observable or can be calibrated from
public data. Therefore, we can invert the model to back out each firm's
implied lambda — its "revealed belief" about AI timelines.

Extended methodology with training-inference allocation:
  With phi (training fraction) as a new observable, we have two moments:
  1. CapEx/Revenue ratio → investment intensity
  2. Training fraction phi → allocation choice
  These jointly identify (lambda, phi) or, given observed phi, provide
  a tighter identification of lambda alone.

Scope notes:
  - The closed-form phi inversion (infer_lambda_from_phi) is the only
    moment the paper relies on; `belief_map.implied_belief_map` builds the
    implied-belief map on it. The capex-intensity inversions are
    exploratory (pipeline phase 4 only): sensitive to the X_ref
    normalization and not monotone in lambda. The phi-aware one
    (`infer_lambda_with_phi`) is at the model of record; the H-regime one
    (`infer_lambda_from_capex`) uses the simple mode.
  - Leverage is carried through as descriptive metadata only; it does
    not enter any inversion (the allocation FOC is leverage-free, and
    the model treats leverage as exogenous).
  - The H-regime investment trigger is lambda-independent (H is
    absorbing), so no trigger-based inversion is possible; earlier
    versions exposed one, which was vacuous by construction and has
    been removed.

If firms have private information about AI progress (internal benchmarks,
scaling curves, emergent capabilities), the revealed lambda contains
information not available to outside observers.
"""

from dataclasses import replace

import numpy as np
from scipy import optimize

from ..models.base_model import SingleFirmModel
from .data import CalibrationData, FirmData


def _first_bracket(
    gap, lam_bounds: tuple[float, float], n_grid: int = 25
) -> tuple[float, float] | None:
    """Smallest-lambda sign change of ``gap`` on a log grid over ``lam_bounds``.

    The intensity moment is not globally monotone in lambda, so bracketing
    the endpoints alone can miss an even number of interior roots or
    silently pick one of several. Scanning a grid first and returning the
    lowest bracket makes the choice explicit: the reported lambda is the
    *smallest* belief consistent with the moment, and multiplicity, when
    it occurs, is a property of the moment rather than of the solver.
    Sentinel values (|gap| > 1e9) are treated as undefined.
    """
    grid = np.geomspace(lam_bounds[0], lam_bounds[1], n_grid)
    values = []
    for lam in grid:
        g = gap(float(lam))
        values.append(np.nan if abs(g) > 1e9 else g)
    for lo, hi, g_lo, g_hi in zip(
        grid[:-1], grid[1:], values[:-1], values[1:], strict=True
    ):
        if np.isnan(g_lo) or np.isnan(g_hi):
            continue
        if g_lo == 0.0:
            return float(lo), float(lo)
        if g_lo * g_hi < 0:
            return float(lo), float(hi)
    return None


class RevealedBeliefs:
    """Inversion algorithm for revealed beliefs about AI arrival rate.

    Given a firm's observed investment behavior, infers the lambda
    (regime-switch arrival rate) that rationalizes its decisions.
    """

    def __init__(self, calibration: CalibrationData):
        self.calibration = calibration
        self._phi_intensity: dict[tuple[float, float], tuple[float, float]] = {}

    def _model_capacity_at_lambda(self, lam: float, regime: str = "H") -> float:
        """Compute the model's predicted capacity at a given lambda."""
        try:
            params = self.calibration.to_model_params(lam=lam)
            model = SingleFirmModel(params)
            _, K_star = model.optimal_trigger_and_capacity(regime)
        except (ValueError, RuntimeError):
            return np.inf
        return K_star

    def _model_intensity_at_lambda(self, lam: float, X_ref: float = 0.01) -> float:
        """Compute model-predicted investment intensity at a given lambda.

        Uses the L-regime option value (which IS lambda-dependent) relative
        to the H-regime investment cost. The ratio F_L(X_ref) / I(K*_H)
        serves as the model's prediction for investment intensity
        (CapEx/Revenue). It is increasing in lambda over most of the range
        but is NOT globally monotone (the phi-aware variant is mildly
        non-monotone at very low lambda), so callers rely on a
        sign-change check rather than monotonicity.

        X_ref is a normalization: F_L scales as X^beta_H, so the implied
        lambda is sensitive to this choice. The default 0.01 places the
        reference demand below all baseline triggers; results from this
        intensity moment should be read as illustrative orderings, not
        point identification (see the paper's calibration caveats).

        The H-regime optimal capacity K*_H and investment cost I(K*_H) are
        lambda-independent (they depend only on A_H, beta_H, and cost
        parameters), so only the numerator F_L varies with lambda.
        """
        try:
            params = self.calibration.to_model_params(lam=lam)
            model = SingleFirmModel(params)
            _, K_star_H = model.optimal_trigger_and_capacity("H")
            I_K = model.investment_cost(K_star_H)
            F_L = model.option_value_L(X_ref)
            if I_K <= 0:
                return np.inf
            return F_L / I_K
        except (ValueError, RuntimeError):
            return np.inf

    def infer_lambda_from_capex(
        self,
        firm: FirmData,
        X_ref: float = 0.01,
        lam_bounds: tuple[float, float] = (0.001, 2.0),
    ) -> float | None:
        """Infer lambda from a firm's observed capex-to-revenue ratio.

        Uses the L-regime option value F_L(X_ref) relative to the H-regime
        investment cost I(K*_H) as the model's prediction for investment
        intensity. This ratio is increasing in lambda over most of the
        search range (see _model_intensity_at_lambda for caveats) because:

        - I(K*_H) is lambda-independent (H-regime quantities depend only on
          A_H = 1/(r - mu_H) and beta_H, neither involving lambda)
        - F_L(X_ref) = D_L * X^beta_L + C * X^beta_H where C = -lam * B_H / Q_L(beta_H)
          is increasing in lambda (the L-regime option value derives from
          the possibility of switching to H)

        The economic interpretation: a firm in regime L with higher lambda
        values the potential regime switch more, making its growth option
        (and hence willingness to invest) larger relative to current scale.

        Args:
            firm: Firm data with observed revenue and capex.
            X_ref: Reference demand level for evaluating F_L.
            lam_bounds: Search bounds for lambda.

        Returns:
            Implied lambda, or None if no solution found.
        """
        if firm.revenue_2025 <= 0:
            return None

        observed_intensity = firm.capex_2025 / firm.revenue_2025

        def gap(lam: float) -> float:
            predicted = self._model_intensity_at_lambda(lam, X_ref)
            if np.isinf(predicted):
                return 1e10
            return predicted - observed_intensity

        try:
            bracket = _first_bracket(gap, lam_bounds)
            if bracket is None:
                return None
            return float(optimize.brentq(gap, *bracket, xtol=1e-6))
        except (ValueError, RuntimeError):
            return None

    # ------------------------------------------------------------------
    # Phi-aware inversion methods
    # ------------------------------------------------------------------

    def infer_lambda_from_phi(
        self,
        phi_hat: float,
        r: float | None = None,
    ) -> float | None:
        """Infer lambda from an observed training fraction (closed form).

        Inverts the single-firm training-allocation FOC (Proposition 1):
        phi* / (1 - phi*) = (lambda * A_H)^(1/(1-alpha)), so

            lambda = (phi_hat / (1 - phi_hat))^(1 - alpha) * (r - mu_H).

        This is the inversion quoted in the paper's calibration section.

        Args:
            phi_hat: Observed training fraction in (0, 1).
            r: Discount rate (defaults to the calibration baseline;
                pass a firm-specific WACC for archetype-level inversion).

        Returns:
            Implied lambda, or None if phi_hat or r is inadmissible.
        """
        if not 0.0 < phi_hat < 1.0:
            return None
        c = self.calibration
        r_eff = c.r if r is None else r
        if r_eff <= c.mu_H:
            return None
        return (phi_hat / (1.0 - phi_hat)) ** (1.0 - c.alpha) * (r_eff - c.mu_H)

    def phi_inversion_band(
        self,
        firm: FirmData,
        phi_uncertainty: float = 0.10,
        use_firm_wacc: bool = False,
    ) -> dict[str, float | None]:
        """Implied-lambda band for a firm's training fraction +/- band.

        Args:
            firm: Firm data with observed training_fraction.
            phi_uncertainty: Half-width of the phi_hat band.
            use_firm_wacc: If True, invert at the firm's WACC instead of
                the common baseline r (the implied lambda scales with
                r - mu_H, so this choice matters).

        Returns:
            Dict with lambda at the point estimate and band endpoints.
        """
        phi_hat = firm.training_fraction
        if not 0.0 < phi_hat < 1.0:
            return {"lambda_mid": None, "lambda_lo": None, "lambda_hi": None}
        r = firm.wacc if use_firm_wacc else None
        lo = max(phi_hat - phi_uncertainty, 0.01)
        hi = min(phi_hat + phi_uncertainty, 0.99)
        return {
            "lambda_mid": self.infer_lambda_from_phi(phi_hat, r=r),
            "lambda_lo": self.infer_lambda_from_phi(lo, r=r),
            "lambda_hi": self.infer_lambda_from_phi(hi, r=r),
        }

    def _model_phi_intensity_at_lambda(
        self, lam: float, X_ref: float = 0.01
    ) -> tuple[float, float]:
        """Model-predicted (intensity, phi*) at a given lambda.

        Uses the single-firm model of record (issue #183): K* is the
        capacity of the precommitted-scale policy and F(X_ref) the exact
        value of a firm that has not invested (scale chosen whenever it
        invests). The ratio is U-shaped in lambda at baseline, with a
        minimum of about 7.5 near lambda = 0.13, so an observed intensity
        below that minimum has no solution and one above it has two; the
        inversion reports the smaller (`_first_bracket`).

        Returns:
            (intensity, phi*) tuple. intensity = F(X_ref) / I(K*).
        """
        key = (float(lam), float(X_ref))
        if key not in self._phi_intensity:
            self._phi_intensity[key] = self._solve_phi_intensity(lam, X_ref)
        return self._phi_intensity[key]

    def _solve_phi_intensity(self, lam: float, X_ref: float) -> tuple[float, float]:
        try:
            params = self.calibration.to_model_params(lam=lam)
            model = SingleFirmModel(params)
            _X_star, K_star, phi_star = model.optimal_trigger_capacity_phi()
            I_K = model.investment_cost(K_star)
            F = model.option_value_with_phi(X_ref)
            if I_K <= 0:
                return np.inf, phi_star
            return F / I_K, phi_star
        except (ValueError, RuntimeError):
            return np.inf, 0.5

    def infer_lambda_with_phi(
        self,
        firm: FirmData,
        X_ref: float = 0.01,
        lam_bounds: tuple[float, float] = (0.001, 2.0),
    ) -> dict:
        """Infer lambda using the phi-aware model.

        Uses two moments when training_fraction is available:
        1. CapEx/Revenue → investment intensity (primary)
        2. Training fraction → model-predicted phi* (diagnostic)

        The inversion targets intensity (moment 1) and reports the
        model-predicted phi* as a consistency check against the
        observed training fraction.

        Args:
            firm: Firm data with observed revenue, capex, and
                optionally training_fraction.
            X_ref: Reference demand level.
            lam_bounds: Search bounds for lambda.

        Returns:
            Dict with lambda_implied, phi_model, phi_observed, etc.
        """
        if firm.revenue_2025 <= 0:
            return {"lambda_implied": None, "error": "zero revenue"}

        observed_intensity = firm.capex_2025 / firm.revenue_2025

        def gap(lam: float) -> float:
            intensity, _ = self._model_phi_intensity_at_lambda(lam, X_ref)
            if np.isinf(intensity):
                return 1e10
            return intensity - observed_intensity

        lambda_implied = None
        phi_model = None
        try:
            bracket = _first_bracket(gap, lam_bounds)
            if bracket is not None:
                lambda_implied = float(optimize.brentq(gap, *bracket, xtol=1e-6))
                _, phi_model = self._model_phi_intensity_at_lambda(
                    lambda_implied, X_ref
                )
        except (ValueError, RuntimeError):
            pass

        return {
            "lambda_implied": lambda_implied,
            "phi_model": phi_model,
            "phi_observed": (
                firm.training_fraction if firm.training_fraction > 0 else None
            ),
            "capex_intensity": observed_intensity,
        }

    def compute_all_revealed_beliefs_with_phi(self, X_ref: float = 0.01) -> list[dict]:
        """Compute revealed beliefs using the phi-aware model.

        Returns:
            List of dicts with firm name, inferred lambda, model-predicted
            phi, observed phi, and diagnostic information.
        """
        results = []
        for firm in self.calibration.firms:
            result = {
                "firm": firm.name,
                "revenue_growth": (
                    firm.revenue_2025 / firm.revenue_2024
                    if firm.revenue_2024 > 0
                    else np.inf
                ),
                "leverage": firm.leverage_ratio,
                "wacc": firm.wacc,
            }

            belief = self.infer_lambda_with_phi(firm, X_ref=X_ref)
            result.update(belief)

            # Closed-form inversion of the training-fraction FOC (the
            # inversion reported in the paper's calibration section)
            band = self.phi_inversion_band(firm)
            result["lambda_from_phi"] = band["lambda_mid"]
            result["lambda_from_phi_lo"] = band["lambda_lo"]
            result["lambda_from_phi_hi"] = band["lambda_hi"]

            # Also compute legacy single-moment inversion
            lam_legacy = self.infer_lambda_from_capex(firm, X_ref=X_ref)
            result["lambda_from_capex_legacy"] = lam_legacy

            results.append(result)

        return results

    def sensitivity_analysis(
        self,
        firm: FirmData,
        param_name: str,
        param_range: np.ndarray,
        X_ref: float = 0.01,
    ) -> dict[str, np.ndarray]:
        """Assess sensitivity of implied lambda to a parameter.

        For each value of the specified parameter, re-infer lambda from
        the firm's observed CapEx/Revenue ratio.

        Args:
            firm: Firm data with observed revenue and capex.
            param_name: Parameter to vary.
            param_range: Values to sweep.
            X_ref: Reference demand level.

        Returns:
            Dict with 'param_values' and 'implied_lambda' arrays.
        """
        n = len(param_range)
        implied_lambdas = np.full(n, np.nan)

        for i, val in enumerate(param_range):
            # dataclasses.replace preserves every field (including lam_0,
            # xi, eta) rather than silently resetting them to defaults
            calib = replace(self.calibration, **{param_name: val})
            rb = RevealedBeliefs(calib)
            result = rb.infer_lambda_from_capex(firm, X_ref=X_ref)
            if result is not None:
                implied_lambdas[i] = result

        return {
            "param_values": param_range,
            "implied_lambda": implied_lambdas,
        }

    def compute_all_revealed_beliefs(self, X_ref: float = 0.01) -> list[dict]:
        """Compute revealed beliefs for all firms in the calibration.

        Uses the L-regime option value inversion to infer lambda.

        Args:
            X_ref: Reference demand level for F_L evaluation.

        Returns:
            List of dicts with firm name, inferred lambdas, and metadata.
        """
        results = []
        for firm in self.calibration.firms:
            result = {
                "firm": firm.name,
                "revenue_growth": (
                    firm.revenue_2025 / firm.revenue_2024
                    if firm.revenue_2024 > 0
                    else np.inf
                ),
                "capex_intensity": (
                    firm.capex_2025 / firm.revenue_2025
                    if firm.revenue_2025 > 0
                    else np.inf
                ),
                "leverage": firm.leverage_ratio,
                "wacc": firm.wacc,
                "training_fraction": firm.training_fraction,
            }

            # Infer from capex intensity using L-regime option value
            lam_capex = self.infer_lambda_from_capex(firm, X_ref=X_ref)
            result["lambda_from_capex"] = lam_capex

            results.append(result)

        return results

    def investment_predictions(
        self,
        lambda_values: np.ndarray,
        regime: str = "H",
    ) -> dict[str, np.ndarray]:
        """Predict investment patterns for different lambda beliefs.

        Shows what investment levels are consistent with different
        beliefs about AI timelines.

        Args:
            lambda_values: Array of lambda values to evaluate.
            regime: Demand regime.

        Returns:
            Dict with triggers, capacities, and investment costs.
        """
        n = len(lambda_values)
        triggers = np.full(n, np.nan)
        capacities = np.full(n, np.nan)
        costs = np.full(n, np.nan)
        has_solution = np.zeros(n, dtype=bool)

        for i, lam in enumerate(lambda_values):
            try:
                params = self.calibration.to_model_params(lam=lam)
                model = SingleFirmModel(params)
                X_star, K_star = model.optimal_trigger_and_capacity(regime)
                triggers[i] = X_star
                capacities[i] = K_star
                costs[i] = model.investment_cost(K_star)
                has_solution[i] = True
            except (ValueError, RuntimeError):
                continue

        return {
            "lambda_values": lambda_values,
            "triggers": triggers,
            "capacities": capacities,
            "investment_costs": costs,
            "has_solution": has_solution,
        }

    def summary(self) -> dict:
        """Return a summary of revealed beliefs analysis."""
        beliefs = self.compute_all_revealed_beliefs()
        beliefs_phi = self.compute_all_revealed_beliefs_with_phi()
        predictions = self.investment_predictions(
            np.array([0.05, 0.10, 0.20, 0.50, 1.0])
        )

        return {
            "n_firms": len(self.calibration.firms),
            "revealed_beliefs": beliefs,
            "revealed_beliefs_with_phi": beliefs_phi,
            "predictions_by_lambda": {
                "lambda": predictions["lambda_values"].tolist(),
                "triggers": [
                    float(t) if not np.isnan(t) else None
                    for t in predictions["triggers"]
                ],
                "capacities": [
                    float(c) if not np.isnan(c) else None
                    for c in predictions["capacities"]
                ],
            },
            "sources": self.calibration.sources,
        }
