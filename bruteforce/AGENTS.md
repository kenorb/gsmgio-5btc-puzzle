# bruteforce/ — the fork's password-testing kit (historical)

**The name stays.** It describes what this is: the brute-force kit that
arrived with the `rutherles`/`sebasa` fork merge (`FORKS.md`: "password-
testing kit (`web_brute.py`, wordlist, phase secrets)"). It is a
**historical artifact** — the project's real sweep/brute tooling lives in
`solver/` and `tools/gsmg/`; nothing here should be run or extended.

## The live-site warning

**`web_brute.py` POSTs candidate passwords to the real
`https://gsmg.io/theseedisplanted` form.** Do not run it: the site is
third-party-hosted (the creator's 2026-11 statement), live-site
interactions are not puzzle evidence, and the form is the phase-1 gate a
correct password already passed in 2019. The batch file's workflow
(Spanish comments: candidates into `claves.txt`, hits into `resultados\`,
OpenSSL on the PATH) targets local blobs only — but see the 1/256 rule
below before trusting any "hit".

## The inventory

| File | What it is |
|---|---|
| `web_brute.py` | the live-form password tester (reads candidates from `claves.txt`; Spanish-era tool) — **do not run against the live site** |
| `decrypt_aes.bat` | the Windows AES-256-CBC brute batch (OpenSSL on the PATH; Spanish comments) |
| `wordlist.txt` | a 98-line candidate list (the tokens and early guesses) |
| `secret1.txt` | the **phase-3.2.2 blob** (`U2FsdGVkX1+0Wl49…` — matches the record's verbatim) |
| `secret2.txt` | the **small SalPhaseIon blob** (`U2FsdGVkX186tYU0…`) |
| `secret3.txt` | the **Cosmic Duality blob** (`U2FsdGVkX18tP2/g…` — the "Dualite" blob) |
| `phase3.txt` | the **phase-3 AES blob — byte-identical** to `assets/phase2-assets/phase3_aes.txt` (verified 2026-12-12) |
| `phase2.txt` | a **variant transcription** of the phase-2 blob — differs beyond line endings from `assets/phase2-assets/phase2_aes.txt` (909 vs 910 bytes); not canonical |
| `phase3.2.txt` | a **variant transcription** of the phase-3.2 blob — differs beyond line endings from `assets/phase3-assets/phase3.2-aes.txt` (3,314 vs 3,316 bytes); not canonical |

## The kit is incomplete

The tools reference inputs that are **not in the directory**: `web_brute.py`
reads `claves.txt` (absent) and `decrypt_aes.bat` expects `claves.txt` +
`secret.txt` + a `resultados\` output folder (none present). The kit as
shipped cannot run as-is — which, given the live-site warning above, is
just as well.

## Rules

- **The canonical blobs live in `assets/`** — the copies here are the fork's
  working set; where they differ beyond line endings (`phase2.txt`,
  `phase3.2.txt`), treat the asset copies as canonical and these as
  transcription variants worth keeping only as fork history.
- **A "hit" from this kit proves nothing**: an OpenSSL `Salted__` blob
  decrypts without a padding error for ~1/256 of random passwords, and the
  kit's success criterion predates that understanding. Any candidate worth
  attention goes through the certified oracle
  (`tools/oracle.py --selftest` first) and the prize-address check.
- **Do not modernize or extend the kit** — new sweeps belong in
  `tools/gsmg/` with the frozen-scope discipline; this directory is the
  fork's historical record.
