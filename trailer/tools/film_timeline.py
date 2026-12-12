# Découpage du court-métrage (version longue).
# Segment : (id, fichier, début, fin, options)
#   options : x = transition AVANT ce segment ('cut', 'fade', 'fadeblack', 'fadewhite', 'slideleft', 'wipeleft', 'circleopen')
#             xd = durée de la transition, crop = (x, y, l, h) en pixels de la source 1344x768,
#             amb = volume de l'ambiance d'origine (0 = muet ; les anciens plans s1..s8 contiennent l'ancienne voix -> 0)
# Les dossiers : 'c/' = clips (anciens plans), 'n/' = clips2 (nouveaux plans).

TOP = (0, 120, 1344, 648)      # recadrage qui retire le haut (enseignes aux lettres parasites)
LEFT = (0, 60, 1180, 664)      # recadrage qui retire la droite

# kb = mouvement de caméra ajouté : punch, in, out, left, right, up
SEGMENTS = [
    # ---------- ACCROCHE : tous les métiers, un par un ----------
    ("h01", "n/r1b.mp4", 4.4, 5.4, {"x": "cut", "kb": "punch", "amb": 0.4}),
    ("h02", "n/r6.mp4", 2.2, 3.2, {"x": "cut", "kb": "punch", "amb": 0.4}),
    ("h03", "n/r5.mp4", 6.2, 7.2, {"x": "cut", "kb": "punch", "amb": 0.4}),
    ("h04", "n/c1.mp4", 1.0, 2.0, {"x": "cut", "kb": "punch", "amb": 0.4}),
    ("h05", "n/c2.mp4", 5.0, 6.0, {"x": "cut", "kb": "punch", "amb": 0.4}),
    ("h06", "c/s3.mp4", 3.6, 4.6, {"x": "cut", "kb": "punch"}),
    ("h07", "n/mk1.mp4", 5.0, 6.0, {"x": "cut", "kb": "punch", "amb": 0.4}),
    ("h08", "c/s4.mp4", 10.0, 11.0, {"x": "cut", "kb": "punch"}),
    ("h09", "n/k1.mp4", 4.0, 5.0, {"x": "cut", "kb": "punch", "amb": 0.4}),
    ("h10", "n/a1.mp4", 3.6, 4.6, {"x": "cut", "kb": "punch", "amb": 0.4}),
    ("h11", "c/s7.mp4", 4.2, 5.3, {"x": "cut", "kb": "punch"}),
    ("h12", "n/k2.mp4", 8.0, 14.6, {"x": "fadewhite", "xd": 0.3, "kb": "in", "amb": 0.5}),

    # ---------- I. LES RACINES ----------
    ("r1", "n/r1b.mp4", 0.0, 2.6, {"x": "circleopen", "xd": 0.5, "crop": TOP, "kb": "in", "amb": 0.5}),
    ("r1b", "n/r1b.mp4", 3.0, 6.0, {"x": "cut", "kb": "right", "amb": 0.5}),
    ("r1c", "n/r1b.mp4", 7.6, 9.8, {"x": "cut", "kb": "out", "amb": 0.5}),
    ("r5v", "n/r5.mp4", 4.7, 8.2, {"x": "slideleft", "xd": 0.35, "kb": "in", "amb": 0.5}),
    ("r5a", "n/r6.mp4", 0.3, 3.6, {"x": "slideleft", "xd": 0.35, "kb": "in", "amb": 0.5}),
    ("r6b", "n/r6.mp4", 10.6, 13.0, {"x": "cut", "kb": "left", "amb": 0.5}),
    ("r4", "n/r4.mp4", 4.2, 7.4, {"x": "slideleft", "xd": 0.35, "kb": "right", "amb": 0.4}),

    # ---------- II. COMMERCE ET SERVICE ----------
    ("c1", "n/c1.mp4", 0.3, 3.6, {"x": "zoomin", "xd": 0.4, "kb": "in", "amb": 0.5}),
    ("c1b", "n/c1.mp4", 4.1, 6.9, {"x": "cut", "kb": "out", "amb": 0.5}),
    ("c1c", "n/c1.mp4", 8.2, 10.0, {"x": "cut", "kb": "left", "amb": 0.5}),
    ("c2", "n/c2.mp4", 0.5, 3.6, {"x": "wipeleft", "xd": 0.35, "kb": "right", "amb": 0.5}),
    ("c2b", "n/c2.mp4", 4.2, 6.8, {"x": "cut", "kb": "in", "amb": 0.5}),
    ("c2c", "n/c2.mp4", 8.0, 10.4, {"x": "cut", "kb": "out", "amb": 0.5}),

    # ---------- III. FITNESS PARK ----------
    ("f1", "n/f1.mp4", 12.0, 15.0, {"x": "fadewhite", "xd": 0.3, "kb": "in", "amb": 0.5}),
    ("f0", "c/s3.mp4", 3.1, 5.8, {"x": "cut", "kb": "out"}),
    ("f3", "n/f3.mp4", 0.1, 2.9, {"x": "cut", "kb": "right", "amb": 0.5}),
    ("f3b", "n/f3.mp4", 3.1, 5.8, {"x": "cut", "kb": "in", "amb": 0.5}),
    ("f3s", "n/f3.mp4", 6.1, 8.8, {"x": "cut", "kb": "left", "amb": 0.5}),
    ("f5", "n/f5.mp4", 0.1, 3.7, {"x": "slideleft", "xd": 0.35, "kb": "in", "amb": 0.5}),
    ("f5b", "n/f5.mp4", 8.0, 11.2, {"x": "cut", "kb": "up", "amb": 0.5}),
    ("f5c", "n/f5.mp4", 11.5, 13.9, {"x": "cut", "kb": "out", "amb": 0.5}),
    ("f3c", "n/f3.mp4", 12.0, 14.8, {"x": "fadeblack", "xd": 0.35, "kb": "in", "amb": 0.5}),

    # ---------- IV. LES MARCHÉS ----------
    ("mk", "n/mk1.mp4", 1.5, 3.8, {"x": "circleopen", "xd": 0.45, "kb": "out", "amb": 0.55}),
    ("mkb", "n/mk1.mp4", 4.0, 7.3, {"x": "cut", "kb": "in", "amb": 0.55}),
    ("mkc", "n/mk1.mp4", 8.0, 11.0, {"x": "cut", "kb": "right", "amb": 0.55}),

    # ---------- V. TRANSAKAUTO ----------
    ("t1", "n/t1.mp4", 4.1, 7.8, {"x": "zoomin", "xd": 0.4, "kb": "in", "amb": 0.5}),
    ("t3", "n/t3.mp4", 7.5, 11.0, {"x": "slideleft", "xd": 0.3, "kb": "right", "amb": 0.5}),
    ("t3b", "n/t3.mp4", 11.3, 14.3, {"x": "cut", "kb": "in", "amb": 0.5}),
    ("t2", "n/t2.mp4", 10.1, 12.3, {"x": "cut", "kb": "out", "amb": 0.5}),
    ("t2b", "n/t2.mp4", 12.5, 14.8, {"x": "cut", "kb": "left", "amb": 0.5}),
    ("t4", "c/s4.mp4", 9.3, 12.6, {"x": "fadewhite", "xd": 0.25, "kb": "in"}),

    # ---------- VI. COMMUNICATION ----------
    ("k1", "n/k1.mp4", 0.0, 2.9, {"x": "wipeleft", "xd": 0.35, "kb": "in", "amb": 0.5}),
    ("k1b", "n/k1.mp4", 3.1, 5.9, {"x": "cut", "kb": "out", "amb": 0.5}),
    ("k1c", "n/k1.mp4", 6.1, 9.3, {"x": "cut", "kb": "right", "amb": 0.5}),
    ("k1d", "n/k1.mp4", 9.5, 11.9, {"x": "cut", "kb": "in", "amb": 0.5}),
    ("k1e", "n/k3.mp4", 1.0, 4.2, {"x": "fadewhite", "xd": 0.25, "kb": "in", "amb": 0.5}),
    ("k1f", "n/k3.mp4", 5.8, 10.0, {"x": "cut", "kb": "out", "amb": 0.5}),

    # ---------- VII. MES VOYAGES : montage éclair ----------
    ("v01", "n/v1.mp4", 0.6, 1.1, {"x": "fadewhite", "xd": 0.25, "kb": "punch", "amb": 0.45}),
    ("v02", "n/v1.mp4", 3.6, 4.05, {"x": "cut", "kb": "punch", "amb": 0.45}),
    ("v03", "n/v1.mp4", 6.6, 7.05, {"x": "cut", "kb": "punch", "amb": 0.45}),
    ("v04", "n/v1.mp4", 9.6, 10.05, {"x": "cut", "kb": "punch", "amb": 0.45}),
    ("v05", "n/v1.mp4", 12.6, 13.05, {"x": "cut", "kb": "punch", "amb": 0.45}),
    ("v06", "n/v2.mp4", 1.0, 1.45, {"x": "cut", "kb": "punch", "amb": 0.45}),
    ("v07", "n/v2.mp4", 3.6, 4.05, {"x": "cut", "kb": "punch", "amb": 0.45}),
    ("v08", "n/v2.mp4", 6.6, 7.05, {"x": "cut", "kb": "punch", "amb": 0.45}),
    ("v09", "n/v2.mp4", 9.6, 10.05, {"x": "cut", "kb": "punch", "amb": 0.45}),
    ("v10", "n/v2.mp4", 12.6, 13.05, {"x": "cut", "kb": "punch", "amb": 0.45}),
    ("v11", "n/a2.mp4", 6.0, 6.45, {"x": "cut", "kb": "punch", "amb": 0.45}),
    ("v12", "n/a2.mp4", 11.0, 11.45, {"x": "cut", "kb": "punch", "amb": 0.45}),
    ("v13", "n/a3.mp4", 6.0, 6.9, {"x": "cut", "kb": "punch", "amb": 0.45}),

    # ---------- ALI TRAVEL ----------
    ("a1", "n/a1.mp4", 0.0, 2.8, {"x": "fadewhite", "xd": 0.3, "kb": "in", "amb": 0.5}),
    ("a1b", "n/a1.mp4", 3.0, 6.8, {"x": "cut", "kb": "right", "amb": 0.5}),
    ("a1c", "n/a1.mp4", 7.2, 10.6, {"x": "cut", "kb": "up", "amb": 0.5}),

    # ---------- VIII. MODÈLE PHOTO (2e tenue seulement) ----------
    ("m2", "c/s7.mp4", 3.5, 6.8, {"x": "zoomin", "xd": 0.4, "kb": "in"}),

    # ---------- IX. CONCLUSION ----------
    ("z1", "c/s8.mp4", 0.0, 4.4, {"x": "fadeblack", "xd": 0.8, "kb": "out"}),
    ("z2", "c/s8.mp4", 12.2, 15.0, {"x": "fade", "xd": 0.8}),
]

END_HOLD = 4.0

W = {"pos": "high", "small": True}
H = {"pos": "mid", "fast": True}

# Textes : (segment, début relatif, fin relative, type, texte, options)
TEXTS = [
    # Accroche : les métiers
    ("h01", 0.0, 1.0, "word", "CAMPING FAMILIAL", H),
    ("h02", 0.0, 1.0, "word", "BABY-SITTING", H),
    ("h03", 0.0, 1.0, "word", "STAGE VÉTÉRINAIRE", H),
    ("h04", 0.0, 1.0, "word", "EMPLOYÉE POLYVALENTE", H),
    ("h05", 0.0, 1.0, "word", "ÉVÉNEMENTIEL", H),
    ("h06", 0.0, 1.0, "word", "VENTE & COMMUNICATION", H),
    ("h07", 0.0, 1.0, "word", "VENDEUSE SUR LES MARCHÉS", H),
    ("h08", 0.0, 1.0, "word", "COMMERCIALE AUTOMOBILE", H),
    ("h09", 0.0, 1.0, "word", "CRÉATRICE DE CONTENU", H),
    ("h10", 0.0, 1.0, "word", "TRAVEL PLANNER", H),
    ("h11", 0.0, 1.1, "word", "MODÈLE PHOTO", H),
    ("h12", 0.2, 2.3, "line", "Une seule personne derrière tout ça.", {}),
    ("h12", 2.5, 5.0, "title", "ALICIA", {}),
    ("h12", 5.0, 6.5, "line", "Voici mon histoire.", {}),

    # I
    ("r1", 0.2, 2.5, "tag", "Les racines", {"cap": "Chapitre I"}),
    ("r1b", 0.1, 2.9, "label", "Camping familial", {}),
    ("r1b", 0.2, 2.9, "word", "ACCUEIL", W),
    ("r1c", 0.1, 2.1, "word", "ORGANISÉE", W),
    ("r5v", 0.2, 3.4, "label", "Stage vétérinaire", {}),
    ("r5v", 0.3, 3.4, "word", "CURIEUSE", W),
    ("r5a", 0.2, 5.6, "label", "Baby-sitting", {}),
    ("r5a", 0.3, 3.2, "word", "CONFIANCE", W),
    ("r6b", 0.1, 2.3, "word", "BIENVEILLANTE", W),
    ("r4", 0.2, 3.1, "label", "Bac STMG · BTS MCO", {}),
    ("r4", 0.3, 3.1, "word", "PERSÉVÉRANTE", W),

    # II
    ("c1", 0.1, 1.5, "tag", "Commerce & service", {"cap": "Chapitre II"}),
    ("c1", 1.6, 3.2, "word", "CONSEIL", W),
    ("c1", 1.6, 6.0, "label", "Employée polyvalente", {}),
    ("c1b", 0.1, 2.7, "word", "RIGOUREUSE", W),
    ("c1c", 0.1, 1.8, "word", "POLYVALENTE", W),
    ("c2", 0.2, 5.6, "label", "Événementiel", {}),
    ("c2", 0.3, 3.0, "word", "SOIN DU DÉTAIL", W),
    ("c2b", 0.1, 2.5, "word", "SENS DU SERVICE", W),
    ("c2c", 0.1, 2.3, "word", "GESTION DES PRIORITÉS", W),

    # III
    ("f1", 0.1, 1.5, "tag", "Fitness Park", {"cap": "Chapitre III"}),
    ("f1", 0.3, 5.5, "label", "Vente & communication", {}),
    ("f1", 1.6, 2.9, "word", "SOURIANTE", W),
    ("f0", 0.1, 2.6, "word", "RELATIONNEL", W),
    ("f3", 0.2, 2.7, "word", "ESPRIT D'ÉQUIPE", W),
    ("f3b", 0.1, 2.6, "word", "ORGANISATION", W),
    ("f3s", 0.1, 2.6, "word", "GESTION DES STOCKS", W),
    ("f5", 0.2, 3.4, "word", "COMMUNICATION", W),
    ("f5b", 0.1, 3.0, "word", "INAUGURATION", W),
    ("f5c", 0.1, 2.3, "word", "RÉSEAUX SOCIAUX", W),
    ("f3c", 0.2, 2.7, "word", "AUTONOME", W),

    # IV
    ("mk", 0.2, 2.2, "tag", "Les marchés", {"cap": "Chapitre IV"}),
    ("mkb", 0.1, 5.0, "label", "Vendeuse sur les marchés", {}),
    ("mkb", 0.1, 3.2, "word", "CONTACT DIRECT", W),
    ("mkc", 0.1, 2.9, "word", "CONVAINCANTE", W),

    # V
    ("t1", 0.1, 1.6, "tag", "TransakAuto", {"cap": "Chapitre V"}),
    ("t1", 1.7, 3.6, "word", "PROSPECTION", W),
    ("t3", 0.1, 5.0, "label", "Commerciale automobile indépendante", {}),
    ("t3", 0.1, 3.3, "word", "REPORTAGES PHOTO", W),
    ("t3b", 0.1, 2.9, "word", "ANNONCES", W),
    ("t2", 0.1, 2.1, "word", "NÉGOCIATION", W),
    ("t2b", 0.1, 2.2, "word", "SUIVI CLIENT", W),
    ("t4", 0.3, 3.2, "word", "INDÉPENDANTE", W),

    # VI
    ("k1", 0.2, 2.8, "tag", "Communication", {"cap": "Chapitre VI"}),
    ("k1b", 0.1, 5.0, "label", "Créatrice de contenu", {}),
    ("k1b", 0.1, 2.7, "word", "CANVA · CAPCUT · META", W),
    ("k1c", 0.1, 3.1, "word", "À L'AISE FACE CAMÉRA", W),
    ("k1d", 0.1, 2.3, "word", "PLANIFICATION", W),
    ("k1e", 0.2, 3.0, "word", "CRÉATIVITÉ", W),
    ("k1f", 0.2, 4.0, "word", "STRATÉGIE", {"pos": "high", "small": True, "sty": "outline"}),

    # VII
    ("v01", 0.05, 1.5, "tag", "Mes voyages", {"cap": "Chapitre VII"}),
    ("v04", 0.0, 4.6, "word", "AVENTURIÈRE", {"pos": "high", "small": True, "sty": "punch"}),

    # Ali Travel
    ("a1", 0.2, 2.7, "tag", "Ali Travel", {"cap": "Et puis…"}),
    ("a1b", 0.1, 5.0, "label", "Fondatrice & travel planner", {}),
    ("a1b", 0.1, 3.7, "word", "ENTREPRENEUSE", W),
    ("a1c", 0.1, 3.3, "word", "SUR MESURE", W),

    # VIII
    ("m2", 0.1, 1.5, "tag", "Modèle photo", {"cap": "Chapitre VIII"}),
    ("m2", 1.6, 3.2, "word", "CONFIANCE EN SOI", W),

    # IX
    ("z1", 0.4, 4.4, "quote", "Je n'ai pas suivi un seul chemin.|J'ai construit le mien.", {}),
    ("z2", 0.6, None, "end", "ALICIA", {"sub": "Plusieurs expériences. Plusieurs univers.<br>Une seule envie : continuer à évoluer.", "sig": "La suite s'écrit maintenant."}),
]
