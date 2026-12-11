# Overlap audit: logical list followed by a clause

**Finite gap sustained across the examined generators and corpora.** This audit
ran no AES, ECC or network. It only read code and compared sets of bytes.
The original checkout examined was at `0ce41855e00ec92a9d63bd91b4dd86cba3a121fb`.

Of the 336 isolated records of `reinsert_primes_v2/materials.jsonl`, there are
270 distinct numeric bases. Appending one of two fixed clauses produces
540 materials and 1,080 distinct passwords, literal or lowercase SHA256 hexadecimal.
None coincides with the conservative set of 172,143 compared values from the
14 preserved artifacts, spread across **13 campaign directories**.
This is not 14 distinct campaigns nor 172,143 proven AES attempts.

The hashes, per-artifact counts and exact method are in
[comparison.json](comparison.json). The previous set also includes the SHA256
hexadecimal of each byte field, even when it was already a derived password;
that widening is conservative for an empty intersection. The 42 candidates of
`unbounded_zero_integer` were composed in memory following the historical generator,
without triggering its oracle.

## Sources and limits of the clauses

- `reinsertingtheprimebasicsafterwhichyouwillberequiredto`: authenticated letters
  of the puzzle paraphrase in phase 3.2, `README.md:554`. Starting at REINSERTING and
  stopping before SELECT is a recorded interpretation; the editorial
  line breaks do not enter the extraction. Do not replace BASICS with PROGRAM, a word
  from the original statement used as a reference.
- `sheisgoingtodieandthereisnothingyoucandotostopit`: script of 27/10/2001,
  printed page 122A/sheet 130 of the PDF; Neo's movement to the door comes on page
  123/sheet 131. Local source: `recipe_audit_2026-09-11/FRONTEIRA_TEXTUAL.md:19`.
  It is a script predating the film, not an authenticated transcript of the final
  cut. The choice of that sentence is also interpretive.

## Why it was not in the near coverage

`operador_ensinado_2026-09-17/REPORT.md:90` explicitly excludes the DBBI/FAED
residue from the RAB family. Its statement generators compose texts with fixed
labels, not with the new lists: `familia2_lastwords.py:208` and
`critico_familia2.py:206`. The broad attempt total of the round does not imply the
cartesian product between independent families.

`prime_host_delta.cjs:149` already reinserts p and, at `:170`, composes the two clauses,
but places the primes in the colored cells of the 14x14 image, with a zero background.
The logical grids of `:130` do not re-place p. Meanwhile,
`matrixsumlist_struct__msl_struct.py:125` uses zero or bit markers and its
sums at `:191` are not combined with those clauses.

Thus, the narrow complement is **numeric base + one clause**, in the two password
forms already fixed. There are 6,480 predicted AES decisions for three blobs and two KDFs;
this audit did not run them. There is no demonstrated need to add
prefixes, other cuts or new normalizations.

This evidence does not prove absence across the entire historical search: there is no
complete preserved union here of the passwords of `operador_ensinado`, whose verification was
done through the flow of the generators. The hashes of the 14 compared corpora remained
identical before and after the reading.
