import sys
from engine import render
C = lambda k, ss, d, **kw: dict(key=k, ss=ss, d=d, **kw)
F = r"{\fad(220,220)\blur0.5"
POP = r"\fscx70\fscy70\t(0,180,\fscx108\fscy108)\t(180,300,\fscx100\fscy100)"
only = sys.argv[1:]
def go(n): return not only or n in only

# ---------- 02 · The Scape Valley Villas : checklist manuscrite ----------
if go("02"):
    clips = [C("scape-0", 0.0, 2.8, zoom=0.06, trans="cut"),
             C("scape-0", 3.0, 3.6, zoom=0.04, trans="fade", tdur=0.35),
             C("w14", 0.3, 3.2, zoom=0.05, trans="fade", tdur=0.35),
             C("scape-1", 1.0, 4.2, zoom=0.07, trans="fade", tdur=0.4),
             C("scape-1", 6.0, 3.6, zoom=-0.05, trans="fadewhite", tdur=0.4)]
    st = {"T": dict(font="Caveat Bold", size=127, shadow=3, back="&H66000000"),
          "L": dict(font="Caveat SemiBold", size=95, shadow=3, back="&H66000000", align=4),
          "K": dict(font="DejaVu Sans", size=76, color="&H0090E6B4", shadow=2, back="&H66000000", align=4),
          "S": dict(font="Inter", size=41, bold=1, spacing=6, shadow=2, back="&H80000000")}
    items = ["lit à baldaquin", "filet suspendu au-dessus\\Nde la jungle", "voilages dans le vent", "lever de soleil\\Nsur les rizières"]
    def E(s, T):
        ev = [(0, T, "T", F + r"\pos(540,430)}checklist villa de rêve")]
        y = 580
        for i, it in enumerate(items):
            a = s[i] + 0.4 if i else 0.5
            ev.append((a, T, "L", F + rf"\pos(190,{y})}}{it}"))
            ev.append((a + 0.45, T, "K", r"{\fad(120,0)\pos(110," + str(y) + ")" + POP + "}✓"))
            y += 190 if "\\N" in it else 118
        ev.append((s[4] + 0.8, T, "T", F + r"\pos(540,1180)" + POP + r"\c&H90E6B4&}validée."))
        ev.append((s[4] + 1.4, T, "S", F + r"\pos(540,1290)}THE SCAPE VALLEY VILLAS · BALI"))
        return ev
    render("02-scape-valley-villas-checklist", clips, st, E, grade="eq=contrast=1.05:saturation=1.12,colorbalance=rm=0.04:bm=-0.04:rh=0.03")

# ---------- 03 · J'ouvre les rideaux dans chaque hôtel ----------
if go("03"):
    clips = [C("w10", 2.0, 4.6, speed=1.5, zoom=0.03, trans="cut"),
             C("w04", 3.0, 4.4, speed=1.6, zoom=0.03, trans="cut"),
             C("lxv", 0.0, 4.2, speed=1.8, zoom=0.03, trans="cut"),
             C("w12", 0.0, 3.4, speed=1.4, zoom=0.04, trans="cut"),
             C("w33", 0.0, 4.4, speed=1.5, zoom=0.04, trans="cut")]
    st = {"H": dict(font="Inter", size=76, bold=1, shadow=3, back="&H70000000"),
          "N": dict(font="Inter", size=60, bold=1, spacing=4, shadow=2, back="&H80000000")}
    def E(s, T):
        ev = [(0, T, "H", r"{\blur0.5\pos(540,400)}j'ouvre les rideaux\Ndans chaque hôtel où je dors")]
        for i in range(5):
            b = s[i + 1] if i < 4 else T
            ev.append((s[i] + 0.1, b, "N", r"{\fad(120,120)\pos(540,560)}hôtel n°" + str(i + 1)))
        ev.append((T - 1.6, T, "N", F + r"\pos(540,1240)}lequel tu choisis ? 1, 2, 3, 4 ou 5"))
        return ev
    render("03-j-ouvre-les-rideaux-dans-chaque-hotel", clips, st, E, grade="eq=contrast=1.04:saturation=1.1:brightness=0.01")

# ---------- 04 · Ma journée spa idéale (horaires) ----------
if go("04"):
    clips = [C("w05", 0.5, 3.0, zoom=0.05, trans="cut"),
             C("w02", 0.0, 2.6, zoom=0.05, trans="fade", tdur=0.4),
             C("w00", 0.0, 2.8, zoom=0.05, trans="fade", tdur=0.4),
             C("w01", 0.0, 2.6, zoom=0.06, trans="fade", tdur=0.4),
             C("bgv", 0.0, 3.4, zoom=0.03, trans="fade", tdur=0.3),
             C("w06", 0.0, 3.2, zoom=0.05, trans="fade", tdur=0.4),
             C("minimes-1", 1.0, 4.6, zoom=0.05, trans="fade", tdur=0.5)]
    st = {"T": dict(font="Cormorant Garamond Medium Italic", size=134, color="&H00232A36", outline=3, outline_color="&H60F3F8FB", shadow=0),
          "H": dict(font="Courier Prime", size=70, bold=1, color="&H00232A36", border=3, outline=16, outline_color="&H20E6EEF5", shadow=0),
          "D": dict(font="Cormorant Garamond Medium Italic", size=104, color="&H00232A36", border=3, outline=18, outline_color="&H20E6EEF5", shadow=0)}
    lines = [("10:00", "arrivée au palace"), ("10:30", "téléphone en mode avion"), ("11:00", "on ralentit"),
             ("12:00", "sauna"), ("12:15", "un peu de vapeur"), ("13:00", "piscine intérieure"), ("15:00", "soleil de Provence")]
    def E(s, T):
        ev = [(0, 2.6, "T", F + r"\pos(540,560)}ma journée spa\Nidéale")]
        for i, (h, d) in enumerate(lines):
            b = s[i + 1] + 0.1 if i < 6 else T
            a = s[i] + (2.0 if i == 0 else 0.25)
            ev.append((a, b, "H", F + r"\pos(540,860)}" + h))
            ev.append((a + 0.15, b, "D", F + r"\pos(540,990)}" + d))
        return ev
    render("04-ma-journee-spa-ideale", clips, st, E, grade="eq=contrast=0.97:saturation=0.95:gamma=1.03,colorbalance=rh=0.03:gh=0.01:bh=-0.03")

# ---------- 05 · 5 expériences à vivre au Maroc ----------
if go("05"):
    clips = [C("selina-0", 0.5, 2.6, zoom=0.06, trans="cut"),
             C("dromadaire-0", 1.0, 2.6, speed=1.3, zoom=0.05, trans="slideleft", tdur=0.25),
             C("wlm-0", 0.0, 2.6, speed=1.2, zoom=0.04, trans="slideleft", tdur=0.25),
             C("ouzoud-0", 0.0, 1.6, zoom=0.05, trans="slideleft", tdur=0.25),
             C("ouzoud-1", 0.5, 1.8, zoom=0.04, trans="cut"),
             C("atlas-1", 0.5, 3.0, speed=1.2, zoom=0.06, trans="slideleft", tdur=0.25),
             C("selina-0", 4.0, 2.4, zoom=-0.05, trans="fade", tdur=0.3)]
    st = {"T": dict(font="Bebas Neue", size=150, shadow=0, border=3, back="&H00000000", color="&H00FFFFFF"),
          "N": dict(font="Bebas Neue", size=330, color="&H0070B4E8", shadow=3, back="&H60000000"),
          "L": dict(font="Bebas Neue", size=117, shadow=3, back="&H70000000"),
          "P": dict(font="Inter", size=44, bold=1, spacing=5, shadow=2, back="&H80000000")}
    xs = [("1", "nuit face au désert", "Selina Agafay"), ("2", "balade en dromadaire", "Désert d'Agafay"),
          ("3", "buggy dans les dunes", "WLM Dream · Marrakech"), ("4", "cascades d'Ouzoud", "Ouzoud"), ("5", "un décor de film", "Atlas Studios · Ouarzazate")]
    idx = [0, 1, 2, 3, 5]
    def E(s, T):
        ev = [(0, s[1] + 0.1, "T", r"{\fad(0,150)\pos(540,520)\3c&H000000&" + POP + r"}5 EXPÉRIENCES\NÀ VIVRE AU MAROC")]
        for n, (num, lab, place) in enumerate(xs):
            a = s[idx[n]] + (0.9 if n == 0 else 0.1)
            b = s[idx[n] + (2 if n == 3 else 1)] + 0.1
            ev.append((a, b, "N", r"{\fad(80,120)\pos(540,860)" + POP + "}" + num))
            ev.append((a + 0.1, b, "L", r"{\fad(80,120)\pos(540,1080)}" + lab.upper()))
            ev.append((a + 0.25, b, "P", r"{\fad(80,120)\pos(540,1170)}" + place.upper()))
        ev.append((s[6] + 0.3, T, "L", F + r"\pos(540,760)}TU COMMENCES\NPAR LAQUELLE ?"))
        return ev
    render("05-5-experiences-a-vivre-au-maroc", clips, st, E, grade="eq=contrast=1.08:saturation=1.18,colorbalance=rs=0.05:bs=-0.05:rm=0.03")

# ---------- 06 · Je voyage pour manger ----------
if go("06"):
    clips = [C("dsv", 0.0, 2.4, zoom=0.07, trans="cut"),
             C("so", 1.0, 2.8, zoom=0.05, trans="cut"),
             C("fr", 0.0, 2.4, speed=1.2, zoom=0.04, trans="cut"),
             C("w09", 3.0, 2.6, speed=1.6, zoom=0.04, trans="cut"),
             C("rdv", 2.0, 3.0, speed=1.3, zoom=0.05, trans="cut"),
             C("so", 7.0, 2.4, zoom=-0.05, trans="cut")]
    st = {"T": dict(font="Archivo Black", size=117, color="&H00202020", border=3, outline=0, back="&H0070D8F5", shadow=0),
          "S": dict(font="Archivo Black", size=78, color="&H00FFFFFF", border=3, outline=0, back="&H00406CE0", shadow=0),
          "P": dict(font="Inter", size=44, bold=1, shadow=2, back="&H90000000")}
    stick = [("cocktails fumants", "Palais Dar Soukkar · Marrakech", -4), ("dîner-spectacle", "So Lounge · Marrakech", 3),
             ("street food XXL", "Food Republic · Singapour", -3), ("sushis sur tapis roulant", "Kuala Lumpur", 4),
             ("service à table", "", -2)]
    def E(s, T):
        ev = [(0, s[1] + 0.05, "T", r"{\pos(540,520)\frz-3" + POP + r"\3c&H70D8F5&}  je voyage  \N  pour manger  ")]
        for i, (a, p, r) in enumerate(stick):
            t0 = s[i] + (1.0 if i == 0 else 0.1)
            ev.append((t0, s[i + 1], "S", r"{\pos(540,860)\frz" + str(r) + POP + "}  " + a + "  "))
            if p: ev.append((t0 + 0.2, s[i + 1], "P", r"{\fad(80,0)\pos(540,980)}" + p))
        ev.append((s[5] + 0.2, T, "T", r"{\pos(540,820)\frz2" + POP + r"\3c&H70D8F5&}  tu goûtes  \N  quoi en premier ?  "))
        return ev
    render("06-je-voyage-pour-manger", clips, st, E, grade="eq=contrast=1.08:saturation=1.22:gamma=1.02")

# ---------- 07 · L'Albanie, la destination dont personne ne parle ----------
if go("07"):
    clips = [C("w17", 6.0, 3.6, zoom=0.07, trans="cut"),
             C("w15", 0.5, 3.4, zoom=0.05, trans="zoomin", tdur=0.3),
             C("w16", 0.0, 3.2, zoom=0.05, trans="zoomin", tdur=0.3),
             C("w08", 0.0, 3.0, zoom=0.05, trans="zoomin", tdur=0.3),
             C("w17", 0.0, 3.6, zoom=-0.05, trans="zoomin", tdur=0.3)]
    st = {"T": dict(font="Anton", size=144, shadow=0, border=3, back="&H00E0E0E0", color="&H00141414"),
          "W": dict(font="Anton", size=144, shadow=4, back="&H80000000"),
          "C": dict(font="Montserrat ExtraBold", size=73, shadow=3, back="&H80000000"),
          "P": dict(font="Montserrat Medium", size=46, spacing=3, shadow=2, back="&H80000000")}
    def E(s, T):
        return [
            (0, s[1] + 0.1, "W", r"{\pos(540,520)" + POP + r"}L'ALBANIE"),
            (0.35, s[1] + 0.1, "T", r"{\pos(540,680)" + POP + r"}  LA DESTINATION  "),
            (0.6, s[1] + 0.1, "W", r"{\pos(540,830)" + POP + r"}DONT PERSONNE\NNE PARLE"),
            (s[1] + 0.2, s[2] + 0.1, "C", F + r"\pos(540,760)}des criques turquoise"),
            (s[1] + 0.4, s[2] + 0.1, "P", F + r"\pos(540,850)}en bateau à Himarë"),
            (s[2] + 0.2, s[4] + 0.1, "C", F + r"\pos(540,760)}des montagnes à perte de vue"),
            (s[2] + 0.4, s[4] + 0.1, "P", F + r"\pos(540,850)}depuis le Kerculla Resort"),
            (s[4] + 0.2, T, "C", F + r"\pos(540,700)}une piscine\Nà débordement"),
            (s[4] + 0.6, T, "P", F + r"\pos(540,860)}et presque personne autour"),
            (s[4] + 1.6, T, "W", r"{\pos(540,1060)" + POP + r"}TU IRAIS ?"),
        ]
    render("07-albanie-la-destination-dont-personne-ne-parle", clips, st, E, grade="eq=contrast=1.07:saturation=1.15,colorbalance=bs=0.03:bm=0.02:rs=-0.01")

# ---------- 08 · Bleu Mathis, Gili Asahan ----------
if go("08"):
    clips = [C("w18", 0.0, 4.6, zoom=0.04, trans="cut"),
             C("w18", 5.0, 3.6, zoom=0.05, trans="fade", tdur=0.5),
             C("bleumathis-0", 0.0, 6.6, zoom=0.06, speed=1.0, trans="fade", tdur=0.6)]
    st = {"S": dict(font="Great Vibes", size=230, shadow=3, back="&H66000000"),
          "I": dict(font="Inter", size=46, spacing=10, bold=1, shadow=2, back="&H80000000")}
    def E(s, T):
        return [
            (0.2, s[1] + 0.3, "S", F + r"\pos(540,700)}une île"),
            (0.7, s[1] + 0.3, "I", F + r"\pos(540,830)}SANS VOITURES · SANS BRUIT"),
            (s[1] + 0.5, s[2] + 0.3, "S", F + r"\pos(540,720)}juste la mer"),
            (s[2] + 0.6, T, "S", F + r"\pos(540,620)}et toi."),
            (s[2] + 1.8, T, "I", F + r"\pos(540,760)}BLEU MATHIS · GILI ASAHAN"),
        ]
    render("08-bleu-mathis-une-ile-hors-du-temps", clips, st, E, grade="eq=contrast=1.04:saturation=1.1,colorbalance=bs=0.04:bm=0.03")

# ---------- 09 · Impérial Lexus : boucle de nuit ----------
if go("09"):
    clips = [C("lexus-0", 0.0, 5.6, speed=0.8, zoom=0.05, trans="cut"),
             C("lexus-0", 0.0, 0.9, speed=0.8, zoom=0.0, trans="fade", tdur=0.6)]
    st = {"M": dict(font="Syne ExtraBold", size=107, shadow=3, back="&H80000000"),
          "m": dict(font="Syne Medium", size=49, spacing=6, shadow=2, back="&H80000000")}
    def E(s, T):
        return [(0, T, "M", r"{\pos(540,560)}un bain\Nface à la ville"),
                (0, T, "m", r"{\pos(540,740)}IMPÉRIAL LEXUS · KUALA LUMPUR")]
    render("09-imperial-lexus-bain-face-a-la-ville", clips, st, E, grade="eq=contrast=1.1:saturation=1.08:gamma=0.97,colorbalance=bs=0.05:bm=0.02:rh=0.04")

# ---------- 10 · La France aussi, c'est le paradis ----------
if go("10"):
    clips = [C("w32", 0.0, 3.0, zoom=0.04, trans="cut"),
             C("w32", 3.5, 3.0, zoom=0.06, trans="fade", tdur=0.4),
             C("vr2", 0.0, 4.4, speed=1.3, zoom=0.04, trans="fade", tdur=0.4),
             C("w25", 0.0, 3.6, zoom=0.07, trans="fade", tdur=0.4)]
    st = {"T": dict(font="DM Serif Display", size=127, shadow=3, back="&H66000000"),
          "I": dict(font="DM Serif Display", size=127, italic=0, shadow=3, back="&H66000000", color="&H00B4E0F5"),
          "P": dict(font="Inter", size=44, bold=1, spacing=6, shadow=2, back="&H80000000")}
    def E(s, T):
        return [
            (0.1, s[1] + 0.1, "T", F + r"\pos(540,560)}pas besoin d'aller\Nau bout du monde"),
            (s[1] + 0.2, s[2] + 0.1, "P", F + r"\pos(540,700)}CASCADE DE SILLANS · VAR"),
            (s[1] + 0.2, s[2] + 0.1, "T", F + r"\pos(540,580)}une cascade turquoise"),
            (s[2] + 0.2, s[3] + 0.1, "T", F + r"\pos(540,580)}une villa de rêve"),
            (s[2] + 0.4, s[3] + 0.1, "P", F + r"\pos(540,700)}VILLA EPHRUSSI DE ROTHSCHILD"),
            (s[3] + 0.2, T, "T", F + r"\pos(540,560)}et des girafes"),
            (s[3] + 0.4, T, "P", F + r"\pos(540,680)}RÉSERVE AFRICAINE DE SIGEAN"),
            (s[3] + 1.6, T, "I", r"{\fad(300,0)\pos(540,1040)\fnDM Serif Display Italic}la France aussi,\Nc'est le paradis"),
        ]
    render("10-la-france-aussi-c-est-le-paradis", clips, st, E, grade="eq=contrast=1.05:saturation=1.1,colorbalance=rh=0.02:bh=-0.02")

# ---------- 11 · Toutes mes premières fois ----------
if go("11"):
    clips = [C("w23", 0.0, 3.2, speed=1.0, zoom=0.03, trans="cut"),
             C("w22", 0.0, 3.0, speed=1.3, zoom=0.04, trans="cut"),
             C("mk", 1.0, 2.8, zoom=0.06, trans="cut"),
             C("chv", 1.0, 3.0, speed=1.3, zoom=0.04, trans="cut"),
             C("hana-0", 0.0, 3.4, speed=1.0, zoom=0.05, trans="cut")]
    st = {"T": dict(font="Courier Prime", size=90, bold=1, shadow=0, border=3, back="&H00F5F5F5", color="&H00141414"),
          "L": dict(font="Courier Prime", size=73, bold=1, shadow=3, back="&H80000000"),
          "D": dict(font="Courier Prime", size=51, shadow=2, back="&H80000000", color="&H00B4E0F5")}
    fs = [("une luge dans le noir", "Sentosa, Singapour"), ("un temple sacré", "Tirta Empul, Bali"),
          ("des singes en liberté", "Monkey Forest, Ubud"), ("Stamford Bridge", "Chelsea FC, Londres"), ("du paddle entre les falaises", "avec HANA Outdoors")]
    def typed(text, a, step=0.045):
        # effet machine à écrire : chaque lettre apparaît l'une après l'autre
        out = ""; t = 0
        for ch in text:
            ms = int(t * 1000)
            out += r"{\alpha&HFF&\t(" + str(ms) + "," + str(ms + 1) + r",\alpha&H00&)}" + ch
            t += step
        return out
    def E(s, T):
        ev = [(0, T, "T", r"{\pos(540,380)}  mes premières fois  ")]
        for i, (a, b) in enumerate(fs):
            end = s[i + 1] if i < 4 else T
            ev.append((s[i] + 0.15, end, "L", r"{\pos(540,820)}" + typed("première fois :", 0)))
            ev.append((s[i] + 0.15, end, "L", r"{\pos(540,900)}" + typed(a, 0, 0.04)))
            ev.append((s[i] + 0.9, end, "D", r"{\fad(150,0)\pos(540,990)}" + b))
        return ev
    render("11-toutes-mes-premieres-fois", clips, st, E, grade="eq=contrast=1.04:saturation=0.92:gamma=1.02,colorbalance=rs=0.04:gs=0.02:bs=-0.04,noise=alls=5:allf=t")
