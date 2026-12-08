"""Metatheory: "objectivity" measured as invariance, intersubjectivity as return to presentation.

Thesis, subsection 10.5: the metatheory of "objectivity" as intersubjectivity is
the reflection that measures every form by two determinations from within the
boundary of a discursive understanding: the invariance a claim reaches, and its
return from pure signification to a presentation that others can follow.
Taken in the sense of the canon, it is an ethico-teleology: it orients the
progress of every form by an end that the practical use of reason sets, the
widening of intersubjectivity, and it holds the ideas that frame that progress
as horizons of a task, not as objects that a form could reach.
These indices measure those determinations over a set of claims. They are
reports for human judgment, not verdicts.

The report is a sign, not a forecast. Progress of a free being cannot be
predicted from its freedom (AA 7:81, 84-85), and critical philosophy "cannot
prophesy" where human doing is at stake (ECW 22:165). `widening` describes the
record as it stands; it predicts nothing.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Dict, Iterable, List

from ..canon.claims import Claim, ProcedureKind, Reach, Stage


@dataclass(frozen=True)
class Report:
    claims: int
    presentable_share: float
    restricted_share: float
    experience_share: float
    shared_share: float
    reach_distribution: Dict[str, int]
    procedure_monoculture: float
    flagged_share: float
    refuted_share: float = 0.0
    revised: int = 0
    invariance_distribution: Dict[int, int] = None  # number of varied conditions -> claims

    @property
    def widening(self) -> bool:
        """True when the record keeps claims open to a wider community than their source."""
        return self.presentable_share >= 0.5 and self.restricted_share < 0.5


def _share(n: int, total: int) -> float:
    return round(n / total, 3) if total else 0.0


def report(claims: Iterable[Claim]) -> Report:
    cs: List[Claim] = list(claims)
    total = len(cs)
    objectual = [c for c in cs if c.determines_object]
    presentable = sum(1 for c in objectual if c.presentable)
    restricted = sum(1 for c in objectual if c.procedures and not c.presentable)
    experience = sum(1 for c in cs if c.stage is Stage.EXPERIENCE)
    shared = sum(1 for c in cs if c.stage is Stage.SHARED)
    flagged = sum(1 for c in cs if c.flags)
    reach = Counter(c.reach.name for c in cs)
    kinds = Counter(p.kind for c in cs for p in c.procedures)
    # Epistemicide is the substitution of one procedure for all others.
    mono = round(max(kinds.values()) / sum(kinds.values()), 3) if kinds else 0.0
    return Report(
        claims=total,
        presentable_share=_share(presentable, len(objectual)),
        restricted_share=_share(restricted, len(objectual)),
        experience_share=_share(experience, total),
        shared_share=_share(shared, total),
        reach_distribution={r.name: reach.get(r.name, 0) for r in Reach},
        procedure_monoculture=mono,
        flagged_share=_share(flagged, total),
        refuted_share=_share(sum(1 for c in objectual if c.refuted), len(objectual)),
        revised=sum(1 for c in cs if c.revised_by),
        invariance_distribution={n: sum(1 for c in objectual if len(c.invariance) == n) for n in range(4)},
    )


def procedure_kinds_in_use(claims: Iterable[Claim]) -> List[ProcedureKind]:
    return sorted({p.kind for c in claims for p in c.procedures}, key=lambda k: k.name)
