#!/usr/bin/env python3
"""The SCWF JS-only modules, offline: maze + weirdcrypto (2026-12-11).

maze.js: a RECTANGLE of hex chars (equal-length rows) read in the arrow
orders (transpose, reverse, second-row-inversed, ...) -> hex -> ASCII.
Applies to the 64-hex hash-URL paths (4x16 / 8x8 / 16x4 / 2x32 / 32x2).

weirdcrypto.js: nine custom-base64 alphabets (Megan-35, Tripo-5, Atom-128,
Gila-7, Hazz-15, Esab-46, Tigo-3fx, Feron-74, Zong-22) - decode every
base64-shaped puzzle object under each and look for readable output /
Salted__ signatures.
"""
import os
import base64
import hashlib
import re

KEYSTRS = {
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
STD = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

HASH_URLS = [
    "89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32",
    "c1780cbbdbba8d4a39b06a4e8c2e70a97e94f9a353a86bb2a8f9c1e0c67a38d5",
]

def score(data):
    if not data:
        return 0.0
    return sum(1 for c in data if 32 <= c < 127 or c in (9, 10, 13)) / len(data)

def maze_reads(hexstr):
    """The maze.js arrow orders over every rectangle shape."""
    out = []
    n = len(hexstr)
    for cols in (2, 4, 8, 16, 32):
        if n % cols:
            continue
        rows_n = n // cols
        rows = [hexstr[i*cols:(i+1)*cols] for i in range(rows_n)]
        variants = {
            "plain": rows,
            "transpose": ["".join(r) for r in zip(*rows)],
            "rev-rows": [r[::-1] for r in rows],
            "second-row-inversed": [r if i % 2 == 0 else r[::-1] for i, r in enumerate(rows)],
            "reversed": rows[::-1],
        }
        for vname, vrows in variants.items():
            joined = "".join(vrows)
            try:
                dec = bytes.fromhex(joined)
            except ValueError:
                continue
            out.append((f"{n}x{cols}/{vname}", dec))
    return out

def custom_b64(text, alphabet):
    """Base64 decode under a custom alphabet (the 65th char = padding)."""
    text = re.sub(r"\s", "", text)
    a64 = alphabet[:64]
    table = str.maketrans(a64, STD)
    std = text.translate(table).replace(alphabet[64], "=")
    std = re.sub(r"[^A-Za-z0-9+/=]", "", std)
    try:
        return base64.b64decode(std + "=" * (-len(std) % 4), validate=False)
    except Exception:
        return None

def main():
    print("== MAZE: the 64-hex paths as rectangles ==")
    hits = 0
    for hu in HASH_URLS:
        for vname, dec in maze_reads(hu):
            pr = score(dec)
            if pr > 0.9:
                hits += 1
                print(f"*** {hu[:12]} {vname}: {dec[:60]!r}")
    print(f"maze done, {hits} readable reads")

    print("== WEIRDCRYPTO: the 9 custom-base64 alphabets ==")
    objects = {}
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from verify_chain import SMALL_BLOB, B322_BLOB, COSMIC_BLOB
    objects["small_blob"] = SMALL_BLOB
    objects["b322_blob"] = B322_BLOB
    objects["cosmic_blob"] = COSMIC_BLOB
    # the Dualite blob = the cosmic (the page's own markup name) - covered
    # the letter stream from the live SalPhaseIon page
    html = open("_work/archive/"
                "live-2026-12-11/page-89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32.html",
                encoding="utf-8").read()
    tas = re.findall(r"<textarea[^>]*>(.*?)</textarea>", html, re.S)
    for i, t in enumerate(tas):
        t = t.strip()
        if t:
            objects[f"salphaseion_ta{i}"] = t[:2000]
    # the 256-symbol object
    try:
        obj = open("/tmp/obj256.txt").read().strip()
        if obj:
            objects["obj256"] = obj
    except FileNotFoundError:
        pass
    for oname, text in objects.items():
        for aname, alpha in KEYSTRS.items():
            dec = custom_b64(text, alpha)
            if dec is None or not dec:
                continue
            pr = score(dec[:256])
            sig = b"Salted__" in dec[:64] or b"gsmg" in dec[:64].lower()
            if pr > 0.85 or sig:
                print(f"*** {oname}/{aname}: pr {pr:.2f} sig {sig}: {dec[:60]!r}")
    print("weirdcrypto done")

if __name__ == "__main__":
    main()
