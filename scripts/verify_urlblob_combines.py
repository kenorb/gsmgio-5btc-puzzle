#!/usr/bin/env python3
"""The urlblob combine battery (Tier-1 #2, 2026-12-10).

The urlblob (gsmg.io/53616c7465645f5f74c974e3..., the fourth blob) opens with
the raw 32-byte SHA-256 digest of the hash-URL c1780cbb... (EVP-MD5, 95 bytes,
entropy 6.35 — the "half"-plaintext signature). This script runs its plaintext
through the pairwise combine classes against the chain objects (Chain1, Chain2,
the cosmic plaintext) and tests every reading against the 13 puzzle-owned
addresses, plus every combine as a password for all four blobs (both KDFs).

Objects reconstructed from the verified recipes (VERIFICATION.md §3/§15):
  Chain1  = dec(SALPH, five tokens raw, MD5)        -> 79 B
  Chain2  = dec(P32TRAILING, WIF(Chain1[:32]), MD5) -> 79 B
  Cosmic  = dec(COSMIC, XOR of 7 token digests, MD5)-> 1327 B
  U95     = dec(URLBLOB, raw32(sha256(hash-URL)), MD5) -> 95 B
chain4 (1151 B) is the #128 claimant's stored artifact; its source blob is not
in the four-blob set, so its blocks are out of scope here.
"""
import base64, binascii, hashlib, os, sys
from Crypto.Cipher import AES
import coincurve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from verify_chain import SMALL_BLOB, B322_BLOB, COSMIC_BLOB, TOKENS5, TOKENS7
# URLBLOB canonical bytes (== the 2026-01-05 CDX path, == tools/gsmg/data.py):
URLBLOB_B64 = (
    "U2FsdGVkX190yXTj+S5ktZ9+oipQ3LDUKJ0XbUzp26f5mmlbjQeXtcd5HmWo0raK"
    "WHn10xrl6KJjUgXeMbhRz0OyU09YdlaW08KgH386QfcoT7vMg2UXy/e6YTxDqRnZ"
    "3GaeSCS6umpcrrd9/D4GBw=="
)

BLOBS = {
 "SALPH": SMALL_BLOB,
 "P32TRAILING": B322_BLOB,
 "URLBLOB": URLBLOB_B64,
 "COSMIC": COSMIC_BLOB,
}
BLOBS = {k: base64.b64decode("".join(v.split())) for k, v in BLOBS.items()}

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

def evp(pw, salt, kdf):
    if isinstance(pw, str): pw = pw.encode()
    d = b""; prev = b""
    while len(d) < 48:
        x = hashlib.md5() if kdf == "md5" else hashlib.sha256()
        x.update(prev + pw + salt); prev = x.digest(); d += prev
    return d[:32], d[32:48]

def dec(blob, pw, kdf):
    key, iv = evp(pw, blob[8:16], kdf)
    pt = AES.new(key, AES.MODE_CBC, iv).decrypt(blob[16:])
    p = pt[-1]
    if 1 <= p <= 16 and pt[-p:] == bytes([p]) * p: return pt[:-p], True
    return pt, False

def b58check(payload):
    v = payload + hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    n = int.from_bytes(v, "big"); s = ""
    a = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    while n: n, r = divmod(n, 58); s = a[r] + s
    pad = len(v) - len(v.lstrip(b"\x00"))
    return "1" * pad + s

def p2pkh(k32, compressed=True):
    pub = coincurve.PrivateKey(k32).public_key.format(compressed)
    h = hashlib.new("ripemd160", hashlib.sha256(pub).digest()).digest()
    payload = b"\x00" + h
    chk = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    return b58check(payload + chk)

STATS = {"combines": 0, "decryptions": 0, "paddings": 0, "keys": 0, "hits": 0}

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
    seen, dd = set(), []
    for k in out:
        if isinstance(k, bytes) and len(k) == 32 and 0 < int.from_bytes(k, "big") < N and k not in seen:
            seen.add(k); dd.append(k)
    return dd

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

def test_bytes(b, label):
    """bytes -> the full reading battery."""
    if not b: return
    for k in readings(b): test_key(k, label)

def test_as_password(b, label):
    """bytes as an OpenSSL password for all four blobs, both KDFs."""
    if not b: return
    for pwb in (b[:128], hashlib.sha256(b).hexdigest().encode()):
        for bname, blob in BLOBS.items():
            for kdf in ("md5", "sha256"):
                STATS["decryptions"] += 1
                pt, ok = dec(blob, pwb, kdf)
                if ok:
                    STATS["paddings"] += 1
                    print(f"    PAD-OK: {label} pw={pwb[:16]!r} -> {bname}/{kdf} ({len(pt)}B)")
                    for k in readings(pt): test_key(k, f"{label}->{bname}")

def main():
    # --- reconstruct the four objects from the verified recipes
    c1, ok1 = dec(BLOBS["SALPH"], TOKENS5, "md5")
    assert ok1 and len(c1) == 79, "Chain1 recipe failed"
    wif = b58check(b"\x80" + c1[:32])  # uncompressed WIF: no 0x01 suffix (verify_chain.py convention)
    c2, ok2 = dec(BLOBS["P32TRAILING"], wif.encode(), "md5")
    assert ok2 and len(c2) == 79, "Chain2 recipe failed"
    x = bytes(32)
    for tb in TOKENS7:
        x = bytes(a ^ b for a, b in zip(x, hashlib.sha256(tb).digest()))
    cx, okc = dec(BLOBS["COSMIC"], x, "md5")
    assert okc and len(cx) == 1327, "cosmic recipe failed"
    h = "c1780cbbaa105784949cd6a2924e1f51a947b4258a0655defd0cd2e6f6544046"
    u95, oku = dec(BLOBS["URLBLOB"], binascii.unhexlify(h), "md5")
    assert oku and len(u95) == 95, "urlblob recipe failed"
    print(f"objects: Chain1={len(c1)}B Chain2={len(c2)}B Cosmic={len(cx)}B U95={len(u95)}B (all pad-ok)")

    # --- the combine classes
    objs = {"U95": u95, "C1": c1, "C2": c2, "CX95a": cx[:95], "CX95b": cx[-95:]}
    names = list(objs)
    # 1) every object alone (the baseline battery)
    for n in names:
        STATS["combines"] += 1
        test_bytes(objs[n], f"{n}/alone")
        test_as_password(objs[n], f"{n}/alone")
    # 2) pairwise XOR (min-length)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = objs[names[i]], objs[names[j]]
            m = min(len(a), len(b))
            x = bytes(p ^ q for p, q in zip(a, b))
            STATS["combines"] += 1
            test_bytes(x, f"{names[i]}^{names[j]}")
            test_as_password(x, f"{names[i]}^{names[j]}")
    # 3) the triple XOR
    x3 = bytes(a ^ b ^ c for a, b, c in zip(u95, c1, c2))
    STATS["combines"] += 1
    test_bytes(x3, "U95^C1^C2"); test_as_password(x3, "U95^C1^C2")
    # 4) concatenations (both orders, full and 32-byte heads)
    objs["C1[:32]"] = c1[:32]; objs["C2[:32]"] = c2[:32]
    pairs = [("U95", "C1"), ("C1", "U95"), ("U95", "C2"), ("C2", "U95"),
             ("U95", "CX95a"), ("CX95a", "U95"), ("U95", "CX95b"), ("CX95b", "U95"),
             ("C1", "C2"), ("C2", "C1"), ("C1[:32]", "U95"), ("U95", "C1[:32]"),
             ("C2[:32]", "U95"), ("U95", "C2[:32]")]
    for pr in pairs:
        a, b = objs[pr[0]], objs[pr[1]]
        cat = a + b
        STATS["combines"] += 1
        test_bytes(cat, f"{pr[0]}+{pr[1]}")
        test_as_password(cat, f"{pr[0]}+{pr[1]}")
        test_key(hashlib.sha256(cat).digest(), f"sha256({pr[0]}+{pr[1]})")
    # 5) sha256 of the XORs
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = objs[names[i]], objs[names[j]]
            m = min(len(a), len(b))
            x = bytes(p ^ q for p, q in zip(a[:m], b[:m]))
            test_key(hashlib.sha256(x).digest(), f"sha256({names[i]}^{names[j]})")
    # 6) the urlblob password's own digest-space: U95's halves as keys
    for cut, lab in ((u95[:48], "U95[:48]"), (u95[47:], "U95[47:]")):
        STATS["combines"] += 1
        test_bytes(cut, lab); test_as_password(cut, lab)

    print(f"\nURLBLOB COMBINES: {STATS['combines']} combines, {STATS['decryptions']} decryptions, "
          f"{STATS['paddings']} valid paddings, {STATS['keys']} key tests, {STATS['hits']} matches")

if __name__ == "__main__":
    main()
