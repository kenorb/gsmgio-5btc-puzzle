# GSMG.IO 5 BTC puzzle hints

This repository contains all publicly known hints for GSMG.IO 5 BTC puzzle challenge. Contributions are welcome!

_**Unverified Solutions**_: If you have an unverified solution, please submit a PR modifying a file in the [./unverified](./unverified/) folder. Please don't submit Claude/ChatGPT generated solutions, they tend not to be valid or even useful.

If you find this useful, please donate BTC at [1JK27jtvE1wS4VG9k7Zpo8wBufMbYwy3r8](https://www.blockchain.com/btc/address/1JK27jtvE1wS4VG9k7Zpo8wBufMbYwy3r8)
If you find this useful, please donate BTC at [bc1q4ulncg534st8xvpgapx5su72uvnm6jyskfm7c4](https://www.blockchain.com/btc/address/bc1q4ulncg534st8xvpgapx5su72uvnm6jyskfm7c4)
If you find this useful, please donate BTC at [bc1qla7lmz3guzz3cezhfl72r0w546a4gyacpu530r](https://www.blockchain.com/btc/address/bc1qla7lmz3guzz3cezhfl72r0w546a4gyacpu530r)

## 🎯 Automated Solution Tools

This repository now includes complete solution scripts that automate all known puzzle phases:

- **[solve_puzzle.py](./scripts/solve_puzzle.py)** - Main solver generating all passwords and hashes
- **[cipher_tools.py](./scripts/cipher_tools.py)** - Beaufort cipher, VIC cipher, and hex decoding
- **[decrypt_phases.sh](./scripts/decrypt_phases.sh)** - OpenSSL command generator
- **[demo_solution.py](./scripts/demo_solution.py)** - Comprehensive walkthrough demonstration

📖 See [SOLUTION.md](./SOLUTION.md) for complete solution guide  
⚡ See [QUICKREF.md](./QUICKREF.md) for quick reference

### Quick Start
```bash
# Generate all solution hashes and passwords
python3 scripts/solve_puzzle.py

# Test cipher implementations
python3 scripts/cipher_tools.py

# Generate OpenSSL decryption commands
./scripts/decrypt_phases.sh

# See complete walkthrough
python3 scripts/demo_solution.py
```

---

- [Summary](#summary)
- [Estado do endgame — report único](ENDGAME.md) | [Índice dos experimentos](docs/RESEARCH-INDEX.md)
- [Tools](#tools)
- Walkthrough
  1. [Phase 0](#phase-0---the-bunny-image) | [Notebook](./phase0.ipynb)
  2. [Phase 1](#phase-1---the-warning) | [Notebook](./phase1.ipynb)
  3. [Phase 2](#phase-2---mr-robot) | [Notebook](./phase2.ipynb)
     * [Phase 2.1](#phase-21)
     * [Phase 2.2](#phase-22)
  4. [Phase 3](#phase-3---free-will) | [Notebook](./phase3.ipynb)
  5. [Phase 3.2](#phase-32) | [Notebook](./phase3.2.ipynb)
  6. [Decentraland and the path to SalPhaseIon](#salphaseion) | [Notebook](./decentraland.ipynb)
  7. [SalPhaseIon](#salphaseion) | [Notebook](./salphaseion.ipynb)
  8. [Cosmic Duality](#cosmic-duality)
- [Further Hints and 2020-present Timeline](#further-hints-and-2020-present-timeline)
  1. [2020-01-14](#2020-01-14-hint): Official Hint - Roses are Red Poem
  2. [2020-02-20](#2020-02-20-hint): Official Hint - Decentraland
  3. [2020-04-08](#2020-04-08)
  4. [2020-05-11](#2020-05-11): Bitcoin Halving
  5. [2020-06-07](#2020-06-07): First SalPhaseIon mention
  6. [2020-08-02](#2020-08-02): First mention of another door
  7. [2021-01-21](#2021-01-21)
  8. [2021-02-12](#2021-02-12)
  9. [2021-03-01](#2021-03-01): Spelling and primes
  10. [2021-03-14](#2021-03-14): Salph is the last phase
  11. [2021-04-01](#2021-04-01): April Fools
  12. [2021-05-06](#2021-05-06): Instructions for entry into SalPhaseIon
  13. [2021-12-02](#2021-12-02-hint): Official Hint about another door
  14. [2021-12-26](#2021-12-26-christmas-hint): Official Hint
  15. [2022-12-10](#2022-12-10): Book cover about Cosmic Duality
  16. [2023-01-09](#2023-01-09)
  17. [2023-01-12](#2023-01-12---hint): Semi-Official Hint - prime number is a hint
  18. [2023-02-23](#2023-02-23---official-hint): Official Hint - Reverse binary string
  19. [2023-08-03](#2023-08-03-hint): Official Hint - Are you really looking for the btc...?
  20. [2023-08-06](#2023-08-06-hint): Official Hint - The puzzle speaks for me
  21. [2024-04-19](#2024-04-19): Second Halving
  22. [2026-01-01](#2026-01-01-new-years-hint): 2026 New Year's Hint

![puzzle image](./puzzle.png)

# Summary
- The puzzle was published at https://gsmg.io/puzzle
- The prize address with 5 BTC is [1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe](https://www.blockchain.com/btc/address/1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe)
(The creator of the puzzle intended to halve the prize each time Bitcoin halving occurs. It happened for the first time on May 11, 2020, and a second time on Apr 19, 2024. the current value is 1.25 BTC)
- A potential second address located here for a value of 3.75 BTC [17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa](https://www.blockchain.com/btc/address/17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa)
- Discussions on Reddit: [gsmgio_5_btc_puzzle](https://www.reddit.com/r/bitcoinpuzzles/comments/dfwcqk/gsmgio_5_btc_puzzle/), [gsmgio_5_btc_puzzle_challenge](https://www.reddit.com/r/bitcoinpuzzles/comments/bf7siz/gsmgio_5_btc_puzzle_challenge/)
- Telegram channel: [invite link](https://t.me/joinchat/AJXEwEWK9gvhxwkgeXJUVw)

# Tools
- SHA256 online tool - https://xorbin.com/tools/sha256-hash-calculator
- To decypher AES encrypted text, use https://www.openssl.org/
- Online cipher tools: https://www.dcode.fr/en
- Various manipulations of text and data: https://gchq.github.io/CyberChef/
```
Useful OpenSSL flags:
-d decrypts data
-a tells OpenSSL that the encrypted data is in base64
-in <filename> specifies the file to decrypt
-out <filename> specifies the file to put the decrypted data in
```

# Walkthrough

## Phase 0 - The Bunny Image

[Link to notebook](./phase0.ipynb)

* white/yellow square = 0, black/blue square = 1

14x14 GRID
```
0 0 1 1 0 1 0 0 1 0 1 1 0 0
1 1 1 1 0 0 1 1 1 1 0 1 0 1
1 1 0 1 1 1 0 1 0 0 1 0 0 1
0 1 1 0 1 0 0 0 0 1 1 1 0 1
0 1 1 0 0 0 1 1 0 0 0 1 1 0
1 0 0 1 1 0 0 0 1 0 0 0 1 1
1 0 0 1 1 1 0 0 0 1 0 0 0 0
1 1 1 0 0 0 0 0 0 0 1 0 0 0
0 0 0 1 1 1 0 1 1 1 1 1 0 1
1 1 1 1 1 1 0 0 1 1 0 0 0 1
1 1 0 1 0 0 0 0 0 0 1 1 0 1
1 1 1 1 0 0 1 1 0 1 0 1 1 0
0 1 0 1 1 1 0 1 0 0 0 1 1 0
0 1 1 0 1 1 0 1 1 0 1 0 1 1
```

White = 0 Black = 1 Yellow = 2 Blue = 3 

14x14 GRID
```
0 0 1 1 0 3 0 0 1 0 1 1 0 2 
1 1 3 1 0 0 1 1 1 0 3 0 1 1
1 1 0 1 1 1 0 3 0 0 1 0 0 1
0 1 1 0 3 0 0 0 0 1 1 1 0 1 
0 3 1 0 0 0 1 1 0 2 0 1 1 0 
1 0 0 1 1 0 2 0 1 0 2 0 1 1 
1 0 0 3 1 1 0 0 0 1 0 2 0 0 
3 1 1 0 0 0 0 0 0 0 1 0 2 0
0 0 0 1 1 3 0 1 1 1 1 1 0 3
1 1 3 1 1 1 2 0 1 1 0 0 0 1 
1 1 0 1 0 0 0 2 0 1 1 0 1 1
1 1 1 1 0 0 1 0 3 0 1 1 0 0
0 3 0 1 1 1 0 1 0 2 0 1 1 0 
0 1 3 0 1 1 0 1 1 0 3 0 1 1
```
* "Follow the white rabbit"
* Unwrap the squares counter-clockwise
* 8 squares per byte, ascii
* result is "gsmg.io/theseedisplanted"

> **Creator's on-chain confirmation** — 2020-04-03, block 624209, two addresses funded
> with the OP_RETURN **"Good job, Neo!"**: 1,000 sat to
> [`148XH2YBmLr4oAJXQcG84FpNYoBmqnVPHQ`](https://mempool.space/tx/364de511fda4a139bc20d356a3e97ff1077987daa23818fcdf1fdca748286990)
> (key = `sha256("gsmg.io/theseedisplanted")` raw) and 1,000 sat to
> [`13HGhjkmKUkP8sk9k63BLmhkxRjy7uK4Rp`](https://mempool.space/tx/722fbf3507b025e7618a4b3764b7b74d67c4d02e24b18f610f8e657d6b69e4cb)
> (key = the same string bit-reversed) — txs `364de511…` and `722fbf35…`.


## Phase 1 - The Warning

[Link to notebook](./phase1.ipynb)

* Post a password on a hidden form to "https://gsmg.io/phase1verification"
* The URL and pictures form lyrics from the song "The Warning" by _Logic_
* The line following "Phase two" is "The flower blossoms through what seems to be a concrete surface"
* password is the line all lowercase, no spaces "theflowerblossomsthroughwhatseemstobeaconcretesurface"
* We are redirected to [http://gsmg.io/choiceisanillusioncreatedbetweenthosewithpowerandthosewithoutaveryspecialdessertiwroteitmyself](http://gsmg.io/choiceisanillusioncreatedbetweenthosewithpowerandthosewithoutaveryspecialdessertiwroteitmyself)

> **Creator's on-chain confirmation** — 2020-03-24, block 622767, tx
> [`bd1b5d81b3eab6d8…`](https://mempool.space/tx/bd1b5d81b3eab6d8aff56ca673852292751cfc24c7effb3afff57ad4b971254f) paid 1,000 sat to
> `1AD2wfwXukZ1kUAy848hTQQ72aSBZPB75r` — the address whose key is `sha256("theflowerblossomsthroughwhatseemstobeaconcretesurface")` — with the OP_RETURN
> **"GSMG.io: are you sure?"**


## Phase 2 - Mr Robot

[Link to notebook](./phase2.ipynb)

### Phase 2.1

* Using the url and the text we get matrix quotes, which leads to "causality" as the password for the AES, and is part 1.
* Decoded AES has Mr. Robot references 
* Parts 2,3,4 words can be found to be "Safenet", "Luna", "HSM"

### Phase 2.2

* Brute force is used to find part 5 being "11110", the real path/reasoning hasn't been discovered or disclosed.
* Part 6 is a reference to the Genesis Block of bitcoin, and directly to a particular line in the source code leading to "0x736B6E616220726F662074756F6C69616220646E6F63657320666F206B6E697262206E6F20726F6C6C65636E61684320393030322F6E614A2F33302073656D695420656854" as part 6
* Part 7 is a chess puzzle where a white piece must be moved without causing check-mate. The final solution is "B5KR/1r5B/2R5/2b1p1p1/2P1k1P1/1p2P2p/1P2P2P/3N1N2 b - - 0 1"
* Putting everything together with the case hints and white space hints we get the final password as "causalitySafenetLunaHSM111100x736B6E616220726F662074756F6C69616220646E6F63657320666F206B6E697262206E6F20726F6C6C65636E61684320393030322F6E614A2F33302073656D695420656854B5KR"
* sha256 of that password is the key to decrypting phase 3

> **Creator's on-chain confirmation** — 2020-03-24, block 622762, tx
> [`117e2796e6c1ab36…`](https://mempool.space/tx/117e2796e6c1ab36ea9a8111e00c02e36d1be0eb1d4faa8b3ab3bf2087b0e321) paid 1,000 sat to
> `1Jqq37KkZEt4F3Dt6qXdtyiMEFBBdawbkJ` — the address whose key is `sha256("causality")` — with the OP_RETURN
> **"GSMG.io: Right, this is causality"**



## Phase 3 - Free Will

[Link to notebook](./phase3.ipynb)

* First riddle refers to The Venus Project and the "thinker" is "Jacque Fresco"
* Second riddle refers to Alice in Wonderland, the answer to the quote is "just one second", password 2 is "giveitjustonesecond"
* Third riddle refers to the "Heisenberg Uncertainty Principle"
* Using the case and space hints we end up with "jacquefrescogiveitjustonesecondheisenbergsuncertaintyprinciple" as a final password

> **Creator's on-chain confirmation** — 2020-03-24, block 622774, tx
> [`62dbb701ee67c3f4…`](https://mempool.space/tx/62dbb701ee67c3f4c75a9b186505c5f46c7e56ac16142bbd3abbc139124e3bc0) paid 1,000 sat to
> `1M5ypvDbp124ZtKPbg3GJg1JqNs1x7TPoN` — the address whose key is `sha256(the 227-character phase-3 answer)` — with the OP_RETURN
> **"GSMG.io: You are here because 227 chars were correct"**


## Phase 3.2 

[Link to notebook](./phase3.2.ipynb)

* First blob is raw bytes that needs to be decoded with IBM EBCDIC 1141
* The resulting string is enciphered with a beaufort cipher (hinted at with "a beautiful strategic position")
* The key for the cipher is hinted at with "why am I here", a quote from the matrix, the next line being the key "thematrixhasyou".
* This reveals the Architect monologue: the speech with systematic word
  substitutions (matrix→puzzle, One→you, architect→me, sixth→last,
  program→basics, Zion→will-to-live; "23 ciphers / 16 encryptions / 7 passwords"
  is the Matrix's "23 individuals, 16 female, 7 male" re-keyed). The creator's
  own lines are spliced in ("take the private key youve earned it", "worth
  hundred fourty of the investment", "youll never finish the last task").
* The numbers are enciphered with a VIC Cipher. The numbers are hinted at earlier with "one for one, four for one", use number 1 and 4.
* The alphabet is given below the numbers "fubcd oracle thingky mvps" which must be modified to remove the second "c" and replaced with either "." or "/", after which, the missing alphabet can be added to give "fubcdora/lethingkymvpszjqwx."
* The VIC plaintext is 91 characters; `DBBI − VIC (mod 26)` contains `YOUWON` at
  zero-based offset 21 (community message 23912, 2024-04-07;
  `tools/gsmg/findings/P00074.md`/`P00075.md`).
* At the end of the plaintext sits an 80-byte AES blob ("phase 3.2.2"). It is
  opened: password = base58check-WIF(Chain1[:32]), where Chain1 = the small
  SalPhaseIon blob under the five raw tokens
  (`matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist`,
  EVP-MD5); plaintext = 79 bytes of high-entropy key material
  (`VERIFICATION.md` §3/§15).
> **Creator's on-chain confirmation** — 2020-03-24, block 622767, tx
> [`2f64b8758f97eb5b…`](https://mempool.space/tx/2f64b8758f97eb5b3c30b4e9b06a408f26dc533732bc88b13077d3b2dd34ed62) paid 1,000 sat to
> `1K23RS1y2fnuZRkhw5nUpFr5Jk5WN11Zeq` — the address whose key is
> `sha256("jacquefrescogiveitjustonesecondheisenbergsuncertaintyprinciple")` — with the OP_RETURN
> **"GSMG.io: phase3.2 pass OK"**

> **Creator's on-chain confirmation** — 2020-03-24, block 622766, tx
> [`496ab2c73a15ce53…`](https://mempool.space/tx/496ab2c73a15ce530518915e27aaa6dcae98490175b4544f8a49c5b90578677d) paid 1,000 sat to
> `18CchrjA3Uzfrzy4DFqao9ric6YfK4hjdc` — the address whose key is
> `sha256(the 149-digit phase-3.2 string)` — with the OP_RETURN
> **"GSMG.io: part of the cipher"**

* Unsolved: the interpretation — the VIC plaintext's role, the 149-digit string,
  and how any of it reaches the prize.

## Decentraland

[Link to notebook](./decentraland.ipynb)

The decentraland hint along with the [2020 hint](#2020-01-14-hint) were the path leading to [SalPhaseIon](#salphaseion)

To solve decentraland hint:
* Go to decentraland location given in image
* Click the box, a sound will play
* Download the sound
* Open in an audio manipulation program
* Split left and right tracks
* Inverse one of the tracks
* Mix both tracks back together to reveal the hint "HASHTHETEXT"

## SalPhaseIon

[Link to notebook](./salphaseion.ipynb)

* split the string into part based upon like encoded strings
* decode the abba string using a=0, b=1, convert binary to ascii string to give "matrixsumlist"
* Split the next few sections using "z" as a separator
* the "agda" and "cfob" string are encoded the same way
    * o=0,a=1,b=2..., hex string -> ascii
    1. agda = lastwordsbeforearchichoice
    2. cfob = thispassword
* the remaining abba string is "enter"
* everything else hasn't been solved

## Cosmic Duality

The cosmic blob opens: password = the XOR of the seven SalPhaseIon token digests
(`matrixsumlist`, `enter`, `lastwordsbeforearchichoice`, `thispassword`,
`matrixsumlist`, `yourlastcommand`, `secondanswer`), EVP-MD5 → 1,327 bytes
(`VERIFICATION.md` §3). Its plaintext reduces to the half/better-half checkpoint
keys, which match no puzzle-owned address — no prize-bearing reading yet.

# Further Hints and 2020-present Timeline

At the end of 2019, and early 2020, no one had publicly made progress passed the AES blob in phase 3.2. The following are either official hints, or various quotes that _might_ be hints.

## 2020-01-14 Hint

The creator gave a hint on the Telegram group on 2020-01-14:

![Roses are red](hints/2020-01-14-roses-are-red.png)

```
Roses are White but often Red.
Yellow has a number and so does Blue.
Go back to the first puzzle piece without further ado.

It might have shown you only one door, beware that the rabbits nest may contain a whole lot more.

Hush hush.
```

Unfortunately, no one publicly managed to decode it

## 2020-02-20 Hint

The creator gave a second hint: a screenshot from within [decentraland](https://decentraland.org/) at -41,-17 

![Decentraland hint](hints/decentraland-tg.png)

See how it's solved [here](./decentraland.ipynb)

## 2020-04-08

Not an official hint, and could be Jrk trolling

![Humph. Hope, it is the quintessential human delusion, simultaneously the source of your greatest strength, and your greatest weakness.](hints/2020-04-08.png)

> Humph. Hope, it is the quintessential human delusion, simultaneously the source of your greatest strength, and your greatest weakness.

## 2020-05-11

Bitcoin halving. Half of the prize was moved to [17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa](https://www.blockchain.com/explorer/addresses/BTC/17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa)

And Jrk mentions a second door.
```
Let's see what bitcoin is worth the next halving and who knows what you'll find after opening the 2nd door. The price is in half, but what does it mean 🤔.
```

![Alt text](hints/2020-05-11.png)

## 2020-06-07

The first public mention of SalPhaseIon (in the `#Crypto_Puzzles` discord channel)

![Alt text](hints/2020-06-07-salph-discord.png)

## 2020-08-02

Another mention of the extra door

![Alt text](hints/2020-08-02.png)

## 2021-01-21

Jrk hinting that people have reached the final stage. It can be seen from the Telegram chat, and discord chat - in retrospect - that some groups may have reached the final stage in late 2020, but did not publicly declare it. This is the first time it was confirmed someone had reached it.

![Alt text](hints/2021-01-21.png)

## 2021-02-12

The first mention of SalPhaseIon in Telegram

![Alt text](hints/2021-02-12-salph-mention.png)



## 2021-03-01

We get confirmation that spelling errors are not significant.

![Alt text](hints/2021-03-01-spelling-hint.png)

And we find out that there is a "prime part"

![Alt text](hints/2021-03-01-primes.png)

## 2021-03-14

More confirmation of salphaseion being the last phase.

![Alt text](hints/2021-03-14.png)

## 2021-04-01

An April Fools Hint. This might not be a real hint
```
R=18
A=1
B=2

Telegram message seems to debunk this.
```
![Alt text](<hints/2021-04-01-april fool.png>)

## 2021-04-16

The contents of SalphaseIon leak to telegram

![Alt text](hints/2021-04-16-salph.png)

## 2021-05-06

The instructions for salph are finally revealed "hash the text on the image"

![Alt text](<hints/2021-05-06-salph instructions.png>)

### Discussion
It is revealed that the way to get to salphaseion is by taking all the text on the initial image - including the bitcoin address - and then taking a hash of hte result will give you the url needed to enter salphaseion.
```python
>>> import hashlib
>>> h = hashlib.sha256()
>>> h.update('GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe'.encode())
>>> h.hexdigest()
'89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32'
```

And so [https://gsmg.io/89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32](https://gsmg.io/89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32) is the link to SalPhaseIon

> **Creator's on-chain confirmation** — 2020-03-24, block 622762, tx
> [`3891dd146dce36ed…`](https://mempool.space/tx/3891dd146dce36ed7f97e5476aa3cd427ebc9a8535ce6353b72309b28e686ced) paid 1,000 sat to
> `1GyT5WrLYpwFkuiVoPDJZa1Q6jtjbjuBff` — the address whose key is
> `sha256("1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe")` — the prize address itself — with the OP_RETURN
> **"GSMG.io: do you beleive me you need it?"**

See how to [solve it here](./salphaseion.ipynb)

## 2021-12-02 Hint

Another Official hint

```
There is
Another
D
O
O
R
```

![The 2021-12-02 hint — Jrk Bgrt: "There is / Another / D / O / O / R"](hints/2021-12-02-another-door-hint.png)

## 2021-12-26 Christmas Hint

Another Official Hint

![Alt text](hints/2021-12-25-hint.png)

## 2022-12-10

Picture of a book called Cosmic Duality

![Alt text](hints/2022-12-10-cosmic.png)

Book cover:

![Alt text](hints/cosmic-duality-book.png)

## 2023-01-09

Confirmation that prime number is important 

![Alt text](hints/2023-01-09-prime-number.png)

## 2023-01-12 - Hint

The theory of everything is a hint

![Alt text](<hints/2023-01-12-theory of everything.png>)


## 2023-02-23 - Official Hint

A seemingly binary string was posted as a hint, It's decoded to 
```
yellow blue primes matrix sumlist last words before archichoice yinyang 
we wont give away thepassword its in front of  your eyes but youre 
not seeing it very last step is a true give away promised
```

![Alt text](hints/2023-02-23.png)


## 2023-08-03 Hint

"Are you really looking for just the btc...?"

![Alt text](hints/2023-08-03-1.png)

"the hardest part is done."

![Alt text](hints/2023-08-03-2.png)

### Discussion
It can be noted that the "..." we see in puzzles shows up, and might be replaced with "key". The whole sentence can be reinterpreted as meaning "Look for the key"


## 2023-08-06 Hint

![Alt text](hints/2023-08-06-1.png)

![Alt text](hints/2023-08-06-2.png)

![Alt text](hints/2023-08-06-3.png)

![Alt text](hints/2023-08-06-4.png)

## 2024-04-10

![alt text](hints/2024-04-10.png)

## 2024-04-19 Second halving

![alt text](hints/2024-04-19-1.png)

![alt text](hints/2024-04-19-2.png)

## 2026-01-01 New Year's Hint

![new years hint](hints/2026-01-01-new-year-hint.png)

### Decode

Use a simple ["binary to ascii" conversion](https://gchq.github.io/CyberChef/#recipe=From_Binary('Space',8)&input=MDEwMDEwMDAgMDExMDAwMDEgMDExMTAwMDAgMDExMTAwMDAgMDExMTEwMDEgMDAxMDAwMDAgMDExMDExMTAgMDExMDAxMDEgMDExMTAxMTEgMDAxMDAwMDAgMDExMTEwMDEgMDExMDAxMDEgMDExMDAwMDEgMDExMTAwMTAgMDAxMDAwMDEgMDAxMDAwMDAgMDEwMDExMDEgMDExMDAwMDEgMDExMDEwMTEgMDExMDAxMDEgMDAxMDAwMDAgMDExMTAxMDAgMDExMDEwMDAgMDExMDAxMDEgMDAxMDAwMDAgMDExMDAwMTAgMDExMDAxMDEgMDExMTAwMTEgMDExMTAxMDAgMDAxMDAwMDAgMDExMDExMTEgMDExMDAxMTAgMDAxMDAwMDAgMDExMDAxMDEgMDExMTAxMTAgMDExMDAxMDEgMDExMTAwMTAgMDExMTEwMDEgMDExMTAxMDAgMDExMDEwMDAgMDExMDEwMDEgMDExMDExMTAgMDExMDAxMTEgMDAxMDExMTAgMDAxMDAwMDAgMDEwMDExMTEgMDExMDEwMDAgMDAxMDExMDAgMDAxMDAwMDAgMDExMDAwMDEgMDExMDExMTAgMDExMDAxMDAgMDAxMDAwMDAgMDExMDEwMDAgMDExMDAxMDEgMDExMTAwMTAgMDExMDAxMDEgMDAxMDAxMTEgMDExMTAwMTEgMDAxMDAwMDAgMDExMDAwMDEgMDAxMDAwMDAgMDAxMDAwMTAgMDExMTAxMDAgMDExMDEwMDEgMDExMDExMTAgMDExMTEwMDEgMDAxMDAwMDAgMDExMDEwMDAgMDExMDEwMDEgMDExMDExMTAgMDExMTAxMDAgMDAxMDAwMTAgMDAxMDAwMDAgMDAxMTExMDAgMDAxMTAwMTEgMDAxMDExMTA)


Copyable:
> 01001000 01100001 01110000 01110000 01111001 00100000 01101110 01100101 01110111 00100000 01111001 01100101 01100001 01110010 00100001 00100000 01001101 01100001 01101011 01100101 00100000 01110100 01101000 01100101 00100000 01100010 01100101 01110011 01110100 00100000 01101111 01100110 00100000 01100101 01110110 01100101 01110010 01111001 01110100 01101000 01101001 01101110 01100111 00101110 00100000 01001111 01101000 00101100 00100000 01100001 01101110 01100100 00100000 01101000 01100101 01110010 01100101 00100111 01110011 00100000 01100001 00100000 00100010 01110100 01101001 01101110 01111001 00100000 01101000 01101001 01101110 01110100 00100010 00100000 00111100 00110011 00101110

Decoded: 
> Happy new year! Make the best of everything. Oh, and here's a "tiny hint" <3.

### Observations

- Each message is purposely 1 minute apart
- Again, we're given binary text
- There's mention of a hint, but what the hint is referring to is ambiguous.

### AES Blob

The following follows the same formatting as previous openssl base64-encoded AES blobs that we encounted in previous stages
> U 2 F s d G V k X 1 8 6 t Y U 0 h V J B X X U n B U O 7 C 0 + X 4 K U W n W k C v o Z S x b R D 3 w N s G W V H e f v d r d 9 z
> Q v X 0 t 8 v 3 j P B 4 o k p s p x e b R i 6 s E 1 B M l 5 H I 8 R k u + K e j U q T v d W O X 6 n Q j S p e p X w G u N / j J

Final Phase: Cosmic Duality AES Decryption
*(⚠️ the token list below is a corrupted retelling — `sha256`/`theone` are wrong; the verified
recipe is `matrixsumlist, enter, lastwordsbeforearchichoice, thispassword, matrixsumlist,
yourlastcommand, secondanswer` — see `VERIFICATION.md` §3/§29. The "redacted readable plaintext"
quotes are not what the verified decryption produces.)*
The 7 tokens form the password for the AES blob (Base64 "Salted__" header in cosmic_duality.txt):

matrixsumlist
enter
lastwordsbeforearchichoice
thispassword
matrixsumlist
sha256
theone

Key Derivation:

Compute SHA-256 hash of each token (32 bytes each).
Sequentially XOR the hashes: key_1 XOR key_2 XOR ... XOR key_7 = 32-byte pre-key.
Apply EVP_BytesToKey(pre-key + 8-byte salt) to generate AES-256 key/IV.

Decrypted Output (Partial, 1327 bytes; SHA-256: 4f7a1e4efe4bf6c5581e32505c019657cb7b030e90232d33f011aca6a5e9c081):

"THE [redacted] SUM OF ALL CHOICES CONVERGING HERE"
"THE [redacted] ARCHITECTS CHOICE WAS NEVER YOURS"
"[redacted] FAILED..."
"HALF AND BETTER HALF NEED FUNDS TO LIVE"
"WHEN [redacted] BACK WITH [redacted] RETURNED"
"FINAL CHOICE AND ITS YOURS TO MAKE"
"Interesting. Most interesting… [redacted] you uncovered in Phase Three."
BTC addresses: 1Hxxxxxx (balance: 0 BTC), 1Bxxxxxx (balance: 0 BTC).
"Complete the [redacted]th attempt. The f[redacted]. If in doubt, ask the architect… or not?"


## Summary (2026-12-12)

**Resolved — every decryption in the chain:**

| Stage | Result | Walkthrough |
|---|---|---|
| Phase 0 | the 14×14 pixel rabbit → `gsmg.io/theseedisplanted` | [phase0.ipynb](phase0.ipynb) |
| Phase 1 | Logic's *The Warning* → `theflowerblossomsthroughwhatseemstobeaconcretesurface` | [phase1.ipynb](phase1.ipynb) |
| Phase 2 | the 7 parts (`causality`+`Safenet`+`Luna`+`HSM`+`11110`+genesis hex+chess FEN) → `1a57c572…` | [phase2.ipynb](phase2.ipynb) |
| Phase 3 | `jacquefresco`+`giveitjustonesecond`+`heisenbergsuncertaintyprinciple` → `250f3772…` | [phase3.ipynb](phase3.ipynb) |
| Phase 3.2 text | EBCDIC 1141 → Beaufort(`THEMATRIXHASYOU`) → the Architect monologue (1,539 letters, with a systematic substitution map) | [phase3.2.ipynb](phase3.2.ipynb) |
| Phase 3.2 numbers | the straddling checkerboard → the 91-letter INCASE… message; the VIC plaintext (91 chars; DBBI−VIC contains YOUWON) | [phase3.2.ipynb](phase3.2.ipynb) |
| Decentraland | L−R audio → `HASHTHETEXT` (CID-verified scene + source map recovered) | [decentraland.ipynb](decentraland.ipynb) |
| SalPhaseIon | access `89727c…`; the tokens decoded; the Bifid step (`DBIFHCEG`, period 570) → the 256-symbol object | [salphaseion.ipynb](salphaseion.ipynb) |
| **The three endgame AES blobs** | **ALL OPEN** (the reproduced MD5 chain): Chain1 (the five tokens raw) → Chain2 (WIF(Chain1[:32])) → cosmic (the seven-token XOR) — 79/79/1,327 B | [`scripts/verify_chain.py`](scripts/verify_chain.py) · [`VERIFICATION.md`](VERIFICATION.md) §3/§15 |

**Not resolved — the actual remaining surface:**

1. **The interpretation/route** — the opened plaintexts are high-entropy key material matching
   no puzzle-owned address (2,802 pairs + 16 combines + ~9.1M replay candidates: 0). The missing
   piece is the *operation* connecting them.
2. **The two-keys combine** — the creator: two private keys, both findable by solving.
3. **The yin-yang / next phase** — creator-named ("2 hours max" once reached).
4. **dbbi/faed** — the creator-named *"side quest"*: still unread (the L5 digest-shape lead,
   the Bifid "btcseed", the Hill leads — all null so far).

**Retracted (no longer open):** the "third door" (`1NULY7…` = the vs-kangaroo-hybrid tool's
tip address, source-verified), the urlblob (solver-made), the audio_3 "tiny nudge" (room
tone), the tiles' off-colour layer (antialiasing), the pad-1 fluke class.

**Where the current record lives:** `VERIFICATION.md` (§1–§34), `TIMELINE.md`,
`ENDGAME.md`, and the per-stage notebooks.
