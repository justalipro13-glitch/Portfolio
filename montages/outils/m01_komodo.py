from engine import render
C = lambda k, ss, d, **kw: dict(key=k, ss=ss, d=d, **kw)
clips = [
    C("kanha-0", 10.8, 1.3, zoom=0.05, trans="cut"),
    C("kanha-1", 1.5, 2.6, zoom=0.07, trans="fade", tdur=0.4),
    C("kanha-0", 0.0, 2.2, zoom=0.06, trans="smoothup", tdur=0.4),
    C("kanha-0", 4.0, 2.2, zoom=-0.06, trans="fade", tdur=0.35),
    C("w21", 1.6, 2.4, zoom=0.05, trans="smoothleft", tdur=0.4),
    C("kanha-2", 0.5, 2.8, zoom=0.08, trans="fade", tdur=0.4),
    C("w20", 1.0, 2.8, zoom=0.04, trans="zoomin", tdur=0.4),
    C("w30", 1.0, 2.3, zoom=0.05, speed=1.0, trans="fade", tdur=0.35),
    C("w26", 3.0, 1.6, zoom=0.04, trans="smoothdown", tdur=0.35),
    C("w29", 0.0, 5.5, zoom=0.0, speed=1.2, trans="fadewhite", tdur=0.5),
]
styles = {
    "Pov": dict(font="Inter", size=45, bold=1, spacing=12, shadow=3, back="&H80000000"),
    "Big": dict(font="Cormorant Garamond Italic", size=153, shadow=4, back="&H70000000"),
    "Cap": dict(font="Cormorant Garamond Italic", size=121, shadow=3, back="&H70000000"),
    "Lab": dict(font="Inter", size=37, bold=1, spacing=8, shadow=2, back="&H80000000"),
}
F = r"{\fad(250,250)\blur0.6"
def E(s, T):
    return [
        (0.0, s[2] + 0.2, "Pov", F + r"\pos(540,690)}POV"),
        (0.25, s[2] + 0.2, "Big", F + r"\pos(540,820)\fscx92\fscy92\t(0,700,\fscx100\fscy100)}tu te réveilles ici"),
        (s[2] + 0.4, s[4] + 0.1, "Cap", F + r"\pos(540,780)}ton hôtel flotte\Nentre les îles"),
        (s[4] + 0.3, s[5] + 0.1, "Cap", F + r"\pos(540,780)}petit-déj sur le pont"),
        (s[5] + 0.3, s[6] + 0.1, "Cap", F + r"\pos(540,780)}lever de soleil\Nsur Padar"),
        (s[6] + 0.3, s[9] + 0.1, "Cap", F + r"\pos(540,780)}nager avec\Nles tortues"),
        (s[9] + 0.4, T, "Cap", F + r"\pos(540,760)}et finir la journée\Nsur une plage rose"),
        (s[9] + 1.6, T, "Lab", F + r"\pos(540,570)}CROISIÈRE KOMODO · INDONÉSIE"),
    ]
grade = "eq=contrast=1.06:saturation=1.15:gamma=0.98,colorbalance=rs=0.03:bs=-0.03:rh=0.04:bh=-0.02"
render("01-komodo-pov-tu-te-reveilles-ici", clips, styles, E, grade=grade)
