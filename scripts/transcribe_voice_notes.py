#!/usr/bin/env python3
"""Transcribe the six GSMG voice notes (faster-whisper, CPU int8)."""
from faster_whisper import WhisperModel
import os
import time
import glob

FILES = sorted(glob.glob(
    "hints/voice/*.ogg"))

model = WhisperModel("/tmp/faster-whisper-small", device="cpu", compute_type="int8")
for f in FILES:
    name = f.split("/")[-1]
    t0 = time.time()
    try:
        segments, info = model.transcribe(f, beam_size=5)
        text = " ".join(s.text.strip() for s in segments)
        print(f"== {name} ({info.duration:.0f}s audio, {time.time()-t0:.0f}s)", flush=True)
        print(text, flush=True)
        print(flush=True)
    except Exception as exc:
        print(f"== {name} ERROR: {exc}", flush=True)
