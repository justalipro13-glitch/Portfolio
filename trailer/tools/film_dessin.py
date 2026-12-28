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

SEGMENTS = [
    # ---------- 1. L'ENTRETIEN ----------
    ("o0", "n/d01.mp4", 0.0, 1.4, {"black": True, "amb": 0.0}),
    ("o1", "n/o1j.mp4", 0.0, 12.25, {"x": "fade", "xd": 0.6, "amb": 0.0}),
    ("rw", "n/rw.mp4", 0.0, 2.1, {"x": "fadewhite", "xd": 0.3, "speed": 0.75, "amb": 0.0}),
    # ---------- 2. COLLÈGE ----------
    ("e1", "n/e1d.mp4", 4.25, 6.4, {"x": "fade", "xd": 0.5, "kb": "in", "amb": 0.5}),
    ("e3", "n/e1d.mp4", 6.4, 7.9, {"x": "cut", "kb": "in", "amb": 0.5}),
    ("e4", "n/e1d.mp4", 7.95, 12.2, {"x": "cut", "crop": (0, 90, 980, 551), "amb": 0.6}),
    # ---------- 3. CAMPING, BABY-SITTING ----------
    ("x2", "n/r1b.mp4", 3.0, 6.0, {"x": "slideleft", "xd": 0.35, "kb": "right", "amb": 0.4}),
    ("x3", "n/r1b.mp4", 7.6, 9.6, {"x": "cut", "kb": "out", "amb": 0.4}),
    ("x4", "n/r6.mp4", 0.3, 4.5, {"x": "slideleft", "xd": 0.35, "kb": "in", "amb": 0.4}),
    # ---------- 4. ORLÉANS ----------
    ("m1", "n/m1g.mp4", 0.2, 2.1, {"x": "fade", "xd": 0.5, "kb": "in", "amb": 0.7}),
    ("m1c", "n/m1g.mp4", 3.1, 5.4, {"x": "cut", "amb": 0.7}),
    ("m2", "n/m1e.mp4", 0.2, 2.85, {"x": "cut", "kb": "in", "amb": 0.7}),
    # ---------- 5. BIOCOOP ----------
    ("b1", "n/b1_nl.mp4", 0.0, 2.55, {"x": "slideleft", "xd": 0.35, "amb": 0.0}),
    ("b2", "n/c1.mp4", 0.0, 3.0, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("b3s", "n/bio3_nr2.mp4", 2.6, 5.9, {"x": "cut", "amb": 0.5}),
    ("b3b", "n/bio2.mp4", 5.1, 7.6, {"x": "cut", "amb": 0.5}),
    ("b3d", "n/c1.mp4", 12.0, 14.5, {"x": "cut", "amb": 0.5}),
    # ---------- 6. FITNESS PARK ORLÉANS ----------
    ("gO", "n/gs1.mp4", 0.2, 4.5, {"x": "fade", "xd": 0.4, "amb": 0.6}),
    ("gA", "n/gs2.mp4", 0.6, 3.2, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("gB", "n/gs1.mp4", 4.7, 7.3, {"x": "cut", "amb": 0.5}),
    ("gT", "n/gt1.mp4", 0.2, 3.0, {"x": "cut", "kb": "in", "amb": 0.6}),
    ("g11", "n/f3.mp4", 11.3, 13.6, {"x": "fade", "xd": 0.4, "kb": "out", "amb": 0.4}),
    # ---------- 7. SAINT-JEAN-DE-LA-RUELLE : nouveau club ----------
    ("sj1", "n/f4.mp4", 0.0, 2.2, {"x": "fade", "xd": 0.4, "kb": "in", "amb": 0.4}),
    ("sj2", "n/f5_nr.mp4", 0.3, 3.5, {"x": "cut", "amb": 0.4}),
    ("sj3", "n/f4.mp4", 6.1, 9.0, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("g5", "n/f4.mp4", 10.1, 12.4, {"x": "fadewhite", "xd": 0.3, "crop": (0, 150, 1344, 618), "amb": 0.6}),
    # ---------- 8. TOULOUSE ----------
    ("m3", "n/m2b_np.mp4", 0.2, 3.4, {"x": "slideleft", "xd": 0.35, "amb": 0.7}),
    ("m4", "n/m2b_np.mp4", 3.7, 6.6, {"x": "cut", "amb": 0.6}),
    ("b6", "n/b6e.mp4", 0.0, 6.5, {"x": "cut", "amb": 0.0}),
    # ---------- 9. AIX : à son compte ----------
    ("m5", "n/m2b_np.mp4", 6.6, 9.9, {"x": "fade", "xd": 0.6, "kb": "in", "amb": 0.6}),
    ("q1", "n/j1_nl.mp4", 12.0, 15.0, {"x": "cut", "kb": "in", "amb": 0.0}),
    ("q2", "n/j1.mp4", 0.0, 3.1, {"x": "cut", "amb": 0.0}),
    # ---------- 10. ALI TRAVEL ----------
    ("w1", "n/a1.mp4", 3.4, 6.8, {"x": "fadewhite", "xd": 0.4, "kb": "in", "amb": 0.3}),
    ("w2", "n/a1.mp4", 7.3, 9.8, {"x": "cut", "amb": 0.3}),
    ("tv1", "n/at1.mp4", 0.0, 1.6, {"x": "cut", "kb": "in", "amb": 0.4, "mb": 1.6}),
    ("tv2", "n/at1.mp4", 3.1, 5.6, {"x": "cut", "amb": 0.4}),
    ("tv3", "n/at1.mp4", 5.6, 8.4, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("tv4", "n/at1.mp4", 8.6, 12.2, {"x": "cut", "amb": 0.4}),
    # ---------- 11. MODÈLE PHOTO ----------
    ("p7a", "c/s7.mp4", 0.0, 1.6, {"x": "cut", "kb": "in", "speed": 0.8}),
    ("p7", "c/s7.mp4", 3.5, 5.0, {"x": "cut", "kb": "in", "speed": 0.8}),
    # ---------- 12. COMMUNITY MANAGER ----------
    ("cm1", "n/cm1e.mp4", 6.7, 10.0, {"x": "slideleft", "xd": 0.3, "amb": 0.4}),
    ("cm2", "n/cm1e.mp4", 0.3, 3.0, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("cm3", "n/cm1e.mp4", 3.6, 6.5, {"x": "cut", "amb": 0.4}),
    # ---------- 13. SITES ----------
    ("s1", "n/s1.mp4", 0.0, 6.5, {"x": "cut", "amb": 0.3}),
    # ---------- 14. MARCHÉS (l'été, avec une amie) ----------
    ("mk0", "n/a0d.mp4", 2.6, 4.4, {"x": "fade", "xd": 0.5, "kb": "in", "amb": 0.4, "mb": 4.4}),
    ("mk1", "n/a0d.mp4", 0.0, 2.5, {"x": "cut", "amb": 0.5, "minsp": 0.6}),
    ("mk2", "n/a0d.mp4", 4.4, 6.5, {"x": "cut", "kb": "in", "amb": 0.3}),
    # ---------- 15. L'AUTOMOBILE ----------
    ("a1", "n/t1.mp4", 4.1, 7.8, {"x": "slideleft", "xd": 0.3, "kb": "in", "amb": 0.35}),
    ("a2", "n/t1.mp4", 9.3, 12.9, {"x": "cut", "kb": "in", "amb": 0.35}),
    ("a3", "n/a3d.mp4", 0.0, 2.9, {"x": "cut", "amb": 0.0}),
    ("a3b", "n/a3d.mp4", 3.0, 6.2, {"x": "cut", "kb": "in", "amb": 0.0}),
    ("a6", "n/t2.mp4", 0.0, 2.2, {"x": "cut", "amb": 0.35}),
    ("a8", "n/t2.mp4", 4.0, 7.2, {"x": "cut", "amb": 0.35}),
    ("a4", "c/s4.mp4", 9.3, 12.6, {"x": "cut", "kb": "in"}),
    # ---------- 16. CONCLUSION ----------
    ("rc1", "n/gs2.mp4", 4.3, 5.9, {"x": "fade", "xd": 0.5, "amb": 0.0}),     # petit récap en images
    ("rc2", "n/at1.mp4", 8.6, 10.2, {"x": "cut", "amb": 0.0}),
    ("rc3", "c/s7.mp4", 3.5, 5.0, {"x": "cut", "amb": 0.0}),
    ("rc4", "n/t2.mp4", 9.0, 10.8, {"x": "cut", "amb": 0.0}),
    ("z1", "n/z2.mp4", 0.0, 4.0, {"x": "fade", "xd": 0.8, "amb": 0.0}),
    ("z2", "n/z2.mp4", 4.0, 8.0, {"x": "cut", "kb": "in", "amb": 0.0}),
    ("z2b", "n/z2.mp4", 8.0, 10.8, {"x": "cut", "kb": "in", "amb": 0.0}),
    ("z3", "n/z3.mp4", 0.0, 4.0, {"x": "cut", "amb": 0.0}),
    ("z4", "n/z3.mp4", 4.0, 6.2, {"x": "cut", "kb": "out", "amb": 0.0}),
    ("f1", "n/fine.mp4", 0.0, 4.65, {"x": "fade", "xd": 0.6, "amb": 0.3}),   # retour chez le recruteur
    ("f2", "n/fine.mp4", 4.75, 8.8, {"x": "cut", "amb": 0.3}),
    ("f3", "n/fine.mp4", 8.95, 15.0, {"x": "cut", "amb": 0.3}),
]

END_HOLD = 7.5
END_FREEZE = True

# ---- voix, placées automatiquement les unes après les autres ----
# (segment d'ancrage, décalage minimal, fichier, sous-titre) : chaque voix commence au plus tôt à
# segment + décalage, et jamais avant la fin de la précédente + GAP.
GAP = 0.3
VSEQ = [
    ("o1", 0.25, "R1", "— Alors Alicia, qu'avez-vous fait jusqu'à présent ?"),
    ("o1", 3.0, "B1", "— Hmm… vous avez combien de temps devant vous ?"),
    ("o1", 5.4, "R2", "— Prenez votre temps…"),
    ("o1", 8.0, "B2", "— Parce que… j'en ai fait, des choses !"),
    ("rw", 0.2, "N01", "Pour comprendre Alicia, il faut remonter un peu le temps…"),
    ("e1", 0.3, "N02", "Alicia et l'école ? Disons qu'elle avait parfois la tête ailleurs…"),
    ("e4", 0.8, "N03", "Une chose est sûre : elle, elle apprend sur le terrain !"),
    ("x2", 0.4, "N04", "Au camping de ses parents, en baby-sitting…"),
    ("x3", 0.3, "N05", "elle découvre le travail, les responsabilités, et le plaisir de faire par elle-même."),
    ("m1", 0.3, "N06", "Après le lycée, elle choisit l'alternance."),
    ("m1c", 0.0, "N07", "Valise, voiture… c'est parti ! Direction Orléans."),
    ("b1", 0.1, "N08", "Premier arrêt : Biocoop !"),
    ("b2", 0.0, "N09", "La caisse, les rayons, la découpe du fromage, les stocks…"),
    ("b3b", 0.3, "N10", "et même les réseaux sociaux. Pas le temps de s'ennuyer !"),
    ("gO", 0.3, "N11", "Puis changement d'ambiance : Fitness Park !"),
    ("gA", 0.1, "N12", "L'ouverture du club, l'accueil, les abonnements, les stocks,"),
    ("gT", 0.2, "N13", "la salle, les réseaux sociaux… jusqu'à la fermeture, le soir."),
    ("sj1", 0.2, "N14", "Elle participe même à l'ouverture d'un nouveau club, à Saint-Jean-de-la-Ruelle !"),
    ("sj2", 0.6, "N15", "Les travaux, la mairie, les préventes…"),
    ("g5", 0.2, "N16", "jusqu'à l'inauguration."),
    ("m3", 0.3, "N17", "Son alternance finie, cap sur la ville dont elle a toujours rêvé…"),
    ("m4", 0.2, "N18", "Valise, voiture… c'est reparti ! Direction Toulouse."),
    ("b6", 0.0, "N19", "Cette fois, en CDI."),
    ("b6", 0.6, "Y1", "— Salut Alicia ! Ça va ?"),
    ("b6", 2.6, "A3", "— Super, et toi ? Bonne séance !"),
    ("m5", 0.3, "N20", "Et puis… nouveau chapitre : Aix-en-Provence !"),
    ("q1", 0.2, "N21", "Une question se pose : qu'est-ce qu'elle aime, vraiment ?"),
    ("q2", 0.1, "N22", "La réponse ? Pourquoi choisir !"),
    ("q2", 1.0, "N23", "Alicia se lance à son compte, et transforme ses envies en projets."),
    ("w1", 0.4, "N24", "D'abord, son premier amour : le voyage."),
    ("tv1", 0.0, "N25", "Avec Ali Travel, elle cherche les vols, les logements, les activités…"),
    ("tv3", 0.0, "N26", "et crée des carnets de voyage sur mesure."),
    ("tv4", 0.5, "N27", "Ses clients n'ont plus qu'à profiter !"),
    ("p7a", 0.1, "N28", "En parallèle, elle passe de l'autre côté de l'objectif : modèle photo !"),
    ("cm1", 0.2, "N29", "Les réseaux sociaux, elle les gérait déjà par plaisir."),
    ("cm2", 0.3, "N30", "Alors elle va plus loin : diplôme de community manager en poche !"),
    ("s1", 0.3, "N31", "Et tant qu'à faire, elle crée ses propres sites…"),
    ("s1", 3.3, "N32", "avec les outils numériques et l'intelligence artificielle !"),
    ("mk0", 0.3, "N33", "Et l'été ? Elle donne un coup de main à une amie, sur les marchés !"),
    ("mk1", 0.3, "F1", "— Je peux goûter ?"),
    ("mk2", 0.4, "B4", "— Bien sûr ! Goûtez celles-là, vous m'en direz des nouvelles !"),
    ("a1", 0.3, "N34", "Et puis, un terrain de jeu inattendu : l'automobile !"),
    ("a2", 0.0, "N35", "Prospecter, dénicher des véhicules, négocier, rentrer des mandats…"),
    ("a3", 0.6, "M2", "— Vous me la reprenez combien ?"),
    ("a3b", 0.4, "A5", "— Je regarde ça… et je vous fais une offre !"),
    ("a8", 0.3, "N36", "Les visites, la vente… elle gère ses dossiers de A à Z, en autonomie."),
    ("rc1", 0.3, "N37", "Des villes, des métiers, des défis…"),
    ("rc3", 0.0, "N38", "et toujours la même envie : découvrir, apprendre, entreprendre."),
    ("z1", 0.5, "N39", "À 22 ans, elle a déjà exploré de nombreux univers."),
    ("z2", 0.2, "N40", "Adaptable, autonome, polyvalente… et toujours prête à aller plus loin."),
    ("z2b", 0.4, "N41", "Aujourd'hui, elle cherche une nouvelle aventure professionnelle."),
    ("z3", 0.3, "N42", "Pas forcément dans un domaine qu'elle connaît :"),
    ("z3", 2.0, "N43", "un endroit où s'investir, apprendre et s'épanouir."),
    ("f1", 0.3, "N44", "Parce qu'on ne se résume pas à quelques lignes sur un CV."),
    ("f2", 0.2, "N45", "Elle ne prétend pas tout savoir faire."),
    ("f2", 0.5, "N46", "Mais elle n'a pas peur d'apprendre."),
    ("f3", 0.2, "R3", "— Alors Alicia… qu'est-ce qu'on fait maintenant ?"),
    ("f3", 0.4, "B6", "— Eh bien… le mieux, c'est encore de vous le montrer !"),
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
}
CLIPLEN = {"z3": 8.0, "rw": 2.12, "gs2": 6.58, "gt1": 6.58, "m1g": 6.58, "m1e": 6.58, "bio3_nr2": 6.58, "b6e": 6.58,
           "s1": 6.58, "a0d": 6.58, "a3d": 6.58, "cm1e": 10.12, "bio2": 10.12, "gs1": 10.12, "m2b_np": 10.12,
           "o1j": 12.25, "e1d": 12.25, "at1": 12.25}
MINSPEED = 0.7
TAIL = 0.35


def _wdur(n):
    import wave
    w = wave.open(f"audio/voix_dialogues/{n}.wav"); d = w.getnframes() / w.getframerate(); w.close()
    return d


def _layout():
    """Les plans s'allongent pour laisser finir les voix : d'abord dans le même plan du clip, puis au ralenti."""
    global SEGMENTS
    segs, st, acc, prev, out = [], {}, 0.0, 0.0, []
    for i, (sid, f, a, b, o) in enumerate(SEGMENTS):
        o = dict(o); x = o.get('x', 'fade') if i else 'cut'
        acc -= 0.0 if x == 'cut' else o.get('xd', 0.6)
        st[sid] = acc
        sp = o.get('speed', 1.0)
        need = acc
        for seg, off, n, txt in VSEQ:
            if seg != sid: continue
            d = _wdur(n); t = max(acc + off, prev + GAP); prev = t + d; need = t + d + TAIL
            out.append((seg, round(t - acc, 2), f"d/{n}.wav", 0, round(d, 2), 1.0, txt))
        L = need - acc
        if L > (b - a) / sp and not o.get('black'):
            key = f.split('/')[1][:-4]
            nxt = [c - 0.04 for c in CUTS.get(key, []) if c > a + 0.1]
            mb = o.get('mb', max(b, min(nxt + [CLIPLEN.get(key, 15.08) - 0.05])))
            b = min(mb, a + L * sp)
            if (b - a) / sp < L:
                sp = max(o.get('minsp', MINSPEED), (b - a) / L)
                o['speed'] = round(sp, 3)
        segs.append((sid, f, a, round(b, 3), o))
        acc += (b - a) / sp
    SEGMENTS = segs
    return out, st

_V, _ST = _layout()
VOICES = [v[:6] for v in _V]
_CARD = max(5.9, _V[-1][1] + _V[-1][4] + 0.7)

TEXTS = [(sg, t, t + (b - a), "sub", txt, {}) for (sg, t, f, a, b, g, txt) in _V]
TEXTS += [
    ("m2", 0.4, 2.6, "age", "Orléans", {}),
    ("sj1", 0.2, 2.0, "age", "Saint-Jean-de-la-Ruelle", {}),
    ("m4", 0.2, 2.2, "age", "Toulouse", {}),
    ("m5", 0.4, 2.2, "age", "Aix-en-Provence", {}),
    ("tv1", 0.1, 3.2, "script", "Ali Travel", {}),
    ("f3", _CARD, None, "card", "Et si la prochaine belle aventure professionnelle<br>commençait par une rencontre ?",
     {"q": "Alicia Bedu", "m": "justali.pro13@gmail.com"}),
]

SFX = [
    ("o1", 0.3, "tick", 0.5), ("o1", 0.6, "tick", 0.5),
    ("o1", 5.6, "pop", 0.3), ("o1", 6.3, "chime", 0.35), ("o1", 7.0, "pop", 0.3),
    ("o1", 7.6, "chime", 0.35), ("o1", 8.3, "pop", 0.3), ("o1", 9.0, "chime", 0.35),
    ("rw", 0.0, "whoosh", 0.6), ("rw", 1.0, "whoosh", 0.45), ("rw", 2.2, "sparkle", 0.4),
    ("x2", 0.0, "whoosh", 0.35), ("x4", 0.0, "whoosh", 0.35),
    ("m1c", 0.0, "whoosh", 0.45),
    ("b3s", 1.2, "tick", 0.5),
    ("gO", 1.5, "tick", 0.4), ("gO", 2.6, "chime", 0.3),
    ("gB", 0.8, "tick", 0.3), ("gB", 1.6, "tick", 0.3),
    ("g5", 0.2, "sparkle", 0.45),
    ("m4", 0.0, "whoosh", 0.45),
    ("b6", 0.2, "tick", 0.4),
    ("m5", 0.0, "whoosh", 0.4),
    ("q2", 0.4, "chime", 0.45),
    ("w1", 0.0, "whoosh", 0.4),
    ("tv2", 0.5, "tick", 0.3), ("tv2", 1.5, "tick", 0.3),
    ("tv4", 2.4, "sparkle", 0.35),
    ("p7a", 0.6, "tick", 0.6), ("p7", 0.4, "tick", 0.6),
    ("cm1", 1.6, "pop", 0.35), ("cm1", 2.1, "pop", 0.3), ("cm1", 2.6, "pop", 0.3),
    ("cm3", 0.1, "chime", 0.5), ("cm3", 0.3, "sparkle", 0.45),
    ("s1", 0.6, "tick", 0.3), ("s1", 2.0, "tick", 0.3),
    ("a1", 0.0, "whoosh", 0.4),
    ("a4", 0.3, "chime", 0.35),
    ("rc1", 0.0, "pop", 0.3), ("rc2", 0.0, "pop", 0.3), ("rc3", 0.0, "pop", 0.3), ("rc4", 0.0, "pop", 0.3),
    ("z2", 0.4, "sparkle", 0.3),
]
