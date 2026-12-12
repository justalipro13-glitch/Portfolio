# Découpage du court-métrage (version longue).
# Segment : (id, fichier, début, fin, options)
#   options : x = transition AVANT ce segment ('cut', 'fade', 'fadeblack', 'fadewhite', 'slideleft', 'wipeleft', 'circleopen')
#             xd = durée de la transition, crop = (x, y, l, h) en pixels de la source 1344x768,
#             amb = volume de l'ambiance d'origine (0 = muet ; les anciens plans s1..s8 contiennent l'ancienne voix -> 0)
# Les dossiers : 'c/' = clips (anciens plans), 'n/' = clips2 (nouveaux plans).

TOP = (0, 120, 1344, 648)      # recadrage qui retire le haut (enseignes aux lettres parasites)
LEFT = (0, 60, 1180, 664)      # recadrage qui retire la droite

SEGMENTS = [
    # ---------- ACCROCHE : tous les métiers, un par un ----------
    ("h01", "n/r1b.mp4", 4.4, 5.5, {"x": "cut", "amb": 0.4}),
    ("h02", "n/r5.mp4", 1.6, 2.7, {"x": "cut", "amb": 0.4}),
    ("h03", "n/r5.mp4", 6.2, 7.3, {"x": "cut", "amb": 0.4}),
    ("h04", "n/c1.mp4", 1.0, 2.1, {"x": "cut", "amb": 0.4}),
    ("h05", "n/c2.mp4", 5.0, 6.1, {"x": "cut", "amb": 0.4}),
    ("h06", "c/s3.mp4", 3.4, 4.5, {"x": "cut"}),
    ("h07", "n/mk1.mp4", 5.0, 6.1, {"x": "cut", "amb": 0.4}),
    ("h08", "c/s4.mp4", 10.0, 11.1, {"x": "cut"}),
    ("h09", "n/k1.mp4", 4.0, 5.1, {"x": "cut", "amb": 0.4}),
    ("h10", "n/a1.mp4", 3.6, 4.7, {"x": "cut", "amb": 0.4}),
    ("h11", "c/s7.mp4", 4.2, 5.4, {"x": "cut"}),
    ("h12", "n/k2.mp4", 5.0, 14.6, {"x": "fadewhite", "xd": 0.4, "amb": 0.5}),

    # ---------- I. LES RACINES ----------
    ("r1", "n/r1b.mp4", 0.0, 3.0, {"x": "fadeblack", "xd": 0.8, "crop": TOP, "amb": 0.5}),
    ("r1b", "n/r1b.mp4", 3.0, 10.5, {"x": "cut", "amb": 0.5}),
    ("r5v", "n/r5.mp4", 4.7, 9.8, {"x": "fade", "amb": 0.5}),
    ("r5b", "n/r5.mp4", 10.0, 15.0, {"x": "fade", "xd": 0.4, "amb": 0.5}),
    ("r5a", "n/r5.mp4", 0.0, 4.5, {"x": "fade", "xd": 0.4, "amb": 0.5}),
    ("r4", "n/r4.mp4", 4.2, 9.0, {"x": "fade", "amb": 0.4}),

    # ---------- II. COMMERCE ET SERVICE ----------
    ("c1", "n/c1.mp4", 0.3, 10.0, {"x": "slideleft", "amb": 0.5}),
    ("c2", "n/c2.mp4", 0.5, 11.0, {"x": "fade", "amb": 0.5}),

    # ---------- III. FITNESS PARK ----------
    ("f1", "n/f1.mp4", 0.0, 3.8, {"x": "fadeblack", "amb": 0.5}),
    ("f1b", "n/f1.mp4", 4.8, 7.8, {"x": "cut", "amb": 0.5}),
    ("f0", "c/s3.mp4", 3.1, 6.3, {"x": "cut"}),
    ("f3", "n/f3.mp4", 0.0, 8.9, {"x": "fade", "xd": 0.4, "amb": 0.5}),
    ("f5", "n/f5.mp4", 0.0, 3.8, {"x": "fade", "xd": 0.4, "amb": 0.5}),
    ("f5b", "n/f5.mp4", 8.0, 14.0, {"x": "cut", "amb": 0.5}),
    ("f3c", "n/f3.mp4", 12.0, 15.0, {"x": "fade", "xd": 0.4, "amb": 0.5}),

    # ---------- IV. LES MARCHÉS ----------
    ("mk", "n/mk1.mp4", 1.5, 11.3, {"x": "slideleft", "amb": 0.55}),

    # ---------- V. TRANSAKAUTO ----------
    ("t1", "n/t1.mp4", 4.1, 7.9, {"x": "fadeblack", "amb": 0.5}),
    ("t3", "n/t3.mp4", 7.5, 14.6, {"x": "fade", "xd": 0.4, "amb": 0.5}),
    ("t2", "n/t2.mp4", 10.1, 15.0, {"x": "fade", "xd": 0.4, "amb": 0.5}),
    ("t4", "c/s4.mp4", 9.3, 13.4, {"x": "fade", "xd": 0.4}),

    # ---------- VI. COMMUNICATION ----------
    ("k1", "n/k1.mp4", 0.0, 15.0, {"x": "fadewhite", "amb": 0.5}),

    # ---------- VII. MES VOYAGES : montage très rapide ----------
    ("v01", "n/v1.mp4", 0.6, 1.5, {"x": "fadeblack", "xd": 0.5, "amb": 0.45}),
    ("v02", "n/v1.mp4", 3.6, 4.4, {"x": "cut", "amb": 0.45}),
    ("v03", "n/v1.mp4", 6.6, 7.4, {"x": "cut", "amb": 0.45}),
    ("v04", "n/v1.mp4", 9.6, 10.4, {"x": "cut", "amb": 0.45}),
    ("v05", "n/v1.mp4", 12.6, 13.4, {"x": "cut", "amb": 0.45}),
    ("v06", "n/v2.mp4", 1.0, 1.8, {"x": "cut", "amb": 0.45}),
    ("v07", "n/v2.mp4", 3.6, 4.4, {"x": "cut", "amb": 0.45}),
    ("v08", "n/v2.mp4", 6.6, 7.4, {"x": "cut", "amb": 0.45}),
    ("v09", "n/v2.mp4", 9.6, 10.4, {"x": "cut", "amb": 0.45}),
    ("v10", "n/v2.mp4", 12.6, 13.4, {"x": "cut", "amb": 0.45}),
    ("v11", "n/a2.mp4", 6.0, 6.8, {"x": "cut", "amb": 0.45}),
    ("v12", "n/a2.mp4", 11.0, 11.8, {"x": "cut", "amb": 0.45}),
    ("v13", "n/a3.mp4", 6.0, 7.2, {"x": "cut", "amb": 0.45}),

    # ---------- ALI TRAVEL ----------
    ("a1", "n/a1.mp4", 0.0, 10.9, {"x": "fadewhite", "amb": 0.5}),

    # ---------- VIII. MODÈLE PHOTO (2e tenue seulement) ----------
    ("m2", "c/s7.mp4", 3.5, 6.8, {"x": "fadeblack"}),

    # ---------- IX. PASSIONS (montage rapide) ----------
    ("p01", "n/p1.mp4", 0.5, 2.5, {"x": "fadewhite", "amb": 0.45}),
    ("p02", "n/p1.mp4", 3.3, 5.0, {"x": "cut", "amb": 0.45}),
    ("p03", "n/p1.mp4", 6.3, 8.0, {"x": "cut", "amb": 0.45}),
    ("p04", "n/p1.mp4", 9.3, 11.3, {"x": "cut", "amb": 0.45}),
    ("p05", "n/p1.mp4", 12.3, 14.5, {"x": "cut", "amb": 0.45}),
    ("p06", "n/p2.mp4", 0.6, 2.6, {"x": "cut", "amb": 0.45}),
    ("p07", "n/p2.mp4", 3.4, 5.1, {"x": "cut", "amb": 0.45}),
    ("p08", "n/p2.mp4", 6.5, 8.3, {"x": "cut", "amb": 0.45}),
    ("p09", "n/p2.mp4", 9.7, 11.4, {"x": "cut", "amb": 0.45}),
    ("ph", "c/s7.mp4", 7.4, 9.3, {"x": "cut"}),
    ("p10", "n/p2.mp4", 12.6, 14.8, {"x": "cut", "amb": 0.45}),

    # ---------- X. CONCLUSION ----------
    ("z1", "c/s8.mp4", 0.0, 4.4, {"x": "fadeblack", "xd": 1.0}),
    ("z2", "c/s8.mp4", 12.2, 15.0, {"x": "fade", "xd": 0.8}),
]

END_HOLD = 4.0

W = {"pos": "high", "small": True}
H = {"pos": "mid", "fast": True}

# Textes : (segment, début relatif, fin relative, type, texte, options)
TEXTS = [
    # Accroche : les métiers
    ("h01", 0.0, 1.1, "word", "CAMPING FAMILIAL", H),
    ("h02", 0.0, 1.1, "word", "BABY-SITTING", H),
    ("h03", 0.0, 1.1, "word", "STAGE VÉTÉRINAIRE", H),
    ("h04", 0.0, 1.1, "word", "EMPLOYÉE POLYVALENTE", H),
    ("h05", 0.0, 1.1, "word", "ÉVÉNEMENTIEL", H),
    ("h06", 0.0, 1.1, "word", "VENTE & COMMUNICATION", H),
    ("h07", 0.0, 1.1, "word", "VENDEUSE SUR LES MARCHÉS", H),
    ("h08", 0.0, 1.1, "word", "COMMERCIALE AUTOMOBILE", H),
    ("h09", 0.0, 1.1, "word", "CRÉATRICE DE CONTENU", H),
    ("h10", 0.0, 1.1, "word", "TRAVEL PLANNER", H),
    ("h11", 0.0, 1.2, "word", "MODÈLE PHOTO", H),
    ("h12", 0.4, 3.4, "line", "Une seule personne derrière tout ça.", {}),
    ("h12", 4.0, 7.4, "title", "ALICIA", {}),
    ("h12", 7.6, 9.6, "line", "Voici mon histoire.", {}),

    # I
    ("r1", 0.3, 3.0, "tag", "Les racines", {"cap": "Chapitre I"}),
    ("r1b", 0.3, 4.3, "label", "Camping familial", {}),
    ("r1b", 0.5, 4.3, "word", "ACCUEIL", W),
    ("r1b", 4.8, 7.4, "word", "ORGANISÉE", W),
    ("r5v", 0.3, 4.6, "label", "Stage vétérinaire", {}),
    ("r5v", 0.4, 4.6, "word", "CURIEUSE", W),
    ("r5b", 0.3, 4.6, "label", "Bac STMG", {}),
    ("r5b", 0.4, 4.6, "word", "DÉTERMINÉE", W),
    ("r5a", 0.3, 4.2, "label", "Baby-sitting", {}),
    ("r5a", 0.4, 4.2, "word", "BIENVEILLANTE", W),
    ("r4", 0.3, 4.6, "label", "BTS MCO · en alternance", {}),
    ("r4", 0.6, 4.6, "word", "PERSÉVÉRANTE", W),

    # II
    ("c1", 0.2, 2.0, "tag", "Commerce & service", {"cap": "Chapitre II"}),
    ("c1", 3.8, 7.4, "label", "Employée polyvalente", {}),
    ("c1", 2.1, 3.5, "word", "CONSEIL", W),
    ("c1", 3.8, 7.4, "word", "RIGOUREUSE", W),
    ("c1", 7.8, 9.6, "word", "POLYVALENTE", W),
    ("c2", 0.4, 4.4, "label", "Événementiel", {}),
    ("c2", 0.4, 3.3, "word", "SOIN DU DÉTAIL", W),
    ("c2", 3.7, 6.8, "word", "SENS DU SERVICE", W),
    ("c2", 7.2, 10.3, "word", "GESTION DES PRIORITÉS", W),

    # III
    ("f1", 0.3, 3.6, "tag", "Fitness Park", {"cap": "Chapitre III"}),
    ("f1b", 0.2, 6.0, "label", "Vente & communication", {}),
    ("f1b", 0.3, 2.9, "word", "ACCUEIL", W),
    ("f0", 0.2, 3.0, "word", "RELATIONNEL", W),
    ("f3", 0.4, 2.8, "word", "ESPRIT D'ÉQUIPE", W),
    ("f3", 3.2, 5.7, "word", "ORGANISATION", W),
    ("f3", 6.1, 8.6, "word", "GESTION DES STOCKS", W),
    ("f5", 0.3, 3.6, "word", "COMMUNICATION", W),
    ("f5", 0.3, 3.6, "label", "L'ouverture d'un club", {}),
    ("f5b", 0.3, 3.2, "word", "INAUGURATION", W),
    ("f5b", 3.5, 5.8, "word", "RÉSEAUX SOCIAUX", W),
    ("f3c", 0.3, 2.8, "word", "AUTONOME", W),

    # IV
    ("mk", 0.3, 2.8, "tag", "Les marchés", {"cap": "Chapitre IV"}),
    ("mk", 3.0, 7.0, "label", "Vendeuse sur les marchés", {}),
    ("mk", 3.0, 6.2, "word", "CONTACT DIRECT", W),
    ("mk", 6.6, 9.6, "word", "CONVAINCANTE", W),

    # V
    ("t1", 0.1, 1.8, "tag", "TransakAuto", {"cap": "Chapitre V"}),
    ("t3", 0.3, 4.6, "label", "Commerciale automobile indépendante", {}),
    ("t1", 2.0, 3.7, "word", "PROSPECTION", W),
    ("t3", 0.4, 3.6, "word", "REPORTAGES PHOTO", W),
    ("t3", 4.0, 6.9, "word", "ANNONCES", W),
    ("t2", 0.3, 2.3, "word", "NÉGOCIATION", W),
    ("t2", 2.6, 4.7, "word", "SUIVI CLIENT", W),
    ("t4", 0.4, 3.8, "word", "INDÉPENDANTE", W),

    # VI
    ("k1", 0.3, 2.8, "tag", "Communication", {"cap": "Chapitre VI"}),
    ("k1", 3.2, 7.6, "label", "Créatrice de contenu", {}),
    ("k1", 3.2, 5.8, "word", "CANVA · CAPCUT · META", W),
    ("k1", 6.2, 9.2, "word", "À L'AISE FACE CAMÉRA", W),
    ("k1", 9.6, 11.8, "word", "PLANIFICATION", W),
    ("k1", 12.2, 14.8, "word", "STRATÉGIE", W),

    # VII
    ("v01", 0.1, 1.6, "tag", "Mes voyages", {"cap": "Chapitre VII"}),
    ("v03", 0.0, 8.9, "word", "AVENTURIÈRE", W),

    # Ali Travel
    ("a1", 0.3, 2.9, "tag", "Ali Travel", {"cap": "Et puis…"}),
    ("a1", 3.2, 7.4, "label", "Fondatrice & travel planner", {}),
    ("a1", 3.3, 6.8, "word", "ENTREPRENEUSE", W),
    ("a1", 7.3, 10.6, "word", "SUR MESURE", W),

    # VIII
    ("m2", 0.1, 1.6, "tag", "Modèle photo", {"cap": "Chapitre VIII"}),
    ("m2", 1.7, 3.3, "word", "CONFIANCE EN SOI", W),

    # IX
    ("p01", 0.2, 2.0, "tag", "Tout m'intéresse", {"cap": "Chapitre IX"}),
    ("p02", 0.1, 1.7, "word", "SNORKELING", W),
    ("p03", 0.1, 1.7, "word", "LIRE AU SOLEIL", W),
    ("p04", 0.1, 2.0, "word", "CHAMPIGNONS · VÉLO · MON CHIEN", W),
    ("p05", 0.1, 2.2, "word", "CUISINER · DANSER · EN FAMILLE", W),
    ("p06", 0.1, 2.0, "word", "ESCAPE GAME", W),
    ("p07", 0.1, 1.7, "word", "PATINOIRE", W),
    ("p08", 0.1, 1.8, "word", "FÊTE FORAINE", W),
    ("p09", 0.1, 1.7, "word", "MUSÉES", W),
    ("ph", 0.1, 1.9, "word", "CHEVAL", W),
    ("p10", 0.1, 2.2, "word", "ÉVÉNEMENTS AUTO", W),

    # X
    ("z1", 0.4, 4.4, "quote", "Je n'ai pas suivi un seul chemin.|J'ai construit le mien.", {}),
    ("z2", 0.6, None, "end", "ALICIA", {"sub": "Plusieurs expériences. Plusieurs univers.<br>Une seule envie : continuer à évoluer.", "sig": "La suite s'écrit maintenant."}),
]
