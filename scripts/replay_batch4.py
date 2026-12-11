#!/usr/bin/env python3
"""S6 replay, batch 4 (2026-12-11): the three big vocabulary sweeps from the
inventory's staged list, through the fast last-block padding pre-filter.

  B1  corpus-phrase n-grams: every 1-12 word run of the recovered plaintexts
      (corpus blob_*.txt + the live choiceisanillusion speech text), puzzle-
      normalised, x 5 password forms.
  B2  the roadmap 6-slot concat grid (exp19's lists verbatim: YB x PR x MX x
      SL x LW x YY, ~612k concats), sha256hex password form.
  B3  the Matrix SRT wordlists (all three films): normalised words + lines,
      raw + sha256hex forms.

Pre-filter: CBC last block needs only C_{n-1}, C_n - one AES-ECB block per
(pw, blob, digest). Full decrypt + readings + the 13 addresses only on the
~1/256 that survive. No printability filter anywhere (the batch-1 lesson).
"""
import os
import base64
import hashlib
import itertools
import re
import sys
import time

from Crypto.Cipher import AES

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oracle import readings, priv_to_address  # noqa: E402
from verify_chain import SMALL_BLOB, B322_BLOB, COSMIC_BLOB  # noqa: E402

BLOBS = {}
for name, b64 in (("SMALL", SMALL_BLOB), ("B322", B322_BLOB), ("COSMIC", COSMIC_BLOB)):
    raw = base64.b64decode(b64)
    BLOBS[name] = (raw[8:16], raw[16:])

KDFS = ("sha256", "md5")
TARGETS = {
    "1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe", "17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa",
    "1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9", "1AD2wfwXukZ1kUAy848hTQQ72aSBZPB75r",
    "1Jqq37KkZEt4F3Dt6qXdtyiMEFBBdawbkJ", "1M5ypvDbp124ZtKPbg3GJg1JqNs1x7TPoN",
    "1K23RS1y2fnuZRkhw5nUpFr5Jk5WN11Zeq", "18CchrjA3Uzfrzy4DFqao9ric6YfK4hjdc",
    "1GyT5WrLYpwFkuiVoPDJZa1Q6jtjbjuBff", "148XH2YBmLr4oAJXQcG84FpNYoBmqnVPHQ",
    "13HGhjkmKUkP8sk9k63BLmhkxRjy7uK4Rp", "1JG648yaB7Wp2dpUfcZoRSD4q35oq47vCu",
    "145ZQ9siLrsXBKf465wjdyQYAP5dRwhRhQ",
}

_ecb_cache = {}


def evp(password, salt, digest):
    d = b""
    prev = b""
    while len(d) < 48:
        prev = hashlib.new(digest, prev + password + salt).digest()
        d += prev
    return d[:32], d[32:48]


def fast_hits(pw_bytes):
    out = []
    for name, (salt, ct) in BLOBS.items():
        for dg in KDFS:
            k, iv = evp(pw_bytes, salt, dg)
            key = (k, dg)
            dec = _ecb_cache.get(key)
            if dec is None:
                dec = AES.new(k, AES.MODE_ECB)
                _ecb_cache[key] = dec
            last = dec.decrypt(ct[-16:])
            prev_b = ct[-32:-16]
            tail = bytes(a ^ b for a, b in zip(last, prev_b))
            pad = tail[-1]
            if 1 <= pad <= 16 and tail.endswith(bytes([pad]) * pad):
                out.append((name, dg))
    return out


def full_check(pw_bytes, hits, tag, stats):
    for name, dg in hits:
        salt, ct = BLOBS[name]
        k, iv = evp(pw_bytes, salt, dg)
        pt = AES.new(k, AES.MODE_CBC, iv).decrypt(ct)
        pad = pt[-1]
        if not (1 <= pad <= 16 and pt.endswith(bytes([pad]) * pad)):
            continue
        stats["pads"] += 1
        plain = pt[:-pad]
        for rname, key in readings(plain):
            stats["readings"] += 1
            if len(key) != 32:
                continue
            try:
                addr, _ = priv_to_address(key)
            except Exception:
                continue
            if addr in TARGETS:
                stats["hits"] += 1
                print(f"*** MATCH [{tag}] {name}/{dg}/{rname} {addr} priv {key.hex()}")


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def corpus_texts():
    texts = []
    base = "corpus"
    import glob
    for f in sorted(glob.glob(base + "/blob_*.txt")):
        texts.append(open(f, encoding="cp437", errors="replace").read())
    for f in ("_work/archive/"
              "live-2026-12-11/page-choiceisanillusioncreatedbetweenthosewithpower"
              "andthosewithoutaveryspecialdessertiwroteitmyself.html",):
        html = open(f, encoding="utf-8", errors="replace").read()
        text = re.sub(r"<[^>]+>", " ", html)
        texts.append(text)
    return texts


def b1_candidates():
    seen = set()
    for text in corpus_texts():
        words = re.findall(r"[A-Za-z0-9']+", text)
        for n in range(1, 13):
            for i in range(len(words) - n + 1):
                p = norm(" ".join(words[i:i + n]))
                if 3 <= len(p) <= 120 and p not in seen:
                    seen.add(p)
                    yield p
    print(f"  B1 vocabulary: {len(seen)} phrases")


def forms(pw):
    yield "raw", pw.encode()
    h = hashlib.sha256(pw.encode()).hexdigest()
    yield "sha256hex", h.encode()
    yield "upper", pw.upper().encode()
    yield "sha256hex-upper", h.upper().encode()
    yield "sha256-of-hex", hashlib.sha256(h.encode()).hexdigest().encode()


def b2_candidates():
    MAT = "".join(str(b) for row in MATRIX for b in row)
    rows = [6, 10, 8, 7, 6, 6, 5, 4, 9, 9, 7, 8, 7, 9]
    cols = [8, 10, 8, 10, 8, 7, 3, 6, 7, 5, 9, 6, 6, 8]
    R = "".join(map(str, rows))
    C = "".join(map(str, cols))
    YB = ["", "9", "15", "915", "159", "0", "1", "01", "10", "yellow", "blue",
          "yellowblue", "io", "IO", "25", "2", "252", "YB", "FFF200", "3F48CC",
          "fff200", "3f48cc", "FFF2003F48CC", "16773632", "4147404", "9 15",
          "yellow9blue15", "yellow blue"]
    PR = ["", "primes", "prime", "2357", "23571113", "101", "2", "3", "5", "7",
          "11", "13", "23", "89", "97", "163", "24", "7575", "7357", "75757357"]
    MX = ["", "matrix", "thematrix", "14x14", "196", "101", MAT,
          "theseedisplanted", "gsmg.io/theseedisplanted", "matrixsumlist"]
    SL = ["", "sumlist", R, C, R + C, C + R, ",".join(map(str, rows)),
          ",".join(map(str, cols)), ",".join(map(str, rows + cols)), "101",
          "sum", "list"]
    LW = ["", "wewont", "hope", "theproblemischoice",
          "sheisgoingtodieandthereisnothingthatyoucandotostopit",
          "sheisgoingtodieandthereisnothingyoucandotostopit",
          "ifiwereyouiwouldhopethatwedontmeetagain", "choice",
          "thereisnothingyoucandotostopit", "lastwordsbeforearchichoice",
          "thispassword", "trinity", "toher",
          "asyouadequatelyputtheproblemischoice"]
    YY = ["", "yinyang", "yingyang", "cosmicduality", "salphaseion", "enter",
          "anstoo"]
    seen = set()
    for parts in itertools.product(YB, PR, MX, SL, LW, YY):
        s = "".join(parts)
        if not s or s in seen:
            continue
        seen.add(s)
        yield s


def b3_candidates():
    seen = set()
    for film in ("the-matrix-1999", "the-matrix-reloaded-2003", "the-matrix-revolutions-2003"):
        path = (f"wordlists/"
                f"matrix/{film}.en.srt")
        for line in open(path, encoding="utf-8", errors="replace"):
            line = re.sub(r"<[^>]+>", " ", line)
            for w in re.findall(r"[A-Za-z0-9']+", line):
                p = norm(w)
                if len(p) >= 3 and p not in seen:
                    seen.add(p)
                    yield p
            p = norm(line)
            if 3 <= len(p) <= 120 and p not in seen:
                seen.add(p)
                yield p
    print(f"  B3 vocabulary so far: {len(seen)}")


def main():
    stats = {"pads": 0, "readings": 0, "hits": 0, "pw": 0}
    t0 = time.time()

    print("== B1 corpus-phrase n-grams ==")
    vocab = list(b1_candidates())
    for p in vocab:
        for fname, pw_bytes in forms(p):
            stats["pw"] += 1
            hits = fast_hits(pw_bytes)
            if hits:
                full_check(pw_bytes, hits, f"B1:{p[:40]}/{fname}", stats)
    print(f"  after B1: {stats} ({time.time()-t0:.0f}s)")

    print("== B2 roadmap 6-slot grid ==")
    for s in b2_candidates():
        pw_bytes = hashlib.sha256(s.encode()).hexdigest().encode()
        stats["pw"] += 1
        hits = fast_hits(pw_bytes)
        if hits:
            full_check(pw_bytes, hits, f"B2:{s[:40]}", stats)
    print(f"  after B2: {stats} ({time.time()-t0:.0f}s)")

    print("== B3 Matrix SRT wordlists ==")
    for p in b3_candidates():
        for fname, pw_bytes in (("raw", p.encode()),
                                ("sha256hex", hashlib.sha256(p.encode()).hexdigest().encode())):
            stats["pw"] += 1
            hits = fast_hits(pw_bytes)
            if hits:
                full_check(pw_bytes, hits, f"B3:{p[:40]}/{fname}", stats)
    print(f"  after B3: {stats} ({time.time()-t0:.0f}s)")

    print(f"BATCH 4 DONE: {stats} in {time.time()-t0:.0f}s")
    print("0 matches" if stats["hits"] == 0 else "HITS FOUND - verify on-chain first")


MATRIX = [[int(x) for x in r.split()] for r in """0 0 1 1 0 1 0 0 1 0 1 1 0 0
1 1 1 1 0 0 1 1 1 0 1 0 1 1
1 1 0 1 1 1 0 1 0 0 1 0 0 1
0 1 1 0 1 0 0 0 0 1 1 1 0 1
0 1 1 0 0 0 1 1 0 0 0 1 1 0
1 0 0 1 1 0 0 0 1 0 0 0 1 1
1 0 0 1 1 1 0 0 0 1 0 0 0 0
1 1 1 0 0 0 0 0 0 0 1 0 0 0
0 0 0 1 1 1 0 1 1 1 1 1 0 1
1 1 1 1 1 1 0 0 1 1 0 0 0 1
1 1 0 1 0 0 0 0 0 1 1 0 1 1
1 1 1 1 0 0 1 0 1 0 1 1 0 0
0 1 0 1 1 1 0 1 0 0 0 1 1 0
0 1 1 0 1 1 0 1 1 0 1 0 1 1""".splitlines()]

if __name__ == "__main__":
    main()
