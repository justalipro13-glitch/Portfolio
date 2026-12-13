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
    # ---------- 1. OUVERTURE ----------
    ("o0", "n/d01.mp4", 0.0, 1.4, {"black": True, "amb": 0.0}),
    # entretien d'embauche : le recruteur pose la question, bulles « boules de voyance » (nez sans anneau)
    ("o1", "n/o1i.mp4", 0.0, 12.2, {"x": "fade", "xd": 0.6, "amb": 0.0}),
    ("o6", "n/d01_nr.mp4", 0.0, 2.6, {"x": "fadewhite", "xd": 0.4, "kb": "in", "speed": 0.6, "flip": True}),

    # ---------- 3. L'ÉCOLE (classe vue de face : tout le monde regarde le tableau) ----------
    ("e1", "n/e1c.mp4", 0.3, 4.0, {"x": "fade", "xd": 0.5, "kb": "in", "amb": 0.5}),
    ("e3", "n/e2.mp4", 0.5, 3.5, {"x": "cut", "kb": "in", "amb": 0.5}),      # par la fenêtre : les oiseaux (plus de cheval)
    ("e4", "n/e1c.mp4", 4.0, 6.5, {"x": "cut", "kb": "out", "amb": 0.5}),
    ("e5", "n/e1.mp4", 12.0, 15.0, {"x": "cut", "amb": 0.8}),

    # ---------- 4. ALORS J'AI ESSAYÉ ----------
    ("x1", "n/r5.mp4", 4.7, 8.2, {"x": "fadewhite", "xd": 0.5, "kb": "in", "amb": 0.4}),
    ("x2", "n/r1b.mp4", 3.0, 6.0, {"x": "slideleft", "xd": 0.35, "kb": "right", "amb": 0.4}),
    ("x3", "n/r1b.mp4", 7.6, 9.6, {"x": "cut", "kb": "out", "amb": 0.4}),
    ("x4", "n/r6.mp4", 0.3, 3.6, {"x": "slideleft", "xd": 0.35, "kb": "in", "amb": 0.4}),
    ("x5", "n/r6.mp4", 10.6, 13.0, {"x": "cut", "kb": "left", "amb": 0.4}),

    # ---------- 4b. DÉMÉNAGEMENT 1 : ORLÉANS (mineure : papa et maman conduisent) ----------
    ("m1", "n/m1g.mp4", 0.2, 2.1, {"x": "fade", "xd": 0.5, "kb": "in", "amb": 0.7}),
    ("m1c", "n/m1g.mp4", 3.1, 5.4, {"x": "cut", "amb": 0.7}),
    ("m2", "n/m1e.mp4", 0.2, 3.0, {"x": "cut", "kb": "in", "amb": 0.7}),
    ("m2b", "n/m1e.mp4", 4.2, 6.0, {"x": "cut", "amb": 0.7}),

    # ---------- 5. ORLÉANS : BTS EN ALTERNANCE + BIOCOOP ----------
    ("b1", "n/b1_nl.mp4", 0.0, 2.55, {"x": "slideleft", "xd": 0.35, "amb": 0.0}),
    ("b2", "n/c1.mp4", 0.0, 3.0, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("b3", "n/bio2.mp4", 0.3, 4.6, {"x": "cut", "amb": 0.5}),                  # sort un produit du carton et le scanne
    ("b3b", "n/bio2.mp4", 5.1, 8.0, {"x": "cut", "amb": 0.5}),                 # coupe du fromage
    ("b3d", "n/c1.mp4", 12.0, 14.0, {"x": "cut", "amb": 0.5}),                # mise en rayon (elle pose les pots)
    ("b4", "n/c2.mp4", 4.2, 6.2, {"x": "wipeleft", "xd": 0.3, "kb": "out", "amb": 0.4}),

    # ---------- 5a. ORLÉANS : FITNESS PARK, 1er club (travaux, réunions, inauguration, fermeture) ----------
    ("g1", "n/f4.mp4", 0.0, 2.2, {"x": "fade", "xd": 0.5, "kb": "in", "amb": 0.4}),
    ("g2", "n/f5_nr.mp4", 0.3, 3.5, {"x": "cut", "amb": 0.4}),               # photos des travaux
    ("g3", "n/f3.mp4", 0.0, 2.6, {"x": "cut", "kb": "in", "amb": 0.4}),       # réunion d'équipe
    ("g4", "n/f3.mp4", 3.4, 5.4, {"x": "cut", "amb": 0.4}),
    ("g5", "n/f4.mp4", 9.0, 11.6, {"x": "fadewhite", "xd": 0.3, "crop": (0, 150, 1344, 618), "amb": 0.5}), # inauguration du club
    ("g6", "n/f5_nr.mp4", 7.3, 9.6, {"x": "cut", "kb": "in", "amb": 0.5}),
    ("g11", "n/f3.mp4", 11.3, 13.6, {"x": "fade", "xd": 0.4, "kb": "out", "amb": 0.4}),   # fermeture du club le soir

    # ---------- 5b. DÉMÉNAGEMENT 2 : TOULOUSE (Clio 2 bleu nuit) ----------
    ("m3", "n/m2b_np.mp4", 0.2, 3.4, {"x": "slideleft", "xd": 0.35, "amb": 0.7}),
    ("m4", "n/m2b_np.mp4", 3.7, 6.4, {"x": "cut", "amb": 0.6}),

    # ---------- 5c. TOULOUSE : FITNESS PARK, 2e club (accueil uniquement) ----------
    ("g7", "n/f1_nr.mp4", 3.5, 5.8, {"x": "slideleft", "xd": 0.35, "amb": 0.4}),   # accueil
    ("b6", "n/b6e.mp4", 0.2, 6.0, {"x": "cut", "amb": 0.0}),                  # accueil : discussion avec un adhérent
    ("g8", "n/f2.mp4", 0.0, 2.2, {"x": "cut", "kb": "in", "amb": 0.4}),       # vente d'un abonnement
    ("g10", "n/f2.mp4", 7.4, 9.4, {"x": "cut", "amb": 0.4}),

    # ---------- 5d. DÉMÉNAGEMENT 3 : AIX ----------
    ("m5", "n/m2b_np.mp4", 7.0, 8.6, {"x": "fade", "xd": 0.6, "kb": "in", "amb": 0.6}),

    # ---------- 7. JUSTALI ----------
    ("j1", "n/j1.mp4", 0.0, 3.0, {"x": "fade", "xd": 0.5, "amb": 0.0}),
    ("j2", "n/k1.mp4", 3.1, 5.9, {"x": "cut", "kb": "in", "amb": 0.3}),
    ("j3", "n/k1.mp4", 5.6, 8.6, {"x": "cut", "amb": 0.0}),                  # tournage avec l'anneau lumineux
    ("j4", "n/j1.mp4", 8.3, 11.0, {"x": "cut", "amb": 0.0}),                 # photos étalées au sol, elle recommence
    ("j6", "n/k1.mp4", 9.2, 11.6, {"x": "cut", "kb": "in", "amb": 0.3}),     # planning de publications
    ("j8", "n/j1_nl.mp4", 12.0, 15.0, {"x": "cut", "kb": "in", "amb": 0.0}),

    # ---------- 7b. ALI TRAVEL : l'envie de voyager devient une idée ----------
    ("w1", "n/a1.mp4", 3.4, 6.8, {"x": "fadewhite", "xd": 0.4, "kb": "in", "amb": 0.3}),
    ("w2", "n/a1.mp4", 7.3, 9.8, {"x": "cut", "amb": 0.3}),
    ("w3", "n/a1.mp4", 11.0, 13.8, {"x": "cut", "kb": "in", "amb": 0.3}),

    # ---------- 6. LES OLIVES PUIS L'AUTOMOBILE (TransakAuto) ----------
    ("a0", "n/a0d.mp4", 0.6, 5.8, {"x": "fade", "xd": 0.5, "amb": 0.0}),   # marché : une cliente goûte les olives
    ("a1", "n/t1.mp4", 4.1, 7.8, {"x": "slideleft", "xd": 0.3, "kb": "in", "amb": 0.35}),   # prospection au téléphone
    ("a2", "n/t1.mp4", 9.3, 12.9, {"x": "cut", "kb": "in", "amb": 0.35}),    # estimation avec le vendeur
    ("a3", "n/a3d.mp4", 0.0, 2.9, {"x": "cut", "amb": 0.0}),
    ("a3b", "n/a3d.mp4", 3.0, 6.2, {"x": "cut", "kb": "in", "amb": 0.0}),
    ("a6", "n/t2.mp4", 0.0, 2.2, {"x": "cut", "amb": 0.35}),                 # mandat : les photos
    ("a6b", "n/t3.mp4", 11.0, 13.2, {"x": "cut", "kb": "in", "amb": 0.35}),
    ("a8", "n/t2.mp4", 4.0, 7.2, {"x": "cut", "amb": 0.35}),                 # l'essai avec un couple
    ("a9", "n/t2.mp4", 9.0, 11.6, {"x": "cut", "kb": "in", "amb": 0.35}),    # signature
    ("a4", "c/s4.mp4", 9.3, 12.6, {"x": "cut", "kb": "in"}),                 # remise des clés et des papiers

    # ---------- 8. PASSIONS ----------
    ("p1", "n/v3.mp4", 0.3, 1.6, {"x": "fadewhite", "xd": 0.35, "kb": "in", "amb": 0.4}),
    ("p2", "n/v3.mp4", 2.4, 3.7, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("p3", "n/v2.mp4", 0.6, 1.8, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("p4", "n/v1.mp4", 6.6, 7.8, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("p5", "n/v3.mp4", 6.3, 7.6, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("p5b", "n/v3.mp4", 8.5, 9.8, {"x": "cut", "kb": "out", "amb": 0.4}),
    ("p6", "n/p1.mp4", 0.0, 3.4, {"x": "cut", "amb": 0.0, "flip": True}),
    ("p7a", "c/s7.mp4", 0.0, 1.6, {"x": "cut", "kb": "in"}),                 # modèle photo en studio
    ("p7", "c/s7.mp4", 3.5, 5.0, {"x": "cut", "kb": "in"}),
    ("h8", "n/h1.mp4", 10.5, 13.0, {"x": "fade", "xd": 0.4, "kb": "out", "amb": 0.0}),
    ("p9", "n/p1.mp4", 11.4, 14.6, {"x": "cut", "amb": 0.9}),

    # ---------- 9. FIN ----------
    ("z1", "n/z2.mp4", 0.0, 4.0, {"x": "fade", "xd": 0.8, "amb": 0.0}),
    ("z2", "n/z2.mp4", 4.0, 8.0, {"x": "cut", "kb": "in", "amb": 0.0}),
    ("z3", "n/z3.mp4", 0.0, 4.0, {"x": "cut", "amb": 0.0}),
    ("z4", "n/z3.mp4", 4.0, 8.0, {"x": "cut", "kb": "out", "amb": 0.5}),
]

END_HOLD = 4.5
END_FREEZE = True        # la dernière image reste figée sous la carte de fin

# Voix off : (segment, t relatif, plan source, début, fin, gain, texte des sous-titres)
_V = [
    # dialogue direct entre les personnages (son du plan lui-même, renforcé pour baisser la musique)
    ("o1", 0.1, "d/M1.wav", 0, 2.95, 1.0, "— Alors… qu'est-ce que vous faites dans la vie ?"),
    ("o1", 3.15, "d/A1.wav", 0, 1.98, 1.0, "— Euh… honnêtement ?"),
    ("o1", 10.95, "d/A2.wav", 0, 1.12, 1.0, "— Ça dépend du jour !"),
    ("e1", 0.6, "n/e1.mp4", 0.2, 3.45, 1.0, "L'école et moi… c'était pas vraiment une grande histoire d'amour."),
    ("e3", 0.6, "n/e1.mp4", 7.0, 8.65, 1.0, "Moi, j'avais besoin de faire les choses."),
    ("e4", 0.2, "n/e1.mp4", 9.2, 11.45, 1.0, "De les essayer. Pour comprendre."),
    ("x1", 0.3, "n/p1.mp4", 0.2, 3.7, 1.0, "Alors j'ai essayé. Un stage chez un véto…"),
    ("x2", 0.75, "n/p1.mp4", 4.35, 5.65, 1.0, "le camping de mes parents…"),
    ("x4", 0.3, "n/p1.mp4", 6.8, 7.8, 1.0, "du baby-sitting…"),
    ("x5", 0.1, "n/p1.mp4", 9.1, 10.8, 1.0, "J'apprenais à chaque fois."),
    ("b6", 0.6, "d/Y1.wav", 0, 1.87, 1.0, "— Salut Alicia ! Ça va ?"),
    ("b6", 2.95, "d/A3.wav", 0, 2.72, 1.0, "— Super, et toi ? Bonne séance !"),
    ("a0", 0.5, "d/F1.wav", 0, 1.12, 1.0, "— Je peux goûter ?"),
    ("a0", 1.8, "d/A4.wav", 0, 1.98, 1.0, "— Bien sûr ! Goûtez celles-là."),
    ("a3", 0.6, "d/M2.wav", 0, 1.22, 1.0, "— Vous me la reprenez combien ?"),
    ("a3b", 0.45, "d/A5.wav", 0, 2.18, 1.0, "— Je regarde ça… et je vous fais une offre."),
    ("b1", 0.4, "n/b1.mp4", 0.15, 1.95, 1.0, "Puis un BTS en alternance."),
    ("b2", 0.3, "n/b1.mp4", 3.1, 5.65, 1.0, "Les cours… et le terrain."),
    ("a1", 0.4, "n/a1n.mp4", 0.15, 1.45, 1.0, "Ensuite, l'automobile."),
    ("a2", 0.3, "n/a1n.mp4", 1.85, 4.35, 1.0, "Estimer, négocier, gérer mes dossiers…"),
    ("a4", 0.3, "n/a1n.mp4", 4.95, 7.6, 1.0, "En autonomie. Et j'ai adoré ça."),
    ("j1", 0.4, "n/j1.mp4", 1.0, 2.45, 1.0, "Alors j'ai lancé JustAli."),
    ("j3", 0.3, "n/j1.mp4", 2.9, 4.4, 1.0, "J'imagine, je teste…"),
    ("j4", 0.2, "n/j1.mp4", 6.0, 8.35, 1.0, "je rate… je recommence."),
    ("w1", 0.5, "d/T1.wav", 0, 4.7, 1.0, "Et comme j'adore voyager… j'ai créé Ali Travel."),
    ("z1", 0.5, "n/z1.mp4", 0.8, 3.25, 1.0, "Je sais pas encore exactement où je serai demain."),
    ("z2", 0.2, "n/z1.mp4", 3.8, 7.85, 1.0, "Mais je sais que j'ai envie d'apprendre… de créer…"),
    ("z3", 0.4, "n/z1.mp4", 8.9, 11.1, 1.0, "et de construire quelque chose qui m'appartient."),
]
VOICES = [v[:6] for v in _V]
# écho du rire de la petite Alicia sur le galop (pas de sous-titre)

TEXTS = [(sg, t, t + (b - a), "sub", txt, {}) for (sg, t, f, a, b, g, txt) in _V]
TEXTS += [
    ("o6", 0.5, 3.3, "script", "Alicia", {}),
    ("m2", 0.4, 2.6, "age", "Orléans", {}),
    ("m4", 0.2, 2.4, "age", "Toulouse", {}),
    ("m5", 0.3, 1.7, "age", "Aix-en-Provence", {}),
    ("w3", 0.3, 2.4, "script", "Ali Travel", {}),
    ("z4", 2.6, None, "card", "Plusieurs expériences. Plusieurs univers.<br>Une seule envie : continuer à évoluer.",
     {"q": "Et la suite, on l'écrit ensemble ?", "m": "justali.pro13@gmail.com"}),
]

# bruitages ponctuels (synthétisés par tools/sfx.py) : (segment, t relatif, type, volume)
SFX = [
    ("o1", 0.3, "tick", 0.5), ("o1", 0.6, "tick", 0.5),             # stylo tapoté sur la feuille
    ("o1", 5.6, "pop", 0.3), ("o1", 6.3, "chime", 0.35), ("o1", 7.0, "pop", 0.3),
    ("o1", 7.6, "chime", 0.35), ("o1", 8.3, "pop", 0.3), ("o1", 9.0, "chime", 0.35),   # boules de voyance
    ("o1", 10.45, "boing", 0.35),                                     # lunettes du recruteur
    ("b6", 0.2, "tick", 0.4),                                        # tourniquet de l'entrée
    ("a0", 2.6, "tick", 0.3),                                        # cuillère dans le bol
]
