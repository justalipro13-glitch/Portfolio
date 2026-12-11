# Maquette « Je ne tiens pas en 3 lignes » — génère maquette.mp4 (720x1280, 30 i/s, sans son)
import subprocess, math, os, glob, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

S = os.path.dirname(os.path.abspath(__file__))
MED = "/home/user/Portfolio/media/"
OUT = sys.argv[1]
W, H, FPS = 720, 1280, 30
CREAM, BORD, INK, GOLD, GREY = (246, 240, 230), (123, 45, 59), (42, 34, 32), (212, 165, 90), (140, 130, 124)
DEEP = (74, 24, 34)

def osw(sz, w=600):
    f = ImageFont.truetype(f"{S}/f/Oswald.ttf", sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def cor(sz, w=500):
    f = ImageFont.truetype(f"{S}/f/Cormorant.ttf", sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def pin(sz): return ImageFont.truetype(f"{S}/f/Pinyon.ttf", sz)
def mono(sz): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", sz)

def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)

def wrap(d, text, font, maxw):
    out = []
    for para in text.split("\n"):
        line = ""
        for w_ in para.split(" "):
            t = (line + " " + w_).strip()
            if d.textlength(t, font=font) <= maxw: line = t
            else:
                if line: out.append(line)
                line = w_
        out.append(line)
    return out

def text_block(img, text, font, y, fill, maxw=620, spacing=1.18, alpha=1.0, shadow=False, anchor_y="top", dy=0):
    """Texte centré ; renvoie le bas du bloc."""
    if alpha <= 0: return y
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    lines = wrap(d, text, font, maxw)
    lh = int(font.size * spacing)
    total = lh * len(lines)
    if anchor_y == "center": y = y - total // 2
    y += dy
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=font); x = (W - tw) / 2
        if shadow:
            d.text((x + 2, y + i * lh + 3), ln, font=font, fill=(0, 0, 0, int(150 * alpha)))
        d.text((x, y + i * lh), ln, font=font, fill=fill + (int(255 * alpha),))
    if shadow:
        sh = lay.filter(ImageFilter.GaussianBlur(0.6)); lay = sh
    img.alpha_composite(lay)
    return y + total

def cover(im, w=W, h=H, zoom=1.0, fx=.5, fy=.5):
    s = max(w / im.width, h / im.height) * zoom
    nw, nh = im.width * s, im.height * s
    x0 = (nw - w) * fx; y0 = (nh - h) * fy
    box = (x0 / s, y0 / s, (x0 + w) / s, (y0 + h) / s)
    return im.resize((w, h), Image.BICUBIC, box=box)

GRAD = None
def grad():
    global GRAD
    if GRAD is None:
        a = np.zeros((H, W, 4), np.uint8)
        ys = np.linspace(0, 1, H)
        al = np.clip((ys - .45) / .55, 0, 1) ** 1.4 * 215
        top = np.clip((.18 - ys) / .18, 0, 1) * 120
        a[..., 3] = np.maximum(al, top)[:, None]
        GRAD = Image.fromarray(a, "RGBA")
    return GRAD

_tg = None
def TOPG():
    global _tg
    if _tg is None:
        a = np.zeros((H, W, 4), np.uint8); ys = np.linspace(0, 1, H)
        a[..., 3] = (np.clip((.33 - ys) / .33, 0, 1) ** 1.2 * 200)[:, None]
        _tg = Image.fromarray(a, "RGBA")
    return _tg

_cache = {}
def load(p):
    if p not in _cache: _cache[p] = Image.open(MED + p).convert("RGB")
    return _cache[p]

# ---------- segments (générateurs d'images RGBA) ----------
def cv_hook(dur=8.0):
    lines = ["Alicia Bedu, 21 ans.", "BTS MCO en alternance.", "Recherche un emploi."]
    n = int(dur * FPS)
    for i in range(n):
        t = i / FPS
        im = Image.new("RGBA", (W, H), CREAM + (255,)); d = ImageDraw.Draw(im)
        # feuille
        d.rounded_rectangle((70, 250, 650, 830), 14, fill=(255, 253, 249), outline=(226, 216, 202), width=2)
        d.text((110, 290), "CURRICULUM VITAE", font=osw(30, 500), fill=GREY)
        d.line((110, 340, 610, 340), fill=(226, 216, 202), width=2)
        f = mono(30)
        chars = int(max(0, t - .3) * 22)
        y = 400
        for ln in lines:
            s = ln[:max(0, chars)]; chars -= len(ln) + 6
            d.text((110, y), s, font=f, fill=INK)
            y += 70
        # curseur
        if t < 3.8 and int(t * 2.5) % 2 == 0:
            d.rectangle((110 + d.textlength(s, font=f) + 4, y - 70 + 4, 110 + d.textlength(s, font=f) + 20, y - 70 + 36), fill=INK)
        for k in range(6):  # lignes vides
            d.line((110, 640 + k * 28, 610 - (k % 3) * 90, 640 + k * 28), fill=(238, 231, 220), width=8)
        # ratures
        for j in range(3):
            p = ease((t - 4.0 - j * .25) / .35)
            if p > 0:
                ln = lines[j]; L = d.textlength(ln, font=f)
                yy = 400 + j * 70 + 20
                d.line((104, yy, 104 + (L + 12) * p, yy - 4), fill=BORD, width=6)
        a = ease((t - 2.6) / .6)
        text_block(im, "Ça, c'est moi sur un CV.\nTrois lignes.", cor(46, 600), 900, INK, alpha=a)
        a2 = ease((t - 5.3) / .6)
        if a2 > 0:
            text_block(im, "Laissez-moi vous montrer", cor(50, 600), 1060, BORD, alpha=a2)
            text_block(im, "le reste.", pin(78), 1112, BORD, alpha=a2)
        yield im

def hero(dur=3.4):
    src = load("hero-scape.jpg"); n = int(dur * FPS)
    for i in range(n):
        t = i / n
        im = cover(src, zoom=1.18 - .1 * t, fy=.45).convert("RGBA")
        im.alpha_composite(grad())
        a = ease((i / FPS - .3) / .9)
        text_block(im, "Alicia Bedu", pin(150), 760, CREAM, alpha=a, shadow=True)
        text_block(im, "JE NE TIENS PAS EN 3 LIGNES", osw(36, 500), 980, CREAM, alpha=ease((i / FPS - 1.2) / .6), shadow=True)
        yield im

def opener(cvline, big, script, dur=2.8):
    n = int(dur * FPS)
    for i in range(n):
        t = i / FPS
        im = Image.new("RGBA", (W, H), CREAM + (255,)); d = ImageDraw.Draw(im)
        d.text((W / 2, 380), "SUR MON CV", font=osw(26, 500), fill=GREY, anchor="mm")
        f = mono(32); s = cvline[:int(t * 32)]
        L = d.textlength(cvline, font=f); x = (W - L) / 2
        d.text((x, 440), s, font=f, fill=GREY)
        p = ease((t - 1.0) / .3)
        if p > 0: d.line((x - 8, 462, x - 8 + (L + 16) * p, 458), fill=BORD, width=5)
        a = ease((t - 1.2) / .45); dy = int((1 - a) * 30)
        if a > 0:
            text_block(im, "EN VRAI", osw(26, 500), 600, GOLD, alpha=a, dy=dy)
            yb = text_block(im, big, osw(92, 600), 650, INK, alpha=a, dy=dy, spacing=1.05)
            text_block(im, script, pin(110), yb - 10, BORD, alpha=ease((t - 1.45) / .45), dy=dy)
        yield im

def photo(path, caption, dur=2.8, label=None, z0=1.0, z1=1.12, fx=.5, fy=.4, big=False, contain=False):
    src = load(path); n = int(dur * FPS)
    if contain:
        bg = cover(src).filter(ImageFilter.GaussianBlur(30))
        s_ = W * .9 / src.width; fg = src.resize((int(src.width * s_), int(src.height * s_)), Image.LANCZOS)
    for i in range(n):
        t = i / n
        if contain:
            im = bg.copy(); z = z0 + (z1 - z0) * t
            g = fg.resize((int(fg.width * z), int(fg.height * z)), Image.BICUBIC)
            im.paste(g, ((W - g.width) // 2, (H - g.height) // 2 - 120)); im = im.convert("RGBA")
        else:
            im = cover(src, zoom=z0 + (z1 - z0) * t, fx=fx, fy=fy).convert("RGBA")
        im.alpha_composite(grad())
        a = ease((i / FPS - .15) / .45); dy = int((1 - a) * 24)
        if label: text_block(im, label, osw(28, 500), 90, CREAM, alpha=a, shadow=True)
        if caption:
            text_block(im, caption, cor(64 if big else 52, 600), 1110, CREAM, alpha=a, shadow=True, anchor_y="center", dy=dy, maxw=640)
        yield im

def todo(what, caption, dur=3.0):
    n = int(dur * FPS)
    for i in range(n):
        t = i / FPS
        im = Image.new("RGBA", (W, H), DEEP + (255,)); d = ImageDraw.Draw(im)
        # cadre pointillé
        x0, y0, x1, y1 = 60, 160, 660, 900
        for k in range(x0, x1, 28): d.line((k, y0, min(k + 14, x1), y0), fill=GOLD, width=3); d.line((k, y1, min(k + 14, x1), y1), fill=GOLD, width=3)
        for k in range(y0, y1, 28): d.line((x0, k, x0, min(k + 14, y1)), fill=GOLD, width=3); d.line((x1, k, x1, min(k + 14, y1)), fill=GOLD, width=3)
        if int(t * 2) % 2 == 0: d.ellipse((100, 200, 128, 228), fill=(220, 60, 60))
        d.text((142, 197), "REC", font=osw(30, 500), fill=CREAM)
        # caméra
        cx, cy = W // 2, 420
        d.rounded_rectangle((cx - 80, cy - 50, cx + 50, cy + 50), 12, outline=CREAM, width=5)
        d.polygon([(cx + 50, cy - 10), (cx + 95, cy - 40), (cx + 95, cy + 40), (cx + 50, cy + 10)], outline=CREAM, width=5)
        text_block(im, "À FILMER PAR TOI", osw(40, 600), 520, GOLD)
        text_block(im, what, cor(44, 500), 600, CREAM, maxw=540)
        if caption:
            a = ease((t - .3) / .5)
            text_block(im, caption, cor(54, 600), 1080, CREAM, alpha=a, anchor_y="center", maxw=640)
        yield im

def card(title, script, body=None, dur=3.0, bg=CREAM, fg=INK, acc=BORD, items=None):
    n = int(dur * FPS)
    for i in range(n):
        t = i / FPS
        im = Image.new("RGBA", (W, H), bg + (255,))
        a = ease(t / .45); dy = int((1 - a) * 26)
        y = 420 if not items else 300
        if title: y = text_block(im, title, osw(70, 600), y, fg, alpha=a, dy=dy, spacing=1.08)
        if script: y = text_block(im, script, pin(100), y - 6, acc, alpha=ease((t - .25) / .45), dy=dy) + 30
        if body: y = text_block(im, body, cor(46, 500), y + 10, fg, alpha=ease((t - .5) / .5), maxw=600) + 30
        if items:
            for k, it in enumerate(items):
                aa = ease((t - .6 - k * .28) / .35)
                y = text_block(im, it, cor(46, 600), y + 6, fg, alpha=aa, dy=int((1 - aa) * 18), maxw=620)
        yield im

def clip(path, start, dur, caption=None, label=None):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(start), "-i", path if path.startswith("/") else MED + path, "-t", str(dur),
                          "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    i = 0
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        im = Image.frombytes("RGB", (W, H), b).convert("RGBA")
        if caption or label:
            im.alpha_composite(grad())
            a = ease((i / FPS - .15) / .45)
            im.alpha_composite(TOPG())
            if label: text_block(im, label, osw(28, 500), 70, CREAM, alpha=a, shadow=True)
            if caption: text_block(im, caption, cor(52, 600), 230, CREAM, alpha=a, shadow=True, anchor_y="center", maxw=640)
        i += 1
        yield im

def site(caption, label):
    fr = sorted(glob.glob(f"{S}/site/f*.jpg"))[::2]
    for i, f in enumerate(fr):
        im = Image.open(f).convert("RGB").resize((W, H), Image.BICUBIC).convert("RGBA")
        a = ease((i / FPS - .15) / .45)
        d = ImageDraw.Draw(im); d.rectangle((0, 1000, W, H), fill=DEEP + (255,)); f = osw(26, 500); L = d.textlength(label, font=f)
        d.rounded_rectangle(((W-L)/2-22, 1196, (W+L)/2+22, 1244), 24, fill=BORD)
        d.text((W/2, 1220), label, font=f, fill=CREAM, anchor="mm")
        text_block(im, caption[0] if i < len(fr) * .55 else caption[1], cor(50, 600), 1100, CREAM, shadow=True, anchor_y="center", maxw=640)
        yield im

def staircase(steps, dur_each=1.9):
    # 4 marches : photo à gauche qui change + marche qui monte
    for k, (img, txt) in enumerate(steps):
        src = load(img); n = int(dur_each * FPS)
        for i in range(n):
            t = i / n
            im = cover(src, zoom=1.04 + .06 * t, fy=.3).convert("RGBA")
            im.alpha_composite(grad())
            d = ImageDraw.Draw(im)
            # escalier
            bx, by, sw, sh = 150, 1230, 105, 34
            for j in range(4):
                col = GOLD if j <= k else (255, 255, 255)
                al = 255 if j <= k else 70
                lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
                dl.rectangle((bx + j * sw, by - (j + 1) * sh, bx + (j + 1) * sw - 6, by), fill=col + (al,))
                im.alpha_composite(lay)
            text_block(im, f"ÉTAPE {k + 1}", osw(30, 500), 900, GOLD, shadow=True)
            a = ease(i / FPS / .35)
            text_block(im, txt, cor(56, 600), 950, CREAM, shadow=True, alpha=a, maxw=640)
            yield im

def flash(words, each=0.9, bg=CREAM):
    for w_ in words:
        n = int(each * FPS)
        for i in range(n):
            im = Image.new("RGBA", (W, H), bg + (255,))
            a = ease(i / FPS / .25)
            text_block(im, w_[0], osw(84, 600), 560, INK, alpha=a, anchor_y="center")
            if len(w_) > 1: text_block(im, w_[1], pin(96), 640, BORD, alpha=a)
            yield im

def montage(paths, each=0.45, caption=None):
    for k, pth in enumerate(paths):
        src = load(pth); n = int(each * FPS)
        for i in range(n):
            im = cover(src, zoom=1.05 + .05 * i / n).convert("RGBA")
            if caption:
                im.alpha_composite(grad())
                text_block(im, caption, cor(52, 600), 1110, CREAM, shadow=True, anchor_y="center", maxw=640)
            yield im

def end_card(dur=5.0):
    qr = None
    try:
        import qrcode
        q = qrcode.QRCode(border=1, box_size=8); q.add_data("https://justalipro13-glitch.github.io/Portfolio/"); q.make()
        qr = q.make_image(fill_color=BORD, back_color=(255, 253, 249)).convert("RGBA").resize((260, 260), Image.NEAREST)
    except Exception: pass
    n = int(dur * FPS)
    for i in range(n):
        t = i / FPS
        im = Image.new("RGBA", (W, H), CREAM + (255,))
        a = ease(t / .5)
        text_block(im, "Alicia Bedu", pin(130), 180, BORD, alpha=a)
        text_block(im, "CHOISISSEZ-MOI POUR QUI JE SUIS.", osw(40, 600), 400, INK, alpha=a)
        if qr:
            lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); lay.paste(qr, ((W - 260) // 2, 520))
            if a < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
            im.alpha_composite(lay)
        text_block(im, "Mon portfolio, fait par moi", cor(40, 500), 800, GREY, alpha=a)
        text_block(im, "justali.pro13@gmail.com\n06 38 10 45 52", cor(50, 600), 900, INK, alpha=ease((t - .4) / .5))
        yield im

# ---------- scénario ----------
SEG = [
    cv_hook(),
    hero(),
    # 1. Créatrice de sites
    opener("Compétences : Canva, CapCut.", "JE CONSTRUIS DES", "sites"),
    site(["Ce portfolio ? Je l'ai imaginé et construit moi-même.",
          "Design, photos, vidéos, version anglaise : tout."], "MON SITE, FAIT PAR MOI"),
    # 2. Modèle photo
    opener("Centres d'intérêt : photo.", "MODÈLE PHOTO,", "pas à pas"),
    staircase([("m07.jpg", "Des collaborations, au départ juste pour m'amuser."),
               ("m00.jpg", "Puis des photographes qui me recontactent."),
               ("m25.jpg", "Puis des marques qui m'envoient leurs produits."),
               ("m36.jpg", "Aujourd'hui : des shootings rémunérés.")]),
    card("ILS M'ONT FAIT", "confiance", items=["Hôtel Aquabella", "NUNO Signature", "Olfazeta", "Tennis Club Queirel", "NSK Consult Cars", "DivaGlam"], dur=3.4),
    # 3. Cheval
    opener("Loisirs : équitation.", "DEPUIS MES", "3 ans"),
    photo("cavaliers-0.jpg", "Le cheval, c'est ma passion. Et mon plus grand havre de paix.", 3.0),
    todo("Toi aux écuries : brosser, nourrir, sortir tes deux chevaux. Plans serrés : mains, licol, regard du cheval.",
         "Aujourd'hui, je m'occupe de deux chevaux en pension. En totale autonomie.", 3.4),
    photo("cavaliers-1.jpg", "Leurs propriétaires me les confient. Les responsabilités, j'adore ça.", 3.0),
    # 4. Salles de sport
    opener("Alternance : Fitness Park.", "J'ÉTAIS LÀ POUR", "vendre"),
    todo("Ici : ta vidéo Fitness Park « entretiens » (et tes photos de Noël), enregistrées depuis Instagram.",
         "…et j'ai voulu tout comprendre : l'accueil, la vente, le management.", 3.4),
    card("ET J'AI DONNÉ", "plus", body="Grâce à mon tuteur, j'ai découvert le côté manager. J'ai géré l'Instagram de deux clubs.\n\nQuand je me sens bien quelque part, j'ai envie de le pousser plus haut.", dur=4.2),
    # 5. Automobile
    opener("Commerciale indépendante, automobile.", "RIEN SANS", "rien"),
    photo("m14.jpg", "À mon compte : pas de fixe. Pas de travail, pas d'argent.", 3.0, fy=.35),
    todo("Ici : tes vidéos TransakAuto, Suzuki Vitara, présentation de l'agence, avis Google, appel long.",
         "Prospecter, estimer, négocier… et surtout : la relation client.", 3.2),
    # 6. Voyage / Ali Travel
    opener("Loisirs : voyages.", "J'AI TOUJOURS TOUT", "organisé seule"),
    montage(["selina-0.jpg", "kanha-1.jpg", "scape-1.jpg", "lexus-2.jpg", "cretya-2.jpg", "majorelle-0.jpg", "bleumathis-0.jpg", "okuta-0.jpg"],
            .42, caption="Et autour de moi, on me disait : « waouh ».".replace(" :", "\u00a0:")),
    clip("e04.mp4", 2, 3.0, caption="Alors j'en ai fait un métier.", label="ALI TRAVEL"),
    card("ALI", "Travel", body="Vous partez. Je gère tout.", items=["Destinations & itinéraires sur mesure", "Hébergements, transports, activités", "Carnets de voyage personnalisés"], dur=4.2),
    # 7. Créativité / contenu
    opener("Compétences : réseaux sociaux.", "JE NE GÈRE PAS DES COMPTES, JE CRÉE DES", "univers", dur=3.2),
    clip("e01.mp4", 1, 3.0, caption="Idée, tournage, montage : je crée de A à Z.", label="CRÉATION DE CONTENU · UGC"),
    photo("diplome-cm.jpg", "Certifiée en community management.", 2.8, z0=1.0, z1=1.05, contain=True),
    card("5 000", "abonnés", body="sur TikTok · +175k j'aime\n114k vues sur 12 posts Instagram", dur=3.0),
    # 7b. Agence de com en pause
    clip(S + "/brochure.mp4", 0, 5.5, caption="J'ai même voulu lancer ma propre agence de com.", label="JUSTALI · MA PLAQUETTE"),
    card("UN PROJET EN", "attente", body="Le nom, l'offre, la plaquette : tout était prêt. Il manquait le budget.\n\nAlors je le garde dans un coin de ma tête. Il verra le jour.", dur=4.4),
    # 8. Transmettre / enfants
    opener("Expérience : babysitting.", "LA CONFIANCE,", "au quotidien"),
    clip(S + "/bb.mp4", 0, 3.07, caption="Aller chercher une petite fille à l'école chaque jour. On ne confie pas ça à n'importe qui.", label="BABYSITTING"),
    card("J'ADORE APPRENDRE", "des autres", body="…et apprendre aux autres.", dur=2.8),
    # 8b. Olives & traiteur
    opener("Job : vente sur les marchés.", "J'AI VENDU DES", "olives"),
    clip(S + "/marche.mp4", 0, 5.6, caption="Mon stand, mes clients… et mes olives.", label="SUR LES MARCHÉS"),
    card("MA PREMIÈRE ÉCOLE DE LA", "vente", items=["Interpeller les passants", "Faire goûter, conseiller", "Rendre la monnaie vite", "Et sourire dès 7 h du matin"], dur=3.8),
    card("SERVICE TRAITEUR,", "en événementiel", body="Mariages, soirées, réceptions : le rythme, la rigueur, l'esprit d'équipe.\n\nÊtre discrète… et que tout soit parfait.", dur=4.0),
    # 9. Racines
    flash([("BIOCOOP",), ("LE CAMPING", "de mes parents"), ("UN STAGE", "vétérinaire"), ("TOUT ÇA", "m'a construite")], .95),
    # 10. Fin
    flash([("CURIEUSE",), ("CRÉATIVE",), ("AUTONOME",), ("ENTREPRENANTE",)], .6, bg=CREAM),
    card("", None, body="Je ne cherche pas juste un poste.\nJe cherche un endroit où grandir…\net où faire grandir les autres.", dur=4.0),
    end_card(),
]

XF = 7  # images de fondu entre deux segments
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                       "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k",
                       "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
def put(im): ff.stdin.write(im.convert("RGB").tobytes())
tail = []; total = 0
for gi, g in enumerate(SEG):
    frames = iter(g); head = []
    for _ in range(XF if tail else 0):
        try: head.append(next(frames))
        except StopIteration: break
    for k, (a, b) in enumerate(zip(tail, head)):
        put(Image.blend(a, b, (k + 1) / (len(head) + 1))); total += 1
    buf = []
    for im in frames:
        buf.append(im)
        if len(buf) > XF: put(buf.pop(0)); total += 1
    tail = buf
    print(f"segment {gi} ok, {total / FPS:.1f}s", flush=True)
for im in tail: put(im); total += 1
ff.stdin.close(); ff.wait()
print("durée", total / FPS)
