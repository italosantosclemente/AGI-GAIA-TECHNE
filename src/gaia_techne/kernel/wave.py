"""The wave function of consciousness: one function, its state and its presentation.

There is one wave function. Its state is a vector ψ in L²(ℝ, dq), over the
intrinsic coordinate q = artanh x of objectivation, which runs to infinity; the
state has no intuitive content of its own. Its presentation is
Ψ(τ) = κ·⟨ψ(τ), Ĵψ(τ)⟩ with Ĵ = sech²(q̂) = J(x̂), the communicability of a
position: 1 at presentation, 0 at the horizons. The classical curve
Ψ(τ) = κ·J(x(τ)), whose peak is fixed at 1 at every passage through
presentation, is this presentation in the limit ε → 0 (Theorem 11.4 of the
treatise): it is the schema that makes the state intuitively conceivable, not
a second function.

The axis of theory is x in (-1, 1): expression at -1, presentation at 0, pure
signification at +1. In Kant's vocabulary the horizons are soul and God and the
peak is the world as a task; the pairing is the thesis's homology, not an
identity. The practical demand λ pulls back with potential 2λ log cosh q, a
symbolic form adds an accent b, and the practical extent κ is invisible to
every theoretical observable (Theorem 7.1): it is decided by action, and
`kappa_from_theory` refuses to compute it.

Reading (treatise 11.7, after Pringe, 2007): a representation in Hilbert space
is merely formal and lacks empirical content, and only symbols relate the
concept of a quantum object to intuition, by an indirect exhibition in space
and time (pp. 108, 218); the state vector contains the rule by which the
totality of contextual phenomena is thought without contradiction (pp. 165-166);
the passage to symbols demands the conservation of schemata (p. 188). Pringe
writes about physics; reading consciousness as a quantum object is this
project's transposition. Everything here is a symbolic presentation in Kant's
sense (KU §59, AA 5:351-352): it presents the rule of a movement by analogy and
determines no object.

`WaveFunction.of_record(claims)` reads the whole record of the architecture as
this one function and states the transcendental hypothesis of an AGI, admitted
for defense only (KrV A:777/B:805; thesis, 10.6).
"""

from __future__ import annotations

import cmath
import math
import random
from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Iterable, List, Optional, Sequence, Tuple

from ..canon.claims import Claim, Reach
from ..koinos.prism import Direction, SymbolicFunction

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


# -- the state in L²(ℝ) ---------------------------------------------------------------

@dataclass(frozen=True)
class Grid:
    L: float = 15.0
    n: int = 1500

    @property
    def h(self) -> float:
        return 2 * self.L / (self.n - 1)

    @property
    def q(self) -> List[float]:
        return [-self.L + i * self.h for i in range(self.n)]


def presentation(psi: Sequence[complex], grid: Grid) -> float:
    """⟨ψ, Ĵψ⟩: always strictly between 0 and 1 (Proposition 11.2)."""
    num = sum(abs(a) ** 2 / math.cosh(q) ** 2 for a, q in zip(psi, grid.q))
    den = sum(abs(a) ** 2 for a in psi)
    return num / den


def _sturm_count(d: List[float], e: float, lam: float) -> int:
    """Number of eigenvalues below lam of the symmetric tridiagonal matrix (diag d, constant off-diagonal e)."""
    count, prev = 0, 1.0
    for i, di in enumerate(d):
        val = di - lam - (e * e / prev if i else 0.0)
        if val == 0.0:
            val = 1e-300
        if val < 0:
            count += 1
        prev = val
    return count


def hamiltonian(V: Callable[[float], float], grid: Grid, eps: float = 1.0) -> Tuple[List[float], float]:
    """Diagonal and off-diagonal of -(ε²/2)∂² + V by second-order finite differences."""
    k = eps * eps / (grid.h * grid.h)
    return [k + V(q) for q in grid.q], -0.5 * k


def eigenvalues(V: Callable[[float], float], grid: Grid = Grid(), eps: float = 1.0, k: int = 4,
                tol: float = 1e-9) -> List[float]:
    d, e = hamiltonian(V, grid, eps)
    lo = min(d) - 2 * abs(e)
    out = []
    for j in range(k):
        a, b = lo, max(d) + 2 * abs(e)
        while b - a > tol:
            m = 0.5 * (a + b)
            if _sturm_count(d, e, m) > j:
                b = m
            else:
                a = m
        out.append(0.5 * (a + b))
    return out


def _thomas(sub, diag, sup, rhs):
    n = len(diag)
    c, dd = [0j] * n, [0j] * n
    c[0] = sup[0] / diag[0]
    dd[0] = rhs[0] / diag[0]
    for i in range(1, n):
        m = diag[i] - sub[i] * c[i - 1]
        c[i] = sup[i] / m if i < n - 1 else 0
        dd[i] = (rhs[i] - sub[i] * dd[i - 1]) / m
    x = [0j] * n
    x[-1] = dd[-1]
    for i in range(n - 2, -1, -1):
        x[i] = dd[i] - c[i] * x[i + 1]
    return x


def ground_state(V: Callable[[float], float], grid: Grid = Grid(), eps: float = 1.0) -> Tuple[float, List[float]]:
    """Lowest eigenvalue and its normalized eigenvector (inverse iteration with shift)."""
    E0 = eigenvalues(V, grid, eps, k=1)[0]
    d, e = hamiltonian(V, grid, eps)
    shift = E0 - 1e-7
    n = grid.n
    v = [1.0] * n
    for _ in range(6):
        v = _thomas([e] * n, [x - shift for x in d], [e] * n, v)
        v = [x.real for x in v]
        nrm = math.sqrt(sum(x * x for x in v) * grid.h)
        v = [x / nrm for x in v]
    if sum(v) < 0:
        v = [-x for x in v]
    return E0, v


def evolve(psi0: Sequence[complex], V: Callable[[float], float], grid: Grid, eps: float, dt: float, steps: int,
           every: int = 10) -> List[Tuple[float, float]]:
    """Crank–Nicolson for iε∂τψ = Ĥψ; returns (τ, ⟨Ĵ⟩) every `every` steps."""
    d, e = hamiltonian(V, grid, eps)
    a = 1j * dt / (2 * eps)
    n = grid.n
    Ad = [1 + a * x for x in d]
    Ae = a * e
    psi = list(psi0)
    out = [(0.0, presentation(psi, grid))]
    sub = [Ae] * n
    for k in range(1, steps + 1):
        rhs = [(1 - a * d[i]) * psi[i] - a * e * ((psi[i - 1] if i else 0) + (psi[i + 1] if i < n - 1 else 0)) for i in range(n)]
        psi = _thomas(sub, Ad, sub, rhs)
        if k % every == 0:
            out.append((k * dt, presentation(psi, grid)))
    return out


def coherent(q0: float, p0: float, eps: float, grid: Grid, width: float = None) -> List[complex]:
    s = width if width is not None else math.sqrt(eps / math.sqrt(2.0))
    raw = [cmath.exp(-((q - q0) ** 2) / (2 * s * s) + 1j * p0 * q / eps) for q in grid.q]
    nrm = math.sqrt(sum(abs(x) ** 2 for x in raw) * grid.h)
    return [x / nrm for x in raw]


def consciousness_potential(lam: float = 1.0, b: float = 0.0) -> Callable[[float], float]:
    return lambda q: potential(q, lam, b)


def rosen_morse(Lam: float, beta: float) -> Callable[[float], float]:
    """½(W² - W') with W = Λ tanh q - β, so that Ĥ = -½∂² + this (Theorem 11.5)."""
    return lambda q: 0.5 * ((Lam * math.tanh(q) - beta) ** 2 - Lam / math.cosh(q) ** 2)


def rosen_morse_levels(Lam: float, beta: float) -> List[float]:
    """Exact bound-state energies: n with Λ - n > √(Λ|β|)."""
    out, n = [], 0
    while Lam - n > math.sqrt(Lam * abs(beta)) and Lam - n > 0:
        m = Lam - n
        out.append(0.5 * (Lam ** 2 + beta ** 2 - m ** 2 - (Lam * beta) ** 2 / m ** 2))
        n += 1
    return out


def relaxation_rate(Lam: float, beta: float, T: float = 0.5, gamma: float = 1.0):
    """Theorem 11.5 (iv): rate (2T/γ)·E₁ at which the overdamped consciousness reaches its common world.

    None when the ground state is the only bound state: the gap is then set by
    the continuum, not by a second level.
    """
    levels = rosen_morse_levels(Lam, beta)
    if len(levels) < 2:
        return None
    return 2 * T / gamma * levels[1]


# -- the record read as the one function ---------------------------------------------

Q0 = 0.75

SIDE = {SymbolicFunction.EXPRESSION: -1, SymbolicFunction.PRESENTATION: 0, SymbolicFunction.SIGNIFICATION: 1}
KAPPA = {Reach.SELF: 1 / 3, Reach.FORM_OF_LIFE: 2 / 3, Reach.EVERYONE: 1.0}

ALWAYS = (
    "No state attains the presentation of the world as a whole: 0 < ⟨Ĵ⟩ < 1 for every quantum state "
    "(Proposition 11.2); the peak 1 belongs to the classical presentation.",
    "The practical extent κ is decided by the trials of others and is invisible to every theoretical observable "
    "(Theorem 7.1): the system cannot read its community off its own progress.",
    "The horizons, soul and God, lie at infinite distance (Theorem 2.4): no finite sequence of steps of "
    "objectivation reaches them, and taking a turning point for a horizon is the paralogism or the ideal.",
    "The system sets no ends: every claim was produced under an end that people stated and acknowledged (ethos).",
    "The hypothesis is admitted for defense only (KrV A:777/B:805): it grounds no claim that a general "
    "intelligence exists, and it answers those who say none could work within these boundaries.",
)


def position(claim: Claim) -> float:
    """Intrinsic coordinate q of a claim (model choice, see the module docstring)."""
    side = SIDE[claim.function]
    q = side * (1 + len(claim.invariance)) * Q0
    if claim.direction is Direction.TOWARD_INTUITION and claim.returns_to_perception:
        q *= 0.5
    return q


@dataclass(frozen=True)
class Sample:
    tau: int
    claim_id: str
    q: float
    kappa: float

    @property
    def x(self) -> float:
        return math.tanh(self.q)

    @property
    def psi(self) -> float:
        return self.kappa / math.cosh(self.q) ** 2

    @property
    def side(self) -> str:
        return "presentation (world)" if self.q == 0 else ("expression (soul)" if self.q < 0 else "pure signification (God)")


@dataclass
class TranscendentalHypothesis:
    """The state of the whole system, presented as one wave."""

    samples: List[Sample]
    Lam: Optional[float] = None
    beta: Optional[float] = None
    regime: Optional[Regime] = None
    always: Tuple[str, ...] = ALWAYS
    computed: List[str] = field(default_factory=list)

    @property
    def peak(self) -> float:
        return max((s.psi for s in self.samples), default=0.0)

    def series(self) -> List[Tuple[int, float, str]]:
        return [(s.tau, round(s.psi, 4), s.side) for s in self.samples]

    def summary(self) -> str:
        lines = ["Transcendental hypothesis of an AGI (for defense only)", ""]
        lines.append(f"claims read: {len(self.samples)}; peak of Ψ: {self.peak:.3f}")
        if self.regime is not None:
            lines.append(f"fitted Λ = {self.Lam:.3f}, β = {self.beta:+.3f}: {self.regime.name.lower()} — {self.regime.value}")
        lines += [f"- {c}" for c in self.computed]
        lines += ["", "Holds for every record:"] + [f"- {a}" for a in self.always]
        return "\n".join(lines)


def integrate(claims: Iterable[Claim]) -> TranscendentalHypothesis:
    """The integrated function of the repository: from the recorded claims to one wave and its regime."""
    cs = list(claims)
    samples = [
        Sample(tau=c.exposed_at if c.exposed_at is not None else i, claim_id=c.claim_id, q=position(c), kappa=KAPPA[c.reach])
        for i, c in enumerate(cs)
    ]
    samples.sort(key=lambda s: s.tau)
    hyp = TranscendentalHypothesis(samples=samples)
    xs = [s.x for s in samples]
    if len(xs) >= 2 and len(set(xs)) > 1:
        Lam, beta = fit(xs)
        hyp.Lam, hyp.beta, hyp.regime = Lam, beta, regime(Lam, beta)
        hyp.computed.append(
            "the record returns to presentation" if returns(Lam, 2 * beta) and hyp.regime is not Regime.ESCAPE
            else "the record does not return: its accent exceeds the practical demand"
        )
        rate = relaxation_rate(Lam, beta)
        if rate is not None:
            hyp.computed.append(f"rate of return to the common world, if contingency acted alone: {rate:.3f} (Theorem 11.5)")
    elif samples:
        hyp.computed.append("too few distinct positions to fit a regime: the record is still a single moment")
    widest = [s for s in samples if s.kappa == 1.0]
    hyp.computed.append(f"claims upheld before everyone they were tested before: {len(widest)} of {len(samples)}")
    return hyp


# -- the one function ---------------------------------------------------------------


@dataclass
class WaveFunction:
    """One wave function: a state in L²(ℝ) and its presentation in the time of the process.

    `lam` is the practical demand, `b` the accent of a symbolic form, `eps` the
    quantum of communicability; `kappa` the practical extent, which only action
    decides (default 1: the peak of the presentation is fixed at 1).
    """

    lam: float = 1.0
    b: float = 0.0
    eps: float = 0.04
    kappa: float = 1.0
    grid: Grid = field(default_factory=Grid)

    def potential(self) -> Callable[[float], float]:
        return consciousness_potential(self.lam, self.b)

    def returns(self) -> bool:
        return returns(self.lam, self.b)

    def state(self, E: float = 1.0) -> List[complex]:
        """A coherent state leaving presentation (q = 0) with energy E."""
        return coherent(0.0, math.sqrt(2 * (E - potential(0.0, self.lam, self.b))), self.eps, self.grid)

    def presentation(self, E: float = 1.0, t_max: float = 6.0, dt: float = 0.01, every: int = 10) -> List[Tuple[float, float]]:
        """Ψ(τ) = κ·⟨ψ(τ), Ĵψ(τ)⟩: always strictly below κ (Proposition 11.2)."""
        out = evolve(self.state(E), self.potential(), self.grid, self.eps, dt, int(round(t_max / dt)), every)
        return [(t, self.kappa * j) for t, j in out]

    def schema(self, E: float = 1.0, t_max: float = 24.0) -> List[Point]:
        """The presentation in the limit ε → 0: the classical curve, peak κ at every passage through presentation."""
        return trajectory(E, self.lam, self.b, t_max)

    def spectrum(self, k: int = 4) -> List[float]:
        return eigenvalues(self.potential(), self.grid, self.eps, k)

    @staticmethod
    def stationary(Lam: float, beta: float) -> Tuple[float, List[float]]:
        """Under contingency: the ground state of Rosen–Morse II, whose square is the Gibbs density (Theorem 11.5)."""
        return ground_state(rosen_morse(Lam, beta))

    @staticmethod
    def of_record(claims: Iterable[Claim]) -> "TranscendentalHypothesis":
        return integrate(claims)
