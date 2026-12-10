"""Komodo, style TikTok : accroche, teaser en coupes rapides, puis étiquettes blanches par lieu."""
from engine import render
from PIL import ImageFont
P = "/tmp/claude-0/s/949759799109/scratchpad/kom/pre/"
def C(k, ss, d, label=None, **kw):
    kw.setdefault("trans", "cut"); kw.setdefault("zoom", 0.04)
    return dict(key=P + k + ".mp4", ss=ss, d=d, label=label, **kw)
K = "Komodo Islands"
J1, J2, J3 = "Jour 1", "Jour 2", "Jour 3"
clips = [
    C("IMG_8225", 12.0, 3.6, None, speed=1.3, zoom=0.05),
    C("GX011425", 2.2, 0.8, K), C("DJI_0499", 0.3, 0.9, K, speed=0.6), C("GX011435", 6.0, 0.8, K),
    C("IMG_8281", 6.0, 0.8, K, speed=1.2), C("JUMP", 5.0, 0.9, K), C("GX011427", 6.5, 0.8, K),
    C("IMG_8320", 5.0, 0.8, K, speed=1.5), C("IMG_8173", 1.0, 0.8, K, speed=1.3),
    C("IMG_8114", 0.3, 1.4, J1, speed=1.6), C("IMG_8115", 1.0, 1.1, J1, speed=1.5), C("IMG_8130", 1.0, 1.1, J1, speed=1.5),
    C("IMG_8320", 2.0, 1.4, J1, speed=1.5), C("IMG_8714", 1.0, 1.2, J1, speed=1.3),
    C("IMG_8187", 0.0, 1.2, J2, speed=2.0), C("IMG_8225", 5.0, 1.2, J2, speed=1.5),
    C("IMG_8172", 2.0, 1.2, J2, speed=1.4), C("DJI_0508", 1.0, 1.5, J2, speed=0.8),
    C("DJI_0499", 1.0, 1.7, J2, speed=0.6),
    C("IMG_8281", 3.0, 1.7, J2, speed=1.2),
    C("GX011426", 0.5, 1.4, J2), C("GX011426", 7.0, 1.2, J2), C("GX011435", 4.0, 1.6, J2),
    C("GX011425", 5.0, 1.2, J2), C("GX011427", 8.0, 1.2, J2),
    C("IMG_8684", 0.0, 1.3, J3, speed=0.8), C("JUMP", 4.0, 2.4, J3, speed=1.1),
    C("GX011434", 5.0, 1.6, J3), C("GX011434", 9.5, 1.3, J3),
    C("IMG_8311", 4.0, 3.8, J3, speed=1.2, zoom=0.05),
]
FONTS = "/tmp/claude-0/s/949759799109/scratchpad/fonts/static/"
SFONT = FONTS + "PlayfairDisplaySemiBoldItalic.ttf"
EM = 1000 / (1082 + 251)
def sticker(a, b, text, y, size=58, ev=None):
    w = ImageFont.truetype(SFONT, int(size * EM * 4)).getlength(text) / 4
    pw, ph, r = w + 2 * 34, size * 1.05 + 24, 22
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
    ev.append((0.15, s[1], "Hook", r"{\q2\fad(300,0)\pos(540,1100)}Voici à quoi ressemblent\N3 jours de croisière\Ndans les îles les plus\Nmagiques d'Indonésie ✦"))
    i, n = 0, len(clips)
    while i < n:
        lab = clips[i]["label"]
        if not lab: i += 1; continue
        j = i
        while j + 1 < n and clips[j + 1]["label"] == lab: j += 1
        sticker(s[i], s[j + 1] if j + 1 < n else T, lab, 560, ev=ev)
        i = j + 1
    return ev
grade = "eq=contrast=1.08:saturation=1.28:gamma=0.97,colorbalance=rs=0.01:bs=0.01:rh=0.03:bh=-0.02,vibrance=intensity=0.15"
render("16-komodo-style-tiktok", clips, styles, E, grade=grade)
