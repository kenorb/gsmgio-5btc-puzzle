# Decimal codes with no limit on zeroable letters — 16/09/2026

**No final password found.** The previous constraint of one or two
zeroable letters was removed. In this round, each occurrence of any of
the nine letters may be zero or its positive digit. All `9!` bijections
from a,...,i to 1,...,9 are admitted. This contains any choice of
zeroable-letter subset, without enumerating the subsets.

## Domain and exact classification

The thirteen tables are the ten from
[per-character primes](../prime_codepoints_2026-09-16/REPORT.md)
and three of direct ASCII codes: letters/space, ASCII 32–126, or that
repertoire plus TAB/LF/CR. Each table is tested with minimal decimal or
padded to three digits, complete DBBI/FAED and both senses. There is no
symbol removal, transposition or additional prime offsets.

**104 models × 362,880 maps = 37,739,520 decisions.** There are 95
incompatible models and nine compatible ones. All decisions were
reproduced by an implementation with an independent sieve, reversed
codes/sources, states as sets and another permutation enumeration. The
producer had 1,716 controls; the nine first paths and all 3,600
printable counts were independently re-encrypted/recounted.

| Compatible table and format | Field/sense | Compatible maps |
|---|---|---:|
| A=p1,...,Z=p26; space=0; minimal | DBBI original/reversed and FAED original/reversed | 362,880 in each of the four cases |
| A=p1,...,Z=p26; space=000; padded | FAED original/reversed | 362,880 in each case |
| ASCII 32–126; minimal | DBBI original | 3,600 |
| ASCII/TAB/LF/CR; minimal | DBBI original | 42,960 |
| ASCII/TAB/LF/CR; minimal | DBBI reversed | 31,800 |

The six space=0/000 cases accept the degenerate output made entirely of
spaces. This explains the universal compatibility, without providing a
message. The other prime tables are incompatible.

**FAED admits no concatenation of ASCII codes in the tested models,
even allowing zero at any occurrence of any letter.** The fixed map
a=1,...,i=9 likewise does not accept the ASCII models of DBBI; this is
recorded in the `knownMapCompatible` field of the results.

## How many letters must be able to be zero in the primes exception?

For the table A=2,...,Z=101 and space=0, minimal decimal, the minimum is
**five zeroable letters in FAED**, in both senses, allowing any positive
bijection. The previous proof excluded up to two. All combinations of
three and four were now examined:

- three: 30,481,920 configurations per sense;
- four: 45,722,880 configurations per sense.

The **152,409,600 additional negatives** were redone with reversed codes
and another map enumeration. For five, a re-encrypted witness proves
existence in each sense; the map a=1,...,i=9 with `adfhi` zeroable
already suffices. This does not exhaust the paths nor the maps with five
letters. The witnesses are not recognizable phrases.

With that fixed map, all 126 sets of five letters, in both senses, fail
the declared word filter, respecting the actually decoded spaces. There
were 252 decisions, checked by two methods. Other positive maps or
larger sets did not go through that filter.

In the padded-to-three-digits format, **all nine letters must be
zeroable**. The only prime code with a non-zero first digit is 101.
A non-zeroable letter that starts a block would then have to be the
letter of 1 and reappear in the third position. Each of the nine letters
starts some block with another letter in the third position, in both
senses. Eighteen blocks prove the contradiction. Another implementation
recomputed the primes and all pairs; zeroing everything proves
sufficiency, producing only spaces.

## Printable paths of DBBI

The 3,600 maps admit an exact total of
**23,750,997,348,188,160 paths**. That total is not a count of distinct
texts and does not represent password attempts. The paths were counted
by DP; they were not fully enumerated. The 3,600 old printable outputs
remain contained in the new domain, and there are new outputs.

The complete text was examined as the representation of a 32-byte key:
32 direct printable ASCII bytes, standard or URL Base64, with/without
padding, including the constraints of the unused bits of the last
character. The **18,000 format decisions are negative**, also in an
independent Python DP. 64-character hexadecimal and 51/52-character WIF
would require at least 128/102/104 ASCII decimal digits; DBBI has 91.
This does not rule out a password that needs to be passed through
SHA256.

A length proof also excludes the direct 32-byte output for **any ASCII
byte 0–127**, including all controls: each three-digit code starts with
1, which can only come from a letter of the map. The largest frequency
of a letter in DBBI is 25. Thus, 32 codes would occupy at most
`2×32+25 = 89` digits, less than the observed 91. Optional zeros do not
create new 1 digits. The proof was checked in Python and Node; it does
not cover bytes 128–255 nor hashes of larger texts.

To select passwords, a word filter was applied: each maximal A–Z/a–z run
must belong to the Norvig vocabulary, with up to 32 letters and
one-letter words limited to A/I. Actually decoded digits, spaces and
punctuation separate the runs; at least one word is required. The DP
chooses the largest number of letters in words, then fewer
non-letters, then higher unigram probability. Another whole-word
algorithm checks the count and the optimum.

The broad vocabulary accepts 106 maps, but includes acronyms and
incoherent sequences. A heuristic restriction to 26,264 entries with
corpus frequency >=1,000,000 accepts only two maps, also with no
recognizable phrase. The filters are not a complete definition of
English and do not exclude names, rare terms or other languages.

## Authentication of the selected sample

The best texts of the two filters give **107 distinct candidates**.
Five case/spacing forms were used, resulting in 387 materials and 774
direct/SHA256-hex passwords. Against the three blobs, EVP-SHA256 and
EVP-MD5: **4,644 AES decisions**, twelve accepted paddings and no
authenticated result. The largest textual fraction was 43.04%.

**19,562 distinct scalars** did not match the prize public key nor its
negative. They include SHA256 of the passwords, 32-byte windows of the
materials and SHA256/windows of the padded bodies, in both byte senses.
PyCryptodome and coincurve reproduced all tests, with the known phase
3.2 control and curve controls. The remaining paths and the degenerate
witnesses were not tested as passwords.

## Evidence

- [Specification](spec.json), [classification](results.json), [summary](summary.json),
  [full verification](verification.json).
- [Printable counts/paths](printable_candidates.json),
  [key formats](keyformats.json), [Python check](keyformat_verification.json).
- [Bound for 32 ASCII bytes](ascii32_length_certificate.json),
  [independent check](ascii32_length_verification.json).
- [Minimum threshold of five letters](prime_zero_threshold.json),
  [filter on the fixed map](prime_known_five_words_summary.json).
- [Proof of the padded format](padded_prime_alias_certificate.json),
  [independent verification](padded_prime_alias_verification.json).
- [Broad filter](word_filter_summary.json), [common filter](common_word_filter_summary.json),
  [selected sample](selected_candidates.json).
- [Cryptographic tests](candidate_auth.json), [independent check](candidate_auth_verification.json).

Main programs: `unbounded_zero_codepoints.cjs`,
`verify_unbounded_zero_codepoints.cjs`, `unbounded_zero_keyformats.cjs`,
`unbounded_zero_words.cjs`, `prime_zero_threshold.cjs` and
`unbounded_zero_oracles.cjs`, all in `solver/`. The filter constraints
and the sampling scopes are stated in the artifacts; compatible results
are not considered recovered passwords.

SHA256 of the decisions:
`eb787a11752b920dbbb4b361b59fca99ec213604e590671a6d23276807a74aec`.
SHA256 of the authentication:
`2b362e9764d481a5d496ea2c3ef45eace3d804478cdd6798319295d88ba47d47`.
