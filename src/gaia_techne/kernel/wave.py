"""The classical wave function of consciousness: Ψ(τ) = κ·J(x(τ)).

This module implements, without dependencies, the model of the treatise
"Tratado matemático da função de onda da consciência" (sections 2 to 9). The
axis of theory is x in (-1, 1): -1 expression, 0 presentation, +1 pure
signification. In Kant's vocabulary the two horizons are soul and God, and the
peak is the world as a task (the homology is the thesis's reading, not an
identity). The intrinsic coordinate q = artanh x is the accumulated work of
objectivation; it runs to infinity, so the horizons are never reached.

- J(x) = 1 - x² = sech² q is the communicability of a position (Theorem 2.8).
- U_b(q) = 2λ log cosh q - b q: the practical demand λ pulls toward
  presentation, the accent b of a symbolic form pushes to one side (D2, D3).
- Ψ = κ·J. The practical extent κ is invisible to every theoretical
  observable (Theorem 7.1): it is decided by action, and `kappa_from_theory`
  refuses to compute it.

All of this is a symbolic presentation in Kant's sense (KU §59, AA 5:351-352):
it presents the rule of a movement by analogy and determines no object.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from enum import Enum
from typing import List, Tuple


class GaugeViolation(ValueError):
    """Raised when the practical extent κ is read off the theoretical movement (Theorem 7.1)."""


def J(x: float) -> float:
    """Communicability of a theoretical position: 1 at presentation, 0 at the horizons."""
    if not -1.0 < x < 1.0:
        raise ValueError("the horizons x = ±1 are not positions: they are never reached")
    return 1.0 - x * x


def J_of_q(q: float) -> float:
    return 1.0 / math.cosh(q) ** 2


def logcosh(q: float) -> float:
    a = abs(q)
    return a + math.log1p(math.exp(-2.0 * a)) - math.log(2.0)


def potential(q: float, lam: float = 1.0, b: float = 0.0) -> float:
    return 2.0 * lam * logcosh(q) - b * q


def force(q: float, lam: float = 1.0, b: float = 0.0) -> float:
    return -(2.0 * lam * math.tanh(q) - b)


def returns(lam: float, b: float) -> bool:
    """Theorem 4.2/4.4: every trajectory returns to presentation iff |b| < 2λ."""
    return abs(b) < 2.0 * lam


def kappa_from_theory(*_args, **_kwargs):
    """Theorem 7.1: no theoretical observable determines the practical extent."""
    raise GaugeViolation(
        "κ is the practical extent of the community: it is decided by action, "
        "and no position, period, Doppler shift or distribution of the theory determines it"
    )


@dataclass(frozen=True)
class Point:
    t: float
    q: float
    p: float

    @property
    def x(self) -> float:
        return math.tanh(self.q)

    @property
    def J(self) -> float:
        return J_of_q(self.q)

    @property
    def doppler(self) -> float:
        """ẋ: its sign is the direction (toward God/signification > 0, toward soul/expression < 0)."""
        return J_of_q(self.q) * self.p


def trajectory(E: float = 1.0, lam: float = 1.0, b: float = 0.0, t_max: float = 24.0, dt: float = 0.01,
               every: int = 5) -> List[Point]:
    """Hamiltonian movement from presentation (q = 0) with energy E, by fourth-order Runge–Kutta."""
    if E <= potential(0.0, lam, b):
        raise ValueError("the energy must exceed U_b(0) for the movement to leave presentation")
    q, p = 0.0, math.sqrt(2.0 * (E - potential(0.0, lam, b)))
    out = []
    n = int(round(t_max / dt))
    f = lambda y: force(y, lam, b)
    for k in range(n + 1):
        if k % every == 0:
            out.append(Point(k * dt, q, p))
        k1q, k1p = p, f(q)
        k2q, k2p = p + 0.5 * dt * k1p, f(q + 0.5 * dt * k1q)
        k3q, k3p = p + 0.5 * dt * k2p, f(q + 0.5 * dt * k2q)
        k4q, k4p = p + dt * k3p, f(q + dt * k3q)
        q += dt / 6.0 * (k1q + 2 * k2q + 2 * k3q + k4q)
        p += dt / 6.0 * (k1p + 2 * k2p + 2 * k3p + k4p)
    return out


def psi(points: List[Point], kappa: float = 1.0) -> List[Tuple[float, float]]:
    """Ψ(τ) = κ·J(x(τ)). With κ = 1 (allowed by the gauge theorem) the peak is 1 at every presentation."""
    if not 0.0 < kappa <= 1.0:
        raise ValueError("κ lies in (0, 1]")
    return [(pt.t, kappa * pt.J) for pt in points]


def valleys(points: List[Point]) -> List[Tuple[float, float, str]]:
    """Local minima of Ψ, with the side: 'soul' (expression, x < 0) or 'God' (pure signification, x > 0)."""
    out = []
    for a, m, c in zip(points, points[1:], points[2:]):
        if m.J < a.J and m.J <= c.J:
            out.append((m.t, m.J, "soul" if m.x < 0 else "God"))
    return out


def valley_depth(E: float, lam: float = 1.0) -> float:
    """Theorem 4.8 (b = 0): every valley equals e^(-E/λ)."""
    return math.exp(-E / lam)


class Regime(Enum):
    """Theorem 8.6: the five regions of the phase diagram under contingency."""

    HEALTH = "returns to presentation and leaves both horizons"
    EXPRESSIVE_CAPTURE = "piles up at the horizon of expression (soul)"
    ISOLATED_ABSTRACTION = "piles up at the horizon of pure signification (God)"
    DISPERSION = "piles up at both horizons and crosses presentation quickly"
    ESCAPE = "no stationary state: the accent exceeds the practical demand"


def regime(Lam: float, beta: float) -> Regime:
    """Λ = λ/T, β = b/(2T)."""
    if Lam <= abs(beta):
        return Regime.ESCAPE
    a_minus, a_plus = Lam + beta - 1.0, Lam - beta - 1.0
    if a_minus > 0 and a_plus > 0:
        return Regime.HEALTH
    if a_minus <= 0 and a_plus <= 0:
        return Regime.DISPERSION
    return Regime.EXPRESSIVE_CAPTURE if a_minus <= 0 else Regime.ISOLATED_ABSTRACTION


def stationary_density(x: float, Lam: float, beta: float) -> float:
    """Theorem 8.4: (1+x)/2 ~ Beta(Λ+β, Λ-β)."""
    if Lam <= abs(beta):
        raise ValueError("no normalizable stationary state: Λ ≤ |β| (escape)")
    a, c = Lam + beta, Lam - beta
    logB = math.lgamma(a) + math.lgamma(c) - math.lgamma(a + c)
    return math.exp((c - 1) * math.log(1 - x) + (a - 1) * math.log(1 + x) - (2 * Lam - 1) * math.log(2) - logB)


def fit(xs: List[float]) -> Tuple[float, float]:
    """Moment estimate of (Λ, β) from positions in (-1, 1), assuming the law of Theorem 8.4."""
    ys = [(1 + x) / 2 for x in xs]
    n = len(ys)
    if n < 2:
        raise ValueError("at least two positions are needed")
    m = sum(ys) / n
    v = sum((y - m) ** 2 for y in ys) / (n - 1)
    if v <= 0:
        return float("inf"), 0.0
    s = m * (1 - m) / v - 1
    a, c = m * s, (1 - m) * s
    return (a + c) / 2, (a - c) / 2


def langevin(Lam: float, beta: float, T: float = 0.5, gamma: float = 1.0, dt: float = 0.02, steps: int = 6000,
             every: int = 20, seed: int = 1) -> List[Point]:
    """Kramers dynamics (Definition 8.1) by the BAOAB integrator."""
    rng = random.Random(seed)
    lam, b = Lam * T, 2 * beta * T
    c1 = math.exp(-gamma * dt)
    c2 = math.sqrt((1 - c1 * c1) * T)
    q = p = 0.0
    out = []
    for k in range(steps):
        if k % every == 0:
            out.append(Point(k * dt, q, p))
        p += 0.5 * dt * force(q, lam, b)
        q += 0.5 * dt * p
        p = c1 * p + c2 * rng.gauss(0.0, 1.0)
        q += 0.5 * dt * p
        p += 0.5 * dt * force(q, lam, b)
    return out
