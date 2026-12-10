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
    "Hook": dict(font="Playfair Display Italic", size=118, shadow=4, back="&H70000000"),
    "Day": dict(font="Inter", size=40, bold=1, spacing=14, shadow=2, back="&H80000000"),
    "Place": dict(font="Playfair Display Italic", size=104, shadow=4, back="&H70000000"),
    "Small": dict(font="Inter", size=46, bold=1, spacing=4, shadow=2, back="&H80000000"),
    "End": dict(font="Playfair Display Regular", size=92, shadow=4, back="&H70000000"),
}
F = r"{\fad(220,220)\blur0.5"
POP = r"\fscx90\fscy90\t(0,500,\fscx100\fscy100)"
def E(s, T):
    e = lambda i: s[i + 1] + 0.1 if i + 1 < len(s) else T
    ev = [
        (0.1, s[1] + 0.2, "Hook", F + POP + r"\pos(540,760)}j'ai nagé avec\Ndes raies manta"),
        (0.6, s[1] + 0.2, "Small", F + r"\pos(540,960)}(et pas que…)"),
    ]
    def day(i, j, label):
        ev.append((s[i] + 0.2, e(j), "Day", F + r"\pos(540,600)}" + label))
    def place(i, j, txt, sub=None):
        ev.append((s[i] + 0.3, e(j), "Place", F + POP + r"\pos(540,730)}" + txt))
        if sub: ev.append((s[i] + 0.6, e(j), "Small", F + r"\pos(540,870)}" + sub))
    day(1, 3, "JOUR 1"); place(1, 1, "à bord", "ma cabine sur le Kanha"); place(2, 3, "3 jours en mer", "entre les îles")
    day(4, 4, "JOUR 1"); place(4, 4, "Kalong Island", "coucher de soleil & chauves-souris")
    day(5, 11, "JOUR 2"); place(5, 7, "Padar Island", "lever de soleil au sommet")
    place(8, 8, "Pink Beach", "le sable est vraiment rose")
    place(9, 9, "Komodo Island", "face au dragon")
    place(10, 11, "Manta Point", "snorkeling avec les mantas")
    day(12, 13, "JOUR 3"); place(12, 12, "on saute ?")
    place(13, 13, "Sebayur Island", "une tortue pour finir")
    ev += [
        (s[14] + 0.4, T, "End", F + POP + r"\pos(540,720)}tu partirais ?"),
        (s[14] + 1.2, T, "Small", F + r"\pos(540,860)\fsp10}KANHA LIVEABOARD · KOMODO"),
    ]
    return ev
grade = "eq=contrast=1.05:saturation=1.14:gamma=0.98,colorbalance=rs=0.02:bs=-0.02:rh=0.04:bh=-0.03"
render("15-komodo-3-jours-en-croisiere-kanha", clips, styles, E, grade=grade)
