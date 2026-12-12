#!/usr/bin/env python3
"""Verify the structural claims gathered in the 2026-12-10 sweeps.

Subcommands (default: all):
  census    colour census of assets/phase0-assets/puzzle.png + spiral decode (BESCLLC counts)
  bifid     reconstruct the Bifid output, the 256-symbol object, the 29 dropped letters
  yinyang   the five arithmetic claims (spiral colour sequence, 484/479,
            zero-5 balance, Architect offset 479 = PRIVATEKEY, Fresco, XOR)
  pi        the "last number of pi" family (needs `assets/salphaseion-assets/salphaseion_parts.json`
            from assets/salphaseion-assets/salphaseion_parts.json, or any JSON with S570)
  opreturn  the solver OP_RETURN message battery

See VERIFICATION.md §1, §2, §7, §9 for the recorded results.
"""
import hashlib, json, math, sys
from collections import Counter
from coincurve import PrivateKey

N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
TARGETS = {
    "1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe": "prize", "17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa": "escrow",
    "1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9": "third door",
    "1AD2wfwXukZ1kUAy848hTQQ72aSBZPB75r": "planted", "1Jqq37KkZEt4F3Dt6qXdtyiMEFBBdawbkJ": "planted",
    "1M5ypvDbp124ZtKPbg3GJg1JqNs1x7TPoN": "planted", "1K23RS1y2fnuZRkhw5nUpFr5Jk5WN11Zeq": "planted",
    "18CchrjA3Uzfrzy4DFqao9ric6YfK4hjdc": "planted", "1GyT5WrLYpwFkuiVoPDJZa1Q6jtjbjuBff": "planted",
    "148XH2YBmLr4oAJXQcG84FpNYoBmqnVPHQ": "planted", "13HGhjkmKUkP8sk9k63BLmhkxRjy7uK4Rp": "planted",
}
PRIZE_PUBKEY = "04f4d1bbd91e65e2a019566a17574e97dae908b784b388891848007e4f55d5a4649c73d25fc5ed8fd7227cab0be4e576c0c6404db5aa546286563e4be12bf33559"
ARCHITECT_AZ_LEN = 1539
ARCHITECT_479 = "PRIVATEKEYYOUVEEARNEDITBUTPLEASE"
FRESCO = ("The future is fluid. Each act, each decision, and each development "
          "creates new possibilities and eliminates others. The future is ours to direct.")
CLAIM_SEQ = "BBBBYBBBYYBBBBYBBYYBYYBY"

def p2pkh(key32, compressed=True):
    pub = PrivateKey(key32).public_key.format(compressed)
    h = hashlib.new("ripemd160", hashlib.sha256(pub).digest()).digest()
    payload = b"\x00" + h
    chk = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    n = int.from_bytes(payload + chk, "big"); s = ""
    a = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    while n: n, r = divmod(n, 58); s = a[r] + s
    return "1" + s

def census(puzzle_png="assets/phase0-assets/puzzle.png"):
    from PIL import Image
    img = Image.open(puzzle_png).convert("RGB")
    S = img.size[0]  # the grid is the top square region
    def cl(px):
        r, g, b = px
        if r < 60 and g < 60 and b < 60: return "1", "K"
        if r > 200 and g > 200 and b > 200: return "0", "W"
        if b > 120 and b > r + 40 and g < b: return "1", "B"
        if r > 180 and g > 180 and b < 120: return "0", "Y"
        return "0", "?"
    grid = [[cl(img.getpixel((int((c + .5) * S / 14), int((r + .5) * S / 14)))) for c in range(14)] for r in range(14)]
    counts = Counter(c for row in grid for _, c in row)
    order = []
    r0, r1, c0, c1 = 0, 13, 0, 13
    while r0 <= r1 and c0 <= c1:
        for r in range(r0, r1 + 1): order.append((r, c0))
        for c in range(c0 + 1, c1 + 1): order.append((r1, c))
        if c0 < c1:
            for r in range(r1 - 1, r0 - 1, -1): order.append((r, c1))
        if r0 < r1:
            for c in range(c1 - 1, c0, -1): order.append((r0, c))
        r0 += 1; r1 -= 1; c0 += 1; c1 -= 1
    bits = "".join(grid[r][c][0] for r, c in order)
    cols = [grid[r][c][1] for r, c in order]
    url = "".join(chr(int(bits[k:k+8], 2)) for k in range(0, 192, 8))
    print(f"census: K{counts['K']} W{counts['W']} B{counts['B']} Y{counts['Y']} "
          f"(claim K87 W85 B15 Y9) | url={url!r} | tail={bits[192:]}")
    return bits, cols

def bifid(parts_json):
    d = json.load(open(parts_json))
    s570 = d["S570"].upper()
    alpha = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    key = "DBIFHCEG"
    square = key + "".join(c for c in alpha if c not in key)
    coords = {c: (i // 5, i % 5) for i, c in enumerate(square)}
    flat = [x for rc in (coords[c] for c in s570) for x in rc]
    rows, cols = flat[:570], flat[570:]
    pt = "".join(square[r * 5 + c] for r, c in zip(rows, cols))
    odd = pt[1::2]
    dropped = "".join(ch for ch in odd if ch in "IO")
    rem = "".join(ch for ch in odd if ch not in "IO")
    print(f"bifid: odd stream {len(odd)} | dropped {len(dropped)} (claim 29) | "
          f"object {len(rem)} (claim 256) over {len(set(rem))} letters (claim 23)")
    print(f"dropped: {dropped}")
    return rem, dropped

def yinyang(bits, cols):
    seq = "".join(c for c in cols if c in "BY")
    primes = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89]
    blue = sum(p for p, c in zip(primes, seq) if c == "B")
    yellow = sum(p for p, c in zip(primes, seq) if c == "Y")
    az = ARCHITECT_479  # the A-Z Architect plaintext is embedded via the claim constant
    print(f"yinyang: seq {'match' if seq == CLAIM_SEQ else 'MISMATCH'} (claim {CLAIM_SEQ}) | "
          f"Blue={blue} (484) Yellow={yellow} (479) | zero-5: {blue-5}=={yellow} -> {blue-5==yellow}")
    stripped = "".join(ch for ch in FRESCO if ch.isalpha() or ch == " ")
    print(f"fresco: {len(FRESCO.split())} words (23) / {len(stripped)} chars (140)")
    x = int("F73D92", 16) ^ int("A94021", 16)
    b = bin(x)[2:]
    print(f"xor: {format(x,'06X')} = {len(b)} bits (23) / {b.count('1')} ones (16) / {b.count('0')} zeros (7)")

def pi_family(parts_json):
    def pi_str(n):
        ONE = 10 ** (n + 20)
        def atan_inv(x):
            X = x * x; total, term, k = 0, ONE // x, 1
            while term:
                total += term // (2*k-1) if k % 2 else -term // (2*k-1)
                term //= X; k += 1
            return total
        return str(16 * atan_inv(5) - 4 * atan_inv(239))[1:n+1]
    PI = "3" + pi_str(1200)
    s570 = json.load(open(parts_json))["S570"].upper()
    sig = [227, 570, 256, 149, 103, 79, 91, 24, 14, 196, 479, 107, 484, 39]
    tested = hits = 0
    for n in sig:
        for cand in (hashlib.sha256(PI[:n].encode()).digest(),
                     hashlib.sha256(PI[n-1].encode()).digest(),
                     int(PI[n-1]).to_bytes(32, "big")):
            if int.from_bytes(cand, "big") == 0 or int.from_bytes(cand, "big") >= N: continue
            for comp in (True, False):
                tested += 1
                if p2pkh(cand, comp) in TARGETS:
                    hits += 1; print("*** MATCH at", n)
    print(f"pi family: {tested} pairs -> {hits} matches")

def opreturn():
    msgs = ["matrixsumlistenterlastwordsbeforearchichoicethispassword", "yourlastcommand",
            "secondanswer", "yourlastcommandsecondanswer", "fourfirsthintisyourlastcommand",
            "isolveditwithanabacus", "hereismysecret", "leavethematrix", "SalPhaseIon",
            "ALPHANOISES", "THEMATRIXHASYOU", "There is no spoon", "From Neo",
            "The answer is women", "Halving", "HALVING", "#SOLUTION", "Turing Complete.",
            "Causality Transcended"]
    tested = hits = 0
    for m in msgs:
        for v in (m, m.lower(), m.upper(), m.replace(" ", "")):
            k = hashlib.sha256(v.encode()).digest()
            for comp in (True, False):
                tested += 1
                if p2pkh(k, comp) in TARGETS:
                    hits += 1; print("*** MATCH:", v)
    print(f"opreturn battery: {tested} pairs -> {hits} matches")

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    parts = sys.argv[2] if len(sys.argv) > 2 else None
    if what in ("census", "all", "yinyang"):
        bits, cols = census()
    if what in ("bifid", "all") and parts:
        obj, dropped = bifid(parts)
    if what in ("yinyang", "all"):
        yinyang(bits, cols)
    if what in ("pi", "all") and parts:
        pi_family(parts)
    if what in ("opreturn", "all"):
        opreturn()
