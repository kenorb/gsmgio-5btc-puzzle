#!/usr/bin/env python3
"""S6 replay, batch 3: the top uncovered generation families from the
filter-bug inventory (2026-12-11).

Families:
  F1  creator element-list orderings (six elements, variants, permutations
      2..6, extra-token prefix/suffix, numeric substitution)
  F2  seven-intertwined-passwords sum/XOR (digests of the seven stage strings,
      all subsets, XOR or sum mod curve-n -> privkey + hex password)
  F3  cipher-length axis (the fixed password catalogue under AES-128/192-CBC;
      every prior batch fixed AES-256)
  F4  non-concat assemblies (XOR-of-digests, sha256(XOR), sha256d(concat),
      direct 32-byte key, IV variants)

Every candidate: 3 blobs x 2 KDFs; every valid padding -> the standard
readings -> the 13 puzzle-owned addresses.
"""
import os
import base64
import hashlib
import itertools
import sys

from Crypto.Cipher import AES

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oracle import decrypt_blob, readings, priv_to_address  # noqa: E402
from verify_chain import SMALL_BLOB, B322_BLOB, COSMIC_BLOB  # noqa: E402

BLOBS = {"SMALL": SMALL_BLOB, "B322": B322_BLOB, "COSMIC": COSMIC_BLOB}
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

N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def check_key(key_bytes, tag):
    if len(key_bytes) != 32:
        return False
    try:
        addr, _ = priv_to_address(key_bytes)
    except Exception:
        return False
    if addr in TARGETS:
        print(f"*** MATCH [{tag}] {addr} priv {key_bytes.hex()}")
        return True
    return False


def test_password(pw, tag, stats):
    stats["cands"] += 1
    for bname, blob in BLOBS.items():
        for digest in KDFS:
            plain = decrypt_blob(blob, pw, digest)
            if plain is None:
                continue
            stats["pads"] += 1
            for rname, key in readings(plain):
                stats["readings"] += 1
                if check_key(key, f"{tag}|{bname}/{digest}/{rname}"):
                    stats["hits"] += 1


def test_direct_key(key32, tag, stats):
    stats["direct"] += 1
    check_key(key32, tag + "|direct")


def f1_candidates():
    elements = [
        ["yellow", "15", "9"],
        ["blue", "9", "15"],
        ["primes", "41", "17", "41417"],
        ["matrixsumlist"],
        ["lastwordsbeforearchichoicethispassword"],
        ["yinyang", "yingyang", "yinyangyang"],
    ]
    extras = ["", "enter", "thispassword", "yourlastcommand", "secondanswer",
              "causality", "enterthispassword"]
    seen = set()
    for r in range(2, 7):
        for perm in itertools.permutations(range(6), r):
            for combo in itertools.product(*[elements[i] for i in perm]):
                base = "".join(combo)
                for extra in extras:
                    for cand in ((base + extra, extra + base) if extra else (base,)):
                        if cand not in seen:
                            seen.add(cand)
                            yield cand, "F1:" + cand[:48]


def f2_candidates():
    strings = [
        "gsmg.io/theseedisplanted",
        "theflowerblossomsthroughwhatseemstobeaconcretesurface",
        "choiceisanillusioncreatedbetweenthosewithpowerandthosewithoutaveryspecialdessertiwroteitmyself",
        "causality",
        "jacquefresco",
        "thematrixhasyou",
        "GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe",
    ]
    digests = [hashlib.sha256(s.encode()).digest() for s in strings]
    for r in range(2, 8):
        for sub in itertools.combinations(range(7), r):
            x = 0
            for i in sub:
                x ^= int.from_bytes(digests[i], "big")
            yield x, f"F2:xor{sub}"
            v = sum(int.from_bytes(digests[i], "big") for i in sub) % N
            yield v, f"F2:sum{sub}"


def f3_passwords():
    return [
        "matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist",
        "theflowerblossomsthroughwhatseemstobeaconcretesurface",
        "jacquefrescogiveitjustonesecondheisenbergsuncertaintyprinciple",
        "halfandbetterhalf",
        "salvation",
        "HASHTHETEXT",
    ]


def evp_key_iv(password, salt, key_len, iv_len, digest):
    d = b""
    prev = b""
    while len(d) < key_len + iv_len:
        prev = hashlib.new(digest, prev + password + salt).digest()
        d += prev
    return d[:key_len], d[key_len:key_len + iv_len]


def test_cipher_lengths(pw, tag, stats):
    for blob in BLOBS.values():
        raw = base64.b64decode(blob)
        salt, ct = raw[8:16], raw[16:]
        for key_len in (16, 24):
            for digest in KDFS:
                key, iv = evp_key_iv(pw.encode(), salt, key_len, 16, digest)
                plain = AES.new(key, AES.MODE_CBC, iv).decrypt(ct)
                pad = plain[-1]
                if 1 <= pad <= 16 and plain[-pad:] == bytes([pad]) * pad:
                    stats["pads"] += 1
                    for rname, key in readings(plain):
                        stats["readings"] += 1
                        if check_key(key, f"{tag}|AES{key_len*8}/{digest}/{rname}"):
                            stats["hits"] += 1


def f4_candidates():
    ingredient_sets = {
        "ybp": ["yellowblueprimes", "yellow15blue9primes", "yellow9blue15primes",
                "yellowblueprimes41"],
        "mx": ["matrixsumlist", "matrixsumlistenter", "thematrixhasyou"],
        "lw": ["lastwordsbeforearchichoicethispassword", "lastwordsbeforearchichoice",
               "yourlastcommand"],
        "yy": ["yinyang", "yingyang", "causality"],
    }
    seen = set()
    for a in ingredient_sets["ybp"]:
        for b in ingredient_sets["mx"]:
            for c in ingredient_sets["lw"]:
                for d in ingredient_sets["yy"]:
                    parts = [a, b, c, d]
                    digests = [hashlib.sha256(p.encode()).digest() for p in parts]
                    x = 0
                    for g in digests:
                        x ^= int.from_bytes(g, "big")
                    xorb = x.to_bytes(32, "big")
                    conc = "".join(parts).encode()
                    forms = {
                        "xor4": xorb,
                        "sha256xor4": hashlib.sha256(xorb).digest(),
                        "sha256dconc": hashlib.sha256(hashlib.sha256(conc).digest()).digest(),
                        "sha256conc": hashlib.sha256(conc).digest(),
                    }
                    for fname, key32 in forms.items():
                        tag = f"F4:{fname}:{a[:12]}+{b[:12]}+{c[:12]}+{d[:12]}"
                        if tag not in seen:
                            seen.add(tag)
                            yield key32, tag


def main():
    stats = {"cands": 0, "pads": 0, "readings": 0, "hits": 0, "direct": 0}

    ctrl = decrypt_blob(SMALL_BLOB,
                        "matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist",
                        "md5")
    assert ctrl is not None and len(ctrl) == 79, "witness control FAILED"
    print(f"witness control OK (Chain1 opens SMALL, {len(ctrl)} B)")

    print("== F1 creator element orderings ==")
    for cand, tag in f1_candidates():
        test_password(cand, tag, stats)
    print(f"  after F1: {stats}")

    print("== F2 seven-passwords sum/XOR ==")
    for v, tag in f2_candidates():
        test_direct_key(v.to_bytes(32, "big"), tag, stats)
        test_password(f"{v:064x}", tag + "|hexpw", stats)
    print(f"  after F2: {stats}")

    print("== F3 cipher-length axis ==")
    for pw in f3_passwords():
        test_cipher_lengths(pw, "F3:" + pw[:32], stats)
    print(f"  after F3: {stats}")

    print("== F4 non-concat assemblies ==")
    for key32, tag in f4_candidates():
        test_direct_key(key32, tag, stats)
        test_password(key32.hex(), tag + "|hexpw", stats)
        for bname, blob in BLOBS.items():
            raw = base64.b64decode(blob)
            salt, ct = raw[8:16], raw[16:]
            for ivname, iv in (("key16", key32[:16]),
                               ("shakey16", hashlib.sha256(key32).digest()[:16]),
                               ("salt2", salt + salt)):
                plain = AES.new(key32, AES.MODE_CBC, iv).decrypt(ct)
                pad = plain[-1]
                if 1 <= pad <= 16 and plain[-pad:] == bytes([pad]) * pad:
                    stats["pads"] += 1
                    for rname, key in readings(plain):
                        stats["readings"] += 1
                        if check_key(key, f"{tag}|{bname}/iv-{ivname}/{rname}"):
                            stats["hits"] += 1
    print(f"  after F4: {stats}")

    print(f"BATCH 3 DONE: {stats}")
    print("0 matches" if stats["hits"] == 0 else "HITS FOUND - verify on-chain first")


if __name__ == "__main__":
    main()
