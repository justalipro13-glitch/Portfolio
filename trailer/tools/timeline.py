# Découpage du montage : séquences, coupes, textes à l'écran.
# Les temps des textes sont relatifs au début de chaque séquence (avant coupe de tête).
XF = 0.6          # durée des fondus entre séquences
END_HOLD = 2.5    # noir final prolongé après la séquence 8

CLIPS = [
    # fichier, début, fin
    ("s1.mp4", 0.0, 12.25),
    ("s2.mp4", 0.6, 12.25),
    ("s3.mp4", 0.0, 12.25),
    ("s4.mp4", 0.0, 13.66),
    ("s5.mp4", 0.0, 13.8),
    ("s6.mp4", 0.0, 14.2),
    ("s7.mp4", 0.0, 13.0),
    ("s8.mp4", 0.0, None),
]

# (séquence, début, fin, type, texte, options)
TEXTS = [
    (1, 0.6, 3.0, "line", "Une personnalité. Mille possibilités.", {}),
    (1, 4.6, 8.0, "title", "ALICIA", {}),
    (1, 8.6, 12.0, "line", "Curieuse par nature. Ambitieuse par choix.", {}),

    (2, 1.0, 3.2, "word", "ADAPTABILITÉ", {"pos": "high"}),
    (2, 3.6, 6.0, "word", "RELATIONNEL", {"pos": "high"}),
    (2, 6.3, 8.7, "word", "RESPONSABILITÉ", {"pos": "high"}),
    (2, 9.2, 12.0, "word", "POLYVALENCE", {"pos": "low"}),

    (3, 0.4, 3.0, "tag", "Fitness Park", {"cap": "Chapitre I"}),
    (3, 3.2, 5.6, "word", "CONTACT HUMAIN", {"pos": "high"}),
    (3, 5.9, 7.6, "word", "SERVICE", {"pos": "high"}),
    (3, 7.6, 9.4, "word", "COMMUNICATION", {"pos": "low"}),
    (3, 9.6, 12.2, "word", "ESPRIT D'ÉQUIPE", {"pos": "high"}),

    (4, 0.8, 3.0, "tag", "L'univers automobile", {"cap": "Chapitre II"}),
    (4, 3.2, 5.6, "word", "NÉGOCIATION", {"pos": "high"}),
    (4, 6.0, 8.2, "word", "AUTONOMIE", {"pos": "low"}),
    (4, 8.4, 10.0, "word", "DÉVELOPPEMENT COMMERCIAL", {"pos": "high", "small": True}),
    (4, 10.2, 13.6, "line", "… et les exigences du commerce.", {}),

    (5, 0.4, 3.6, "tag", "JUSTALI", {"cap": "Chapitre III"}),
    (5, 4.4, 6.4, "word", "CRÉATIVITÉ", {"pos": "high"}),
    (5, 6.4, 8.4, "word", "INITIATIVE", {"pos": "high"}),
    (5, 8.6, 11.0, "tag", "Ali Travel", {"cap": "Et puis…"}),
    (5, 11.2, 13.8, "word", "VISION", {"pos": "low"}),

    (6, 0.5, 3.2, "word", "CURIOSITÉ", {"pos": "high"}),
    (6, 3.6, 6.4, "word", "AUDACE", {"pos": "low"}),
    (6, 6.7, 9.4, "word", "OUVERTURE D'ESPRIT", {"pos": "high"}),
    (6, 9.7, 11.8, "word", "DÉCOUVERTE", {"pos": "high"}),
    (6, 11.9, 14.2, "word", "INTERNATIONAL", {"pos": "low"}),

    (7, 0.3, 3.4, "word", "SENSIBILITÉ ARTISTIQUE", {"pos": "low", "small": True}),
    (7, 3.6, 6.8, "word", "EXPRESSION", {"pos": "low"}),
    (7, 7.4, 10.0, "word", "PASSION", {"pos": "high"}),
    (7, 10.2, 13.0, "word", "DISCIPLINE", {"pos": "high"}),

    (8, 0.2, 0.95, "word", "POLYVALENTE", {"pos": "mid", "fast": True}),
    (8, 0.95, 1.7, "word", "CRÉATIVE", {"pos": "mid", "fast": True}),
    (8, 1.7, 2.45, "word", "ENTREPRENANTE", {"pos": "mid", "fast": True}),
    (8, 2.45, 3.2, "word", "CURIEUSE", {"pos": "mid", "fast": True}),
    (8, 3.2, 4.2, "word", "DÉTERMINÉE", {"pos": "mid", "fast": True}),
    (8, 4.4, 8.2, "quote", "Je n'ai pas suivi un seul chemin.|J'ai construit le mien.", {}),
    (8, 11.4, None, "end", "ALICIA", {}),
]
