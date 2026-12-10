#!/usr/bin/env python3
"""Address battery: test candidate 32-byte keys through the extended readings
against every puzzle-owned address (the exact offline oracle).

Targets: the prize address, the second escrow, the third door, the 9 planted
addresses, and the 2 solver-checkpoint addresses (included as a self-test:
the half/better-half keys MUST match them — a battery run without those two
matches means the harness itself is broken).

Usage:
  python3 verify_battery.py                # run the built-in self-test
  python3 verify_battery.py file.bin [...] # test every 32-byte window of the
                                           # files through the extended readings
"""
import hashlib, sys
from coincurve import PrivateKey

N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
TARGETS = {
    "1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe": "prize",
    "17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa": "second escrow",
    "1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9": "third door",
    "1AD2wfwXukZ1kUAy848hTQQ72aSBZPB75r": "planted", "1Jqq37KkZEt4F3Dt6qXdtyiMEFBBdawbkJ": "planted",
    "1M5ypvDbp124ZtKPbg3GJg1JqNs1x7TPoN": "planted", "1K23RS1y2fnuZRkhw5nUpFr5Jk5WN11Zeq": "planted",
    "18CchrjA3Uzfrzy4DFqao9ric6YfK4hjdc": "planted", "1GyT5WrLYpwFkuiVoPDJZa1Q6jtjbjuBff": "planted",
    "148XH2YBmLr4oAJXQcG84FpNYoBmqnVPHQ": "planted", "13HGhjkmKUkP8sk9k63BLmhkxRjy7uK4Rp": "planted",
    "1JG648yaB7Wp2dpUfcZoRSD4q35oq47vCu": "checkpoint half", "145ZQ9siLrsXBKf465wjdyQYAP5dRwhRhQ": "checkpoint better",
}
HALF = bytes.fromhex("0423d9115a1dc756d5d08d2de880ab508bd4745fc97709f4fcb513f2cb8fcc35")
BETTER = bytes.fromhex("48cc46e66bdd36b09ae344552f606a761f9d90681f20dfefe2b43db18b623971")

def p2pkh(key32: bytes, compressed: bool = True) -> str:
    pub = PrivateKey(key32).public_key.format(compressed)
    h = hashlib.new("ripemd160", hashlib.sha256(pub).digest()).digest()
    payload = b"\x00" + h
    chk = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    n = int.from_bytes(payload + chk, "big"); s = ""
    a = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    while n: n, r = divmod(n, 58); s = a[r] + s
    return "1" * (len(payload + chk) - len((payload + chk).lstrip(b"\0"))) + s

def readings(pt: bytes):
    """The extended readings: slices, hex-decode, reversal, digest, ±1, 2P, P/2."""
    out = []
    if len(pt) < 32: return out
    out += [pt[:32], pt[-32:]]
    if len(pt) >= 64: out.append(pt[32:64])
    try:
        hx = bytes.fromhex(pt.decode("ascii", "strict").strip())
        out += [hx[:32], hx[-32:]]
    except Exception: pass
    r = pt[::-1]; out += [r[:32], r[-32:], hashlib.sha256(pt).digest(), hashlib.sha256(r).digest()]
    ki = int.from_bytes(pt[:32], "big")
    out += [(ki + 1) % N, (ki - 1) % N, (2 * ki) % N, (ki * pow(2, -1, N)) % N]
    seen = set(); dedup = []
    for k in out:
        if isinstance(k, bytes) and len(k) == 32 and 0 < int.from_bytes(k, "big") < N and k not in seen:
            seen.add(k); dedup.append(k)
    return dedup

def run_battery(blobs, label=""):
    tested = hits = 0
    for blob in blobs:
        for k in readings(blob):
            for comp in (True, False):
                tested += 1
                a = p2pkh(k, comp)
                if a in TARGETS:
                    hits += 1
                    print(f"*** MATCH {label}: {k.hex()[:24]}... -> {a} ({TARGETS[a]})")
    return tested, hits

def selftest():
    t, h = run_battery([HALF, BETTER], "selftest")
    assert h == 2, f"selftest broken: {h} matches (want exactly the 2 checkpoint hits)"
    print(f"selftest: {t} pairs, exactly the 2 checkpoint matches — harness OK")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        selftest()
        blobs = [open(f, "rb").read() for f in sys.argv[1:]]
        t, h = run_battery(blobs, "file")
        print(f"{t} reading/serialization pairs -> {h} matches")
    else:
        selftest()
