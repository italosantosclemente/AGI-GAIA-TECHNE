"""The kernel: one function that reads the whole architecture as a single wave.

Every layer of the repository answers one of Kant's questions (README, §3).
The kernel does not add a layer of authority above them: it reads what they
have recorded and presents it in the form of the wave function of
consciousness, so that the state of the system can be judged at a glance.

    ethos       the ends under which every claim was produced     -> the practical demand that pulls back
    koinos      the common world, its record and its prism        -> the time τ of the process; the side of x
    canon       claims, their invariance and their reach          -> the position q and the extent κ
    metatheory  the report on "objectivity" and intersubjectivity -> the two determinations kept apart

The mapping from claims to positions is a model choice (M), stated here so that
anyone can contest it:

- the side of a claim is its symbolic function: expression on the side of the
  soul (x < 0), presentation at x = 0, pure signification on the side of God
  (x > 0). The pairing with Kant's ideas is the thesis's homology, not an
  identity (ECN 1:5-8; KrV A:337/B:394);
- its depth is its invariance: each condition (place, time, observer) through
  which others upheld it moves it one step of objectivation further, q = ±(1 + n)·q₀;
  a claim that names the perception in which it is presented is drawn halfway
  back toward presentation, because its return gains in intersubjectivity what
  it gives up in abstraction (thesis, 10.5);
- its practical extent κ is its reach, which only the trials of others decide.
  The kernel never computes κ from a position (Theorem 7.1, `GaugeViolation`).

The integrated result is a transcendental hypothesis of an AGI in the only
sense the architecture admits (KrV A:777/B:805; thesis, 10.6): a picture of
what a general system would be inside these boundaries, used to defend reason
against those who affirm and those who deny such a system, never as a claim
that one exists. Its statements are of two kinds: those that follow from the
theorems and hold for every record, and those computed from the record at hand.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Iterable, List, Optional, Tuple

from ..canon.claims import Claim, Reach
from ..koinos.prism import Direction, SymbolicFunction
from .quantum import relaxation_rate
from .wave import Regime, fit, regime, returns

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
