"""Flexible-scale waiting criterion of Lemma 1."""

import numpy as np
import pytest
from scipy.integrate import quad

from ai_lab_investment.models.capability_stock import CapabilityStockModel
from ai_lab_investment.models.parameters import ModelParameters
from ai_lab_investment.models.symbolic_duopoly import baseline_waiting_cutoff_interval


def test_certified_baseline_cutoff():
    lower, upper = baseline_waiting_cutoff_interval()
    cutoff = float((lower + upper) / 2)
    assert float(upper - lower) < 1e-14
    assert cutoff == pytest.approx(0.072920486615, abs=5e-13)
    params = ModelParameters()
    model = CapabilityStockModel(params.with_param(lam=cutoff))
    assert model.waiting_margin == pytest.approx(1, abs=1e-14)
    for gap, status in [(-1e-6, "interior"), (1e-6, "never")]:
        assert (
            CapabilityStockModel(params.with_param(lam=cutoff + gap)).regime() == status
        )


def test_discounted_contingent_costs():
    p = ModelParameters()
    s = 1 / (p.gamma - p.alpha)
    theta = p.gamma * s

    def discounted_moment(j):
        # Integrate the conditional Gaussian moment over the switch time.
        rate = p.r + p.lam - j * p.mu_L - p.sigma**2 * j * (j - 1) / 2
        return quad(lambda t: p.lam * np.exp(-rate * t), 0, np.inf)[0]

    k = 0.7
    m = p.lam / (p.r + p.lam - theta * p.mu_L - p.sigma**2 * theta * (theta - 1) / 2)
    scale = k / m ** (1 / p.gamma)
    assert scale**p.gamma * discounted_moment(s * p.gamma) == pytest.approx(k**p.gamma)
    bound = k * discounted_moment(0) ** (1 - 1 / p.gamma)
    assert scale * discounted_moment(s) <= bound < k
