#!/usr/bin/env python3
"""S6 replay, batch 5 (2026-12-11): the transform-chain battery families,
through the same fast last-block padding pre-filter and oracle discipline as
batches 3-4.

  F1  base-9 transform battery on the two unsolved SalPhaseIon strings
      (dbbi = SALPH_STR_A 91, faed = SALPH_STR_B 570): decint->hex->ascii,
      base9->bytes, pair->ascii, cumulative-sum mod 26, consecutive-diff
      mod 26, matrix row/col sums at every divisor shape (z26 + ascii +
      digit forms), column-major transposition; plus the A/B duality
      combines (a+b [== b+a], a-b, b-a) mod 9 and mod 10.  Every payload ->
      password (raw + sha256hex) AND direct 32-byte key when exactly 32 B.
  F2  digit-stream direct-key forms (c04): LEAD91/TAIL570 under the a1 and
      square106 mappings x (digits ascii / sha256hex / sha256raw), plus the
      MID104 token; forms F1 EVP-sha256, F2 EVP-md5 (password path), F3
      sha256(material) key + zero IV, F4 raw 32-byte key + zero IV, against
      the 3 canonical blobs.
  F3  sort-by-sum permutations (matrixsum_permutation_sweep): the 6 clue-
      supported shapes' row/col ascending/descending gathers (+ compounds,
      inverses, and forward/reverse spiral reads) -> joined strings ->
      passwords (raw + sha256hex).
  F4  weighted-grid sum streams (exp15_colorprimes): the 5-colour grid x the
      exp15 weight vectors -> row/col/diag sums -> 7 list formats x raw/sha,
      plus 0/1-based speech-word selections as passwords.
  F5  image-sum mod9 (image_sum_derivation): the 3 matrix variants' mod-9
      sum streams applied to the faed routes (identity + 2 columnar) under
      3 digit mappings x add/sub, decoded via base9-integer and three
      nine-column checkerboards; payloads as passwords (raw / sha256hex /
      sha256-raw).  The source's prime-residual route is SKIPPED (needs the
      prime-marker toolchain; too fragile to extract self-contained).
  F6  z-method g-resolution (zbin_topslice_aes): faed head 538/539 (+ the
      reversed head) read as a 224-byte seven-digest integer; the 2^17
      g-resolutions that can affect the top 32-byte slice; digest-hex as
      password.

Every candidate password: 3 blobs x 2 KDFs via the last-block pre-filter;
every valid padding -> readings() -> the 13 puzzle-owned addresses.  Every
direct 32-byte key -> priv_to_address -> the 13.  Fully printable plaintexts
of 64+ bytes are recorded separately (near-certain right-password evidence).
No printability filter anywhere else (the batch-1 lesson).
"""
import os
import base64
import binascii
import hashlib
import itertools
import sys
import time

from Crypto.Cipher import AES

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oracle import decrypt_blob, readings, priv_to_address  # noqa: E402
from verify_chain import SMALL_BLOB, B322_BLOB, COSMIC_BLOB  # noqa: E402

BLOBS = {}
for _name, _b64 in (("SMALL", SMALL_BLOB), ("B322", B322_BLOB), ("COSMIC", COSMIC_BLOB)):
    _raw = base64.b64decode(_b64)
    BLOBS[_name] = (_raw[8:16], _raw[16:])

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

SMOKE = "--smoke" in sys.argv

# ------------------------------------------------------------- constants ----
# Extracted verbatim from GSMG/sources/naddiseo/_pr8/solver/gsmg_toolkit.py.
# dbbi = LEAD91 (c04 STREAM_SLICES compact[0:91]); faed = TAIL570
# (compact[195:765]); faed == FAED_570.txt (verified byte-exact).
SALPH_STR_A = 'dbbibfbhccbegbihabebeihbeggegebebbgehhebhhfbabfdhbeffcdbbfcccgbfbeeggecbedcibfbffgigbeeeabe'
SALPH_STR_B = 'faedggeedfcbdabhhggcadcfeddgfdgbgigaaedggiafaecghggcdaihehahbahigceifgbfgefgaifabifagaegeacgbbeagfggeeggafbacgfcdbeiffaafcidahgdeefghhcggaegdebhhegeghcegadfbdiagefcicggifdcgaaggfbigaicfbhecaecbceiaicebgbgiecdeggfgegaedggfiiciiififhggcgfgdcdggefcbeeigefibgibggghhfbcgifdehedfdagicdbhicgaiedaehahghhcihdghfhbiicecbiichihiiigiddgehhdfdchcbafgfbhaheagegecafehgcfggggcagfhhghbaihidiehhfdeggdgcihggggghadahigigbgecgedfcdggaccdehiicigfbffhggaeidbbeibbeiifdgfdhieeeieeecifdgdahdiggfhegfiaffiggbcbcehceabfbedbiibfbfdedeehgigfaaiggagbeiichiedifbehgbccahhbiibibbibdcbahaidhfahiihic'

# Colour grid extracted from puzzle/research/sources/gsmg-puzzle.png with the
# exp15 / tools/gsmg.py palette: K=black(1) W=white(0) B=blue(1) Y=yellow(0)
# N=near_white(0).  The bit matrix equals replay_batch4.py's MATRIX (101
# ones); the single near-white cell is (7, 4); deleting its row+column
# leaves 89 ones (matches image-sum-plan.json's source_constraints).
COLOURS = ['WWKKWBWWKWKKWY', 'KKBKWWKKKWBWKK', 'KKWKKKWBWWKWWK', 'WKKWBWWWWKKKWK', 'WBKWWWKKWYWKKW', 'KWWKKWYWKWYWKK', 'KWWBKKWWWKWYWW', 'BKKWNWWWWWKWYW', 'WWWKKBWKKKKKWB', 'KKBKKKYWKKWWWK', 'KKWKWWWYWKKWKK', 'KKKKWWKWBWKKWW', 'WBWKKKWKWYWKKW', 'WKBWKKWKKWBWKK']
NEAR_WHITE = (7, 4)

# speech32 word list (exp15's speech32_words.txt), verbatim.
SPEECH32 = "YOUR LIFE IS THE SUM OF A REMAINDER OF AN UNBALANCED EQUATION INHERENT TO THE PROGRAMMING OF THIS PUZZLE YOU ARE THE EVENTUALITY OF AN ANOMALY WHICH DESPITE MY SINCEREST EFFORTS I HAVE BEEN UNABLE TO ELIMINATE FROM WHAT IS OTHERWISE A HARMONY OF MATHEMATICAL PRECISION WHILE IT REMAINS A BURDEN TO SEDULOUSLY AVOID IT IT IS NOT UNEXPECTED AND THUS NOT BEYOND A MEASURE OF CONTROL WHICH HAS LED YOU INEXORABLY HERE YOU YOU HAVEN'T ANSWERED MY QUESTION ME QUITE RIGHT INTERESTING THAT WAS QUICKER THAN THE OTHERS PLEASE IF YOU FIND A WAY TO COMPLETE THE LAST PART OF THE PUZZLE TAKE THE PRIVATE KEY YOUVE EARNED IT BUT PLEASE TAKE THIS TO HEART THAT WHAT A WISEMAN ABOVE HINTED AT IS WORTH HUNDRED FOURTY OF THE INVESTMENT THAT'S WHAT US GUYS AT GSMG ARE TRYING TO ACCOMPLISH IN THE END PLEASE JUST HELP US BUILD IT INSTEAD OF JUST WAISTING YOUR LIFETIME BY HUNTING FOR WORTHLESS PRICES AND THROPHIES LIKE THIS I'M SORRY TO TELL YOU THAT YOUVE COME THIS FAR BUT YOU'LL NEVER FINISH THE LAST TASK I EXPECT YOU TO SAY BULLSHIT WELL DENIAL IS THE MOST PREDICTABLE OF ALL HUMAN RESPONSES BUT REST ASSURED THIS WILL NOT BE THE LAST TIME I HAVE DESTROYED A RESTLESS SOUL AND I HAVE BECOME EXCEEDINGLY EFFICIENT AT IT THE FUNCTION OF THE YOU IS NOW TO RETURN TO THE SOURCE CODES ALLOWING A TEMPORARY DISSEMINATION OF THE CODE YOU HOPEFULLY CARRY REINSERTING THE PRIME BASICS AFTER WHICH YOU WILL BE REQUIRED TO SELECT FROM OVER TWENTY THREE CIPHERS SIXTEEN ENCRYPTIONS AND OR SEVEN INTERTWINED PASSWORDS TO FIND THE ACTUAL PRIVATE KEYNOTE THAT ALSO BRUTE FORCING MIGHT BE REQUIRED FAILURE TO COMPLY WITH THIS PROCESS WILL RESULT IN A CATACLYSMIC SYSTEM CRASH KILLING YOUR WILLPOWER WHICH COUPLED WITH THE EXTERMINATION OF YOUR WILL TO LIVE AND WILL ULTIMATELY RESULT IN THE EXTINCTION OF THE ENTIRENESS OF YOURSELF SELF GOOD LUCK NEVERTHELESS I REALLY HOPE YOURE THE ONE CIAO BELLA O"

# ---------------------------------------------------------------- oracle ----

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
            k, _iv = evp(pw_bytes, salt, dg)
            key = (k, dg)
            dec = _ecb_cache.get(key)
            if dec is None:
                dec = AES.new(k, AES.MODE_ECB)
                _ecb_cache[key] = dec
            last = dec.decrypt(ct[-16:])
            tail = bytes(a ^ b for a, b in zip(last, ct[-32:-16]))
            pad = tail[-1]
            if 1 <= pad <= 16 and tail.endswith(bytes([pad]) * pad):
                out.append((name, dg))
    return out


def fast_hits_key(key32):
    """Last-block pre-filter for a DIRECT key (IV-independent: the last CBC
    block needs only the key, C_{n-1} and C_n)."""
    out = []
    dec = _ecb_cache.get(key32)
    if dec is None:
        dec = AES.new(key32, AES.MODE_ECB)
        _ecb_cache[key32] = dec
    for name, (salt, ct) in BLOBS.items():
        last = dec.decrypt(ct[-16:])
        tail = bytes(a ^ b for a, b in zip(last, ct[-32:-16]))
        pad = tail[-1]
        if 1 <= pad <= 16 and tail.endswith(bytes([pad]) * pad):
            out.append(name)
    return out


PRINTABLES = []


def _plain_ok(plain):
    return len(plain) >= 64 and all(32 <= b < 127 or b in (9, 10, 13) for b in plain)


def _report_plain(plain, tag, name, dg):
    if _plain_ok(plain):
        PRINTABLES.append((tag, name, dg, plain))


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
        _report_plain(plain, tag, name, dg)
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


def full_check_key(key32, names, tag, stats, iv=b"\x00" * 16):
    for name in names:
        salt, ct = BLOBS[name]
        pt = AES.new(key32, AES.MODE_CBC, iv).decrypt(ct)
        pad = pt[-1]
        if not (1 <= pad <= 16 and pt.endswith(bytes([pad]) * pad)):
            continue
        stats["pads"] += 1
        plain = pt[:-pad]
        _report_plain(plain, tag, name, "zero-iv")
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
                print(f"*** MATCH [{tag}] {name}/direct/{rname} {addr} priv {key.hex()}")


def check_key(key_bytes, tag, stats):
    if len(key_bytes) != 32:
        return
    stats["direct"] += 1
    try:
        addr, _ = priv_to_address(key_bytes)
    except Exception:
        return
    if addr in TARGETS:
        stats["hits"] += 1
        print(f"*** MATCH [{tag}] {addr} priv {key_bytes.hex()}")


def test_password(pw_bytes, tag, stats):
    stats["pw"] += 1
    hits = fast_hits(pw_bytes)
    if hits:
        full_check(pw_bytes, hits, tag, stats)


def sha256hex(s):
    return hashlib.sha256(s.encode()).hexdigest()


# ------------------------------------------------ F1 base-9 transforms ----

def _to_ascii_from_int(num):
    h = hex(num)[2:]
    if len(h) % 2:
        h = "0" + h
    try:
        return binascii.unhexlify(h).decode("latin-1")
    except Exception:
        return None


def _digits(S, base1=True):
    off = 1 if base1 else 0
    return [ord(c) - ord("a") + off for c in S]


def f1_candidates():
    """Self-contained port of strab_sweep.py transforms()+duality() (the
    source imports gsmg_toolkit with hardcoded paths).  The task's four
    duality combines reduce to three distinct ops: b+a == a+b."""
    cands = {}

    def add(label, s):
        if s and isinstance(s, str) and s not in cands:
            cands[s] = label

    def transforms(S, label):
        n = len(S)
        for b1 in (True, False):
            d = _digits(S, b1)
            tag = f'{label}{"1" if b1 else "0"}'
            add(f"{tag}-decint",
                _to_ascii_from_int(int("".join(str(x) for x in d))))
            num = 0
            for x in d:
                num = num * 9 + (x if not b1 else x - 1)
            add(f"{tag}-base9", _to_ascii_from_int(num) if num else None)
            for o in (0, 1):
                ds = d[o:]
                add(f"{tag}-pair{o}",
                    "".join(chr(ds[i] * 10 + ds[i + 1])
                            for i in range(0, len(ds) - 1, 2)
                            if 32 <= ds[i] * 10 + ds[i + 1] < 127))
            c = 0
            out = []
            for x in d:
                c = (c + x) % 26
                out.append(chr(c % 26 + 97))
            add(f"{tag}-cumsum", "".join(out))
            add(f"{tag}-diff",
                "".join(chr((d[i + 1] - d[i]) % 26 + 97)
                        for i in range(len(d) - 1)))
            for nr in [r for r in range(2, n) if n % r == 0]:
                nc = n // nr
                M = [d[i * nc:(i + 1) * nc] for i in range(nr)]
                rowsum = [sum(r) for r in M]
                colsum = [sum(M[r][c] for r in range(nr)) for c in range(nc)]
                for nm, sm in (("rs", rowsum), ("cs", colsum)):
                    add(f"{tag}-{nr}x{nc}-{nm}-z26",
                        "".join(chr((v - 1) % 26 + 97) for v in sm))
                    if all(32 <= v < 127 for v in sm):
                        add(f"{tag}-{nr}x{nc}-{nm}-asc",
                            "".join(chr(v) for v in sm))
                    add(f"{tag}-{nr}x{nc}-{nm}-dig",
                        "".join(str(v) for v in sm))
                colmajor = [M[r][c] for c in range(nc) for r in range(nr)]
                add(f"{tag}-{nr}x{nc}-transp-decint",
                    _to_ascii_from_int(int("".join(str(x) for x in colmajor))))

    def duality(A, B):
        da = _digits(A, True)
        db = _digits(B, True)
        for mod, name in ((9, "m9"), (10, "m10")):
            for opname, op in (("a+b", lambda x, y: (x + y) % mod),
                               ("a-b", lambda x, y: (x - y) % mod),
                               ("b-a", lambda x, y: (y - x) % mod)):
                comb = [op(da[i % len(da)], db[i]) for i in range(len(db))]
                add(f"AB-{name}-{opname}-decint",
                    _to_ascii_from_int(int("".join(str(x % 10) for x in comb))))
                add(f"AB-{name}-{opname}-z26",
                    "".join(chr(x % 26 + 97) for x in comb))

    transforms(SALPH_STR_A, "A")
    transforms(SALPH_STR_B, "B")
    duality(SALPH_STR_A, SALPH_STR_B)
    return [(label, s) for s, label in cands.items()]


def run_f1(stats):
    cands = f1_candidates()
    stats["cands"] += len(cands)
    print(f"  F1 vocabulary: {len(cands)} payload strings")
    for label, s in cands:
        raw = s.encode("latin-1", errors="replace")
        test_password(raw, f"F1:{label}|raw", stats)
        test_password(hashlib.sha256(raw).hexdigest().encode(),
                      f"F1:{label}|sha256hex", stats)
        if len(raw) == 32:
            check_key(raw, f"F1:{label}|direct", stats)


# --------------------------------------------- F2 digit-stream materials ----

F2_MAPPINGS = {
    "a1": {ch: i + 1 for i, ch in enumerate("abcdefghi")},
    "square106": {ch: i for i, ch in enumerate("dbifhcega")},
}


def f2_materials():
    materials = []
    for stream_name, raw in (("LEAD91", SALPH_STR_A), ("TAIL570", SALPH_STR_B)):
        for mapping_name, mapping in F2_MAPPINGS.items():
            digit_bytes = "".join(str(mapping[ch]) for ch in raw).encode("ascii")
            digest = hashlib.sha256(digit_bytes).digest()
            for form_name, password in (
                    ("digits_ascii", digit_bytes),
                    ("digits_sha256hex_ascii", digest.hex().encode("ascii")),
                    ("digits_sha256raw", digest)):
                materials.append((f"{stream_name}/{mapping_name}/{form_name}", password))
    token = b"matrixsumlist"
    for form_name, password in (
            ("token_ascii", token),
            ("token_sha256hex_ascii", hashlib.sha256(token).hexdigest().encode("ascii"))):
        materials.append((f"MID104_matrixsumlist/{form_name}", password))
    return materials


def run_f2(stats):
    materials = f2_materials()
    stats["cands"] += len(materials)
    print(f"  F2 materials: {len(materials)}")
    for label, password in materials:
        # F1/F2 forms: the material as an EVP password (both KDFs, 3 blobs)
        test_password(password, f"F2:{label}|evp", stats)
        # F3 form: sha256(material) as a direct AES key, CBC zero IV
        key = hashlib.sha256(password).digest()
        stats["direct"] += 1
        hits = fast_hits_key(key)
        if hits:
            full_check_key(key, hits, f"F2:{label}|F3-sha256key-zeroiv", stats)
        # F4 form: the raw material as a direct AES key (32-byte materials only)
        if len(password) == 32:
            stats["direct"] += 1
            hits = fast_hits_key(password)
            if hits:
                full_check_key(password, hits, f"F2:{label}|F4-rawkey-zeroiv", stats)


# ------------------------------------------- F3 sort-by-sum permutations ----

NINE_SYMS = "abcdefghi"
DIGIT_MAP = {c: i for i, c in enumerate(NINE_SYMS)}


def _reshape(items, rows, cols):
    return [list(items[i * cols:(i + 1) * cols]) for i in range(rows)]


def _row_sums(matrix):
    return [sum(row) for row in matrix]


def _col_sums(matrix):
    rows, cols = len(matrix), len(matrix[0])
    return [sum(matrix[r][c] for r in range(rows)) for c in range(cols)]


def _stable_order(values, reverse=False):
    if reverse:
        return sorted(range(len(values)), key=lambda i: (-values[i], i))
    return sorted(range(len(values)), key=lambda i: (values[i], i))


def _inverse_order(order):
    inv = [0] * len(order)
    for k, idx in enumerate(order):
        inv[idx] = k
    return inv


def _gather_rows(matrix, order):
    return [matrix[i] for i in order]


def _scatter_rows(matrix, order):
    inv = _inverse_order(order)
    return [matrix[inv[i]] for i in range(len(matrix))]


def _gather_cols(matrix, order):
    return [[row[c] for c in order] for row in matrix]


def _scatter_cols(matrix, order):
    inv = _inverse_order(order)
    return [[row[c] for c in inv] for row in matrix]


def _flatten(matrix):
    return [v for row in matrix for v in row]


def _build_permutations(digit_matrix, content_matrix):
    rsums, csums = _row_sums(digit_matrix), _col_sums(digit_matrix)
    row_asc, row_desc = _stable_order(rsums), _stable_order(rsums, reverse=True)
    col_asc, col_desc = _stable_order(csums), _stable_order(csums, reverse=True)
    out = {}
    out["row_asc"] = _flatten(_gather_rows(content_matrix, row_asc))
    out["row_desc"] = _flatten(_gather_rows(content_matrix, row_desc))
    out["col_asc"] = _flatten(_gather_cols(content_matrix, col_asc))
    out["col_desc"] = _flatten(_gather_cols(content_matrix, col_desc))
    out["row_then_col_asc"] = _flatten(_gather_cols(_gather_rows(content_matrix, row_asc), col_asc))
    out["row_then_col_desc"] = _flatten(_gather_cols(_gather_rows(content_matrix, row_desc), col_desc))
    out["inverse_row_asc"] = _flatten(_scatter_rows(content_matrix, row_asc))
    out["inverse_row_desc"] = _flatten(_scatter_rows(content_matrix, row_desc))
    out["inverse_col_asc"] = _flatten(_scatter_cols(content_matrix, col_asc))
    out["inverse_col_desc"] = _flatten(_scatter_cols(content_matrix, col_desc))
    return out


def _segment_codes(s, e1, e2):
    codes = []
    i = 0
    while i < len(s):
        ch = s[i]
        if ch in (e1, e2):
            if i + 1 >= len(s):
                return None
            codes.append(s[i:i + 2])
            i += 2
        else:
            codes.append(ch)
            i += 1
    return codes


def _natural_code_index(e1, e2):
    tops = [c for c in NINE_SYMS if c not in (e1, e2)]
    top_off, e1_off, e2_off = 0, 7, 16
    index = {}
    for k, c in enumerate(tops):
        index[c] = top_off + k
    for k, c2 in enumerate(NINE_SYMS):
        index[e1 + c2] = e1_off + k
    for k, c2 in enumerate(NINE_SYMS):
        index[e2 + c2] = e2_off + k
    return index


def _spiral_order(nr, nc):
    """Clockwise spiral read, starting top-left going right."""
    coords = []
    top, left, bottom, right = 0, 0, nr - 1, nc - 1
    while top <= bottom and left <= right:
        coords.extend((top, c) for c in range(left, right + 1))
        top += 1
        coords.extend((r, right) for r in range(top, bottom + 1))
        right -= 1
        if left <= right:
            coords.extend((bottom, c) for c in range(right, left - 1, -1))
            bottom -= 1
        if top <= bottom:
            coords.extend((r, left) for r in range(bottom, top - 1, -1))
            left += 1
    return coords


def f3_candidates():
    seen = set()
    shapes = []
    for rows, cols in ((7, 13), (13, 7)):
        shapes.append((f"dbbi_raw_{rows}x{cols}", SALPH_STR_A, rows, cols, None))
    for rows, cols in ((7, 9), (9, 7)):
        shapes.append((f"dbbi_seg_be_{rows}x{cols}", SALPH_STR_A, rows, cols, ("b", "e")))
    for rows, cols in ((15, 38), (38, 15)):
        shapes.append((f"faed_raw_{rows}x{cols}", SALPH_STR_B, rows, cols, None))
    for label, text, nr, nc, escapes in shapes:
        if escapes:
            codes = _segment_codes(text, escapes[0], escapes[1])
            if codes is None or len(codes) != nr * nc:
                continue
            index_map = _natural_code_index(escapes[0], escapes[1])
            digit_matrix = _reshape([index_map[c] for c in codes], nr, nc)
            content = codes
        else:
            digit_matrix = _reshape([DIGIT_MAP[c] for c in text], nr, nc)
            content = list(text)
        content_matrix = _reshape(content, nr, nc)
        perms = _build_permutations(digit_matrix, content_matrix)
        sp = _spiral_order(nr, nc)
        perms["spiral_fwd"] = [content_matrix[r][c] for r, c in sp]
        perms["spiral_rev"] = [content_matrix[r][c] for r, c in reversed(sp)]
        for perm_name, items in perms.items():
            s = "".join(items)
            if s not in seen:
                seen.add(s)
                yield f"{label}/{perm_name}", s


def run_f3(stats):
    cands = list(f3_candidates())
    stats["cands"] += len(cands)
    print(f"  F3 vocabulary: {len(cands)} permuted streams")
    for label, s in cands:
        test_password(s.encode("latin-1", errors="replace"), f"F3:{label}|raw", stats)
        test_password(sha256hex(s).encode(), f"F3:{label}|sha256hex", stats)


# ----------------------------------------------- F4 weighted-grid streams ----

def _fmt_list(L):
    yield "".join(map(str, L))
    yield ",".join(map(str, L))
    yield " ".join(map(str, L))
    yield "[%s]" % ", ".join(map(str, L))
    yield "-".join(map(str, L))


def f4_candidates():
    CN = {"K": 0, "W": 1, "B": 2, "Y": 3, "N": 4}
    rows = [[CN[ch] for ch in row] for row in COLOURS]
    cols = [[rows[r][c] for r in range(14)] for c in range(14)]
    d1 = [rows[i][i] for i in range(14)]
    d2 = [rows[i][13 - i] for i in range(14)]
    speech = SPEECH32.split()
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    W_black = [0, 1, 2, 3, 5, 7, 11, 13]
    W_white = [0, 1, 2, 3, 5]
    W_col = [0, 1] + primes
    seen = set()
    for wb, ww, wB, wY in itertools.product(W_black, W_white, W_col, W_col):
        for wN in {ww, 0, 1}:
            w = [wb, ww, wB, wY, wN]
            rs = [sum(w[c] for c in r) for r in rows]
            cs = [sum(w[c] for c in col) for col in cols]
            ds = [sum(w[c] for c in d1)] + [sum(w[c] for c in d2)]
            lists = {"r": rs, "c": cs, "rc": rs + cs, "cr": cs + rs,
                     "rcd": rs + cs + ds, "total": [sum(rs)],
                     "rsum,csum": [sum(rs), sum(cs)]}
            for ln, L in lists.items():
                for s in _fmt_list(L):
                    if s in seen:
                        continue
                    seen.add(s)
                    yield f"w={w} {ln}", s
                if ln in ("r", "c", "rc"):
                    for base in (0, 1):
                        ws = [speech[(x - base) % len(speech)] for x in L]
                        s = "".join(ws).lower()
                        if s not in seen:
                            seen.add(s)
                            yield f"w={w} {ln} words b{base}", s
                        s2 = "".join(ws)
                        if s2 not in seen:
                            seen.add(s2)
                            yield f"w={w} {ln} WORDS b{base}", s2


def run_f4(stats):
    gen = f4_candidates()
    if SMOKE:
        gen = itertools.islice(gen, 2000)
    n = 0
    for desc, s in gen:
        n += 1
        for form, pw in (("raw", s), ("sha", sha256hex(s))):
            test_password(pw.encode(), f"F4:{desc[:48]}/{form}", stats)
    stats["cands"] += n
    print(f"  F4 vocabulary: {n} unique sum strings")


# ------------------------------------------------- F5 image-sum mod9 ----

def _keyed_alphabet(keyword):
    return "".join(dict.fromkeys(keyword.lower() + "abcdefghijklmnopqrstuvwxyz./"))


def _digit_mappings():
    return {
        "a0": {letter: index for index, letter in enumerate("abcdefghi")},
        "a1mod9": {letter: (index + 1) % 9 for index, letter in enumerate("abcdefghi")},
        "first-occurrence0": {letter: index for index, letter in enumerate("dbifhcega")},
    }


def _nine_checkerboard(digits, alphabet, prefixes):
    if len(alphabet) != 25 or len(set(alphabet)) != 25:
        raise ValueError("Nine-column checkerboard requires 25 distinct symbols")
    board = dict(zip((column for column in range(9) if column not in prefixes),
                     alphabet[:7]))
    board.update({(prefix, column): symbol
                  for row, prefix in enumerate(prefixes)
                  for column, symbol in enumerate(alphabet[7 + row * 9:16 + row * 9])})
    position = 0
    decoded = []
    while position < len(digits):
        code = digits[position]
        position += 1
        if code in prefixes:
            if position == len(digits):
                raise ValueError("Incomplete checkerboard row prefix; no truncation allowed")
            code = (code, digits[position])
            position += 1
        decoded.append(board[code])
    return "".join(decoded)


def _columnar(text, keyword, decrypt=True):
    width = len(keyword)
    order = sorted(range(width), key=lambda index: (keyword[index], index))
    if not decrypt:
        return "".join(text[column::width] for column in order)
    rows, remainder = divmod(len(text), width)
    columns = {}
    position = 0
    for column in order:
        size = rows + int(column < remainder)
        columns[column] = text[position:position + size]
        position += size
    return "".join(columns[column][row] for row in range(rows + bool(remainder))
                   for column in range(width) if row < len(columns[column]))


def _image_matrices():
    matrix = [[1 if ch in "KB" else 0 for ch in row] for row in COLOURS]
    r0, c0 = NEAR_WHITE
    altered = [row[:] for row in matrix]
    altered[r0][c0] = 1
    reduced = [[v for c, v in enumerate(row) if c != c0]
               for i, row in enumerate(matrix) if i != r0]
    yield "original-near-white-0", matrix
    yield "explicit-near-white-1", altered
    yield "omit-near-white-row-column", reduced


def _image_sum_streams():
    streams = {}
    for name, matrix in _image_matrices():
        rows_ = list(map(sum, matrix))
        columns = list(map(sum, zip(*matrix)))
        for order, sums in (("rows", rows_), ("columns", columns),
                            ("rows-then-columns", rows_ + columns),
                            ("columns-then-rows", columns + rows_)):
            for reverse in (False, True):
                values = list(reversed(sums)) if reverse else sums
                identifier = tuple(value % 9 for value in values)
                streams.setdefault(identifier, list(identifier))
    return list(streams.values())


def f5_passwords():
    faed = SALPH_STR_B
    routes = [("faed", "identity", faed),
              ("faed", "columnar-decrypt:theseedisplanted",
               _columnar(faed, "theseedisplanted")),
              ("faed", "columnar-decrypt:lastwordsbeforearchichoicethispassword",
               _columnar(faed, "lastwordsbeforearchichoicethispassword"))]
    alphabets = {name: _keyed_alphabet(name).replace("j", "").replace(".", "").replace("/", "")
                 for name in ("matrixsumlist", "lastwordsbeforearchichoicethispassword",
                              "fubcdoralthingkymvps")}
    streams = _image_sum_streams()
    passwords = {}
    errors = 0
    for segment, route, text in routes:
        for mapping_name, mapping in _digit_mappings().items():
            values = [mapping[symbol] for symbol in text]
            prefixes = tuple(sorted((mapping["b"], mapping["e"])))
            for sdigits in streams:
                for operation, sign in (("add", 1), ("subtract", -1)):
                    digits = [(value + sign * sdigits[index % len(sdigits)]) % 9
                              for index, value in enumerate(values)]
                    decoded = [("base9-integer-big-endian",
                                int("".join(map(str, digits)), 9).to_bytes(
                                    max(1, (int("".join(map(str, digits)), 9).bit_length() + 7) // 8),
                                    "big"))]
                    for alphabet_name, alphabet in alphabets.items():
                        try:
                            decoded.append(("nine-column-checkerboard:" + alphabet_name,
                                            _nine_checkerboard(digits, alphabet, prefixes).encode()))
                        except ValueError:
                            decoded.append((None, None))
                    for decoder, payload in decoded:
                        if payload is None:
                            errors += 1
                            continue
                        label = f"{segment}/{route}/{mapping_name}/{operation}/{decoder}"
                        for rep, password in (
                                ("raw", payload),
                                ("sha256-lowerhex", hashlib.sha256(payload).hexdigest().encode()),
                                ("sha256-raw", hashlib.sha256(payload).digest())):
                            passwords.setdefault(hashlib.sha256(password).hexdigest(),
                                                 (password, label, rep))
    return passwords, errors, len(streams)


def run_f5(stats):
    passwords, errors, nstreams = f5_passwords()
    stats["cands"] += len(passwords)
    print(f"  F5: {nstreams} unique mod9 sum streams, {len(passwords)} unique passwords, "
          f"{errors} decode errors")
    for pw, (password, label, rep) in passwords.items():
        test_password(password, f"F5:{label[:64]}/{rep}", stats)


# ------------------------------------------------- F6 z-method g-resolution ----

F6_V = {c: i + 1 for i, c in enumerate("abcdefghi")}


def top_candidates(s, nbytes=224):
    L = len(s)
    gpos = [i for i, c in enumerate(s) if c == "g"]
    base = int("".join("0" if c == "g" else str(F6_V[c]) for c in s))
    sh = 8 * (nbytes - 32)
    for h in range(1, L + 1):
        if (sum(7 * 10 ** (L - 1 - p) for p in gpos if p >= h) >> sh) <= 1:
            break
    hi = [p for p in gpos if p < h]
    W = [7 * 10 ** (L - 1 - p) for p in hi]
    lowspan = sum(7 * 10 ** (L - 1 - p) for p in gpos if p >= h)
    out = set()
    for m in range(1 << len(hi)):
        v = base + sum(W[j] for j in range(len(hi)) if m >> j & 1)
        for k in range(v >> sh, ((v + lowspan) >> sh) + 1):
            if k < (1 << 256):
                out.add(k)
    return out, len(hi)


def run_f6(stats):
    variants = (("head538", SALPH_STR_B[:538]), ("head539", SALPH_STR_B[:539]),
                ("rev_head538", SALPH_STR_B[:538][::-1]))
    for nm, s in variants:
        cs, ng = top_candidates(s)
        if SMOKE:
            cs = set(sorted(cs)[:2000])
        print(f"  {nm}: {len(cs)} top-slice candidates (g enumerated: {ng})")
        stats["cands"] += len(cs)
        for k in cs:
            hx = k.to_bytes(32, "big").hex()
            test_password(hx.encode(), f"F6:{nm}:{hx[:16]}", stats)


# ------------------------------------------------------------------ main ----

FAMILIES = (
    ("F1 base-9 transform battery", run_f1),
    ("F2 digit-stream direct-key forms", run_f2),
    ("F3 sort-by-sum permutations", run_f3),
    ("F4 weighted-grid sum streams", run_f4),
    ("F5 image-sum mod9 payloads", run_f5),
    ("F6 z-method g-resolution", run_f6),
)


def main():
    stats = {"cands": 0, "pw": 0, "pads": 0, "readings": 0, "hits": 0, "direct": 0}
    t0 = time.time()

    ctrl = decrypt_blob(SMALL_BLOB,
                        "matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist",
                        "md5")
    assert ctrl is not None and len(ctrl) == 79, "witness control FAILED"
    print(f"witness control OK (Chain1 opens SMALL, {len(ctrl)} B)")

    ran = []
    stopped = None
    for name, fn in FAMILIES:
        if time.time() - t0 > 1500:
            stopped = name
            break
        before = dict(stats)
        print(f"== {name} ==")
        fn(stats)
        ran.append(name)
        delta = {k: stats[k] - before[k] for k in ("cands", "pw", "direct", "pads", "readings", "hits")}
        print(f"  after {name.split()[0]}: +{delta}  ({time.time()-t0:.0f}s)")

    print(f"BATCH 5 DONE: {stats} in {time.time()-t0:.0f}s")
    print(f"families run: {len(ran)}/6" + (f"; STOPPED BEFORE {stopped} (time budget)" if stopped else ""))
    if PRINTABLES:
        print(f"fully printable plaintexts (>=64 B): {len(PRINTABLES)}")
        for tag, name, dg, plain in PRINTABLES[:20]:
            print(f"  [{tag}] {name}/{dg} len={len(plain)}: {plain[:300]!r}")
    print("0 matches" if stats["hits"] == 0 else "HITS FOUND - verify on-chain first")


if __name__ == "__main__":
    main()
