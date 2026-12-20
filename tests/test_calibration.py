"""Tests for calibration, implied-belief map, and revealed beliefs."""

from pathlib import Path

import numpy as np
import pytest

from ai_lab_investment.calibration.belief_map import (
    BELIEF_MAP_HORIZON,
    BELIEF_MAP_SHARES,
    STATED_BELIEFS,
    format_implied_belief_map,
    format_stated_table,
    implied_belief_map,
    lambda_from_phi,
    lambda_from_probability,
    normalization_example,
    phi_star_closed_form,
    stated_beliefs,
)
from ai_lab_investment.calibration.data import (
    get_baseline_calibration,
    get_stylized_firms,
)
from ai_lab_investment.calibration.revealed_beliefs import RevealedBeliefs
from ai_lab_investment.models.parameters import ModelParameters

PAPER_DIR = Path(__file__).resolve().parents[1] / "paper"
CALIBRATION_QMD = PAPER_DIR / "_calibration.qmd"

# ------------------------------------------------------------------
# Calibration data
# ------------------------------------------------------------------


class TestCalibrationData:
    def test_baseline_calibration_valid(self):
        """Baseline calibration should produce valid model parameters."""
        calib = get_baseline_calibration()
        params = calib.to_model_params()
        assert params.r > params.mu_H
        assert params.beta_H > 1.0

    def test_has_firms(self):
        """Baseline calibration should include exploratory firm fixtures."""
        calib = get_baseline_calibration()
        assert len(calib.firms) >= 3

    def test_has_sources(self):
        """Calibration should document data sources."""
        calib = get_baseline_calibration()
        assert len(calib.sources) > 0

    def test_to_model_params_override_lambda(self):
        """Should be able to override lambda in model params."""
        calib = get_baseline_calibration()
        p1 = calib.to_model_params(lam=0.1)
        p2 = calib.to_model_params(lam=0.5)
        assert p1.lam == 0.1
        assert p2.lam == 0.5

    def test_stylized_firms_count(self):
        """Exploratory pipeline fixture should have 4 stylized firms."""
        firms = get_stylized_firms()
        assert len(firms) == 4

    def test_firms_have_positive_revenue(self):
        """All firms should have positive revenue."""
        firms = get_stylized_firms()
        for firm in firms:
            assert firm.revenue_2025 > 0
            assert firm.capex_2025 > 0


# ------------------------------------------------------------------
# Revealed beliefs: the closed-form phi inversion and the exploratory
# capex-intensity moments
# ------------------------------------------------------------------


@pytest.fixture(scope="module")
def rb():
    return RevealedBeliefs(get_baseline_calibration())


class TestRevealedBeliefs:
    def test_round_trip_through_model(self, rb):
        """phi*(lambda) of the model of record, inverted, recovers lambda."""
        from ai_lab_investment.models.base_model import SingleFirmModel

        for lam_true in (0.03, 0.10, 0.30):
            params = rb.calibration.to_model_params(lam=lam_true)
            _, _, phi_star = SingleFirmModel(params).optimal_trigger_capacity_phi()
            lam_recovered = rb.infer_lambda_from_phi(phi_star)
            assert lam_recovered == pytest.approx(lam_true, rel=1e-6)

    def test_phi_is_the_same_in_the_approximation(self, rb):
        """phi* is identical in the exact model and historical pure-power helper."""
        from ai_lab_investment.models.base_model import SingleFirmModel

        model = SingleFirmModel(rb.calibration.to_model_params())
        exact = model.optimal_trigger_capacity_phi()[2]
        approx = model.pure_power_trigger_capacity_phi()[2]
        assert exact == pytest.approx(model.closed_form_phi_star(), rel=1e-9)
        assert approx == pytest.approx(exact, abs=1e-3)

    def test_band_matches_expected_ranges(self, rb):
        """phi_inversion_band at baseline r = 0.12 for exploratory firm fixtures."""
        expected = {
            "Anthropic": (0.0532, 0.0870),
            "OpenAI": (0.0600, 0.0998),
            "Google": (0.0310, 0.0532),
            "xAI": (0.0870, 0.1699),
        }
        for firm in rb.calibration.firms:
            key = next(k for k in expected if k in firm.name)
            band = rb.phi_inversion_band(firm)
            assert band["lambda_lo"] == pytest.approx(expected[key][0], abs=1e-4)
            assert band["lambda_hi"] == pytest.approx(expected[key][1], abs=1e-4)

    def test_band_at_own_wacc(self, rb):
        """phi_inversion_band scales with firm WACC when use_firm_wacc=True."""
        firms = {f.name: f for f in rb.calibration.firms}
        xai = next(f for n, f in firms.items() if "xAI" in n)
        google = next(f for n, f in firms.items() if "Google" in n)
        b_xai = rb.phi_inversion_band(xai, use_firm_wacc=True)
        b_goog = rb.phi_inversion_band(google, use_firm_wacc=True)
        assert (b_xai["lambda_lo"], b_xai["lambda_hi"]) == pytest.approx(
            (0.174, 0.340), abs=1e-3
        )
        assert (b_goog["lambda_lo"], b_goog["lambda_hi"]) == pytest.approx(
            (0.021, 0.035), abs=1e-3
        )

    def test_inadmissible_phi_returns_none(self, rb):
        assert rb.infer_lambda_from_phi(0.0) is None
        assert rb.infer_lambda_from_phi(1.0) is None

    def test_phi_intensity_at_model_of_record(self, rb):
        """The phi-aware intensity uses the precommitted-scale K* and the
        exact value; it is U-shaped in lambda with a minimum near 7.5."""
        intensity, phi = rb._model_phi_intensity_at_lambda(0.10)
        assert intensity == pytest.approx(7.76, abs=0.02)
        assert phi == pytest.approx(0.7009, abs=1e-4)
        lo, _ = rb._model_phi_intensity_at_lambda(0.05)
        hi, _ = rb._model_phi_intensity_at_lambda(0.50)
        assert lo > intensity
        assert hi > intensity
        _, phi_lo = rb._model_phi_intensity_at_lambda(0.05)
        _, phi_hi = rb._model_phi_intensity_at_lambda(0.50)
        assert phi_hi > phi_lo

    def test_compute_all_with_phi(self, rb):
        """Only the xAI-like intensity (14.1) lies above the minimum of the
        exact intensity curve, so it alone has a phi-aware solution."""
        beliefs = rb.compute_all_revealed_beliefs_with_phi()
        assert len(beliefs) == len(rb.calibration.firms)
        solved = {b["firm"]: b["lambda_implied"] for b in beliefs}
        for name, lam in solved.items():
            if "xAI" in name:
                assert lam == pytest.approx(0.0555, abs=1e-3)
            else:
                assert lam is None
        for b in beliefs:
            assert "lambda_from_capex_legacy" in b
            assert b["lambda_from_phi"] == rb.infer_lambda_from_phi(
                next(
                    f.training_fraction
                    for f in rb.calibration.firms
                    if f.name == b["firm"]
                )
            )

    def test_phi_observed_from_firm_data(self, rb):
        firm = rb.calibration.firms[0]
        result = rb.infer_lambda_with_phi(firm)
        assert result["phi_observed"] == firm.training_fraction

    def test_compute_all_revealed_beliefs(self, rb):
        """H-regime (simple mode) capex inversion: every firm solves."""
        beliefs = rb.compute_all_revealed_beliefs()
        assert len(beliefs) == len(rb.calibration.firms)
        assert all(b["lambda_from_capex"] > 0 for b in beliefs)

    def test_sensitivity_analysis_shape(self, rb):
        firm = rb.calibration.firms[0]
        result = rb.sensitivity_analysis(firm, "sigma", np.linspace(0.20, 0.35, 4))
        assert len(result["param_values"]) == 4
        assert len(result["implied_lambda"]) == 4

    def test_investment_predictions(self, rb):
        preds = rb.investment_predictions(np.array([0.05, 0.10, 0.50]))
        assert preds["has_solution"].all()
        assert np.all(preds["triggers"] > 0)
        assert rb._model_capacity_at_lambda(0.10) > 0

    def test_summary(self, rb):
        s = rb.summary()
        for key in (
            "n_firms",
            "revealed_beliefs",
            "revealed_beliefs_with_phi",
            "predictions_by_lambda",
            "sources",
        ):
            assert key in s

    def test_calibration_passes_endogenous_params(self):
        calib = get_baseline_calibration()
        params = calib.to_model_params(xi=0.05)
        assert params.lam_0 == calib.lam_0
        assert params.eta == calib.eta
        assert params.xi == 0.05


# ------------------------------------------------------------------
# Implied-belief sensitivity map (@eq-belief-map, @tbl-belief-map, #243)
# ------------------------------------------------------------------


class TestImpliedBeliefMap:
    def test_round_trip_and_domain_guards(self):
        p = ModelParameters()
        for phi in BELIEF_MAP_SHARES:
            lam = lambda_from_phi(phi, p.r, p.mu_H, p.alpha)
            assert phi_star_closed_form(lam, p.r, p.mu_H, p.alpha) == pytest.approx(
                phi, abs=1e-12
            )
        with pytest.raises(ValueError, match="phi"):
            lambda_from_phi(0.0, p.r, p.mu_H, p.alpha)
        with pytest.raises(ValueError, match="phi"):
            lambda_from_phi(1.0, p.r, p.mu_H, p.alpha)
        with pytest.raises(ValueError, match="mu_H"):
            lambda_from_phi(0.5, 0.06, 0.06, p.alpha)
        with pytest.raises(ValueError, match="alpha"):
            lambda_from_phi(0.5, p.r, p.mu_H, 1.0)
        with pytest.raises(ValueError, match="horizon"):
            implied_belief_map(horizon=0.0)

    def test_agrees_with_revealed_beliefs(self, rb):
        p = ModelParameters()
        for phi in BELIEF_MAP_SHARES:
            assert lambda_from_phi(phi, p.r, p.mu_H, p.alpha) == pytest.approx(
                rb.infer_lambda_from_phi(phi), rel=1e-12
            )

    def test_even_split_equals_r_minus_mu_H(self):
        """At phi = 0.50, lambda = r - mu_H independently of alpha."""
        for alpha in (0.20, 0.40, 0.70):
            assert lambda_from_phi(0.50, 0.12, 0.06, alpha) == pytest.approx(
                0.06, abs=1e-15
            )

    def test_grid_and_phi_tilde_pins(self):
        rows = {round(r["phi"], 2): r for r in implied_belief_map()}
        assert tuple(rows) == BELIEF_MAP_SHARES
        assert rows[0.20]["lam"] == pytest.approx(0.0261, abs=1e-4)
        assert rows[0.50]["lam"] == pytest.approx(0.0600, abs=1e-9)
        assert rows[0.90]["lam"] == pytest.approx(0.2242, abs=1e-4)
        assert rows[0.95]["lam"] == pytest.approx(0.3511, abs=1e-4)
        assert rows[0.20]["phi_tilde"] == pytest.approx(0.2753, abs=1e-4)
        assert rows[0.50]["phi_tilde"] == pytest.approx(0.2968, abs=1e-4)
        assert rows[0.90]["phi_tilde"] == pytest.approx(0.4002, abs=1e-4)
        for row in rows.values():
            assert row["expected_years"] == pytest.approx(1.0 / row["lam"], rel=1e-12)
            assert row["p_horizon"] == pytest.approx(
                1.0 - np.exp(-BELIEF_MAP_HORIZON * row["lam"]), rel=1e-12
            )

    def test_faith_threshold_crossing_between_20_and_30(self):
        rows = {round(r["phi"], 2): r for r in implied_belief_map()}
        assert rows[0.20]["phi"] < rows[0.20]["phi_tilde"]
        for phi in BELIEF_MAP_SHARES:
            if phi >= 0.30:
                assert rows[phi]["phi"] > rows[phi]["phi_tilde"]

    def test_discount_rate_rescaling(self):
        """Varying r from 0.12 to 0.10 rescales every implied lambda by 2/3."""
        base = implied_belief_map(ModelParameters(r=0.12))
        low_r = implied_belief_map(ModelParameters(r=0.10))
        for b, lo in zip(base, low_r, strict=True):
            assert lo["lam"] / b["lam"] == pytest.approx(2.0 / 3.0, rel=1e-12)

    def test_paper_table_is_generated(self):
        """The body of @tbl-belief-map in calibration is `format_implied_belief_map`."""
        table = format_implied_belief_map(implied_belief_map())
        assert table in CALIBRATION_QMD.read_text()


# ------------------------------------------------------------------
# Stated beliefs (issue #183, streamlined in #243)
# ------------------------------------------------------------------


class TestStatedBeliefs:
    def test_mapping(self):
        assert lambda_from_probability(0.5, 1.0) == pytest.approx(np.log(2.0))
        assert lambda_from_probability(0.9, 10.0) == pytest.approx(np.log(10.0) / 10)
        lam = lambda_from_probability(0.39, 5.0)
        assert 1.0 - np.exp(-5.0 * lam) == pytest.approx(0.39)
        with pytest.raises(ValueError):
            lambda_from_probability(1.0, 10.0)
        with pytest.raises(ValueError):
            lambda_from_probability(0.5, 0.0)

    def test_amodei_statements(self):
        """amodei2026dwarkesh: lambda 0.23 to 0.46 and phi* 0.90 to 0.97,
        against the stylized equal split (lambda = 0.060, 3.84x to 7.68x)."""
        rows = {r["statement"]: r for r in stated_beliefs()}
        assert set(rows) == {
            'Ten-year timeline: "I\'m at 90%"',
            '"Strong view" of ten years: 95%',
            '"Strong view" of ten years: 99%',
            '"Hunch", 50/50: one to three years',
            '"Hunch", 50/50: one to two years',
        }
        assert all(r["cite_key"] == "amodei2026dwarkesh" for r in rows.values())
        expected = {
            'Ten-year timeline: "I\'m at 90%"': (0.2303, 0.9039),
            '"Strong view" of ten years: 95%': (0.2996, 0.9358),
            '"Strong view" of ten years: 99%': (0.4605, 0.9676),
            '"Hunch", 50/50: one to three years': (0.2310, 0.9044),
            '"Hunch", 50/50: one to two years': (0.3466, 0.9490),
        }
        for statement, (lam, phi) in expected.items():
            assert rows[statement]["lam"] == pytest.approx(lam, abs=1e-4)
            assert rows[statement]["phi_star"] == pytest.approx(phi, abs=1e-4)
            for removed in (
                "archetype",
                "phi_hat",
                "lambda_phi_hat",
                "phi_star_own_wacc",
            ):
                assert removed not in rows[statement]
        row = rows['Ten-year timeline: "I\'m at 90%"']
        assert row["lambda_reported_share"] == pytest.approx(0.0600, abs=1e-9)
        lams = [r["lam"] for r in rows.values()]
        assert min(lams) / row["lambda_reported_share"] == pytest.approx(3.84, abs=0.01)
        assert max(lams) / row["lambda_reported_share"] == pytest.approx(7.68, abs=0.01)

    def test_unsourced_statements_stay_out(self):
        """The Hassabis statements have no cite key yet (TO_VERIFY.md)."""
        all_rows = stated_beliefs(sourced_only=False)
        assert {r["speaker"] for r in all_rows} == {"Amodei", "Hassabis"}
        assert all(r["speaker"] == "Amodei" for r in stated_beliefs())
        hassabis = [r for r in all_rows if r["speaker"] == "Hassabis"]
        assert [round(r["lam"], 3) for r in hassabis] == [0.173, 0.069, 0.139]

    def test_cite_keys_exist(self):
        bib = (PAPER_DIR / "references.bib").read_text()
        for b in STATED_BELIEFS:
            if b.cite_key is not None:
                assert "{" + b.cite_key + "," in bib


class TestStatedTable:
    def test_paper_table_is_generated(self):
        """The 6-column body of @tbl-stated-beliefs is `format_stated_table`."""
        table = format_stated_table(stated_beliefs())
        header = table.splitlines()[0]
        assert header.count("|") == 7
        assert "0.15" not in table
        appendix = (PAPER_DIR / "_appendix.qmd").read_text()
        assert table in appendix


# ------------------------------------------------------------------
# Units: change of cost scale against a monetary unit (review comment C6)
# ------------------------------------------------------------------


class TestUnits:
    def test_cost_scale_is_a_homogeneity(self):
        """Re-solving at cost c moves K by 1/kappa and X by
        1/kappa^(1 - alpha), kappa = c^(1/(gamma - 1)); values scale by
        1/kappa (not kappa), in the model of record."""
        from ai_lab_investment.models.piecewise_option import solve_single_firm

        base = solve_single_firm(ModelParameters())
        scaled = solve_single_firm(ModelParameters(c=4.0))
        kappa = 4.0 ** (1.0 / (1.5 - 1.0))
        assert (
            pytest.approx(kappa, rel=1e-5)
            == base.precommitted.K / scaled.precommitted.K
        )
        assert base.precommitted.X_star / scaled.precommitted.X_star == pytest.approx(
            kappa**0.6, rel=1e-5
        )
        X = 0.004
        assert base.value(X) / scaled.value(X / kappa**0.6) == pytest.approx(
            kappa, rel=1e-6
        )
        assert scaled.invests_before_switch == base.invests_before_switch
        assert scaled.phi_star == base.phi_star

    def test_credit_is_invariant_to_the_cost_scale(self):
        """Distance to the boundary, default probability and spread at the
        model's own policy do not depend on c."""
        from ai_lab_investment.models.valuation import ValuationAnalysis

        rows = [
            ValuationAnalysis(ModelParameters(c=c)).on_policy_credit(
                leverages=(0.40,), conventions=("par",), roles=("single_firm",)
            )[0]
            for c in (1.0, 4.0)
        ]
        for key in ("distance", "default_probability", "spread"):
            assert rows[1][key] == pytest.approx(rows[0][key], rel=1e-6)

    def test_monetary_unit(self):
        """@sec-calibration: m = $27T maps I(K_L) = 0.00027 to $7.3B; the
        follower's outlay I(K_F) = 0.066 is then $1.8T."""
        ex = normalization_example()
        assert ex["I_leader"] == pytest.approx(0.000269, abs=1e-6)
        assert ex["I_follower"] == pytest.approx(0.0655, abs=1e-4)
        assert ex["m"] == pytest.approx(27_294, rel=1e-3)
        assert ex["follower_dollars"] == pytest.approx(1_789, rel=1e-3)
        assert ex["I_single"] == pytest.approx(0.00198, abs=1e-5)

    def test_delta_is_a_normalization(self):
        """Internet Appendix C: at delta = 0.10 the levels move (X* 0.0093 to
        0.131, K* 0.0158 to 0.175), phi* and the dilemma losses do not."""
        from ai_lab_investment.models.belief_mismatch import SingleFirmMismatch
        from ai_lab_investment.models.piecewise_option import solve_single_firm

        sol = solve_single_firm(ModelParameters(delta=0.10))
        assert sol.precommitted.X_star == pytest.approx(0.1309, abs=2e-4)
        assert pytest.approx(0.1754, abs=2e-4) == sol.precommitted.K
        assert sol.phi_star == pytest.approx(0.7009, abs=1e-4)
        models = [
            SingleFirmMismatch(ModelParameters(delta=d), 0.10) for d in (0.03, 0.10)
        ]
        for belief, level in ((0.02, 0.3247), (0.18, 0.0132), (0.50, 0.1325)):
            base, scaled = (m.loss(belief)["value_loss_pct"] for m in models)
            assert scaled == pytest.approx(base, rel=1e-6)
            assert base == pytest.approx(level, abs=5e-4)


class TestFirstBracket:
    def test_returns_lowest_sign_change(self):
        from ai_lab_investment.calibration.revealed_beliefs import _first_bracket

        # two roots at 0.05 and 0.3: endpoint bracketing (0.01, 0.5) would
        # see no sign change; the grid scan returns the lower one.
        gap = lambda lam: (lam - 0.05) * (lam - 0.3)  # noqa: E731
        bracket = _first_bracket(gap, (0.01, 0.5))
        assert bracket is not None
        lo, hi = bracket
        assert lo < 0.05 < hi
        assert hi < 0.3
        assert _first_bracket(lambda lam: 1.0, (0.01, 0.5)) is None
        assert _first_bracket(lambda lam: 1e12, (0.01, 0.5)) is None
