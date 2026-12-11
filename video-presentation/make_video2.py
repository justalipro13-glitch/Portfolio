#!/usr/bin/env python3
# « Je ne tiens pas en 3 lignes » — vidéo de présentation d'Alicia Bedu (version 2)
# 1080x1920, 30 i/s. Chaque plan dure un nombre entier de temps musicaux (90 BPM = 20 images),
# pour que les coupes tombent sur le rythme. Écrit aussi la liste des événements (bruitages, sections)
# utilisée par make_music.py.
#   python3 make_video2.py sortie_muette.mp4 evenements.json
#   SCALE=0.5 ONLY=3,4 python3 make_video2.py apercu.mp4 ev.json   (aperçu rapide de quelques plans)
import subprocess, os, sys, json, glob, bisect
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import numpy as np

S = os.path.dirname(os.path.abspath(__file__))
MED = "/home/user/Portfolio/media/"
OUT, EVOUT = sys.argv[1], sys.argv[2]
K = float(os.environ.get("SCALE", "1.5"))
ONLY = [int(x) for x in os.environ["ONLY"].split(",")] if os.environ.get("ONLY") else None
BW, BH = 720, 1280                      # coordonnées de travail
W, H = int(BW * K), int(BH * K)         # sortie
FPS, BEAT = 30, 20
CREAM, PAPER, BORD, DEEP = (246, 240, 230), (255, 253, 249), (123, 45, 59), (74, 24, 34)
INK, GOLD, GREY, LINE = (42, 34, 32), (212, 165, 90), (140, 130, 124), (226, 216, 202)
def P(v): return int(round(v * K))

# ---------------- outils ----------------
def clamp(x): return max(0.0, min(1.0, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3

FILES = {"osw": "Oswald.ttf", "cor": "Cormorant.ttf", "cori": "CormorantItalic.ttf", "pin": "Pinyon.ttf", "typ": "CourierPrime.ttf"}
@lru_cache(None)
def F(name, size, wght=None):
    f = ImageFont.truetype(f"{S}/f/{FILES[name]}", P(size))
    if wght is not None: f.set_variation_by_axes([wght])
    return f

def fr(s):  # typographie française
    return (s.replace("'", "’").replace(" :", " :").replace(" ?", " ?").replace(" !", " !")
             .replace("« ", "« ").replace(" »", " »"))

_D = ImageDraw.Draw(Image.new("L", (8, 8)))
def wrap(s, font, maxw):
    out = []
    for para in s.split("\n"):
        line = ""
        for w in para.split(" "):
            t = (line + " " + w).strip()
            if not line or _D.textlength(t, font=font) <= maxw: line = t
            else: out.append(line); line = w
        out.append(line)
    return out

@lru_cache(maxsize=6000)
def tlayer(s, name, size, wght, fill, maxw, spacing, shadow, align):
    f = F(name, size, wght)
    lines = wrap(s, f, P(maxw))
    lh = int(f.size * spacing); pad = int(f.size * .65)
    h = lh * len(lines) + 2 * pad
    lay = Image.new("RGBA", (W, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, ln in enumerate(lines):
        x = (W - d.textlength(ln, font=f)) / 2 if align == "c" else P(align)
        d.text((x, pad + i * lh), ln, font=f, fill=fill + (255,))
    if shadow:
        sh = Image.new("RGBA", (W, h), (12, 6, 6, 0))
        sh.putalpha(lay.getchannel("A").filter(ImageFilter.GaussianBlur(P(6))).point(lambda v: int(v * .6)))
        sh.alpha_composite(lay); lay = sh
    return lay, pad, lh * len(lines) / K

def paste(img, lay, x, y):
    sx = sy = 0
    if x < 0: sx, x = -x, 0
    if y < 0: sy, y = -y, 0
    w, h = min(lay.width - sx, img.width - x), min(lay.height - sy, img.height - y)
    if w > 0 and h > 0: img.alpha_composite(lay, (x, y), (sx, sy, sx + w, sy + h))

def fade(lay, a):
    if a >= .996: return lay
    lay = lay.copy(); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a))); return lay

def text(img, s, name, size, y, fill, wght=None, maxw=620, sp=1.15, alpha=1.0, shadow=False, anchor="top", dy=0, align="c", wipe=None):
    """Texte (coordonnées de travail). Renvoie le bas du bloc (sans tenir compte de dy)."""
    lay, pad, th = tlayer(fr(s), name, size, wght, fill, maxw, sp, shadow, align)
    y0 = y - th / 2 if anchor == "center" else y
    if alpha > .004:
        lay = fade(lay, alpha)
        if wipe is not None and wipe < 1:   # écriture de gauche à droite
            a = np.array(lay.getchannel("A"), np.float32)
            xs = np.arange(lay.width, dtype=np.float32)
            edge = wipe * (lay.width * .78) + lay.width * .11
            ramp = np.clip((edge - xs) / P(40), 0, 1)
            lay = lay.copy(); lay.putalpha(Image.fromarray((a * ramp[None, :]).astype(np.uint8)))
        paste(img, lay, 0, P(y0 + dy) - pad)
    return y0 + th

def height(s, name, size, wght=None, maxw=620, sp=1.15):
    return tlayer(fr(s), name, size, wght, (0, 0, 0), maxw, sp, False, "c")[2]

def stack(im, items, t, yc=640, shadow=False):
    """Pile de textes centrée verticalement ; chaque élément apparaît à son heure (at)."""
    hs = [height(it["s"], it["f"], it["z"], it.get("w"), it.get("maxw", 620), it.get("sp", 1.15)) for it in items]
    y = yc - (sum(hs) + sum(it.get("gap", 0) for it in items)) / 2
    for it, th in zip(items, hs):
        y += it.get("gap", 0)
        a = eout((t - it.get("at", 0)) / .45)
        text(im, it["s"], it["f"], it["z"], y, it["c"], it.get("w"), maxw=it.get("maxw", 620), sp=it.get("sp", 1.15),
             alpha=a, shadow=shadow, dy=(1 - a) * 22)
        y += th

def T(s, f, z, c, w=None, at=0, gap=0, **kw): return dict(s=s, f=f, z=z, c=c, w=w, at=at, gap=gap, **kw)

@lru_cache(None)
def paper(col=CREAM, amp=2.4):
    rng = np.random.default_rng(7)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2))
    vig = 1 - .075 * np.clip(r - .5, 0, None) ** 1.5
    a = np.array(col, np.float32)[None, None, :] * vig[..., None] + rng.normal(0, amp, (H, W, 1)).astype(np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
def bg(col=CREAM): return paper(col).copy()

@lru_cache(None)
def grad_bottom(strength=215, start=.45):
    ys = np.linspace(0, 1, H); a = np.zeros((H, W, 4), np.uint8)
    a[..., 3] = (np.clip((ys - start) / (1 - start), 0, 1) ** 1.4 * strength)[:, None]
    return Image.fromarray(a, "RGBA")
@lru_cache(None)
def grad_top(strength=190, end=.34):
    ys = np.linspace(0, 1, H); a = np.zeros((H, W, 4), np.uint8)
    a[..., 3] = (np.clip((end - ys) / end, 0, 1) ** 1.2 * strength)[:, None]
    return Image.fromarray(a, "RGBA")

@lru_cache(None)
def load(p, flip=False):
    im = Image.open(p if p.startswith("/") else MED + p).convert("RGB")
    if flip: im = ImageOps.mirror(im)
    s = max(W / im.width, H / im.height) * 1.3
    if s < 1: im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    return im

def cover(src, zoom=1.0, fx=.5, fy=.5):
    s = max(W / src.width, H / src.height) * zoom
    x0, y0 = (src.width * s - W) * fx, (src.height * s - H) * fy
    return src.resize((W, H), Image.BICUBIC, box=(x0 / s, y0 / s, (x0 + W) / s, (y0 + H) / s)).convert("RGBA")

@lru_cache(None)
def blurred(p, flip=False, blur=22, dark=.55):
    im = cover(load(p, flip), 1.08).filter(ImageFilter.GaussianBlur(P(blur)))
    im.alpha_composite(Image.new("RGBA", (W, H), (22, 10, 12, int(255 * dark)))); return im

def overlay(im, col, a):
    if a > .004: im.alpha_composite(Image.new("RGBA", (W, H), col + (int(255 * clamp(a)),)))

def zoomed(im, z):
    if z <= 1.0005: return im
    dx, dy = W * (1 - 1 / z) / 2, H * (1 - 1 / z) / 2
    return im.resize((W, H), Image.BICUBIC, box=(dx, dy, W - dx, H - dy))

# ---------------- événements (bruitages) ----------------
EV, SEGLOG = [], []
START = 0
def emit(kind, t, **kw): EV.append(dict(kind=kind, t=round(START / FPS + t, 4), **kw))

def schedule(lines, cps, t0, gap=.2):
    sch, t = [], t0
    for ln in lines:
        for ch in ln: sch.append((t, ch)); t += 1 / cps
        t += gap
    return sch
def visible(lines, sch, t):
    n = bisect.bisect_right([x for x, _ in sch], t); out = []
    for ln in lines:
        k = min(len(ln), n); out.append(ln[:k]); n -= k
    return out, n
def emit_typing(sch, vel=1.0):
    for t, ch in sch:
        if ch != " ": emit("tick", t, v=vel)

# ---------------- CV ----------------
@lru_cache(None)
def cv_sheet(y1=820, bars=True):
    x0, y0, x1 = 70, 230, 650
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle((P(x0 + 4), P(y0 + 16), P(x1 + 4), P(y1 + 22)), P(18), fill=85)
    sh = Image.new("RGBA", (W, H), (70, 45, 35, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(P(18))))
    lay.alpha_composite(sh)
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((P(x0), P(y0), P(x1), P(y1)), P(14), fill=PAPER + (255,), outline=LINE + (255,), width=max(1, P(1.5)))
    d.text((P(x0 + 40), P(y0 + 40)), "CURRICULUM VITAE", font=F("osw", 30, 500), fill=GREY + (255,))
    d.text((P(x0 + 40), P(y0 + 86)), "Candidature spontanée", font=F("cori", 26, 500), fill=GREY + (255,))
    cx, cy, r = x1 - 82, y0 + 66, 44
    d.ellipse((P(cx - r), P(cy - r), P(cx + r), P(cy + r)), fill=(238, 231, 220, 255))
    d.ellipse((P(cx - 14), P(cy - 26), P(cx + 14), P(cy + 2)), fill=(212, 201, 186, 255))
    d.chord((P(cx - 28), P(cy + 10), P(cx + 28), P(cy + 66)), 180, 360, fill=(212, 201, 186, 255))
    d.line((P(x0 + 40), P(y0 + 140), P(x1 - 40), P(y0 + 140)), fill=LINE + (255,), width=max(1, P(2)))
    if bars:
        for k in range(5):
            yy = y0 + 420 + k * 32
            d.line((P(x0 + 40), P(yy), P(x1 - 40 - (k % 3) * 90), P(yy)), fill=(238, 231, 220, 255), width=P(9))
    return lay

def seg_hook(n):
    lines = ["Alicia Bedu, 21 ans.", "BTS MCO en alternance.", "Recherche un emploi."]
    sch = schedule(lines, 26, .25, .18); emit_typing(sch)
    t_end = sch[-1][0]
    strikes = [t_end + .3 + j * .2 for j in range(3)]
    for s in strikes: emit("scratch", s, d=.28)
    f = F("typ", 31)
    for i in range(n):
        t = i / FPS
        im = bg(); im.alpha_composite(cv_sheet())
        d = ImageDraw.Draw(im)
        vis, _ = visible(lines, sch, t)
        for j, s in enumerate(vis):
            d.text((P(110), P(398 + j * 64)), s, font=f, fill=INK)
        if t < t_end + .25 and int(t * 2.6) % 2 == 0:   # curseur
            j = max(k for k in range(3) if k == 0 or vis[k - 1] == lines[k - 1])
            x = P(110) + d.textlength(vis[j], font=f) + P(3)
            d.rectangle((x, P(402 + j * 64), x + P(14), P(434 + j * 64)), fill=INK)
        for j, s in enumerate(strikes):
            p = eout((t - s) / .28)
            if p > 0:
                L = d.textlength(lines[j], font=f); yy = P(419 + j * 64)
                d.line((P(104), yy, P(104) + (L + P(12)) * p, yy - P(3)), fill=BORD, width=P(5))
        a = eout((t - 1.9) / .5)
        text(im, "Ça, c'est moi sur un CV.\nTrois lignes.", "cor", 50, 878, INK, 600, alpha=a, dy=(1 - a) * 20)
        a = eout((t - strikes[-1] - .35) / .5)
        text(im, "Laissez-moi vous montrer", "cor", 54, 1032, BORD, 600, alpha=a, dy=(1 - a) * 20)
        a2 = eout((t - strikes[-1] - .55) / .5)
        text(im, "le reste.", "pin", 92, 1092, BORD, alpha=a2, dy=(1 - a2) * 20)
        yield zoomed(im, 1 + .03 * i / n)

@lru_cache(None)
def portrait_card():
    src = Image.open(MED + "portrait.jpg").convert("RGB")
    w = P(430); ph = src.resize((w, w), Image.LANCZOS)
    m = Image.new("L", (w, w), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, w - 1), P(30), fill=255)
    pad = P(50); lay = Image.new("RGBA", (w + 2 * pad, w + 2 * pad), (0, 0, 0, 0))
    sm = Image.new("L", lay.size, 0); ImageDraw.Draw(sm).rounded_rectangle((pad + P(4), pad + P(16), pad + w + P(4), pad + w + P(18)), P(30), fill=95)
    sh = Image.new("RGBA", lay.size, (60, 40, 30, 0)); sh.putalpha(sm.filter(ImageFilter.GaussianBlur(P(20))))
    lay.alpha_composite(sh); lay.paste(ph, (pad, pad), m)
    return lay

def seg_hero(n):
    card = portrait_card()
    emit("whoosh", .17, d=.8)
    for i in range(n):
        t = i / FPS
        im = bg()
        a = eout((t - .05) / .5)
        z = .94 + .06 * eout(t / .8) + .02 * i / n
        c = card.resize((int(card.width * z), int(card.height * z)), Image.BICUBIC)
        paste(im, fade(c, a), (W - c.width) // 2, P(470) - c.height // 2)
        text(im, "Bonjour, moi c'est", "cori", 46, 745, INK, 500, alpha=eout((t - .3) / .5))
        text(im, "Alicia Bedu", "pin", 128, 790, BORD, maxw=700, wipe=ease((t - .45) / 1.0))
        a = eout((t - 1.4) / .5)
        text(im, "JE NE TIENS PAS EN 3 LIGNES", "osw", 34, 1010, INK, 500, alpha=a, dy=(1 - a) * 16)
        a = eout((t - 1.7) / .5)
        text(im, "Ma vraie candidature", "cori", 40, 1060, GREY, 500, alpha=a, dy=(1 - a) * 16)
        yield zoomed(im, 1 + .02 * i / n)

def seg_opener(n, cvline, big, script):
    cps = max(30, len(cvline) / .62)
    sch = schedule([cvline], cps, .12); emit_typing(sch, .8)
    t_strike = sch[-1][0] + .1; emit("scratch", t_strike, d=.25)
    t_in = t_strike + .2
    f = F("typ", min(32, int(600 / (.6 * len(cvline)))))
    hb = height(big, "osw", 92, 600, sp=1.02)
    y_big = 640 - (hb + 120) / 2 + 40
    for i in range(n):
        t = i / FPS
        im = bg(); d = ImageDraw.Draw(im)
        text(im, "SUR MON CV", "osw", 24, y_big - 190, GREY, 500)
        L = d.textlength(fr(cvline), font=f); x = (W - L) / 2
        vis, _ = visible([fr(cvline)], schedule([fr(cvline)], cps, .12), t)
        d.text((x, P(y_big - 140)), vis[0], font=f, fill=GREY)
        p = eout((t - t_strike) / .25)
        if p > 0:
            yy = P(y_big - 140) + f.size * .55
            d.line((x - P(8), yy, x - P(8) + (L + P(16)) * p, yy - P(3)), fill=BORD, width=P(5))
        a = eout((t - t_in) / .45); dy = (1 - a) * 28
        text(im, "EN VRAI", "osw", 24, y_big - 40, GOLD, 500, alpha=a, dy=dy)
        yb = text(im, big, "osw", 92, y_big, INK, 600, sp=1.02, alpha=a, dy=dy)
        a2 = eout((t - t_in - .2) / .45)
        text(im, script, "pin", 112, yb - 8, BORD, alpha=a2, dy=(1 - a2) * 28)
        yield im

# ---------------- site dans un téléphone ----------------
SX, SY, SW, SH = 160, 390, 400, 711
@lru_cache(None)
def phone_layer():
    bz, r = 13, 58
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle((P(SX - bz + 8), P(SY - bz + 26), P(SX + SW + bz + 8), P(SY + SH + bz + 34)), P(r), fill=110)
    sh = Image.new("RGBA", (W, H), (60, 35, 28, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(P(24))))
    lay.alpha_composite(sh)
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((P(SX - bz), P(SY - bz), P(SX + SW + bz), P(SY + SH + bz)), P(r), fill=(34, 28, 27, 255))
    d.rounded_rectangle((P(SX - bz + 3), P(SY - bz + 3), P(SX + SW + bz - 3), P(SY + SH + bz - 3)), P(r - 3), outline=(78, 66, 62, 255), width=max(1, P(1.5)))
    return lay
@lru_cache(None)
def screen_mask():
    m = Image.new("L", (P(SW), P(SH)), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, P(SW) - 1, P(SH) - 1), P(44), fill=255); return m

def seg_site(n):
    frames = sorted(glob.glob(f"{S}/site/f*.jpg"))
    for i in range(n):
        t = i / FPS
        im = bg()
        a = eout(t / .45)
        text(im, "MON PORTFOLIO", "osw", 24, 92, GOLD, 500, alpha=a)
        yb = text(im, "CE SITE, JE L'AI", "osw", 70, 128, INK, 600, alpha=a, dy=(1 - a) * 20)
        a2 = eout((t - .2) / .45)
        text(im, "imaginé et créé", "pin", 96, yb - 24, BORD, alpha=a2, dy=(1 - a2) * 20)
        fy = 5 * np.sin(2 * np.pi * t / 3.2)
        ph = phone_layer(); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        k = min(len(frames) - 1, int(i * (len(frames) - 1) / max(1, n - 1)))
        scr = Image.open(frames[k]).convert("RGB").resize((P(SW), P(SH)), Image.BICUBIC)
        frame = ph.copy(); frame.paste(scr, (P(SX), P(SY)), screen_mask())
        paste(im, frame, 0, P(fy))
        a3 = eout((t - .9) / .5)
        text(im, "Design · photos · vidéos · textes · version anglaise", "cor", 34, 1168, INK, 600, maxw=660, alpha=a3)
        yield im

# ---------------- photos ----------------
def seg_photo(n, path, cap, cap2=None, label=None, z0=1.0, z1=1.1, fx=.5, fy=.4, flip=False):
    src = load(path, flip); sw = n * .5
    for i in range(n):
        t = i / FPS
        im = cover(src, z0 + (z1 - z0) * i / n, fx, fy)
        im.alpha_composite(grad_bottom())
        a = eout((t - .1) / .45)
        if label: text(im, label, "osw", 26, 92, CREAM, 500, alpha=a, shadow=True)
        if cap2 is None:
            text(im, cap, "cor", 56, 1105, CREAM, 600, maxw=640, alpha=a, dy=(1 - a) * 22, shadow=True, anchor="center")
        else:
            p = ease((i - sw) / 7)
            text(im, cap, "cor", 56, 1105, CREAM, 600, maxw=640, alpha=a * (1 - p), dy=(1 - a) * 22 - p * 14, shadow=True, anchor="center")
            text(im, cap2, "cor", 56, 1105, CREAM, 600, maxw=640, alpha=p, dy=(1 - p) * 14, shadow=True, anchor="center")
        yield im

def seg_photo_card(n, path, items, flip=False, blur=22, dark=.55, z=(1.0, 1.06), yc=640):
    base = blurred(path, flip, blur, dark)
    for i in range(n):
        im = zoomed(base, z[0] + (z[1] - z[0]) * i / n).copy() if z[1] > z[0] else base.copy()
        stack(im, items, i / FPS, yc, shadow=True)
        yield im

def seg_card(n, items, col=CREAM, yc=640):
    for i in range(n):
        im = bg(col); stack(im, items, i / FPS, yc); yield im

def seg_stair(n, steps, beats):
    bounds, acc = [], 0
    for b in beats: bounds.append(acc); acc += b * BEAT
    for k, b in enumerate(bounds): emit("shutter", b / FPS + (.1 if k == 0 else 0))
    for i in range(n):
        k = bisect.bisect_right(bounds, i) - 1
        li = i - bounds[k]; ln = (bounds[k + 1] if k + 1 < len(bounds) else n) - bounds[k]
        img, txt = steps[k]
        im = cover(load(img), 1.04 + .07 * li / ln, fy=.28)
        im.alpha_composite(grad_bottom(225, .42))
        lay = Image.new("RGBA", (W, P(160)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        bx, sw, sh = 190, 85, 30
        for j in range(4):
            hh = (j + 1) * sh * (eout(li / 8) if j == k else (1 if j < k else 1))
            col = GOLD + (255,) if j <= k else (255, 255, 255, 60)
            d.rectangle((P(bx + j * sw), P(150 - hh), P(bx + (j + 1) * sw - 8), P(150)), fill=col)
        paste(im, lay, 0, P(1225 - 150))
        text(im, f"ÉTAPE {k + 1}", "osw", 26, 860, GOLD, 500, shadow=True)
        a = eout(li / FPS / .3)
        text(im, txt, "cor", 58, 904, CREAM, 600, maxw=640, alpha=a, dy=(1 - a) * 18, shadow=True)
        if k > 0: overlay(im, (255, 255, 255), .85 * (1 - li / 6) if li < 6 else 0)
        yield im

def seg_brands(n):
    names = [("Hôtel Aquabella", "cori", 58, 500, INK), ("NUNO SIGNATURE", "osw", 50, 500, BORD), ("Olfazeta", "pin", 84, None, INK),
             ("TENNIS CLUB QUEIREL", "osw", 46, 500, INK), ("NSK Consult Cars", "cori", 56, 500, BORD), ("DivaGlam", "pin", 84, None, INK)]
    for k in range(len(names)): emit("pop", (16 + k * 10) / FPS, v=.7)
    items = [T("ILS M'ONT FAIT", "osw", 66, INK, 600), T("confiance", "pin", 104, BORD, gap=-28, at=.15)]
    for k, (s, f, z, w, c) in enumerate(names):
        items.append(T(s, f, z, c, w, at=(16 + k * 10) / FPS, gap=38 if k == 0 else 4))
    for i in range(n):
        im = bg(); stack(im, items, i / FPS, 640); yield im

def seg_check(n, title, script, items, col=CREAM, first=24):
    times = [(first + k * BEAT) / FPS for k in range(len(items))]
    for tt in times: emit("pop", tt + .05, v=.9)
    ht = height(title, "osw", 66, 600)
    hi = [max(84, height(s, "cor", 48, 600, maxw=470)) + 26 for s in items]
    y0 = 640 - (ht + 140 + sum(hi)) / 2
    for i in range(n):
        t = i / FPS
        im = bg(col)
        a = eout(t / .45)
        yb = text(im, title, "osw", 66, y0, INK, 600, alpha=a, dy=(1 - a) * 22)
        a2 = eout((t - .15) / .45)
        text(im, script, "pin", 100, yb - 26, BORD, alpha=a2, dy=(1 - a2) * 22)
        y = y0 + ht + 140
        for k, (s, tt) in enumerate(zip(items, times)):
            p = eout((t - tt) / .35)
            if p > 0:
                cx, r = 128, 24
                lay = Image.new("RGBA", (W, P(80)), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
                dl.ellipse((P(cx - r), P(34 - r), P(cx + r), P(34 + r)), outline=BORD + (int(255 * p),), width=P(3))
                q = eout((t - tt - .08) / .25)
                pts = [(cx - 11, 34), (cx - 3, 44), (cx + 13, 22)]
                if q > 0:
                    q1, q2 = min(1, q * 2), max(0, q * 2 - 1)
                    x1 = pts[0][0] + (pts[1][0] - pts[0][0]) * q1; y1 = pts[0][1] + (pts[1][1] - pts[0][1]) * q1
                    dl.line((P(pts[0][0]), P(pts[0][1]), P(x1), P(y1)), fill=BORD + (255,), width=P(4))
                    if q2 > 0:
                        x2 = pts[1][0] + (pts[2][0] - pts[1][0]) * q2; y2 = pts[1][1] + (pts[2][1] - pts[1][1]) * q2
                        dl.line((P(pts[1][0]), P(pts[1][1]), P(x2), P(y2)), fill=BORD + (255,), width=P(4))
                paste(im, lay, 0, P(y))
                text(im, s, "cor", 48, y + 6, INK, 600, maxw=470, alpha=p, dy=(1 - p) * 12, align=176)
            y += hi[k]
        yield im

def seg_words(n, label, words, script, script_at):
    for k in range(len(words)): emit("pop", k * BEAT / FPS + .25, v=.8)
    for i in range(n):
        t = i / FPS
        im = bg()
        text(im, label, "osw", 24, 300, GOLD, 500, alpha=eout(t / .4))
        for k, w in enumerate(words):
            tk = k * BEAT / FPS + .2
            a = eout((t - tk) / .3)
            if a <= 0: continue
            g = ease((t - tk - BEAT / FPS) / .25) if k < len(words) - 1 else ease((t - script_at) / .3) * .6
            col = tuple(int(INK[c] + (GREY[c] - INK[c]) * g * .75) for c in range(3))
            text(im, w, "osw", 92, 360 + k * 112, col, 600, alpha=a, dy=(1 - a) * 24)
        a = eout((t - script_at) / .45)
        text(im, script, "pin", 74, 360 + len(words) * 112 + 8, BORD, maxw=680, alpha=a, dy=(1 - a) * 22)
        yield im

def seg_montage(n, paths, each, cap, label=None):
    for i in range(n):
        k = min(len(paths) - 1, i // each); li = i - k * each
        im = cover(load(paths[k]), 1.06 + .05 * li / each)
        im.alpha_composite(grad_bottom())
        if label: text(im, label, "osw", 26, 92, CREAM, 500, shadow=True)
        a = eout(i / FPS / .4)
        text(im, cap, "cor", 56, 1105, CREAM, 600, maxw=640, alpha=a, dy=(1 - a) * 20, shadow=True, anchor="center")
        yield im

# ---------------- vidéos ----------------
def probe(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())

def frames_of(path, start, n, speed=1.0):
    src = path if path.startswith("/") else MED + path
    vf = f"setpts=PTS/{speed:.5f},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-i", src, "-vf", vf, "-frames:v", str(n),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    last = None
    try:
        for _ in range(n):
            b = p.stdout.read(W * H * 3)
            if len(b) == W * H * 3: last = Image.frombytes("RGB", (W, H), b)
            yield last.convert("RGBA")
    finally:
        p.kill(); p.wait()

def caption_top(im, cap, label, a, alpha2=None, cap2=None, p=0):
    im.alpha_composite(grad_top())
    if label: text(im, label, "osw", 26, 70, CREAM, 500, alpha=a, shadow=True)
    text(im, cap, "cor", 54, 200, CREAM, 600, maxw=640, alpha=a * (1 - p), dy=(1 - a) * 18 - p * 12, shadow=True, anchor="center")
    if cap2: text(im, cap2, "cor", 54, 200, CREAM, 600, maxw=640, alpha=p, dy=(1 - p) * 12, shadow=True, anchor="center")

def seg_clip(n, path, cap, label=None, start=0.0, speed=1.0, fit=False, cap2=None):
    src = path if path.startswith("/") else MED + path
    if fit: speed = (probe(src) - start - .05) / (n / FPS)
    for i, im in enumerate(frames_of(src, start, n, speed)):
        a = eout((i / FPS - .1) / .45)
        caption_top(im, cap, label, a, cap2=cap2, p=ease((i - n * .5) / 7) if cap2 else 0)
        yield im

def seg_clips(n, pieces, each, cap, label):
    i = 0
    for k, (path, st) in enumerate(pieces):
        m = each if k < len(pieces) - 1 else n - each * (len(pieces) - 1)
        for im in frames_of(path, st, m):
            a = eout((i / FPS - .1) / .45)
            caption_top(im, cap, label, a); i += 1
            yield im

# ---------------- diplôme, chiffres ----------------
@lru_cache(None)
def diploma_card():
    src = Image.open(MED + "diplome-cm.jpg").convert("RGB")
    w = P(540); h = int(src.height * w / src.width); b = P(12)
    card = Image.new("RGBA", (w + 2 * b, h + 2 * b), PAPER + (255,)); card.paste(src.resize((w, h), Image.LANCZOS), (b, b))
    pad = P(60); lay = Image.new("RGBA", (card.width + 2 * pad, card.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new("L", lay.size, 0); ImageDraw.Draw(m).rectangle((pad + P(6), pad + P(16), pad + card.width + P(6), pad + card.height + P(16)), fill=95)
    sh = Image.new("RGBA", lay.size, (60, 40, 30, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(P(20))))
    lay.alpha_composite(sh); lay.alpha_composite(card, (pad, pad))
    return lay.rotate(-2.2, Image.BICUBIC, expand=True)

def seg_diploma(n):
    card = diploma_card()
    for i in range(n):
        t = i / FPS
        im = bg()
        a = eout(t / .45)
        yb = text(im, "CERTIFIÉE EN", "osw", 62, 170, INK, 600, alpha=a, dy=(1 - a) * 20)
        a2 = eout((t - .15) / .45)
        text(im, "community management", "pin", 84, yb - 2, BORD, maxw=660, alpha=a2, dy=(1 - a2) * 20)
        z = .96 + .06 * eout(t / 1.2) + .02 * i / n
        c = card.resize((int(card.width * z), int(card.height * z)), Image.BICUBIC)
        a3 = eout((t - .1) / .5)
        paste(im, fade(c, a3), (W - c.width) // 2, P(770) - c.height // 2 + int((1 - a3) * P(30)))
        a4 = eout((t - .7) / .5)
        text(im, "Up&Com · certification enregistrée auprès de France Compétences", "cor", 33, 1125, GREY, 600, maxw=600, alpha=a4)
        yield im

def seg_stats(n):
    for k in range(14): emit("count", .15 + k * .065, v=.5 + .5 * k / 13)
    for i in range(n):
        t = i / FPS
        v = int(round(5000 * eout((t - .15) / .95) / 50) * 50)
        im = bg()
        stack(im, [T(f"{v:,}".replace(",", " "), "osw", 200, INK, 600),
                   T("abonnés sur TikTok", "pin", 84, BORD, gap=-8, at=.3, maxw=680),
                   T("+175k j'aime", "cor", 52, INK, 600, gap=40, at=.8),
                   T("114k vues sur mes 12 derniers posts Instagram", "cor", 44, GREY, 600, gap=6, at=1.0, maxw=560)], t, 620)
        yield im

# ---------------- mots, débordement, fin ----------------
def seg_flash(n, words, each):
    for i in range(n):
        k = min(len(words) - 1, i // each); li = i - k * each
        dark = k % 2 == 1
        im = bg(DEEP if dark else CREAM)
        big, scr = words[k]
        a = eout(li / 5)
        items = [T(big, "osw", 100, CREAM if dark else INK, 600)]
        if scr: items.append(T(scr, "pin", 104, GOLD if dark else BORD, gap=-30))
        hs = sum(height(it["s"], it["f"], it["z"], it.get("w")) for it in items) - (30 if scr else 0)
        y = 640 - hs / 2
        for it in items:
            y += it["gap"]
            y = text(im, it["s"], it["f"], it["z"], y, it["c"], it["w"], alpha=a, dy=(1 - a) * 16)
        yield im

def seg_overflow(n):
    base = ["Alicia Bedu, 21 ans.", "BTS MCO en alternance.", "Recherche un emploi."]
    extra = ["Crée des sites web.", "Modèle photo, shootings payés.", "Cavalière depuis ses 3 ans.", "2 chevaux sous sa garde.",
             "Fitness Park : vente, Insta.", "Commerciale auto, à son compte.", "Travel planner : Ali Travel.",
             "Community manager certifiée.", "Créatrice de contenu.", "A monté son agence de com.", "Babysitting.",
             "Vente d'olives au marché.", "Service traiteur.", "Biocoop.", "Le camping de ses parents.", "Stage vétérinaire."]
    t0, dt = .45, .1
    for k in range(len(extra)): emit("tick", t0 + k * dt, v=1.0); emit("tick", t0 + k * dt + .035, v=.6)
    t_band = t0 + len(extra) * dt + .35
    emit("whoosh", t_band - .1, d=.6)
    f = F("typ", 27)
    for i in range(n):
        t = i / FPS
        im = bg(); im.alpha_composite(cv_sheet(bars=False))
        d = ImageDraw.Draw(im)
        for j, s in enumerate(base): d.text((P(110), P(398 + j * 46)), s, font=f, fill=INK)
        for k, s in enumerate(extra):
            if t >= t0 + k * dt:
                d.text((P(110), P(398 + (k + 3) * 46)), fr(s), font=f, fill=BORD)
        a = eout((t - t_band) / .45)
        if a > 0:
            lay = Image.new("RGBA", (W, P(340)), CREAM + (int(250 * a),))
            m = np.zeros((P(340), W), np.float32); m[:] = np.clip(np.linspace(0, 4, P(340)), 0, 1)[:, None]
            lay.putalpha(Image.fromarray((m * 250 * a).astype(np.uint8)))
            paste(im, lay, 0, H - P(340))
            yb = text(im, "JE NE TIENS PAS", "osw", 84, 1000, INK, 600, alpha=a, dy=(1 - a) * 24)
            a2 = eout((t - t_band - .2) / .45)
            text(im, "en 3 lignes.", "pin", 120, yb - 34, BORD, alpha=a2, dy=(1 - a2) * 24)
        yield zoomed(im, 1 + .025 * i / n)

def qr_img():
    import qrcode
    q = qrcode.QRCode(border=2, box_size=1, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data("https://justalipro13-glitch.github.io/Portfolio/"); q.make(fit=True)
    m = q.get_matrix(); N = len(m); box = max(1, P(250) // N)
    img = Image.new("RGBA", (N * box, N * box), PAPER + (255,)); d = ImageDraw.Draw(img)
    for y in range(N):
        for x in range(N):
            if m[y][x]: d.rectangle((x * box, y * box, (x + 1) * box - 1, (y + 1) * box - 1), fill=BORD + (255,))
    return img

def seg_end(n):
    qr = qr_img()
    for i in range(n):
        t = i / FPS
        im = bg()
        a = eout(t / .5)
        text(im, "Alicia Bedu", "pin", 118, 130, BORD, maxw=700, wipe=ease(t / 1.0))
        a = eout((t - .35) / .45)
        yb = text(im, "CHOISISSEZ-MOI", "osw", 70, 350, INK, 600, alpha=a, dy=(1 - a) * 20)
        a = eout((t - .55) / .45)
        text(im, "pour qui je suis.", "pin", 100, yb - 28, BORD, alpha=a, dy=(1 - a) * 20)
        a = eout((t - .85) / .5)
        if a > 0:
            card = Image.new("RGBA", (qr.width + P(28), qr.height + P(28)), (0, 0, 0, 0))
            ImageDraw.Draw(card).rounded_rectangle((0, 0, card.width - 1, card.height - 1), P(16), fill=PAPER + (255,), outline=LINE + (255,), width=max(1, P(1.5)))
            card.alpha_composite(qr, (P(14), P(14)))
            paste(im, fade(card, a), (W - card.width) // 2, P(700) - card.height // 2 + int((1 - a) * P(20)))
        a = eout((t - 1.0) / .5)
        text(im, "Mon portfolio, fait par moi", "cori", 38, 862, GREY, 500, alpha=a)
        a = eout((t - 1.2) / .5)
        text(im, "justali.pro13@gmail.com", "cor", 54, 952, INK, 600, alpha=a, dy=(1 - a) * 14)
        text(im, "06 38 10 45 52", "cor", 54, 1017, INK, 600, alpha=a, dy=(1 - a) * 14)
        yield im

# ---------------- le scénario ----------------
class Seg:
    def __init__(self, name, beats, fn, *args, xf=8, whoosh=False, **kw):
        self.name, self.beats, self.fn, self.args, self.kw, self.xf, self.whoosh = name, beats, fn, args, kw, xf, whoosh
def op(name, cv, big, scr, beats=3): return Seg(name, beats, seg_opener, cv, big, scr, whoosh=True)

ILL = S + "/ill/"
SEGS = [
    Seg("hook", 10, seg_hook, xf=0),
    Seg("hero", 6, seg_hero, xf=10),
    op("op_site", "Compétences : Canva, CapCut.", "JE CRÉE DES", "sites web", 4),
    Seg("site_ill", 4, seg_photo, ILL + "site.png", "Le soir, je conçois des sites internet.", z0=1.0, z1=1.08),
    Seg("site", 7, seg_site),
    op("op_model", "Centres d'intérêt : photo.", "MODÈLE PHOTO,", "pas à pas"),
    Seg("stair", 13, seg_stair, [("m07.jpg", "Au début : des collabs, juste pour m'amuser."),
                                 ("m00.jpg", "Puis des photographes m'ont recontactée."),
                                 ("m25.jpg", "Puis des marques m'ont offert leurs produits."),
                                 ("m36.jpg", "Aujourd'hui : des shootings rémunérés.")], [3, 3, 3, 4]),
    Seg("brands", 6, seg_brands),
    op("op_horse", "Loisirs : équitation.", "DEPUIS MES", "3 ans"),
    Seg("horse1", 5, seg_photo, ILL + "chevaux.png", "Le cheval, c'est ma passion. Mon havre de paix.", z0=1.0, z1=1.08),
    Seg("horse2", 5, seg_photo_card, ILL + "chevaux.png", [T("AUJOURD'HUI, JE M'OCCUPE DE", "osw", 56, CREAM, 600, maxw=560),
                                                          T("deux chevaux", "pin", 120, GOLD, gap=-12, at=.2),
                                                          T("en pension, en totale autonomie.", "cor", 52, CREAM, 600, gap=10, at=.6)]),
    Seg("horse3", 6, seg_photo, "cavaliers-1.jpg", "Leurs propriétaires me les confient.", "Les responsabilités ? J'adore ça."),
    op("op_gym", "Alternance : Fitness Park.", "J'ÉTAIS LÀ POUR", "vendre"),
    Seg("gym_ill", 4, seg_photo, ILL + "gym.png", "Accueillir, conseiller, vendre…", z0=1.0, z1=1.08),
    Seg("gym_check", 7, seg_check, "J'AI VOULU", "tout comprendre",
        ["L'accueil des adhérents", "La vente des abonnements", "Le management, grâce à mon tuteur", "La communication du club"]),
    Seg("gym_ill2", 4, seg_photo, ILL + "gym2.png", "J'ai géré l'Instagram de deux clubs.", z0=1.0, z1=1.08),
    Seg("gym_more", 4, seg_card, [T("QUAND JE ME SENS BIEN QUELQUE PART,", "osw", 62, INK, 600, maxw=600),
                                  T("je donne plus.", "pin", 120, BORD, gap=-8, at=.3)]),
    op("op_auto", "Commerciale indépendante, automobile.", "RIEN SANS", "rien"),
    Seg("auto_ill", 5, seg_photo, ILL + "auto.png", "À mon compte : pas de fixe.", "Pas de travail, pas d'argent.", z0=1.0, z1=1.08),
    Seg("auto_words", 6, seg_words, "AGENCES TRANSAKAUTO", ["PROSPECTER", "ESTIMER", "NÉGOCIER", "CONSEILLER"],
        "et surtout : la relation client", 2.75),
    op("op_travel", "Loisirs : voyages.", "J'AI TOUJOURS TOUT", "organisé seule"),
    Seg("travel_ill", 6, seg_photo, ILL + "travel.png", "Autour de moi, on me disait : « waouh ».", "Alors j'en ai fait un métier.", z0=1.0, z1=1.08),
    Seg("ali", 7, seg_photo_card, ILL + "travel.png", [T("ALI", "osw", 120, CREAM, 600), T("Travel", "pin", 140, GOLD, gap=-30, at=.15),
                                                       T("Vous partez. Je gère tout.", "cor", 60, CREAM, 600, gap=20, at=.5),
                                                       T("Itinéraires sur mesure · hébergements · transports · activités · carnets de voyage",
                                                         "cor", 42, CREAM, 500, gap=26, at=1.0, maxw=560)]),
    op("op_crea", "Compétences : réseaux sociaux.", "JE NE GÈRE PAS DES COMPTES, JE CRÉE DES", "univers", 4),
    Seg("diploma", 5, seg_diploma),
    Seg("stats", 4, seg_stats),
    Seg("brochure", 6, seg_clip, f"{S}/brochure_src.mp4", "J'ai même voulu lancer ma propre agence de com.", "JUSTALI · MA PLAQUETTE", fit=True),
    Seg("project", 7, seg_card, [T("UN PROJET EN", "osw", 72, INK, 600), T("attente", "pin", 124, BORD, gap=-12, at=.15),
                                 T("Tout était prêt : le nom, l'offre, la plaquette. Il manquait le budget.", "cor", 48, INK, 600, gap=16, at=.5, maxw=580),
                                 T("Il verra le jour.", "cori", 62, BORD, 600, gap=26, at=2.3)]),
    op("op_baby", "Expérience : babysitting.", "LA CONFIANCE,", "au quotidien"),
    Seg("baby_ill", 4, seg_photo, ILL + "baby.png", "Chaque jour, je la récupérais à l'école.", z0=1.0, z1=1.08),
    Seg("baby_clip", 5, seg_clip, f"{S}/bb_boom.mp4", "On ne confie pas ça à n'importe qui.", "BABYSITTING"),
    Seg("learn", 3, seg_card, [T("J'ADORE APPRENDRE", "osw", 70, INK, 600), T("des autres", "pin", 120, BORD, gap=-12, at=.15),
                               T("… et apprendre aux autres.", "cori", 58, INK, 600, gap=16, at=.6)]),
    op("op_market", "Job : vente sur les marchés.", "J'AI VENDU DES", "olives"),
    Seg("market_clip", 6, seg_clip, f"{S}/marche.mp4", "Mon stand, mes clients… et mes olives.", "SUR LES MARCHÉS"),
    Seg("market_check", 6, seg_check, "MA PREMIÈRE ÉCOLE DE LA", "vente",
        ["Interpeller les passants", "Faire goûter, conseiller", "Rendre la monnaie, vite", "Sourire dès 7 h du matin"]),
    Seg("traiteur", 6, seg_photo, ILL + "traiteur.png", "Service traiteur en événementiel : le rythme, la rigueur, l'esprit d'équipe.",
        "Être discrète… et que tout soit parfait.", label="SERVICE TRAITEUR", z0=1.0, z1=1.08),
    Seg("roots", 6, seg_photo, ILL + "roots.png", "Biocoop, le camping de mes parents, un stage vétérinaire…", "Tout ça m'a construite.",
        label="MES PREMIÈRES EXPÉRIENCES", z0=1.0, z1=1.06),
    Seg("overflow", 7, seg_overflow),
    Seg("adjectives", 4, seg_flash, [("CURIEUSE", None), ("CRÉATIVE", None), ("AUTONOME", None), ("ENTREPRENANTE", None)], BEAT, xf=0),
    Seg("quote", 7, seg_card, [T("Je ne cherche pas juste un poste.", "cor", 60, CREAM, 600, at=.1, maxw=560),
                               T("Je cherche un endroit où grandir…", "cor", 60, CREAM, 600, gap=36, at=1.3, maxw=560),
                               T("et où faire grandir les autres.", "cori", 64, GOLD, 600, gap=36, at=2.5, maxw=560)], DEEP),
    Seg("end", 8, seg_end, xf=10),
]

# ---------------- rendu ----------------
segs = [SEGS[i] for i in ONLY] if ONLY else SEGS
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "medium", "-crf", "19" if K >= 1 else "24", "-pix_fmt", "yuv420p",
                       "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
def put(im): ff.stdin.write(im.convert("RGB").tobytes())
total, tail = 0, []
for gi, sg in enumerate(segs):
    START = total
    xf_next = segs[gi + 1].xf if gi + 1 < len(segs) else 0
    n = sg.beats * BEAT + xf_next
    SEGLOG.append(dict(name=sg.name, start=START, beats=sg.beats))
    if sg.whoosh: emit("whoosh", len(tail) / FPS * .5, d=.55)
    it = iter(sg.fn(n, *sg.args, **sg.kw))
    produced = 0; last = None
    def nxt():
        global produced, last
        try: last = next(it)
        except StopIteration: pass
        produced += 1; return last
    for k, a in enumerate(tail):
        b = nxt(); put(Image.blend(a, b, ease((k + 1) / (len(tail) + 1)))); total += 1
    buf = []
    while produced < n:
        buf.append(nxt())
        if len(buf) > xf_next: put(buf.pop(0)); total += 1
    tail = buf
    print(f"{gi:2d} {sg.name:15s} {START / FPS:6.2f}s  ({sg.beats} temps)", flush=True)
for im in tail: put(im); total += 1
ff.stdin.close(); ff.wait()
json.dump(dict(fps=FPS, beat_frames=BEAT, total_frames=total, segments=SEGLOG, events=EV), open(EVOUT, "w"), indent=1, ensure_ascii=False)
print("durée", total / FPS, "s")
