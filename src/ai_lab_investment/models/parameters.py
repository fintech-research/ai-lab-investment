"""Model parameters for AI compute investment under regime-switching uncertainty."""

from dataclasses import dataclass, field


@dataclass
class ModelParameters:
    """Parameters for the investment model with regime switching.

    The demand shifter X_t follows a GBM with regime-dependent drift and
    common volatility. The firm invests irreversibly in capacity K at convex
    cost I(K) = c * K^gamma, allocating a fraction phi to training and
    (1-phi) to inference. Revenue depends on regime:
      L-regime: pi_i^L = X * [(1-phi_i)*K_i]^alpha * s_i^L
      H-regime: pi_i^H = X * [phi_i*K_i]^alpha * s_i^H

    The regime switch arrival rate lambda is exogenous in the main model
    (the firm's belief about the arrival rate of transformative AI).
    An endogenous extension (xi > 0) is available for robustness:
      lambda_tilde = lam_0 + xi * [(phi_i*K_i)^eta + (phi_j*K_j)^eta]

    Attributes:
        r: Risk-adjusted discount rate (WACC).
        mu_L: Risk-adjusted demand drift in regime L (pre-adoption).
        mu_H: Risk-adjusted demand drift in regime H (post-adoption).
        sigma: Volatility of demand (common across regimes).
        lam: Arrival rate of regime switch L -> H (firm belief).
        lam_0: Exogenous baseline arrival rate (rest-of-world progress).
        xi: Scaling of firms' training contribution to arrival rate.
            Set to 0 for the exogenous-lambda model (default).
        eta: Scaling law exponent for training compute contribution to
            arrival rate (Kaplan et al. 2020). eta < 1 implies
            diminishing returns.
        alpha: Revenue elasticity to capacity (0 < alpha < 1).
        gamma: Cost convexity exponent (gamma > 1).
        c: Investment cost scale parameter.
        delta: Operating cost per unit of capacity per unit time.
        tau: Time-to-build lag (years). Set to 0 for base analytical case.
    """

    # Discount rate (WACC for AI infrastructure firms)
    r: float = 0.12
    # Risk-adjusted demand drift in low regime (pre-adoption)
    mu_L: float = 0.01
    # Risk-adjusted demand drift in high regime (post-adoption)
    mu_H: float = 0.06
    sigma: float = 0.25
    # Poisson arrival rate of regime switch L -> H (firm belief)
    lam: float = 0.10
    # Exogenous baseline arrival rate (rest-of-world AI progress)
    lam_0: float = 0.05
    # Scaling of firms' training contribution to lambda
    xi: float = 0.0
    # Scaling law exponent for training compute
    eta: float = 0.07
    # Revenue elasticity to capacity, a chosen value: scaling laws motivate
    # concave revenue but do not measure alpha. (A2) requires
    # 1 - 1/beta_H < alpha < gamma (1 - 1/beta_H); with sigma=0.25,
    # beta_H ~ 1.55, that is 0.356 < alpha < 0.534. We use 0.40.
    alpha: float = 0.40
    # Cost convexity (must be > 1)
    gamma: float = 1.5
    c: float = 1.0
    delta: float = 0.03
    tau: float = 0.0

    # Derived quantities (computed in __post_init__)
    _beta_H: float = field(init=False, repr=False)
    _beta_L: float = field(init=False, repr=False)
    _A_H: float = field(init=False, repr=False)
    _A_L: float = field(init=False, repr=False)

    def __post_init__(self):
        self._validate()
        self._compute_derived()

    def _validate(self):
        self._validate_core()
        self._validate_technology()
        self._validate_endogenous()

    def _validate_core(self):
        """Discount rate, drifts, volatility, and the switching rate (A1)."""
        if self.r <= 0:
            msg = f"Discount rate r must be positive, got {self.r}"
            raise ValueError(msg)
        if self.r <= self.mu_H:
            msg = (
                f"Discount rate r={self.r} must exceed high-regime drift "
                f"mu_H={self.mu_H} for convergence"
            )
            raise ValueError(msg)
        if self.r <= self.mu_L:
            msg = (
                f"Discount rate r={self.r} must exceed low-regime drift "
                f"mu_L={self.mu_L} for convergence"
            )
            raise ValueError(msg)
        if self.mu_H <= self.mu_L:
            msg = (
                f"High-regime drift mu_H={self.mu_H} must exceed low-regime "
                f"drift mu_L={self.mu_L} (Assumption 1: the switch to H is "
                f"a growth acceleration)"
            )
            raise ValueError(msg)
        if self.sigma <= 0:
            msg = "Volatility must be positive"
            raise ValueError(msg)
        if self.lam < 0:
            msg = f"Arrival rate lambda must be non-negative, got {self.lam}"
            raise ValueError(msg)

    def _validate_technology(self):
        """Revenue elasticity, cost curvature, and operating parameters."""
        if not 0 < self.alpha < 1:
            msg = f"Revenue elasticity alpha must be in (0,1), got {self.alpha}"
            raise ValueError(msg)
        if self.gamma <= 1:
            msg = (
                f"Cost convexity gamma must be > 1 for well-defined capacity, "
                f"got {self.gamma}"
            )
            raise ValueError(msg)
        if self.c <= 0:
            msg = f"Cost scale c must be positive, got {self.c}"
            raise ValueError(msg)
        if self.delta <= 0:
            # The interior capacity K* = [delta (...)/(r c (...))]^{1/(gamma-1)}
            # of Proposition 1 collapses to zero at delta = 0: without the
            # linear operating-cost term the reduced objective is monotone
            # in K under (A2) and has no interior maximum.
            msg = (
                f"Operating cost delta must be positive for an interior "
                f"capacity optimum (Assumption A1), got {self.delta}"
            )
            raise ValueError(msg)
        if self.tau < 0:
            msg = f"Time-to-build tau must be non-negative, got {self.tau}"
            raise ValueError(msg)

    def _validate_endogenous(self):
        if self.lam_0 < 0:
            msg = f"Baseline arrival rate lam_0 must be non-negative, got {self.lam_0}"
            raise ValueError(msg)
        if self.xi < 0:
            msg = f"Training scaling xi must be non-negative, got {self.xi}"
            raise ValueError(msg)
        if self.eta <= 0 or self.eta >= 1:
            msg = f"Scaling exponent eta must be in (0,1), got {self.eta}"
            raise ValueError(msg)

    def _compute_derived(self):
        """Compute derived quantities from primitive parameters."""
        self._beta_H = _positive_root(self.sigma, self.mu_H, self.r)
        self._beta_L = _positive_root(self.sigma, self.mu_L, self.r + self.lam)
        self._A_H = 1.0 / (self.r - self.mu_H)
        if self.lam > 0:
            self._A_L = (self.r - self.mu_H + self.lam) / (
                (self.r - self.mu_H) * (self.r - self.mu_L + self.lam)
            )
        else:
            self._A_L = 1.0 / (self.r - self.mu_L)

    @property
    def beta_H(self) -> float:
        """Positive characteristic root in regime H."""
        return self._beta_H

    @property
    def beta_L(self) -> float:
        """Positive root for regime L (effective discount r+lambda)."""
        return self._beta_L

    @property
    def A_H(self) -> float:
        """Present-value multiplier for revenue in regime H."""
        return self._A_H

    @property
    def A_L(self) -> float:
        """Present-value multiplier for revenue in regime L with switching."""
        return self._A_L

    def lambda_tilde(
        self,
        phi_i: float,
        K_i: float,
        phi_j: float = 0.0,
        K_j: float = 0.0,
    ) -> float:
        """Compute the endogenous arrival rate.

        When xi = 0 (exogenous model):
            Returns self.lam — exact recovery of the baseline model.

        When xi > 0 (endogenous model):
            lambda_tilde = lam_0 + xi * [(phi_i*K_i)^eta + (phi_j*K_j)^eta]

        Args:
            phi_i: Firm i's training fraction.
            K_i: Firm i's total capacity.
            phi_j: Firm j's training fraction.
            K_j: Firm j's total capacity.

        Returns:
            Endogenous arrival rate lambda_tilde.
        """
        if self.xi == 0:
            return self.lam

        training_i = phi_i * K_i
        training_j = phi_j * K_j
        contribution = 0.0
        if training_i > 0:
            contribution += training_i**self.eta
        if training_j > 0:
            contribution += training_j**self.eta
        return self.lam_0 + self.xi * contribution

    def with_param(self, **kwargs) -> "ModelParameters":
        """Return a new ModelParameters with specified parameters changed."""
        params = {
            "r": self.r,
            "mu_L": self.mu_L,
            "mu_H": self.mu_H,
            "sigma": self.sigma,
            "lam": self.lam,
            "lam_0": self.lam_0,
            "xi": self.xi,
            "eta": self.eta,
            "alpha": self.alpha,
            "gamma": self.gamma,
            "c": self.c,
            "delta": self.delta,
            "tau": self.tau,
        }
        params.update(kwargs)
        return ModelParameters(**params)


def _positive_root(sigma: float, mu: float, discount: float) -> float:
    """Compute the positive root of the characteristic equation.

    Solves: (sigma^2/2) * beta * (beta - 1) + mu * beta - discount = 0
    """
    a = 0.5 * sigma**2
    b = mu - 0.5 * sigma**2
    c = -discount
    discriminant = b**2 - 4 * a * c
    return (-b + discriminant**0.5) / (2 * a)
