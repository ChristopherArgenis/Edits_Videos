#!/usr/bin/env python3
"""Marcas de tiempo por palabra (faster-whisper) para sincronizar gráficos con la voz.
Uso: python3 marcas_palabras.py salida.json s1.wav s2.wav ...   -> {"s1": [[t, "palabra"], ...]}
"""
import json, os, subprocess, sys, tempfile
import soundfile as sf
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
res = {}
for f in sys.argv[2:]:
    tmp = os.path.join(tempfile.mkdtemp(), "x.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-ar", "16000", "-ac", "1", tmp], check=True)
    a, _ = sf.read(tmp, dtype="float32")  # pasar arreglo evita el error de PyAV con 'metadata_errors'
    segs, _ = m.transcribe(a, language="es", word_timestamps=True)
    res[os.path.splitext(os.path.basename(f))[0]] = [[round(w.start, 2), w.word.strip()] for s in segs for w in s.words]
json.dump(res, open(sys.argv[1], "w"), ensure_ascii=False)
