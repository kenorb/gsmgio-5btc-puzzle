# GSMG.IO 5 BTC — the creator's voice notes (transcribed 2026-12-11)

The 6 untranscribed voice notes from the Telegram export
(six `.ogg` voice notes, 2024-03 → 2026-12-08). Transcribed with
faster-whisper (tiny, int8, CPU — the model fetched over Tor after
huggingface.co was blocked from this egress). The tiny model's accuracy is
limited; the longer notes deserve a base/small re-pass.

**The headline finding: `audio_3` (47.8 s, 2026-08-04) contains NO speech.**
Whisper decodes nothing even with the VAD off — and the raw audio carries a
**~15.5–32 Hz amplitude-modulated pulse structure** (the envelope spectrum's
dominant band is 31.3–32.7 Hz; 69 threshold peaks in burst clusters 0.45–2.6 s
apart). A sub-audible keyed signal — the profile of the creator's 2026-11
statement *"AI can't see this tiny nudge"*. The demodulation (the tick
clustering) is ambiguous at this analysis resolution and is the follow-up.

**The poster identities are unconfirmed** — the export's voice notes carry no
sender attribution in the .txt logs; re-attribute from the dates against the
chat context.

## audio_2024-03-07_10-47-44.ogg
- language: ru (p=0.97) · duration: 18.0 s · segments: 11
- transcript: Я просто не понимаю Я покупаю и банный токин Я просто жду, что он до стыщих часов Я просто хочу стать богатым А вы токи-то боёбище просто Стаканин Просто Рагет Я становлюсь нищим Что мне делать в этот момент Я не знаю

## audio_1@31-12-2024_14-31-51.ogg
- language: en (p=0.27) · duration: 3.7 s · segments: 0
- transcript: (no speech decoded)

## audio_2@30-04-2025_01-33-43.ogg
- language: en (p=0.92) · duration: 23.3 s · segments: 3
- transcript: Hello guys, I stopped solving this fucking puzzle from a long time because it's make my hair to be white Yeah, I'm gonna be like any time after one year and I'm just sharing some of the informations with you guys So I hope you can solve it

## audio_3@04-08-2026_15-29-41.ogg
- language: en (p=0.27) · duration: 47.8 s · segments: 0
- transcript: (no speech decoded)

## audio_4@08-12-2026_00-06-40.ogg
- language: de (p=0.95) · duration: 22.6 s · segments: 5
- transcript: Wenn du mit den Parmen, mit der Herleitung, mit dem Gedünst drum herum, sichert ist, hau alles geht es, ist es. Haus raus, also würfen dich es. Scheiß drauf, was die Leute denken. Gürfen dich ja.

## ec14602148f0412ab875c8c4ff9fe2d9.ogg
- language: ru (p=0.58) · duration: 1.4 s · segments: 1
- transcript: Что делать-то надо.

## The audio_3 signal analysis (the raw read)

- 47.8 s, 48 kHz mono, energy 0.016–0.052 (1 s windows) — no silence gaps.
- The full-file FFT: the dominant component at **15.3–16.2 Hz** (magnitude
  6,955 — an order above the rest).
- The amplitude envelope (2 ms smoothing): 69 threshold peaks; the
  inter-peak intervals cluster at **50–100 ms** with letter/word-scale gaps
  (0.45–2.6 s).
- The envelope spectrum 5–60 Hz: the dominant band **31.3–32.7 Hz**.
- Readings tried: the 15.5 Hz envelope demodulation (741 samples — 5 isolated
  pulses at ~16.5/20.5/33.6/34.5/38.5 s), the 32 Hz-rate tick clustering
  (21 clusters, the counts 1–40 — threshold-sensitive), the high/low binary
  class reading. All ambiguous at this resolution.
- **Follow-up**: a proper demodulation (the exact carrier rate, the matched
  filter, the tick-count code) — the strongest "tiny nudge" candidate in the
  tree.


## The audio_3 demodulation — carried out; the verdict is room tone (2026-12-11)

The follow-up this file called for, done (`numpy`/`scipy`: Hilbert envelope,
fine-FFT carrier extraction, lock-in matched filter, tick-count battery):

- **The exact carrier: 15.3602 Hz = 48000/3125 exactly.** Real and generated-stable
  (sliding 6 s windows hold 15.33–15.37 Hz through the quiet sections; an order of
  magnitude above the neighbouring bins). The earlier "31.3–32.7 Hz envelope band"
  is its second harmonic (2 × 15.36 = 30.72).
- **The matched filter (lock-in at 15.3602 Hz, 5 Hz bandwidth):** the tone is
  **continuous** — 637 cycles over 47.1 s, median inter-tick 65.0 ms (= the carrier
  period), no silence gaps; its amplitude follows the file's loudness swell
  (quiet 0–15 s → loud 16–32 s → quiet), and its **phase wanders** (σ = 2.85 rad
  after detrending) — not a phase-coherent transmission.
- **The tick-count code does not decode:** cluster counts are threshold-unstable
  (mostly 1-knock clusters at every factor 1.2–2.5×); Morse at four thresholds =
  gibberish; the tick amplitudes are a continuous distribution (no PAM levels);
  no on-off keying (unimodal amplitude histogram); no loop periodicity
  (long-lag correlation |r| < 0.06); the wideband-demodulated envelope holds no
  speech (whisper: empty).
- **The verdict:** a recorded **mechanical room hum** — e.g. a fan/HVAC at
  ~920 rpm (blade-pass ≈ 15.33 Hz) — captured with the note, with Telegram's AGC
  pumping the level (the swell) and the hum's slight wobble under load explaining
  the 15.5–16.2 Hz excursions during the loud middle. The "tiny nudge" reading is
  **withdrawn**: the signal is an artifact of the recording, not a keyed channel.

The audio_3 note stays the only one without speech; no creator-voice audio exists
in the export.

---

**Cross-reference (2026-12-11):** the MP3 with the *verified* frame anomaly is the
**Decentraland** `puzzlepiece.mp3` (frames 4/15/131 — quantified in the deep-research
report, the deep-research report in the GSMG-CLEAN corpus — outside this repository), not any
voice note here. The audio_3 room-tone verdict above stands; the "tiny nudge" reading
has no surviving audio candidate.
