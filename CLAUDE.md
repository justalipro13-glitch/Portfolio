# Portfolio d'Alicia Bedu — notes pour Claude Code

Site portfolio de créatrice de contenu UGC voyage & lifestyle + modèle photo.
En ligne : https://justalipro13-glitch.github.io/Portfolio/ (GitHub Pages, branche `main`, dossier racine).
Toute modification poussée sur `main` est publiée automatiquement en 1 à 2 minutes.

**Toujours répondre en français à Alicia**, phrases courtes, sans jargon technique.

## Structure

- `index.html`, `runtime.js`, `fx3d.js`, `media/` : **le site publié** (généré, ne pas éditer à la main).
- `source/` : **les fichiers de travail** qui fabriquent le site.
  - `places.py` : tous les lieux (catégorie, nom, ville/pays, photos, vidéos), les shootings modèle (`SHOOTS`), la galerie « Aperçu de mon univers » (`GALLERY`), les photos où Alicia apparaît (`ME`).
  - `p_*.html` : morceaux de page (hero, vlogs, modèle, légal, preuve « Petite communauté, grand impact »…).
  - `p_script.js` : logique (catégories, mélange des photos, fenêtres, ordre du menu `SECTIONS`, etc.).
  - `p_i18n.js` : traductions FR → EN (le bouton FR / EN traduit le texte exact ; toute nouvelle phrase doit y être ajoutée).
  - `build.py` puis `build2.py` (appelé à la fin de build.py) puis `build3.py` (appelé à la fin de build2.py) : assemblent `project/Main.dc.html`.
  - `build3.py` : refonte « crème & sable » (palette, photos de l'accueil, styles) et écrit `project/intro.html` (animation d'ouverture, insérée par `export/make.py`).
  - `build4.py` (appelé à la fin de build3.py) : touches éditoriales — rose poudré, signature manuscrite « Alicia » (police Pinyon Script) sur l'accueil et sous « Qui suis-je », grilles photo en **mosaïque** (une grande photo toutes les 9 sur ordinateur, toutes les 6 sur mobile), cadres fins au survol, aperçu vidéo au survol des vignettes (code dans `export/fx3d.js`).
  - `build5.py` (appelé à la fin de build4.py) : refonte d'après les **4 vidéos de référence d'Alicia** (portfolios UGC TikTok) — titres de section en capitales condensées **Oswald** + mots en script **Pinyon Script** (le `<em>` des titres), accent **bordeaux** `#7B2D3B` (remplace le sable), accueil = une grande photo (Scape Valley, fenêtre/serviette) avec « Alicia Bedu » en script, qui se resserre en cadre arrondi au défilement (`--hp` dans fx3d.js), accroche « Je fais vivre vos… » déplacée juste sous l'accueil, « Ils m'ont accueillie » en nuage de noms (polices mélangées), chiffres sur fond clair, contact bordeaux profond avec bandeau de photos.
  - `export/make.py` : transforme `Main.dc.html` en site statique à la racine du dépôt.
  - `ids.txt` : clé de média → identifiant ; `blobmap.json` : identifiant → fichier dans `media/`.

## Construire et publier

```bash
cd source
python3 build.py          # assemble la page (lance aussi build2.py)
python3 export/make.py    # écrit ../index.html, ../runtime.js, ../fx3d.js
cd ..
git add -A && git commit -m "…" && git push
```

Ajouter une nouvelle photo/vidéo : la mettre dans `source/assets/`, créer un identifiant hexadécimal de 32 caractères,
ajouter `clé identifiant` à la fin de `ids.txt` et `"identifiant": "assets/fichier.jpg"` dans `blobmap.json`,
puis référencer la clé dans `places.py`. Vidéos : H.264 **8 bits** (`-pix_fmt yuv420p`), **avec le son** (`-c:a aac -b:a 128k`) pour les montages,
`ffmpeg -i in.mov -t 30 -vf scale=540:-2,fps=30 -c:v libx264 -preset veryfast -crf 26 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4`
+ une image d'aperçu `.jpg`.

## Décisions prises avec Alicia (à respecter)

- **Ordre des sections** : Accueil → Accroche (« Je fais vivre vos… ») → « Ils m'ont accueillie » → Qui suis-je (le bloc « Ce que j'ai déjà vécu » a été **supprimé** à la demande d'Alicia) → Expériences → Aperçu de mon univers (deux bandes de photos qui défilent) → Ce que j'apporte → Ali Travel → Modèle photo → **bloc chiffres** : Petite communauté, grand impact (barres comparatives expliquées) + Mes chiffres + Mes réseaux → Comment on travaille → Contact (e-mail + WhatsApp seulement : les liens réseaux sont retirés du contact, à la demande d'Alicia).
- **Expériences** : rangées par catégorie (Logements, Spas & bien-être, Activités & découvertes, Restaurants), **jamais par lieu**. Dans chaque catégorie : **toutes les photos puis toutes les vidéos** (même ordre partout). Pas de compteurs, pas de descriptions. Les noms de lieux n'apparaissent qu'à l'ouverture d'une photo. Lieux sans nom (restaurants inconnus) : rien n'est affiché.
- Photos mélangées : jamais deux photos du même lieu côte à côte ou l'une au-dessus de l'autre, et jamais deux photos d'Alicia collées.
- Sélection affichée (2 rangées de photos, 1 de vidéos) + bouton « Voir tout (N) » ; un onglet de catégorie montre tout.
- **Modèle photo** (11 déc. 2026) : **plus de catégories ni d'onglets** — tous les shootings **mélangés** dans une seule mosaïque (tour à tour un shooting après l'autre, bar Aquabella puis T-shirt NUNO en premier), 18 photos (12 sur mobile) + « Voir tout ». But d'Alicia : donner l'impression d'un vrai book pro avec beaucoup de marques. Code : fin du calcul de `mGroups` dans p_script.js. Marques : Tennis Club Queirel, Olfazeta, NUNO Signature, NSK Consult Cars, Hôtel Aquabella, DivaGlam.
- **Uniquement des vidéos montées** (déc. 2026) : toutes les vidéos brutes ont été retirées (bloc en fin de `places.py`). Vidéos montées e01 à e12 (e12 = montage Sezame / Couvent des Minimes) + vlogs + Minimes (kanha-0, bateau vu du ciel, retiré à sa demande). Ne jamais remettre de vidéo brute. Les vidéos ne sont **plus rangées par catégorie** : toutes réunies dans un bloc « Mes vidéos » à la fin des Expériences (onglet dédié), les catégories ne montrent que les photos (choix d'Alicia : pas assez de vidéos pour l'instant).
- **Son** : toutes les vidéos se lisent **avec le son** quand on les ouvre en grand (`sound=True` dans build.py) ; les montages sont encodés avec l'audio (AAC). « Welcome to Morocco » (e06) retiré du site à la demande d'Alicia. Les aperçus en lecture automatique restent muets (Safari). **Pas de musique ajoutée** par nous (droits d'auteur).
- Section **« Vlogs voix off » supprimée** (déc. 2026, fin de `build3.py`) : les vlogs restent visibles dans « Mes vidéos ».
- Mentions légales : **pas de SIRET ni d'adresse**, **pas de mention de la loi influenceurs 2023** (choix d'Alicia).
- Fond Ali Travel : photo coucher de soleil Komodo (retournée en miroir). Ombres de palmiers en fond, coupées seulement par les bords de l'écran.
- Alicia **n'a pas aimé** : le diaporama plein écran « immersion » (supprimé), les dessins de palmiers, les éléments coupés au milieu de la page.
- **Style (11 déc. 2026, actuel)** : inspiré des 4 vidéos de référence (crème, titres condensés + script, bordeaux, photos mises en scène) — voir build5.py. Ancien style : crème & sable (inspirations : portfolios UGC luxe épuré + animé). Titres en Cormorant Garamond. Animation d'ouverture ~3 s une fois par visite (cliquable pour passer). Accueil plein écran en 3 colonnes de photos verticales en fondu (photos verticales = floues en plein écran large) avec « ALICIA BEDU ». Menu transparent sur l'accueil puis crème.
- Mosaïque : le mélange des photos (`mosaicNb` dans p_script.js) simule la vraie disposition pour éviter deux photos d'Alicia ou du même lieu côte à côte. Si on change les règles de taille dans build4.py, changer aussi `mosaicNb`.
- Mode 3D sans librairie (CSS + `fx3d.js`) : cartes qui s'inclinent, parallaxe des téléphones de l'accueil.

- **Déc. 2026 (suite)** : cadres fins au survol retirés ; badges « Modèle photo » / « Passionnée de voyage » du portrait retirés (fin de build5.py) ; noms corrigés « Impérial Lexis » et « Clear Café Ubud ». Nouvelle **animation d'ouverture** (fin de build5.py, remplace celle de build3) : fond crème, « Alicia Bedu » écrit en script bordeaux, petite fenêtre photo qui enchaîne 5 lieux puis s'ouvre en plein écran sur la photo de l'accueil (raccord direct), ~4,3 s, une fois par visite, clic pour passer.

- **Texte « Qui suis-je »** réécrit avec Alicia le 11 déc. 2026 (fin de build5.py, traductions dans p_i18n.js). **Diplôme** : la carte « Certifiée en community management » est cliquable (`data-dip`) et ouvre le diplôme (media/diplome-cm.jpg, mis en paysage) avec un effet de papier qui se défroisse (code dans project/intro.html, écrit par build5.py).

- **Expériences** : plus aucun texte sous le titre « Des lieux que j'ai vraiment vécus » (choix d'Alicia, fin de build5.py).
- **Aperçu de mon univers** (11 déc. 2026) : **3 bandes** de photos (galA/galB/galC dans p_script.js, chaque série répétée 4 fois) qui défilent toutes seules ET qu'on peut faire glisser au doigt / à la souris ; le défilement auto reprend 2 s après. Code du mouvement dans project/intro.html (écrit par build5.py), styles `.g3rows`.

- **Modèle photo** : la photo du bar (m36) est la 1re (en grand) de « Hôtels & bars » ; NUNO (T-shirt keffieh, m40) passe avant Olfazeta pour être la 1re (en grand) de « Marques & produits » (choix d'Alicia).
- **Ouverture toujours en haut** : le navigateur ne garde plus la position de défilement au rechargement (scrollRestoration manual + retour en haut, dans intro3.py), sauf si l'adresse contient un #.
- **Accroche « Je fais vivre vos … à travers mon regard. »** : sur une seule ligne ; la place du mot qui change s'ajuste à sa largeur (variable --hw sur <html>, mesurée dans project/intro.html) pour éviter les trous. Marge intérieure autour du mot (padding + marge négative) pour ne pas couper les boucles de l'écriture (V, S, H). « Je fais vivre vos » reste immobile (bloc de la largeur de la phrase la plus longue, --ilw), le mot change à gauche et la fin de phrase glisse : avant, toute la phrase bougeait (Alicia : « ça fait des bugs »).
- **Soleil du menu** : dessin fin (cercle + 16 rayons fins, doré #D4A55A), fin de build5.py — Alicia trouvait l'ancien trop « emoji ».
- **Animation d'ouverture v3** (11 déc. 2026, `source/intro3.py`, appelée dans build5.py) : galerie de souvenirs — 3 rangées de polaroïds (photos de `GALLERY` avec le nom du lieu) qui défilent en fond, teinte un peu rétro + grain, « Alicia Bedu » écrit à la main au centre ; ~6 s, « Toucher pour entrer ». Alicia n'aimait pas les gros zooms sur les photos de la v2.

- **Expériences** : photos mises en avant `PINNED` (p_script.js : singe Monkey Forest, buggy WLM avec Nathan) placées dans les 9 premières ; une grande photo en toute fin de liste redevient petite (CSS fin de build5.py + `mosaicNb`) pour éviter les trous.
- **Bandeau photos du contact** : liste `cstrip` (p_script.js) = photos 0,1,2,3,5,9 de GALLERY (maillot Cretya à la place de la serviette, Bleu Mathis sans Alicia en dernier).
- **Mes vidéos** : 10 vidéos visibles avant « Voir tout » (ordinateur et mobile). Vidéo ouverte en grand : lue **une seule fois** (plus de boucle, `loop` false dans p_modal.html). minimes-0 retiré (doublon). Fin « CapCut » / écran noir coupée sur e12 (14,07 s) et aizu-vlog (48,67 s) — vérifier la fin de toute nouvelle vidéo.
- **Galerie (3 bandes)** : photos entières, sans recadrage (hauteur fixe, largeur naturelle), nom du lieu toujours affiché en bas.

- **Diplôme retiré** (16 déc. 2026) : la carte « Certifiée en community management » ouvre seulement un **QR code** de vérification (media/qr-diplome.png, lien certiplace.fr) + lien cliquable. L'image du diplôme a été supprimée du dépôt.
- **Son / boucle** : le script de lecture auto (export/make.py) ne relance plus jamais la vidéo ouverte en grand (fenêtre `[role=dialog]`) ni une vidéo terminée ; plus d'attribut `loop` dans p_modal.html.

## Leçons techniques (Safari / iPhone)

- Safari bloque si trop de `<video>` sont chargées en même temps : les vignettes vidéo des grilles sont des **images** ; la vidéo ne se charge qu'à l'ouverture.
- Les vidéos H.264 10 bits ne passent pas sur Safari : toujours encoder en 8 bits.
- Chaque vidéo a une image de secours en dessous (poster en `<img>`).
- Le runtime (`export/runtime.js`) ré-applique les attributs à chaque rendu : pour un style piloté en JS, mettre `data-3d` sur l'élément ou passer par une variable CSS sur `<html>`.
- Les médias ont un `?v=` pour éviter le cache.

## Coordonnées affichées

Email justali.pro13@gmail.com · WhatsApp 06 38 10 45 52 · Instagram @aliibdu · modèle @justali.modele · TikTok @justali.travel (nom affiché « ali.bdu », 5 726 abonnés, 176,2 k j'aime au 26 déc. 2026 → site : +5 700 / +176k) · Ali Travel @justali.voyages.
