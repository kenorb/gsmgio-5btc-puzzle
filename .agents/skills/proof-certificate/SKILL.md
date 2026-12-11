---
name: proof-certificate
description: "Turns a research claim into an independent, reproducible certificate and, when applicable, into a verifiable formal proof, distinguishing theorem, computation and inference. Use before declaring a solution, theorem or closed coverage; do not use for exploratory results without a precise statement."
---

# Proof certificate

Use when the investigation reaches a claim that needs to survive independent review:
a solution, a counterexample, a complete search or a mathematical equivalence.

## Class of the claim

Write a precise sentence, with definitions, hypotheses, domain, conclusion and exclusions, and classify it:

- **theorem:** it follows from declared definitions, hypotheses and logical rules;
- **exhaustive computation:** it follows from a finite domain, an identified implementation and verifiable coverage;
- **empirical inference:** it summarizes evidence and limits, without proving universality;
- **puzzle solution:** it requires the hard oracle of rule 1 of `AGENTS.md` (a key that generates one of the
  targets, or an AES opening that leads forward and is read identically by two implementations).

Say which part is theorem, which is a computational result and which is inference. Do not change the class through
persuasive language: statistics, valid padding or a language score do not get promoted to certificate.
A candidate from the semantic oracle (high ASCII, plausible WIF/hex, nested blob, EBCDIC signature)
remains a candidate until this certificate.

## Verifier and certificate

- key or plaintext: an independent oracle that reconstructs the address or validates the content without
  depending on the generator, preserving the evidence that allows redoing the verification without exposing
  unnecessary secrets;
- enumeration: immutable hashed inputs, partitioning, checkpoints, reconciliation of
  counts and reproduction of hits; the covered ranges must form exactly the announced domain,
  with no gaps and no overlaps;
- general mathematical statement: a readable proof and, when the definitions are mature, the
  tool is available and the claim justifies the cost, formalization in Lean or another assistant.
  The formalization validates the derivation within the model, not that the model represents the real object:
  it is still necessary to justify that the formal model represents the real question, and to record that boundary.

Use independent implementations where a shared failure would be plausible. The verifier must not
silently reuse the conclusion it is supposed to test.

The certificate includes: (1) statement, definitions and hypotheses; (2) inputs and hashes or immutable
sources; (3) program, environment, commit and verification command; (4) proof, execution trace or
partition of the domain; (5) positive controls, nulls (or justified N/A) and the raw results
needed; (6) explicit limits of what was not demonstrated.

## Deliverable and decision

Publish reproduction instructions, versions, hashes, controls and the verifier's result; keep
sensitive data local. Declare the nearest boundary: which parameters, representations or
instances stayed outside the proof. Declare the claim proven only when the independent
certificate reproduces it and it meets the oracle defined by the campaign; if it fails, reduce it to the
evidence that survived and record the correction.
