"""Bruitages façon dessin animé, synthétisés (aucun son téléchargé, pas de droits).

whoosh aux transitions glissées, pop sur les plans « punch », scintillement sur les fondus blancs,
plus les bruitages ponctuels listés dans SFX de la timeline : (segment, t relatif, type, gain).
Usage : TL=film_dessin python3 tools/sfx.py audio/sfx.wav
"""
import os
import sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

import film

SR = 48000
rng = np.random.default_rng(7)


def env(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na) if na else 1
    e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return e


def whoosh(d=0.45):
    n = int(d * SR)
    x = rng.standard_normal(n)
    out = np.zeros(n)
    # balayage d'un passe-bande, par blocs
    B = 512
    for i in range(0, n, B):
        f = 300 + 2500 * np.sin(np.pi * i / n) ** 2
        sos = butter(2, [f * 0.6, f * 1.4], 'bandpass', fs=SR, output='sos')
        out[i:i + B] = sosfilt(sos, x[i:i + B])
    t = np.linspace(0, 1, n)
    return out * np.sin(np.pi * t) ** 1.5 * 0.9


def pop(d=0.12):
    n = int(d * SR)
    t = np.arange(n) / SR
    f = 900 * np.exp(-t * 25) + 250
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 35) * 0.8


def sparkle(d=0.9):
    n = int(d * SR)
    out = np.zeros(n)
    for k in range(7):
        st = int(k * 0.07 * SR)
        f = [2093, 2637, 3136, 3520, 4186, 3136, 5274][k]
        m = n - st
        t = np.arange(m) / SR
        out[st:] += np.sin(2 * np.pi * f * t) * np.exp(-t * 9) * 0.22
    return out


def boing(d=0.5):
    n = int(d * SR)
    t = np.arange(n) / SR
    f = 180 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4) + 200 * t
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 6) * 0.6


def chime(d=1.2):
    n = int(d * SR)
    t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in ((1568, 3), (2349, 4), (3136, 5))) * 0.18


def tick(d=0.05):
    n = int(d * SR)
    t = np.arange(n) / SR
    return rng.standard_normal(n) * np.exp(-t * 120) * 0.5


KIND = dict(whoosh=whoosh, pop=pop, sparkle=sparkle, boing=boing, chime=chime, tick=tick)


def main(out):
    total = film.total
    L = int(total * SR) + SR
    track = np.zeros(L)

    def put(t, x, g):
        i = int(t * SR)
        if i < 0 or i >= L:
            return
        m = min(len(x), L - i)
        track[i:i + m] += x[:m] * g

    for (sid, f, a, b, o, x, xd, st) in film.plan:
        if x in ('slideleft', 'wipeleft', 'slideright'):
            put(st - 0.25, whoosh(), 0.35)
        elif x == 'fadewhite':
            put(st - 0.2, sparkle(), 0.3)
        if o.get('kb') == 'punch':
            put(st, pop(), 0.35)
    for (sg, t, kind, g) in getattr(film._tl, 'SFX', []):
        if sg in film.starts:
            put(film.starts[sg] + t, KIND[kind](), g)
    track = np.tanh(track * 1.2) / 1.2
    st = np.stack([track, track], 1)
    wavfile.write(out, SR, (st * 32767).astype(np.int16))
    print(out, round(total, 2), 's')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(film.AUD, 'sfx.wav'))
