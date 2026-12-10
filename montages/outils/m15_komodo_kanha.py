from engine import render
P = "/tmp/claude-0/s/949759799109/scratchpad/kom/pre/"
C = lambda k, ss, d, **kw: dict(key=P + k + ".mp4", ss=ss, d=d, **kw)
clips = [
    C("GX011425", 2.0, 2.4, zoom=0.05, trans="cut"),                       # 0 hook manta
    C("IMG_8114", 0.3, 2.4, speed=1.5, zoom=0.03, trans="fadewhite", tdur=0.4),  # 1 cabine
    C("IMG_8115", 0.5, 2.2, speed=1.6, zoom=0.04, trans="smoothleft", tdur=0.35),  # 2 pont
    C("IMG_8130", 0.5, 2.2, speed=1.6, zoom=0.05, trans="fade", tdur=0.35),  # 3 mât
    C("IMG_8320", 6.0, 2.6, speed=1.5, zoom=0.06, trans="fade", tdur=0.4),   # 4 Kalong
    C("IMG_8187", 0.0, 2.4, speed=1.8, zoom=0.05, trans="fadewhite", tdur=0.45),  # 5 Padar lever
    C("IMG_8173", 1.0, 2.4, speed=1.3, zoom=-0.06, trans="fade", tdur=0.35),  # 6 Padar baies
    C("DJI_0508", 1.0, 2.6, speed=0.8, zoom=0.04, trans="zoomin", tdur=0.35),  # 7 drone
    C("DJI_0499", 0.0, 3.0, speed=0.6, zoom=0.05, trans="fade", tdur=0.35),  # 8 Pink Beach
    C("IMG_8281", 5.0, 2.6, speed=1.3, zoom=0.06, trans="smoothup", tdur=0.35),  # 9 dragon
    C("GX011426", 0.5, 2.6, zoom=0.05, trans="fade", tdur=0.4),              # 10 manta point
    C("GX011435", 5.0, 2.6, speed=1.1, zoom=0.04, trans="fade", tdur=0.35),  # 11 tortue + manta
    C("JUMP", 3.0, 2.75, speed=1.2, zoom=0.03, trans="fadewhite", tdur=0.4),  # 12 plongeon
    C("GX011434", 5.0, 2.6, zoom=0.05, trans="cut"),                        # 13 Sebayur
    C("IMG_8311", 4.0, 4.2, speed=1.2, zoom=0.05, trans="fade", tdur=0.5),   # 14 fin
]
styles = {
    "Hook": dict(font="Italiana", size=74, spacing=6, shadow=0, outline=1.2, outline_color="&HB0000000"),
    "Day": dict(font="Montserrat Medium", size=31, spacing=14, shadow=0, outline=1, outline_color="&HB0000000"),
    "Place": dict(font="Italiana", size=82, spacing=8, shadow=0, outline=1.2, outline_color="&HB0000000"),
    "Sub": dict(font="Cormorant Garamond Italic", size=56, shadow=0, outline=1.2, outline_color="&HB0000000"),
    "Line": dict(font="Inter", size=10, color="&H0096C8E6", shadow=0, outline=0.01, outline_color="&HFF000000"),
}
F = r"{\fad(400,300)\blur3"
GLOW = r"{\fad(400,300)\blur0.4"
RISE = lambda y: r"\move(540,%d,540,%d,0,600)" % (y + 18, y)
LINE = r"{\fad(400,300)\an5\pos(540,%d)\p1}m 0 0 l 90 0 l 90 2 l 0 2{\p0}"
def E(s, T):
    e = lambda i: s[i + 1] + 0.1 if i + 1 < len(s) else T
    ev = []
    def txt(a, b, st, y, t):
        # halo flou sombre dessous pour la lisibilité, texte net au-dessus
        ev.append((a, b, st, F + r"\1c&H000000&\1a&H90&\3a&HFF&" + RISE(y) + "}" + t, 0))
        ev.append((a, b, st, GLOW + RISE(y) + "}" + t, 1))
    txt(0.15, s[1] + 0.2, "Hook", 800, "J'AI NAGÉ AVEC\\NDES RAIES MANTA")
    txt(0.7, s[1] + 0.2, "Sub", 960, "et pas que…")
    def place(i, j, t, sub=None, day=None, y=740):
        if day: txt(s[i] + 0.2, e(j), "Day", y - 100, day)
        txt(s[i] + 0.3, e(j), "Place", y, t)
        ev.append((s[i] + 0.45, e(j), "Line", LINE % (y + 72), 1))
        if sub: txt(s[i] + 0.6, e(j), "Sub", y + 130, sub)
    place(1, 1, "À BORD", "ma cabine sur le Kanha", "JOUR 1"); place(2, 3, "EN MER", "trois jours entre les îles", "JOUR 1")
    place(4, 4, "KALONG ISLAND", "coucher de soleil & chauves-souris", "JOUR 1")
    place(5, 7, "PADAR ISLAND", "lever de soleil au sommet", "JOUR 2")
    place(8, 8, "PINK BEACH", "le sable est vraiment rose", "JOUR 2", y=420)
    place(9, 9, "KOMODO ISLAND", "face au dragon", "JOUR 2")
    place(10, 11, "MANTA POINT", "nager avec les raies manta", "JOUR 2")
    place(12, 12, "ON SAUTE ?", None, "JOUR 3")
    place(13, 13, "SEBAYUR ISLAND", "une tortue pour finir", "JOUR 3")
    txt(s[14] + 0.4, T, "Sub", 740, r"{\fs84}tu partirais ?")
    ev.append((s[14] + 1.0, T, "Line", LINE % 800, 1))
    txt(s[14] + 1.2, T, "Day", 850, "KANHA LIVEABOARD · KOMODO")
    return ev
grade = "eq=contrast=1.05:saturation=1.14:gamma=0.98,colorbalance=rs=0.02:bs=-0.02:rh=0.04:bh=-0.03"
render("15-komodo-3-jours-en-croisiere-kanha", clips, styles, E, grade=grade)
