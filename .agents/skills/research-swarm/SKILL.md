---
name: research-swarm
description: "Organizes an open investigation into independent, finite fronts, with thesis, antithesis, exchange of reproducible evidence and auditable synthesis. Use when a question requires more than one falsifiable hypothesis; do not use for a single edit or test."
---

# Swarm research

Applies the "Swarm investigation mode" of `AGENTS.md`: read first the table of refuted families
of `ENDGAME.md` and the coverage already recorded. The goal is to increase coverage without turning
parallelism into volume of attempts without criteria; do not parallelize before defining question, oracle
and coverage.

## Campaign contract

Record in `_work/<campanha>_<data>/spec.json`, before opening fronts (without this contract, an output
is a clue, not a conclusion):

1. exact question and the oracle that decides a hit;
2. central hypothesis, what would refute it and the contrary construction to produce or refute;
3. domain, partition and limit of each front; overlap only when deliberate (independent
   verification) and declared;
4. sources, corpus, data, tools, parameters and limitations;
5. positive control, matched null (or justified N/A, in a deterministic proof) and stop condition;
6. owner of each file and the minimum evidence that justifies moving to synthesis.

## Fronts

A front can be analytical, experimental, coverage-recovery or audit.
Distribute complementary roles: sustain the regularity/invariant, look for the failure/construction
that violates it, verify controls and reproductions, and solve a related problem that preserves the
mechanism. Do not force artificial symmetry: the opposing front must attack the same claim through a
genuinely different mechanism. Each front writes only in its own files
(`solver/<campanha>/<frente>/`, `_work/<campanha>_<data>/<frente>/`). Stop a front when it
reaches the declared coverage, reproduces a negative or loses its premise; do not open unlimited
variants without a new signal.

## Exchange of findings

Each front publishes in `_work/<campanha>_<data>/<frente>/FINDINGS.md` only reproducible findings:
hypothesis, covered set, sources/hashes, command, artifacts, controls, result, limitation and
next test. Separate observed fact, inference and next question. Share verifiable
evidence, never interpretation alone; sensitive or bulky material stays out of Git.

## Synthesis and deliverable

Whoever coordinates (owner of the `spec.json` and of the `REPORT.md`) compares sets, parameters and oracles
before combining: it declares independent agreements, contradictions and their decisive reproduction,
joint coverage, the precise gap that remains and the inferences that do not pass the hard
oracle. Do not add up overlapping attempts nor turn triage into proof. Close with a reproducible
report: hypothesis, commands, data versions, controls, null, coverage, results,
limitations and decision. Refer a possible solution or strong claim to proof-certificate;
refer a promising but still broad mechanism to related-problem-ladder before enlarging the
main search.
