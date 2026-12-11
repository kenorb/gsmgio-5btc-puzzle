#!/usr/bin/env python3
"""The §2 menu-exhaustion run: every "Solve Crypto with Force!" cipher module
(Tyler Akins' rumkin conventions, mirrored in _work/archive/gsmg-archive-org/scwf-js/)
against the three unexplained objects, through verify_battery.py's readings.

Objects (the inputs each transform runs on):
  - the 256-symbol Bifid object (+ reverse/lower)
  - S570, S91 (the SalPhaseIon streams)
  - the Architect plaintext (A-Z, 1539)
  - the token vocabulary + the URL
  - the 149-digit string

Targets: both 80-byte locks + the cosmic blob (as OpenSSL passwords, both
KDFs) and the 11 puzzle-owned addresses (as raw keys / sha256 keys).

Usage: python3 verify_menu_exhaustion.py [parts.json]
  parts.json = AppleLamps-puzle/derived/salphaseion_parts.json (default path
  tried relative to the crypto-puzzles root).
"""
import base64, hashlib, itertools, json, os, re, string, sys
from Crypto.Cipher import AES
from coincurve import PrivateKey

# ---------- the oracle ----------
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
TARGETS = {
    "1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe": "prize", "17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa": "escrow",
    "1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9": "third door",
    "1AD2wfwXukZ1kUAy848hTQQ72aSBZPB75r": "planted", "1Jqq37KkZEt4F3Dt6qXdtyiMEFBBdawbkJ": "planted",
    "1M5ypvDbp124ZtKPbg3GJg1JqNs1x7TPoN": "planted", "1K23RS1y2fnuZRkhw5nUpFr5Jk5WN11Zeq": "planted",
    "18CchrjA3Uzfrzy4DFqao9ric6YfK4hjdc": "planted", "1GyT5WrLYpwFkuiVoPDJZa1Q6jtjbjuBff": "planted",
    "148XH2YBmLr4oAJXQcG84FpNYoBmqnVPHQ": "planted", "13HGhjkmKUkP8sk9k63BLmhkxRjy7uK4Rp": "planted",
    "1JG648yaB7Wp2dpUfcZoRSD4q35oq47vCu": "checkpoint", "145ZQ9siLrsXBKf465wjdyQYAP5dRwhRhQ": "checkpoint",
}
SMALL_BLOB = ("U2FsdGVkX186tYU0hVJBXXUnBUO7C0+X4KUWnWkCvoZSxbRD3wNsGWVHefvdrd9z"
              "QvX0t8v3jPB4okpspxebRi6sE1BMl5HI8Rku+KejUqTvdWOX6nQjSpepXwGuN/jJ")
B322_BLOB = ("U2FsdGVkX1+0Wl49gnWTyiimluu7V3+vl7st0gUt9sWDzNLxDmlPMsDSiuW2a46z"
             "gKlIi8aaqY5gpJPPEzW1n9n3/26qs4zstWtPKF8Zs/BTNN4IiEh4qu18mdC0NAv4")
COSMIC_BLOB = ("U2FsdGVkX18tP2/gbclQ5tNZuD4shoV3axuUd8J8aycGCAMoYfhZK0JecHTDpTFe"
               "dGJh4SJIP66qRtXvo7PTpvsIjwO8prLiC/sNHthxiGMuqIrKoO224rOisFJZgARi"
               "c7PaJPne4nab8XCFuV3NbfxGX2BUjNkef5hg7nsoadZx08dNyU2b6eiciWiUvu7D")
BLOBS = {"small": SMALL_BLOB, "322": B322_BLOB, "cosmic": COSMIC_BLOB}

def evp(password, salt, kdf):
    d = b""; prev = b""
    while len(d) < 48:
        h = hashlib.md5() if kdf == "md5" else hashlib.sha256()
        h.update(prev + password + salt); prev = h.digest(); d += prev
    return d[:32], d[32:48]

def dec(b64, password, kdf):
    raw = base64.b64decode("".join(b64.split()) if isinstance(b64, list) else b64)
    key, iv = evp(password, raw[8:16], kdf)
    pt = AES.new(key, AES.MODE_CBC, iv).decrypt(raw[16:])
    p = pt[-1]
    if 1 <= p <= 16 and pt[-p:] == bytes([p]) * p: return pt[:-p], True
    return pt, False

def p2pkh(key32, compressed=True):
    pub = PrivateKey(key32).public_key.format(compressed)
    h = hashlib.new("ripemd160", hashlib.sha256(pub).digest()).digest()
    payload = b"\x00" + h
    chk = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    n = int.from_bytes(payload + chk, "big"); s = ""
    a = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    while n: n, r = divmod(n, 58); s = a[r] + s
    return "1" + s

STATS = {"decryptions": 0, "paddings": 0, "keys": 0, "hits": 0}
INPUT_CACHE = {}
def test_output(out, label):
    """Test one transform output as password(s) and key(s).
    Skips identity-equivalent outputs: a transform that returns its input
    re-tests a known preimage (e.g. digits149's sha256 IS planted address
    18CchrjA's key), which is not a new candidate."""
    if not out: return
    b = out.encode() if isinstance(out, str) else out
    # identity-equivalent guard: strip the transform tag, compare to the input
    iname = label.split("/")[0]
    if iname in INPUT_CACHE and b == INPUT_CACHE[iname]:
        return
    # as password: raw + sha256-hex, both KDFs, three blobs
    for pwb in (b[:64], hashlib.sha256(b).hexdigest().encode()):
        for blob in BLOBS.values():
            for kdf in ("sha256", "md5"):
                STATS["decryptions"] += 1
                pt, ok = dec(blob, pwb[:128], kdf)
                if ok:
                    STATS["paddings"] += 1
                    for k in readings(pt):
                        test_key(k, f"{label}/pw={pwb[:16]!r}")
    # as key material
    test_key(hashlib.sha256(b).digest(), f"{label}/sha256")
    if len(b) == 32: test_key(b, f"{label}/raw32")

def test_key(k32, label):
    if len(k32) != 32: return
    v = int.from_bytes(k32, "big")
    if v == 0 or v >= N: return
    for comp in (True, False):
        STATS["keys"] += 1
        a = p2pkh(k32, comp)
        if a in TARGETS:
            STATS["hits"] += 1
            print(f"*** MATCH: {label} -> {a} ({TARGETS[a]})")

def readings(pt):
    out = []
    if len(pt) < 32: return out
    out += [pt[:32], pt[-32:]]
    if len(pt) >= 64: out.append(pt[32:64])
    try:
        hx = bytes.fromhex(pt.decode("ascii", "strict").strip()); out += [hx[:32], hx[-32:]]
    except Exception: pass
    r = pt[::-1]; out += [r[:32], r[-32:], hashlib.sha256(pt).digest(), hashlib.sha256(r).digest()]
    ki = int.from_bytes(pt[:32], "big")
    out += [(ki + 1) % N, (ki - 1) % N, (2 * ki) % N, (ki * pow(2, -1, N)) % N]
    seen = set(); dd = []
    for k in out:
        if isinstance(k, bytes) and len(k) == 32 and 0 < int.from_bytes(k, "big") < N and k not in seen:
            seen.add(k); dd.append(k)
    return dd

# ---------- the transforms (Tyler Akins' rumkin conventions) ----------
ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def keyed_alphabet(key, skip="J", skipto="I"):
    """MakeKeyedAlphabet: key + remaining letters; the skip letter omitted."""
    seen = []; out = []
    for ch in (key + skipto):
        c = ch.upper()
        if c == skip: c = skipto
        if c not in seen and c in ALPHA: seen.append(c); out.append(c)
    for c in ALPHA:
        if c not in seen and c != skip: out.append(c)
    return "".join(out)[:25]

def caesar(text, k):
    r = []
    for ch in text:
        if ch.isalpha():
            b = "A" if ch.isupper() else "a"
            r.append(b + chr((ord(ch) - ord(b) + k) % 26 + ord(b)))
        else: r.append(ch)
    return "".join(r)

def atbash(text):
    return "".join(chr(ord("Z") - (ord(c) - ord("A"))) if c.isupper() else
                   chr(ord("z") - (ord(c) - ord("a"))) if c.islower() else c for c in text)

def affine(text, a, b):
    r = []
    for ch in text:
        if ch.isalpha():
            u = ch.upper(); e = ALPHA[(a * ALPHA.index(u) + b) % 26]
            r.append(e if ch.isupper() else e.lower())
        else: r.append(ch)
    return "".join(r)

def vigenere(text, key, decode=False):
    r = []; k = [ord(c.upper()) - 65 for c in key if c.isalpha()]; i = 0
    for ch in text:
        if ch.isalpha():
            u = ch.upper(); shift = k[i % len(k)]; i += 1
            e = ALPHA[(ALPHA.index(u) - shift) % 26] if decode else ALPHA[(ALPHA.index(u) + shift) % 26]
            r.append(e if ch.isupper() else e.lower())
        else: r.append(ch)
    return "".join(r)

def bifid(text, key, skip="J", skipto="I"):
    square = keyed_alphabet(key, skip, skipto)
    coords = {c: (i // 5, i % 5) for i, c in enumerate(square)}
    clean = [c.upper() for c in text if c.upper() in coords]
    flat = []
    for c in clean: flat.extend(coords[c])
    half = len(flat) // 2
    out = []
    for i in range(0, half * 2, 2):
        out.append(square[flat[i] * 5 + flat[i + 1]])
    return "".join(out)

def unbifid(text, key, skip="J", skipto="I"):
    square = keyed_alphabet(key, skip, skipto)
    coords = {c: (i // 5, i % 5) for i, c in enumerate(square)}
    flat = []
    for c in text:
        if c.upper() in coords: flat.extend(coords[c.upper()])
    half = len(flat) // 2
    rows, cols = flat[:half], flat[half:]
    return "".join(square[r * 5 + c] for r, c in zip(rows, cols))

def railfence(text, rails):
    if rails < 2: return text
    pat = list(range(rails)) + list(range(rails - 2, 0, -1))
    out = [""] * rails
    for i, ch in enumerate(text): out[pat[i % len(pat)]] += ch
    return "".join(out)

def coltrans(text, key):
    n = len(key); cols = [""] * n
    for i, ch in enumerate(text): cols[i % n] += ch
    return "".join(cols[k] for k in sorted(range(n), key=lambda i: key[i]))

def morse_encode(text):
    M = {"A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.", "G": "--.",
         "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..", "M": "--", "N": "-.",
         "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-", "U": "..-",
         "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--", "Z": "--..", "0": "-----",
         "1": ".----", "2": "..---", "3": "...--", "4": "....-", "5": ".....", "6": "-....",
         "7": "--...", "8": "---..", "9": "----.", ".": ".-.-.-", "/": "-..-."}
    return " ".join(M.get(c, "") for c in text.upper() if c in M)

def a1z26(text):
    return " ".join(str(ALPHA.index(c) + 1) for c in text.upper() if c.isalpha())

def letternumbers(text):
    return "".join(f"{ALPHA.index(c):02d}" for c in text.upper() if c.isalpha())

def ebcdic_conv(text):
    """The scwf ebcdic.js table (toptip.ca): ASCII char -> 2-hex EBCDIC."""
    ascii_list = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .<(+|!$*);-,%_>?:#@'=\"")
    ebcdic_list = ["81","82","83","84","85","86","87","88","89","91","92","93","94","95","96","97","98","99",
                   "A2","A3","A4","A5","A6","A7","A8","A9","C1","C2","C3","C4","C5","C6","C7","C8","C9",
                   "D1","D2","D3","D4","D5","D6","D7","D8","D9","E2","E3","E4","E5","E6","E7","E8","E9",
                   "F0","F1","F2","F3","F4","F5","F6","F7","F8","F9","40","4B","4C","4D","4E","4F",
                   "5A","5B","5C","5D","5E","5F","6A","6B","6C","6D","6E","6F","7A","7B","7C","7D","7E","7F"]
    m = dict(zip(ascii_list, ebcdic_list))
    return "".join(m.get(c.upper(), "") for c in text)

def xor_hex(text, key):
    kb = key.encode()
    return "".join(f"{ord(c) ^ kb[i % len(kb)]:02x}" for i, c in enumerate(text))

def baconian(text):
    """a/b binary -> letters (the Baconian reading of a binary stream)."""
    bits = "".join("0" if c.lower() in "a" else "1" for c in text if c.lower() in "ab")
    out = []
    for i in range(0, len(bits) - 4, 5):
        out.append(ALPHA[int(bits[i:i+5], 2)])
    return "".join(out)

def rot13(text): return caesar(text, 13)

def skip_every(text, n):
    return text[::n]


# ---------- the vocabulary modules (keymaker / base58 / lsb / weirdcrypto / hash) ----------
B58_ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
def b58_decode(s):
    n = 0
    for c in s:
        if c not in B58_ALPHABET: return None
        n = n * 58 + B58_ALPHABET.index(c)
    b = n.to_bytes((n.bit_length() + 7) // 8 or 1, "big")
    pad = 0
    for c in s:
        if c == "1": pad += 1
        else: break
    return b"\x00" * pad + b

def b58_encode(b):
    n = int.from_bytes(b, "big"); s = ""
    while n: n, r = divmod(n, 58); s = B58_ALPHABET[r] + s
    for c in b:
        if c == 0: s = "1" + s
        else: break
    return s or "1"

def keyed_variants(kw):
    """keymaker.js's four checkbox variants around MakeKeyedAlphabet."""
    outs = {"plain": keyed_alphabet(kw)}
    rev = kw[::-1]
    li = keyed_alphabet(rev)[::-1]                       # last-instance
    outs["lastinstance"] = li
    outs["revkey"] = keyed_alphabet(rev)
    outs["revalpha"] = keyed_alphabet(kw)[::-1]
    return outs

def lsb_bits(text, mask):
    masklen = mask.bit_length()
    bits = "".join(format(ord(c) & mask, "0%db" % masklen) for c in text)
    return bits

def weird_decode(text, keystr):
    """base64-decode with a custom alphabet (WeirdCrypto.calcDecodeGetResult)."""
    std = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
    tr = str.maketrans(keystr[:64], std[:64])
    s = text.translate(tr).rstrip("=")
    pad = (-len(s)) % 4
    try:
        return base64.b64decode(s + "=" * pad)
    except Exception:
        return None

def weird_encode(b, keystr):
    std = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
    tr = str.maketrans(std[:64], keystr[:64])
    return base64.b64encode(b).decode().translate(tr)

WEIRD_KEYS = {
    "Megan35": "3GHIJKLMNOPQRSTUb=cdefghijklmnopWXYZ/12+406789VaqrstuvwxyzABCDEF5",
    "Tripo5": "ghijopE+G78lmnIJQRXY=abcS/UVWdefABCs456tDqruvNOPwx2KLyz01M3Hk9ZFT",
    "Atom128": "/128GhIoPQROSTeUbADfgHijKLM+n0pFWXY456xyzB7=39VaqrstJklmNuZvwcdEC",
    "Gila7": "7ZSTJK+W=cVtBCasyf0gzA8uvwDEq3XH/1RMNOILPQU4klm65YbdeFrx2hij9nopG",
    "Hazz15": "HNO4klm6ij9n+J2hyf0gzA8uvwDEq3X1Q7ZKeFrWcVTts/MRGYbdxSo=ILaUpPBC5",
    "Esab46": "ABCDqrs456tuvNOPwxyz012KLM3789=+QRSTUVWXYZabcdefghijklmnopEFGHIJ/",
    "Tigo3fx": "FrsxyzA8VtuvwDEqWZ/1+4klm67=cBCa5Ybdef0g2hij9nopMNO3GHIRSTJKLPQUX",
    "Feron74": "75XYTabcS/UVWdefADqr6RuvN8PBCsQtwx2KLyz+OM3Hk9ghi01ZFlmnjopE=GIJ4",
    "Zong22": "ZKj9n+yf0wDVX1s/5YbdxSo=ILaUpPBCHg8uvNO4klm6iJGhQ7eFrWczAMEq3RTt2",
}

def test_key_bytes(b, label):
    """bytes -> the key battery (raw32 / sha256 / first-last-32 readings)."""
    if not b: return
    test_key(hashlib.sha256(b).digest(), label + "/sha256")
    if len(b) == 32: test_key(b, label + "/raw32")
    if len(b) > 32:
        test_key(b[:32], label + "/first32")
        test_key(b[-32:], label + "/last32")


def baudot_encode(text):
    B = {"A":"00011","B":"11001","C":"01110","D":"01001","E":"00001","F":"01101","G":"11010",
         "H":"10100","I":"00110","J":"01011","K":"01111","L":"10010","M":"11100","N":"01100",
         "O":"11000","P":"10110","Q":"10111","R":"01010","S":"00101","T":"10000","U":"00111",
         "V":"11110","W":"10011","X":"11101","Y":"10101","Z":"10001"}
    return " ".join(B[c] for c in text.upper() if c in B)

def romannumerals(text):
    R = {1:"I",4:"IV",5:"V",9:"IX",10:"X",40:"XL",50:"L",90:"XC",100:"C",400:"CD",500:"D",900:"CM",1000:"M"}
    out = []
    for c in text.upper():
        if c.isalpha():
            n = ALPHA.index(c) + 1; s = ""
            for v in sorted(R, reverse=True):
                while n >= v: s += R[v]; n -= v
            out.append(s)
    return " ".join(out)

def playfair(text, key):
    kw = ""
    for c in key.upper():
        if c.isalpha() and c not in kw and c != "J": kw += c
    square = kw + "".join(c for c in ALPHA if c != "J" and c not in kw)
    clean = []
    for c in text.upper():
        if c == "J": c = "I"
        if c in square: clean.append(c)
    out = []
    for i in range(0, len(clean) - 1, 2):
        a, b = clean[i], clean[i+1]
        if a == b: b = "X"
        ra, ca = divmod(square.index(a), 5); rb, cb = divmod(square.index(b), 5)
        if ra == rb: out += [square[ra*5 + (ca+1)%5], square[rb*5 + (cb+1)%5]]
        elif ca == cb: out += [square[((ra+1)%5)*5 + ca], square[((rb+1)%5)*5 + cb]]
        else: out += [square[ra*5 + cb], square[rb*5 + ca]]
    if len(clean) % 2: out.append(clean[-1])
    return "".join(out)

# ---------- the run ----------
def main():
    HERE = os.path.dirname(os.path.abspath(__file__))
    parts_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "AppleLamps-puzle", "derived", "salphaseion_parts.json")
    parts = json.load(open(parts_path))
    objp = os.path.join(HERE, "..", "wordlists", "gsmg", "obj256.txt")
    obj = open(objp).read().strip() if os.path.exists(objp) else None
    s570, s91 = parts["S570"].upper(), parts["S91"].upper()
    architect = None
    ap = os.path.join(HERE, "..", "wordlists", "gsmg", "matrix_architect_scene_through_choice_words.txt")
    if os.path.exists(ap):
        body = "".join(l for l in open(ap) if not l.startswith("#"))
        architect = "".join(c for c in body.upper() if c.isalpha())
    url = "gsmg.io/theseedisplanted"
    toks = ["matrixsumlist", "enter", "lastwordsbeforearchichoice", "thispassword",
            "yourlastcommand", "secondanswer", "shabefanstoo", "HASHTHETEXT", "theseedisplanted"]
    digits149 = ("1516594312197240916917121375895181314154313141242815419131218121943"
                 "3121171617137149110916631213131281491109166131412199114371612126021"
                 "664313711154112")

    inputs = {"url": url, "tokens": " ".join(toks), "tokens-joined": "".join(toks),
              "s570": s570, "s91": s91, "digits149": digits149}
    if obj: inputs["obj256"] = obj
    if architect: inputs["architect"] = architect
    global INPUT_CACHE
    INPUT_CACHE = {k: v.encode() for k, v in inputs.items()}

    keys = ["THEMATRIXHASYOU", "causality", "keymaker", "DBIFHCEG", "dbifhceg",
            "matrixsumlist", "GSMG", "white rabbit".replace(" ", ""), "rabbit"]

    for iname, text in inputs.items():
        L = len(text)
        # identity + simple
        test_output(text, f"{iname}/identity")
        test_output(text[::-1], f"{iname}/reverse")
        test_output(text.lower(), f"{iname}/lower")
        test_output(text.replace(" ", ""), f"{iname}/nospace")
        # caesar / rot13 / atbash
        for k in list(range(1, 26)):
            test_output(caesar(text, k), f"{iname}/caesar{k}")
        test_output(rot13(text), f"{iname}/rot13")
        test_output(atbash(text), f"{iname}/atbash")
        # affine (the 12 invertible a values x b)
        for a in (1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25):
            for b in (0, 1, 5, 13):
                test_output(affine(text, a, b), f"{iname}/affine{a},{b}")
        # vigenere with the puzzle keys (both directions)
        for k in keys:
            test_output(vigenere(text, k), f"{iname}/vig-{k}")
            test_output(vigenere(text, k, decode=True), f"{iname}/unvig-{k}")
        # bifid / unbifid with the keyed squares
        for k in ("DBIFHCEG", "keymaker", "matrixsumlist", "GSMG"):
            if L <= 1200:
                test_output(bifid(text, k), f"{iname}/bifid-{k}")
                test_output(unbifid(text, k), f"{iname}/unbifid-{k}")
        # railfence
        for r in (2, 3, 4, 5, 6, 7, 8):
            if L <= 2000: test_output(railfence(text, r), f"{iname}/rail{r}")
        # columnar
        for k in ("GSMG", "KEY", "MATRIX", "RABBIT"):
            if L <= 2000: test_output(coltrans(text, k), f"{iname}/col-{k}")
        # morse / a1z26 / letternumbers / ebcdic
        if L <= 600:
            test_output(morse_encode(text), f"{iname}/morse")
            test_output(a1z26(text), f"{iname}/a1z26")
            test_output(letternumbers(text), f"{iname}/letnum")
            test_output(ebcdic_conv(text), f"{iname}/ebcdic")
        # xor with the keys
        for k in ("GSMG", "keymaker", "THEMATRIXHASYOU", "42"):
            test_output(xor_hex(text, k), f"{iname}/xor-{k}")
        # skip
        for n in (2, 3, 5, 7):
            test_output(skip_every(text, n), f"{iname}/skip{n}")

        # --- base64 / baudot / romannumerals / playfair (default conventions)
        if L <= 1200:
            test_output(base64.b64encode(text.encode()).decode(), f"{iname}/b64enc")
            if re.fullmatch(r"[A-Za-z0-9+/=]+", text):
                try:
                    db = base64.b64decode(text + "=" * ((-len(text.rstrip("="))) % 4))
                    test_key_bytes(db, f"{iname}/b64dec")
                    test_output(db.decode("latin-1"), f"{iname}/b64dec")
                except Exception: pass
            test_output(baudot_encode(text), f"{iname}/baudot")
            test_output(romannumerals(text), f"{iname}/roman")
            for k in ("THEMATRIXHASYOU", "keymaker", "GSMG", "DBIFHCEG"):
                test_output(playfair(text, k), f"{iname}/playfair-{k}")
        # --- keymaker: the keyed-alphabet variants of every vocabulary key
        for k in keys:
            for vname, vout in keyed_variants(k).items():
                test_output(vout, f"{iname}/keymaker-{k}-{vname}")
        # --- base58: decode Base58-valid inputs (obj256!), encode digests
        if text and all(c in B58_ALPHABET for c in text):
            b = b58_decode(text)
            if b: test_key_bytes(b, f"{iname}/b58dec")
            test_output(b58_decode(text).hex() if b else "", f"{iname}/b58dec-hex")
        for k in keys:
            test_output(b58_encode(hashlib.sha256(text.encode()).digest()), f"{iname}/b58enc-sha-{k}")
        test_output(b58_encode(hashlib.sha256(text.encode()).digest()), f"{iname}/b58enc-sha")
        # --- lsb: the four mask steps over the raw text
        for mask in (1, 2, 3, 4):
            bits = lsb_bits(text, mask)
            for off in (0,):
                bl = bits[off:]
                bl += "0" * ((8 - len(bl) % 8) % 8)
                b = bytes(int(bl[i:i+8], 2) for i in range(0, len(bl), 8))
                test_key_bytes(b, f"{iname}/lsb{mask}")
                test_output(b.hex(), f"{iname}/lsb{mask}-hex")
                test_output("".join(chr(int(bl[i:i+8], 2)) for i in range(0, len(bl), 8)), f"{iname}/lsb{mask}-chr")
        # --- weirdcrypto: the nine custom-b64 alphabets, decode on b64-ish, encode on raw
        if re.fullmatch(r"[A-Za-z0-9+/=]+", text) and len(text) >= 16:
            for wname, wkey in WEIRD_KEYS.items():
                wb = weird_decode(text, wkey)
                if wb:
                    test_key_bytes(wb, f"{iname}/weird-{wname}-dec")
                    test_output(wb.decode("latin-1"), f"{iname}/weird-{wname}-dec")
        for wname, wkey in WEIRD_KEYS.items():
            test_output(weird_encode(text.encode()[:64], wkey), f"{iname}/weird-{wname}-enc")
        # --- hash: md5/sha1 hex forms as passwords
        test_output(hashlib.md5(text.encode()).hexdigest(), f"{iname}/md5hex")
        test_output(hashlib.sha1(text.encode()).hexdigest(), f"{iname}/sha1hex")
        # baconian on a/b-containing outputs
        if set(text.lower()) <= set("ab"):
            test_output(baconian(text), f"{iname}/baconian")

    print(f"\nMENU EXHAUSTION: {STATS['decryptions']} decryptions, "
          f"{STATS['paddings']} valid paddings, {STATS['keys']} key tests, "
          f"{STATS['hits']} matches")

if __name__ == "__main__":
    main()
