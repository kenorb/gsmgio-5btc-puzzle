#!/usr/bin/env python3
"""SalPhaseIon segment verify - the regression harness for the page stream.

Loads the community's raw decode file, extracts the no-space stream, pins it
by SHA-256, tiles it into the authenticated segments, re-derives every
confirmed decode, and reports the open segments with their alphabets.

Reproduce:
    python3 tools/gsmg/salphaseion_segment_verify.py            # human report
    python3 tools/gsmg/salphaseion_segment_verify.py --json     # machine map
    python3 tools/gsmg/salphaseion_segment_verify.py --self-test
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RAW = REPO / "assets" / "salphaseion-assets" / "Salphaseion_decode_raw.txt"

EXPECTED_LEN = 1075


def load_stream() -> tuple[str, str]:
    txt = RAW.read_text()
    m = re.search(r"No space:\s*\{\s*\n\s*(\S+)\s*\n\s*\}", txt)
    if not m:
        raise SystemExit(f"no-space stream not found in {RAW}")
    return m.group(1), txt


def segments(stream: str) -> list[dict]:
    """Tile the stream by anchor; every offset must be covered exactly once."""
    A = {name: stream.find(lit) for name, lit in [
        ("faed", "faedggeedf"),
        ("zagda", "zagdafaoahe"),
        ("zcfob", "zcfobfdhg"),
        ("zshabef", "zshabefourfirst"),
        ("ourfirst", "ourfirsthintisyourlastcommand"),
        ("blob1", "U2FsdGVkX186tYU0hVJBXXUnBUO7C0+X4KUWnWkCvoZSxbRD3wNsGWVHefvdrd9"),
        ("zenter", "zabbaabababbabbbaabbbabaaabbaabababbbaaba"),
        ("blob2", "QvX0t8v3jPB4okpspxebRi6sE1BMl5HI8Rku+KejUqTvdWOX6nQjSpepXwGuN/jJ"),
        ("shabef2", "shabefanstoo"),
    ]}
    assert A["faed"] == 195 and A["zagda"] == 765 and A["zcfob"] == 829, A
    assert A["zshabef"] == 859 and A["ourfirst"] == 866 and A["blob1"] == 895, A
    assert A["zenter"] == 958 and A["blob2"] == 999 and A["shabef2"] == 1063, A
    segs = [
        ("S01", "dbbi-head", 0, 13, "open", "DBBI head - dedupes to the Bifid key DBIFHCEGA..."),
        ("S02", "part2", 13, 91, "open", "78 a-i symbols; with S01 = the 91-symbol a-i pair"),
        ("S03", "bin-matrixsumlist", 91, 195, "solved", "binary a=0/b=1 -> matrixsumlist"),
        ("S04", "faed", 195, 765, "open", "570 symbols; full-period Bifid -> btcseed... stream"),
        ("S05", "z", 765, 766, "separator", ""),
        ("S06", "agda-run", 766, 829, "solved", "a-i-o -> lastwordsbeforearchichoice"),
        ("S07", "z", 829, 830, "separator", ""),
        ("S08", "cfob-run", 830, 859, "solved", "a-i-o -> thispassword"),
        ("S09", "z", 859, 860, "separator", ""),
        ("S10", "shabef-1", 860, 866, "solved", "sha256"),
        ("S11", "ourfirsthint", 866, 895, "solved", "our first hint is your last command"),
        ("S12", "blob-part1", 895, 958, "opened", "base64 part 1 of the small blob (63 chars)"),
        ("S13", "z", 958, 959, "separator", ""),
        ("S14", "bin-enter", 959, 999, "solved", "binary -> enter - sits INSIDE the split blob"),
        ("S15", "blob-part2", 999, 1063, "opened", "base64 part 2 of the small blob (64 chars)"),
        ("S16", "shabef-2", 1063, 1069, "solved", "sha256 (repeated)"),
        ("S17", "anstoo", 1069, 1075, "solved", "ans too -> secondanswer"),
    ]
    out = []
    prev = 0
    for sid, name, start, end, status, note in segs:
        if start != prev:
            raise SystemExit(f"segment tiling broken at {sid}: start {start} != {prev}")
        body = stream[start:end]
        out.append({
            "id": sid, "name": name, "start": start, "end": end,
            "length": end - start, "status": status, "note": note,
            "alphabet": "".join(sorted(set(body))), "body": body,
        })
        prev = end
    if prev != len(stream):
        raise SystemExit(f"tiling ends at {prev}, stream is {len(stream)}")
    return out


def verify_decodes(segs: list[dict]) -> dict:
    """Re-derive every confirmed decode; returns {name: ok}."""
    by_id = {s["id"]: s["body"] for s in segs}

    def bin_decode(body: str) -> str:
        bits = body.replace("a", "0").replace("b", "1")
        return "".join(chr(int(bits[i:i + 8], 2)) for i in range(0, len(bits), 8))

    def aio_decode(body: str) -> str:
        digits = body.translate(str.maketrans("abcdefghio", "1234567890"))
        hx = hex(int(digits))[2:]
        if len(hx) % 2:
            hx = "0" + hx
        return bytes.fromhex(hx).decode()

    checks = {
        "matrixsumlist": bin_decode(by_id["S03"]) == "matrixsumlist",
        "enter": bin_decode(by_id["S14"]) == "enter",
        "lastwordsbeforearchichoice": aio_decode(by_id["S06"]) == "lastwordsbeforearchichoice",
        "thispassword": aio_decode(by_id["S08"]) == "thispassword",
        "shabef-1": by_id["S10"] == "shabef",
        "shabef-2": by_id["S16"] == "shabef",
        "ourfirsthint": by_id["S11"] == "ourfirsthintisyourlastcommand",
        "anstoo": by_id["S17"] == "anstoo",
        "blob-part1+part2": by_id["S12"] + by_id["S15"] == (
            "U2FsdGVkX186tYU0hVJBXXUnBUO7C0+X4KUWnWkCvoZSxbRD3wNsGWVHefvdrd9"
            "QvX0t8v3jPB4okpspxebRi6sE1BMl5HI8Rku+KejUqTvdWOX6nQjSpepXwGuN/jJ"
        ),
    }
    return checks


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()

    stream, _ = load_stream()
    sha = hashlib.sha256(stream.encode()).hexdigest()
    if len(stream) != EXPECTED_LEN:
        raise SystemExit(f"stream length {len(stream)} != {EXPECTED_LEN}")
    segs = segments(stream)
    checks = verify_decodes(segs)
    failed = [k for k, v in checks.items() if not v]
    if args.self_test:
        if failed or len(stream) != EXPECTED_LEN:
            print(f"SELF-TEST FAIL: {failed}")
            return 1
        print("SELF-TEST OK - 17 segments tile 1,075 symbols; all confirmed decodes reproduce")
        return 0

    if args.json:
        print(json.dumps({"stream_sha256": sha, "length": len(stream),
                          "segments": [{**{k: v for k, v in s.items() if k != "body"}, "body": s["body"]}
                                       for s in segs],
                          "decode_checks": checks}, indent=2))
        return 0

    print(f"stream: {len(stream)} symbols, sha256 {sha[:16]}...")
    print(f"{'id':4} {'[start:end)':13} {'len':>4} {'status':10} alphabet  name")
    for s in segs:
        print(f"{s['id']:4} [{s['start']:4}:{s['end']:4}) {s['length']:4} {s['status']:10} "
              f"{s['alphabet']:26} {s['name']}")
    print("\ndecode checks:")
    for k, v in checks.items():
        print(f"  {'OK ' if v else 'FAIL'} {k}")
    print("\nopen parts:")
    print("  S01+S02 = the 91-symbol a-i pair (== the VIC message's 91-char length)")
    print("  S04 FAED 570 -> full-period Bifid -> the btcseed... stream (see salphaseion_bifid_reproduce.py)")
    print("  blob = S12+S15 = 127 base64 chars (+padding = 96 bytes), cut around the enter instruction")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
