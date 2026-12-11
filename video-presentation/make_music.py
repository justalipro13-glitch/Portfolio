#!/usr/bin/env python3
# Musique originale (générée par code, aucun droit d'auteur) + bruitages, calée sur le montage.
#   python3 make_music.py evenements.json sortie.wav
import json, sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
ev = json.load(open(sys.argv[1])); OUT = sys.argv[2]
FPS, BF = ev["fps"], ev["beat_frames"]
SPB = BF / FPS                      # 0,667 s par temps (90 BPM)
DUR = ev["total_frames"] / FPS
N = int((DUR + .2) * SR)
rng = np.random.default_rng(3)
seg = {s["name"]: s["start"] // BF for s in ev["segments"]}
TOTAL_B = ev["total_frames"] // BF

def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def bus(): return np.zeros((2, N))
def add(b, sig, t, pan=0.0, g=1.0):
    i = int(round(t * SR))
    if i >= N: return
    sig = sig[: N - max(i, 0)]
    if i < 0: sig = sig[-i:]; i = 0
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    b[0, i:i + len(sig)] += sig * g * l; b[1, i:i + len(sig)] += sig * g * r
def filt(x, kind, f, order=2):
    return sosfilt(butter(order, f, kind, fs=SR, output="sos"), x)

# ---------- instruments ----------
def ep(f, dur, vel=1.0, bright=1.0):
    n = int((dur + 1.0) * SR); t = np.arange(n) / SR
    I = (1.5 * vel * bright) * np.exp(-t / .22) + .2
    s = np.sin(2 * np.pi * f * t + I * np.sin(2 * np.pi * f * t))
    s += .10 * bright * np.sin(2 * np.pi * f * 7.02 * t) * np.exp(-t / .025) * (f * 7 < 9000)
    env = np.minimum(t / .003, 1) * np.exp(-t / 1.5) * np.where(t > dur, np.exp(-(t - dur) / .18), 1)
    return s * env * vel

def pad(notes, dur):
    n = int((dur + 1.4) * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for m in notes:
        f = mtof(m)
        for det in (-.08, 0, .08):
            ff = f * 2 ** (det / 12); ph = rng.uniform(0, 6.28)
            for k in range(1, 7):
                if ff * k > 4000: break
                s += np.sin(2 * np.pi * ff * k * t + ph * k) / k ** 1.7
    env = np.minimum(t / .55, 1) * np.where(t > dur, np.exp(-(t - dur) / .5), 1)
    return filt(s * env, "low", 1600) / (len(notes) * 3)

def bass(f, dur, vel=1.0):
    n = int((dur + .12) * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + .28 * np.sin(4 * np.pi * f * t) + .07 * np.sin(6 * np.pi * f * t)
    s = np.tanh(1.5 * s) / np.tanh(1.5)
    env = np.minimum(t / .006, 1) * (.65 + .35 * np.exp(-t / .12)) * np.where(t > dur, np.exp(-(t - dur) / .04), 1)
    return s * env * vel

def kick():
    n = int(.42 * SR); t = np.arange(n) / SR
    f = 46 + 95 * np.exp(-t / .03)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .2)
    s += filt(rng.normal(0, 1, n), "low", 3000) * np.exp(-t / .0025) * .25
    return s

def snare():
    n = int(.32 * SR); t = np.arange(n) / SR
    nz = filt(rng.normal(0, 1, n), "band", [1300, 6500]) * np.exp(-t / .085)
    return .75 * nz + .45 * np.sin(2 * np.pi * 182 * t) * np.exp(-t / .05)

def hat(open_=False):
    n = int((.25 if open_ else .07) * SR); t = np.arange(n) / SR
    return filt(rng.normal(0, 1, n), "high", 7500) * np.exp(-t / (.09 if open_ else .022))

def crash():
    n = int(2.2 * SR); t = np.arange(n) / SR
    return filt(rng.normal(0, 1, n), "high", 4000) * np.exp(-t / .7) * np.minimum(t / .004, 1)

# ---------- bruitages ----------
def tick(v):
    n = int(.05 * SR); t = np.arange(n) / SR
    c = filt(rng.normal(0, 1, n), "high", 2200) * np.exp(-t / .0016)
    body = np.sin(2 * np.pi * rng.uniform(1600, 2300) * t) * np.exp(-t / .005) * .35 + np.sin(2 * np.pi * 210 * t) * np.exp(-t / .012) * .3
    return (c + body) * v * rng.uniform(.75, 1.0)

def scratch(d):
    n = int(d * SR); t = np.arange(n) / SR
    s = filt(rng.normal(0, 1, n), "band", [1400, 5200]) * (.55 + .45 * np.sin(2 * np.pi * 31 * t))
    return s * np.sin(np.pi * t / d) ** .7

def shutter():
    out = np.zeros(int(.16 * SR))
    for k, (dt, a) in enumerate([(0, 1), (.075, .7)]):
        n = int(.05 * SR); t = np.arange(n) / SR
        c = filt(rng.normal(0, 1, n), "high", 900) * np.exp(-t / .004) + np.sin(2 * np.pi * 520 * t) * np.exp(-t / .01) * .5
        i = int(dt * SR); out[i:i + n] += c * a
    return out

def pop(v):
    n = int(.09 * SR); t = np.arange(n) / SR
    f = 880 + 520 * np.exp(-t / .012)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .028) * v

def count(v):
    n = int(.04 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (1800 + 600 * v) * t) * np.exp(-t / .01) * v

def whoosh(d):
    n = int(d * SR); t = np.arange(n) / SR
    nz = rng.normal(0, 1, n)
    lo, hi = filt(nz, "band", [250, 1200]), filt(nz, "band", [1200, 5000])
    x = t / d
    return (lo * (1 - x) + hi * x) * np.sin(np.pi * x) ** 2

def riser(d):
    n = int(d * SR); t = np.arange(n) / SR
    return filt(rng.normal(0, 1, n), "high", 1500) * (t / d) ** 2.6

# ---------- harmonie : Fa majeur, I - iii - vi - IV ----------
PROG = [(41, [57, 60, 64, 67]),      # Fmaj9  (basse fa)
        (45, [55, 60, 64, 69]),      # Am7
        (38, [53, 57, 60, 64]),      # Dm9
        (34, [53, 57, 60, 62])]      # Bbmaj9
MEL = [[(0, 81, 1.5), (1.5, 79, .5), (2, 77, 1), (3, 72, 1), (4, 76, 2), (6, 79, 1), (7, 81, 1),
        (8, 77, 1), (9, 76, .5), (9.5, 74, .5), (10, 72, 2), (12, 74, 3), (15.5, 72, .5)],
       [(0, 84, 1), (1, 81, 1), (2, 79, .5), (2.5, 81, 1.5), (4, 76, 1.5), (5.5, 74, .5), (6, 76, 2),
        (8, 77, 1.5), (9.5, 81, .5), (10, 79, 1), (11, 77, 1), (12, 77, 4)]]

b_drop = seg.get("op_site", 16)
b_over, b_adj, b_quote, b_end = seg["overflow"], seg["adjectives"], seg["quote"], seg["end"]
def drums_on(b): return b_drop <= b < b_over or b_adj <= b < b_quote
def bass_on(b): return b_drop <= b < b_quote

P_, E_, M_, B_, K_, S_, H_, X_ = bus(), bus(), bus(), bus(), bus(), bus(), bus(), bus()
kick_times = []
for bar in range(TOTAL_B // 4 + 1):
    b0 = bar * 4; t0 = b0 * SPB
    if b0 >= TOTAL_B: break
    root, voic = PROG[bar % 4]
    if b0 >= b_end: root, voic = PROG[0]
    final = b0 >= b_end
    # nappe
    add(P_, pad(voic, (4 if not final else (TOTAL_B - b0)) * SPB), t0, 0, 1.0)
    # piano électrique : accord sur le 1 et sur le « et » du 2
    intro = b0 < b_drop
    for k, m in enumerate(voic):
        add(E_, ep(mtof(m), 1.35 * SPB, .55 if intro else .5), t0 + k * .012, -.3 + .2 * k)
        if not intro and not final and b0 < b_quote:
            add(E_, ep(mtof(m), .45 * SPB, .32), t0 + 1.5 * SPB + k * .01, -.3 + .2 * k)
    if final:
        continue
    # basse
    if bass_on(b0):
        for (o, d, dv) in [(0, 1.4, 1.0), (1.5, .4, .7), (2, .9, .85), (3.5, .45, .7)]:
            m = root + (7 if o == 2 and bar % 2 else 0)
            add(B_, bass(mtof(m), d * SPB, dv), t0 + o * SPB)
    # batterie
    for beat in range(4):
        b = b0 + beat
        if b >= TOTAL_B: break
        tb = b * SPB
        if drums_on(b):
            four = b_adj <= b < b_quote
            if beat in (0,) or (beat == 2 and four) or four:
                add(K_, kick(), tb); kick_times.append(tb)
            if beat == 2 and not four:
                add(K_, kick() * .8, tb + .5 * SPB); kick_times.append(tb + .5 * SPB)
            if beat in (1, 3): add(S_, snare(), tb + .01, .1)
            for h in range(2):
                sw = .06 if h else 0
                add(H_, hat(open_=(h == 1 and beat == 3)) * (rng.uniform(.6, .9) if h else 1.0), tb + h * .5 * SPB + sw, .35)
        elif b_over <= b < b_adj:   # débordement : juste le charleston
            for h in range(2): add(H_, hat() * .7, tb + h * .5 * SPB + (.06 if h else 0), .35)
    # mélodie : une phrase sur deux, à partir de la 3e phrase après l'entrée de la batterie
    ph = (b0 - b_drop) // 16
    if b0 >= b_drop + 16 and ph % 2 == 0 and b0 < b_end:
        if (b0 - b_drop) % 16 == 0:
            for (o, m, d) in MEL[(ph // 2) % 2]:
                tt = t0 + o * SPB
                if tt / SPB < b_end:
                    add(M_, ep(mtof(m), d * SPB, .42, bright=1.4), tt + rng.uniform(0, .01), .15)
# phrase finale douce sur la citation
for (o, m, d) in MEL[1]:
    tt = (b_quote + o) * SPB
    if tt / SPB < b_end + 2: add(M_, ep(mtof(m), d * SPB, .32, 1.2), tt, .1)

# effets de transition
add(X_, riser(4 * SPB) * .5, (b_drop - 4) * SPB)
add(X_, crash() * .35, b_drop * SPB, -.2)
add(X_, riser(2 * SPB) * .4, (b_adj - 2) * SPB)
add(X_, crash() * .3, b_adj * SPB, .2)

# bruitages du montage
for e in ev["events"]:
    k, t = e["kind"], e["t"]
    if k == "tick": add(X_, tick(e.get("v", 1)) * .32, t, rng.uniform(-.3, .3))
    elif k == "scratch": add(X_, scratch(e.get("d", .28)) * .22, t, .1)
    elif k == "shutter": add(X_, shutter() * .5, t)
    elif k == "pop": add(X_, pop(e.get("v", 1)) * .22, t)
    elif k == "count": add(X_, count(e.get("v", 1)) * .14, t)
    elif k == "whoosh": add(X_, whoosh(e.get("d", .5)) * .16, t - e.get("d", .5) / 2, rng.uniform(-.4, .4))

# compression « pompe » sur la nappe et le piano
tt = np.arange(N) / SR; duck = np.ones(N)
for k in kick_times:
    i = int(k * SR); n = min(N - i, int(.35 * SR))
    if n > 0: duck[i:i + n] = np.minimum(duck[i:i + n], 1 - .35 * np.exp(-np.arange(n) / SR / .11))

# vinyle
vin = np.zeros(N); idx = rng.integers(0, N, int(DUR * 7)); vin[idx] = rng.uniform(-1, 1, len(idx))
vin = filt(vin, "band", [800, 5000]) * 3 + filt(rng.normal(0, 1, N), "low", 3500) * .02

# réverbération
def ir(seed):
    r = np.random.default_rng(seed); n = int(2.2 * SR); t = np.arange(n) / SR
    return filt(r.normal(0, 1, n) * np.exp(-t / .5), "low", 5000) * .06
IRL, IRR = ir(11), ir(12)
def rev(b, wet):
    return np.stack([fftconvolve(b[0], IRL)[:N], fftconvolve(b[1], IRR)[:N]]) * wet

music = (P_ * .5 + E_ * .45) * duck + M_ * .8 + B_ * .38 + K_ * .95 + S_ * .8 + H_ * .3
send = P_ * .5 + E_ * .55 + M_ * .6 + S_ * .2 + X_ * .25
mix = music + rev(send, .9) + X_ * .9 + np.stack([vin, vin]) * .05
mix = filt(filt(mix, "high", 30), "low", 11000)
# fondu de fin sur la dernière seconde et demie
fo = np.ones(N); nf = int(1.6 * SR); fo[-nf:] = np.linspace(1, 0, nf) ** 1.5
mix *= fo
# niveau : vise environ -14 dB RMS, limiteur doux
rms = np.sqrt(np.mean(mix ** 2)); mix *= 10 ** (-15 / 20) / rms
mix = np.tanh(mix * 1.1) / 1.1
mix *= .95 / np.max(np.abs(mix))
for name, b in [("nappe", P_), ("piano", E_), ("mélodie", M_), ("basse", B_), ("grosse caisse", K_), ("caisse claire", S_), ("charleston", H_), ("bruitages", X_)]:
    print(f"{name:14s} RMS {20 * np.log10(np.sqrt(np.mean(b ** 2)) + 1e-9):6.1f} dB")
import wave
pcm = (np.clip(mix.T, -1, 1) * 32767).astype("<i2")
with wave.open(OUT, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("ok", OUT, f"{N / SR:.1f} s")
