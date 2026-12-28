# Court-métrage animé « Alicia » — montage d'après dessin-anime/scenario-integral.md
# Segment : (id, fichier, début, fin, options)  — 'c/' = clips (anciens plans), 'n/' = clips2
# options : x / xd = transition avant, kb = mouvement de caméra, amb = volume de l'ambiance d'origine,
#           speed = vitesse (<1 = ralenti), black = image noire, memo = teinte souvenir, blur = zones floutées (x, y, l, h)

OUTNAME = 'Alicia-film-anime'
MUSIC = 'score_canva.wav'
MUSVOL = 0.75
USE_SFX = True
SFXVOL = 0.8

BOARD1 = [(0, 0, 560, 200)]                 # tableau de la classe (lettres parasites)
BOARD2 = [(0, 120, 300, 300)]
LAPTOP_B1 = [(120, 60, 260, 200)]           # logo d'ordinateur
LAPTOP_J1 = [(560, 380, 260, 220)]
CAR_A1 = [(560, 560, 240, 120)]
A3_CAR = [(0, 520, 160, 200)]                # logo + plaque de la voiture du client
GATE = [(960, 270, 384, 110)]              # panneau du portail (faux texte)
M2_START = [(620, 435, 110, 80)]   # enseigne + plaque
M2_ROAD = [(610, 380, 130, 150)]
M2_END = [(630, 455, 110, 80)]             # plaque + logo de la petite voiture             # logo de voiture sur le capot

# =====================================================================================
#  v3 « synchro » : chaque mot qui décrit une tâche a sa petite séquence, coupée pile sur la voix.
#  BEATS : (nom, voix, plans, options)
#    voix  : [(fichier, sous-titre[, décalage])]   plans : [(clip, début[, options])]
#    options : fixed=(a,b) plan de durée fixe avec voix aux décalages donnés ; cuts=[...] instants
#              de coupe (s, depuis le début de la 1re voix) ; x / xd transition ; pre / post ; min
# =====================================================================================
GAP = 0.3
BEATS = [
    # ---------- 1. L'ENTRETIEN ----------
    ("o0", [], [("d01", 0.0, {"black": True, "amb": 0.0})], {"fixed": (0.0, 1.4), "x": "cut"}),
    ("o1", [("R1", "— Alors Alicia, qu'avez-vous fait jusqu'à présent ?", 0.25),
            ("B1", "— Hmm… vous avez combien de temps devant vous ?", 3.3),
            ("R2", "— Prenez votre temps…", 5.9),
            ("B2", "— Parce que… j'en ai fait, des choses !", 8.4)],
     [("o1j", 0.0, {"amb": 0.0})], {"fixed": (0.0, 12.25), "x": "fade", "xd": 0.6}),
    ("rw", [("N01", "Pour comprendre Alicia, il faut remonter un peu le temps…", 0.2)],
     [("rw", 0.0, {"amb": 0.0})], {"fixed": (0.0, 2.1), "x": "fadewhite", "xd": 0.3, "sp": 0.6}),
    # ---------- 2. L'ÉCOLE ----------
    ("e1", [("N02", "Alicia et l'école ? Disons qu'elle avait parfois la tête ailleurs…")],
     [("e1d", 4.25, {"kb": "in"})], {"x": "fade", "xd": 0.5, "pre": 0.6}),
    ("e4", [("N03", "Une chose est sûre : elle, elle apprend sur le terrain !")],
     [("e1d", 7.95, {"crop": (0, 90, 980, 551)})], {"x": "cut", "pre": 0.5}),
    # ---------- 3. CAMPING, BABY-SITTING ----------
    ("x2", [("N04", "Au camping de ses parents, en baby-sitting…")],
     [("r1b", 3.0, {"kb": "right"}), ("r6", 0.3, {"kb": "in"})], {"x": "slideleft", "xd": 0.35}),
    ("x3", [("N05", "elle découvre le travail, les responsabilités, et le plaisir de faire par elle-même.")],
     [("r1b", 8.3, {}), ("r6", 10.1, {"kb": "in"}), ("r1b", 12.1, {})], {"cuts": [1.42, 2.78]}),
    # ---------- 4. ORLÉANS ----------
    ("m1", [("N06", "Après le lycée, elle choisit l'alternance.")],
     [("m1g", 0.2, {"kb": "in", "amb": 0.7})], {"x": "fade", "xd": 0.5}),
    ("m1c", [("N07", "Valise, voiture… c'est parti ! Direction Orléans.")],
     [("m1g", 3.1, {"amb": 0.7}), ("m1e", 0.2, {"kb": "in", "amb": 0.7})], {"post": 0.6}),
    # ---------- 5. BIOCOOP ----------
    ("b1", [("N08", "Premier arrêt : Biocoop !")], [("b1_nl", 3.0, {})], {"x": "slideleft", "xd": 0.35}),
    ("b2", [("N09", "La caisse, les rayons, la découpe du fromage, les stocks…")],
     [("c1", 4.0, {}), ("c1", 8.1, {}), ("bio2", 5.0, {"kb": "in"}), ("bio2", 0.2, {})], {"cuts": [0.93, 1.73, 3.2]}),
    ("b3", [("N10", "et même les réseaux sociaux. Pas le temps de s'ennuyer !")],
     [("cm1ex", 6.6, {}), ("c1", 12.0, {"kb": "in"})], {"cuts": [1.8], "post": 0.5}),
    # ---------- 6. FITNESS PARK ORLÉANS ----------
    ("gF", [("N11", "Puis changement d'ambiance : Fitness Park !")], [("f3", 0.2, {"kb": "in"})], {"x": "fade", "xd": 0.4}),
    ("gO", [("N12", "L'ouverture du club, l'accueil, les abonnements, les stocks,")],
     [("gs1", 0.2, {}), ("gs2", 0.3, {"kb": "in"}), ("gs2", 3.1, {}), ("gs1", 4.7, {})], {"cuts": [1.14, 1.83, 2.65]}),
    ("gT", [("N13", "la salle, les réseaux sociaux… jusqu'à la fermeture, le soir.")],
     [("gs1", 2.6, {"kb": "in"}), ("b1_nlx", 9.0, {}), ("f3", 11.7, {"kb": "out"})], {"cuts": [0.45, 1.13], "post": 0.6}),
    # ---------- 7. SAINT-JEAN-DE-LA-RUELLE ----------
    ("sj1", [("N14", "Elle participe même à l'ouverture d'un nouveau club, à Saint-Jean-de-la-Ruelle !")],
     [("f3", 3.1, {}), ("f4", 3.1, {"kb": "in"})], {"x": "fade", "xd": 0.4, "cuts": [2.5]}),
    ("sj2", [("N15", "Les travaux, la mairie, les préventes…")],
     [("f5_nrx", 0.3, {"kb": "in"}), ("f4", 6.1, {}), ("gs2", 4.4, {"kb": "in"})], {"cuts": [0.82, 1.64]}),
    ("g5", [("N16", "jusqu'à l'inauguration.")], [("f4", 10.1, {"crop": (0, 150, 1344, 618), "amb": 0.6})],
     {"x": "fadewhite", "xd": 0.3, "post": 1.0}),
    # ---------- 8. TOULOUSE ----------
    ("m3", [("N17", "Son alternance finie, cap sur la ville dont elle a toujours rêvé…")],
     [("m2b_np", 0.2, {"amb": 0.7})], {"x": "slideleft", "xd": 0.35}),
    ("m4", [("N18", "Valise, voiture… c'est reparti ! Direction Toulouse.")], [("m2b_np", 3.7, {"amb": 0.6})], {}),
    ("b6", [("Y1", "— Salut Alicia ! Ça va ?"), ("A3", "— Super, et toi ? Bonne séance !")],
     [("b6e", 0.0, {"amb": 0.0}), ("b6e", 3.05, {"amb": 0.0})], {"pre": 0.4}),
    ("b7", [("N19", "Cette fois, en CDI.")], [("gt1", 0.2, {"kb": "in"})], {"post": 0.5}),
    # ---------- 9. AIX ----------
    ("m5", [("N20", "Et puis… nouveau chapitre : Aix-en-Provence !")], [("m2b_np", 6.6, {"kb": "in"})],
     {"x": "fade", "xd": 0.6, "pre": 0.7}),
    ("q1", [("N21", "Une question se pose : qu'est-ce qu'elle aime, vraiment ?")], [("j1_nl", 12.0, {"kb": "in", "amb": 0.0})], {}),
    ("q2", [("N22", "La réponse ? Pourquoi choisir !")], [("j1", 0.0, {"amb": 0.0})], {}),
    ("q3", [("N23", "Alicia se lance à son compte, et transforme ses envies en projets.")],
     [("j1", 9.0, {"kb": "in", "amb": 0.0})], {}),
    # ---------- 10. ALI TRAVEL ----------
    ("w1", [("N24", "D'abord, son premier amour : le voyage.")], [("a1", 3.4, {"kb": "in"}), ("a1", 0.2, {})],
     {"x": "fadewhite", "xd": 0.4, "cuts": [2.2]}),
    ("tv1", [("N25", "Avec Ali Travel, elle cherche les vols, les logements, les activités…")],
     [("at1", 3.1, {}), ("at1", 0.0, {"mb": 1.6, "kb": "in"}), ("at1", 4.6, {"kb": "in"}), ("a1", 7.2, {})],
     {"cuts": [1.3, 2.55, 3.37]}),
    ("tv3", [("N26", "et crée des carnets de voyage sur mesure.")], [("at1", 5.7, {"kb": "in"})], {}),
    ("tv4", [("N27", "Ses clients n'ont plus qu'à profiter !")], [("at1", 8.6, {})], {"post": 0.6}),
    # ---------- 11. MODÈLE PHOTO ----------
    ("p7a", [("N28", "En parallèle, elle passe de l'autre côté de l'objectif : modèle photo !")],
     [("s7x", 0.0, {"kb": "in"}), ("s7x", 3.5, {"kb": "in"})], {}),
    # ---------- 12. COMMUNITY MANAGER ----------
    ("cm1", [("N29", "Les réseaux sociaux, elle les gérait déjà par plaisir.")], [("cm1ex", 8.3, {"kb": "in"})],
     {"x": "slideleft", "xd": 0.3}),
    ("cm2", [("N30", "Alors elle va plus loin : diplôme de community manager en poche !")],
     [("cm1ex", 0.3, {"kb": "in"}), ("cm1ex", 3.6, {})], {"cuts": [1.8], "post": 0.5}),
    # ---------- 13. SITES ----------
    ("s1", [("N31", "Et tant qu'à faire, elle crée ses propres sites…"),
            ("N32", "avec les outils numériques et l'intelligence artificielle !")], [("s1", 0.0, {})], {}),
    # ---------- 14. MARCHÉS ----------
    ("mk0", [("N33", "Et l'été ? Elle donne un coup de main à une amie, sur les marchés !")],
     [("a0d", 2.6, {"kb": "in"})], {"x": "fade", "xd": 0.5}),
    ("mk1", [("F1", "— Je peux goûter ?")], [("a0d", 0.6, {})], {"pre": 0.3}),
    ("mk2", [("B4", "— Bien sûr ! Goûtez celles-là, vous m'en direz des nouvelles !")], [("a0d", 3.6, {"kb": "in"})], {}),
    # ---------- 15. L'AUTOMOBILE ----------
    ("a1", [("N34", "Et puis, un terrain de jeu inattendu : l'automobile !")], [("t1", 0.2, {"kb": "in"})],
     {"x": "slideleft", "xd": 0.3}),
    ("a2", [("N35", "Prospecter, dénicher des véhicules, négocier, rentrer des mandats…")],
     [("t1", 4.1, {"kb": "in"}), ("t2x", 0.2, {}), ("t1", 8.1, {}), ("t1", 12.0, {"kb": "in"})], {"cuts": [0.89, 2.25, 3.11]}),
    ("a3", [("M2", "— Vous me la reprenez combien ?")], [("a3d", 0.2, {"amb": 0.0})], {}),
    ("a3b", [("A5", "— Je regarde ça… et je vous fais une offre !")], [("a3d", 3.0, {"kb": "in", "amb": 0.0})], {}),
    ("a8", [("N36", "Les visites, la vente… elle gère ses dossiers de A à Z, en autonomie.")],
     [("t2x", 6.1, {}), ("t2x", 10.1, {"kb": "in"}), ("t2x", 12.4, {}), ("t2x", 3.1, {"kb": "in"})], {"cuts": [0.83, 1.66, 4.03], "post": 0.6}),
    # ---------- 16. CONCLUSION ----------
    ("rc1", [("N37", "Des villes, des métiers, des défis…")],
     [("m2b_np", 7.2, {}), ("c1", 4.6, {}), ("f4", 0.6, {})], {"x": "fade", "xd": 0.5, "cuts": [0.8, 1.61]}),
    ("rc3", [("N38", "et toujours la même envie : découvrir, apprendre, entreprendre.")],
     [("r1b", 12.3, {}), ("a1", 7.6, {}), ("cm1ex", 0.8, {}), ("t2x", 10.6, {})], {"cuts": [1.33, 2.32, 3.12]}),
    ("z1", [("N39", "À 22 ans, elle a déjà exploré de nombreux univers.")], [("z2", 1.2, {"kb": "in"})], {"x": "fade", "xd": 0.6}),
    ("z2", [("N40", "Adaptable, autonome, polyvalente… et toujours prête à aller plus loin.")], [("z2", 4.0, {"kb": "in"})], {}),
    ("z2b", [("N41", "Aujourd'hui, elle cherche une nouvelle aventure professionnelle.")], [("z2", 8.0, {"kb": "in"})], {}),
    ("z3", [("N42", "Pas forcément dans un domaine qu'elle connaît :"),
            ("N43", "un endroit où s'investir, apprendre et s'épanouir.")], [("z3", 0.0, {}), ("z3", 4.0, {"kb": "out"})], {}),
    # ---------- 17. RETOUR CHEZ LE RECRUTEUR ----------
    ("f1", [("N44", "Parce qu'on ne se résume pas à quelques lignes sur un CV.")], [("fine", 0.0, {"amb": 0.3})],
     {"x": "fade", "xd": 0.6, "pre": 0.7}),
    ("f2", [("N45", "Elle ne prétend pas tout savoir faire."), ("N46", "Mais elle n'a pas peur d'apprendre.")],
     [("fine", 4.75, {"amb": 0.3})], {}),
    ("f3", [("R3", "— Alors Alicia… qu'est-ce qu'on fait maintenant ?"),
            ("B6", "— Eh bien… le mieux, c'est encore de vous le montrer !")], [("fine", 8.95, {"amb": 0.3})], {"post": 1.2}),
]

CUTS = {  # changements de plan dans chaque clip (détection de scène)
    "o1j": [3.04, 5.04, 10.37], "e1d": [4.21, 7.92], "r1b": [2.88, 8.21, 12.04], "r6": [5.08, 10.04],
    "m1g": [3.04], "m1e": [2.88], "b1_nl": [2.88, 5.67, 8.5, 11.87], "c1": [3.88, 8.04, 11.87],
    "bio3_nr2": [2.54], "bio2": [4.88], "gs1": [4.58, 7.42], "gs2": [3.04], "gt1": [3.04],
    "f3": [3.04, 5.88, 8.88, 11.66], "f4": [3.04, 6.04, 10.04, 13.25], "f5_nr": [3.92, 7.88, 9.2],
    "m2b_np": [3.04, 6.29], "b6e": [3.0], "j1_nl": [2.88, 5.88, 8.88, 11.87], "j1": [2.88, 5.88, 8.88, 11.87],
    "a1": [2.88, 7.04, 11.04], "at1": [1.65, 3.04, 8.5], "cm1e": [3.04, 6.54], "s1": [], "a0d": [2.54],
    "t1": [3.88, 8.04, 11.87], "a3d": [2.88], "t2": [3.04, 6.0, 10.0, 12.37], "z2": [3.71, 7.88, 11.37],
    "z3": [3.88], "fine": [4.71, 8.88], "s7": [3.38, 6.83], "s4": [2.38, 5.75, 9.17], "rw": [], "d01": [],
    "b1_nlx": [2.88, 5.67, 8.5, 11.87], "f5_nrx": [3.92, 7.88, 9.2], "s7x": [3.38, 6.83], "t2x": [3.04, 6.0, 10.0, 12.37], "cm1ex": [3.04, 6.54],
}
CLIPLEN = {"z3": 8.0, "rw": 2.12, "gs2": 6.58, "gt1": 6.58, "m1g": 6.58, "m1e": 6.58, "bio3_nr2": 6.58, "b6e": 6.58,
           "s1": 6.58, "a0d": 6.58, "a3d": 6.58, "cm1e": 10.12, "cm1ex": 10.12, "bio2": 10.12, "gs1": 10.12, "m2b_np": 10.12,
           "o1j": 12.25, "e1d": 12.25, "at1": 12.25}
MINSPEED = 0.55
CLIPDIR = {"s7": "c", "s4": "c", "s7x": "c"}


def _wdur(n):
    import wave
    w = wave.open(f"audio/voix_dialogues/{n}.wav"); d = w.getnframes() / w.getframerate(); w.close()
    return d


def _mb(key, a, o):
    if 'mb' in o: return o['mb']
    nxt = [c - 0.04 for c in CUTS.get(key, []) if c > a + 0.1]
    return min(nxt + [CLIPLEN.get(key, 15.08) - 0.05])


def _layout():
    segs, voices, st, acc, prev = [], [], {}, 0.0, 0.0
    for name, vs, shots, bo in BEATS:
        x = bo.get('x', 'cut') if segs else 'cut'
        xd = 0.0 if x == 'cut' else bo.get('xd', 0.6)
        t0 = acc - xd
        if 'fixed' in bo:
            a, b = bo['fixed']; sp = bo.get('sp', 1.0)
            for v in vs:
                d = _wdur(v[0]); t = max(t0 + v[2], prev + GAP); prev = t + d
                voices.append((name, t, v[0], d, v[1]))
            key, a0, so = shots[0]
            o = dict(so, x=x, xd=xd)
            if sp != 1.0: o['speed'] = sp
            segs.append((name, f"{CLIPDIR.get(key, 'n')}/{key}.mp4", a, b, o)); st[name] = t0
            acc = t0 + (b - a) / sp
            continue
        pre = bo.get('pre', max(0.2, xd + 0.1))
        t = max(t0 + pre, prev + GAP); vstart = t; vstarts = []
        for v in vs:
            d = _wdur(v[0]); t = max(t, prev + GAP); vstarts.append(t)
            voices.append((name, t, v[0], d, v[1])); prev = t + d; t = prev
        end = max(prev + bo.get('post', 0.35), t0 + bo.get('min', 0.0))
        n = len(shots)
        if 'cuts' in bo:
            bnd = [vstart + c for c in bo['cuts']]
        elif n == len(vs) and n > 1:
            bnd = [vstarts[i] - GAP / 2 for i in range(1, n)]
        else:
            bnd = [t0 + (end - t0) * i / n for i in range(1, n)]
        edges = [t0] + bnd + [end]
        for i, (key, a, so) in enumerate(shots):
            sid = name if i == 0 else f"{name}_{i}"
            d = edges[i + 1] - edges[i] + (0 if i == 0 else 0)
            mb = _mb(key, a, so); sp = 1.0
            if a + d > mb:
                sp = max(MINSPEED, (mb - a) / d)
            b = a + d * sp
            o = {k: v for k, v in so.items() if k != 'mb'}
            o['x'] = x if i == 0 else 'cut'
            if i == 0: o['xd'] = xd
            if sp != 1.0: o['speed'] = round(sp, 4)
            segs.append((sid, f"{CLIPDIR.get(key, 'n')}/{key}.mp4", a, round(b, 4), o)); st[sid] = edges[i]
        acc = end
    out = []
    for name, t, n, d, txt in voices:
        rel = t - st[name] if name in st else t
        out.append((name, round(rel, 3), f"d/{n}.wav", 0, round(d, 2), 1.0, txt))
    return segs, out, st


SEGMENTS, _V, _ST = _layout()
VOICES = [v[:6] for v in _V]
END_HOLD = 7.5
END_FREEZE = True
_CARD = max(5.9, _V[-1][1] + _V[-1][4] + 0.9)

TEXTS = [(sg, t, t + (b - a), "sub", txt, {}) for (sg, t, f, a, b, g, txt) in _V]
TEXTS += [
    ("m1c_1", 0.3, 2.5, "age", "Orléans", {}),
    ("sj1_1", 0.1, 2.0, "age", "Saint-Jean-de-la-Ruelle", {}),
    ("m4", 0.6, 2.6, "age", "Toulouse", {}),
    ("m5", 0.8, 2.6, "age", "Aix-en-Provence", {}),
    ("tv1", 0.1, 2.0, "script", "Ali Travel", {}),
    ("f3", _CARD, None, "card", "Et si la prochaine belle aventure professionnelle<br>commençait par une rencontre ?",
     {"q": "Alicia Bedu", "m": "justali.pro13@gmail.com"}),
]

SFX = [
    ("o1", 5.6, "pop", 0.3), ("o1", 6.3, "chime", 0.35), ("o1", 7.0, "pop", 0.3),
    ("o1", 7.6, "chime", 0.35), ("o1", 8.3, "pop", 0.3), ("o1", 9.0, "chime", 0.35),
    ("rw", 0.0, "whoosh", 0.6), ("rw", 1.0, "whoosh", 0.45), ("rw", 2.2, "sparkle", 0.4),
    ("x2", 0.0, "whoosh", 0.35), ("m1c", 0.0, "whoosh", 0.45), ("b1", 0.0, "whoosh", 0.35),
    ("gF", 0.0, "whoosh", 0.35), ("g5", 0.2, "sparkle", 0.45), ("m4", 0.0, "whoosh", 0.45),
    ("m5", 0.0, "whoosh", 0.4), ("q2", 0.4, "chime", 0.45), ("w1", 0.0, "whoosh", 0.4),
    ("tv4", 1.0, "sparkle", 0.35), ("p7a", 0.6, "tick", 0.6), ("p7a_1", 0.3, "tick", 0.6),
    ("cm2_1", 0.1, "chime", 0.5), ("cm2_1", 0.3, "sparkle", 0.45), ("a1", 0.0, "whoosh", 0.4),
    ("z1", 0.4, "sparkle", 0.3),
]
# petit « pop » discret à chaque coupe rapide
SFX += [(sid, 0.0, "pop", 0.18) for sid, f, a, b, o in SEGMENTS if '_' in sid and sid[-2] == '_']
