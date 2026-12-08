"""The quantum wave function of consciousness (treatise, section 11).

The state is a vector ψ in L²(ℝ, dq), without intuitive content of its own; the
intersubjectivity of the state is the Born expectation of the presentation
observable Ĵ = sech²(q̂); the classical curve of `kernel.wave`, peak fixed at 1,
is the limit ε → 0 of that expectation (Theorem 11.4).

Reading (treatise 11.7, after Pringe, 2007): a representation in Hilbert space
is merely formal and lacks empirical content, and only symbols relate the
concept of a quantum object to intuition, by an indirect exhibition in space
and time (pp. 108, 218); the state vector contains the rule by which the
totality of contextual phenomena is thought without contradiction (pp. 165-166);
and the passage to symbols demands the conservation of schemata, so that quantum
theory presupposes classical physics (p. 188). Pringe writes about physics;
reading consciousness as a quantum object is the author's transposition.

Pure Python: finite differences, Sturm bisection for eigenvalues, inverse
iteration for eigenvectors, Crank–Nicolson (norm-preserving) for the dynamics.
"""

from __future__ import annotations

import cmath
import math
from dataclasses import dataclass
from typing import Callable, List, Sequence, Tuple

from .wave import potential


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
