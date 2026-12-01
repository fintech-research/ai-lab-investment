"""Tests for the exact piecewise L-regime stopping problem.

Solver-level tests of the core module. The single-firm solution object, the
belief comparative statics and everything that pins the pure-power
approximation (formerly TestReducedFormConsistency and TestBaselineBias
here) are in tests/test_base_model.py; the dilemma re-check that compared
the pure-power losses with the exact ones (formerly TestDilemmaRecheck) is in
tests/test_valuation.py with the other pure-power dilemma tests.
"""

import numpy as np
import pytest

from ai_lab_investment.models.parameters import ModelParameters
from ai_lab_investment.models.piecewise_option import (
    PiecewiseOptionModel,
    envelope_bias,
    envelope_dilemma,
    piecewise_bias,
    reduced_form_reference,
)


@pytest.fixture
def default_params():
    return ModelParameters()


@pytest.fixture
def model(default_params):
    return PiecewiseOptionModel(default_params)


@pytest.fixture
def reduced(default_params):
    return reduced_form_reference(default_params)


@pytest.fixture
def fixed_policy_solution(model, reduced):
    return model.solve(reduced["K_star"], reduced["phi_star"])


class TestSetup:
    def test_baseline_trigger_ordering(self, model, reduced):
        """The paper's trigger lies above the H-regime trigger, so the exact
        continuation problem is genuinely two-region."""
        assert pytest.approx(0.002783, abs=1e-5) == model.X_H
        assert reduced["X_star"] == pytest.approx(0.004722, abs=1e-5)
        assert reduced["X_star"] > model.X_H

    def test_coefficient_gap(self, model, reduced):
        """Forced-ODE coefficient C ~ 21.14 vs smooth-fit level ~ 16.52."""
        assert pytest.approx(21.14, abs=0.01) == model.C
        assert reduced["smooth_fit_coeff"] == pytest.approx(16.52, abs=0.01)

    def test_h_regime_payoff_matches_option_at_trigger(self, model):
        """Value matching of the H-regime problem: a_H X_H - b_H = B_H X_H^h."""
        exercised = model.a_H * model.X_H - model.b_H
        option = model.B_H * model.X_H**model.beta_H
        assert exercised == pytest.approx(option, rel=1e-12)


class TestPiecewiseSolution:
    def test_boundary_conditions_hold(self, fixed_policy_solution):
        """Value matching and smooth pasting at X*, C^1 matching at X_H*."""
        sol = fixed_policy_solution
        eps = sol.X_star * 1e-7
        assert sol.value(sol.X_star) == pytest.approx(
            sol.a_L * sol.X_star - sol.b_L, rel=1e-12
        )
        slope = (sol.value(sol.X_star) - sol.value(sol.X_star - eps)) / eps
        assert slope == pytest.approx(sol.a_L, rel=1e-5)

        X_H, p_pos, n, h = sol.X_H, sol.beta_L_pos, sol.beta_L_neg, sol.beta_H
        lower = sol.A_1 * X_H**p_pos + sol.C * X_H**h
        upper = sol.D_1 * X_H**p_pos + sol.D_2 * X_H**n + sol.g * X_H + sol.k
        assert lower == pytest.approx(upper, rel=1e-10)
        slope_lo = p_pos * sol.A_1 * X_H ** (p_pos - 1) + h * sol.C * X_H ** (h - 1)
        slope_hi = (
            p_pos * sol.D_1 * X_H ** (p_pos - 1) + n * sol.D_2 * X_H ** (n - 1) + sol.g
        )
        assert slope_lo == pytest.approx(slope_hi, rel=1e-10)

    def test_ode_residual_is_zero_in_each_region(
        self, model, fixed_policy_solution, default_params
    ):
        """The closed form solves the forced Euler ODE on both intervals."""
        sol = fixed_policy_solution
        p = default_params
        for X in [0.5 * sol.X_H, 0.9 * sol.X_H, 1.2 * sol.X_H, 0.9 * sol.X_star]:
            step = X * 1e-5
            f0 = sol.value(X)
            f1 = (sol.value(X + step) - sol.value(X - step)) / (2 * step)
            f2 = (sol.value(X + step) - 2 * f0 + sol.value(X - step)) / step**2
            resid = (
                0.5 * p.sigma**2 * X**2 * f2
                + p.mu_L * X * f1
                - (p.r + p.lam) * f0
                + p.lam * model.regime_H_option_value(X)
            )
            assert abs(resid) < 1e-6 * abs(f0)

    def test_dominates_payoff_and_is_increasing(self, fixed_policy_solution):
        sol = fixed_policy_solution
        grid = np.geomspace(1e-5, sol.X_star * 1.5, 2000)
        vals = np.array([sol.value(x) for x in grid])
        assert np.all(np.diff(vals) > 0)
        assert np.all(vals >= sol.a_L * grid - sol.b_L - 1e-15)

    def test_dominates_pure_switching_and_reduced_form(
        self, model, fixed_policy_solution, reduced, default_params
    ):
        """The exact value dominates both the replication bound (never
        exercise in L) and the reduced-form smooth-fit level."""
        sol = fixed_policy_solution
        grid = np.geomspace(1e-5, sol.X_star, 1000)
        vals = np.array([sol.value(x) for x in grid])
        switching = np.array([model.pure_switching_value(x) for x in grid])
        reduced_vals = np.where(
            grid < reduced["X_star"],
            reduced["smooth_fit_coeff"] * grid**default_params.beta_H,
            sol.a_L * grid - sol.b_L,
        )
        assert np.all(vals >= switching - 1e-14)
        assert np.all(vals >= reduced_vals - 1e-14)

    def test_pure_switching_bound_is_below_C_power(self, model, default_params):
        """C X^{beta_H} is *not* the replication bound: above X_H* the
        H-regime option is exercised, so the true forcing is smaller and the
        pure-switching value lies strictly below C X^{beta_H}."""
        grid = np.geomspace(1e-4, model.X_H * 0.99, 200)
        switching = np.array([model.pure_switching_value(x) for x in grid])
        power = model.C * grid**default_params.beta_H
        assert np.all(switching < power)
        assert model.pure_switching_coeffs()[0] < 0.0

    def test_exercise_premium_exceeds_the_replication_bound(
        self, model, fixed_policy_solution
    ):
        """A_1 is not signed relative to zero, but it must exceed the
        pure-switching coefficient: exercising in L is worth something."""
        assert model.pure_switching_coeffs()[0] < fixed_policy_solution.A_1
        assert fixed_policy_solution.A_1 < 0.0

    def test_smooth_pasting_maximizes_threshold_value(
        self, model, fixed_policy_solution, reduced
    ):
        """The free boundary is the value-maximizing threshold policy."""
        sol = fixed_policy_solution
        X_0 = 0.5 * reduced["X_star"]
        thresholds = np.linspace(sol.X_star * 0.6, sol.X_star * 1.5, 200)
        values = np.array([
            model.threshold_value(reduced["K_star"], reduced["phi_star"], b, X_0)
            for b in thresholds
        ])
        assert thresholds[np.argmax(values)] == pytest.approx(sol.X_star, rel=0.02)
        assert values.max() == pytest.approx(sol.value(X_0), rel=1e-6)


class TestFiniteDifferenceVerification:
    def test_matches_brennan_schwartz_solution(
        self, model, fixed_policy_solution, reduced
    ):
        """Independent LCP solve reproduces the closed-form value and free
        boundary."""
        sol = fixed_policy_solution
        X, F, boundary = model.finite_difference_value(
            reduced["K_star"], reduced["phi_star"], n_grid=40001
        )
        assert boundary == pytest.approx(sol.X_star, rel=1e-3)
        for X_0 in [0.25 * sol.X_star, 0.5 * sol.X_star, 1.2 * model.X_H]:
            i = int(np.argmin(np.abs(X - X_0)))
            assert F[i] == pytest.approx(sol.value(X[i]), rel=1e-6)


class TestPrecommittedOptimum:
    """The demand-free optimum of the precommitted-scale problem."""

    def test_flags_optimum_at_truncated_capacity_bound(
        self, model, monkeypatch, caplog
    ):
        from ai_lab_investment.models import piecewise_option

        monkeypatch.setattr(piecewise_option, "_LOG_K_LIMITS", (-5.0, -4.8))
        sol = model.precommitted_optimum()
        assert "Precommitted capacity reached its grid bound" in caplog.text
        # At the bound the fixed-capacity solution of that scale is returned.
        assert np.log(sol.K) == pytest.approx(-4.8, abs=1e-4)
        assert sol.X_star == pytest.approx(model.solve(sol.K, sol.phi).X_star)

    def test_grid_is_extended_to_contain_the_maximum(self, model, monkeypatch):
        """A first grid that misses the optimum, on either side, is extended
        by its own width until the maximum is interior (issue #223)."""
        from ai_lab_investment.models import piecewise_option

        reference = model.precommitted_optimum()
        for grid in ((0.5, 0.7, 0.025), (5.0, 5.2, 0.025)):
            monkeypatch.setattr(piecewise_option, "_LOG_K_GRID", grid)
            fresh = PiecewiseOptionModel(model.params).precommitted_optimum()
            assert pytest.approx(reference.K, rel=1e-6) == fresh.K
            assert fresh.X_star == pytest.approx(reference.X_star, rel=1e-6)

    def test_optimum_below_the_former_fixed_grid(self, caplog):
        """Pessimistic belief (0.2 lambda) at joint draw 219, next to the upper
        bound of (A2): the optimum lies at log K = -75.3, below the floor
        -70 of the former fixed grid, and the trigger is polished."""
        params = ModelParameters(
            r=0.148764594,
            mu_L=0.00839765329,
            mu_H=0.063307687,
            sigma=0.264113145,
            lam=0.2 * 0.110719652,
            alpha=0.417669282,
            gamma=1.26839641,
            delta=0.0324627702,
            c=1.18484633,
        )
        model = PiecewiseOptionModel(params)
        sol = model.precommitted_optimum()
        assert caplog.text == ""
        assert np.log(sol.K) == pytest.approx(-75.25, abs=0.01)
        assert sol.X_star == pytest.approx(
            model.static_trigger(sol.K, sol.phi), rel=1e-4
        )
        for shift in (-0.1, 0.1):
            assert model.exercise_premium(
                sol.K * np.exp(shift), sol.phi
            ) < model.exercise_premium(sol.K, sol.phi)

    def test_agrees_with_the_demand_stated_optimum(self, model, reduced):
        """Below the trigger the Nelder-Mead optimum at X_0 is the same
        policy, and the same value."""
        X_0 = 0.5 * reduced["X_star"]
        stated = model.optimal_policy(X_0)
        assert stated is not None
        free = model.precommitted_optimum()
        assert free.X_star == pytest.approx(stated.X_star, rel=1e-5)
        assert pytest.approx(stated.K, rel=1e-4) == free.K
        assert free.phi == pytest.approx(stated.phi, abs=1e-6)
        assert free.value(X_0) == pytest.approx(stated.value(X_0), rel=1e-9)

    def test_agrees_with_the_preemption_module(self, default_params):
        """`ExactPreemptionGame.single_firm` solves the same problem with
        Green's-function tables (issue #173)."""
        from ai_lab_investment.models.preemption_exact import ExactPreemptionGame

        for lam in (0.05, 0.10, 0.20):
            params = default_params.with_param(lam=lam)
            entry = ExactPreemptionGame(params, "precommitted").single_firm()
            free = PiecewiseOptionModel(params).precommitted_optimum()
            assert entry.enters
            assert free.X_star == pytest.approx(entry.X_entry, rel=1e-4)
            assert pytest.approx(entry.K, rel=1e-4) == free.K

    def test_beats_waiting_with_precommitted_scale(self, model):
        free = model.precommitted_optimum()
        assert np.isfinite(model.exercise_premium(free.K, free.phi))
        assert free.npv_at_trigger() > model.pure_switching_value(free.X_star)

    def test_dominates_neighbouring_policies(self, model, reduced):
        free = model.precommitted_optimum()
        X_0 = 0.5 * reduced["X_star"]
        best = model.threshold_value(free.K, free.phi, free.X_star, X_0)
        assert best == pytest.approx(free.value(X_0), rel=1e-10)
        for dK, dX, dphi in [
            (1.1, 1.0, 0.0),
            (0.9, 1.0, 0.0),
            (1.0, 1.1, 0.0),
            (1.0, 0.9, 0.0),
            (1.0, 1.0, 0.03),
            (1.0, 1.0, -0.03),
        ]:
            other = model.threshold_value(
                free.K * dK, free.phi + dphi, free.X_star * dX, X_0
            )
            assert other < best

    def test_static_trigger_is_the_scale_first_order_condition(self, model):
        p = model.params
        K, phi = 0.01, 0.6
        X = model.static_trigger(K, phi)
        a_L, _ = model.exercise_payoff_coeffs(K, phi)
        marginal = p.delta / p.r + p.c * p.gamma * K ** (p.gamma - 1.0)
        assert p.alpha * a_L * X / K == pytest.approx(marginal, rel=1e-12)


class TestLowLambdaBranch:
    def test_one_region_solution_at_low_lambda(self, default_params):
        """When the exact trigger falls below X_H* the problem collapses to
        the single-region case, where the pure-power forcing is exact."""
        params = default_params.with_param(lam=0.02)
        pw = PiecewiseOptionModel(params)
        sol = pw.optimal_policy(0.5 * reduced_form_reference(params)["X_star"])
        assert sol is not None
        assert not sol.two_region
        assert sol.D_1 == 0.0 and sol.D_2 == 0.0

    def test_convention_overstates_value_at_low_lambda(self, default_params):
        """At low arrival rates the beta_H discounting convention is too
        generous: the reduced form overstates its own policy's value."""
        b = piecewise_bias(default_params.with_param(lam=0.02))
        assert b["reported_value_bias_pct"] > 10.0
        assert b["trigger_bias_fixed_pct"] < 0.0


class TestEnvelope:
    """The unrestricted post-switch scale (exercise envelope).

    The closed-form solution fixes the post-switch capacity at K_H*; a firm
    that has not invested when the switch arrives above X_H* re-optimizes
    scale. These tests pin the size of that restriction at baseline.
    """

    @pytest.fixture(scope="class")
    def envelope(self):
        return envelope_bias(ModelParameters())

    def test_envelope_capacity_matches_K_H_at_trigger(self, model):
        K = model.envelope_capacity(model.X_H)[0]
        assert pytest.approx(model.K_H, rel=1e-5) == K

    def test_envelope_exceeds_fixed_scale_payoff_above_trigger(self, model):
        """At 2 X_H* re-optimizing scale raises the exercise NPV by ~13.6%."""
        X = 2.0 * model.X_H
        fixed = model.a_H * X - model.b_H
        env = model.envelope_payoff(X)[0]
        assert env / fixed - 1.0 == pytest.approx(0.1364, abs=0.002)
        assert model.envelope_capacity(X)[0] > model.K_H

    def test_forcing_agrees_below_trigger(self, model):
        X = np.geomspace(1e-5, model.X_H * 0.999, 20)
        pre = model.regime_H_forcing(X, "precommitted")
        env = model.regime_H_forcing(X, "envelope")
        np.testing.assert_allclose(pre, env)

    def test_finite_difference_threshold_matches_closed_form(self, model, reduced):
        """The generalized FD solver reproduces the affine closed forms for
        a threshold policy and for the pure switching strategy."""
        K, phi, X_star = reduced["K_star"], reduced["phi_star"], reduced["X_star"]
        X_0 = 0.5 * X_star
        grid, F, _ = model.finite_difference_value(K, phi, n_grid=8001, X_stop=X_star)
        fd = float(np.interp(np.log(X_0), np.log(grid), F))
        assert fd == pytest.approx(model.threshold_value(K, phi, X_star, X_0), rel=1e-4)
        grid, F, _ = model.finite_difference_value(
            K, phi, n_grid=8001, X_stop=float("inf")
        )
        fd = float(np.interp(np.log(X_0), np.log(grid), F))
        assert fd == pytest.approx(model.pure_switching_value(X_0), rel=1e-4)

    def test_waiting_dominates_at_baseline(self, envelope):
        """Under the envelope the unrestricted optimum at baseline never
        invests before the switch, at the paper's scale or any other."""
        assert not bool(envelope["invests_before_switch"])
        assert np.isinf(envelope["X_star_envelope_fixed_policy"])
        assert (
            envelope["value_pure_switching_envelope"]
            > (envelope["value_paper_policy_envelope"])
        )

    def test_policy_loss_at_baseline(self, envelope):
        """Pins the numbers quoted in Internet Appendix B: the paper's policy
        delivers about 93% of the unrestricted optimum, against 97.4% of
        the precommitted-scale optimum."""
        assert envelope["policy_loss_pct"] == pytest.approx(6.9, abs=0.2)
        assert envelope["reduced_formula_error_pct"] == pytest.approx(-15.1, abs=0.3)
        assert envelope["value_bias_vs_reduced_pct"] == pytest.approx(26.5, abs=0.5)

    def test_finite_trigger_survives_at_low_lambda(self):
        """For lambda = 0.05 the unrestricted problem still has a finite
        trigger (above X_H*, with a larger scale); for lambda = 0.02 the
        trigger lies below X_H*, where the envelope is immaterial."""
        e05 = envelope_bias(ModelParameters(lam=0.05), n_grid=4001)
        assert bool(e05["invests_before_switch"])
        assert e05["X_star_envelope_opt"] == pytest.approx(0.0173, abs=0.001)
        assert e05["policy_loss_pct"] == pytest.approx(1.3, abs=0.2)
        e02 = envelope_bias(ModelParameters(lam=0.02), n_grid=4001)
        assert bool(e02["invests_before_switch"])
        assert e02["X_star_envelope_opt"] < PiecewiseOptionModel(ModelParameters()).X_H
        pre = piecewise_bias(ModelParameters(lam=0.02))["policy_loss_pct"]
        assert e02["policy_loss_pct"] == pytest.approx(pre, abs=0.5)

    def test_dilemma_degenerates_for_optimistic_beliefs(self):
        """Beliefs whose unrestricted optimum is to wait share the
        belief-invariant pure switching policy and incur no loss."""
        d = envelope_dilemma(
            ModelParameters(), lambda_invest_values=(0.02, 0.20), n_grid=2001
        )
        i_low = d["lambda_invest"].index(0.02)
        i_high = d["lambda_invest"].index(0.20)
        assert d["loss_envelope_pct"][i_low] == pytest.approx(42.7, abs=1.5)
        assert d["loss_envelope_pct"][i_high] == pytest.approx(0.0, abs=1e-6)
        assert np.isinf(d["trigger_envelope"][i_high])
