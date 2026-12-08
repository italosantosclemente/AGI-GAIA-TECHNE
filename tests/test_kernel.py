import math

import pytest

from gaia_techne.canon import Claim, Procedure, ProcedureKind, Reach, Trial, Variation
from gaia_techne.kernel import GaugeViolation, Regime, integrate, kappa_from_theory, regime, returns
from gaia_techne.kernel import quantum as Q
from gaia_techne.kernel import wave as W
from gaia_techne.koinos import Direction, SymbolicFunction


def test_horizons_are_not_positions():
    with pytest.raises(ValueError):
        W.J(1.0)
    assert W.J(0.0) == 1.0


def test_kappa_is_invisible_to_theory():
    with pytest.raises(GaugeViolation):
        kappa_from_theory([0.1, 0.2])


def test_peak_one_and_valleys_alternate_without_accent():
    pts = W.trajectory(E=1.0, b=0.0, t_max=12)
    assert max(p.J for p in pts) == pytest.approx(1.0, abs=1e-6)
    vs = W.valleys(pts)
    assert [v[2] for v in vs[:4]] == ["God", "soul", "God", "soul"]
    for _, depth, _ in vs:
        assert depth == pytest.approx(W.valley_depth(1.0), abs=2e-3)


def test_accent_deepens_its_side():
    vs = W.valleys(W.trajectory(E=1.5, b=1.0, t_max=12))
    god = [d for _, d, s in vs if s == "God"]
    soul = [d for _, d, s in vs if s == "soul"]
    assert max(god) < min(soul)


def test_return_criterion_and_regimes():
    assert returns(1.0, 1.9) and not returns(1.0, 2.0)
    assert regime(3, 0) is Regime.HEALTH
    assert regime(1.2, -0.6) is Regime.EXPRESSIVE_CAPTURE
    assert regime(1.2, 0.6) is Regime.ISOLATED_ABSTRACTION
    assert regime(0.6, 0) is Regime.DISPERSION
    assert regime(1, 1) is Regime.ESCAPE


def test_stationary_density_is_normalized():
    n = 4000
    s = sum(W.stationary_density(-1 + (i + 0.5) * 2 / n, 3.0, -1.0) for i in range(n)) * 2 / n
    assert s == pytest.approx(1.0, abs=1e-3)


def test_quantum_presentation_never_reaches_one():
    g = Q.Grid(L=10, n=600)
    for w in (1.0, 0.3, 0.1):
        assert 0 < Q.presentation(Q.coherent(0.0, 0.0, 0.05, g, width=w), g) < 1


def test_rosen_morse_ground_state_is_gibbs():
    g = Q.Grid(L=12, n=900)
    Lam, beta = 3.0, -1.0
    levels = Q.eigenvalues(Q.rosen_morse(Lam, beta), g, k=2)
    exact = Q.rosen_morse_levels(Lam, beta)
    assert levels[0] == pytest.approx(exact[0], abs=2e-3)
    assert levels[1] == pytest.approx(exact[1], abs=5e-3)
    E0, v = Q.ground_state(Q.rosen_morse(Lam, beta), g)
    gibbs = [math.cosh(q) ** (-2 * Lam) * math.exp(2 * beta * q) for q in g.q]
    z = sum(gibbs) * g.h
    assert max(abs(a * a - b / z) for a, b in zip(v, gibbs)) < 1e-3


def test_poschl_teller_density_is_communicability():
    g = Q.Grid(L=12, n=900)
    E0, v = Q.ground_state(lambda q: -1 / math.cosh(q) ** 2, g)
    assert E0 == pytest.approx(-0.5, abs=1e-3)
    assert max(abs(a * a - 0.5 / math.cosh(q) ** 2) for a, q in zip(v, g.q)) < 1e-3


def test_spectrum_discrete_iff_return():
    small, big = Q.Grid(L=8, n=500), Q.Grid(L=16, n=1000)
    V1 = Q.consciousness_potential(1.0, 1.0)
    assert Q.eigenvalues(V1, small, eps=0.5, k=2) == pytest.approx(Q.eigenvalues(V1, big, eps=0.5, k=2), abs=1e-2)
    V3 = Q.consciousness_potential(1.0, 3.0)
    assert Q.eigenvalues(V3, big, eps=0.5, k=1)[0] < Q.eigenvalues(V3, small, eps=0.5, k=1)[0] - 5


def test_crank_nicolson_keeps_presentation_below_one():
    g = Q.Grid(L=8, n=500)
    psi0 = Q.coherent(0.0, math.sqrt(2.0), 0.1, g)
    out = Q.evolve(psi0, Q.consciousness_potential(), g, eps=0.1, dt=0.01, steps=300, every=30)
    assert all(0 < j < 1 for _, j in out)
    assert min(j for _, j in out) < 0.6


def _claim(i, fn, reach_trials=(), varied=()):
    c = Claim(f"c{i}", "x", "model", "e1", fn, Direction.AWAY_FROM_LIFE,
              procedures=[Procedure(ProcedureKind.REPETITION, "repeat")], returns_to_perception="repeat")
    for k, r in enumerate(reach_trials):
        c.trials.append(Trial(f"lab{k}", ProcedureKind.REPETITION, True, r, varied=frozenset(varied)))
    c.exposed_at = i
    return c


def test_invariance_counts_only_others_through_public_procedures():
    c = _claim(0, SymbolicFunction.SIGNIFICATION, (Reach.EVERYONE,), (Variation.PLACE, Variation.OBSERVER))
    assert c.invariance == {Variation.PLACE, Variation.OBSERVER}
    c.trials.append(Trial("model", ProcedureKind.REPETITION, True, Reach.EVERYONE, varied=frozenset({Variation.TIME})))
    assert Variation.TIME not in c.invariance


def test_integrate_reads_the_record_as_one_wave():
    cs = [_claim(0, SymbolicFunction.PRESENTATION, (Reach.EVERYONE,)),
          _claim(1, SymbolicFunction.SIGNIFICATION, (Reach.FORM_OF_LIFE,), (Variation.PLACE,)),
          _claim(2, SymbolicFunction.EXPRESSION),
          _claim(3, SymbolicFunction.PRESENTATION, (Reach.FORM_OF_LIFE,))]
    h = integrate(cs)
    assert h.peak == pytest.approx(1.0)
    assert [s.side for s in h.samples][:3] == ["presentation (world)", "pure signification (God)", "expression (soul)"]
    assert h.regime is not None
    assert "for defense only" in h.summary()
