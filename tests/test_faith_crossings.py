"""Sign changes of the single-boundary reduction at the common allocation."""

import pytest

from ai_lab_investment.models.duopoly import DuopolyModel
from ai_lab_investment.models.parameters import ModelParameters
from ai_lab_investment.models.symbolic_duopoly import baseline_faith_crossing_intervals


def test_baseline_faith_crossings():
    model = DuopolyModel(ModelParameters())
    intervals = baseline_faith_crossing_intervals()
    for (lo, hi), expected in zip(
        intervals, (0.03407880089, 1.59969993890), strict=True
    ):
        assert hi - lo < 1e-14
        lam = float((lo + hi) / 2)
        assert lam == pytest.approx(expected, abs=1e-11)
        assert model.optimal_boundary_log_derivative(lam) == pytest.approx(0, abs=1e-14)
        odds = (lam / 0.06) ** (1 / 0.6)
        assert model.faith_threshold_exact(lam) == pytest.approx(odds / (1 + odds))
    assert model.optimal_boundary_log_derivative(0.02) > 0
    assert model.optimal_boundary_log_derivative(0.10) < 0
    assert model.optimal_boundary_log_derivative(2) > 0
    assert model.faith_threshold_exact(2) == 1


def test_large_hazard_markup_dominates():
    model = DuopolyModel(ModelParameters())
    lam = 1e10
    assert model.optimal_boundary_log_derivative(lam) * lam**1.5 == pytest.approx(
        model.params.sigma / (2 * 2**0.5), rel=2e-5
    )
