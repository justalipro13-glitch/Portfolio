# Court-métrage animé « Alicia » — montage d'après dessin-anime/scenario-integral.md
# Segment : (id, fichier, début, fin, options)  — 'c/' = clips (anciens plans), 'n/' = clips2
# options : x / xd = transition avant, kb = mouvement de caméra, amb = volume de l'ambiance d'origine,
#           speed = vitesse (<1 = ralenti), black = image noire, memo = teinte souvenir, blur = zones floutées (x, y, l, h)

OUTNAME = 'Alicia-film-anime'
MUSIC = 'score.wav'
MUSVOL = 0.62

BOARD1 = [(0, 0, 560, 200)]                 # tableau de la classe (lettres parasites)
BOARD2 = [(0, 120, 300, 300)]
LAPTOP_B1 = [(120, 60, 260, 200)]           # logo d'ordinateur
LAPTOP_J1 = [(560, 380, 260, 220)]
CAR_A1 = [(560, 560, 240, 120)]
GATE = [(960, 270, 384, 110)]              # panneau du portail (faux texte)
M2_START = [(620, 435, 110, 80)]   # enseigne + plaque
M2_ROAD = [(610, 380, 130, 150)]
M2_END = [(630, 455, 110, 80)]             # plaque + logo de la petite voiture             # logo de voiture sur le capot

SEGMENTS = [
    # ---------- 1. OUVERTURE ----------
    ("o0", "n/d01.mp4", 0.0, 2.6, {"black": True, "amb": 0.0}),
    ("o1", "c/s8.mp4", 0.0, 4.4, {"x": "fade", "xd": 0.6, "kb": "out"}),
    ("o2", "n/k1.mp4", 6.6, 7.6, {"x": "cut", "kb": "punch", "amb": 0.3}),
    ("o3", "n/t3.mp4", 8.0, 9.0, {"x": "cut", "kb": "punch", "amb": 0.3}),
    ("o4", "c/s7.mp4", 4.0, 5.0, {"x": "cut", "kb": "punch"}),
    ("o5", "n/v3.mp4", 4.5, 5.5, {"x": "cut", "kb": "punch", "amb": 0.3}),
    ("o6", "n/d01.mp4", 0.0, 2.6, {"x": "fadewhite", "xd": 0.4, "kb": "in", "speed": 0.6, "flip": True}),

    # ---------- 2. LES CHEVAUX ----------
    ("h0", "n/h1.mp4", 1.0, 3.2, {"x": "fade", "xd": 0.5, "kb": "in"}),
    ("h1", "n/h1.mp4", 4.5, 7.0, {"x": "cut", "kb": "right"}),
    ("h2", "n/h1.mp4", 7.5, 9.8, {"x": "cut"}),
    ("h3", "n/h2.mp4", 0.5, 3.5, {"x": "circleopen", "xd": 0.9, "memo": True, "amb": 0.5}),
    ("h4", "n/h2.mp4", 5.0, 8.0, {"x": "cut", "memo": True, "kb": "in", "amb": 0.5}),
    ("h5", "n/h2.mp4", 11.2, 13.7, {"x": "cut", "memo": True, "amb": 0.6}),
    ("h6", "n/h2.mp4", 8.2, 9.8, {"x": "cut", "memo": True, "amb": 0.5}),
    ("h7", "n/h1.mp4", 8.2, 9.6, {"x": "fade", "xd": 0.8}),
    ("h8", "n/h1.mp4", 10.5, 14.6, {"x": "cut", "kb": "out"}),

    # ---------- 3. L'ÉCOLE ----------
    ("e1", "n/e1.mp4", 0.0, 4.0, {"x": "cut", "blur": BOARD1, "amb": 0.0}),
    ("e2", "n/e1.mp4", 4.0, 6.5, {"x": "cut", "blur": BOARD2, "amb": 0.0}),
    ("e3", "n/e2.mp4", 0.5, 3.5, {"x": "cut", "kb": "in", "amb": 0.5}),
    ("e4", "n/e1.mp4", 9.5, 12.0, {"x": "cut", "amb": 0.0}),
    ("e5", "n/e1.mp4", 12.0, 15.0, {"x": "cut", "amb": 0.8}),

    # ---------- 4. ALORS J'AI ESSAYÉ ----------
    ("x1", "n/r5.mp4", 4.7, 8.2, {"x": "fadewhite", "xd": 0.5, "kb": "in", "amb": 0.4}),
    ("x2", "n/r1b.mp4", 3.0, 6.0, {"x": "slideleft", "xd": 0.35, "kb": "right", "amb": 0.4}),
    ("x3", "n/r1b.mp4", 7.6, 9.6, {"x": "cut", "kb": "out", "amb": 0.4}),
    ("x4", "n/r6.mp4", 0.3, 3.6, {"x": "slideleft", "xd": 0.35, "kb": "in", "amb": 0.4, "blur": GATE}),
    ("x5", "n/r6.mp4", 10.6, 13.0, {"x": "cut", "kb": "left", "amb": 0.4}),

    # ---------- 4b. DÉMÉNAGEMENT 1 : ORLÉANS (mineure : papa et maman conduisent) ----------
    ("m1", "n/m1b.mp4", 0.2, 3.0, {"x": "fade", "xd": 0.5, "kb": "right", "amb": 0.7}),
    ("m1c", "n/m1b.mp4", 3.1, 5.3, {"x": "cut", "amb": 0.7}),
    ("m2", "n/m1b.mp4", 5.6, 7.9, {"x": "cut", "kb": "in", "amb": 0.7}),

    # ---------- 5. LES COURS… ET LE TERRAIN ----------
    ("b1", "n/b1.mp4", 0.0, 2.8, {"x": "slideleft", "xd": 0.35, "blur": LAPTOP_B1, "amb": 0.0}),
    ("b2", "n/b1.mp4", 2.8, 5.6, {"x": "cut", "amb": 0.0}),
    ("b3", "n/c3.mp4", 0.2, 2.0, {"x": "cut", "amb": 0.5}),
    ("b3b", "n/c3.mp4", 3.2, 5.0, {"x": "cut", "crop": (0, 110, 1344, 658), "amb": 0.5, "flip": True}),
    ("b3c", "n/c1.mp4", 0.3, 2.3, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("b3d", "n/c3.mp4", 6.2, 7.8, {"x": "cut", "amb": 0.5}),
    ("b4", "n/c2.mp4", 4.2, 6.2, {"x": "wipeleft", "xd": 0.3, "kb": "out", "amb": 0.4}),
    ("b5", "n/b1.mp4", 5.6, 8.4, {"x": "wipeleft", "xd": 0.3, "amb": 0.6}),
    ("b6", "n/f1.mp4", 12.0, 15.0, {"x": "slideleft", "xd": 0.35, "kb": "in", "amb": 0.4, "flip": True}),
    ("b8", "n/b1.mp4", 8.4, 12.0, {"x": "cut", "amb": 0.0}),
    ("b9", "n/f5.mp4", 11.5, 13.5, {"x": "cut", "kb": "in", "amb": 0.4, "flip": True}),

    # ---------- 5b. DÉMÉNAGEMENTS 2 ET 3 : TOULOUSE, PUIS AIX (Clio 2 bleu nuit) ----------
    ("m3", "n/m2b.mp4", 0.2, 3.4, {"x": "slideleft", "xd": 0.35, "blur": M2_START, "amb": 0.7}),
    ("m4", "n/m2b.mp4", 3.7, 6.4, {"x": "cut", "amb": 0.6, "blur": M2_ROAD}),
    ("m5", "n/m2b.mp4", 7.0, 8.6, {"x": "fade", "xd": 0.6, "kb": "in", "blur": M2_END, "amb": 0.6}),

    # ---------- 7. JUSTALI ----------
    ("j1", "n/j1.mp4", 0.0, 3.0, {"x": "fade", "xd": 0.5, "amb": 0.0}),
    ("j2", "n/k1.mp4", 3.1, 5.9, {"x": "cut", "kb": "in", "amb": 0.3}),
    ("j3", "n/j1.mp4", 3.0, 6.0, {"x": "cut", "amb": 0.0, "flip": True}),
    ("j4", "n/j1.mp4", 6.0, 9.0, {"x": "cut", "amb": 0.0}),
    ("j5", "n/k3.mp4", 1.0, 4.2, {"x": "fadewhite", "xd": 0.3, "kb": "in", "amb": 0.5, "flip": True}),
    ("j6", "n/k3.mp4", 5.8, 8.4, {"x": "cut", "kb": "out", "amb": 0.5}),
    ("j7", "n/j1.mp4", 9.0, 12.0, {"x": "cut", "amb": 0.0}),
    ("j8", "n/j1.mp4", 12.0, 15.0, {"x": "cut", "kb": "in", "blur": LAPTOP_J1, "amb": 0.0}),

    # ---------- 6. L'AUTOMOBILE ----------
    ("a0", "n/mk1.mp4", 4.0, 6.5, {"x": "fade", "xd": 0.5, "kb": "out", "amb": 0.5}),
    ("a1", "n/t1.mp4", 4.1, 7.8, {"x": "slideleft", "xd": 0.3, "kb": "in", "amb": 0.35}),
    ("a2", "n/t3.mp4", 7.5, 11.0, {"x": "cut", "kb": "right", "amb": 0.35}),
    ("a4", "c/s4.mp4", 9.3, 12.6, {"x": "cut", "kb": "in"}),
    ("a5", "n/a1n.mp4", 0.0, 3.0, {"x": "fadeblack", "xd": 0.6, "blur": CAR_A1, "amb": 0.0}),
    ("a7", "n/a1n.mp4", 8.5, 11.8, {"x": "cut", "kb": "in", "amb": 0.0}),

    # ---------- 8. PASSIONS ----------
    ("p1", "n/v3.mp4", 0.3, 1.6, {"x": "fadewhite", "xd": 0.35, "kb": "in", "amb": 0.4}),
    ("p2", "n/v3.mp4", 2.4, 3.7, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("p3", "n/v2.mp4", 0.6, 1.8, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("p4", "n/v1.mp4", 6.6, 7.8, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("p5", "n/v3.mp4", 6.3, 7.6, {"x": "cut", "kb": "in", "amb": 0.4}),
    ("p5b", "n/v3.mp4", 8.5, 9.8, {"x": "cut", "kb": "out", "amb": 0.4}),
    ("p6", "n/p1.mp4", 0.0, 4.0, {"x": "cut", "amb": 0.0, "flip": True}),
    ("p7", "c/s7.mp4", 3.5, 5.5, {"x": "cut", "kb": "in"}),
    ("p8", "n/p1.mp4", 4.0, 7.2, {"x": "cut", "amb": 0.0}),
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
    ("o1", 0.5, "n/h1.mp4", 0.72, 2.72, 1.0, "On me demande souvent ce que je fais dans la vie."),
    ("o2", 0.3, "n/j1.mp4", 9.4, 11.45, 1.0, "Honnêtement ? Ça dépend du jour."),
    ("h0", 0.4, "n/h1.mp4", 4.2, 5.95, 1.0, "Il y a des choses qui ne changent pas vraiment."),
    ("h2", 0.3, "n/h1.mp4", 7.7, 8.75, 1.0, "Moi, c'est les chevaux."),
    ("h4", 0.5, "n/h1.mp4", 10.25, 11.5, 1.0, "J'ai commencé à trois ans."),
    ("h8", 0.5, "n/h1.mp4", 12.65, 14.4, 1.0, "Et à vingt-deux ans… je suis toujours là."),
    ("e1", 0.6, "n/e1.mp4", 0.2, 3.45, 1.0, "L'école et moi… c'était pas vraiment une grande histoire d'amour."),
    ("e3", 0.6, "n/e1.mp4", 7.0, 8.65, 1.0, "Moi, j'avais besoin de faire les choses."),
    ("e4", 0.2, "n/e1.mp4", 9.2, 11.45, 1.0, "De les essayer. Pour comprendre."),
    ("x1", 0.3, "n/p1.mp4", 0.2, 3.7, 1.0, "Alors j'ai essayé. Un stage chez un véto…"),
    ("x2", 0.75, "n/p1.mp4", 4.35, 5.65, 1.0, "le camping de mes parents…"),
    ("x4", 0.3, "n/p1.mp4", 6.8, 7.8, 1.0, "du baby-sitting…"),
    ("x5", 0.1, "n/p1.mp4", 9.1, 10.8, 1.0, "J'apprenais à chaque fois."),
    ("b1", 0.4, "n/b1.mp4", 0.15, 1.95, 1.0, "Puis un BTS en alternance."),
    ("b2", 0.3, "n/b1.mp4", 3.1, 5.65, 1.0, "Les cours… et le terrain."),
    ("b8", 0.2, "n/b1.mp4", 8.85, 11.5, 1.0, "Et chez Fitness Park, on m'a confié les réseaux sociaux."),
    ("a1", 0.4, "n/a1n.mp4", 0.15, 1.45, 1.0, "Ensuite, l'automobile."),
    ("a2", 0.3, "n/a1n.mp4", 1.85, 4.35, 1.0, "Estimer, négocier, gérer mes dossiers…"),
    ("a4", 0.3, "n/a1n.mp4", 4.95, 7.6, 1.0, "En autonomie. Et j'ai adoré ça."),
    ("j1", 0.4, "n/j1.mp4", 1.0, 2.45, 1.0, "Alors j'ai lancé JustAli."),
    ("j3", 0.3, "n/j1.mp4", 2.9, 4.4, 1.0, "J'imagine, je teste…"),
    ("j4", 0.2, "n/j1.mp4", 6.0, 8.35, 1.0, "je rate… je recommence."),
    ("z1", 0.5, "n/z1.mp4", 0.8, 3.25, 1.0, "Je sais pas encore exactement où je serai demain."),
    ("z2", 0.2, "n/z1.mp4", 3.8, 7.85, 1.0, "Mais je sais que j'ai envie d'apprendre… de créer…"),
    ("z3", 0.4, "n/z1.mp4", 8.9, 11.1, 1.0, "et de construire quelque chose qui m'appartient."),
]
VOICES = [v[:6] for v in _V]
# écho du rire de la petite Alicia sur le galop (pas de sous-titre)
VOICES.append(("p9", 1.0, "n/h2.mp4", 11.6, 13.6, 0.45))

TEXTS = [(sg, t, t + (b - a), "sub", txt, {}) for (sg, t, f, a, b, g, txt) in _V]
TEXTS += [
    ("o6", 0.9, 5.6, "script", "Alicia", {}),
    ("h3", 0.6, 3.6, "age", "3 ans", {}),
    ("h8", 0.3, 3.4, "age", "22 ans", {}),
    ("m2", 0.4, 2.6, "age", "Orléans", {}),
    ("m4", 0.2, 2.4, "age", "Toulouse", {}),
    ("m5", 0.3, 1.7, "age", "Aix-en-Provence", {}),
    ("z4", 2.6, None, "card", "Plusieurs expériences. Plusieurs univers.<br>Une seule envie : continuer à évoluer.",
     {"q": "Et la suite, on l'écrit ensemble ?", "m": "justali.pro13@gmail.com"}),
]
