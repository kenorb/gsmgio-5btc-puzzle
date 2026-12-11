# Decentraland audio container — 2026-09-16

**No final password found.** The known message from the spectrogram is
`HASHTHETEXT`. This round examined metadata, frame boundaries and regions
not allocated to the compressed audio; it did not redo the visual analysis
of the signal.

## Source and reproduction

Preserved file: `../decentraland/puzzlepiece.mp3`, 212,031 bytes,
SHA256 `ef17a96dce37b4dd7cbf79f210c5cbaf37fcae60e5faf8004de4e0832bd0dfee`.
It is identical to `sounds__puzzlepiece.mp3`. The `entity.json` manifest associates
`sounds/puzzlepiece.mp3` with the CID `QmeRy5MjmEZ2W6J3DwhQfht5HKBKXBFpoGzSkzmjeGKiDK`.
There was no new acquisition from the network in this round.

At the repository root, with Node and FFmpeg available on the WinGet path:

```powershell
node solver/mp3_container_audit.cjs _work/mp3_container_reproduction
```

The destination must be new. The script preserves the original and produces the
complete records in `audit.json`, `frames.json`, `unused_main_data.json`
and `ffprobe.json`.

## Results

- ID3v2.2.0 occupies the first 4,096 bytes. It contains only `TSS` and two
  `COM` frames: the Logic Pro X version, `iTunNORM` and `iTunSMPB`. Their exact bytes,
  including NULs and spaces, are in `audit.json`. The remaining 3,815 bytes
  of the ID3 block are zero.
- 199 MPEG-1 Layer III frames follow with no gaps up to byte 212,031.
  There are no bytes attached after the last frame. All use 320 kbps, 44.1 kHz
  and joint stereo. FFprobe confirmed every position, size and duration.
- The private bits of the header and of side info are zero in all frames,
  as are copyright, original and emphasis. Mode extension varies between
  0 and 2; the records preserve that variation, without interpreting it as text.
- 179 frames have one padding byte and 20 have none. The entire sequence
  corresponds to the compensation of the `44/49` frame-size fraction, with
  phase 43. This observation does not prove which algorithm the encoder used.
- Every `main_data_begin` is zero. The four `part2_3_length` values
  of each frame delimit its audio regions. In the 200,771 bytes of
  aggregated payload, the **121,875 bits outside those allocations are all zero**,
  distributed across 199 regions. This also explains the zeros at the end of the MP3:
  they are inside the last frame, not in an attached file.
- FFmpeg decoded all frames without error: 229,248 samples per channel.
  The `iTunSMPB` values are arithmetically consistent:
  `528 + 2708 + 226012 = 229248`.
- The literal signatures `Salted__`, `U2FsdGVk`, ZIP, PNG
  or PDF do not appear in the file. That signature search, on its own, does not
  exclude encrypted content or another encoding.

Six controls detected an appended trailer, a truncated frame, altered ID3
padding, altered private bits in both places and a flipped bit
in an unallocated area. An independent Python implementation, without
importing the JavaScript parser, checked all the offsets, sizes,
lengths and backpointers. A per-bit allocation mask confirmed
the 121,875 zeros. Result in `independent_verification.json`.

## Limits and references

The result does not exclude steganography in the coefficients, parities or
transformations of the signal. Nor does it authenticate the numeric values
of the metadata as a password. No new grounded AES candidate was obtained.
The historical description of Decentraland as completely "closed" was
qualified: what is known is the recovered message and the tests performed.

The ID3 format was checked against the primary implementation in
[Mutagen](https://raw.githubusercontent.com/quodlibet/mutagen/main/mutagen/id3/_tags.py).
The MPEG layout and the size formula are in the
[Mutagen MP3 parser](https://raw.githubusercontent.com/quodlibet/mutagen/main/mutagen/mp3/__init__.py).
The side info and reservoir reading was checked against
[minimp3](https://raw.githubusercontent.com/lieff/minimp3/master/minimp3.h),
functions `L3_read_side_info` and `L3_restore_reservoir`. No downloaded code
was executed.
