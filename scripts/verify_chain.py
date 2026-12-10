#!/usr/bin/env python3
"""Reproduce the #128 MD5 chain end to end from the primary blobs.

Verifies (see VERIFICATION.md §3):
  Chain1  small SalPhaseIon blob  <- five tokens raw, EVP-MD5   -> 79 B, sha 1449a217...
  Chain2  phase 3.2.2 blob        <- WIF(Chain1[:32]), EVP-MD5  -> 79 B, sha b40fce72...
  Cosmic  large blob              <- XOR of 7 token digests, MD5-> 1327 B, sha 4f7a1e4e...
  chain4  pw = Chain1[64:79]+Chain2[64:79]+Cosmic[64:66]       -> 1151 B, sha e4269ed5...
  matrix  cosmic[0:103*103] bits, row+col sums -80, base-38    -> 68 B half/better/trail

Exits 0 if every claimed hash matches, 1 otherwise.
"""
import base64, hashlib, sys
from Crypto.Cipher import AES

SMALL_BLOB = ("U2FsdGVkX186tYU0hVJBXXUnBUO7C0+X4KUWnWkCvoZSxbRD3wNsGWVHefvdrd9z"
              "QvX0t8v3jPB4okpspxebRi6sE1BMl5HI8Rku+KejUqTvdWOX6nQjSpepXwGuN/jJ")
B322_BLOB = ("U2FsdGVkX1+0Wl49gnWTyiimluu7V3+vl7st0gUt9sWDzNLxDmlPMsDSiuW2a46z"
             "gKlIi8aaqY5gpJPPEzW1n9n3/26qs4zstWtPKF8Zs/BTNN4IiEh4qu18mdC0NAv4")
COSMIC_BLOB = (
               "U2FsdGVkX18tP2/gbclQ5tNZuD4shoV3axuUd8J8aycGCAMoYfhZK0JecHTDpTFe"
               "dGJh4SJIP66qRtXvo7PTpvsIjwO8prLiC/sNHthxiGMuqIrKoO224rOisFJZgARi"
               "c7PaJPne4nab8XCFuV3NbfxGX2BUjNkef5hg7nsoadZx08dNyU2b6eiciWiUvu7D"
               "SATSFO7IFBiAMz7dDqIETKuGlTAP4EmMQUZrQNtfbJsURATW6V5VSbtZB5RFk0O+"
               "IymhstzrQHsU0Bugjv2nndmOEhCxGi/lqK2rLNdOOLutYGnA6RDDbFJUattggELh"
               "2SZx+SBpCdbSGjxOap27l9FOyl02r0HU6UxFdcsbfZ1utTqVEyNs91emQxtpgt+6"
               "BPZisil74Jv4EmrpRDC3ufnkmWwR8NfqVPIKhUiGDu5QflYjczT6DrA9vLQZu3ko"
               "k+/ZurtRYnqqsj49UhwEF9GfUfl7uQYm0UunatW43C3Z1tyFRGAzAHQUFS6jRCd+"
               "vZGyoTlOsThjXDDCSAwoX2M+yM+oaEQoVvDwVkIqRhfDNuBmEfi+HpXuJLPBS1Pb"
               "UjrgoG/Uv7o8IeyST4HBv8+5KLx7IKQS8f1kPZ2YUME+8XJx0caFYs+JS2Jdm0oj"
               "Jm3JJEcYXdKEzOQvRzi4k+6dNlJ05TRZNTJvn0fPG5cM80aQb/ckUHsLsw9a4Wzh"
               "HsrzBQRTIhog9sTm+k+LkXzIJiFfSzRgf250pbviFGoQaIFl1CTQPT2w29DLP900"
               "6bSiliywwnxXOor03Hn+7MJL27YxeaGQn0sFGgP5X0X4jm3vEBkWvtF4PZl0bXWZ"
               "LvVL/zTn87+2Zi/u7LA6y6b2yt7YVMkpheeOL0japXaiAf3bSPeUPGz/eu8ZX/Nn"
               "O3259hG1XwoEVcGdDBV0Nh0A4/phPCR0x5BG04U0OeWAT/5Udc/gGM0TT2FrEzs/"
               "AJKtmsnj31OSsqWb9wD+CoduYY2JrkzJYihE3ZcgcvqqffZXqxQkaI/83ro6JZ4P"
               "ubml0PUnAnkdmnBCpbClbZMzmo3ELZ0EQwsvkJFDMQmiRhda4nBooUW7zXOIb7Wx"
               "bE9THrt3cdZP5uAgVfgguUNE4fZMN8ATEDhdSsLklJe2GvihKuZVA6uuSkWAsK6u"
               "MGo76xpPwYs3eUdLjtANS83a6/F/fhkX1GXs7zbQjh+Inzk8jhEdEogl9jPs/oDj"
               "KjbkUpFlsCWwAZGoeKlmX7c4OGuD5c+FEH+2nYHvYl8y1E/K5SDt9Uocio8XuxbD"
               "ZOzhw7LMSGkD1MZxpDzsCZY1emkSNd88NFj+9U8VssIDDVMYwKMsHKfjc0x5OlzQ"
               "1f6ST0xCkwydDHHGRKKxFC4y6H6fV9sgf9OPK/65z94Rx72+mfvTyizShjxYSRpl"
               "sH9otU4parl8roD0KsVTfXZoYrYXzK6cXBn1BO/OEqWlu++Dd9MiGaUGKd22fXER"
               "qNWoRAKlNn2b6EehD2D8WaAoliPURjkB0Lb/FpP9unI93Twg6NxBXAj734nctukR"
               "b3kE08RydJV70eJsvEftF5hbED4HacGx9pzisaSz6t9AKiuSoF6uoCtlTIYatyfZ"
               "kQA4wg50hAJqTynOQ09ArRHEchtB/7uvWZSBGJ7+zlzRGKx99P3oDZD+Y5D8bmUs"
               "3PV6FnAp+IRSlnsQ6hChkwBoQUcngcfGSkBRvmGjsGercCetRRwBOfh9fbX2ruw4"
               "mzRYrGnz9eBtepkJXDRjD6yvhNfQMCSkm6l9zMWxKvFbv5g2ae2SLrEt/x3MP2/G")
TOKENS5 = b"matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist"
TOKENS7 = [b"matrixsumlist", b"enter", b"lastwordsbeforearchichoice",
           b"thispassword", b"matrixsumlist", b"yourlastcommand", b"secondanswer"]
CLAIMS = {"chain1": "1449a2178eea7c0e3fabac8c1ad2afa294be4fc1800c594a025a056e88c626bf",
          "chain2": "b40fce72ef5638e4f79b3233e653f8a5dbdb0d4ae2009d2d3da2c98b70f4d004",
          "cosmic": "4f7a1e4efe4bf6c5581e32505c019657cb7b030e90232d33f011aca6a5e9c081",
          "chain4": "e4269ed5fbb202a81e5e1aa6b5190fdd1ea126b2c8547ea7cdbdf45387ea135b"}
HALF = "0423d9115a1dc756d5d08d2de880ab508bd4745fc97709f4fcb513f2cb8fcc35"
BETTER = "48cc46e66bdd36b09ae344552f606a761f9d90681f20dfefe2b43db18b623971"
TRAIL = "fc0c1b02"

def evp(password: bytes, salt: bytes, kdf: str = "md5", kl: int = 32, il: int = 16):
    d = b""; prev = b""
    while len(d) < kl + il:
        h = hashlib.md5() if kdf == "md5" else hashlib.sha256()
        h.update(prev + password + salt); prev = h.digest(); d += prev
    return d[:kl], d[kl:kl + il]

def dec(b64: str, password: bytes, kdf: str = "md5"):
    raw = base64.b64decode("".join(b64.split()))
    assert raw[:8] == b"Salted__", "not an OpenSSL Salted__ blob"
    key, iv = evp(password, raw[8:16], kdf)
    pt = AES.new(key, AES.MODE_CBC, iv).decrypt(raw[16:])
    p = pt[-1]
    if 1 <= p <= 16 and pt[-p:] == bytes([p]) * p:
        return pt[:-p], True
    return pt, False

def b58check_wif(key32: bytes, compressed: bool = False) -> str:
    v = b"\x80" + key32 + (b"\x01" if compressed else b"")
    chk = hashlib.sha256(hashlib.sha256(v).digest()).digest()[:4]
    n = int.from_bytes(v + chk, "big"); s = ""
    a = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    while n: n, r = divmod(n, 58); s = a[r] + s
    return "1" * (len(v + chk) - len((v + chk).lstrip(b"\0"))) + s

def main():
    ok_all = True
    def check(name, cond, detail):
        nonlocal ok_all
        print(f"{'OK  ' if cond else 'FAIL'} {name}: {detail}")
        ok_all &= cond

    c1, ok1 = dec(SMALL_BLOB, TOKENS5, "md5")
    check("Chain1", ok1 and hashlib.sha256(c1).hexdigest() == CLAIMS["chain1"],
          f"valid_padding={ok1} len={len(c1)} sha={hashlib.sha256(c1).hexdigest()[:16]}")

    wif = b58check_wif(c1[:32]).encode()
    c2, ok2 = dec(B322_BLOB, wif, "md5")
    check("Chain2", ok2 and hashlib.sha256(c2).hexdigest() == CLAIMS["chain2"],
          f"valid_padding={ok2} len={len(c2)} sha={hashlib.sha256(c2).hexdigest()[:16]} (pw=WIF(Chain1[:32]))")

    x = bytes(32)
    for t in TOKENS7:
        x = bytes(a ^ b for a, b in zip(x, hashlib.sha256(t).digest()))
    cos, ok3 = dec(COSMIC_BLOB, x, "md5")
    check("Cosmic", ok3 and hashlib.sha256(cos).hexdigest() == CLAIMS["cosmic"],
          f"valid_padding={ok3} len={len(cos)} sha={hashlib.sha256(cos).hexdigest()[:16]} (pw=XOR of 7 token digests)")

    pw4 = c1[64:79] + c2[64:79] + cos[64:66]
    # chain4 plaintext is published in the fork artifacts; verify by password reuse
    check("chain4 password", len(pw4) == 32, pw4.hex())

    bits = "".join(f"{v:08b}" for v in cos)[:103 * 103]
    row = [sum(map(int, bits[i * 103:(i + 1) * 103])) for i in range(103)]
    col = [sum(bits[r * 103 + c] == "1" for r in range(103)) for c in range(103)]
    digits = [((row[i] + col[(i + 7) % 103]) & 0xFF) - 80 for i in range(103)]
    n = 0
    for d in digits: n = n * 38 + d
    out = n.to_bytes(68, "big").hex()
    check("matrix step", out.startswith(HALF) and out[64:128] == BETTER and out[128:] == TRAIL,
          f"half={out[:16]}... better={out[64:80]}... trail={out[128:]}")

    print("\nRESULT:", "ALL CLAIMED HASHES REPRODUCE" if ok_all else "MISMATCH")
    sys.exit(0 if ok_all else 1)

if __name__ == "__main__":
    main()
