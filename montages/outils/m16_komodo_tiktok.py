"""Komodo, style TikTok : accroche, teaser en coupes rapides, puis étiquettes blanches par lieu."""
from engine import render
from PIL import ImageFont
P = "/tmp/claude-0/s/949759799109/scratchpad/kom/pre/"
def C(k, ss, d, label=None, **kw):
    kw.setdefault("trans", "cut"); kw.setdefault("zoom", 0.04)
    return dict(key=P + k + ".mp4", ss=ss, d=d, label=label, **kw)
K = "Komodo Islands"
J1, J2, J3 = "Jour 1", "Jour 2", "Jour 3"
import glob, os
_P2 = {os.path.basename(f)[9:-4]: f for f in glob.glob("/tmp/claude-0/s/949759799109/scratchpad/kom/pre2/*.mp4")}
_P2["IMG_8115"] = "/tmp/claude-0/s/949759799109/scratchpad/kom/pre2/88aa5886_IMG_8115.mp4"
def N(k, ss, d, label=None, **kw):
    c = C(k, ss, d, label, **kw); c["key"] = _P2[k]; return c
clips = [
    # accroche : un seul plan large, ~3 s
    C("IMG_8225", 12.0, 3.3, None, speed=1.3, zoom=0.05),
    # aperçu : coupes de plus en plus rapides
    N("GX011435", 2.5, 0.95, K), N("DJI_0500", 0.3, 0.65, K, speed=0.7), N("DJI_0512", 1.0, 0.3, K),
    N("GX011425", 2.0, 0.3, K), N("DJI_0407", 0.5, 0.28, K), N("GX011432", 1.0, 0.3, K),
    N("IMG_8706", 1.0, 0.25, K), C("JUMP", 5.4, 0.33, K), N("IMG_8281", 3.0, 0.22, K),
    N("GX011468", 1.0, 0.25, K), N("IMG_8128", 2.0, 0.4, K),
    # jour 1 : embarquement, snorkeling, coucher de soleil
    N("IMG_8114", 0.3, 1.2, J1, speed=1.8, trans="zoomin", tdur=0.25), N("IMG_8115", 1.0, 1.1, J1, speed=1.5),
    N("GX011442", 0.5, 1.1, J1), N("GX011438", 0.5, 1.1, J1, speed=1.2), N("GX011468", 1.5, 1.0, J1),
    N("IMG_8130", 5.0, 1.1, J1, speed=1.5), N("IMG_8706", 1.5, 1.2, J1),
    # jour 2 : Padar, Pink Beach, Komodo, Manta Point, banc de sable
    N("IMG_8166", 0.5, 1.1, J2, speed=1.5), N("DJI_0508", 1.0, 1.1, J2, speed=0.8), N("DJI_0512", 2.5, 1.2, J2, speed=0.8),
    N("DJI_0500", 1.0, 1.3, J2, speed=0.7), N("IMG_8281", 1.0, 1.1, J2, speed=1.2), N("GX011425", 0.3, 1.1, J2),
    N("GX011432", 1.5, 1.1, J2), N("GX011435", 0.5, 1.1, J2, speed=1.1), N("DJI_0407", 0.2, 1.2, J2, speed=0.8),
    # jour 3 : baignade, plongeon, tortue, plage, coucher de soleil
    N("IMG_8684", 0.0, 1.1, J3, speed=0.8, trans="zoomin", tdur=0.25), C("JUMP", 4.6, 1.7, J3, speed=1.1),
    N("GX011434", 0.5, 1.2, J3), N("IMG_8643", 0.5, 1.2, J3, speed=1.2), N("IMG_8688", 1.0, 2.4, J3, speed=1.2, zoom=0.05),
]
FONTS = "/tmp/claude-0/s/949759799109/scratchpad/fonts/static/"
SFONT = FONTS + "PlayfairDisplaySemiBoldItalic.ttf"
EM = 1000 / (1082 + 251)
def sticker(a, b, text, y, size=58, ev=None):
    lines = text.split("\\N")
    w = max(ImageFont.truetype(SFONT, int(size * EM * 4)).getlength(t) for t in lines) / 4
    pw, ph, r = w + 2 * 34, size * 1.05 * len(lines) + 24, 22
    path = (f"m {r} 0 l {pw-r} 0 b {pw} 0 {pw} 0 {pw} {r} l {pw} {ph-r} b {pw} {ph} {pw} {ph} {pw-r} {ph} "
            f"l {r} {ph} b 0 {ph} 0 {ph} 0 {ph-r} l 0 {r} b 0 0 0 0 {r} 0")
    ev.append((a, b, "Box", r"{\an5\pos(540,%d)\p1}%s{\p0}" % (y, path), 0))
    ev.append((a, b, "Stk", r"{\an5\pos(540,%d)\fs%d}%s" % (y + 2, size, text), 1))
styles = {
    "Hook": dict(font="Playfair Display Italic", size=70, shadow=3, back="&H80000000", outline=0.01, outline_color="&HFF000000"),
    "Box": dict(font="Inter", size=10, color="&H10F3F8FB", shadow=4, back="&HC0000000", outline=0.01, outline_color="&HFF000000"),
    "Stk": dict(font="Playfair Display SemiBold Italic", size=58, color="&H001C212A", shadow=0, outline=0.01, outline_color="&HFF000000"),
}
def E(s, T):
    ev = []
    ev.append((0.15, s[1], "Hook", r"{\q2\fad(300,0)\pos(540,980)}Voici à quoi ressemblent\N3 jours de croisière\Ndans les îles les plus\Nmagiques d'Indonésie ✦"))
    i, n = 0, len(clips)
    while i < n:
        lab = clips[i]["label"]
        if not lab: i += 1; continue
        j = i
        while j + 1 < n and clips[j + 1]["label"] == lab: j += 1
        big = lab == K
        sticker(s[i], s[j + 1] if j + 1 < n else T, "Komodo\\NIslands" if big else lab, 520 if big else 480, size=64 if big else 50, ev=ev)
        i = j + 1
    return ev
grade = "eq=contrast=1.08:saturation=1.28:gamma=0.97,colorbalance=rs=0.01:bs=0.01:rh=0.03:bh=-0.02,vibrance=intensity=0.15"
render("16-komodo-style-tiktok", clips, styles, E, grade=grade)
