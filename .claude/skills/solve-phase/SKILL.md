---
name: solve-phase
description: Recurring pattern of the GSMG puzzle — concatenates the keywords of a phase, applies SHA256 and uses the hash as the password to decrypt an AES-256-CBC base64 blob (the ones starting with U2FsdGVk...). Use when solving/reproducing any phase that ends in an openssl blob.
disable-model-invocation: true
---

# solve-phase

Automates the thread running through almost every phase of the puzzle (see [AGENTS.md](../../../AGENTS.md),
"Como o puzzle se resolve"):

1. Keywords of the hints → concatenated **in the right order**, respecting
   case and spaces (the README notes this as `/(aBa, connected enf)`).
2. `SHA256(concatenation)` → that is the **password**.
3. The blob of the next step is **AES-256-CBC base64** → decrypt it with that password.

## Usage

Save the blob to a file (you can copy it straight from the README, even with spaces between
the characters — the script removes them) and run:

```bash
bash .claude/skills/solve-phase/solve.sh "<concatenated parts>" blob.txt
```

Example (phase 3):

```bash
bash .claude/skills/solve-phase/solve.sh \
  "causalitySafenetLunaHSM111100x736B...B5KR/1r5B/2R5/... b - - 0 1" phase3.txt
```

The script prints the SHA256 it used (to stderr) and the decrypted text (to stdout).

## Calibration

- **KDF**: the authenticated blobs open only with EVP-**SHA256** (the OpenSSL ≥ 1.1 default),
  and the script passes `-md sha256` explicitly. Verified end-to-end on phase 3.2.
  `KDF=md5` exists only as a declared control (AGENTS.md, rule 2).
- **Low-readability output is not a wrong KDF**: the authentic plaintext of 3.2 has only 58.9% of
  ASCII (EBCDIC cp273 segment). Judge with the kit's `G.semantic`/`G.try_password_all`.
- Direct password, without SHA256: `RAW=1 bash .claude/skills/solve-phase/solve.sh "<password>" blob.txt`.
- Codex does not load this skill (it lives only in `.claude/skills/`), but it can run `solve.sh`
  directly with the same arguments.
