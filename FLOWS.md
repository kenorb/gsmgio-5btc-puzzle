# GSMG.IO 5 BTC Puzzle — phase flows

Flow diagrams of how the puzzle's stages connect. Read together with the
[README walkthrough](README.md), the [endgame report](ENDGAME.md) and
[`VERIFICATION.md`](VERIFICATION.md).

Status marks: **✅** solved and creator-verified (on-chain or reproduced) ·
**🔶** opened/decoded but not yet connected to the prize · **⬜** open.

## 1. The web chain — Phase 0 to SalPhaseIon

The solver's path through the published pages. Every solid edge is a
replayable transition (the full chain replays end to end from archived
material under the creator's own convention: password = lowercase hex
SHA-256 of the answer).

```mermaid
flowchart TD
    P0["✅ Phase 0 — the bunny image<br>gsmg.io/puzzle · live 2019-04-13"]
    P1["✅ Phase 1 — The Warning<br>gsmg.io/theseedisplanted<br>8 tiles + hidden form"]
    P2["✅ Phase 2 — Mr Robot<br>choiceisanillusion… page"]
    P21["✅ Phase 2.1 — matrix quotes<br>causality · Safenet · Luna · HSM"]
    P22["✅ Phase 2.2 — 11110 · genesis hex · chess FEN"]
    P3["✅ Phase 3 — Free Will<br>three riddles"]
    P32["✅ Phase 3.2 — the locks<br>EBCDIC 1141 → Beaufort THEMATRIXHASYOU"]
    ARC["✅ the Architect speech<br>the creator's instruction sheet"]
    VIC["✅ the VIC cipher<br>IN CASE YOU MANAGE TO CRACK THIS…"]
    DEC["✅ Decentraland scene<br>split L/R, invert, remix"]
    DOOR["✅ the SalPhaseIon door<br>gsmg.io/89727c598b…<br>access = sha256 of GSMGIO5BTCPUZZLECHALLENGE1 + prize address"]
    SPI["🔶 the SalPhaseIon page — the letter stream"]
    TOK["✅ the tokens<br>matrixsumlist · enter ·<br>lastwordsbeforearchichoicethispassword ·<br>shabef = sha256 · anstoo → secondanswer"]
    BIF["⬜ the Bifid step<br>square DBIFHCEG, period 570<br>→ the 256-symbol object dbbi/faed"]
    BLK91["⬜ the 91-char block"]
    BLOB1["🔶 the small AES blob<br>80-byte lock #1 · salt 3ab585348552415d"]
    DUAL["🔶 the large Dualite blob"]

    P0 -->|"spiral unwrap · 8 squares per byte"| P1
    P1 -->|"form password = theflowerblossomsthroughwhatseemstobeaconcretesurface"| P2
    P2 --> P21
    P21 --> P22
    P22 -->|"sha256 of the 7-part password"| P3
    P3 -->|"sha256 of the 227-char answer"| P32
    P32 --> ARC
    P32 --> VIC
    DEC -.->|"HASHTHETEXT — side key material"| SPI
    ARC -->|"the 149-digit string + the next lock inline"| DOOR
    VIC -->|"the checkpoint message"| DOOR
    DOOR --> SPI
    SPI --> TOK
    SPI --> BIF
    SPI --> BLK91
    SPI --> BLOB1
    SPI --> DUAL
```

Side facts not drawn as edges:

- **The creator's on-chain confirmations** (2020-03-24, one day, six planted
  addresses keyed by `sha256(stage answer)` with the answer in the OP_RETURN)
  verify Phases 0–3.2 independently of the web chain — see the README's
  confirmation blocks and [`TIMELINE.md`](TIMELINE.md).
- **Decentraland** sits outside the page chain: its product (`HASHTHETEXT`)
  is key material used in constructions, not a URL transition.
- The live `/theseedisplanted` (2026) re-serves the eight creator-era tiles
  plus the phase-1 form; the bunny-hunter comments (added ~2024-10) mark it
  "the next phase" — no new puzzle content since 2020.

## 2. The endgame blob chain — the reproduced MD5 chain (2026-12-10)

How the three endgame AES blobs open. Every link is EVP-**MD5**-derived and
reproduced end to end (`VERIFICATION.md` §3–§4) — but **no chain value
matches any puzzle-owned address**: the chain opens the locks without
reaching the prize.

```mermaid
flowchart TD
    TOK5["the five SalPhaseIon tokens raw<br>matrixsumlist · enter · lastwordsbeforearchichoicethispassword ·<br>thispassword · matrixsumlist"]
    BLOB1["🔶 the small SalPhaseIon blob<br>80-byte lock #1"]
    C1["🔶 Chain1 — 79 bytes<br>high-entropy key material"]
    P322["🔶 the phase-3.2.2 blob<br>80-byte lock #2"]
    C2["🔶 Chain2 — 79 bytes"]
    CH4["🔶 chain4 — 1,151 bytes<br>31-byte header + 35 × 32-byte blocks"]
    TOK7["the seven token digests XORed<br>matrixsumlist · enter · lastwords… · thispassword ·<br>matrixsumlist · yourlastcommand · secondanswer"]
    COS["🔶 Cosmic Duality plaintext — 1,327 bytes"]
    MAT["the first 103 × 103 bits<br>row sums + column sums, offset +7"]
    B38["base-38 decode → 68 bytes<br>= half 32 + better-half 32 + trail 4"]
    CHK["🔶 the checkpoint addresses<br>1JG648yaB… · 145ZQ9siL…<br>funded 2026-02, swept 2026-12 — solver-funded"]
    PRIZE["❌ the prize address<br>1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe<br>1.256… BTC unmoved"]

    TOK5 -->|"EVP-MD5"| BLOB1
    BLOB1 -->|"opens under the five raw tokens"| C1
    C1 -->|"password = base58check-WIF of Chain1 first 32 bytes"| P322
    P322 --> C2
    C1 -->|"Chain1 bytes 64-79 + Chain2 bytes 64-79 + Cosmic bytes 64-66"| CH4
    TOK7 -->|"XOR of the SHA-256 digests = the cosmic password"| COS
    COS --> MAT
    MAT --> B38
    B38 --> CHK
    CHK -.->|"no puzzle-owned address reached"| PRIZE
    C1 -.->|"2,802 candidate/serialization pairs + 16 combine constructions: 0 matches"| PRIZE
```

Reading notes:

- **The chain is real but does not pay.** Both 80-byte locks OPEN with the
  claimed hashes; the checkpoint keys derive exactly — and their addresses
  are solver-funded (an OP_RETURN announcement campaign), not creator
  paths. The prize address held its balance untouched through all of it.
- **The provenance is solver-side.** Nothing in Chain1/Chain2/chain4/cosmic
  reaches an address the creator funded; the derivation class (EVP-MD5) is
  the one the certified oracle proves wrong on every blob with a known
  password — the recipe is recorded so the negative stays reproducible.
- **The retracted lead.** The "third door" address `1NULY7DhzuNvSDtPk…` was
  identified 2026-12-11 as the vs-kangaroo-hybrid tool's tip address (the
  creator tipping the tool author) — no puzzle preimage exists; it is
  deliberately not drawn here.
- **What actually remains** (see [`ENDGAME.md`](ENDGAME.md)): the
  interpretation/route from the opened plaintexts to a puzzle-owned
  address, the two-keys combine, and the yin-yang/next-phase question —
  each needing a rule of the creator's from the 2020 window read on a
  non-textual object, or a fresh hint.
