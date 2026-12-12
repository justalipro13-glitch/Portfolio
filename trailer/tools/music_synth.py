"""Musique originale de secours, entièrement synthétisée (aucun échantillon externe).
python3 music_synth.py durée_en_s sortie.wav
Nappes + piano en arpèges + basse + pulsation légère qui monte par sections, réverbération.
"""
import sys
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR = 44100
D = float(sys.argv[1]) if len(sys.argv) > 1 else 400
OUT = sys.argv[2] if len(sys.argv) > 2 else 'music.wav'
BPM = 92
beat = 60 / BPM
bar = 4 * beat
N = int(D * SR)
rng = np.random.default_rng(7)


def mtof(m):
    return 440 * 2 ** ((m - 69) / 12)


# Progression (ré majeur) : D  A  Bm  G  |  Em  G  D  A
PROG = [[50, 57, 62, 66], [45, 57, 61, 64], [47, 54, 59, 62], [43, 55, 59, 62],
        [40, 55, 59, 64], [43, 55, 59, 62], [50, 57, 62, 66], [45, 57, 61, 64]]

L = np.zeros((N, 2))


def add(sig, t0, pan=0.0, g=1.0):
    i = int(t0 * SR)
    if i >= N:
        return
    sig = sig[:N - i] * g
    L[i:i + len(sig), 0] += sig * np.sqrt(0.5 * (1 - pan))
    L[i:i + len(sig), 1] += sig * np.sqrt(0.5 * (1 + pan))


def env(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def pad(freqs, d):
    n = int(d * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.11):
            ff = f * 2 ** (det / 12)
            s += np.sin(2 * np.pi * ff * t + rng.random() * 6) * 0.6 + 0.25 * np.sin(4 * np.pi * ff * t)
    sos = butter(2, 1800, 'low', fs=SR, output='sos')
    return sosfilt(sos, s) * env(n, d * 0.35, d * 0.35) / (len(freqs) * 3)


def piano(f, d=2.2):
    n = int(d * SR)
    t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * t) * (0.6 ** (k - 1)) * np.exp(-t * (2.2 + k * 0.9)) for k in range(1, 6))
    return s * env(n, 0.004, 0.3)


def bass(f, d):
    n = int(d * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)
    return s * np.exp(-t * 0.8) * env(n, 0.01, 0.2)


def kick():
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 50 + 90 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def shaker():
    n = int(0.08 * SR)
    s = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 60)
    return sosfilt(butter(2, 6000, 'high', fs=SR, output='sos'), s)


nbars = int(D / bar) + 1
for b in range(nbars):
    t0 = b * bar
    ch = PROG[b % 8]
    sec = t0 / D                     # 0 → 1 au fil du film
    # intensité : calme au début, montée au milieu, retombée douce à la fin
    inten = 0.35 + 0.65 * np.sin(np.pi * min(1, sec * 1.05)) ** 1.2
    add(pad([mtof(m) for m in ch[1:]], bar * 1.15), t0, 0, 0.55)
    add(bass(mtof(ch[0] - 12), bar), t0, 0, 0.32 * inten)
    # arpèges de piano
    pat = [0, 1, 2, 3, 2, 1, 3, 2] if b % 2 else [0, 2, 1, 3, 2, 3, 1, 2]
    for k in range(8):
        m = ch[1:][pat[k] % 3] + 12 * (k % 4 == 3)
        add(piano(mtof(m + 12)), t0 + k * beat / 2, 0.35 * (1 if k % 2 else -1), 0.13 + 0.05 * inten)
    # mélodie simple toutes les 2 mesures
    if b % 2 == 0 and inten > 0.5:
        mel = ch[3] + 12
        for k, (dt, m) in enumerate([(0, mel), (1.5, mel - 2), (2, mel - 3), (3, mel + 2)]):
            add(piano(mtof(m), 3.0), t0 + dt * beat, 0.1, 0.12)
    # pulsation
    if inten > 0.55:
        for k in range(4):
            add(kick(), t0 + k * beat, 0, 0.25 * inten)
            add(shaker(), t0 + k * beat + beat / 2, 0.3, 0.08 * inten)

# réverbération synthétique
ir_n = int(2.8 * SR)
ir = rng.standard_normal((ir_n, 2)) * np.exp(-np.arange(ir_n) / SR * 2.4)[:, None]
ir = np.stack([sosfilt(butter(1, 5000, 'low', fs=SR, output='sos'), ir[:, c]) for c in range(2)], 1)
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:N] for c in range(2)], 1)
mix = L * 0.75 + wet * 0.09
mix /= np.max(np.abs(mix)) * 1.12
fade = int(4 * SR)
mix[:int(2 * SR)] *= np.linspace(0, 1, int(2 * SR))[:, None]
mix[-fade:] *= np.linspace(1, 0, fade)[:, None]

import wave
with wave.open(OUT, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('ok', OUT, D)
