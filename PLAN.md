# GSMG.IO 5 BTC — the plan

The strategic view: where the puzzle stands, what the evidence says about the
remaining surface, the ranked approaches, the method discipline and the
decision points. The itemized open list is [`TODO.md`](TODO.md); the state's
source of truth is [`ENDGAME.md`](ENDGAME.md); the reproductions are in
[`VERIFICATION.md`](VERIFICATION.md).

## 1. Where it stands

**Everything decryptable is decrypted.** The full stage chain replays end to
end (phases 0–3.2, the SalPhaseIon tokens, the VIC step) and all three
endgame AES blobs OPEN under the reproduced MD5 chain. What the openings
produced is high-entropy key material that **reaches no puzzle-owned
address** — the gap is not throughput but *interpretation*: the operation
connecting the opened plaintexts to the prize. The creator's own words frame
it: the prize is the secret, not the BTC; the intended path is classical and
creator-verified; and (2026-11-10) **the final key can be derived from
published material** — which argues against a private personal secret being
required.

## 2. The strategic read

Three facts shape the plan:

1. **The classical-compute track is exhausted as a search problem.** ~400 M
   candidates across 17 families, the replay batches, the EC aggregation, the
   cipher matrices — all negative with witnesses (`ENDGAME.md` §4, the
   catalog's tested.md negatives ledger). More of the same buys nothing; only a new
   *rule* or a new *artifact* changes the space.
2. **The remaining surface is creator-rule-gated.** The 2020-window rules
   ("Yellow has a number and so does Blue", "primes", "some characters need
   to be 'zeroed out'") are the creator's own pointers at the non-textual
   objects; the interpretation layer is personal-knowledge-gated ("My close
   friends have the best chance… NOTE: that is a hint"). The productive
   reading: apply those rules as **non-textual operations** on the objects
   the record already holds — not as more password candidates.
3. **The community is the live sensor.** The 2026 threads carry the only
   moving parts: the LOGIN/PEX partial recipe (one verified interior step),
   the typo-channel question, J's promised recipe, the undisclosed claims.
   They are cheap to track and occasionally decisive.

## 3. The ranked approaches (by expected value per unit cost)

**A. The creator-rule readings (the main classical surface).**
Take the three 2020-window rules and the creator's "same software in every
phase" statement as *operators*, and test them on the objects the record
holds (the 14×14 matrix, the 256-symbol object, the dbbi/faed pair, the
opened plaintexts) with the frozen-scope discipline. This is where a new
rule would land; it is also where the record's own audits have declared
coverage — check the ledger first, and prefer an untried *reading* over a
re-run. *Evidence:* `ENDGAME.md` §3/§6, the audits' reopen conditions.

**B. The community-thread follow-ups (cheap, bounded).**
- J's recipe: testable the moment the exact bytes/password/KDF/output land.
- LOGIN/PEX: the three named gaps (the image-coordinate list, the
  NEVERFAIL/shift rule, the FAED→87-bit mapping) — a bounded reconstruction.
- The typo channel: a narrowly defined comparison of the authored spelling
  differences against the native 1,539-letter stream.
*Evidence:* the 11-17 review; `TODO.md`'s follow-ups.

**C. The one reproduced structural lead: `yellowblueprimes` in `dbbi`.**
The L83/L84 segmentations (23 primes, 16 `b` + 7 `be`) are reproduced and
match the Architect's numbers; the consumer is unknown. A rule turning the
segmentation into an operation is the highest-value single target.
*Evidence:* `ENDGAME.md` §6.

**D. The ready-but-unexecuted brute (the last classical enumeration).**
The GPU AES 16!-bijection kernel is built and validated; 132 h per variant.
Launch only with a deadline and a decision rule (what a hit would mean, what
a miss closes) — never as an unattended loop. *Evidence:* `ENDGAME.md` §5.

**E. The watch (low cost, potentially decisive).**
The creator returns to the Telegram group and drops hints when active (last
posts 2026-11-10/13); the escrow is unmoved (last check 2026-11-04:
125,649,674 sat). A creator statement can re-rank everything above.
*Evidence:* the Telegram summary; `ENDGAME.md` §1.

**F. Hygiene (keeps the record trustworthy).**
The standalone sweep script + hook (the rule's unimplemented mandatory
check); the phase-index maintenance; the `_work/` extract policy. Cheap,
and it protects every result above. *Evidence:* `TODO.md`'s tooling section.

## 4. The method discipline (non-negotiable)

- **Freeze the scope before inspecting** — inputs, operation, scoring, null
  model, and the reopen condition, in the doc or a `docs/Brainstorms/`
  worksheet.
- **The certified oracle is the arbiter** (`tools/oracle.py --selftest`
  first); a padding-only "opening" is not evidence (the ~1/256 rule), and a
  length/count rhyme is not a selector.
- **Every negative carries a witness** (the exact material's hash + the
  script + the result JSON); a claim without one is not a record.
- **Promotion path:** a candidate that verifies against the escrow or the
  oracle graduates into the audited record (`docs/` + `VERIFICATION.md`);
  everything else stays in the intake (`unverified/`) with its verdict.
- **One campaign, one coordinator, one branch** — the swarm contract in
  `AGENTS.md`; the paired-work protocol in `CLAUDE.md`.

## 5. The decision points (what would change this plan)

1. **A creator statement** naming a stage main-line, selecting a rule, or
   answering the typo/FEFEFE/"42" questions → re-rank §3 immediately.
2. **A verified opening** (a derived key matching a puzzle-owned address, or
   a blob opening with readable plaintext reducing to one) → the record's
   promotion path; the plan collapses to verification.
3. **The escrow moving** → the puzzle is solved; the plan becomes the
   post-mortem.
4. **A new artifact** (the missing `cosmic_A.bin`, a fresh export, an
   undisclosed recipe landing) → a bounded audit against its declared
   coverage.

## 6. What not to do

- Do not re-run a closed family without its reopen condition (the ledger is
  the gate).
- Do not treat a padding match, a length rhyme, or a vanity-prefix score as
  progress.
- Do not launch unbounded sweeps or unattended loops; every run gets a
  deadline, a log and a stop command.
- Do not promote a claim on a screenshot or a transcript alone — the bytes
  or the oracle, or it stays in the intake.
