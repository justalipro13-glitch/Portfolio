# Découpage du court-métrage (version longue).
# Segment : (id, fichier, début, fin, options)
#   options : x = transition AVANT ce segment ('cut', 'fade', 'fadeblack', 'fadewhite', 'slideleft', 'wipeleft', 'circleopen')
#             xd = durée de la transition, crop = (x, y, l, h) en pixels de la source 1344x768,
#             amb = volume de l'ambiance d'origine (0 = muet ; les anciens plans s1..s8 contiennent l'ancienne voix -> 0)
# Les dossiers : 'c/' = clips (anciens plans), 'n/' = clips2 (nouveaux plans).

TOP = (0, 120, 1344, 648)      # recadrage qui retire le haut (enseignes aux lettres parasites)
LEFT = (0, 60, 1180, 664)      # recadrage qui retire la droite

SEGMENTS = [
    # ---------- ACCROCHE : flashs de tous les univers ----------
    ("h01", "n/f5.mp4", 12.6, 13.3, {"x": "cut"}),
    ("h02", "c/s4.mp4", 11.4, 12.1, {"x": "cut"}),
    ("h03", "n/a2.mp4", 1.0, 1.7, {"x": "cut"}),
    ("h04", "n/m1.mp4", 7.0, 7.7, {"x": "cut"}),
    ("h05", "n/mk1.mp4", 9.0, 9.7, {"x": "cut"}),
    ("h06", "n/a3.mp4", 6.5, 7.2, {"x": "cut"}),
    ("h07", "n/k1.mp4", 6.6, 7.3, {"x": "cut"}),
    ("h08", "c/s7.mp4", 8.0, 8.7, {"x": "cut"}),
    ("h09", "n/c2.mp4", 9.2, 9.9, {"x": "cut"}),
    ("h10", "n/v1.mp4", 1.0, 1.7, {"x": "cut"}),
    ("h11", "n/f1.mp4", 13.0, 13.8, {"x": "cut"}),
    ("h12", "n/p2.mp4", 7.0, 7.7, {"x": "cut"}),
    ("h13", "n/a1.mp4", 12.6, 13.6, {"x": "cut"}),
    ("h14", "n/k2.mp4", 10.6, 14.6, {"x": "fadewhite", "xd": 0.4, "amb": 0.5}),

    # ---------- OUVERTURE ----------
    ("o1", "c/s1.mp4", 0.0, 12.25, {"x": "fadeblack", "xd": 0.8}),

    # ---------- I. LES RACINES ----------
    ("r1", "n/r1b.mp4", 0.0, 3.0, {"x": "fadeblack", "xd": 0.8, "crop": TOP, "amb": 0.5}),
    ("r1b", "n/r1b.mp4", 3.0, 15.0, {"x": "cut", "amb": 0.5}),
    ("r2", "n/r2.mp4", 0.0, 15.0, {"x": "fade", "amb": 0.5}),
    ("r3", "n/r3.mp4", 0.3, 15.0, {"x": "fade", "amb": 0.5}),
    ("r4", "n/r4.mp4", 4.2, 15.0, {"x": "fade", "amb": 0.4}),

    # ---------- II. COMMERCE ET SERVICE ----------
    ("c1", "n/c1.mp4", 0.0, 15.0, {"x": "slideleft", "amb": 0.5}),
    ("c2", "n/c2.mp4", 0.0, 15.0, {"x": "fadeblack", "amb": 0.5}),

    # ---------- III. FITNESS PARK ----------
    ("f1", "n/f1.mp4", 0.0, 15.0, {"x": "fadeblack", "amb": 0.5}),
    ("f0", "c/s3.mp4", 3.2, 6.6, {"x": "cut"}),
    ("f3", "n/f3.mp4", 0.0, 9.0, {"x": "fade", "amb": 0.5}),
    ("f3b", "n/f3.mp4", 12.0, 15.0, {"x": "fade", "xd": 0.4, "amb": 0.5}),
    ("f5", "n/f5.mp4", 0.0, 15.0, {"x": "fade", "amb": 0.5}),

    # ---------- IV. LES MARCHÉS ----------
    ("mk", "n/mk1.mp4", 0.0, 15.0, {"x": "slideleft", "amb": 0.55}),

    # ---------- V. TRANSAKAUTO ----------
    ("t1", "n/t1.mp4", 4.0, 15.0, {"x": "fadeblack", "amb": 0.5}),
    ("t3", "n/t3.mp4", 7.0, 15.0, {"x": "fade", "amb": 0.5}),
    ("t2", "n/t2.mp4", 3.0, 15.0, {"x": "fade", "amb": 0.5}),
    ("t4", "c/s4.mp4", 2.0, 13.6, {"x": "fade"}),

    # ---------- VI. COMMUNICATION ----------
    ("k1", "n/k1.mp4", 0.0, 15.0, {"x": "fadewhite", "amb": 0.5}),

    # ---------- VII. MES VOYAGES + ALI TRAVEL ----------
    ("v1", "n/v1.mp4", 0.0, 15.0, {"x": "fadeblack", "amb": 0.45}),
    ("v2", "n/v2.mp4", 0.0, 15.0, {"x": "cut", "amb": 0.45}),
    ("v3", "n/a2.mp4", 5.0, 15.0, {"x": "cut", "amb": 0.45}),
    ("v4", "n/a3.mp4", 5.0, 10.0, {"x": "cut", "amb": 0.45}),
    ("a1", "n/a1.mp4", 0.0, 15.0, {"x": "fadewhite", "amb": 0.5}),
    ("a2", "n/a2.mp4", 0.0, 5.0, {"x": "fade", "amb": 0.45}),

    # ---------- VIII. MODÈLE PHOTO ----------
    ("m1", "n/m1.mp4", 0.0, 15.0, {"x": "fadeblack", "amb": 0.5}),
    ("m2", "c/s7.mp4", 3.0, 7.0, {"x": "fade"}),

    # ---------- IX. PASSIONS (montage rapide) ----------
    ("p1", "n/p1.mp4", 0.0, 15.0, {"x": "fadewhite", "amb": 0.45}),
    ("p2", "n/p2.mp4", 0.0, 15.0, {"x": "cut", "amb": 0.45}),
    ("ph", "c/s7.mp4", 7.4, 9.8, {"x": "cut"}),

    # ---------- X. CONCLUSION ----------
    ("z2", "c/s8.mp4", 0.0, 15.0, {"x": "fadeblack", "xd": 1.0}),
]

END_HOLD = 4.0

# Textes : (segment, début relatif, fin relative, type, texte, options)
TEXTS = [
    # Accroche
    ("h01", 0.0, 0.7, "word", "ACCUEILLIR", {"pos": "mid", "fast": True}),
    ("h02", 0.0, 0.7, "word", "VENDRE", {"pos": "mid", "fast": True}),
    ("h03", 0.0, 0.7, "word", "VOYAGER", {"pos": "mid", "fast": True}),
    ("h04", 0.0, 0.7, "word", "POSER", {"pos": "mid", "fast": True}),
    ("h05", 0.0, 0.7, "word", "CONVAINCRE", {"pos": "mid", "fast": True}),
    ("h06", 0.0, 0.7, "word", "DÉCOUVRIR", {"pos": "mid", "fast": True}),
    ("h07", 0.0, 0.7, "word", "CRÉER", {"pos": "mid", "fast": True}),
    ("h08", 0.0, 0.7, "word", "OSER", {"pos": "mid", "fast": True}),
    ("h09", 0.0, 0.7, "word", "SERVIR", {"pos": "mid", "fast": True}),
    ("h10", 0.0, 0.7, "word", "EXPLORER", {"pos": "mid", "fast": True}),
    ("h11", 0.0, 0.8, "word", "S'ADAPTER", {"pos": "mid", "fast": True}),
    ("h12", 0.0, 0.7, "word", "TOUT ESSAYER", {"pos": "mid", "fast": True}),
    ("h13", 0.0, 1.0, "word", "ORGANISER", {"pos": "mid", "fast": True}),
    ("h14", 0.2, 3.0, "line", "Une seule personne derrière tout ça.", {}),
    ("o1", 0.6, 3.6, "line", "Une personnalité. Mille possibilités.", {}),
    ("o1", 4.4, 8.4, "title", "ALICIA", {}),
    ("o1", 8.8, 12.0, "line", "Voici mon histoire.", {}),

    # I
    ("r1", 0.3, 3.0, "tag", "Les racines", {"cap": "Chapitre I"}),
    ("r1b", 0.4, 5.0, "label", "Camping Paradis Nature", {"d": "Entreprise familiale · La Chapelle-d'Angillon · 2019-2021"}),
    ("r2", 0.8, 5.0, "label", "Garde d'enfants", {"d": "Une petite fille, chaque jour, pendant un an"}),
    ("r3", 0.8, 5.0, "label", "Stage en clinique vétérinaire", {"d": "Découverte"}),
    ("r4", 0.5, 4.8, "label", "Bac STMG · BTS MCO", {"d": "Vierzon, 2022 · AFTEC Orléans, en alternance, 2023-2024"}),

    # II
    ("c1", 0.4, 3.4, "tag", "Commerce & service", {"cap": "Chapitre II"}),
    ("c1", 3.8, 8.0, "label", "Biocoop", {"d": "Employée polyvalente · Saran · 2023"}),
    ("c1", 9.0, 11.6, "word", "CONSEIL", {"pos": "high", "small": True}),
    ("c2", 0.6, 4.8, "label", "Traiteur Loire et Sologne", {"d": "Événementiel · Orléans · 2023-2024"}),
    ("c2", 9.0, 11.8, "word", "SENS DU SERVICE", {"pos": "high", "small": True}),

    # III
    ("f1", 0.4, 3.6, "tag", "Fitness Park", {"cap": "Chapitre III"}),
    ("f1", 4.2, 8.4, "label", "Vente & communication", {"d": "Alternance puis CDI · Orléans & Montauban · 2023-2025"}),
    ("f1", 9.0, 11.6, "word", "RELATIONNEL", {"pos": "high", "small": True}),
    ("f3", 3.4, 6.0, "word", "ORGANISATION", {"pos": "high", "small": True}),
    ("f3", 6.4, 8.8, "word", "POLYVALENCE", {"pos": "high", "small": True}),
    ("f5", 0.6, 4.6, "label", "L'ouverture d'un club", {"d": "Photos, vidéos et réseaux sociaux"}),
    ("f5", 8.6, 11.4, "word", "COMMUNICATION", {"pos": "high", "small": True}),

    # IV
    ("mk", 0.4, 3.4, "tag", "Les marchés", {"cap": "Chapitre IV"}),
    ("mk", 4.2, 8.0, "label", "Vente d'olives", {"d": "Sur les marchés de Provence"}),
    ("mk", 9.0, 11.6, "word", "CONTACT DIRECT", {"pos": "high", "small": True}),

    # V
    ("t1", 0.3, 3.3, "tag", "TransakAuto", {"cap": "Chapitre V"}),
    ("t1", 3.6, 7.6, "label", "Agente commerciale indépendante", {"d": "Véhicules d'occasion · Aix-en-Provence · depuis 2025"}),
    ("t1", 7.6, 10.2, "word", "PROSPECTION", {"pos": "high", "small": True}),
    ("t3", 0.6, 3.2, "word", "PHOTOS & ANNONCES", {"pos": "high", "small": True}),
    ("t2", 6.8, 9.6, "word", "NÉGOCIATION", {"pos": "high", "small": True}),
    ("t4", 7.6, 10.4, "word", "CONFIANCE", {"pos": "high", "small": True}),

    # VI
    ("k1", 0.4, 3.4, "tag", "Communication", {"cap": "Chapitre VI"}),
    ("k1", 3.6, 7.6, "label", "Création de contenu & stratégie", {"d": "Canva · CapCut · Meta Business Suite · Claude · ChatGPT"}),
    ("k1", 9.2, 11.8, "word", "CRÉATIVITÉ", {"pos": "high", "small": True}),
    ("k1", 12.2, 14.8, "word", "STRATÉGIE", {"pos": "high", "small": True}),

    # VII (noms des pays : à caler sur les plans de v1 / v2 une fois générés)
    ("v1", 0.3, 3.0, "tag", "Mes voyages", {"cap": "Chapitre VII"}),
    ("v1", 0.25, 2.8, "label", "Grèce", {"d": "Santorin"}),
    ("v1", 3.25, 5.8, "label", "Croatie", {"d": "Dubrovnik"}),
    ("v1", 6.25, 8.8, "label", "Albanie", {"d": "Ksamil"}),
    ("v1", 9.25, 11.8, "label", "Italie", {"d": "Rome"}),
    ("v1", 12.25, 14.8, "label", "Espagne", {"d": "Séville"}),
    ("v2", 0.25, 2.8, "label", "Portugal", {"d": "Lisbonne"}),
    ("v2", 3.25, 5.8, "label", "Royaume-Uni", {"d": "Londres"}),
    ("v2", 6.25, 8.8, "label", "Sénégal", {"d": "Dakar"}),
    ("v2", 9.25, 11.8, "label", "Maroc", {"d": "Marrakech"}),
    ("v2", 12.25, 14.8, "label", "Malaisie", {"d": "Kuala Lumpur"}),
    ("v3", 0.2, 4.6, "label", "Indonésie", {"d": "Bali · Komodo"}),
    ("v4", 0.2, 4.6, "label", "Singapour", {"d": "Gardens by the Bay"}),
    ("a1", 0.4, 3.4, "tag", "Ali Travel", {"cap": "Et puis…"}),
    ("a1", 3.6, 7.6, "label", "Fondatrice & travel planner", {"d": "Voyages sur mesure · depuis 2025"}),
    ("a1", 11.2, 14.0, "word", "SUR MESURE", {"pos": "high", "small": True}),

    # VIII
    ("m1", 0.4, 3.4, "tag", "Modèle photo", {"cap": "Chapitre VIII"}),
    ("m1", 3.6, 7.6, "label", "Indépendante", {"d": "Mode · éditorial · beauté · lifestyle · depuis septembre 2025"}),
    ("m1", 8.4, 10.8, "word", "ÉLÉGANCE", {"pos": "high", "small": True}),

    # IX
    ("p1", 0.3, 3.0, "tag", "Tout m'intéresse", {"cap": "Chapitre IX"}),
    ("p1", 3.2, 5.7, "word", "SNORKELING", {"pos": "high", "small": True}),
    ("p1", 6.2, 8.7, "word", "LIRE AU SOLEIL", {"pos": "high", "small": True}),
    ("p1", 9.2, 10.4, "word", "CHAMPIGNONS", {"pos": "high", "small": True}),
    ("p1", 10.5, 11.7, "word", "VÉLO · MON CHIEN", {"pos": "high", "small": True}),
    ("p1", 12.2, 13.4, "word", "CUISINER", {"pos": "high", "small": True}),
    ("p1", 13.5, 14.7, "word", "DANSER · EN FAMILLE", {"pos": "high", "small": True}),
    ("p2", 0.2, 2.8, "word", "ESCAPE GAME", {"pos": "high", "small": True}),
    ("p2", 3.2, 5.8, "word", "PATINOIRE", {"pos": "high", "small": True}),
    ("p2", 6.2, 9.2, "word", "FÊTE FORAINE", {"pos": "high", "small": True}),
    ("p2", 9.5, 12.2, "word", "MUSÉES", {"pos": "high", "small": True}),
    ("p2", 12.5, 14.8, "word", "ÉVÉNEMENTS AUTO", {"pos": "high", "small": True}),
    ("ph", 0.2, 2.3, "word", "CHEVAL", {"pos": "high", "small": True}),

    # X
    ("z2", 4.6, 9.0, "quote", "Je n'ai pas suivi un seul chemin.|J'ai construit le mien.", {}),
    ("z2", 10.6, None, "end", "ALICIA", {"sub": "Plusieurs expériences. Plusieurs univers.<br>Une seule envie : continuer à évoluer.", "sig": "La suite s'écrit maintenant."}),
]
