---
name: related-problem-ladder
description: "Builds and solves a related, smaller or controllable problem to test the mechanism of a hypothesis before the main campaign, without transferring conclusions beyond what was demonstrated. Use in open research; do not use to replace the verification of the real target."
---

# Ladder of related problems

Use when the main problem is expensive or ambiguous and the hypothesis involves a mechanism that is hard to
observe directly (cipher, combinatorial construction, recurrence, selection rule), but a smaller version
preserves a decisive property: encoding, symmetry, bound, invariant, oracle or failure
mode. The bridge problem teaches about the mechanism; it does not turn analogy into solution nor declare the target.

## Definition of the bridge

Write before executing:

1. main problem and open question;
2. related problem, strictly simpler, with complete inputs and outputs (a known
   positive case or a controlled synthetic instance);
3. preserved property/mechanism, its relevance and what was deliberately removed;
4. differences that block automatic transfer;
5. the prediction that distinguishes the hypothesis from alternatives and the experiment, proof or counterexample
   that decides the bridge, with the criterion that allows carrying the conclusion to the real problem.

Use a short ladder — known control, related problem, target problem — with an independent
success criterion per rung. Avoid decorative rungs: if the reduced version cannot eliminate
a hypothesis, calibrate a parameter or reveal a useful invariant, it does not justify work.

## Execution

Solve or characterize the simple rung first, with positive controls and matched nulls when
there is statistics; document coverage, parameters and seeds. Look for the regularity and the construction
that breaks it. Compare the prediction with the result before enlarging the search space. Record
explicitly which conclusions cannot be transferred: simplifications can introduce
false symmetries.

In GSMG, keep the hard oracle of the prize separate from the oracle of the bridge problem: a test on
`dbbi`, an earlier phase or a synthetic construction can validate the operation, but it is not an
AES opening nor a privkey of the prize.

## Conclusion and output

Classify the result as **transferable** (mechanism demonstrated identical), **orienting**
(prioritizes the hypothesis without deciding the target) or **non-transferable** (a difference blocks the
inference). Never present an orienting result as proof of the main problem.

Deliver a short recommendation — promote the hypothesis to a finite campaign, change it based on
evidence or close it — with the executable definition of the problems, the table of preservations
and differences, inputs, transformations, counts, controls, coverage, result, classification
and the exact reason for the decision. Refer final claims to proof-certificate.
