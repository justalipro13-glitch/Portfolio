from engine import render
P = "/tmp/claude-0/s/949759799109/scratchpad/kom/pre/"
def C(k, ss, d, label=None, **kw):
    return dict(key=P + k + ".mp4", ss=ss, d=d, label=label, **kw)
clips = [
    C("GX011425", 0.3, 2.8, None, zoom=0.04, trans="cut"),
    C("GX011425", 3.1, 2.8, None, zoom=0.05, trans="fade", tdur=0.4),
    C("IMG_8225", 11.5, 3.4, None, speed=1.3, zoom=0.05, trans="fade", tdur=0.4),
    C("IMG_8114", 0.3, 2.4, "LE KANHA", speed=1.5, zoom=0.03, trans="fadewhite", tdur=0.4),
    C("IMG_8115", 0.5, 2.2, "LE KANHA", speed=1.6, zoom=0.04, trans="smoothleft", tdur=0.35),
    C("IMG_8130", 0.5, 2.2, "EN MER", speed=1.6, zoom=0.05, trans="fade", tdur=0.35),
    C("IMG_8320", 4.0, 2.6, "KALONG ISLAND", speed=1.5, zoom=0.06, trans="fade", tdur=0.4),
    C("IMG_8714", 0.5, 2.4, "KALONG ISLAND", speed=1.2, zoom=-0.05, trans="fade", tdur=0.4),
    C("IMG_8187", 0.0, 2.4, "PADAR ISLAND", speed=1.8, zoom=0.05, trans="fadewhite", tdur=0.45),
    C("IMG_8225", 4.0, 2.4, "PADAR ISLAND", speed=1.5, zoom=0.05, trans="fade", tdur=0.35),
    C("IMG_8173", 1.0, 2.8, "PADAR ISLAND", speed=1.3, zoom=-0.06, trans="smoothleft", tdur=0.35),
    C("DJI_0508", 1.0, 2.6, "PADAR ISLAND", speed=0.8, zoom=0.04, trans="fade", tdur=0.35),
    C("DJI_0499", 0.0, 3.2, "PINK BEACH", speed=0.6, zoom=0.05, trans="fade", tdur=0.35),
    C("IMG_8281", 5.0, 2.6, "KOMODO ISLAND", speed=1.3, zoom=0.06, trans="smoothup", tdur=0.35),
    C("GX011426", 0.4, 2.8, "MANTA POINT", zoom=0.05, trans="fade", tdur=0.4),
    C("GX011426", 7.0, 2.4, "MANTA POINT", zoom=0.04, trans="fade", tdur=0.35),
    C("GX011435", 4.0, 3.2, "MANTA POINT", speed=1.1, zoom=0.04, trans="fade", tdur=0.35),
    C("GX011427", 5.5, 2.8, "RAIE LÉOPARD", zoom=0.04, trans="fade", tdur=0.35),
    C("IMG_8684", 0.0, 2.4, "EN PLEINE MER", speed=0.8, zoom=0.04, trans="fadewhite", tdur=0.4),
    C("JUMP", 3.0, 2.75, "EN PLEINE MER", speed=1.2, zoom=0.03, trans="fade", tdur=0.35),
    C("GX011434", 5.0, 2.8, "SEBAYUR ISLAND", zoom=0.05, trans="cut"),
    C("IMG_8311", 3.0, 7.0, None, speed=1.2, zoom=0.05, trans="fade", tdur=0.5),
]
styles = {
    "Quote": dict(font="Cormorant Garamond Italic", size=92, shadow=0, outline=1.2, outline_color="&HB0000000"),
    "Place": dict(font="Italiana", size=66, spacing=9, shadow=0, outline=1.2, outline_color="&HB0000000"),
    "Small": dict(font="Montserrat Medium", size=31, spacing=14, shadow=0, outline=1, outline_color="&HB0000000"),
    "Line": dict(font="Inter", size=10, color="&H0096C8E6", shadow=0, outline=0.01, outline_color="&HFF000000"),
}
F = r"{\fad(400,300)\blur6"
G = r"{\fad(400,300)\blur0.4"
RISE = lambda y: r"\move(540,%d,540,%d,0,600)" % (y + 18, y)
LINE = r"{\fad(400,300)\an5\pos(540,%d)\p1}m 0 0 l 90 0 l 90 2 l 0 2{\p0}"
def E(s, T):
    ev = []
    def txt(a, b, st, y, t):
        ev.append((a, b, st, F + r"\1c&H000000&\1a&H70&\bord6\3c&H000000&\3a&HB0&" + RISE(y) + "}" + t, 0))
        ev.append((a, b, st, G + RISE(y) + "}" + t, 1))
    # la phrase d'accroche, entre guillemets
    txt(0.2, s[1] + 0.25, "Quote", 860, r"« Si tu vas en Indonésie,\Nne fais pas comme\Ntout le monde à Bali…")
    txt(s[1] + 0.3, s[2] + 0.25, "Quote", 860, r"…ne loupe surtout pas\Nla croisière à Komodo,")
    txt(s[2] + 0.3, s[3] + 0.2, "Quote", 860, r"l'une des plus belles\Ncroisières ! »")
    # nom du lieu en haut, un seul texte par lieu
    i = 0; n = len(clips)
    while i < n:
        lab = clips[i]["label"]
        if not lab: i += 1; continue
        j = i
        while j + 1 < n and clips[j + 1]["label"] == lab: j += 1
        end = s[j + 1] + 0.1 if j + 1 < n else T
        txt(s[i] + 0.25, end, "Place", 300, lab)
        ev.append((s[i] + 0.4, end, "Line", LINE % 360, 1))
        i = j + 1
    txt(s[-1] + 0.4, T, "Quote", 820, r"{\fs92}tu partirais ?")
    ev.append((s[-1] + 1.0, T, "Line", LINE % 900, 1))
    txt(s[-1] + 1.2, T, "Small", 950, "KANHA LIVEABOARD · KOMODO")
    return ev
grade = "eq=contrast=1.05:saturation=1.14:gamma=0.98,colorbalance=rs=0.02:bs=-0.02:rh=0.04:bh=-0.03"
render("15-komodo-3-jours-en-croisiere-kanha", clips, styles, E, grade=grade)
