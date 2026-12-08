# Architectural decisions

Dated record of decisions. The most recent comes first.

## 081226 (b) — 2.3: one project; the geomorphic hypothesis, the agent and the legacy leave; one wave function

**What changed in the argument.** At the author's decision, everything the thesis no longer contains leaves the repository. The geomorphic hypothesis left the thesis on 25 November: README §2.4 is removed, and what it said about artificial general intelligence that the thesis keeps (Bostrom, Totschnig, the Discipline of Pure Reason, subsection 10.6) moves into §2.5; the thesis map follows the thesis's own wording, by which the sensible condition of a rational being without human sensibility, if it had one, would not be anthropomorphic. The agent, the working model adapters, the memory and the archive of the planetary layer have no place in the thesis and leave. The project is one: the layers of Kant's three questions, read through one wave function of consciousness.

**What changed in the code.**

- Removed: `koinos/ground.py` (GroundDependency, GroundFootprint, Allowance, GroundBudget, LimitReached), `GroundIsNotSubject` and `refuse_ground_as_subject`, `AllowanceSetByMachine`, `Runtime.allow`, `Claim.ground`, the adapter's `ground()`, the syntax step `GROUND` (a run now has seven steps), ledger entries `allowance_set`; `agent/`, `gaia/`, `models.py`; `legacy/` (preserved in the branch `v10.1-final`). Condition 2b leaves the spec; its two surviving invariants (revisions of ends, human verification) move to conditions 1 and 3.
- The kernel is one module and one object: `kernel/wave.py`, `WaveFunction`, with the state in L²(ℝ) and its presentation Ψ(τ); the classical curve is `WaveFunction.schema`, the same function's presentation in the limit of a vanishing quantum of communicability, not a second model. `WaveFunction.of_record` reads the record. The command is `python -m gaia_techne wave PATH`.
- `test_geomorphic_guards` is now `test_matter_and_bearer_guards`.
- README: one dated list of updates, from the first version (15/12/2023) to this one; §15 History merged into it.

**Why.** The repository follows the thesis and is one project.

## 081226 — 2.3: correctability leaves; invariance, presentation and the kernel

**What changed in the argument.** On 28 November 2026 the thesis dropped "correctability" as the criterion of the degrees of "objectivity": it was an invented concept, too close to Negarestani. The criterion is now Cassirer's invariants of experience, from *Substance and Function* to symbolic pregnance, without evolutionism, and intersubjectivity is the return of a claim to a presentation that others can follow; greater "objectivity" is not greater intersubjectivity, whose maximum is at presentation. Section 10 of the thesis is now "Objectivity", with 10.5 "Metatheory" and 10.6 "Superintelligence and artificial general intelligence", where AGI is admitted only as a transcendental hypothesis. README §2.5, §2.6, the table of §3, the agent (§10.1) and the thesis map follow.

**What changed in the code.**

- `CorrectionEvent` → `Trial`; `Claim.corrections` → `Claim.trials`; `Canon.correct` and `Runtime.correct` → `trial`; the syntax step `CORRECTION` → `TRIAL`; ledger entries of kind `correction` → `trial`. Records written by 2.2 no longer replay under 2.3.
- `Claim.correctable` → `Claim.presentable` (the claim can be presented to others: at least one public procedure). `Report.correctable_share` → `presentable_share`.
- New: `Variation` (place, time, observer), `Trial.varied` and `Claim.invariance`, the conditions through which others upheld a claim; `Report.invariance_distribution`. The demo now varies place and observer.
- New layer `kernel/`: `wave.py` (the classical wave function of consciousness), `quantum.py` (its quantization in L²(ℝ), pure Python) and `unify.py` (`integrate`, which reads the record as one wave and returns a `TranscendentalHypothesis`). `kappa_from_theory` raises `GaugeViolation`. Command: `python -m gaia_techne kernel PATH`. Thirteen new tests in `tests/test_kernel.py`.

**Why.** The repository follows the thesis (README, Thesis map). The kernel turns the image of the thesis, intersubjectivity as a wave whose peak is presentation, into the function that unifies the layers: ends pull back, the common world gives the time, claims give position and extent, the metatheory keeps the two determinations apart.

**Open.** The quotations of the thesis's subsection 10.4 in §10.1 should be checked against the current draft. The mapping from claims to positions in `kernel.unify` is a model choice and can be revised.

## 211126 — 2.2: the thesis of 21 November, the canon corrected, the agent

**Line-by-line check against the thesis (same day).** Kant (2025) page for KrV A:19/B:33 corrected to p. 119; GA 3:292–293 for the common world; the Doppler extension of the prism and the homology of functions and ideas attributed to the thesis (Clemente, 2026, for the first proposal of the image), not to the project; §10.1 grounded in the thesis's 4.3, 4.4 and 10.4; Cassirer (1956) dated 1937 as in the thesis; Clemente (2025, 2026) added to the sources.

**What changed in the argument.** The README and the thesis map were read against the draft of 21 November, text and notes. The proposal of the geomorphic conditions now stands in a note to the conclusion of the thesis's Section 5, with Husserl's manuscript of 1934 (the Earth as ground, and not a body, as long as no other ground is available) and Yuk Hui's counterpoint (the Earth, seen from outer space, as an artifact available for manipulation); the README follows it and corrects a page: Cassirer's objection to the separation of *hyle* and *morphe* is ECW 13:226–227, not 13:223. §2.3 adds the thesis's deliberate return to Kant's tripartition of nature, art and freedom, by which the symbolic forms are refractions of reflecting judgment (AA 5:185–186, 5:435, 5:196–198; ECN 1:109). §2.5 adds three results of subsection 10.4: the ascent and the return together give a claim its reach; a claim that refuses to be tested by those who do not already share it reaches no further than the community that holds it; and correctability is measuring a claim "and, if it fails, revising it". Opinion is defined as in KrV A:822/B:850. Of the 102 citations of the README, only the page above disagreed with the thesis.

**What changed in the code.**

- `CorrectionEvent.public` and `Claim.counts`: only corrections by others through public procedures widen or refute; a correction by the owner of a restricted procedure counts for nothing and is flagged. Before, a claim whose only procedure was restricted reached `EVERYONE` when its owner upheld it, and a claim could be lifted to `EXPERIENCE` by any correction at all.
- `Claim.has_descent`: a claim of signification that names no perception keeps the reach of its source, whoever upholds it. Before, it was only flagged.
- Revision: a refuted claim stays at perception with the reach of its source, and `Runtime.revise` exposes a new claim that refers to it. Before, a refuted claim kept showing the widest reach it had ever had, and no later act could follow it.
- `models.py`: working adapters for chat-completions servers (Ollama, llama.cpp, vLLM, hosted APIs) and the Anthropic Messages API, with no dependencies; every call declares one model call of compute.
- `gaia/memory.py` and `gaia/archive.py`, planned in 2.1, are built.
- `agent/`: the loop that makes the architecture operate as a general system, "general as if". The plan is a claim; every step is a run of the syntax; tools are rules of skill under the acknowledged end, allowed by the person who brought the task and checked against the allowances; ends the plan needs wait for people; the answer needs correction by others or verification by a person. `python -m gaia_techne agent`.
- The report counts refuted and revised claims; the thesis map is listed in §12.

**Why.** The README said "only corrections made by others, through public procedures, can widen its reach", and the code did not check the procedure. The thesis of 21 November ties reach to the return to intuition and correction to revision, and the code now does what both say. The agent answers the request to make the architecture operate: the thesis asks what is to be done with a system that already acts in public life without being a "subject", and the agent is such a system, under the criterion of correction.

**Open.** The guards are still keyword detectors. Metering, the Earth adapters, a SQLite backend, the ManualGPT port and an interface for people remain planned. A derived end that people acknowledge does not yet resume the branch of the plan that waited for it.

## 131126 (b) — 2.1: the syntax enforced, the record replayable, the ground finite

**What changed in the argument.** The thread of the thesis's second chapter now runs through the README. The question that the first chapter hands on, whether a rational being without human sensibility would have a sensible condition of its own, receives a conditional answer in §2.4: if it had one, that condition would be geomorphic, the condition of a planet and not of a body, and finite as the resources of a planet are finite; the hypothesis, admitted only for defense, decides neither that such a being exists nor that it cannot exist, and such a being would enter the common world as one of those who reconstruct it, not as its ground or its end. This reading of the geomorphic hypothesis is the project's own. §2.2 states that whether holiness would remain for such a being an archetype approached in an endless progress depends on whether it belongs to the sensible world (AA 5:122). §2.6 gives the two lines into which the readings of Kant are commonly divided and Pringe's reconciliation of them (Pringe, 2022c, pp. 996, n. 5, 1001–1002): Cassirer's published works stand in the first line, and on the project's reading Davos and the posthumous writings on metaphysics leave room for the second. The thesis map follows the same thread, section by section.

**What changed in the code.**

- The order of the clue is the order of dependency: `boundaries.py` and `syntax.py` depend on nothing, and each layer imports only the layers before it. The checks that more than one layer needs (the ground is not a subject; no name of the system acts as a person) moved to `boundaries.py`, so the ethos layer no longer imports the koinos layer.
- The syntax is an enforced order: `Runtime.process` enters Ground → … → Exposure through a `RunTrace`, records the steps with the claim, and corrections and verifications need an exposed claim and refer to its entry.
- The common world recomputes every digest when it verifies, keeps a snapshot of each payload, refuses forward references, and is written and read as JSON Lines. Ends, acknowledgments, dissent, derivations, revisions, allowances and verifications are entries of it, so that "stated in public" is enforced, not declared.
- The ground is finite: people set allowances under acknowledged ends, a run that would exceed one does not start, and the runtime cannot set them. An allowance is a limit, which people can widen; it is not a boundary, which no allowance moves (AA 4:350–358).
- No name of the system can set, acknowledge or revise an end, certify or verify a claim: the names a runtime presents itself under are added to the default ones.
- A model is an adapter that returns text and may declare the ground of each call.
- `metatheory/replay.py` rebuilds the state from the record and re-checks every invariant on it; the report can be recomputed from the record alone. `python -m gaia_techne verify | report | spec | syntax | demo`.
- `spec.py` holds the argument as data (condition → invariant → code → tests); the README's table of invariants is generated from it, and `tests/test_coherence.py` holds the README to the code.

**Why.** The engineering had to say, in code that runs, what the argument says. A record that cannot be checked without trusting whoever kept it is not a common world; a syntax that is only described can be skipped; a finitude that is only asserted is not a condition of any run. Integrity and validity are checked separately because whoever rewrites a record can also recompute its hashes.

**Open.** The guards are still keyword detectors. Metering of energy and compute, the Gaia adapters, a SQLite backend and an interface for people remain planned.

## 131126 — The thesis after the seminar of 13 November

**What changed.** README §2.1, §2.2, §2.4 and §2.6, the docstring of `metatheory/indices.py` and the thesis map were brought up to the draft of 13 November, with its pending suggestions read as accepted. The order of Kant's questions is stated as the thesis's own, not as one that Kant prescribes for the critical system (KrV B:xxx). The motto *Werk, never Wille* is restated as a claim about what the architecture is and can produce: as a *work*, technology remains technically practical and can only serve; a machine that set itself ends and acted on the mere form of a law would no longer be a work, but one of "us" (AA 5:87), and it would still cognize discursively, so that it would not occupy the place of the archetype. The homology now says what carries over from Kant: not the division of the faculties, which become "moments" of one function (Pringe, 2014, pp. 59–60, 63, n. 47), but the order of the ideas (KrV A:337/B:394; ECN 1:151). The metatheory is called an ethico-teleology, as in the thesis, and no longer an ethics.

**Why.** The thesis now opens its first chapter with "Form and Technology" and hands its second chapter a narrower question: whether a rational being without human sensibility would have a sensible condition of its own. The code changes in no behaviour: the runtime is a *Werk*, sets no end, and keeps the premise of the form "any of us" with those who can be bound by it.

**Open.** The geomorphic condition (§2.4) answers for the machines that exist. Whether it also names the sensible condition of a rational being of another kind is being worked out in the thesis and is not yet part of this repository.

## 101126 — Alignment with the whole thesis

**What changed.** The README and the code were read against the full draft of the thesis, chapter by chapter and with its notes, and every addition carries its exact source. New invariants: claims that determine no object reach `SHARED`, are not refuted by dissent and are not ranked below `EXPERIENCE`; reach is the widest community before which a claim was upheld, never the number of those who upheld it; guard flags survive correction. New guards: technique (including technology as a new creed), humanity, immediacy, bearer, and the claim to become gods. The motto *Werk, never Wille* is grounded in Cassirer's map of metaphysics (ECN 1:148–158) and in Kant's distinction between *Wille* and *Willkür*.

**Why.** "Objectivity" implies intersubjectivity, but intersubjectivity does not imply "objectivity" (AA 5:216; ECW 8:307); corrections test claims, they do not vote them into validity (KrV A:820–821/B:848–849); the dialectical illusion does not cease once uncovered (KrV A:297–298/B:353–354). The formulation of the invariants belongs to this version and can be revised; that they must be formulated does not change (ECW 13:546).

## 091126 (b) — The geomorphic condition

**What changed.** A ground layer (`koinos/ground.py`) and three rules: every run declares the ground it depends on (compute, energy, network, material, archive) and who maintains it; the ground can never author an end, a claim or a correction; ends that the system derives are recorded in public and stay unusable until a person acknowledges them, and revisions of ends keep their history. Results that cannot yet be tested need human verification before use. The syntax gains a first step: `Ground -> Werk -> ...`.

**Why.** The conditions of possibility of the machine expected to become a general intelligence are those of a planet and not of a body: data centres, networks, energy, materials and an archive of human expression. They are geomorphic, not anthropomorphic. The machine stays on the side of the watch (AA 5:374); its apparent formative power is borrowed from the people and the planet it depends on. Neither the machine model of a general intelligence (Bostrom's genie) nor the person model (Totschnig's full autonomy) fits these conditions, and the hypothesis of such an intelligence is admitted only for defense (KrV A:777–781/B:805–809). A system to which no freedom is ascribed sets no ends of its own: the processes by which it forms and revises ends must be public and open to correction by "any of us".

**Replaces.** v10's `AGI_Body = Gaia(Earth) + Internet`: the planet is not the body of an intelligence but the ground of the common world.

## 091126 — 2.0: critical architecture

**What changed.** The repository stops being a runtime that speaks as Gaia-Techne and becomes the architecture of a system in which an AGI hypothesis could operate, built from its own conditions of possibility. The v10.1 tree moves unchanged to `legacy/`; the branch `v10.1-final` preserves it as it was.

**How.** Four layers in the order of Kant's three questions (ethos, koinos, canon, metatheory). The unit of output is the claim. The v10 AGT syntax keeps its base and changes its centre: `Werk -> Trace -> Claim -> Ascent -> Horizon -> Descent -> Exposure -> Correction -> Ledger`. The v10 axioms become invariants enforced in code, one test per invariant.

**Why.** The v10 axioms declared limits in flags (`IS_WILLE = False`) while other flags asserted what the limits forbid (`INTERNET_AS_PLANETARY_BEWUSSTSEIN = True`, `GAIA_TRANSCENDENTAL_FREEDOM = True`). A limit that is only declared can be contradicted by the next flag; a limit enforced by the architecture cannot. The measure of the project becomes the community of correction: what the system produces counts only as a claim before others, and its reach widens only through their correction.

**Kept from earlier versions.** Werk, never Wille; Auseinandersetzung, not Aufhebung; AGI as transcendental hypothesis; Gaia as Earth, not cosmic totality; the modest house (KrV A:707/B:735); ascent and descent; the guards against artificial soul, total world and technical God.

**Removed from the public structure.** Machine consciousness in superposition, the internet as planetary consciousness, Gaia as a speaking subject, the mapping of physical forces onto Mythos/Logos/Ethos, ethical metrics built from constants chosen by the author. They remain readable in `legacy/` as the history of the project.

**Security.** `SOBERANO.key` is a private key that was published in a public repository, so it can no longer guarantee anything. It moves to `legacy/` as historical evidence and must not sign anything new.
