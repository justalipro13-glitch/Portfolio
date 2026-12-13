"""Musique originale du court-métrage animé (synthèse pure, aucun échantillon, aucun morceau existant).
Elle suit les séquences du scénario (dessin-anime/scenario-integral.md).
python3 score.py sortie.wav [durée]
Thème d'Alicia : 4 notes (fa#, la, mi, ré), au début, au cheval, au crépuscule et à la fin.
"""
import sys
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt, lfilter

SR = 44100
OUT = sys.argv[1] if len(sys.argv) > 1 else 'score.wav'
D = float(sys.argv[2]) if len(sys.argv) > 2 else 180.0
N = int(D * SR)
rng = np.random.default_rng(11)
L = np.zeros((N, 2))


def mtof(m):
    return 440 * 2 ** ((m - 69) / 12)


# Recalage sur le montage réel : temps du scénario -> temps du film
ANCH = [(0, 0), (3, 2.0), (11, 10.0), (18, 13.8), (25, 19.9), (38, 29.2), (44, 34.7), (50, 41.2), (54, 44.2),
        (58.6, 46.0), (62, 49.2), (101, 87.1), (117.3, 101.4), (122, 110.8), (124, 112.8), (136, 124.3),
        (145, 134.5), (148, 136.8), (163.5, 154.6), (164, 155.2), (175, 169.8), (180, 175.7)]


def W(t):
    return float(np.interp(t, [a for a, b in ANCH], [b for a, b in ANCH]))


def add(sig, t0, pan=0.0, g=1.0):
    i = int(W(t0) * SR)
    if i >= N or i < 0:
        return
    sig = sig[:N - i] * g
    L[i:i + len(sig), 0] += sig * np.sqrt(0.5 * (1 - pan))
    L[i:i + len(sig), 1] += sig * np.sqrt(0.5 * (1 + pan))


def env(n, a, r):
    e = np.ones(n)
    na, nr = max(1, int(a * SR)), int(r * SR)
    e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def T(d):
    return np.arange(int(d * SR)) / SR


# ---------- instruments ----------
def piano(f, d=2.5, bright=1.0):
    t = T(d)
    s = sum(np.sin(2 * np.pi * f * k * t) * ((0.55 * bright) ** (k - 1)) * np.exp(-t * (1.6 + k * 0.8)) for k in range(1, 6))
    return s * env(len(t), 0.004, 0.4)


def musicbox(f, d=2.0):
    t = T(d)
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.2) + 0.35 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t * 5) \
        + 0.15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 9)
    return s * env(len(t), 0.002, 0.3)


celesta = musicbox


def pad(freqs, d, cutoff=1600):
    t = T(d)
    s = np.zeros(len(t))
    for f in freqs:
        for det in (-0.1, 0.0, 0.09):
            ff = f * 2 ** (det / 12)
            s += np.sin(2 * np.pi * ff * t + rng.random() * 6) * 0.6 + 0.22 * np.sin(4 * np.pi * ff * t)
    s = sosfilt(butter(2, cutoff, 'low', fs=SR, output='sos'), s)
    return s * env(len(t), d * 0.3, d * 0.3) / (len(freqs) * 3)


def strings(freqs, d):
    t = T(d)
    s = np.zeros(len(t))
    for f in freqs:
        for det in (-0.08, -0.03, 0.03, 0.08):
            ff = f * 2 ** (det / 12) * (1 + 0.002 * np.sin(2 * np.pi * 5.2 * t))
            ph = np.cumsum(ff) / SR
            s += 2 * (ph % 1) - 1          # dent de scie
    s = sosfilt(butter(2, 2200, 'low', fs=SR, output='sos'), s)
    return s * env(len(t), min(0.8, d * 0.35), min(0.9, d * 0.35)) / (len(freqs) * 4)


def pluck(f, d=1.2, damp=0.996, bright=6000):
    """corde pincée (Karplus-Strong) : guitare / pizzicato."""
    n = int(d * SR)
    p = max(2, int(SR / f))
    x = np.zeros(n)
    x[:p] = sosfilt(butter(1, bright, 'low', fs=SR, output='sos'), rng.uniform(-1, 1, p))
    a = np.zeros(p + 2)
    a[0] = 1
    a[p] = -damp / 2
    a[p + 1] = -damp / 2
    y = lfilter([1], a, x)
    return y * env(n, 0.001, 0.08)


def pizz(f):
    return pluck(f, 0.5, 0.985, 3500)


def bass(f, d):
    t = T(d)
    s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)
    return s * np.exp(-t * 1.0) * env(len(t), 0.01, 0.15)


def kick(soft=1.0):
    t = T(0.35)
    fr = 48 + 80 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 9) * soft


def noise_hit(d, lo, hi, decay):
    t = T(d)
    s = rng.standard_normal(len(t)) * np.exp(-t * decay)
    return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), s)


def clap():
    s = sum(np.roll(noise_hit(0.18, 900, 5000, 28), int(k * 0.011 * SR)) for k in range(3))
    return s * 0.6


def snap():
    return noise_hit(0.06, 2000, 9000, 70) * 0.8


def shaker():
    return noise_hit(0.08, 5000, 12000, 55)


def tamb():
    t = T(0.25)
    s = rng.standard_normal(len(t)) * np.exp(-t * 18)
    return sosfilt(butter(2, [6000, 14000], 'band', fs=SR, output='sos'), s)


def snare(soft=1.0):
    t = T(0.25)
    s = noise_hit(0.25, 1500, 7000, 22) + 0.4 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30)
    return s * soft


def riser(d):
    t = T(d)
    s = rng.standard_normal(len(t))
    s = sosfilt(butter(2, [800, 9000], 'band', fs=SR, output='sos'), s)
    return s * (t / d) ** 2.5 * env(len(t), 0.01, 0.03)


def synthpluck(f, d=0.5):
    t = T(d)
    ph = np.cumsum(np.full(len(t), f)) / SR
    s = (2 * (ph % 1) - 1) + 0.5 * np.sign(np.sin(2 * np.pi * f * 1.003 * t))
    cut = 800 + 5000 * np.exp(-t * 12)
    out = np.zeros(len(t))
    blk = 512
    for i in range(0, len(t), blk):     # filtre qui se ferme
        sos = butter(2, float(cut[i]), 'low', fs=SR, output='sos')
        out[i:i + blk] = sosfilt(sos, s[i:i + blk])
    return out * np.exp(-t * 5) * env(len(t), 0.003, 0.05) * 0.5


# ---------- harmonie ----------
# Ré majeur : D A Bm G
D_, A_, Bm, G_, Em = [50, 57, 62, 66], [45, 57, 61, 64], [47, 54, 59, 62], [43, 55, 59, 62], [40, 55, 59, 64]
PROG = [D_, A_, Bm, G_]
THEME = [(0, 78), (1, 81), (2, 76), (3.5, 74)]          # fa#5 la5 mi5 ré5 (en temps)


def theme(t0, beat, inst=piano, oct=0, g=0.22, pan=0.1):
    for dt, m in THEME:
        add(inst(mtof(m + 12 * oct), 3.2), t0 + dt * beat, pan, g)


def chords_pad(t0, t1, bar, g=0.5, cutoff=1600, prog=PROG):
    k = 0
    t = t0
    while t < t1 - 0.05:
        d = min(bar, t1 - t)
        ch = prog[k % len(prog)]
        add(pad([mtof(m) for m in ch[1:]], d * 1.25, cutoff), t, 0, g)
        t += bar
        k += 1


# ===================== SÉQUENCES =====================
# 1. Ouverture 0-11 : note grave, puis nappe aérienne
add(piano(mtof(38), 6.0), 0.6, 0, 0.35)
add(piano(mtof(50), 6.0), 0.6, 0, 0.18)
add(pad([mtof(62), mtof(66), mtof(69)], 9.0, 1200), 3.0, 0, 0.45)
for k, t in enumerate([7.0, 8.0, 9.0, 10.0]):            # petits « tic » des éclats
    add(pizz(mtof(74 + [0, 2, 4, 7][k])), t, (-0.4, 0.4)[k % 2], 0.25)

# 2. Le cheval 11-44 : thème au piano (72 BPM), boîte à musique dans le souvenir (27-38)
b72 = 60 / 72
chords_pad(11.0, 27.0, 4 * b72, 0.5, 1400)
for k, t in enumerate(np.arange(11.0, 27.0, 4 * b72)):
    ch = PROG[k % 4]
    add(bass(mtof(ch[0] - 12), 4 * b72), t, 0, 0.18)
    for j, m in enumerate(ch[1:] + [ch[2] + 12]):
        add(piano(mtof(m + 12), 2.0, 0.8), t + j * b72, (-0.3, 0.3)[j % 2], 0.07)
theme(12.2, b72, piano, 0, 0.24)
theme(19.0, b72, piano, 0, 0.2)
add(celesta(mtof(93), 2.5), 25.0, 0.2, 0.25)              # ouverture du souvenir
chords_pad(26.5, 38.5, 4 * b72, 0.35, 1100)
theme(27.4, b72, musicbox, 0, 0.2, -0.2)
theme(32.0, b72, musicbox, 0, 0.17, 0.2)
for t in np.arange(27.4, 38.0, b72):                       # arpège très doux de boîte à musique
    add(musicbox(mtof([86, 90, 93, 90][int((t - 27.4) / b72) % 4]), 1.2), t + b72 / 2, 0.3, 0.05)
chords_pad(38.0, 44.0, 4 * b72, 0.45, 1400)
theme(38.4, b72, piano, 0, 0.22)
add(piano(mtof(62), 5.0), 42.4, 0, 0.12)

# 3. École 44-62 : pizzicati espiègles (92 BPM), presque silence 50-54, montée 58-61
b92 = 60 / 92
PZ = [74, 0, 78, 81, 0, 78, 74, 0, 76, 0, 79, 83, 0, 79, 76, 0]
for i, t in enumerate(np.arange(44.2, 61.0, b92 / 2)):
    if 50.0 <= t < 54.0:
        continue
    m = PZ[i % 16]
    if m:
        add(pizz(mtof(m - 12)), t, (-0.35, 0.35)[i % 2], 0.7)
    if i % 4 == 0:
        add(pizz(mtof([50, 45, 47, 43][(i // 8) % 4] - 12)), t, 0, 0.7)
add(riser(2.6), 58.6, 0, 0.18)

# 4-5. Expériences + BTS 62-101 : guitare en arpèges, claquements de mains, basse (100 BPM)
b100 = 60 / 100
start = 62.0
for k, t in enumerate(np.arange(start, 101.0, 4 * b100)):
    ch = PROG[k % 4]
    lift = t >= 82.0
    add(bass(mtof(ch[0] - 12), 4 * b100), t, 0, 0.3)
    add(pad([mtof(m) for m in ch[1:]], 4 * b100 * 1.2, 1400), t, 0, 0.25)
    for j in range(8):
        m = ch[1:][[0, 1, 2, 1, 0, 2, 1, 2][j]] + 12
        add(pluck(mtof(m), 1.4), t + j * b100 / 2, (-0.4, 0.4)[j % 2], 0.22)
    for j in range(4):
        add(kick(0.7), t + j * b100, 0, 0.3)
        add(shaker(), t + j * b100 + b100 / 2, 0.3, 0.07)
        if j % 2:
            add(clap(), t + j * b100, -0.1, 0.16)
            if lift:
                add(snare(0.6), t + j * b100, 0.1, 0.18)
add(pad([mtof(64), mtof(69), mtof(71)], 3.0, 1600), 98.5, 0, 0.3)   # accord suspendu

# 6. Automobile 101-117 : plus vif + tambourin (104 BPM)
b104 = 60 / 104
for k, t in enumerate(np.arange(101.0, 117.3, 4 * b104)):
    ch = PROG[(k + 2) % 4]
    add(bass(mtof(ch[0] - 12), 4 * b104), t, 0, 0.32)
    add(pad([mtof(m) for m in ch[1:]], 4 * b104 * 1.2, 1600), t, 0, 0.22)
    for j in range(8):
        m = ch[1:][[0, 2, 1, 2, 0, 2, 1, 2][j]] + 12
        add(pluck(mtof(m), 1.2), t + j * b104 / 2, (-0.4, 0.4)[j % 2], 0.22)
    for j in range(4):
        add(kick(0.8), t + j * b104, 0, 0.32)
        add(tamb(), t + j * b104 + b104 / 2, 0.35, 0.12)
        if j % 2:
            add(snare(0.7), t + j * b104, 0.1, 0.18)
# respiration du crépuscule 117.3-122
add(pad([mtof(62), mtof(66), mtof(69)], 6.0, 1000), 117.3, 0, 0.45)
theme(117.8, b72, piano, 0, 0.2)
add(riser(2.0), 122.0, 0, 0.2)

# 7. JustAli 124-148 : pop électronique douce (110 BPM), sommet vers 139, fin piano 145
b110 = 60 / 110
for k, t in enumerate(np.arange(124.0, 145.5, 4 * b110)):
    ch = PROG[k % 4]
    peak = 136.0 <= t < 145.0
    add(bass(mtof(ch[0] - 12), 4 * b110), t, 0, 0.32)
    add(pad([mtof(m) for m in ch[1:]], 4 * b110 * 1.2, 2200 if peak else 1600), t, 0, 0.28)
    for j in range(8):
        m = ch[1:][[0, 1, 2, 1, 2, 0, 1, 2][j]] + 12
        add(synthpluck(mtof(m)), t + j * b110 / 2, (-0.45, 0.45)[j % 2], 0.22)
    for j in range(4):
        add(kick(), t + j * b110, 0, 0.36)
        add(shaker(), t + j * b110 + b110 / 2, 0.3, 0.09)
        if j % 2:
            add(snap(), t + j * b110, -0.2, 0.2)
            if peak:
                add(clap(), t + j * b110, 0.1, 0.18)
for k, t in enumerate(np.arange(128.0, 145.0, 0.9)):     # bulles : notes de célesta
    if 136.0 <= t < 142.0:
        add(celesta(mtof([86, 88, 90, 93, 95][k % 5]), 1.5), t, (-0.5, 0.5)[k % 2], 0.1)
add(pad([mtof(62), mtof(66), mtof(69)], 4.0, 1200), 145.0, 0, 0.35)
add(piano(mtof(74), 3.0), 145.5, 0, 0.16)
add(piano(mtof(78), 3.0), 146.2, 0, 0.14)

# 8. Passions 148-164 : cordes larges, piano en accords, batterie douce (100 BPM)
for k, t in enumerate(np.arange(148.0, 163.5, 4 * b100)):
    ch = [D_, Bm, G_, A_][k % 4]
    add(strings([mtof(m) for m in ch], 4 * b100 * 1.15), t, 0, 0.55)
    add(bass(mtof(ch[0] - 12), 4 * b100), t, 0, 0.3)
    for j in range(4):
        add(piano(mtof(ch[1] + 12), 1.6), t + j * b100, -0.2, 0.06)
        add(piano(mtof(ch[3] + 12), 1.6), t + j * b100, 0.2, 0.06)
        add(kick(0.8), t + j * b100, 0, 0.28)
        if j % 2:
            add(snare(0.5), t + j * b100, 0, 0.14)
        add(shaker(), t + j * b100 + b100 / 2, 0.3, 0.06)
theme(152.0, b100, piano, 1, 0.12)
add(strings([mtof(m) for m in [45, 57, 62, 64]], 1.8), 163.5, 0, 0.5)   # accord suspendu

# 9. Fin 164-179 : piano seul, cordes à 168, accord final tenu
theme(164.6, b72, piano, 0, 0.26)
add(pad([mtof(62), mtof(66), mtof(69)], 12.0, 1000), 164.0, 0, 0.3)
add(strings([mtof(m) for m in [50, 57, 62, 66]], 8.0), 168.0, 0, 0.35)
theme(170.4, b72, piano, 0, 0.22)
for m, g in [(38, 0.28), (50, 0.18), (62, 0.14), (66, 0.12), (69, 0.12)]:
    add(piano(mtof(m), 7.0), 175.0, 0, g)
add(strings([mtof(m) for m in [50, 57, 62, 66, 69]], 4.5), 175.0, 0, 0.35)

# ---------- réverbération + mastering ----------
ir_n = int(2.8 * SR)
ir = rng.standard_normal((ir_n, 2)) * np.exp(-np.arange(ir_n) / SR * 2.2)[:, None]
ir = np.stack([sosfilt(butter(1, 5000, 'low', fs=SR, output='sos'), ir[:, c]) for c in range(2)], 1)
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:N] for c in range(2)], 1)
mix = L * 0.78 + wet * 0.10
mix /= np.max(np.abs(mix)) * 1.12
fe = int(3.5 * SR)
mix[-fe:] *= np.linspace(1, 0, fe)[:, None] ** 1.5

import wave
with wave.open(OUT, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('ok', OUT, D)
