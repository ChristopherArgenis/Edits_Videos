#!/usr/bin/env python3
"""Narración TTS offline en español (Piper) por escena.

Uso: python3 tts_piper.py textos.json voces/es_MX-claude-high.onnx salida/
textos.json: {"s1": {"text": "...", "tts": "texto con pronunciación ajustada (opcional)"}, ...}
Genera <escena>.wav normalizado a -16 LUFS (voz para video).
"""
import json, subprocess, sys, os
textos, modelo, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
for k, v in json.load(open(textos)).items():
    raw = os.path.join(out, f"{k}_raw.wav"); fin = os.path.join(out, f"{k}.wav")
    subprocess.run(["python3", "-m", "piper", "-m", modelo, "-f", raw, "--length-scale", "0.82",
                    "--sentence-silence", "0.22"], input=v.get("tts", v["text"]).encode(), check=True, capture_output=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                    "atempo=1.05,highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=120,loudnorm=I=-16:TP=-1.5:LRA=7",
                    "-ar", "48000", fin], check=True)
    print(k, fin)
