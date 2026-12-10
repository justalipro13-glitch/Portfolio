def I(p, n): return [f"{p}-{i}" for i in range(n)]

PLACES = [
 dict(id="selina", cat="hotels", name="Selina Agafay", handle="@selinaagafay", where="Désert d'Agafay, Maroc",
      line="Une nuit sous tente au cœur du désert d'Agafay. Même sous une tempête de sable, je montre le lieu tel qu'il est.",
      img=[x for x in I("selina", 9) if x!="selina-7"], vid=["selina-0"]),
 dict(id="kanha", cat="activites", name="Croisière Komodo", handle="@kanhaliveaboard", where="Parc national de Komodo, Indonésie",
      line="Snorkeling avec les raies manta et les tortues, plages turquoise, dragons de Komodo et couchers de soleil depuis le bateau.",
      img=I("kanha", 7)+["kb-0"], vid=["kanha-2", "kanha-1", "kanha-0", "w20", "w26", "w30", "w29", "w21"]),
 dict(id="lexus", cat="hotels", name="Impérial Lexus", handle="", where="Kuala Lumpur, Malaisie",
      line="Une piscine à débordement face aux tours Petronas, du coucher de soleil jusqu'à la nuit.",
      img=I("lexus", 5)+["lx-0"], vid=["lexus-0", "lxv"]),
 dict(id="minimes", cat="spas", name="Le Couvent des Minimes", handle="@couventdesminimes", where="Provence, France",
      line="Spa L'Occitane et restaurant : piscine à débordement, spa et hammam, parcours sensoriel, douche sensorielle, massages… entre les cyprès de Provence.",
      img=["minimes-%d" % i for i in (0,1,2,3,4)], vid=["minimes-0", "minimes-1"]),
 dict(id="scape", cat="hotels", name="The Scape Valley Villas", handle="Airbnb", where="Tampaksiring, Bali",
      line="Une villa suspendue au-dessus de la jungle : piscine privée, filet, baignoire en pierre et couchers de soleil.",
      img=I("scape", 7)+["sv-0"], vid=["scape-0", "scape-1", "w14"]),
 dict(id="cretya", cat="lieux", name="Cretya Ubud", handle="@cretyaubud", where="Ubud, Bali",
      line="Une piscine à débordement au-dessus des rizières en terrasses, et un filet suspendu face à la vallée.",
      img=I("cretya", 5), vid=[]),
 dict(id="cavaliers", cat="activites", name="Les Cavaliers de l'Atlas", handle="", where="Marrakech, Maroc",
      line="Une balade à cheval incroyable aux portes du désert.",
      img=I("cavaliers", 3), vid=[]),
 dict(id="okuta", cat="restos", name="Okuta Bali", handle="@okutabali", where="Bali, Indonésie",
      line="Un restaurant face au mont Batur, avec une vue à couper le souffle.",
      img=I("okuta", 4), vid=[]),
 dict(id="seaesta", cat="hotels", name="Seaesta Komodo", handle="@seaestakomodo", where="Labuan Bajo, Indonésie",
      line="Une terrasse face à la baie au coucher du soleil, une piscine éclairée la nuit et une déco tout en douceur.",
      img=I("seaesta", 4), vid=[]),
 dict(id="bleumathis", cat="hotels", name="Bleu Mathis", handle="@bleumathis", where="Gili Asahan, Indonésie",
      line="Un havre de paix sur une île encore très peu connue des touristes.",
      img=I("bleumathis", 5)+["bm-0"], vid=["bleumathis-0"]),
 dict(id="begude", cat="spas", name="Château de la Bégude", handle="@chateaudelabegude · via @sezame", where="France",
      line="Mon vlog en voix off au château : piscine intérieure, sauna, douche en marbre et déjeuner en terrasse. Un séjour réservé via Sezame.",
      img=I("begude", 3)+["bg-0"], vid=["begude-entier", "bgv"], vlog="Vlog en voix off", vlogDur="54 s"),
 dict(id="atlas", cat="activites", name="Atlas Studios", handle="", where="Ouarzazate, Maroc",
      line="Visite des studios de cinéma, entre décors égyptiens, sphinx et villages de film.",
      img=I("atlas", 6)+["at-1"], vid=["atlas-1"]),
 dict(id="aquabella", cat="restos", name="Hôtel Aquabella", handle="Restaurant & bar", where="Aix-en-Provence, France",
      line="Un shooting côté restaurant et bar de l'hôtel.",
      img=I("aquabella", 3), vid=[]),
 dict(id="majorelle", cat="lieux", name="Jardin Majorelle", handle="", where="Marrakech, Maroc",
      line="Le bleu Majorelle, les cactus et les fontaines : un jardin hors du temps.",
      img=I("majorelle", 3), vid=[]),
 dict(id="ouzoud", cat="activites", name="Cascades d'Ouzoud", handle="Marrakech Best Trips", where="Ouzoud, Maroc",
      line="Une baignade au pied des cascades et une rencontre avec les singes.",
      img=I("ouzoud", 3), vid=["ouzoud-0", "ouzoud-1"]),
 dict(id="riad", cat="hotels", name="Riad El Jadide", handle="@riadeljadide", where="Marrakech, Maroc",
      line="Un adorable petit riad familial. Une expérience incroyable.",
      img=["riad-1","riad-2"], vid=[]),
 dict(id="dromadaire", cat="activites", name="Balade à dos de dromadaire", handle="", where="Désert d'Agafay, Maroc",
      line="Une caravane au coucher du soleil, au milieu du désert d'Agafay.",
      img=I("dromadaire", 2), vid=["dromadaire-0"]),
 dict(id="wlm", cat="activites", name="WLM Dream", handle="@wlmdream", where="Marrakech, Maroc",
      line="Une balade en buggy dans la palmeraie.",
      img=I("wlm", 1), vid=["wlm-0", "wlm-1"]),
 dict(id="aizu", cat="spas", name="Aizu Hair Style", handle="", where="Kuala Lumpur, Malaisie",
      line="Mon vlog en voix off au salon : l'accueil, le soin et le brushing, je raconte tout de A à Z.",
      img=I("aizu", 3), vid=["aizu-vlog"], vlog="Vlog en voix off", vlogDur="54 s"),
 dict(id="clean", cat="restos", name="Clean Ubud", handle="", where="Ubud, Bali",
      line="Un repas vegan sain et coloré au cœur d'Ubud.",
      img=I("clean", 1), vid=[]),
 dict(id="hana", cat="marques", name="HANA Outdoors", handle="Équipement de sports nautiques", where="Collaboration marque",
      line="Du paddle dans une crique aux eaux turquoise avec l'équipement HANA.",
      img=I("hana", 1), vid=["hana-0"]),
]
# (place id, media index in combined list img+vid)
PLACES.append(dict(id="sigean", cat="activites", name="Réserve africaine de Sigean", handle="", where="Sigean, France", line="", img=[], vid=["w25"]))
PLACES.append(dict(id="luge", cat="activites", name="Skyline Luge Sentosa", handle="", where="Sentosa, Singapour", line="", img=[], vid=["w23"]))
PLACES.append(dict(id="tirta", cat="activites", name="Tirta Empul", handle="", where="Bali, Indonésie", line="", img=["te-0"], vid=["w22"]))
PLACES.append(dict(id="sillans", cat="activites", name="Cascade de Sillans", handle="", where="Sillans-la-Cascade, Provence", line="", img=[], vid=["w32"]))
PLACES.append(dict(id="himare", cat="activites", name="Excursion en bateau à Himarë", handle="", where="Himarë, Albanie", line="", img=[], vid=["w15"]))
PLACES.append(dict(id="bleumathis-bateau", cat="activites", name="Bleu Mathis", handle="@bleumathis", where="Gili Asahan, Indonésie", line="", img=[], vid=["w18"]))
PLACES.append(dict(id="vieuxmoulin", cat="restos", name="Le Vieux Moulin", handle="", where="Bourges, France", line="", img=["vieuxmoulin-0"], vid=[]))
PLACES.append(dict(id="solounge", cat="restos", name="So Lounge", handle="", where="Marrakech, Maroc", line="", img=["so-0","so-1"], vid=["so"]))
PLACES.append(dict(id="oliveraie", cat="hotels", name="L'Oliveraie de l'Atlas", handle="", where="Marrakech, Maroc", line="", img=["ol-%d" % i for i in (4,3,8,9,0,1,5,6)], vid=[]))
PLACES.append(dict(id="foodrepublic", cat="restos", name="Food Republic", handle="", where="Singapour", line="", img=["fr-0","fr-1"], vid=["fr"]))
PLACES.append(dict(id="restos-divers", cat="restos", name="", handle="", where="", line="", img=["rs-0","rs-1","rs-2","rs-3","rs-4", "rd-0", "rd-1", "rd-2", "rd-3", "rd-4", "rd-5", "rd-6"], vid=["rdv"]))
PLACES.append(dict(id="monkeyforest", cat="activites", name="Monkey Forest", handle="", where="Ubud, Bali", line="", img=["mk-0"], vid=["mk"]))
PLACES.append(dict(id="tukadcepung", cat="activites", name="Tukad Cepung Waterfall", handle="", where="Bali, Indonésie", line="", img=["tc-2","tc-1","tc-0"], vid=[]))
PLACES.append(dict(id="nobu", cat="restos", name="Nobu", handle="", where="Marrakech, Maroc", line="", img=['nb-0', 'nb-1'], vid=[]))
PLACES.append(dict(id="eze", cat="activites", name="Jardin exotique d'Èze", handle="", where="Èze, Côte d'Azur", line="", img=['ez-0', 'ez-1', 'ez-2', 'ez-3', 'ez-4'], vid=[]))
PLACES.append(dict(id="chelsea", cat="activites", name="Stamford Bridge · Chelsea FC", handle="", where="Londres, Angleterre", line="", img=['ch-0', 'ch-1', 'ch-2'], vid=['chv']))
PLACES.append(dict(id="kerculla", cat="hotels", name="Kerculla Resort", handle="", where="Gjirokastër, Albanie", line="", img=['kc-0', 'kc-1', 'kc-2', 'kc-3', 'kc-4', 'kc-5', 'kc-6', 'kc-7'], vid=['w16', 'w17']))
PLACES.append(dict(id="darsoukkar", cat="restos", name="Palais Dar Soukkar", handle="", where="Marrakech, Maroc", line="", img=['ds-0', 'ds-1'], vid=['dsv']))
PLACES.append(dict(id="rothschild", cat="activites", name="Villa Ephrussi de Rothschild", handle="", where="Saint-Jean-Cap-Ferrat, Côte d'Azur", line="", img=['vr-0', 'vr-1', 'vr-2', 'vr-3', 'vr-5', 'vr-6'], vid=['vr1', 'vr2']))
PLACES.append(dict(id="lemajorelle", cat="restos", name="Le Majorelle", handle="", where="Marrakech, Maroc", line="", img=['lm-0', 'lm-1', 'lm-2'], vid=[]))
#PLACES.append(dict(id="agafay", cat="activites", name="Désert d'Agafay", handle="", where="Marrakech, Maroc", line="", img=[], vid=['ag']))
PLACES.append(dict(id="maybourne", cat="hotels", name="The Maybourne Riviera", handle="", where="Monaco · Côte d'Azur", line="", img=['mb-0'], vid=[]))
PLACES.append(dict(id="gilimeno", cat="hotels", name="Villa à Gili Meno", handle="", where="Gili Meno, Indonésie", line="", img=['gm-0'], vid=[]))
PLACES.append(dict(id="oliveraie-r", cat="restos", name="L'Oliveraie de l'Atlas", handle="", where="Marrakech, Maroc", line="", img=["ol-2","ol-7"], vid=[]))
PLACES.append(dict(id="maybourne-r", cat="restos", name="The Maybourne Riviera", handle="", where="Monaco · Côte d'Azur", line="", img=["mb-1"], vid=[]))
PLACES.append(dict(id="gilimeno-r", cat="restos", name="Villa à Gili Meno", handle="", where="Gili Meno, Indonésie", line="", img=["gm-1"], vid=[]))
PLACES.append(dict(id="riad-r", cat="restos", name="Riad El Jadide", handle="@riadeljadide", where="Marrakech, Maroc", line="", img=["riad-0"], vid=[]))
GALLERY = [("selina", 0), ("kanha", 0), ("lexus", 2), ("minimes", 2), ("scape", 1), ("cretya", 2), ("cavaliers", 0),
           ("okuta", 0), ("seaesta", 1), ("bleumathis", 0), ("begude", 0), ("atlas", 1), ("aquabella", 1), ("majorelle", 0),
           ("ouzoud", 0), ("riad", 1), ("dromadaire", 0), ("wlm", 0), ("aizu", 1), ("clean", 0), ("hana", 0)]
HERO = ["scape-0", "minimes-0", "selina-0"]
PORTRAIT = "portrait"

# ---------- Modèle photo (par catégorie) ----------
def M(*ns): return [f"m:m{n:02d}" for n in ns]
SHOOTS = [
 dict(id="sh-aquabella", shootCat="Hôtels & bars", name="Hôtel Aquabella", handle="", where="Aix-en-Provence",
      line="Robe noire et gants en dentelle : le bar et l'ascenseur de l'hôtel deviennent un décor de film.", img=M(37,36,38,20,22,21,23,24)),
 dict(id="sh-beaute", shootCat="Beauté & bien-être", name="DivaGlam", handle="", where="Beauté & bien-être",
      line="Bigoudis, pyjama rayé et tasse à cœurs : une mise en scène beauté douce, girly et naturelle.", img=M(35,32,33,34)),
 dict(id="sh-olfazeta", shootCat="Marques & produits", name="Olfazeta", handle="", where="Parfum",
      line="Le flacon au centre de l'image, le regard et la bouche rouge pour le mettre en valeur.", img=M(25,26,27)),
 dict(id="sh-nuno", shootCat="Marques & produits", name="NUNO Signature", handle="", where="Marque de vêtements",
      line="La collection de T-shirts portée en Provence, puis dans une laverie pour un rendu plus urbain.", img=M(40,41,42,43,44,45,46,47)),
 dict(id="sh-tennis", shootCat="Sport & lifestyle", name="Tennis Club Queirel", handle="", where="Club de tennis",
      line="Un shooting pour mettre en avant le terrain de tennis : tenue blanche, raquette et balles roses, entre sport et lifestyle.", img=M(31,30,29,28)),
 dict(id="sh-aix", shootCat="Mode & éditorial", name="Éditorial en ville", handle="", where="Aix-en-Provence",
      line="Manteau en fausse fourrure et parapluie dans les ruelles d'Aix : un éditorial mode en extérieur.", img=M(0,1,2)),
 dict(id="sh-studio", shootCat="Mode & éditorial", name="Studio & denim", handle="", where="Studio photo",
      line="Fond blanc et total look noir, puis jean et veste en denim : des poses variées pour un lookbook.", img=M(7,5,4,6,9,8,10,11,12)),
 dict(id="sh-bmw", shootCat="Mode & éditorial", name="NSK Consult Cars", handle="@nskconsultcars", where="Automobile",
      line="Une BMW M2 bleue, un T-shirt oversize et une lumière de parking : un shooting auto au style urbain.", img=M(14,17,13)),
]
# vidéos supplémentaires, rangées par catégorie
EXTRAS = {
 "hotels":    [4,5,8,10,12,33],
 "spas":      [0,1,2,6],
 "restos":    [9],
}

# contenus où Alicia apparaît (pour ne pas les coller entre eux)
ME = set("""selina-0 selina-1 V:selina-0 kanha-1 kanha-6 V:w20 V:w26 V:w30 V:w29 lexus-0 lexus-1 lexus-2
scape-1 scape-2 scape-3 sv-0 cretya-1 cretya-2 cavaliers-0 cavaliers-1 cavaliers-2 okuta-0 seaesta-1 V:bleumathis-0
V:begude-entier aquabella-0 aquabella-1 aquabella-2 ouzoud-0 ouzoud-1 ouzoud-2 V:ouzoud-1 riad-1 dromadaire-1
wlm-0 V:wlm-0 aizu-1 aizu-2 V:aizu-vlog hana-0 V:hana-0 V:w22 V:w32 so-0 ol-6 tc-2 ez-4 vr-6 lm-0 lm-2""".split())

# dromadaire de Selina -> Activités
for _p in PLACES:
    if _p['id'] == 'selina' and 'selina-2' in _p['img']: _p['img'].remove('selina-2')
    if _p['id'] == 'dromadaire' and 'selina-2' not in _p['img']: _p['img'].append('selina-2')

# retirés : ol-6 (robe jaune), mb-0 (vue côte) -> Maybourne logement supprimé
for _p in PLACES:
    if _p['id'] == 'oliveraie' and 'ol-6' in _p['img']: _p['img'].remove('ol-6')
PLACES = [_p for _p in PLACES if _p['id'] != 'maybourne']
GALLERY = [g for g in GALLERY if not str(g).startswith('maybourne')] if isinstance(GALLERY, list) else GALLERY

# retiré : vidéo vr1 (chambre Rothschild)
for _p in PLACES:
    if _p['id'] == 'rothschild' and 'vr1' in _p['vid']: _p['vid'].remove('vr1')

# ---------- Décembre 2026 : uniquement des vidéos montées ----------
# On retire toutes les vidéos brutes (non montées). On garde les vidéos montées :
# vlogs (begude-entier, aizu-vlog), vidéo musicale des Minimes (minimes-0), Komodo (kanha-0, fond de l'accueil)
# + les 11 vidéos montées envoyées par Alicia (e01 à e11).
_KEEP = {"begude-entier", "aizu-vlog", "minimes-0", "kanha-0"}
for _p in PLACES:
    _p['vid'] = [v for v in _p['vid'] if v in _KEEP]
_ADD = {"begude": ["e01"], "rothschild": ["e02"], "lexus": ["e03"], "kanha": ["e07"], "scape": ["e10"]}
for _p in PLACES:
    _p['vid'] += _ADD.get(_p['id'], [])
PLACES.append(dict(id="recap-asie", cat="activites", name="Récap Asie", handle="", where="Asie", line="", img=[], vid=["e04"]))
PLACES.append(dict(id="zante", cat="activites", name="Excursion en bateau à Zante", handle="", where="Zakynthos, Grèce", line="", img=[], vid=["e05"]))
PLACES.append(dict(id="recap-maroc", cat="activites", name="Welcome to Morocco", handle="", where="Maroc", line="", img=[], vid=["e06"]))
PLACES.append(dict(id="streetfood-kl", cat="restos", name="Street food", handle="", where="Kuala Lumpur, Malaisie", line="", img=[], vid=["e08"]))
PLACES.append(dict(id="recap-indonesie", cat="activites", name="You and me, Indonesia ?", handle="", where="Indonésie", line="", img=[], vid=["e09"]))
PLACES.append(dict(id="plage-nb", cat="activites", name="", handle="", where="", line="", img=[], vid=["e11"]))
# lieux devenus vides (ni photo ni vidéo) : retirés
PLACES = [_p for _p in PLACES if _p['img'] or _p['vid']]
EXTRAS = {}
HERO = ["e10", "minimes-0", "e03"]
ME |= set("V:e05 V:e06 V:e07 V:e08 V:e09 V:e11".split())
