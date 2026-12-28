# FarisCAM

[English](README.md) | [简体中文](README.zh.md) | [العربية](README.ar.md) | [Deutsch](README.de.md) | **Français** | [Español](README.es.md)

<img src="https://kboushi.github.io/fariscam/images/icon.png" width="120" alt="Icône FarisCAM">

FarisCAM est une application de bureau CAO/FAO 2D/3D pour macOS dédiée à la découpe de tôles et au fraisage 3D sur CNC, développée avec Python, PySide6, ezdxf, shapely et pyserial. Elle transforme un dessin DXF — par exemple une platine de châssis de drone en fibre de carbone — en G-code propre et compatible GRBL : import et aperçu du dessin, classification des contours, génération des trajectoires d'outil, imbrication des pièces sur une tôle, simulation du programme, puis envoi vers un contrôleur GRBL / FluidNC via un port série USB. L'interface est disponible en six langues.

![Fenêtre principale de FarisCAM](https://kboushi.github.io/fariscam/screenshot.png)

**Manuel d'utilisation :** [kboushi.github.io/fariscam](https://kboushi.github.io/fariscam/) est un guide pas à pas avec captures d'écran, disponible dans les six langues.

## Fonctionnalités

- **Import DXF et analyse des contours :** les entités LINE, CIRCLE, ARC, SPLINE et LWPOLYLINE sont converties en polylignes (les unités passent automatiquement en millimètres) puis classées en contours extérieurs, trous, îlots et lignes ouvertes. Les blocs (INSERT) sont développés, les rôles par calque détectés (`POCKET*` = poche, `DRILL*` = perçage, calques `DEFPOINTS` et de construction ignorés), et un rapport d'import indique par calque le nombre de contours fermés / ouverts / auto-sécants afin de choisir les calques à importer. Les auto-intersections sont réparées, les petits écarts refermés automatiquement et les unités manquantes clairement signalées. Une platine quadrirotor de 90 × 70 mm est fournie en démo.
- **Moteur de trajectoires :** compensation du rayon d'outil par décalage shapely, fraisage en avalant, passes en profondeur avec descente progressive, plongée droite ou en rampe, entrée / sortie tangentielles, languettes de maintien sur les contours extérieurs, évidement de poches avec îlots, perçage à pics (peck), usinage des trous en premier et déplacements au plus proche voisin entre usinages. Les boucles fermées sont approchées par des arcs G2/G3 dans la tolérance d'arc. Les trous plus petits que l'outil sont ignorés avec un avertissement.
- **Export G-code et post-processeurs :** GRBL 1.1 / FluidNC, LinuxCNC et un sous-ensemble Fanuc (numéro de programme O, début / fin par %, G40 G49 G80, retour origine G28) avec avances modales et uniquement les mots modifiés sur chaque ligne. Les programmes multi-outils sont regroupés par outil avec une pause M0 pour le changement manuel (ou `Tn M6` pour les firmwares à macros), et chaque export passe automatiquement par un lint.
- **Table d'outils et fichiers de projet :** table d'outils (T1 dans l'onglet FAO, à partir de T2 : diamètre, dents, type plat / boule / foret, longueur de coupe, saillie, ⌀ de tige et profil de porte-pince ER11 / ER16 / ER20 / ER25 ou aucun) avec un outil distinct pour contour, poche et perçage ; les fichiers de projet ‎.fariscam‎ enregistrent le DXF ou l'exemple, les paramètres, les outils, les fixations et le post-processeur, avec un menu des projets récents.
- **Imbrication sur tôle :** imbrication par étagères sur toute taille de tôle avec marge, espacement, rotation à 90°, copies et taux d'utilisation ; les pièces qui ne tiennent pas sont signalées.
- **Préréglages de procédé :** préréglages intégrés pour la fibre de carbone 3 mm et 2 mm, l'aluminium 3 mm et l'acrylique 5 mm ; vous pouvez enregistrer vos propres préréglages.
- **Simulateur et vérifications :** lecture avec lecture, pause, pas à pas, déplacement du curseur, vitesse de 1× à 300× et marqueur d'outil en direct. Les vérifications signalent les dépassements de limites logicielles, les déplacements rapides traversant la pièce, les coupes sous la tôle, les coupes dans le vide, la découpe avant mise en marche de la broche et les collisions avec des fixations / brides rectangulaires. Les conseils de procédé contrôlent la saillie de l'outil et la charge par dent selon la matière choisie, et le lint GRBL signale les instructions non prises en charge avec le numéro de ligne.
- **Modélisation CAO 3D :** un espace de travail 3D dédié (View → 3D Workspace, ⌘2) avec un modeleur à pile de fonctions sur un noyau de champ de hauteurs à 0,5 mm : extrusion, poche (borgne ou traversante), découpe suivant esquisse, révolution (dôme, cône, cylindre, tronc de cône), motifs linéaires et circulaires, chanfrein, congé et coque, à partir d'esquisses rectangle, cercle, lumière et polygone, avec activation, réordonnancement, annuler / rétablir, douze exemples 3D intégrés et import de maillages STL / OBJ. Export STL, STEP AP214, OBJ ou section DXF ; la vue 3D orbite, se déplace, zoome, coupe à tout Z, mesure point à point et bascule entre ombré, fil de fer et translucide.
- **FAO 3D :** six stratégies (2.5D layers, ébauche waterline, ébauche parallèle, finition parallèle, finition waterline, finition par projection) avec fraises plates, boule et toriques, pas transversal automatique piloté par la hauteur de crête (scallop), surépaisseur de finition et dessus de brut optionnel. La simulation d'enlèvement de matière affiche en direct les volumes enlevé, restant et sur-coupé ; les contrôles 3D ajoutent aux contrôles 2D le rapide traversant le brut, la coupe sous le fond, le sur-coup dans la surface du modèle et un contrôle de collision de l'ensemble de l'outil : arête, tige et profil du porte-pince ER choisi (ER11 / ER16 / ER20 / ER25) sont testés contre la pièce, et le message indique la saillie minimale sans collision ; le porte-outil est dessiné dans la simulation 3D. Les modèles 3D et les réglages FAO 3D sont enregistrés dans les projets `.fariscam`.
- **Contrôle machine GRBL / FluidNC :** connexion via USB série, envoi des programmes avec le contrôle de flux par comptage de caractères GRBL 1.1, suivi en direct de l'état, de la position, de l'avance et de la progression, puis pause / reprise, prise d'origine ($H), remise à zéro XY et Z, arrêt d'urgence E-STOP (réinitialisation logicielle) et déverrouillage ($X). À la connexion, elle interroge le contrôleur ($I, $$) pour afficher la version du firmware et la course réelle ($130/$131/$132) dans le panneau Machine, et le contrôle des limites logicielles du simulateur utilise cette course tant que la connexion est active.
- **Interfaces 2D et 3D séparées :** deux grands onglets en haut de la fenêtre (2D Sheet cutting / 3D Modeling & machining) changent d'espace de travail ; chacun a sa propre barre d'outils, ses onglets d'inspecteur, sa couleur d'accent et son badge dans la barre d'état, pour ne jamais mélanger découpe de tôles et travail 3D.
- **Apparence macOS :** les thèmes clair et sombre suivent le système, avec une palette raffinée crème, bordeaux et or, et une barre de menus native.
- **Interface en six langues :** 简体中文, English, العربية (de droite à gauche), Deutsch, Français et Español. Par défaut, FarisCAM suit la langue de macOS et utilise l'anglais si elle ne fait pas partie des six langues prises en charge ; vous pouvez changer de langue à tout moment dans Affichage → Langue, et votre choix manuel est mémorisé.

## Téléchargement et installation

Téléchargez la dernière version : [FarisCAM 0.4.0 pour Apple Silicon (arm64)](https://github.com/Kboushi/fariscam/releases/latest).

Il n'y a qu'un seul DMG d'installation, avec un texte d'aide en anglais dans la fenêtre d'installation. L'interface de l'application suit automatiquement la langue de macOS ; vous pouvez aussi changer de langue dans Affichage → Langue.

1. Ouvrez `FarisCAM-0.4.0-arm64.dmg`.
2. Glissez **FarisCAM** dans le dossier **Applications**, puis éjectez l'image disque.
3. Lancez FarisCAM depuis Launchpad ou Applications. L'interface suit la langue de macOS (l'anglais si elle n'est pas prise en charge) ; changez-la à tout moment dans Affichage → Langue.

Si macOS affiche un avertissement du type **« Apple could not verify ‘FarisCAM’ is free of malware… »**, cliquez sur **Done** (sans cliquer sur **Move to Trash**). Cela vient du fait que l'application est signée de façon ad hoc et non notariée par Apple, et non d'une détection de logiciel malveillant. Une fois FarisCAM placé dans Applications, exécutez la commande suivante dans le Terminal pour retirer l'attribut de quarantaine, puis rouvrez l'application :

```bash
xattr -dr com.apple.quarantine /Applications/FarisCAM.app
```

Nécessite un Mac à puce Apple Silicon (M1/M2/M3/M4, arm64).

## Compiler depuis les sources

```bash
uv sync
uv run fariscam
./packaging/build_dmg.sh
```

`uv` utilise automatiquement Python 3.15 comme indiqué dans `.python-version`. Le script de build génère `dist/FarisCAM-<version>-arm64.dmg`. Pour régénérer l'icône de l'application :

```bash
QT_QPA_PLATFORM=offscreen uv run python packaging/make_icon.py
```

## Exemples

- `examples/quad_plate.dxf` — platine de châssis quadrirotor de 90 × 70 mm (un contour extérieur, sept trous).
- `examples/quad_plate_cf3.nc` — G-code généré à partir de ce DXF avec le préréglage *Carbon fibre 3 mm · ⌀3*.
- `examples/honeycomb.dxf` — panneau allégé en nid d'abeille de 160 × 100 mm (90 alvéoles hexagonales).
- `examples/gear.dxf` — engrenage droit à 14 dents avec alésage et cinq trous d'allègement.
- `examples/robot_arm.dxf` — biellette de bras robot de 180 × 44 mm avec deux alésages et cercles de vis.
- `examples/truss.dxf` — support treillis hexagonal de 147 × 170 mm avec six alvéoles triangulaires.
- `examples/wrench.dxf` — clé plate de 187 × 46 mm.

Le bouton *Demo part ▾* de la barre d'outils permute directement entre les six exemples intégrés (plaque quadri, panneau nid d'abeille, engrenage, biellette de bras robot, support treillis hexagonal, clé plate) sans ouvrir de fichier. Dans l'espace 3D, le même bouton devient *3D example ▾* et liste douze modèles 3D intégrés (plaque de démo, bloc à gradins, bride, tour à dôme, écrou hexagonal, équerre en L, bol, bobine, dissipateur, bras à lumière, bouton étoile, couvercle à collerette) : choisir un exemple 3D reste en 3D, les exemples 2D n'apparaissent qu'en 2D.

Affichez toujours l'aperçu des trajectoires et lancez la simulation avant d'envoyer un programme à une machine réelle.

## Organisation du projet

```text
src/fariscam/app.py        Fenêtre principale, boîtes de dialogue, menus, changement de langue
src/fariscam/geometry.py   Lecture DXF, classification des contours, pièce de démo
src/fariscam/examples.py   Pièces d'exemple intégrées (6 pièces, export DXF)
src/fariscam/examples3d.py   Modèles d'exemple 3D intégrés (12 modèles)
src/fariscam/cam.py        Moteur de trajectoires et écriture du G-code
src/fariscam/tools.py      Table d'outils et affectation par opération
src/fariscam/post.py       Post-processeurs (GRBL, LinuxCNC, Fanuc) et lint d'export
src/fariscam/project.py    Fichiers de projet .fariscam et projets récents
src/fariscam/nest.py       Imbrication sur tôle
src/fariscam/presets.py    Préréglages intégrés et personnalisés
src/fariscam/sim.py        Analyseur G-code, données de lecture, vérifications du programme
src/fariscam/machine.py    Contrôleur série GRBL
src/fariscam/solid.py     noyau de fonctions 3D, champ de hauteurs, export STL / OBJ / STEP / section
src/fariscam/cam3d.py     stratégies de trajectoires 3D, contrôles 3D, simulation d'enlèvement
src/fariscam/view3d.py    vue 3D (orbite, déplacement, zoom, coupe, mesure)
src/fariscam/panel3d.py   panneau CAO 3D et FAO 3D de l'inspecteur
src/fariscam/canvas.py     Canevas de style CAO
src/fariscam/theme.py      Thème clair / sombre style macOS
src/fariscam/i18n.py       Traductions en six langues
src/fariscam/assets/       Icône de l'application
packaging/                 Scripts de build DMG et notes d'installation
examples/                  Exemples DXF et G-code
docs/                      Site du manuel (GitHub Pages ; accueil anglais dans docs/index.html)
docs/requirements.md       Cahier des charges par phases (chinois)
tools/export_examples.py   Exporter les pièces d'exemple vers examples/*.dxf
tools/docs_site/           Générateur du site du manuel
```

## Confidentialité

FarisCAM fonctionne entièrement en local. Un port série n'est ouvert que lorsque vous cliquez sur « Connecter », et rien n'est envoyé sur Internet. Vos préréglages personnalisés sont enregistrés dans `~/Library/Application Support/FarisCAM/presets.json` et les préférences d'interface dans `~/Library/Preferences/com.fariscam.FarisCAM.plist`.

## Licence

Copyright © 2026 Kboushi.

Distribué sous [Apache License, Version 2.0](LICENSE).
