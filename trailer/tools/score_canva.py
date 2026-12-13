"""Musique du film animé à partir des morceaux d'orchestre générés par Canva (audio/canva/mus1..5.wav).
Chaque partie du film reçoit son morceau, répété si besoin avec des fondus enchaînés.
Usage : TL=film_dessin python3 tools/score_canva.py audio/score_canva.wav
"""
import os, sys, subprocess
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import film  # calcule starts / total pour la timeline TL

SR = 48000
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CUE = os.path.join(ROOT, 'audio', 'canva')


def load(name):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', os.path.join(CUE, name + '.wav'),
                                   '-af', 'loudnorm=I=-18:TP=-2:LRA=11', '-ar', str(SR), '-ac', '2', '-f', 'f32le', '-'])
    a = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()
    # retire le silence éventuel du début et de la fin
    env = np.abs(a).max(axis=1)
    nz = np.where(env > 0.003)[0]
    return a[nz[0]:nz[-1] + 1] if len(nz) else a


def ramp(n, up=True):
    r = np.linspace(0, 1, n, dtype=np.float32)
    r = np.sin(r * np.pi / 2) ** 2
    return (r if up else r[::-1])[:, None]


def fill(cue, length, xf):
    """Répète le morceau jusqu'à `length` secondes, avec des fondus enchaînés de `xf` s entre les répétitions."""
    n, x, L = int(length * SR), int(xf * SR), len(cue)
    out = np.zeros((n + L, 2), np.float32)
    pos, k = 0, 0
    while pos < n:
        seg = cue.copy()
        if k > 0:
            seg[:x] *= ramp(x)
        seg[-x:] *= ramp(x, up=False)
        out[pos:pos + L] += seg
        pos += L - x
        k += 1
    return out[:n]


s = film.starts
total = film.total
z_start = s['z1']
# (morceau, début, fin) en secondes du film
PLAN = [
    ('mus1', 0.0, s['e1'] + 0.8),
    ('mus2', s['e1'], s['m1'] + 0.8),
    ('mus3', s['m1'], s['j1'] + 0.8),
    ('mus4', s['j1'], s['a0'] + 0.8),
    ('mus3', s['a0'], s['p1'] + 0.8),
    ('mus4', s['p1'], max(z_start - 1.0, total - 15.5) + 1.5),
    ('mus5', max(z_start - 1.0, total - 15.5), total),
]

out = np.zeros((int((total + 1) * SR), 2), np.float32)
cache = {}
for name, a, b in PLAN:
    cue = cache.setdefault(name, load(name))
    part = fill(cue, b - a, 1.2)
    fi, fo = int(0.8 * SR), int(1.5 * SR)
    if a > 0:
        part[:fi] *= ramp(fi)
    if b < total:
        part[-fo:] *= ramp(fo, up=False)
    i = int(a * SR)
    out[i:i + len(part)] += part[:len(out) - i]
    print(f'{name}  {a:6.1f} -> {b:6.1f} s')

# fondu final sur la carte de fin
fe = int(3.0 * SR)
out[int(total * SR) - fe:int(total * SR)] *= ramp(fe, up=False)
out = out[:int(total * SR)]
peak = np.abs(out).max()
if peak > 0.95:
    out *= 0.95 / peak
dst = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'audio', 'score_canva.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                '-c:a', 'pcm_s16le', dst], input=out.tobytes(), check=True)
print('ok', dst, round(total, 2), 's')
