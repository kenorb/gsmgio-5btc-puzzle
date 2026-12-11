#!/usr/bin/env python3
"""Battery: recover the /n signature over alternative message constructions.

The standard Bitcoin signed-message digest fails all 8 recid combos, so try
the alternative constructions (plain sha256d, single sha256, the hex-string
forms, no-varint magic) x all 8 recid/pubkey-format combos.
"""
import base64
import hashlib

from coincurve import PublicKey

SIG = "H3SWD18mRLJwsl/zSRumFYeBZE1vZgqF4Fv2NlRhDppKawUJfRqEaX1Z36EWIEXzbcSh8A7T6L8rWYhOU71Aw8w="
MAGIC = b"\x18Bitcoin Signed Message:\n"
MSG = b"funds@gsmg.io"
HEXSP = b"66 75 6E 64 73 40 67 73 6D 67 2E 69 6F"
HEXNS = b"66756e647340676d672e696f"


def sha256d(b):
    return hashlib.sha256(hashlib.sha256(b).digest()).digest()


def b58check(data):
    alphabet = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    n = int.from_bytes(data, "big")
    out = []
    while n:
        n, r = divmod(n, 58)
        out.append(alphabet[r])
    pad = len(data) - len(data.lstrip(b"\x00"))
    return "1" * pad + "".join(reversed(out))


def main():
    raw = base64.b64decode(SIG)
    candidates = {
        "standard magic+varint sha256d": sha256d(MAGIC + bytes([len(MSG)]) + MSG),
        "magic+varint sha256 once": hashlib.sha256(MAGIC + bytes([len(MSG)]) + MSG).digest(),
        "magic no-varint sha256d": sha256d(MAGIC + MSG),
        "plain msg sha256d": sha256d(MSG),
        "plain msg sha256": hashlib.sha256(MSG).digest(),
        "hex-spaced sha256d": sha256d(HEXSP),
        "hex-spaced sha256": hashlib.sha256(HEXSP).digest(),
        "hex-nospace sha256d": sha256d(HEXNS),
        "hex-nospace sha256": hashlib.sha256(HEXNS).digest(),
        "magic+varint+hex-spaced sha256d": sha256d(MAGIC + bytes([len(HEXSP)]) + HEXSP),
    }
    hits = 0
    for name, digest in candidates.items():
        for recid in range(4):
            for comp in (True, False):
                header = (31 if comp else 27) + recid
                sig65 = bytes([header]) + raw[1:]
                try:
                    pub = PublicKey.from_signature_and_message(sig65, digest, hasher=None)
                except Exception:
                    continue
                pk = pub.format(compressed=comp)
                h160 = hashlib.new("ripemd160", hashlib.sha256(pk).digest()).digest()
                addr = b58check(b"\x00" + h160)
                hits += 1
                label = "c" if comp else "u"
                print(f"HIT {name} header={header} {label}: {addr}")
                print(f"  pubkey: {pk.hex()}")
    print(f"battery done, {hits} hit(s)")


if __name__ == "__main__":
    main()
