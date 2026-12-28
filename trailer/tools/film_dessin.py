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
    # ---------- 1. OUVERTURE : l'entretien ----------
    ("o0", "n/d01.mp4", 0.0, 1.4, {"black": True, "amb": 0.0}),
    ("o1", "n/o1j.mp4", 0.0, 12.2, {"x": "fade", "xd": 0.6, "amb": 0.0}),
    # retour en arrière (les bulles rembobinées)
    ("rw", "n/rw.mp4", 0.0, 2.1, {"x": "fadewhite", "xd": 0.3, "amb": 0.0}),

    # ---------- 2. LE COLLÈGE (~11-15 ans) ----------
    ("e1", "n/e1d.mp4", 4.25, 6.4, {"x": "fade", "xd": 0.5, "kb": "in", "amb": 0.5}),
    ("e3", "n/e1d.mp4", 6.4, 7.9, {"x": "cut", "kb": "in", "amb": 0.5}),
    ("e4", "n/e1d.mp4", 7.95, 11.6, {"x": "cut", "crop": (0, 90, 980, 551), "amb": 0.6}),

    # ---------- 3. ADO : camping des parents, baby-sitting ----------
    ("x2", "n/r1b.mp4", 3.0, 6.0, {"x": "slideleft", "xd": 0.35, "kb": "right", "amb": 0.4}),
    ("x3", "n/r1b.mp4", 7.6, 9.6, {"x": "cut", "kb": "out", "amb": 0.4}),
    ("x4", "n/r6.mp4", 0.3, 4.2, {"x": "slideleft", "xd": 0.35, "kb": "in", "amb": 0.4}),

    # ---------- 4. DÉPART POUR ORLÉANS (~18 ans) ----------
    ("m1", "n/m1g.mp4", 0.2, 2.1, {"x": "fade", "xd": 0.5, "kb": "in", "amb": 0.7}),
    ("m1c", "n/m1g.mp4", 3.1, 5.4, {"x": "cut", "amb": 0.7}),
    ("m2", "n/m1e.mp4", 0.2, 3.0, {"x": "cut", "kb": "in", "amb": 0.7}),

    # ---------- 5. BIOCOOP (alternance) ----------
    ("b1", "n/b1_nl.mp4", 0.0, 2.55, {"x": "slideleft", "xd": 0.35, "amb": 0.0}),
    ("b2", "n/c1.mp4", 0.0, 3.0, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("b3s", "n/bio3_nr2.mp4", 2.6, 5.9, {"x": "cut", "amb": 0.5}),
    ("b3b", "n/bio2.mp4", 5.1, 7.6, {"x": "cut", "amb": 0.5}),
    ("b3d", "n/c1.mp4", 12.0, 14.0, {"x": "cut", "amb": 0.5}),

    # ---------- 6. FITNESS PARK ORLÉANS / FLEURY (alternance) ----------
    ("gO", "n/gs1.mp4", 0.2, 4.5, {"x": "fade", "xd": 0.4, "amb": 0.6}),        # elle ouvre le club le matin
    ("gA", "n/gs2.mp4", 0.6, 3.0, {"x": "cut", "kb": "in", "amb": 0.4}),        # accueil, abonnement
    ("gB", "n/gs1.mp4", 4.7, 7.3, {"x": "cut", "amb": 0.5}),                    # le stock
    ("gC", "n/gs2.mp4", 4.3, 5.9, {"x": "cut", "amb": 0.4}),                    # nouvel adhérent
    ("g11", "n/f3.mp4", 11.3, 13.6, {"x": "fade", "xd": 0.4, "kb": "out", "amb": 0.4}),   # fermeture le soir
    ("g5", "n/f4.mp4", 9.0, 11.6, {"x": "fadewhite", "xd": 0.3, "crop": (0, 150, 1344, 618), "amb": 0.6}),  # inauguration
    ("g2", "n/f5_nr.mp4", 0.3, 3.5, {"x": "cut", "amb": 0.4}),                  # photos pour les réseaux

    # ---------- 7. TOULOUSE (~20 ans) : CDI ----------
    ("m3", "n/m2b_np.mp4", 0.2, 3.4, {"x": "slideleft", "xd": 0.35, "amb": 0.7}),
    ("m4", "n/m2b_np.mp4", 3.7, 6.0, {"x": "cut", "amb": 0.6}),
    ("b6", "n/b6e.mp4", 0.2, 6.0, {"x": "cut", "amb": 0.0}),
    ("tA", "n/gt1.mp4", 0.2, 3.0, {"x": "cut", "kb": "in", "amb": 0.6}),
    ("tB", "n/gt1.mp4", 4.0, 6.0, {"x": "cut", "kb": "out", "amb": 0.5}),

    # ---------- 8. AIX-EN-PROVENCE : à son compte ----------
    ("m5", "n/m2b_np.mp4", 6.6, 9.8, {"x": "fade", "xd": 0.6, "kb": "in", "amb": 0.6}),
    ("q1", "n/j1_nl.mp4", 12.0, 14.6, {"x": "cut", "kb": "in", "amb": 0.0}),
    ("q2", "n/j1.mp4", 0.0, 3.0, {"x": "cut", "amb": 0.0}),

    # ---------- 9. ALI TRAVEL ----------
    ("w1", "n/a1.mp4", 3.4, 6.7, {"x": "fadewhite", "xd": 0.4, "kb": "in", "amb": 0.3}),
    ("tv1", "n/at1.mp4", 0.0, 1.6, {"x": "cut", "kb": "in", "amb": 0.4}),        # recherches : vols, logements, activités
    ("tv2", "n/at1.mp4", 3.1, 5.6, {"x": "cut", "amb": 0.4}),                    # le carnet, page après page
    ("tv3", "n/at1.mp4", 5.6, 8.4, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("tv4", "n/at1.mp4", 8.6, 12.0, {"x": "cut", "amb": 0.4}),                   # remise aux clients

    # ---------- 10. MODÈLE PHOTO ----------
    ("p7a", "c/s7.mp4", 0.0, 1.6, {"x": "cut", "kb": "in"}),
    ("p7", "c/s7.mp4", 3.5, 5.0, {"x": "cut", "kb": "in"}),

    # ---------- 11. COMMUNITY MANAGER : formation + diplôme ----------
    ("cm1", "n/cm1e.mp4", 6.7, 9.9, {"x": "slideleft", "xd": 0.3, "amb": 0.4}),  # elle publie
    ("cm2", "n/cm1e.mp4", 0.3, 3.0, {"x": "cut", "kb": "in", "amb": 0.4}),       # elle se forme
    ("cm3", "n/cm1e.mp4", 3.6, 6.5, {"x": "cut", "amb": 0.4}),                   # le diplôme
    ("s1", "n/s1.mp4", 0.0, 5.0, {"x": "cut", "amb": 0.3}),                      # ses deux sites

    # ---------- 12. L'AUTOMOBILE (TransakAuto) ----------
    ("a1", "n/t1.mp4", 4.1, 7.8, {"x": "slideleft", "xd": 0.3, "kb": "in", "amb": 0.35}),
    ("a2", "n/t1.mp4", 9.3, 12.9, {"x": "cut", "kb": "in", "amb": 0.35}),
    ("a3", "n/a3d.mp4", 0.0, 2.9, {"x": "cut", "amb": 0.0}),
    ("a3b", "n/a3d.mp4", 3.0, 6.2, {"x": "cut", "kb": "in", "amb": 0.0}),
    ("a6", "n/t2.mp4", 0.0, 2.2, {"x": "cut", "amb": 0.35}),
    ("a8", "n/t2.mp4", 4.0, 7.2, {"x": "cut", "amb": 0.35}),
    ("a9", "n/t2.mp4", 9.0, 11.6, {"x": "cut", "kb": "in", "amb": 0.35}),
    ("a4", "c/s4.mp4", 9.3, 12.6, {"x": "cut", "kb": "in"}),

    # ---------- 13. FIN ----------
    ("z1", "n/z2.mp4", 0.0, 4.0, {"x": "fade", "xd": 0.8, "amb": 0.0}),
    ("z2", "n/z2.mp4", 4.0, 8.0, {"x": "cut", "kb": "in", "amb": 0.0}),
    ("z3", "n/z3.mp4", 0.0, 4.0, {"x": "cut", "amb": 0.0}),
    ("z4", "n/z3.mp4", 4.0, 8.0, {"x": "cut", "kb": "out", "amb": 0.5}),
]

END_HOLD = 4.5
END_FREEZE = True        # la dernière image reste figée sous la carte de fin

# Voix : (segment, t relatif, plan source, début, fin, gain, sous-titre)
# C.. = le conteur (voix d'homme) ; A.. = Alicia (voix de jeune femme) ; M1/Y1/M2 = les autres personnages
def _c(seg, t, n, txt):
    import wave
    w = wave.open(f"audio/voix_dialogues/{n}.wav"); d = w.getnframes() / w.getframerate(); w.close()
    return (seg, t, f"d/{n}.wav", 0, round(d, 2), 1.0, txt)

_V = [
    ("o1", 0.25, "d/M1.wav", 0, 2.5, 1.0, "— Alors… qu'avez-vous fait dans la vie ?"),
    _c("o1", 3.15, "A1", "— Hmm… par où je commence ?"),
    _c("o1", 10.45, "A2", "— J'en ai fait, des choses !"),
    _c("rw", 0.3, "C07", "Reprenons depuis le début…"),
    _c("e1", 0.3, "C01", "Alicia et l'école ? Pas vraiment le grand amour !"),
    _c("e4", 1.2, "C02", "Elle, ce qu'elle aime, c'est le terrain !"),
    _c("x2", 0.5, "C03", "Au camping de ses parents…"),
    _c("x4", 0.2, "C04", "en baby-sitting…"),
    _c("x4", 1.6, "C08", "Elle apprend vite. Très vite."),
    _c("m1", 0.4, "C05", "Après le lycée ? Direction l'alternance !"),
    _c("m2", 0.6, "C06", "Cap sur Orléans !"),
    _c("b1", 0.1, "C09", "Un BTS en alternance… chez Biocoop."),
    _c("b2", 0.6, "C10", "Les cours… et le terrain !"),
    _c("gO", 0.4, "C11", "Puis Fitness Park, à Orléans et Fleury-les-Aubrais."),
    _c("gA", 0.2, "C12", "L'accueil, les abonnements, le stock…"),
    _c("gC", 0.6, "C13", "l'ouverture, la fermeture du club…"),
    _c("g5", 0.2, "C14", "et même l'inauguration d'un nouveau club !"),
    _c("g2", 0.1, "C15", "Et partout où elle passe… elle anime les réseaux sociaux !"),
    _c("m3", 0.4, "C16", "Nouvelle ville, nouveau défi : Toulouse !"),
    ("b6", 0.6, "d/Y1.wav", 0, 1.87, 1.0, "— Salut Alicia ! Ça va ?"),
    _c("b6", 2.6, "A3", "— Super, et toi ? Bonne séance !"),
    _c("tA", 0.2, "C17", "Un CDI à l'accueil… et une salle toujours impeccable."),
    _c("m5", 0.3, "C18", "Puis Aix-en-Provence… et une grande question :"),
    _c("q1", 0.3, "C19", "qu'est-ce qu'elle aime, vraiment ?"),
    _c("q2", 0.0, "C20", "Alors elle fait un choix : se lancer à son compte !"),
    _c("w1", 0.6, "C21", "Son premier amour ? Le voyage."),
    _c("tv1", 0.1, "C22", "Ali Travel : des carnets de voyage sur mesure."),
    _c("tv3", 0.0, "C23", "Vols, logements, activités… jour après jour."),
    _c("tv4", 0.6, "C24", "Ses clients n'ont plus qu'à faire leur valise !"),
    _c("p7a", 0.2, "C25", "Devant l'objectif ? Modèle photo !"),
    _c("cm1", 0.2, "C26", "Les réseaux sociaux, elle les gère depuis toujours…"),
    _c("cm2", 0.3, "C27", "alors elle se forme. Diplôme en poche !"),
    _c("s1", 0.4, "C28", "Et elle crée même ses propres sites !"),
    _c("a1", 0.3, "C29", "Et puis… l'automobile !"),
    _c("a1", 2.0, "C30", "Prospecter, négocier, rentrer les voitures en mandat…"),
    ("a3", 0.6, "d/M2.wav", 0, 1.22, 1.0, "— Vous me la reprenez combien ?"),
    _c("a3b", 0.4, "A5", "— Je regarde ça… et je vous fais une offre."),
    _c("a8", 0.4, "C31", "les faire visiter… et les vendre !"),
    _c("a4", 0.4, "C32", "Seule aux commandes !"),
    _c("z1", 0.6, "C33", "À chaque nouvelle ville, elle repart… et elle fonce !"),
    _c("z2", 0.4, "C34", "Débrouillarde. Autonome. Touche-à-tout."),
    _c("z3", 0.5, "C35", "Et surtout… elle en veut !"),
    _c("z4", 0.2, "C36", "Alicia n'a pas fini de nous surprendre."),
]
VOICES = [v[:6] for v in _V]

TEXTS = [(sg, t, t + (b - a), "sub", txt, {}) for (sg, t, f, a, b, g, txt) in _V]
TEXTS += [
    ("m2", 0.4, 2.6, "age", "Orléans", {}),
    ("m4", 0.2, 2.2, "age", "Toulouse", {}),
    ("m5", 0.4, 2.2, "age", "Aix-en-Provence", {}),
    ("tv1", 0.1, 3.2, "script", "Ali Travel", {}),
    ("z4", 2.8, None, "card", "Débrouillarde. Autonome. Touche-à-tout.<br>Et la suite, on l'écrit ensemble ?",
     {"q": "Alicia Bedu", "m": "justali.pro13@gmail.com"}),
]

# bruitages ponctuels (synthétisés par tools/sfx.py) : (segment, t relatif, type, volume)
SFX = [
    ("o1", 0.3, "tick", 0.5), ("o1", 0.6, "tick", 0.5),
    ("o1", 5.6, "pop", 0.3), ("o1", 6.3, "chime", 0.35), ("o1", 7.0, "pop", 0.3),
    ("o1", 7.6, "chime", 0.35), ("o1", 8.3, "pop", 0.3), ("o1", 9.0, "chime", 0.35),
    ("o1", 10.45, "boing", 0.3),
    ("rw", 0.0, "whoosh", 0.6), ("rw", 0.8, "whoosh", 0.45), ("rw", 1.6, "sparkle", 0.4),   # rembobinage
    ("x2", 0.0, "whoosh", 0.35), ("x4", 0.0, "whoosh", 0.35),
    ("m1", 0.0, "whoosh", 0.4),
    ("b3s", 1.2, "tick", 0.5),                                     # bip du scanner
    ("gO", 1.5, "tick", 0.4), ("gO", 2.6, "chime", 0.3),            # interrupteur, lumières
    ("gA", 2.0, "pop", 0.3),
    ("gB", 0.8, "tick", 0.3), ("gB", 1.6, "tick", 0.3),
    ("g5", 0.2, "sparkle", 0.45),                                  # inauguration
    ("g2", 1.4, "pop", 0.35), ("g2", 2.0, "pop", 0.3), ("g2", 2.6, "pop", 0.3),   # notifications
    ("m3", 0.0, "whoosh", 0.4),
    ("b6", 0.2, "tick", 0.4),
    ("tB", 1.4, "sparkle", 0.35),                                  # salle impeccable
    ("m5", 0.0, "whoosh", 0.4),
    ("q2", 1.6, "chime", 0.45),                                    # le déclic : à son compte
    ("w1", 0.0, "whoosh", 0.4),
    ("tv2", 0.5, "tick", 0.3), ("tv2", 1.5, "tick", 0.3),
    ("tv4", 2.4, "sparkle", 0.35),
    ("p7a", 0.6, "tick", 0.6), ("p7", 0.4, "tick", 0.6),             # déclic photo
    ("cm1", 1.6, "pop", 0.35), ("cm1", 2.1, "pop", 0.3), ("cm1", 2.6, "pop", 0.3),
    ("cm3", 0.1, "chime", 0.5), ("cm3", 0.3, "sparkle", 0.45),       # diplôme
    ("s1", 0.6, "tick", 0.3), ("s1", 2.0, "tick", 0.3),
    ("a1", 0.0, "whoosh", 0.4),
    ("a4", 0.3, "chime", 0.35),                                    # clés
    ("z2", 0.4, "pop", 0.3), ("z2", 1.3, "pop", 0.3), ("z2", 2.2, "pop", 0.3),   # les 3 qualités
    ("z3", 1.4, "sparkle", 0.4),
]
