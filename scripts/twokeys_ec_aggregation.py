#!/usr/bin/env python3
"""The two-keys combine space, part 1: EC point aggregation.

The 16-combine battery covered SCALAR arithmetic (sum/diff/product/inverse)
and sha256-of-concats. Never tested: PUBLIC-KEY point addition/subtraction
over the chain-derived pubkey pool (the cbm scan did multisig SCRIPTS only).

Pool: every 32-byte window of Chain1/Chain2/cosmic + the stage-answer
brainwallets + the prize pubkey -> pubkeys (compressed). Pairwise add and
subtract -> hash160 (compressed AND uncompressed forms) -> the 13 targets.
"""
import os
import hashlib
import sys

from coincurve import PrivateKey, PublicKey

from oracle import priv_to_address  # noqa: E402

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

PRIZE_PUB = "04f4d1bbd91e65e2a019566a17574e97dae908b784b388891848007e4f55d5a4649c73d25fc5ed8fd7227cab0be4e576c0c6404db5aa546286563e4be12bf33559"

STAGE_ANSWERS = [
    "gsmg.io/theseedisplanted",
    "theflowerblossomsthroughwhatseemstobeaconcretesurface",
    "choiceisanillusioncreatedbetweenthosewithpowerandthosewithoutaveryspecialdessertiwroteitmyself",
    "causality",
    "jacquefresco",
    "thematrixhasyou",
    "matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist",
]


def build_pool():
    """Every 32-byte window of the three plaintexts + stage brainwallets."""
    privs = []
    for path in ("/tmp/chain1.bin", "/tmp/chain2.bin", "/tmp/cosmic_pt.bin"):
        data = open(path, "rb").read()
        for off in range(0, len(data) - 31):
            privs.append(data[off:off+32])
    for s in STAGE_ANSWERS:
        privs.append(hashlib.sha256(s.encode()).digest())
    pool = []
    privmap = {}
    seen = set()
    for raw in privs:
        try:
            pub = PrivateKey(raw).public_key
        except Exception:
            continue
        c = pub.format(compressed=True)
        if c not in seen:
            seen.add(c)
            pool.append(c)
            privmap[c] = raw
    # the prize pubkey too (no privkey - addition only)
    pool.append(PRIZE_PUB if PRIZE_PUB.startswith("02") or PRIZE_PUB.startswith("03")
                else bytes.fromhex(PRIZE_PUB))
    return pool, privmap


def h160s(pubkey: PublicKey):
    """hash160 in both serialisations."""
    out = []
    for comp in (True, False):
        pk = pubkey.format(compressed=comp)
        out.append(hashlib.new("ripemd160", hashlib.sha256(pk).digest()).digest())
    return out


ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58check(data: bytes) -> str:
    n = int.from_bytes(data, "big")
    out = []
    while n:
        n, r = divmod(n, 58)
        out.append(ALPHABET[r])
    return "1" * (len(data) - len(data.lstrip(b"\x00"))) + "".join(reversed(out))


def main():
    pool, privmap = build_pool()
    print(f"pool: {len(pool)} pubkeys")
    objs = [PublicKey(p) if isinstance(p, bytes) else PublicKey(p)
            for p in pool]
    neg_objs = {}
    for c in pool:
        pb = privmap.get(c if isinstance(c, bytes) else None)
        if pb is None:
            continue
        k = int.from_bytes(pb, "big")
        neg = (N - k) % N
        neg_objs[c] = PrivateKey(neg.to_bytes(32, "big")).public_key
    h160_to_target = {}
    # precompute the targets' hash160s for fast comparison
    import base58
    target_h160s = set()
    for a in TARGETS:
        raw = base58.b58decode_check(a)
        target_h160s.add(raw[1:21])

    hits = 0
    tested = 0
    for i, a in enumerate(objs):
        for j, b in enumerate(objs):
            if i == j:
                continue
            # point addition
            try:
                s = a.combine([b])
            except Exception:
                continue
            for h in h160s(s):
                tested += 1
                if h in target_h160s:
                    hits += 1
                    print(f"*** AGG HIT add({i},{j}): {b58check(b'\x00' + h)}")
            # point subtraction (a - b) via the negated private key
            nb = neg_objs.get(pool[j])
            if nb is None:
                continue
            try:
                d = a.combine([nb])
            except Exception:
                continue
            for h in h160s(d):
                tested += 1
                if h in target_h160s:
                    hits += 1
                    print(f"*** AGG HIT sub({i},{j}): {b58check(b'\x00' + h)}")
        if (i + 1) % 200 == 0:
            print(f"  row {i+1}/{len(objs)}: {tested} tested, {hits} hits", flush=True)
    print(f"AGGREGATION DONE: {tested} point-op tests, {hits} hits")


if __name__ == "__main__":
    main()
