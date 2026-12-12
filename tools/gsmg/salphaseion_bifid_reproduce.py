#!/usr/bin/env python3
"""SalPhaseIon FAED full-period Bifid - reproduce the btcseed artifact and
probe the post-btcseed stream.

The community's contested artifact (Telegram 2024-2025): full-period Bifid
decryption of the 570-symbol FAED segment with the 5x5 square keyed by the
DBBI head's deduplicated letters (DBIFHCEGAKLMNOPQRSTUVWXYZ, J merged into I)
yields a 570-character stream starting "btcseed". This script reproduces it,
pins it by SHA-256, and runs a bounded next-step battery on the post-btcseed
stream - every row scored and witnessed, negatives recorded.

Reproduce:
    python3 tools/gsmg/salphaseion_bifid_reproduce.py             # full report
    python3 tools/gsmg/salphaseion_bifid_reproduce.py --self-test # assert the artifact
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "tools" / "gsmg"))
from salphaseion_segment_verify import load_stream, segments  # noqa: E402

SQUARE = "DBIFHCEGAKLMNOPQRSTUVWXYZ".lower()
POS = {ch: (i // 5, i % 5) for i, ch in enumerate(SQUARE)}
INV = {(i // 5, i % 5): ch for i, ch in enumerate(SQUARE)}

# the corpus's rendered artifact (Telegram messages38/39/56/59/60/65), spaces cosmetic
CORPUS_PREFIX = "btcseeddeoemckeadhbschdkbdcsdkdvbxcpcochcrdicibqeebddbcndsbdcpdgcpdncncsescgddclenbmcuducqcacdeldzelcmefdfesdodwck"

VOCAB = [
    "matrix", "sum", "list", "enter", "last", "words", "before", "archi",
    "choice", "password", "command", "seed", "btc", "half", "better",
    "private", "key", "rabbit", "flower", "rose", "black", "red", "warning",
    "logic", "causality", "architect", "oracle", "prime", "zero", "duality",
    "cosmic", "salphaseion", "gsmg", "neo", "morpheus", "trinity", "zion",
    "source", "code", "the", "and", "you", "your", "self", "not", "but",
]
KEYS = ["matrixsumlist", "enter", "thispassword", "secondanswer",
        "lastwordsbeforearchichoice", "thematrixhasyou", "hashtextext",
        "btcseed", "ourfirsthintisyourlastcommand"]


def bifid_dec(ct: str, period: int) -> str:
    out = []
    for start in range(0, len(ct), period):
        block = ct[start:start + period]
        n = len(block)
        seq = []
        for ch in block:
            r, c = POS[ch]
            seq.append(r)
            seq.append(c)
        out.append("".join(INV[(seq[i], seq[n + i])] for i in range(n)))
    return "".join(out)


def bifid_enc(pt: str, period: int) -> str:
    # true Bifid encrypt: rows-then-cols sequence, consecutive pairs
    out = []
    for start in range(0, len(pt), period):
        block = pt[start:start + period]
        n = len(block)
        rows = [POS[ch][0] for ch in block]
        cols = [POS[ch][1] for ch in block]
        seq = rows + cols
        out.append("".join(INV[(seq[2 * i], seq[2 * i + 1])] for i in range(n)))
    return "".join(out)


def ic(s: str) -> float:
    c = Counter(s)
    n = len(s)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) if n > 1 else 0.0


def vocab_hits(s: str) -> list[str]:
    return sorted({w for w in VOCAB if len(w) >= 4 and w in s})


def printable_ratio(s: str) -> float:
    # '?' marks a sanitized non-printable slot - never count it as printable
    return sum(1 for ch in s if 32 <= ord(ch) < 127 and ch != "?") / len(s) if s else 0.0


def witness(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()[:12]


def vigenere(ct: str, key: str, decrypt: bool = True) -> str:
    ks = [ord(k) - 97 for k in key if k.isalpha()]
    out = []
    for i, ch in enumerate(ct):
        if not ch.isalpha():
            out.append(ch)
            continue
        shift = ks[i % len(ks)]
        out.append(chr((ord(ch) - 97 - shift) % 26 + 97) if decrypt
                   else chr((ord(ch) - 97 + shift) % 26 + 97))
    return "".join(out)


def beaufort(ct: str, key: str) -> str:
    ks = [ord(k) - 97 for k in key if k.isalpha()]
    out = []
    for i, ch in enumerate(ct):
        if not ch.isalpha():
            out.append(ch)
            continue
        k = ks[i % len(ks)]
        out.append(chr((k - (ord(ch) - 97)) % 26 + 97))
    return "".join(out)


def battery(pt: str) -> list[dict]:
    rows = []
    rest = pt[7:]                      # after "btcseed"
    pre_z, post_z = pt[:97], pt[98:]   # the single z sits at index 97

    # a) the coordinate-stream reading: output letters -> square (row,col)
    #    -> a base-5 digit stream -> regrouped readings
    digits5 = "".join(f"{POS[ch][0]}{POS[ch][1]}" for ch in rest)
    for group, name in [(8, "5ary->8bit"), (7, "5ary->7bit"), (3, "5ary->3bit")]:
        for offset in range(0, group):
            chunk = digits5[offset:]
            vals = [int(chunk[i:i + group], 5) for i in range(0, len(chunk) - group + 1, group)]
            s = "".join(chr(v) if 32 <= v < 127 else "?" for v in vals)
            pr = sum(1 for v in vals if 32 <= v < 127) / len(vals) if vals else 0.0
            rows.append({"family": f"coord5/{name}/off{offset}",
                         "output": s[:96], "printable": round(pr, 3),
                         "vocab": vocab_hits(s), "sha8": witness(s)})

    # b) pairs as base-25 -> bytes
    pairs = [POS[ch][0] * 5 + POS[ch][1] for ch in rest]
    for off in (0, 1):
        chunk = pairs[off::]
        acc = 0
        bits = ""
        for v in chunk:
            bits += format(v, "05b")
        for skip in (0, 1, 2, 3):
            bb = bits[skip:]
            vv = [int(bb[i:i + 8], 2) for i in range(0, len(bb) - 7, 8)]
            s = "".join(chr(v) if 32 <= v < 127 else "?" for v in vv)
            pr = sum(1 for v in vv if 32 <= v < 127) / len(vv) if vv else 0.0
            rows.append({"family": f"coord25/5bit/off{off}/skip{skip}",
                         "output": s[:96], "printable": round(pr, 3),
                         "vocab": vocab_hits(s), "sha8": witness(s)})

    # c) the row-0 letters (b/c/d/e) as a base-4 stream -> 2 bits
    row0 = "".join(ch for ch in rest if ch in "bcde")
    bits4 = "".join(format("bcde".index(ch), "02b") for ch in row0)
    for skip in range(8):
        bb = bits4[skip:]
        s = "".join(chr(int(bb[i:i + 8], 2)) if 32 <= int(bb[i:i + 8], 2) < 127 else "?" for i in range(0, len(bb) - 7, 8))
        rows.append({"family": f"row0-base4/skip{skip}", "output": s[:96],
                     "printable": round(printable_ratio(s), 3),
                     "vocab": vocab_hits(s), "sha8": witness(s)})

    # d) the two z-split runs separately
    for name, part in [("pre-z(btcseed+90)", pre_z), ("post-z", post_z)]:
        rows.append({"family": f"census/{name}", "output":
                     f"len={len(part)} ic={ic(part):.4f} alpha={''.join(sorted(set(part)))} "
                     f"top={Counter(part).most_common(6)}",
                     "printable": 1.0, "vocab": vocab_hits(part), "sha8": witness(part)})

    # e) dictionary/vocab scan of the raw output
    rows.append({"family": "vocab/raw-output", "output": pt[:96],
                 "printable": 1.0, "vocab": vocab_hits(pt), "sha8": witness(pt)})
    rows.append({"family": "vocab/de-z", "output": pt.replace("z", "")[:96],
                 "printable": 1.0, "vocab": vocab_hits(pt.replace("z", "")),
                 "sha8": witness(pt.replace("z", ""))})

    # f) Bifid re-applied to the output at small periods
    for period in (2, 5, 10, 25, 50):
        for dec in (True, False):
            s = (bifid_dec if dec else bifid_enc)(pt, period)
            rows.append({"family": f"bifid-again/{'dec' if dec else 'enc'}/p{period}",
                         "output": s[:96], "printable": round(printable_ratio(s), 3),
                         "vocab": vocab_hits(s), "sha8": witness(s)})

    # g) Vigenere / Beaufort with the confirmed tokens as keys
    for key in KEYS:
        for name, s in [("vig-dec", vigenere(pt, key)), ("beau", beaufort(pt, key))]:
            rows.append({"family": f"{name}/{key}", "output": s[:96],
                         "printable": 1.0, "vocab": vocab_hits(s), "sha8": witness(s)})

    # h) the odd/even substreams of the post-btcseed rest (hossein's split, corrected)
    for name, part in [("odd", rest[::2]), ("even", rest[1::2])]:
        rows.append({"family": f"substream/{name}", "output":
                     f"len={len(part)} alpha={''.join(sorted(set(part)))} ic={ic(part):.4f}",
                     "printable": 1.0, "vocab": vocab_hits(part), "sha8": witness(part)})

    # i) the 140-symbol prime observation (Telegram messages74): the vocabulary
    #    words found in the output, concatenated - measure the length
    hits = vocab_hits(pt)
    joined = "".join(hits)
    rows.append({"family": "prime-140-check", "output":
                 f"vocab hits={hits} combined_len={len(joined)} (chat claim: 140 on primes)",
                 "printable": 1.0, "vocab": hits, "sha8": witness(joined)})
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    stream, _ = load_stream()
    faed = next(s["body"] for s in segments(stream) if s["id"] == "S04")
    pt = bifid_dec(faed, 570)
    ok = pt.startswith("btcseed") and pt.startswith(CORPUS_PREFIX)
    rt = bifid_enc(pt, 570) == faed  # the round trip must close
    if args.self_test:
        good = ok and rt
        print("SELF-TEST OK - full-period Bifid reproduces the corpus btcseed artifact"
              " and the encrypt round trip closes" if good else
              f"SELF-TEST FAIL - artifact={ok} roundtrip={rt}")
        return 0 if good else 1

    rows = battery(pt)

    # j) hossein's Part-2 TODO: is S02 a Bifid pointer under the DBBI square?
    segs = segments(stream)
    s01 = next(x["body"] for x in segs if x["id"] == "S01")
    s02 = next(x["body"] for x in segs if x["id"] == "S02")
    for period in (78, 39, 26, 13, 6, 4, 2):
        for name, fn in (("dec", bifid_dec), ("enc", bifid_enc)):
            try:
                out = fn(s02, period)
                rows.append({"family": f"s02-bifid/{name}/p{period}",
                             "output": out[:80], "printable": 1.0,
                             "vocab": vocab_hits(out), "sha8": witness(out)})
            except KeyError:
                pass
    pair = s01 + s02
    for period in (91, 45, 30, 13, 7):
        out = bifid_dec(pair, period)
        rows.append({"family": f"pair91-bifid/dec/p{period}",
                     "output": out[:80], "printable": 1.0,
                     "vocab": vocab_hits(out), "sha8": witness(out)})

    # k) the 91<->91 length rhyme: the a-i pair against the VIC message itself
    vic = ("IN CASE YOU MANAGE TO CRACK THIS THE PRIVATE KEYS BELONG TO HALF "
           "AND BETTER HALF AND THEY ALSO NEED FUNDS TO LIVE").replace(" ", "").lower()
    if len(vic) == len(pair):
        for a0 in (0, 1):
            pv = [ord(c) - 97 - a0 for c in pair]
            for mname, mv in [("ord%9", [ord(c) % 9 for c in vic]),
                              ("a1z26%9", [((ord(c) - 96) % 9 or 9) - 1 for c in vic])]:
                for op in ("sub", "add"):
                    out9 = "".join("abcdefghi"[(p - m) % 9 if op == "sub" else (p + m) % 9]
                                   for p, m in zip(pv, mv))
                    digits = out9.translate(str.maketrans(
                        "abcdefghi", "123456789" if a0 == 1 else "012345678"))
                    try:
                        hx = hex(int(digits))[2:]
                        if len(hx) % 2:
                            hx = "0" + hx
                        b = bytes.fromhex(hx)
                        pr = sum(32 <= x < 127 for x in b) / len(b)
                    except ValueError:
                        pr, b = 0.0, b""
                        out9 = "(hex failed)"
                    rows.append({"family": f"pair91-vs-vic/a0{a0}/{mname}/{op}",
                                 "output": repr(b[:48]), "printable": round(pr, 3),
                                 "vocab": [], "sha8": witness(out9)})

    scored = [r for r in rows if r["family"].startswith(("coord", "row0", "bifid", "vig", "beau", "s02", "pair91"))]
    scored.sort(key=lambda r: (len(r["vocab"]), r["printable"]), reverse=True)

    if args.json:
        print(json.dumps({"faed_sha8": witness(faed), "plaintext": pt,
                          "plaintext_sha256": hashlib.sha256(pt.encode()).hexdigest(),
                          "rows": rows}, indent=2))
        return 0

    print(f"FAED 570 -> full-period Bifid (square {SQUARE}) -> 570-char plaintext")
    print(f"btcseed prefix: {pt.startswith('btcseed')}  sha256 {hashlib.sha256(pt.encode()).hexdigest()[:16]}...")
    print(f"corpus artifact match (first 120): {ok}")
    print(f"alphabet: {''.join(sorted(set(pt)))}")
    print(f"z positions: {[i for i, c in enumerate(pt) if c == 'z']}")
    print(f"post-btcseed rest: 563 = odd 282 + even 281 (hossein's notes say 282/282 - corrected)")
    print(f"IC: {ic(pt):.4f} (English ~0.067, random ~0.038) - structured, not prose")
    print(f"census top: {Counter(pt).most_common(8)}")
    print(f"\nbattery: {len(rows)} rows; top by vocab/printable:")
    for r in scored[:12]:
        print(f"  {r['family']:34} printable={r['printable']:<5} vocab={r['vocab'][:6]} sha8={r['sha8']}")
    hits = next(r for r in rows if r["family"] == "vocab/raw-output")["vocab"]
    print(f"\nvocabulary words present in the raw output: {hits}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
