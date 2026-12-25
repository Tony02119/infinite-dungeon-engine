# Infinite Wood · moteur vidéo (reconstruit le 2 nov. 2026)

Ce dossier refait les épisodes d'Infinite Wood en vidéo verticale 1080×1920 à 30 i/s : le village vu du ciel, le HUD, les sous-titres, les cartes, la musique et les bruitages. Le monde vient des données récupérées dans le site, complétées avec le Jour 4.

## Dépôt de ce dossier dans une nouvelle conversation

Joins `infinite-wood-moteur.zip` et demande : « décompresse le moteur Infinite Wood et fais l'épisode du Jour N ». Il suffit de Node, Playwright (déjà installé avec Chromium), Python 3 avec numpy et scipy, et ffmpeg.

## Fabriquer un épisode

```bash
cd iw-engine
node engine/render.js check  episodes/day5/episode.json            # contrôle du rythme et des sous-titres
node engine/render.js stills episodes/day5/episode.json $PWD/out/day5/board 0.5 3 6 ...   # planche de contrôle
node engine/render.js video  episodes/day5/episode.json $PWD/out/day5/video.mp4 2         # image (2 navigateurs en parallèle, ~6 i/s)
python3 -I tools/sound.py    episodes/day5/episode.json out/day5/mix.wav                  # musique, ambiance, bruitages, voix
python3 -I tools/finalize.py out/day5/video.mp4 out/day5/mix.wav out/day5/infinite-wood-day5.mp4  # encodage + contrôles
```

`finalize.py` vise −14 LUFS, un pic à −1 dB, une luminosité moyenne de 50 à 60 sur 255, sans image noire ni figée, et affiche le résultat.

## Les fichiers

| Fichier | Rôle |
|---|---|
| `engine/closeup_original.js` | Le dessinateur du village récupéré tel quel dans le site (sol, rivière, champs, arbres, maisons, mur, portes, tours, marché, hôpital, personnages). Ne pas modifier. |
| `engine/parts/day4.js` | Ajouts du Jour 4 : anneau de 5 360 maisons, Great Hall, colline et grottes des gobelins, boue, mémorial aux 214 bougies, tête du chef, armées (chevaliers, mages, gobelins, chef, villageois), nuit et lumières, étiquettes. |
| `engine/parts/render_api.js` | L'ordre de dessin d'une image et l'API `IW.load / IW.frame`. |
| `engine/build_iw.py` | Assemble `engine/iw.js` à partir des trois fichiers ci-dessus. À relancer après chaque modification de `parts/`. |
| `engine/overlay.js` | HUD (jour, heure, villageois, maisons, compte à rebours du Roi Dragon en 7 segments, règles), sous-titres Anton avec `*jaune*` et `!rouge!`, carte titre, cartes (abonnés, commentaire, pilule, règle, vote, « same rules », étiquette). |
| `engine/timeline.js` | Transforme `episode.json` en état image par image (caméra, nuit, foules, effets, overlays). |
| `engine/render.js` | Rend les images dans Chromium sans écran et les envoie à ffmpeg. |
| `tools/build_village.py` | Construit `data/day4.json` et `data/village.json` (toutes les maisons : numéro, propriétaire, position, jour, état). |
| `tools/sound.py`, `tools/finalize.py` | Son procédural + voix, puis encodage et contrôle qualité. |
| `data/wd.json`, `data/c3.json` | Les données du monde récupérées dans le site (forêt, Jours 1 à 3, sprites, textures). |
| `episodes/day4-recap/episode.json` | Exemple complet : teaser de 30 s du Jour 4. Point de départ pour le Jour 5. |

## Coordonnées utiles (unités du monde, y vers le bas = sud) — mesurées dans la vidéo du Jour 4

- Cabane du fondateur (0, 0) · tour centrale (0, −100) · feu de camp (−14, 60)
- Mur : rayon 1 248, 8 portes, porte principale au nord · ancien sud brûlé : rasé en pelouse au Jour 4
- Great Hall des Stone Shields : murs x −102…102, y 1 004…1 091 (derrière la porte sud) · place aux 6 lampes y 1 132…1 176
- Mémorial (Règle n° 5) : cercle de bougies autour de la tête du chef, centre (36, −52), rayon 26
- Anneau du Jour 4 : 5 360 maisons sur les rangées 1 762, 1 780, 1 798, 1 852, 1 870, 1 888, 1 942, 1 960, 1 978, bandes de champs 1 891…1 921 et 1 981…2 011 (mêmes règles que le Jour 3, retrouvées dans les données)
- Terre des gobelins (au sud, de l'autre côté du ruisseau) : clairière (−468, 2 573, r 150) + (−181, 2 598, r 152), pont (−232, 2 455), première grotte (−504, 2 737), seconde grotte (−171, 2 757), dalle griffée (−82, 2 748), empreinte dans la boue (−226, 2 712), colline (−347, 3 126, rayon 380)
- Ruisseau des gobelins et rivière au sud : relevés sur la carte du site et dans la vidéo (data/c4.json)
- Zoom caméra `z` : 0,2 = tout le village · 1 = quartier · 2,5 à 5 = gros plan

Comment c'est mesuré : la caméra de chaque image de référence est recalée sur le tracé de la rivière (erreur moyenne 0,4 à 3 px), puis les bâtiments sont relevés en coordonnées du monde. Outils : tools/build_day4.py (monde), tools/build_village.py (bâtiments), tools/blend_tiles.py et engine/tiles.js (carte du site), engine/build_site_closeup.py (vue rapprochée du site).

## Écrire `episode.json`

- `duration`, `fps`, `night` (0 = jour, 1 = nuit noire), `vignette`
- `title` : `{ t0, out, text }` → « INFINITE WOOD / DAY 5 »
- `hud` : `day`, `clock` (clés `[t, "4:20 AM"]`, interpolées), `villagers`, `houses`, `dragon`, `rules` (clés `[t, valeur]`), `deltas` (« −214 »), `dragonPulse`
- `shots` : `t0`, `t1`, `cam` (clés `[t_local, x, y, z]`), `night`, `show` (`hall`, `goblin`, `memorial`, `pike`, `body`, `caveEyes`, `firstCaveLit` ; `false` pour masquer), `built4` (nombre de maisons du Jour 4 déjà construites, pour les faire apparaître), `crowds`, `fx`, `labels`, `shake`, `drift`, `wide` (le plan large avant 6 s), `spectacle`
- `crowds` : `kind` = `knight` | `mage` | `goblin` | `chief` | `villager`, et `shape` = `arc` (cx, cy, r, a0, a1, rows, gap) | `block` (x, y, w, h) | `column` (path, p de 0 à 1, width, spacing) | `points`, `n`, `alive` (part encore debout), `torch`, `moving`. Chaque paramètre s'anime avec `keys: [[t, {r: 190}], [2.2, {r: 70}]]`.
- `fx` : `volley` (salve d'éclairs des mages), `bolt`, `burst`, `fire`
- `captions` : `{ t0, t1, text }`, 1 à 4 mots, `\n` pour couper, `*jaune*`, `!rouge!`
- `cards` : `comment` (user, likes, text, typing), `stats` (count, line1, line2, pill), `pill`, `rule`, `vote`, `rules`, `label`
- `flashes` : instants des flashs blancs · `fadeOut`
- `audio` : `music.sections` (`hook`, `build`, `battle`, `sad`, `silence`, `end`), `sfx` (`impact`, `boom`, `whoosh`, `pop`, `tick`, `bell`, `zap`, `clash`, `growl`, `growl_low`, `march`, `hush`), `voice` (`[["take-01.mp3", 0.4], …]`, fichiers ElevenLabs posés à côté de l'épisode)

## Ce qui diffère de l'ancien moteur

- Les personnages des foules sont des pions simplifiés : le code des chevaliers et gobelins en gros plan n'a pas été retrouvé.
- Le relief de la colline est généré (même silhouette et même position que dans la vidéo, texture différente).
- Les maisons du Jour 4 suivent exactement les règles du Jour 3 ; l'ordre des couleurs de toits est reconstitué.

## Jour 5 (ajouté le 3 nov. 2026)

- `tools/build_day5.py` → `data/c5.json` (1 600 maisons sur les rangées 2 032 / 2 050 / 2 068, bande de champs 2 071…2 101, forêt dégagée) et `data/day5.json` (bars, crédits, indice).
- `engine/parts/day5.js` : les deux bars (ouest −470, 905 · est 480, 885 ; construction `bar_west`/`bar_east`, vue en coupe `cut_west`/`cut_east`, `cheers`), la pierre (`wallStone` balaie le mur depuis la porte nord ; `founderStone`, `forgeStone`, `kitchenStone`, `campStone` en fondu de bas en haut), l'espion (`spy: {a, u}` grimpe le mur est), poussière, étincelles, oiseaux, ombres de nuages, empreinte n° 2 (130, 2 186).
- `episode.json` accepte maintenant `data` (fichiers du monde), `set` (état libre par plan, valeurs ou clés `[[t, v, easing]]`), `shakes` (`[[t, amplitude]]`), des flashs `[t, intensité]`, les cartes `mlc` (MOST LIKED COMMENT ✓) et `endcard` (FOLLOW FOR DAY N).
- Montage sur la voix : `tools/make_day5v2.py` lit `episodes/day5/voice/phrases.json` (prises resserrées par `tighten.py`) et place chaque plan et chaque sous-titre sur une phrase. **Toujours écrire la voix et attendre les MP3 avant de monter.**
- Son : `IW_VOICE_GAIN=3.8 python3 -I tools/sound.py …` (voix ≥ 8 dB au-dessus du fond).

## Jour 6 (ajouté le 4 nov. 2026)

- `tools/build_day6.py` → `data/c6.json` (1 300 maisons : fin de la rangée 2 068 puis rangées 2 122 et 2 140, depuis le sud-ouest, donc vers l'ouest) et `data/day6.json` (cathédrale, 113 maisons écrasées de l'ouest, troisième empreinte, route de la caravane).
- `engine/parts/day6.js` : la cathédrale (`cathedral` 0→1 : plan doré, colonnes, murs et arcs-boutants, toits, flèche ; `rose` allume la rosace ; `bells` sonne), unités `troll` (`smash`, `hit`), `cart` (caravane), `wounded` (`glow` = soigné), maisons écrasées (`crushN`), effets `arrows`, `lightning`, `wave`, `heal`, l'espion sur le toit (`roofSpy`).
- Montage : `tools/make_day6.py` (12 prises dans `episodes/day6/voice`). Les sous-titres ne coupent plus jamais une mise en forme `*…*` / `!…!`.
- `tools/finalize.py` : si l'image est trop claire, une correction gamma sur la luminance seule (les couleurs et le blanc des sous-titres sont préservés).

## Jour 16 (ajouté le 13 nov. 2026) : The Beast Tamers

- `tools/build_day16.py` → `data/c16.json` (80 maisons sur les rangées 2 384 / 2 406, `day15_count`, clairière de la cour de la guilde) et `data/day16.json` (cour de la guilde en 3 000, 760 ; lieux des bêtes : loups −500, −12 600 · griffon 20 600, −2 300 · golem 19 300, 10 300 · cerf 13 400, −13 300 · lisière de la Forêt Noire −10 400, −5 190 · bêtes de la nuit −10 560, −5 810 ; piste du chaman ; cinq nids de rats ; crédits).
- `engine/parts/day16.js` (liste de dessin n° 43, `unit16`) : unités `wolf` (`k sit bow growl howl tame breath`), `griffin` (`z` hauteur de vol, `sz` hauteur du sol sous l'ombre, `rider` 1 commandant · 2 second · 3 archer, `perch`, `aim`, `flap`), `golem` (`wake` 0→1, `smash` 0→1 poings levés →2 frappe, `tame` yeux orange→cyan), `stag` (`heal`), `tamer` (`hero` 1 fondateur · 2 commandant à pied · 4 maître du golem, `hand`, `kneel`, `z`).
- Clés d'état : `built16`, `yard16` (la cour se construit), `tame16` (colliers de runes), `rune16` (cercle de pierres), `nests16` (0→5 nids écrasés), `trail16` (piste verte), `beast16` (0→1 : yeux puis silhouettes), `egg16` (l'œuf qui se fend dans le nid : l'indice caché), `heal16`.
- Les clairières de `day16.json` (`clear`) retirent les arbres des biomes du Jour 15 sans trouer le sol (`clr16` dans `cell15` et `pools15`).
- `engine/timeline.js` : une étiquette peut suivre un sujet (`x1`, `y1` : position en fin de plan).
- Montage : `tools/make_day16.py` (13 prises dans `episodes/day16/voice`). Les plans de glace sont teintés (`night=NI`, `nightTint=SNOWT`) pour ne pas éblouir ; finition `IW_YMAX=72 IW_GAMMA=1.8` (73/255).
- Couverture : `tools/cover_day16.py`. Planches d'essai : `tools/test_day16.py`.

## Jour 17 (ajouté le 14 nov. 2026) : The Chosen One

- `tools/build_day17.py` → `data/c17.json` (120 maisons sur les rangées 2 384 / 2 406, `day16_count`) et `data/day17.json` (la fille dans le marais en −6 150, −520 ; les bêtes la nuit en −3 650, −60 ; crédits).
- `engine/parts/day17.js` : unité `girl` (`sit`, `kneel`, `reach`, `glow` mains qui brillent, `mark` losange doré sur le front, `look`), sol du marais avec fleurs blanches (`bloom17`). `built17`.
- `day16.js` : le cerf peut s'agenouiller (`kneel`), le loup peut être blessé (`hurt`), les bêtes de la Forêt Noire peuvent être placées ailleurs (`bx16`, `by16`).
- `overlay.js` : carte `keypage` (la page du plus vieux livre sur le dragon : son visage, `markAt`, `wordsAt` « ONE OF THE KEYS », `clueAt` une autre silhouette pendant 0,5 s).
- Dans une foule, une clé animée doit passer par `keys` (les rampes `g()` sont écrasées quand `keys` existe).
- Montage : `tools/make_day17.py` (10 prises ; la prise du cerf a été générée en dernier, renommée take-06). Couverture : `tools/cover_day17.py`.

## Jour 18 (ajouté le 15 nov. 2026) : The Shadow Clan

- `tools/build_day18.py` → `data/c18.json` (+200 maisons, `day17_count`) et `data/day18.json` (camp des elfes noirs en −10 300, −5 520 ; crédits).
- `engine/parts/day18.js` (liste de dessin n° 44) : unités `shade` (ombre à plat qui glisse, ou debout en fumée, `rise`), `shadowlord` (`hero` 1 chef écharpe rouge et deux dagues · 2 second écharpe grise et lame dans le dos · 3 conseiller parchemin et lanterne), `darkelf` (elfe noir détaillé : armure, rune, cheveux blancs, glaive ou arc, `look`), `folk` / `walker` (villageois détaillé avec longue ombre d'aube `dawn18`, `noshadow`, `hood`). Camp : tentes, feu violet, lanternes, cage vide (`cage18`, l'indice caché).
- `day16.js` : bêtes plus détaillées (écailles, fourrure, cicatrices, collier de chaîne, membranes déchirées), `sleep16` (yeux fermés, souffle), `eye16` (un œil du grand loup s'ouvre).
- `day4.js` : un villageois avec `noshadow` ne dessine pas sa petite ombre.
- Montage : `tools/make_day18.py`, couverture `tools/cover_day18.py`. Finition `IW_GAMMA=1.1`.

## Jour 19 (ajouté le 16 nov. 2026) : The Merchant Guild

- `tools/build_day19.py` → `data/c19.json` (+50 maisons, `day18_count`) et `data/day19.json` (guilde sur la place du marché en −210, 905 ; crédits).
- `engine/parts/day19.js` (liste n° 45) : maison de la guilde (`guild19`), comptoir, balance dorée, coffre (`gold19`), étagères, pluie de pièces (`coinrain19`), carte et pièce inconnue (`map19`), unité `merchant` (`hero` 1 maître · 2 second · 3 caissier, `hand`).
- Ville reconstruite : `wall19` (Grand Mur en pierre claire, bannières, braseros), `wall219` (Second Mur), `town19` (toutes les maisons dans le Second Mur en pierre et tuiles, cheminées, vague du centre vers l'extérieur), `founder19` (maison du fondateur avec tour et bannière), `clean19` (nids de rats effacés). Reconstruction de l'ouest : `rotB15` → 0, `breach15` → 0, cadavre du Roi Pourri déplacé (`rkx15`).
- Hooks : `ROOFF19` (couleur des toits sous CSSF, dans build_iw.py), `house19` / `founder19` dans render_api.js, `as2W19` dans day9.js, `stoneWrap` dans day5.js.
- Montage : `tools/make_day19.py` (les sous-titres longs sont coupés en morceaux de 4 mots au plus). Couverture `tools/cover_day19.py`. Finition `IW_GAMMA=1.4`.

## Jour 20 (ajouté le 17 nov. 2026, version 3) : The Sleeping Giant

- `tools/build_day20.py` → `data/c20.json` (+30 maisons, `day19_count`, clairières sous le géant, devant la porte sud-est et le corridor de la porte à sa main) et `data/day20.json` (`sleep` 11 500, −1 450 : la montagne où il dormait, au pied ouest de la chaîne des nains ; `path` sa route vers la ville ; `kneel` 2 375, 1 484 devant la porte sud-est du Second Mur ; `palm` 2 635, 2 004 ; `sit` 2 222, 1 388 ; `k` 26 = unités monde par unité de géant ; crédits).
- `engine/parts/day20.js` (liste n° 46) : le géant de pierre, 19 parties posées par `GPOSE` (couché = la montagne, assis, debout, agenouillé, assis contre le mur), fondu entre les poses (`gpose20`), marche (`gwalk20`), position (`gx20`, `gy20`). Pierre stratifiée (`gstone20` : dégradé, strates, lichen, mousse, fissures qui s'allument en ambre — `gcrack20` avant le réveil, puis les yeux —, neige ou chapeau de mousse), tête carrée à l'arcade lourde, yeux ambrés sans pupille (`geyes20`, `glook20` vers le nord, `gwarm20`), nez large, bouche droite, barbe de mousse ; runes spirales lumineuses sur les deux épaules ; forêt sur les épaules ; cascades depuis les épaules (`gwater20`), brume aux pieds (`gmist20`), mare et ruisseau là où il dormait (`gpool20`) ; grandes mains plates aux doigts rectangulaires, main droite au sol (`ghand20`) puis levée à l'épaule (`glift20`). Le creux qu'il laisse (`ghole20`) et le second visage endormi (`gclue20`, l'indice caché). Arbre parlant optionnel (`gtree20`, désactivé).
- `day17.js` : la fille peut tenir une pomme (`apple`).
- Montage : `tools/make_day20.py` (8 prises ; `cut()` accepte une liste de clés caméra ; les sous-titres longs se coupent à la ponctuation ; `SPLIT_AT` coupe une phrase parlée en deux). Couverture : `tools/cover_day20.py`.
- Repère : un plan de zoom `z` cadre 630/z unités de large et 1 302/z de haut (échelle 1,714 × z, COS 0,86). `CY(y, z)` place le sujet au-dessus des sous-titres.
- Construit pour la portée : image forte à 0 s, concept à 3–8 s, moins de 60 s, aucun « DAY 20 » ni allusion à l'intrigue avant 10 s.

## Jour 21 (ajouté le 18 nov. 2026) : The Ice Spirit

- `tools/build_day21.py` → `data/c21.json` (+10 maisons, `day20_count`) et `data/day21.json` (`lake` −1 150, −12 450 : le lac gelé où l'esprit se réveille, au sud de la Forêt de Glace ; `village` 700, −13 350 avec `huts`, `mines`, `soldiers` ; `gate` porte nord du Second Mur ; `wall_spot` 0, −2 640 où l'esprit se tient ; `archers` 24 archers sur le chemin de ronde nord, r 2 322 ; crédits).
- `engine/parts/day21.js` (liste n° 47) : lac gelé aux fissures lumineuses (`lake21`), huttes de glace éclairées (`vil21`), mines de cristaux avec chariots, soldats de givre (unité `frost`), l'Esprit de glace (`isx21 isy21 isz21 isk21 isrise21 iswake21 isbless21 snow21`), archers du mur nord dessinés au-dessus de tout (`arch21`, `archz21` 112, `archel21` flèche bleue, `archaim21`), faisceaux de bénédiction (`beam21`) et aura de givre (`bless21`), deux yeux au loin dans le nord la nuit (`watch21`, `wx21`, `wy21`).
- Montage : `tools/make_day21.py` ; couverture : `tools/cover_day21.py`. Finalisation : `IW_YMAX=70 IW_GAMMA=1.4` (beaucoup de neige).

## Jour 22 (ajouté le 20 nov. 2026) : The Supreme Sorcerer

- `tools/build_day22.py` → `data/c22.json` (aucune maison : +0 abonné) et `data/day22.json` (`tower` 3 000, −500 : la tour d'entraînement dans la cour de l'école de magie ; `dome` centre 0, 0, rayon 3 500, hauteur 2 600 ; `frozen` objets figés en l'air ; `arrive` 3 000, −110 sur l'avenue de l'école ; crédits).
- `engine/parts/day22.js` (liste n° 48) : temps figé (`freeze22`, pluie suspendue, onde dorée `rip22`, objets `things22`), tour qui tombe et se remonte (`tow22`, `rew22`), cercle d'horloge au sol (`ring22`), dôme de temps (`dome22`, `dglow22`), flèches arrêtées sur le dôme (`arrows22`), yeux du nord qui détournent le regard (`eyes22`, `look22`), unités `sorc` (le sorcier, halo d'horloge, bâton à sablier, `cast`), `protege`, `oldbow` (le vieux sorcier qui s'incline, `bow`).
- Montage `tools/make_day22.py`, couverture `tools/cover_day22.py`. Finalisation `IW_YMAX=72 IW_GAMMA=1.32`.

## Jour 23 (ajouté le 21 nov. 2026) : Game Over

- Histoire choisie par Tony : le gobelin @digby_ker25 était un traître, il brise le sablier du sorcier, le dôme tombe, le compte à rebours passe à 0, le Roi Dragon brûle tout, tout le monde meurt (même le fondateur), puis le monde réel : une ville, une fenêtre, un homme enlève un casque VR. Vote : RESTART ou NEW GAME.
- `tools/build_day23.py` → `data/c23.json` (aucune maison, chemin dégagé au sud) et `data/day23.json` (sablier 70, 40 ; porte sud ; archers du mur sud ; chiffres : 23 090 affichés, 22 990 réels, 20 931 morts).
- `engine/parts/day23.js` (liste n° 49) : gobelins détaillés (unité `gob` : `hood cloak torn scar blade lantern ranger cmd flower`), le fondateur (`founder`), passage du dôme (`pass23`), sablier (`hg23`), dôme qui se fissure et tombe (`crack23`, `fall23`), le Roi Dragon vu de dessus (`dkx23 dky23 dkz23 dka23 dks23 dkfire23 dfx23 dfy23 dkflap23`), la ville brûlée (`raze23 rzx23 rzy23` : maisons en ruines et arbres calcinés dans le rayon ; `fire23 ash23 smoke23`), cabane dans la neige (`cabin23`, inutilisée). render_api : mode `real23` (le monde réel, voir la version 2) et brûlage des maisons/arbres.
- Montage `tools/make_day23.py` (23 prises, 160 s), couverture `tools/cover_day23.py`.

## Jour 23, version 2 (21 nov. 2026) : la 2.5D partout

Refonte du design avec les skills motion-design, kinetic-typography, beat-sync-editing et isometric-animation.

- **Monde réel en isométrie vraie** : `engine/parts/real23.js` (fonction `renderReal23`). Axes au sol à ±30°, aucune perspective, chaque bloc ombré depuis une seule lumière fixe (dessus clair, face gauche moyenne, face droite sombre). La caméra du plan donne le point du sol au centre de l'image (`cam.x`, `cam.y`, en mètres) et `cam.z` = pixels par mètre. Pour viser un point en hauteur, replier la hauteur dans x et y : centre = (X − Z, Y − Z) (voir `RW()` et `CW()` dans `make_day23.py`).
  - La ville : grille de rues (pas de 56 m), immeubles en brique, béton et verre, fenêtres en textures répétées, lampadaires, arbres, voitures, centre-ville de tours au nord-ouest. Clés : `grid23` (la grille se dessine depuis son immeuble), `build23` (les tours montent par ordre de distance, back.out), `lights23` (vague de lumières), `vr23` (des fenêtres passent au cyan : d'autres joueurs avec un casque).
  - Son immeuble (15 étages, studio au 5e) : `open23` = vue éclatée (les murs avant glissent, les étages du dessus montent de 14 m).
  - Le studio (9 × 6 m, meubles triés par profondeur) : lit, homme (`wake23` couché → assis, `hold23` casque levé, `look23`, `blink23`), visière `visor23` (0 cyan, 1 rouge GAME OVER), téléphone `phone23` `buzz23`, notification `note23` (monte, compteur jusqu'à 23 090), calendrier des 23 jours `cal23`, sablier doré brisé `hgglow23`, fenêtre avec lune et dragon `wing23`, écran `mon23` (GAME OVER → menu), hologrammes RESTART / NEW GAME `holo23 pickR23 pickN23` et mini-mondes `miniR23 miniN23`, `dim23`.
- **Profondeur partout** : `engine/parts/post23.js`, appelé après chaque image (village et monde réel). `tilt23` = flou de bascule en px (bande nette `tiltc23`, `tiltw23`) ; `fg23` = particules au premier plan sur 3 couches de parallaxe (`embers`, `ash`, `mist`, `dust`, `bokeh`), densité `fgn23`, ancrées sur la première caméra du plan (`fgx23 fgy23 fgs23`, posées automatiquement par `make_day23.py`). Dans le village, `black23` assombrit jusqu'au noir.
- **Caméra** (`timeline.js`) : `logz: true` sur un plan = zoom interpolé en log et position calculée pour que la cible glisse en ligne droite à l'écran (travelling de la ville entière jusqu'à une pièce sans balancement) ; `px: true` = `drift`, `shake` et `shakes` en pixels d'écran. Nouvelles courbes : `expo`, `back`, `inout`, `sine`. Les caméras en liste gardent leur courbe par clé.
- **Sous-titres cinétiques** : `"kinetic": 1` dans `episode.json`. Chaque mot monte hors d'un masque (110 % → 0, ease-out expo, 0,26 s), mots décalés de 50 à 140 ms selon la durée parlée, mots jaunes et rouges qui pulsent, rouges qui tremblent. Nouvelle carte `vote` (`head`, `a`, `b`, `pill`) : lettres révélées une par une.
- **Musique calée sur les impacts** : les sections commencent sur les coups (le temps fort tombe dessus) : le sablier brisé, le compte à rebours à zéro, « A CITY. », « YOU DECIDE. » ; quasi-silence (`silence`) sur le noir.
- `node engine/render.js video <ep> <out> 2 <t0> <t1>` rend seulement l'intervalle [t0, t1).

## Infinite Dungeon · Jour 1 (22 nov. 2026) : « Day one... again »

Nouvelle série née du vote du Jour 23 : NEW GAME (@cecile._.chen, « New game », 72 likes). Même principe, autre jeu : cette fois, on est les monstres.

> **Version livrée le 22 nov. au soir (décor version 3, règles validées par Tony, épisode remonté : 123,4 s, 58 plans).** Demandes de Tony après la première version : le Cœur tout au fond, une grotte comme entrée, une montagne plus large, un tunnel en spirale « comme les amortisseurs de voiture », et de nouvelles règles. Ce qui diffère de la première version :
> - `DGK` : bloc de 46 × 46 × 88 m ; `cv` la grotte (`dgCave`, repère `dgCaveW(travers, vers nous, hauteur)`) ; montagne de 38 m de large (`dgMountain`) ; salle du Cœur à l'angle tout en bas (corniche −61 m, sol −65,5 m, plafond −55,3 m), un brasero dans la bouche du tunnel éclaire la corniche (clé `dgTorch`).
> - `DGK.sp` : le tunnel en spirale. Axe (−a, −a), rayon `R`, rayon du tube `r`, sol à `f·r` sous l'axe du tube, marcheurs au rayon `w` ; `turns` tours entiers plus le dernier quart, extrémité haute à 225° et à la hauteur `zt` sous la grotte, extrémité basse à l'angle `e0` sur la corniche. `s` = tours comptés depuis le bas ; `dgSpZ(s)` hauteur du sol, `dgSpPt(s, dr, dz)` un point, `dgSpS(spire, degrés)`. `dgSpSlots()` : les ouvertures sur les deux faces (une bande par spire, qui fait le tour de l'angle). `dgSpFacets()` : dalles et assises visibles, coupées par les faces, triées par profondeur X + Y + Z. `dgSpFade(degrés)` : le tunnel s'éteint en entrant dans la roche.
> - Marcheurs : `dgPathAt(u)` suit le chemin de surface, la grotte puis la spirale (204 m) ; dans le tunnel ils ne sont dessinés que dans la partie ouverte (`dgSpVis`). `zu` place Zero sur ce même chemin (sinon `zx zy zz`). `python3 -I tools/dg_path.py` imprime les repères (grotte, entrée, angle et sortie de chaque spire) ; dans un script : `from dg_path import U, at`.
> - Constructions : `DGGHOST` = dix emplacements (une chambre en plan bleu à chaque bout de chaque spire) ; `dgGhost` (combien sont visibles), `dgGmax`, `dgOrd` (ils apparaissent de haut en bas), `dgIcons` 0..3 et `dgNames` / `dgKinds` pour les trois exemples (0 piège, 1 monstre, 2 trésor, 3 salle), `dgDemo` = « YOUR BUILD ». `dgXp` : des « +1 XP » montent de Zero.
> - HUD : `hud.builds: 1` (marteau, compteur `houses` = constructions), `hud.labels: ['MONSTERS', 'BUILDS']`, `hud.evoUnit: 'XP'`. Carte `rules` : troisième règle `r3`, `s3`, `at3`. Carte `evo` : `count`.
> - `dgBrazier(x, y, t, seed, z, k, clip, taille)` pose un brasero sur un sol à la hauteur z ; `dgFlame(..., clip)` et `dgEmitC(clip, fn)` acceptent une liste de polygones.
> - Aperçu du décor seul : `python3 -I tools/dg_preview.py` → `node engine/render.js video episodes/dungeon1/preview.json out/dungeon1v3/video.mp4 2`.
> - Les prises 6 et 8 de la première version sont dans `episodes/dungeon1/voice/raw/` (hors zip).

- **Règles** (validées le 22 nov.) : point 0 = 22 990 abonnés ; 1 nouvel abonné = +1 XP pour Zero ; à 1 000 XP, Zero (gobelin) change de classe et le commentaire le plus liké choisit entre deux classes ; le commentaire le plus liké = 1 construction par jour le long du tunnel (un piège, une salle, un monstre de niveau inférieur à Zero…) ; des héros viennent chaque nuit ; le Héros Légendaire arrive au jour 100 (compteur du HUD = 100 − jour). Si le Cœur du donjon casse : game over.
- **Le diorama** : `engine/parts/dungeon.js` (`renderDungeon`, clé `dg: 1`, mêmes aides d'isométrie vraie que `real23.js`). Un bloc de montagne coupé sur deux faces (plan Y = 0 à gauche, plan X = 0 à droite) : la surface (forêt, large montagne enneigée, chemin, grotte), le tunnel en spirale autour de l'angle, la salle du Cœur à l'angle tout en bas (corniche à −61 m, sol à −65,5 m), la roche (blocs, racines, cristaux, fossiles, un lac caché). Peinture du fond vers l'avant, cavités découpées sur leur ouverture, puis **carte de lumière** : chaque surface reçoit son ambiance, chaque torche / cristal / le Cœur ajoute un halo, et la carte est multipliée sur l'image ; les émissifs (yeux, flammes, cristaux) sont redessinés par-dessus.
  - Clés : `dgAmb` (ambiance sous terre, 0,07 = noir total), `dgMoon`, `dgTorch` / `dgTorchS` (torches de la salle / de l'escalier), `dgHeart` (éclat du Cœur), `dgPhase` (battement : +1 par battement, posé par le script de montage), `dgFast`, `dgCrack` (fissures), `dgVeins` (veines rouges dans la roche), `dgDust`, `dgBlack`, `dgLk` (gain de toutes les lampes : le baisser vers 0,45 dans les gros plans de nuit pour que le noir reste autour de la torche).
  - Caméra : `cam.x`, `cam.y` = point du sol au centre de l'image, `cam.z` = pixels par mètre. `A(X, Y, Z, sx, sy, IS)` dans `make_dungeon1.py` place un point du monde à un endroit précis de l'écran.
- **Les personnages** : `engine/parts/dungeon_chars.js`. Zero (`zx zy zz zf zrun zph zears zlook zlooky zblink zmouth zfear zglow zpop zhat zcoin zsit zbang ztilt zwig`), les trois héros sur leur chemin (`hu` = mètres parcourus depuis la forêt, l'archer et le mage suivent à 1,55 m et 3,1 m ; `hrun hvis hfight hatk hfear hglint`), les squelettes (`sk` ils se lèvent, `skAdv` ils avancent), le butin (`dgGold`, `dgShield`, `dgGlint`, `dgOut` torches qui s'éteignent). Le bouclier du chevalier porte l'emblème des Stone Shields : c'est l'indice caché.
- **Les effets** : `engine/parts/dungeon_fx.js`. Visions du Cœur (`dgEvo` : 1 l'ombre de Zero, 2 orc, 3 troll, 4 vampire, 5 dragon, 5→6 il crache du feu ; le monde s'assombrit autour, silhouette cramoisie avec liseré), plans des salles à venir (`dgGhost` 0..12, `dgGmax`, `dgQ` = « ? » dans les trois premières, `dgIcons` 0..3 = piège, monstre, trésor, `dgDemo` = « YOUR ROOM »), étiquettes (`dgLab`), vision GAME OVER (`dgOver`), le Héros Légendaire au loin (`dgVista`, `lgGlow`, `lgEyes`), gros plan illustré sur la visière du casque (`vcu: 1` ; `gob23` : deux yeux de gobelin s'ouvrent dans la vitre ; `vworn` : le joueur de face, casque sur la tête ; `vnew` : NEW GAME dans la vitre ; `vdive` et `vheart` : on plonge dans la vitre vers une lueur rouge ; caméra : `cam.z` = zoom).
- **Habillage** (`overlay.js`, `timeline.js`) : HUD du donjon (`hud.dungeon`, `place`, `boxLabel`, barre d'évolution `evoName` `evo` `evoMax`), cartes `evo` (ZERO EVOLVES, deux formes, YOU PICK ONE) et `herobox` (100 → 99), `title` et `endcard` acceptent `word: 'DUNGEON'`, carte `comment` avec `badge`. Studio du Jour 23 : `don23` (il remet le casque), `grip23`, `beam23`, `vglow23`.
- **Son** (`tools/sound.py`) : bruitages `heart heart1 bones squeak ignite coins shing thud glitch evolve drip`, sections de musique `dungeon` (marche du gobelin) et `hush`, ambiance de grotte `audio.cave: [[t0, t1], …]`. Le battement du Cœur est une seule liste de temps qui pilote l'image (`dgPhase`) et le son (`heart`). `audio.voice` accepte un 3e élément par prise : un gain en dB pour une prise dite à voix basse (`VGAIN` dans `make_dungeon1.py`).
- **Voix** : 13 prises ElevenLabs, resserrées par `tools/tighten.py`, puis **alignement forcé mot par mot** : `tools/align_words.py` (pocketsphinx) lit `voice/spoken.json` et écrit `voice/words.json`. Dans `make_dungeon1.py`, `W(prise, mot)` donne l'instant d'un mot : sous-titres, coupes et effets tombent sur les mots.
- **Montage** : `tools/make_dungeon1.py` (123,4 s, 58 plans). Couverture : `tools/cover_dungeon1.py`. Planches d'essai : `tools/dg_test.py`.
- **Commandes** : `python3 -I tools/make_dungeon1.py` → `node engine/render.js check episodes/dungeon1/episode.json` → `node engine/render.js video episodes/dungeon1/episode.json out/dungeon1/video.mp4 2` (7 min) → `IW_VOICE_GAIN=4.4 IW_FX_GAIN=0.6 IW_BATTLE=0.5 python3 -I tools/sound.py episodes/dungeon1/episode.json out/dungeon1/mix.wav` → `IW_YMAX=70 python3 -I tools/finalize.py out/dungeon1/video.mp4 out/dungeon1/mix.wav out/dungeon1/infinite-dungeon-day1.mp4`.
- **Pour le Jour 2** : copier `make_dungeon1.py`, dessiner la construction votée dans `dungeon.js` à l'un des emplacements de `DGGHOST` (ou dans le tunnel), garder `DGB` et les aides `A()`, `dcut()`, `W()`, `PU()`, `PAT()`. Le HUD : `houses` = constructions (BUILDS), `villagers` = monstres, `dragon` = 100 − jour, `evo` = abonnés gagnés depuis 22 990 (modulo 1 000), en XP.

## Infinite Dungeon · Jour 2 (23 nov. 2026) : « The treasure room »

Vote du Jour 1 : **@stompie_abrahams**, « We gotta have a treasure room first to honour each kill 🔥 », **129 likes** (aimé par l'auteur). **170 nouveaux abonnés** (170 / 1 000 XP). Choix de Tony : « each kill » = les morts du village brûlé par le Roi Dragon ; une porte derrière le Cœur, un escalier qui descend, une salle au trésor deux fois plus grande que la salle du Cœur, construite par Zero ; 22 990 pièces livrées à la grotte (une par abonné du point 0, on ne dit pas par qui), descendues par les squelettes ; un voleur à minuit, tué par la patrouille dans le tunnel. Nouvelle règle : **100 partages = 1 squelette de plus** (à partir du Jour 2).

- **La salle au trésor** : `engine/parts/dungeon_vault.js` (ajouté à `build_iw.py` après `dungeon_fx.js`). `DGV` : salle de 17 × 9 m sous la salle du Cœur (sol −83 m, plafond −69 m), coupée par les deux faces ; `dr` la porte dans le mur du fond de la salle du Cœur (derrière le Cœur), `p1` l'escalier vu en coupe sur la face droite et son palier, `dw` la porte haute dans le mur du fond de la salle, `gl` la galerie, `fl` le grand escalier le long de la face droite, `heaps` les tas d'or.
  - Clés : `dgDoor` (0..1 Zero creuse la porte), `dgStair` (0..1 l'escalier se creuse), `dgVault` (0..0,45 creusement, 0,45..0,9 murs et sol, 0,9..1 braseros), `dgVGold` (0..1 l'or monte), `dgVTop` (l'or des héros sur le grand tas), `dgCoin1` (la pièce n° 1 au sommet), `dgEngr` (le nombre 22,990 gravé et incrusté d'or s'allume), `dgEngrA` (0 = la gravure n'existe pas encore), `dgCarts` / `dgCartGold` (trois charrettes devant la grotte, pleines ou vides), `dgDawn` (aube : ciel et dessus réchauffés), `hordeU` (des héros au loin sur le chemin), `coinCU: 1` (gros plan illustré de la pièce n° 1 dans la main de Zero : l'indice caché).
  - Personnages (`dgActorsX`) : porteurs (`cu` mètres sur le chemin des porteurs, `cN`, `cGap`, sacs sur l'épaule, sans épée), patrouille (`pu` mètres sur le chemin des héros, `pN`, `pGap`, `pdir`, `padv`, `pflare` yeux rouges, `pwalk`, `prise` le dernier squelette se lève), le voleur (`tu` ou `tx ty tz`, `tf`, `tdir`, `trun`, `tsneak`, `tfear`, `tcoin`, `tlook`, `ta`, `tpoof` la patrouille lui tombe dessus, `tcl` [x, y, z] sa cape, `tclv` 0 la cache, `tclc` la pièce à côté). Zero : `zpick` (pioche) et `zsw` (phase du coup).
  - Chemin des porteurs : `tools/dg_path.py` (`CU(i)`, `cp_at(u)`) : charrette → grotte → spirale → salle du Cœur → porte → escalier → palier → porte de la salle → galerie → grand escalier → sol (217,8 m).
- **Habillage** : carte `count` (un nombre qui compte : `n`, `from`, `dur`, `suffix`, `sub`, `color`), carte `evo` avec `frac` (barre remplie à la bonne proportion), carte `rules` avec une quatrième règle (`r4`, `s4`, `at4`, `new4` = étiquette NEW), étiquettes `dgLab` avec `subSize`.
- **Montage** : `tools/make_dungeon2.py` (127,2 s, 53 plans). `M(...)` fusionne les états ; `clip_keys` coupe proprement les clés qui commencent avant un plan ; `PZ(u, dz)` = point du chemin des héros (avec sa profondeur). Couverture : `tools/cover_dungeon2.py`.
- **Commandes** : `python3 -I tools/make_dungeon2.py` → `node engine/render.js check episodes/dungeon2/episode.json` → `node engine/render.js video episodes/dungeon2/episode.json out/dungeon2/video.mp4 2` (8 min) → `IW_VOICE_GAIN=4.4 IW_FX_GAIN=0.6 IW_BATTLE=0.5 python3 -I tools/sound.py episodes/dungeon2/episode.json out/dungeon2/mix.wav` → `IW_YMAX=70 python3 -I tools/finalize.py out/dungeon2/video.mp4 out/dungeon2/mix.wav out/dungeon2/infinite-dungeon-day2.mp4`.
- **Pour le Jour 3** : copier `make_dungeon2.py`. État de fin du Jour 2 : `FULL` (porte, escalier, salle, or, gravure, pièce n° 1), la cape du voleur reste dans la spire 5 (`tcl` à `PAT(60)`), Zero sans casque, MONSTERS 6, BUILDS 1, 4 RULES, 170 / 1 000 XP, héros légendaire 97 au Jour 3.

## Infinite Dungeon · Jour 3 (24 nov. 2026) : « The pit »

Vote du Jour 2 : **@ligon_m70**, « Can we add a pit with a monster like the one Jabba the Hutt has in Star Wars, a rancor », **299 likes**. **23 350 abonnés** : +190 depuis le Jour 2 (360 / 1 000 XP). **83 partages** du Jour 2 : pas de nouveau squelette (il en manque 17). Choix de Tony : un monstre à nous (pas celui du film) : **deux slimes** dans la fosse, un vert et un violet ; **un slime qui mange se divise en deux** ; deux chasseurs de trésor qui ne savent pas qu'il y a de l'or ; le premier tombe et se fait avaler, le second fuit et la patrouille le rattrape. Indice caché : la cape du voleur a disparu du tunnel (une tache et des traces de traînée qui descendent, 0,55 s).

- **La fosse** : `engine/parts/dungeon_pit.js` (après `dungeon_vault.js` dans `build_iw.py`). `DGP` : une trappe dans le sol de la spire 5, au coin où le voleur est mort (`hu` = 61 m sur le chemin des héros) ; dessous, une fosse de 3,4 × 3,4 m ouverte sur les deux faces, fond à −13,9 m.
  - Clés : `dgPit` (0..0,5 creusement, 0,5..0,85 murs en pierre, 0,85..1 la trappe se pose), `dgHatch` (0..1 la trappe s'ouvre), `dgHatchSeam` (joint de la trappe plus ou moins visible), `slN` (2 ou 3 slimes), `slDrop` (ils tombent dans la fosse), `slEat` (le vert gonfle), `slInner` (le chasseur vu à travers), `slGulp` (bouche), `slSplit` (0..1 il se divise), `slLook`, `slLookX`, `slMouth`, `slA`, `slGhost` (plan bleu : un slime devient deux), `pitJunk` (sac et os recrachés), `dgDrag` [u0, u1] (tache et traces de traînée sur le chemin : l'indice du Jour 3).
  - Chasseurs (`dgHunter`, deux tenues : `kind` 0 bandeau et torche, 1 bonnet et lanterne) : `gu`, `gGap`, `gN`, `grun`, `gfear`, `gdir`, `gwalk`, `gfall` (le premier tombe dans la fosse), `gu2` / `g2run` / `g2fear` / `g2dir` / `g2a` (le second, à part), `gpoof` (la patrouille lui tombe dessus).
  - Zone `pit` dans `dgZoneOf` ; les veines s'arrêtent aux ouvertures de la fosse (`dgDeepClipOut`).
  - `renderMapCU` (gros plan d'une carte au trésor, `mapCU: 1`) existe mais n'est pas utilisé : l'indice validé est la cape disparue.
- **Nouvelles règles** (annoncées dans les prises 13 et 14) : règle 1 = 1 FOLLOWER = +1 XP FOR ZERO sur Instagram OU TikTok (point 0 Instagram 22 990, TikTok 2 326) ; règle 2 = un gagnant par plateforme, donc 2 BUILDS A DAY à partir du Jour 4 ; l'XP d'une évolution double à chaque fois (1 000, 2 000, 4 000…). Carte de règles : `new1`, `new2` (étiquette NEW sur les règles 1 et 2). Étiquettes sous les emplacements fantômes : `dgGLab` = liste de `{text, col}` (ici `PLAT` = INSTAGRAM rose, TIKTOK cyan), dans `dgGhosts` (`dungeon_fx.js`). Herobox : `label0` / `unit0` pour le texte avant la bascule (sinon « HE ARRIVES ON DAY »).
- **Montage** : `tools/make_dungeon3.py` (version 2 : 139,3 s, 54 plans, 15 prises ; la version 1 sans les nouvelles règles est dans `/tmp/make_dungeon3_v1.py` le temps de la session, 114,7 s). Couverture : `tools/cover_dungeon3.py`. Planches du kit de formation : `tools/make_kit_dungeon.py` et `tools/build_kit_dungeon.py` (mode `dgSheet` dans `parts/dungeon_sheet.js`).
- **Pour le Jour 4** : copier `make_dungeon3.py`. État de fin du Jour 3 : `M(FULL, dgCoin1=1, dgPit=1, slN=3, pitJunk=1)`, plus de cape dans le tunnel, MONSTERS 9 (Zero, 5 squelettes, 3 slimes), BUILDS 2, 4 RULES, 360 / 1 000 XP, 83 / 100 partages, héros légendaire 96 au Jour 4. Le Jour 4 a deux constructions (Instagram et TikTok) : prévoir deux cartes commentaire et `dgGLab` sur les deux emplacements.

## Infinite Dungeon · Jour 4 (25 nov. 2026) : « The necromancer »

Deux gagnants : **@axev03** sur Instagram (« Let's get a necromancer to boost the skeletons power », 373 likes) et **@moto.k$awx** sur TikTok (« trap in the wall when you stand on bad stone big snake or arrows shoot from the wall behind », 10 likes ; Tony garde les flèches). Abonnés : Instagram 23 787 (+437), TikTok 2 347 (+21 au-delà de 2 326) : 818 / 1 000 XP. 95 partages Instagram (les partages TikTok ne comptent pas) : 178 au total, +1 squelette, 78 / 100. Nuit 4 : un chevalier, un archer, un prêtre (« un vrai combat ») ; un squelette brûlé en cendres. Indice caché : les os du fond de la fosse ont disparu (`pitBones: 0`).

Version livrée (25 nov., 21 h, demandes de Tony à 20 h 37) : **pas de crypte, pas de cape**. Zero invoque le nécromancien en dessinant un cercle à la craie dans la spire 3 ; le nécromancien se bat derrière les squelettes ; le chevalier et l'archer mettent les squelettes KO, le prêtre en brûle un seul (rayon), le nécromancien relève les autres ; Zero reste en arrière-plan pendant les combats et réagit (peur, joie, tristesse). La prise 4 (« His gift… Zero tested it. Twice. ») a été coupée (`SKIP = {4}` dans le script).

- **Pièces du Jour 4** : `engine/parts/dungeon_crypt.js` (après `dungeon_pit.js` dans `build_iw.py`).
  - Le cercle d'invocation : `sumP` [x, y, z], `sumDraw` (0..1 le cercle se trace, puis les runes), `sumFire` (flammes vertes), `sumSmoke` (fumée noire), `sumA`. Zero tient une craie : `zchalk`.
  - Le nécromancien `dgNecro` (capuche, yeux et feu verts, bâton au crâne) : `nu` ou `nx ny nz`, `nf` / `ndir`, `nA`, `nRise` (sort du cercle), `nWalk`, `nCast`, `nFire`, `nStaff`, `nWisp` (traînées vertes vers les os de la patrouille).
  - La crypte (`DGC`, `dgCrypt`, zone `crypt`) et l'escalier (`cryHole`) existent encore dans le moteur mais ne sont plus utilisés.
  - `DGA` : la dalle dans la spire 2 au coin, sept trous dans le mur intérieur. Clés : `dgArrow`, `dgPlate`, `qVolley` (0..1 la volée ; cibles `qVT` ou les héros), `arrGhost` (plan bleu).
  - Les héros de la nuit 4 : `qu` (le chevalier), `qGap`, `qku/qau/qpu`, `qdir`, `qrun`, `qSide`, `qkA/qaA/qpA`, `qkf/qaf/qpf`, `qkAtk/qaAtk/qpAtk`, `qaDown/qpDown`, `qLight`, `qBeam` + `qBeamT` (rayon du prêtre sur un point), `qkArrows`, `qkPoof`, `qFear`. Le prêtre est `dgPriest` ; le chevalier et l'archer utilisent `dgHero(..., { pal: 1 })`.
  - La patrouille (`dungeon_vault.js`) : `pshat`, `praise`, `pStag` / `pRStag` (décalage entre squelettes), `pash` (indice du squelette brûlé), `peye` (yeux verts). Les squelettes de la salle du Cœur : `skEye`.
  - Accessoires : `ashP/ashA/ashBurn`, `zurn`, `urnP/urnA/urnGlow`, `kshP/kshA`. Carte `comment` : `plat` / `platCol`.
- **Montage** : `tools/make_dungeon4.py` (141,8 s, 41 plans, 15 prises accélérées de 5 % : `atempo=1.05` sur `voice/raw/NN.mp3`, puis `tighten.py 0.28` ; les anciennes prises sont dans `voice/raw/NN-v1.mp3`). Première version (crypte) : `/tmp/make_dungeon4_v1.py` le temps de la session. Couverture : `tools/cover_dungeon4.py`. Essais : `tools/test_dungeon4.py`.
- **Pour le Jour 5** : copier `make_dungeon4.py`. État de fin du Jour 4 : `AFT` dans le script (cercle à la craie et nécromancien `NU = C3 + 6` dans la spire 3, `pash=3`, cendres dans l'urne au pied de 22,990, bouclier du chevalier devant la porte du Cœur), MONSTERS 10 (Zero, le nécromancien, 5 squelettes, 3 slimes), BUILDS 4, 4 RULES, 818 / 1 000 XP, 78 / 100 partages, héros légendaire 95 au Jour 5.

## Infinite Dungeon · Jour 5 (26 nov. 2026) : « Ginger »

Deux gagnants : **@that_one_ginger__** sur Instagram (« Zero gets a golem friend, who gets upgrades with each hero defeated, and I'm zeros best friend », 254 likes) et un compte TikTok au nom en emojis 😶‍🌫️🥊 (« make him a stand user », 19 likes). Abonnés : Instagram 23 876 (+89), TikTok 2 350 (+3) : +92 XP, 910 / 1 000. 112 partages Instagram : 190 au total, +1 squelette, 90 / 100. Nuit 5 : deux nains aux marteaux de guerre (choix de Tony). Zero sort du donjon, taille un rocher et trace un cercle : le golem Ginger. L'esprit de Zero est un dessin original (un grand Zero de lumière dorée, pioche dorée), pas un Stand de JoJo. Indice caché : l'urne des cendres est vide (`urnEmpty`).

- **Pièces du Jour 5** : `engine/parts/dungeon_golem.js` (après `dungeon_crypt.js` dans `build_iw.py`).
  - Ginger `dgGolem` : `gx gy gz` (ou `gu`), `gf`, `gA`, `gCarve` (0..0,6 le rocher se taille, 0,62..0,78 nuage de poussière puis le golem), `gChip` (éclats), `gAwake` (yeux, mousse rousse), `gFire` (fissures vertes), `gWalk`, `gph`, `gPunch` (0..0,35 elle arme son coup, 0,35..0,55 elle frappe, traînée derrière le poing), `gCatch` + `gHam` (attrape un marteau), `gHug`, `gLean` (se penche, en radians ; elle se penche déjà seule quand elle attrape ou frappe), `gUp` (0..2 : cristaux sur les épaules et gros poings, puis rune dorée sur la poitrine), `gUpFx`, `gLook`, `gSmile`.
  - Le cercle dehors : `gcP`, `gcDraw`, `gcFire`, `gcSmoke`, `gcA`.
  - Les nains `dgDwarf` (barbe rousse / barbe grise, casque, lanterne, marteau) : `wu` + `wGap` (ou `w1u w2u`, ou `w1x w1y w1z` / `w2x w2y w2z`), `wf1 wf2`, `wSide`, `wrun`, `wA1 wA2`, `wSw1 wSw2` (un coup), `wHop1 wHop2` (un saut), `wHam1 wHam2`, `wDown1 wDown2` (nuage, il ne reste que le casque), `wFear` (ou `wFear1 wFear2`), `wSneak2`, `wrun1 wrun2` (course de chacun), `wFly1 wFly2` (0..1 projeté en arrière en vrille ; le nuage et le casque suivent), `wSq1 wSq2` (aplati), `wHit1 wHit2` (0..1 onde de choc, poussière et étoiles au sol, au point d'atterrissage). Ginger cligne des yeux et se balance seule au repos. Un marteau par terre : `hamP` + `hamA`.
  - L'esprit `dgSpirit` (derrière Zero, dessiné par-dessus le décor, Zero et le nain 2 redessinés devant) : `spA`, `spRise`, `spSw` (coup de pioche), `spK`, `spF`, `spMouth`. Zero : `zhug` (il serre dans ses bras).
- **Montage** : `tools/make_dungeon5.py` (127,6 s, 40 plans, 14 prises accélérées de 5 %). Couverture : `tools/cover_dungeon5.py`. Essais : `tools/test_dungeon5.py`.
- **Pour le Jour 6** : copier `make_dungeon5.py`. État de fin du Jour 5 : `AFT` (Ginger `GZ` sur le rebord de la salle du Cœur, `gUp=2`, marteau par terre, urne vide), MONSTERS 12 (Zero, le nécromancien, 6 squelettes, 3 slimes, Ginger), BUILDS 6, 4 RULES, 910 / 1 000 XP (Zero évolue sans doute au Jour 6), 90 / 100 partages, héros légendaire 94 au Jour 6.


## Infinite Dungeon · Jour 6 (28 nov. 2026) : « The egg »
- Montage : `python3 -I tools/make_dungeon6.py` (13 prises, texte écrit par Tony ; 159,6 s, 48 plans). Couverture : `python3 -I tools/cover_dungeon6.py`. Essais : `python3 -I tools/test_dungeon6.py '<variantes json>' <préfixe>`.
- Nouveau fichier `engine/parts/dungeon_egg.js`, branché par `dgActorsE` dans `dgActors` (comme `dgActorsG`) :
  - **l'œuf du Roi Dragon** : `egP` ([x, y, z] de la base), `egA`, `egS`, `egGlow` (0..1 chaleur : rouge sombre → veines dorées qui battent), `egHalo` (lueur en plus, utile pour une lueur sous l'or avec `egA` 0,02), `egCrack` (fissures), `egEye` (l'œil doré qui s'ouvre dans la fissure), `egWob` (il bouge), `egLip` (petit tas de pièces devant sa base), `egWing` (0..1 l'ombre d'ailes sur le mur du fond de la salle au trésor : l'indice caché) ;
  - **le grand tas creusé** : `dgDig0` (0..1, dans `dungeon_vault.js` : le tas n° 0 baisse de 72 % et s'élargit), `digP` + `digS` (pièces qui volent hors du trou) ;
  - **Kars, le perroquet** : `kx ky kz` ou `kG 1` (sur l'épaule de Ginger, d'après `gx gy gz gf`), `kf`, `kS`, `kA`, `kFly`, `kph`, `kSpit` (bec ouvert), `kExc` (excité : il sautille, la crête flambe), `kSleep`, `kTalk` ;
  - **boules de feu** : `fb` (0..1 vol, 1..1,6 explosion) avec `fbS`, `fbT`, `fbR`, `fbA` (et `fb2…`, `fb3…`) ; `kBurst` (secondes depuis le début : des boules partout dans la salle au trésor, depuis Kars) et `kBurstN` ; `vFire` (0..1 la salle au trésor brûle) ;
  - **la légende** : `lgA`, `lgP`, `lgS` (un dragon de feu translucide au-dessus de la montagne, d'après la forme « dragon » des visions) ;
  - les étiquettes `dgLab` avec `bub: 1` deviennent des bulles de BD (`rot` en degrés, `bg`, `col`).
- `overlay.js` : une carte `comment` sans `likes` n'affiche ni cœur ni nombre (likes du commentaire TikTok non fournis).
- `tools/align_words.py` : kars, forddenbow, ginger's, king's, fireballs.
- Finalisation conseillée : `IW_YMAX=75` (ouverture lumineuse pour les nouveaux venus, doc 17).
- 28 nov., version calme (demande de Tony) : `SKIP = {8, 9, 10, 11}` dans `make_dungeon6.py` (plus de voleur), la prise 12 coupée (`tight-12t.wav`, à partir de « And then… »), 116,3 s. Musique : un seul style `ambient` sous tout l'épisode (nouveau dans `tools/sound.py` : boîte à musique sur nappe, petit luth). Mixage : `IW_VOICE_GAIN=4.4 IW_FX_GAIN=0.5 IW_MUSIC_DUCK=0.5 IW_AMB_MUS=0.95`.
- 28 nov., 16 h 51 (Tony) : l'œuf tombe du ciel devant l'entrée. `SKIP = {4, 8, 9, 10, 11}`, un trou de 4,9 s après la prise 3 pour la chute (sans voix), 104,6 s. Nouvelles clés dans `dungeon_egg.js` : `egDz` (mètres au-dessus du sol), `egTrail` (traînée de feu), `egHit` (0..1 impact : flash, onde de choc, débris, poussière), `egCrater`, `egSmoke`, `egTilt`, `egWingG` (l'ombre aux ailes sur le sol, l'indice caché dehors). Kars sur l'œuf dehors : la zone de Kars ne dépend plus de Ginger quand `kG` vaut 0.

## Infinite Dungeon · Jour 7 (29 nov. 2026) : « The labyrinth »
Deux gagnants : **@gedits710** sur Instagram (armurerie magique : armures anti-magie, épées de poison ou d'ombre, 159 likes) et **ED** sur TikTok (un labyrinthe avec un Minotaure, 5 likes). +140 XP (133 Instagram, 7 TikTok) : la barre de 1 000 est pleine (elle repart de 0 après l'évolution, 113 / 2 000 au Jour 8). 103 partages : +1 squelette, 6 / 100. Le vote du Jour 7 choisit la forme de Zero (HOBGOBLIN ou GOBLIN SHAMAN), le Jour 8 montre la transformation, sans construction.
- Nouveau fichier `engine/parts/dungeon_lab.js` (après `dungeon_egg.js` dans `build_iw.py`), branché par `dgActorsL` dans `dgActors`, par `dgArmory` / `dgLabRoom` dans `renderDungeon`, par `dgPick` dans `dgOverlay` :
  - **l'armurerie** `DGAR` (alcôve au bout gauche de la spire 3, zone `arm`) : `arB` (0..1 creusement, murs, présentoirs, runes), `arGlow`, `arGhost` (plan bleu avant la construction) ; `dgRuneArmor(g, rune, part)` (1 le corps, 2 le casque, 3 les deux), `dgDarkBlade(k)` (1 poison, 2 ombre), `dgBladeFx`, `dgWard` (bulle anti-magie) ;
  - **les squelettes équipés** (`dgSkeleton` : `arm`, `swk`, `ward`, `rune`) ; patrouille : `parm`, `pswk` (3 = alterné poison / ombre), `pgear` (l'équipement arrive, décalé par `pgStag`), `pwI` + `pward` (un squelette dont l'armure s'allume), `pf` (force le sens) ;
  - **le labyrinthe** `DGL` (grande salle dans la face gauche au bout de la spire 2, plafond haut pour voir le fond, couloir depuis le tunnel, zone `lab`) : labyrinthe 8 × 4 dessiné à la main (`DGMZ`, le repaire = les 4 cases du fond à gauche, deux portes ; l'impasse finale = la case avant gauche), `lbB` (creusement, murs qui montent depuis le fond, braseros sur les piliers), `lbT`, `lbRed` (le brasero du repaire), `lbCarve` (**un dragon gravé sur le mur du fond du repaire : l'indice caché**), `lbGhost` (plan bleu), `lbDust` ; `dgPolyAt` : un chemin à plat `[x0, y0, x1, y1, …]` (une liste de paires serait lue comme des clés) ;
  - **le Minotaure** `dgMinotaur` (3,4 m, cornes à 4 m) : `mnP` ou `mnPath` + `mnU`, `mnf`, `mnA`, `mnK`, `mnRise` (0 à genoux endormi), `mnWalk`, `mnRun`, `mnRoar`, `mnSwing` (0 la hache traîne, 0,35 levée au-dessus de la tête, 0,65 frappe), `mnEye`, `mnSteam`, `mnSniff` ;
  - **la nuit 7** : mage de combat (`dgHero('mage', …, { pal: 1 })` rouge) `bmU` / `bmP`, `bmAtk`, `bmHurt`, `bmDown`, `bmA`, `bmFear` ; chevalier `bkU` (+ `bkDr` : décalage vers l'extérieur de la spirale) ou `bkPath` + `bkPU`, `bkTorch` (une torche à la place du bouclier), `bkf`, `bkRun`, `bkFear` ; foudre `mgBolt`, `mgS`, `mgT`, `mgRic` + `mgR` (elle rebondit) ; coups d'épée `sl1 sl1P sl1K sl1f` et `sl2…` ; torche au sol `tdP` + `tdK` ;
  - **Zero prêt à évoluer** : `zAura` (colonne dorée, anneaux, étincelles) ; **le vote** : `pkA`, `pkS`, `pkY`, `pkGap`, `pkSel` (−1 / 1 met une forme en avant) : HOBGOBLIN et GOBLIN SHAMAN en grandes silhouettes (`DGPICK`).
- `overlay.js` : les cartes acceptent `x` et `s` (position horizontale, échelle). `tools/sound.py` : `hoof`, `snort`, `bellow`, `ward`, `slash`. `tools/align_words.py` : gedits, minotaur, labyrinth, hobgoblin, shaman, armory, mage.
- Montage : `tools/make_dungeon7.py` (9 prises ; sans `voice/words.json`, il fabrique des durées provisoires pour vérifier les plans). Couverture : `tools/cover_dungeon7.py`. Essais : `tools/test_dungeon7.py '<variantes json>' <préfixe>`.
- **30 nov., Jour 7 refait deux fois (demandes de Tony : le Cœur après le labyrinthe, l'œuf à côté du Cœur, puis un labyrinthe carré 3 fois plus grand et le Cœur dans sa propre salle)** :
  - **le bloc s'agrandit vers la gauche** : `dgX0` (défaut −46 ; −67 au Jour 7 et après), lu dans `renderDungeon` ; quelques sapins de plus sur le dessus quand `X0 < −50` ;
  - **le grand labyrinthe** `DGL` : 10 × 10 cases (`N`, cases de 2,1 m, murs de 0,3 m et 2,0 m de haut), carré de 24,3 m, `x` de −64,8 à −40,5, `y` de −24,3 à 0, sol à `DGLZ(2)`, caverne de 5,5 m (`hc`). Il se voit par une **fenêtre à sa propre silhouette** (`dgLabClip`, hexagone : la roche au-dessus et devant est coupée le long de la vue, ces coupes sont donc invisibles), d'où un grand losange entier. Passage de 27 m le long de la face depuis la spire 2 (`px1`), tunnel muré après sa porte (`tnWall`, `tnWU = 144.5`) ;
  - le tracé `DGMZ` : labyrinthe parfait (graine 727, généré hors ligne, les arêtes ouvertes sont écrites en clair) + une boucle cachée (1,8)–(1,9). Entrée : case (9, 9) à l'avant droite. Sortie : un escalier dans la case (0, 9) à l'avant gauche (trou rouge dans le sol). Le chemin du chevalier fait 66 cases. **Repaire du Minotaure au milieu** (cases 4..5 × 4..5, porte à gauche vers (3, 5)), brasero, paille, os ; **son raccourci** : la colonne 1 jusqu'à (1, 9), à une case de l'escalier. 17 vasques de feu sur les piliers (`DGTOR`). **Le dragon gravé** (`lbCarve`) est sur le mur du fond du repaire ;
  - **la salle du Cœur** `DGHR` sous l'avant gauche du labyrinthe (`x` de −64,5 à −42, profondeur 6,6 m, sol 9,4 m sous le labyrinthe), zone `hrt` (`dgHrtIn`, `dgHrtClip`, `dgHeartRoom`, appelée après `dgLabRoom`) : l'escalier de 22 marches le long de la coupe, l'autel, le Cœur (`DGHC = [-49.6, -3.3]`, `hP`), les chaînes, le lit de Zero, deux braseros, le nid de braises de l'œuf (`egNest` × `egA`). La salle apparaît pendant le creusement (`lbB`), les runes et le rayon attendent que le Cœur soit descendu (`hDz`) ;
  - `dungeon.js` : les cristaux de la face qui tombent dans une ouverture sont sautés (`dgLabHole`) ; `dungeon_chars.js` : zone `hrt` ;
  - la chasse : le chevalier arrive par la rangée avant vers l'escalier, le Minotaure surgit de sa colonne en (1, 9) et lui barre la route ; le chevalier recule dans l'impasse (3, 9). Rappel : dans la rangée avant, ce qui est juste à gauche d'un mur est caché ; garder les personnages vers `y ≈ −1`.


## Infinite Dungeon · Jour 8 (2 déc. 2026) · « The goblin shaman »
- `engine/parts/dungeon_sham.js` (nouveau, appelé par `dgActors` via `dgActorsS`) : deux chevaliers génériques `n1*` / `n2*` (chemin des héros `nU`, `nDown`, `nHit`…), étincelles sur l'acier `sp1` / `sp2`, sorts de Zero `zs1` / `zs2` (boule verte et violette depuis l'orbe du bâton, `zsB` l'explosion), la transformation `zTr` (spirale puis éclat), la bouffée d'ombre `zPuf`.
- `dungeon_chars.js` : Zero chaman (`zsham` robe, capuche, ornement d'os, +15 % ; `zstaff` bâton d'os et orbe ; `zeyeV` yeux violets ; `zcast` bâton pointé). La position de l'orbe à l'écran est gardée dans `ST.__zOrb`.
- Montage : `tools/make_dungeon8.py` (10 prises, `atempo=1.05`, `tighten.py 0.28`, `align_words.py` + `toni`, `toni's`). Couverture : `tools/cover_dungeon8.py`.

## Infinite Dungeon · Jour 11 (7 déc. 2026) · « The silent partner »
- `engine/parts/dungeon_mint.js` (nouveau) : l'atelier de frappe (« the mint »), à gauche de la forge, spire 3 (x −33,2 à −27). Clés `mtB` (creusé puis construit), `mtFire`, `mtDw` (les deux nains forgerons au travail), `mtPress` (phase de la presse, une frappe par unité), `mtPile` (le tas de pièces), `mtGhost` (plan bleu et « ? »), `mtKey` / `mtNo` (la clé rouge qui flotte, « non »). Zone de personnages `'mint'`.
- `engine/parts/real11.js` (nouveau) : la banque (`set9: 'bank'` ; `door11`, `champ11`, `card11`, `vaultGem11` le cristal rouge de la porte du coffre), le café en face de l'université (`set9: 'cafe'` ; `sign11` « UNDER NEW MANAGEMENT », `steam11`), et deux écrans : `inv11` / `invTap11` / `invDone11` (portefeuille, bouton INVEST, ORDER FILLED) et `deal11` / `dealSign11` / `dealStamp11` (contrat ZERO HOLDINGS LLC, signature, tampon SOLD). Texte sur un mur : `wText(face, x, y, z, txt, …)`.
- `real10_city.js` : le café est la petite maison à auvent vert en face de l'université (x 42,6–46,6, y 51,5–55,5), panneau `cafeSign11` (`'sale'` / `'sold'`) ; l'ancien « CAFE » du bloc (3,3) devient « BOOKS ».
- `real9_people.js` : `banker`, `barista`, `owner`, `bro` ; poses `cup`, `brochure`, `card`, `pen`, `shake`. `real9.js` : textes du téléphone `bkBal0`, `bkBal1`, `bkDep`, `bkDepL`, libellé `balL9` (BALANCE / NET WORTH).
- Musique : `tools/dungeon11/groove11.py`, un groove lo-fi continu (piano électrique FM, basse, kick, clap, charleston swingués, cloche, pad, vinyle, réverbe, sidechain) ; `audio.music.style: 'groove'` dans l'épisode, `gain` 0,35, `duck` 0,67. Sections : hook, build, battle, sad, silence (chute filtrée), end.
- Attention : dans les plans du monde réel (`rcut`), `shakes` est en unités du monde (0,06), pas en pixels. Un passage surligné de plusieurs mots se surligne mot par mot (sinon l'espace disparaît).
- Montage : `tools/make_dungeon11.py` (15 prises, `atempo=1.05`, `tools/dungeon11/align11.py`), `sound11.py`, `finalize11.py`. Couverture : `tools/cover_dungeon11.py`.

## Infinite Dungeon · Jour 12 (9 déc. 2026) · « The Reopening » (short drama)
- `engine/parts/dungeon_hatch.js` (nouveau) : l'éclosion de l'œuf (`htB` 0..1, `htT` temps depuis l'éclosion ; coquille en 9 éclats, rayons), le bébé dragon `dgBabyDragon` (`bdA`, `bdS`, `bdF`, `bdLook`, `bdBlink`, `bdFlap`, `bdSneeze` éternuement de feu, `bdRoar`, `bdSh` vol vers l'épaule de Zero, `bdSleep`), Kars brûlé (`kBurn`), les esprits des héros morts `dgSpiritH` (`spB` sortent du sol, `spAtk` épées levées, `spK` à genoux, `spN`, `spRx`, `spRy`, centre `spC`), l'onde du « Kneel » (`knW`) et la couronne de flammes bleues `dgCrownB` (`crB`, hauteur `crH`). Hook `dgActorsH` dans `dungeon_chars.js`. Le nid reste après l'éclosion (`dungeon_lab.js`).
- `engine/parts/real12.js` (nouveau) : le café la nuit de la réouverture (`night12`), la bannière GRAND REOPENING et les guirlandes (`ban12`), la station de café en cuivre (`cs12`, remplace l'ancienne machine), le lustre en tasses d'Andri (`ch12` montage, `chL12` allumé : 19 tasses de couleur sur soucoupes, en cône, une ampoule dans chaque tasse, au-dessus de la table des personnages, centre (5,0 ; 2,75)), le café renversé (`spill12` entre `spillA` et `spillB` : un jet en arc puis l'éclaboussure). Post : `mood12` (bleu froid), `spot12` / `spotA12` (projecteur), `fz12` (image gelée désaturée) ; trois téléphones : `mail12` / `mailT12` / `mailSend12`, `sms12` / `smsIn12` / `smsT12` / `smsSend12`, `search12` / `srT12` / `srRes12`. La chambre de l'ex : `set9: 'exroom'`.
- `render_api.js` : `tfz` fige l'horloge (image gelée). `real9_people.js` : `o.stain` (tache de café sur le sweat), la tasse s'incline avec `o.pour`. `real9.js` : le montant du HUD « REAL LIFE » se place après son libellé (NET WORTH ne chevauche plus).
- `overlay.js` / `timeline.js` : sous-titres colorés par personnage (`col`) avec une étiquette au-dessus (`who`), et la carte `intro` (nom + une ligne, sur image gelée).
- Montage : `tools/make_dungeon12.py` (24 prises, zoom de tous les plans ×1,05, gros plans cadrés plus haut que les sous-titres, `tools/dungeon12/align12.py`), `sound12.py`, `finalize12.py`. Couverture : `tools/cover_dungeon12.py`.

## Infinite Dungeon · Jour 13 (11 déc. 2026) · « Exactly Three » (short drama, épisode 2)
- `engine/parts/real13.js` (nouveau) : le penthouse de Preston (`set9: 'pent13'`, `pentN13` 0 jour / 1 nuit) ; les écrans `post13` : SMS de la manager (`sms13`, `smsIn13`), e-mail programmé (`sched13`, `schedBody13` 0 flouté / 1 lisible, `schedMenu13` le menu « Schedule send · 3:00:00 PM », `schedOk13` le tampon « 3:00 PM SHARP »), vidéo virale (`viral13`, `viralV13` vues, `viralC13` commentaires), notes de Preston (`notes13`, `notesT13`, `notesC13`), écran partagé des deux téléphones (`split13`, `splitN13`), compte à rebours (`count13`, `cnt13` = secondes après 2:59:00, rouge à partir de :55, vert à 3:00:00).
- `dungeon_hatch.js` : One soulevé par Zero (`bdUp`), jet de feu (`bdJet13`, cible `jetT13` → `jetT13b`, balayage `jetS13`), torches sur pied (`torch13` = liste plate x,y,z ; `trq13` nombre allumées), obscurité (`dark13`), gravure du vieil homme au cristal rouge (`carve13`, `carveP`).
- Voix : 4 fichiers ElevenLabs (un par personnage) découpés en 26 prises par `tools/dungeon13/prep13.py` (reconnaissance du personnage, alignement, découpe, +5 %, −20 dB), mots par `tools/dungeon13/align13.py`.
- Montage : `tools/make_dungeon13.py` (assemblé par `tools/dungeon13/assemble13.py` à partir de `m13_body.py`, `m13_common.py`, `m13_shots.py`, `m13_tail.py`). Son : `tools/dungeon13/mix13.sh` (compresseur + limiteur avant la finalisation). Couverture : `tools/cover_dungeon13.py`.

## Infinite Dungeon · Jour 14 (12 déc. 2026) · « The Gate » (retour dans le jeu, épisode pour les nouveaux)
- `engine/parts/dungeon_gate.js` (nouveau) : la porte de @lv.gray1 à l'entrée de la grotte, dans le repère de la grotte (`dgCaveW` : sx en travers, d vers nous, h en hauteur), triée avec la surface par le crochet `dgTopG` de `dgTop`. `gtOn` (scène de la porte : allée dallée, plus de crânes sur piques ni de rocher sur l'allée, plus de rochers hauts derrière), `gtB` 0..1 (tours rondes rang par rang, mur, merlons, portes), `gtDoor` 0 ouvertes / 1 fermées, `gtFire` (feux bleus en haut des tours), `gtKn` (liste de temps absolus : un coup frappé, les portes tremblent, poussière, anneau rouge sur le Cœur), `gtDw` (3 nains au marteau, étincelles), `gtDust`.
- Gardes : `dgGuard14` (armures rouillées, tabard au Cœur, épée plantée → levée `gdDraw`, visière bleue quand un esprit y entre) ; `gdA` (armures vides, affaissées), `spG` (les esprits sortent à travers les portes et planent au-dessus), `gdFill` (ils plongent un par un), `gdClue` (la visière de l'armure restée vide, index 4, clignote en blanc : indice caché). L'inconnu en blanc vu de dos : `dgStranger14`, clés `stD` (distance d sur l'allée), `stWalk`, `stHands`, `stKnock`, `stA`.
- `dungeon.js` : crochet `dgTopG` ; `gtOn` retire les crânes sur piques, le rocher 11 de l'allée et les deux étages hauts de l'éperon. `overlay.js` : carte `credits` (liste qui défile : `head`, `sub`, `rows` [gauche, droite, couleur], `vis`, `dur`, `hold`).
- Son : `tools/dungeon14/sound14.py` (= sound12 + `knock`, `hammer`, `rumble`, `clang`, `slam`, `ghost`, `toll`), `tools/dungeon14/mix14.sh` (compresseur + limiteur, finalisation).
- Voix : 2 fichiers ElevenLabs (Adam : 8 répliques ; Andrew : l'inconnu) découpés en 9 prises par `tools/dungeon14/prep14.py`, mots par `tools/dungeon14/align14.py` (textes dans `takes14.json`).
- Montage : `tools/make_dungeon14.py` (assemblé par `tools/dungeon14/assemble14.py` à partir de `m14_body.py`, `m14_common.py`, `m14_shots.py`, `m14_tail.py`). Couverture : `tools/cover_dungeon14.py`. Essai d'images fixes de la porte : `tools/dungeon14/gate_test.py`.

## Infinite Dungeon · Jour 15 (13 déc. 2026) · « The Acid Trap » (épisode pour les nouveaux)
- `engine/parts/dungeon_acid.js` (nouveau) : la caverne d'acide de @max_piet1 sous la salle du Cœur (`DGAC`, découpée dans la face y = 0, bassin vu en coupe, trois torches sur pied `ACTQ`). `acB` 0..1 (creusée 0..0,4 ; par défaut l'acide monte 0,4..0,7, puis pont + trappe + portail 0,7..1). `acAcid` et `acProp` (0..1, facultatifs) règlent à part le niveau de l'acide et le pont + la trappe + le portail : au Jour 15, la trappe est posée avant l'acide. `acTrap` (0 fermée / 1 ouverte, deux battants), `acPort`, `acFlash` (portail du plafond, 5,3 m au-dessus de la trappe : plus haut il serait caché par le devant de la coupe), `acSpl` (éclaboussure), `acFizz` (bulles et vapeur), `acDw` (trois nains qui creusent), `acTorch`. Mannequin de paille `dgDummy15` : `dmA`, `dmH` (hauteur au-dessus de la trappe), `dmDrop` (chute, s'enfonce et fond). L'inconnu dans la caverne : `asA`, `asH`, `asHands`. Le levier dans la salle du Cœur (crochet `dgActorsQ`, zone `hrt`) : `lvOn`, `lvPull`, `lvGlow`. Zero se place derrière le levier (y plus petit), sinon il cache le bras et la boule rouge.
- `dungeon_gate.js` : le portail dans l'embrasure de la porte (`gtPortal`, flash `gtPFlash` ; les battants sont dessinés par-dessus, il se découvre quand ils s'ouvrent), son plan dessiné sur les portes fermées (`gtPGhost`), l'armure restée vide qui répond à son propriétaire (`gdMine` : elle se redresse, visière blanche, épée levée), et l'indice caché du Jour 15 (`gdWhite` : les visières des sept autres gardes passent au blanc). `dungeon.js` : `dgAcidRoom` après `dgHeartRoom`. `dungeon_chars.js` : crochet `dgActorsQ`.
- `overlay.js` / `timeline.js` : un changement du HUD (`deltas`) peut s'écrire à côté de ce qu'il change avec `at: 'xp'` (à droite de la barre d'XP) ou `at: 'builds'` (au-dessus du compteur BUILDS) ; sans `at`, il reste à gauche des compteurs.
- `overlay.js`, carte `comment` : `noAt: 1` (pas de @, pour un nom affiché TikTok), `badge` (petite pastille jaune après le nom, par exemple `FIRST COMMENT`), `tsize` (taille du texte, 15 par défaut ; 24 et gras pour une réponse d'un mot). Sans `likes`, ni cœur ni nombre.
- Version 3 (commentaire TikTok reçu après le premier montage) : à 11:59 PM, avant « You want to join me? », un plan de 3,1 s sur la porte rappelle le vote du Jour 14 (pastille `YESTERDAY'S VOTE / LET HIM IN?`) et montre la réponse de Threeoducks sur TikTok (« Yes », premier commentaire). `GAP[6]` vaut 7,7 dans `m15_body.py` ; deux coups de cloche (`toll`).
- Son : `tools/dungeon15/sound15.py` (= sound14 + `splash`, `sizzle`, `lever`, `creak`, `portal`, `thud`), `mix15.sh`. Voix : `prep15.py`, `align15.py`, `takes15.json` (2 fichiers ElevenLabs, 10 prises : la dernière réplique d'Adam est coupée en deux, prises 9 et 10, pour laisser le vote à l'écran).
- Montage : `tools/make_dungeon15.py` (assemblé par `tools/dungeon15/assemble15.py` à partir de `m15_body.py`, `m15_common.py`, `m15_shots.py`, `m15_tail.py`). Les prises gardent les numéros du texte enregistré mais se jouent dans l'ordre `ORDER` de `m15_body.py` (1, 4, 5, 2, 3, 6…) : le commentaire gagnant et la construction passent juste après l'accroche, avant 15 s. Couverture : `tools/cover_dungeon15.py`. Essai de la caverne : `tools/dungeon14/acid_test.py`.

## Infinite Dungeon · Jour 16 (14 déc. 2026) · « The Test » (épisode pour les nouveaux)
- `engine/parts/dungeon_orb.js` (nouveau, après `dungeon_acid.js` dans `build_iw.py`) :
  - le golem noir de Jim the juggler (TikTok) sur le rebord gauche de la caverne, au départ du pont (`DKP`) : `dkA`, `dkRune` (cercle de runes au sol), `dkRise` (il sort du sol), `dkAwake` (yeux violets), `dkFire` (fissures violettes), `dkZap` (éclairs violets), `dkF`, `dkLook`, `dkPunch`. C'est Ginger (`dgGolem`) avec la palette `DKCOL` ; `dungeon_golem.js` lit maintenant les couleurs des yeux et des fissures dans `GCOL` (`eyeG`, `fireG`, `fireRGB`) ;
  - Zero dans la caverne, sur la trappe (`azA`, `azH`, `azF`, `azFear`, `azMouth`, `azLook`, `azLookY`, dessiné par `dungeon_acid.js`) ;
  - l'inconnu dans la salle du Cœur, au levier (`ahA`, `ahX`, `ahY`, `ahRk` : sa main va au pommeau ; `dgStranger14` accepte `reach` et `rk`) ;
  - le levier : `lvShake` (il tremble), `lvLock` (chaîne et cadenas), `lvLockG` (reflet sur le cadenas) ;
  - l'orbe de divination (`ORB`, dans la salle du Cœur) : `orA`, `orGlow`, `orFlash`, `orV` (0 ou 4 brume, 1 montagnes, 2 château à la bannière rouge, 3 village dans une forêt ; fondu entre deux entiers), `orClue` (l'indice caché : la porte de loin, des silhouettes blanches qui marchent vers elle) ;
  - `blk16` : liste **à plat** `x, y, z, t0, x, y, z, t0…` de clignements violets (0,75 s) quand quelqu'un passe par un portail. Une liste de listes serait lue comme des clés d'animation par `timeline.js`.
- Son : `tools/dungeon16/sound16.py` (= sound15 + `chain`, `lockclick`, `orb`, `heartbeat`), `mix16.sh`. Voix : `prep16.py`, `align16.py`, `takes16.json` (11 prises tirées de 2 fichiers ElevenLabs ; les prises 4 et 13 sont les prises 2 et 10 du Jour 15, copiées, `REUSE`).
- Montage : `tools/make_dungeon16.py` (assemblé par `tools/dungeon16/assemble16.py` à partir de `m16_body.py`, `m16_common.py`, `m16_shots.py`, `m16_tail.py`). Essais : `tools/dungeon16/orb_test.py`.

## Infinite Dungeon · Jour 17 (16 déc. 2026) · « The March » (épisode pour les nouveaux)
- `engine/parts/dungeon_hydra.js` (nouveau, après `dungeon_orb.js` dans `build_iw.py`) : deux salles taillées dans la face y = 0, comme la caverne d'acide.
  - La salle de l'hydre `DGHY`, à droite de la salle du Cœur, au même niveau (une porte rouge dans son mur gauche mène au Cœur), avec un bassin d'eau noire : `hyB` (0..0,4 creusée, 0,4..0,7 l'eau, 0,7..1 les torches), `hyA` (les cous sortent de l'eau), `hyRoar` (les têtes plongent vers la porte, gueules ouvertes), `hySpl`, `hyLook`, `hyN`. Les têtes regardent la porte du Cœur : plus à droite, elles seraient cachées par le bord de l'ouverture (un point (x, y, z) se voit en (x − y, z − y) dans le plan y = 0).
  - La salle de rituel `DGWR`, en dessous, à droite de la caverne d'acide : `wrB`, `wwA` (la sorcière de sang sort de la flaque), `wwCast`, `wwEye`, `wcand`.
  - Le nouveau squelette dans la salle du Cœur (`nsk`, `nskF`, crochet `dgActorsT`).
  - Les joueurs morts qui marchent vers la porte (`mrA`, `mrMove`, `mrRed` : la lueur rouge du dernier, l'indice caché), crochet `dgTopG17` dans `dgTopG`.
  - Crochets : `dgRooms17` après `dgAcidRoom` dans `dungeon.js` ; `dgActorsT` dans `dgActors`.
- Son : `tools/dungeon17/sound17.py` (= sound16 + `roar`, `march`), `mix17.sh`. Voix : `prep17.py`, `align17.py`, `takes17.json` (prises 4 et 12 reprises du Jour 15).
- Montage : `tools/make_dungeon17.py` (assemblé par `tools/dungeon17/assemble17.py`). Essais : `tools/dungeon17/hydra_test.py`.

## Infinite Dungeon · Jour 18 (17 déc. 2026) · « The Worm » (épisode pour les nouveaux)
- Nouvelle règle (Tony, 17 déc.) : 1 like Instagram de la vidéo de la veille = +1 XP, en plus de 1 abonné = +1 XP. Les likes TikTok ne comptent pas.
- `engine/parts/dungeon_worm.js` (nouveau, après `dungeon_hydra.js`) :
  - le tunnel du ver géant à travers la roche de la face y = 0 (`WTP`, `wtB` creusé, `wtU` position de la tête, `wtL` longueur), le ver dedans (anneaux, gueule ronde à quatre rangées de dents `wmMaw`) ;
  - la caverne d'or tout en bas (`DGDC`, z −85..−72,4 ; mettre `dgZB` à −102 pour que la face ne s'assombrisse pas) : `dcB`, le dragon rouge couché sur l'or `drA`, `drE` (un œil s'ouvre), `drSm` (fumée des naseaux) ;
  - dehors (crochet `dgTopG18`) : la file serrée des morts `l8A`, `l8Eat` (avalés de l'avant vers l'arrière ; le dernier reste), `l8Key` (il lève la clé rouge), le ver qui sort du sol `wsA`, `wsDive`, `wsOpen`, `wsBack`.
  - Crochet `dgRooms18` après `dgRooms17` dans `dungeon.js`.
- Son : `tools/dungeon18/sound18.py`, `mix18.sh`. Voix : `prep18.py`, `align18.py`, `takes18.json` (prise 11 reprise du Jour 15).
- Montage : `tools/make_dungeon18.py` (assemblé par `tools/dungeon18/assemble18.py`). Essais : `tools/dungeon18/worm_test.py`.

## Infinite Dungeon · Jour 19 (19 déc. 2026) · « The Ghost » (épisode pour les nouveaux)
- `engine/parts/dungeon_ghost.js` (nouveau, après `dungeon_worm.js`), tout se passe dehors, à la porte (crochet `dgTopG19` dans `dgTopG`) :
  - le fantôme de luutje (TikTok) : `ghA`, `ghS`, `ghD`, `ghH`, `ghScream` (bouche et ondes), `ghK` (taille) ;
  - le dernier joueur mort, celui de la clé rouge : `hdA`, `hdD`, `hdRun`, `hdKey`, `hdFear` ; la clé tombée sur les pavés `kyG` (en `KYP`) ;
  - la tour du sorcier de jadddarkazanli, à gauche de la porte (`WZT`) : `wzB` (elle monte), `wzA` (le sorcier à la fenêtre), `wzCast` (son bâton) ;
  - la créature : un chat noir ailé à cravate rouge (clin d'œil au GIF « Greetings twin. » du commentaire) : `ctA`, `ctFly` (0 sur le balcon, 0,5 à la clé, 1 près de Zero ; il porte la clé après 0,5), `zKey` (la clé dans la main de Zero, sur le mur) ;
  - l'indice caché : `gmG` (le joyau rouge des portes s'allume).
- Voix (22 déc. 2026) : **Kokoro**, gratuit et local, car le compte ElevenLabs n'avait plus que 29 crédits. `tools/dungeon19/kokoro19.py <dossier du modèle>` fait les 9 prises (héros et Zero : `am_fenrir`, vitesse 1,1 ; le sorcier : `bm_george`, 0,95 ; « luutje » écrit « Lootcha ») ; modèle `kokoro-v1.0.onnx` et `voices-v1.0.bin` sur github.com/thewh1teagle/kokoro-onnx (releases, model-files-v1.0), `pip install kokoro-onnx soundfile`. Puis `align19.py`, `assemble19.py`, `make_dungeon19.py`, rendu, `mix19.sh`. `takes19.json` garde les textes (REUSE et `prep19.py` ne servent plus). Couverture : `tools/cover_dungeon19.py`.
- Montage : `tools/make_dungeon19.py` (assemblé par `tools/dungeon19/assemble19.py`). Essais : `tools/dungeon19/ghost_test.py`.

## Infinite Dungeon · Jour 20 (23 déc. 2026) · « The Bell » (épisode pour les nouveaux, avec une partie histoire)
- `engine/parts/dungeon_bell.js` (nouveau, après `dungeon_ghost.js` dans `build_iw.py`) :
  - dehors (crochet `dgTopB20` dans `dgTopG` ; `dgTopG20` est déjà pris par `sea.js`) : la cloche dans l'embrasure de la porte (`blA`, cachée tant que les portes sont fermées ; `blSw`, `blRing` ondes violettes, `blKey` la petite serrure rouge, l'indice caché) ; les six héros `HR20` (`hrA`, `hrW` marche dans l'allée, `hrT` torches des chevaliers, `hrG` combat contre les gardes, `hrFear`, `hrHyp` yeux violets, `hrFight` ils s'entretuent par paires, `hrDie` ils tombent un par un, il reste des os) ;
  - dedans (crochet `dgRooms20` après `dgRooms18`), dans la caverne d'or : la couveuse magique `INC` (`inB`, `inGlow`), l'œuf d'or (`geA`, `geIn` il vole dans la couveuse, `geCr`, `geLt`, `geWob`). Le dragon d'or se pousse avec `drX` et `drZ` (`dungeon_worm.js`).
- Voix : un seul MP3 ElevenLabs (Adam, 15 répliques), **téléchargé directement** avec `creative_get_generations` (`preview_url`, `curl` passe), puis `prep20.py <dossier>` et `align20.py` ; prises 7 et 17 reprises des Jours 18 et 15. Les textes sont dans `takes20.json` ; `fake_words20.py` donne des temps provisoires.
- Montage : `tools/make_dungeon20.py` (assemblé par `tools/dungeon20/assemble20.py`). Son : `sound20.py` (= sound19 + `crack`), `mix20.sh` ; le mixage sortait à −13,2 LUFS avec un pic à +0,4 : l'audio a été remasterisé (`loudnorm` I=−14,6, TP=−2,2, puis limiteur) et remuxé sans réencoder l'image (−15,1 LUFS, pic −1,3). Couverture : `tools/cover_dungeon20.py`. Essais : `tools/dungeon20/bell_test.py`.

## Infinite Sea · Jour 1 (19 déc. 2026) · « The Key » (transition depuis Infinite Dungeon)
- Le nouveau jeu, choisi par Tony le 19 déc. : un navire contre le Kraken. Règles : 1 nouvel abonné = 1 marin (son nom sur la coque) ; le commentaire le plus liké = 1 construction par jour ; au jour 7, le Kraken sort de l'eau (compteur du HUD = 7 − jour). Point 0 : Instagram 23 880, TikTok 2 348. Zero est le marin n° 0.
- `engine/parts/sea.js` (nouveau, après `dungeon_ghost.js`, rendu par `renderSea` quand une prise a `sea: 1`, appel dans `render_api.js`) :
  - la mer coupée comme le donjon : un bloc d'eau (x de X0 à 0, y de Y0 à 0, surface z = 0, sable sous ZB + SED), faces vitrées (rayons, particules, ménisque), sable en coupe, ciel et mer lointaine (`seaSun` 0 = midi, 1 = coucher), `seaSwell` (houle), `seaDim`, `seaDark` ;
  - le navire (repère u le long du navire, proue à droite de l'écran ; v vers nous ; h vers le haut ; `seaW(u, v, h)`, `seaP`) : coque, pont, grand-voile à corne rapiécée et déchirée, foc, beaupré, gréement, drapeau noir au « 0 », barre, lanterne (`lanA`), tonneaux, caisse ; plaques de la coque `nmA` (ZERO, puis YOUR NAME lettre par lettre) ; plans des constructions `bpA` (canon, nid de pie, harpon) ; `shA`, `seaTilt` (gîte) ;
  - Zero sur le pont : `zsA zsU zsV zsF zsLand` (il tombe du ciel avec une colonne d'eau) `zsSpl zsPud zsSit zsWet zsFear zsLook zsLooky zsEars` ;
  - le Kraken : `krA krX krY krZ krS krPose` (0 il nage, 1 debout) `krDir krEye krLook krDil krSw` ; dans l'eau il est brumeux (canevas à part), vu à travers la surface c'est une masse sombre floue ; `krTop ksX ksY ksS ksEye` : son ombre aplatie sous le navire (ouverture) ;
  - sa tête hors de l'eau à côté du navire : `eyA eyU eyV eyS eyOpen eyLook eyDil eySpl` ; le bras qui s'enroule autour du mât : `tnA tnOff` ; l'indice caché : `keyG` (une serrure rouge dans sa pupille, 0,5 s).
  - Dans le donjon (crochet `dgTopG20` dans `dgTopG`) : `kIn` (la clé passe de la main de Zero au joyau rouge), `sbA` (la mer jaillit du portail de la porte), `sbWall` (la vague passe par-dessus le mur et avale Zero).
- HUD : `hud.sea: 1` (icône ancre pour SAILORS, `timeline.js` et `overlay.js`), `labels: ['SAILORS', 'BUILDS']`, `boxLabel: 'KRAKEN'`.
- Musique : `tools/sea1/shanty.py` (chant de marins en 6/8, accordéon, contrebasse, tapes de pieds, mains, violon ; sections hook, build, battle, silence, sad, end). Son : `tools/sea1/sound_sea1.py` (bruitages groan, wave, splash, squelch, drip), `mix_sea1.sh`.
- Voix : `takes_sea1.json`, `prep_sea1.py <dossier du MP3>` (un seul MP3 d'Adam avec les 9 répliques), `align_sea1.py episodes/sea1/voice`. `fake_words.py` : des temps provisoires tant que le MP3 n'est pas là.
- Montage : `tools/make_sea1.py` (assemblé par `tools/sea1/assemble_sea1.py` à partir de `s1_body.py`, `s1_common.py`, `s1_shots.py`, `s1_tail.py` et des blocs du donjon `tools/dungeon19/m19_common.py`). Essais : `tools/sea1/sea_test.py`, `tools/sea1/blast_test.py`. Couverture : `tools/cover_sea1.py`.

## Infinite Dungeon · Jour 21 · « Minus » (25 déc. 2026)
- Votes : Instagram @batfreak22 (27 likes) un anti-héros scellé dans l'œuf, libéré à l'éclosion ; TikTok ED (2 likes, aimé par le créateur) un demi-gobelin demi-dragon nommé Minus. Pas de construction (BUILDS reste 25). 0 nouvel abonné. 162 likes → 1 031 / 2 000 XP. Héros légendaire : 2 jours.
- Moteur : `engine/parts/dungeon_minus.js` (mnX radiographie de Minus dans l'œuf, mnEye, mnKey indice, mnSeal anneaux, mnBl rayon de feu 0→1 = impulsion, thA/thG/thC/thT/thBurn le voleur). `dgHero(..., {noTorch: 1})` retire la torche de l'archer.
- Commandes : `python3 -I tools/dungeon21/prep21.py <dossier mp3>` → `align21.py episodes/dungeon21/voice` → `assemble21.py` → `make_dungeon21.py` → `node engine/render.js video episodes/dungeon21/episode.json out/dungeon21/video.mp4 2` (3,5 min) → `bash tools/dungeon21/mix21.sh` → `python3 -I tools/cover_dungeon21.py`.
- Résultat : 70,5 s, −14,0 LUFS, pic −1,4 dB. Spectacle 47,6 s (rayon) / 50,5 s (cendres). Indice : trou de serrure rouge sur la poitrine de Minus, 52,4–52,9 s.
