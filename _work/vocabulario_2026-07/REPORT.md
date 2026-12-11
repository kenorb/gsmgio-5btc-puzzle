# The creator's personal-informal register as a password class

**Status: negative.** 19,913 new candidates, 358,434 AES decryptions, 19,913 brainwallets:
no candidate, no key. An extension of family 6 (`ENDGAME.md` §4-C), not a repetition of it.

## Why this campaign

The creator marked **a single statement** as hint (2026-07-12, ids 66573/66574):

> "My close friends have the best chance of solving it (a few tried). But they don't have the skills
> some of you do."
> "NOTE: that is a hint."

The structure is paradoxical on purpose: the friends win **despite having less technical skill** than
the group. Therefore, what they have is neither privileged access nor computing power — it is his
**vocabulary**. This does not announce a new mechanism; it announces a **password class**: a word or expression from the
personal-informal register, of the same kind as `causality` and `thematrixhasyou`.

Family 6 of 17/09 already attacked this class with 104 items and ≈1.7 M candidates (0). But its inventory
captured only part of the register of the nights of 12/07 and 16/07 — it caught `Iykyk`, `geestveruimend`, `Ibiza`,
`close friends`, `hidden laptop`, the koan *"Give yourself yourself…"*, and left out the rest.

## Source and ethical limit

Only his public statements in the group, curated verbatim in `_work/creator_msgs_2026-07_09.txt` (main
checkout, 84 lines, checked against the export). No identity data, address, family or
third parties — `AGENTS.md`, rule 6. The hint is about the **type** of answer; chasing people or objects
is not allowed nor would it have operational value.

## The 41 new items

Grouped as he used them, with **his typos preserved** — a typo is a register signature, and the
puzzle has already used its own spelling before (`geestveruimend`):

| Group | Items |
|---|---|
| the puzzle as told by him | `the rickroll effect`, `matrix cypher`, `life enjoying project`, `monstrosity`, `spur of the moment`, `frenzy`, `ego-centric`, `I rushed (t)it` |
| meta and AI | `meta`, `Meta hunting`, `ELI5`, `ELI4.5`, `many NOTES`, `NOTES`, `Latetly` (typo, #66962) |
| quantum and bitcoin | `bip360`, `BIP 360`, `stable qubits`, `piggy bank`, `nation state` |
| the primes pun | `in your prime`, `You have to be in your prime for that` |
| koans and farewell | `Going dark again`, `Some already found it`, `quite a secret in my head`, `share with the planet`, `a tiny fraction`, `still saw double`, `I might me drunk` (typo, #66549) |
| the bar register | `It kills braincells`, `braincells`, `Beer, red wine and champagne`, `ketamine`, `ayahuasca`, `mao-inhibitors` |

`in your prime` entered because the open lead of §6 is about primes and he made the pun on 16/07 — it is
a thematic coincidence, not evidence.

## Disjunction with family 6, by construction

Two guarantees, not one:

1. **0 item collisions** — the script reads family 6's `INV` and fails if any new item is already
   there (normalized comparison, without spaces and in lowercase);
2. **every candidate contains at least one new item** — family 6 only combined items from its own
   inventory, so no candidate from here was tested before.

## Grammar and coverage

The same as the solved phases and family 6: verbatim concatenation without separator, in the case forms
the puzzle uses (verbatim, lowercase without space, lowercase with space, without space, UPPERCASE).

| Sub-family | Candidates |
|---|---|
| `F3_tripla_prio` (triples among the new priority items) | 12,144 |
| `F2x_novo_antigo` + `F2x_antigo_novo` (new × family-6 priority) | 3,520 |
| `F2_par_low` + `F2_par_verbatim` (new × new) | 3,110 |
| `F4_roadmap` (item glued to a roadmap token) | 1,008 |
| `F1_single` (item alone, all forms) | 131 |
| **Total** | **19,913** |

Each candidate becomes password `raw`, `sha256hex` and `SHA256HEX` → 59,739 unique passwords → **358,434
decryptions** (3 blobs × 2 KDFs), plus **19,913 brainwallets** (sha256 of the candidate as privkey,
compressed and uncompressed pubkey, against the two targets).

## Result

| | |
|---|---|
| `hard` candidates (semantic opening) | **0** |
| privkey hits | **0** |
| Paddings observed | 1,449 |
| Paddings expected (1/255) | 1,405.62 |
| **z** | **+1.16** |

The z of +1.16 is pure noise — within the ±2 range that §3.9 calibrates as chance behavior.

**Controls.** The positive control opens phase 2 with `sha256hex("causality")` under EVP-SHA256 through the same
code path. **Matched null:** 3,000 candidates with their characters shuffled (preserves
length and multiset) through the same pipeline — 9,000 passwords, 54,000 AES, z +0.57, 0 candidates.

## What this closes and what it does not close

It closes: this inventory, at these arities (1–3), under this grammar. It does not close the class — a
person's register is not enumerable, and any list is a cut. The hint remains the best indication
available about the **type** of answer, and it still does not indicate a mechanism.

It is worth recording what the negative costs: 358 k AES in a few minutes. Widening the arity to 4+ on this
list would explode without a priority gain — phase 3 concatenated 7 parts, but each one was the unique
answer of a riddle, not an item from a fan.
