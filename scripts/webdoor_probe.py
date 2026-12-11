#!/usr/bin/env python3
"""The web-door oracle class: probe gsmg.io/<sha256hex(candidate)> paths.

The puzzle's own door mechanism: the SalPhaseIon page lives at
sha256("...first puzzle page text...").hex. Any candidate string whose sha256
is a door path serves a DISTINCT page (anything but the 3,053-byte catch-all,
md5 0a71a8b4d633f5e40a8d2efc1ddaabf3).

Vocabulary: the puzzle's tokens, stage strings, creator phrases, digit
strings, tile fragments, corpus phrases. Sequential, 0.15 s delay, ~small.
"""
import os
import hashlib
import time
import urllib.request

CATCHALL_MD5 = "0a71a8b4d633f5e40a8d2efc1ddaabf3"

TOKENS = [
    "matrixsumlist", "enter", "lastwordsbeforearchichoice", "thispassword",
    "yourlastcommand", "secondanswer", "causality", "thematrixhasyou",
    "theseedisplanted", "hashthetext", "theflowerblossomsthroughwhatseemstobeaconcretesurface",
    "choiceisanillusioncreatedbetweenthosewithpowerandthosewithoutaveryspecialdessertiwroteitmyself",
    "jacquefresco", "giveitjustonesecond", "heisenbergsuncertaintyprinciple",
    "halfandbetterhalf", "salvation", "yinyang", "yingyang", "cosmicduality",
    "salphaseion", "dbbi", "faed", "btcseed", "whiterabbit", "followthewhiterabbit",
    "canyoudigit", "littlebunnyhunter", "bunnyhunter", "therabbitnest",
    "gsmg", "GSMG", "gsmg.io", "5btc", "5BTC", "privatekey", "keymaker",
    "architect", "trinity", "neo", "morpheus", "oracle", "zion",
    "140", "101", "2357", "23571113", "915", "159", "41417", "171414",
    "yellowblueprimes", "yellow15blue9", "yellow9blue15", "primes",
    "wewont", "theproblemischoice", "sheisgoingtodieandthereisnothingthatyoucandotostopit",
    "ifiwereyouiwouldhopethatwedontmeetagain", "asyouadequatelyputtheproblemischoice",
    "thereisnofloor", "youscrolltoolong", "themeaningoflife", "42",
    "digitallogiccryptography", "puzzlesupposethisone", "youarewrongaboutdirhunt",
    "stagenumber2", "stage2", "stage3", "phase2", "phase3", "phase4", "phase5",
]

def extra_vocab():
    # corpus phrases (the recovered plaintexts' word runs, 1-4 words)
    import glob, re
    out = []
    texts = []
    for f in sorted(glob.glob("corpus/blob_*.txt")):
        texts.append(open(f, encoding="cp437", errors="replace").read())
    html = open("_work/archive/"
                "live-2026-12-11/page-choiceisanillusioncreatedbetweenthosewithpower"
                "andthosewithoutaveryspecialdessertiwroteitmyself.html",
                encoding="utf-8", errors="replace").read()
    texts.append(re.sub(r"<[^>]+>", " ", html))
    for text in texts:
        words = re.findall(r"[A-Za-z0-9']+", text)
        for n in (1, 2, 3, 4):
            for i in range(len(words) - n + 1):
                p = re.sub(r"[^a-z0-9]", "", " ".join(words[i:i+n]).lower())
                if 3 <= len(p) <= 60:
                    out.append(p)
    seen = set()
    out2 = []
    for p in out:
        if p not in seen:
            seen.add(p)
            out2.append(p)
    return out2

def main():
    vocab = list(TOKENS)
    vocab += extra_vocab()
    print(f"vocabulary: {len(vocab)}")
    hits = []
    checked = 0
    for v in vocab:
        path = hashlib.sha256(v.encode()).hexdigest()
        url = f"https://gsmg.io/{path}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                body = r.read()
                code = r.status
        except Exception as exc:
            print(f"ERR {v[:30]}: {exc}")
            continue
        checked += 1
        md5 = hashlib.md5(body).hexdigest()
        if md5 != CATCHALL_MD5 and len(body) != 3053:
            hits.append((v, path, code, len(body), md5))
            print(f"*** DOOR {v!r} -> {path} HTTP {code} {len(body)}B md5 {md5}")
        time.sleep(0.15)
    print(f"done: {checked} doors probed, {len(hits)} distinct")

if __name__ == "__main__":
    main()
