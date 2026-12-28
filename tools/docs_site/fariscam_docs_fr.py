UI = {
    "meta_description": "Manuel d'utilisation de FarisCAM, application macOS de CAO et FAO 2D/3D : chapitres illustrés par fonction, captures en interface anglaise et pas-à-pas.",
    "brand_sub": "Manuel d'utilisation",
    "nav_aria": "Changer le sommaire",
    "quick": "Démarrage rapide",
    "groups": {
        "start": "Pour commencer",
        "workflow": "Le cœur du flux de travail",
        "run": "Vérifier et usiner",
        "threed": "CAO et FAO 3D",
        "reference": "Réglages et référence",
    },
    "footer": "Manuel de FarisCAM · pour FarisCAM v0.4.0 · captures en interface anglaise",
    "back": "← Précédent",
    "next": "Suivant →",
    "home": "Accueil du manuel",
    "hero_eyebrow": "FARISCAM v0.4.0 · MANUEL D'UTILISATION",
    "hero_title": "Manuel d'utilisation de FarisCAM",
    "hero_p": "FarisCAM est une application de bureau macOS de CAO et FAO 2D/3D pour la découpe de tôles et le fraisage 3D sur CNC. Ce manuel est composé de 11 chapitres indépendants et illustrés qui vous mènent, étape par étape, d'un dessin DXF à une machine : quoi faire d'abord, quoi faire ensuite — jusqu'à l'envoi direct vers votre fraiseuse GRBL / FluidNC.",
    "hero_tags": [
        "Import DXF et analyse des contours",
        "Trajectoires et préréglages",
        "Imbrication sur tôle",
        "Export G-code compatible GRBL",
        "Simulation et contrôle du programme",
        "Contrôle machine GRBL / FluidNC",
        "Modélisation CAO 3D et FAO 3D",
        "Six langues d'interface",
    ],
    "hero_img_alt": "Vue d'ensemble de la fenêtre principale de FarisCAM avec 7 repères numérotés",
    "hero_caption": "<b>Vue d'ensemble de l'interface</b> : les sept numéros de l'image désignent successivement la barre d'outils, le canevas, les onglets de l'inspecteur, le panneau préréglage et paramètres, la case d'aperçu et le bouton d'export, le panneau de simulation et la barre d'état (détails dans « Vue d'ensemble et démarrage rapide »).",
    "meta_note": "<b>À propos des captures et des noms</b> : ce manuel est en français, mais toutes les captures montrent l'<b>interface anglaise</b> de FarisCAM (View → Language → English). Les noms des éléments d'interface sont donc cités tels qu'ils apparaissent dans l'application, par exemple « Open DXF… », pour que vous puissiez les retrouver sur les captures. Cliquez sur une capture pour l'agrandir.",
    "start_heading": "Commencez ici",
    "start_steps": [
        "<strong>Ouvrez un dessin ou utilisez la pièce de démo</strong> : au démarrage, FarisCAM charge automatiquement la platine quadrirotor 90 × 70 mm intégrée et calcule aussitôt la trajectoire. Cliquez sur « Open DXF… » (<kbd>⌘O</kbd>) pour charger votre dessin, ou « Demo part » pour revenir à la pièce de démo.",
        "<strong>Choisissez un préréglage</strong> : dans l'onglet <strong>CAM</strong> de l'inspecteur à droite, sélectionnez un préréglage intégré (par exemple « Carbon fibre 3 mm · ⌀3 ») ou ajustez le diamètre d'outil, la profondeur, la descente par passe, l'avance et les languettes. L'aperçu se met à jour instantanément.",
        "<strong>Exportez le G-code</strong> : cliquez sur « Export G-code… » (<kbd>⌘S</kbd>) pour enregistrer un fichier <code>.nc</code>. C'est le fichier que la machine lira réellement.",
        "<strong>Simulez et vérifiez</strong> : cliquez sur « Simulate G-code… » pour ouvrir le fichier exporté, lancez la lecture et consultez le résultat des contrôles automatiques. Corrigez toutes les erreurs ✖ avant de passer sur la machine.",
        "<strong>Optionnel : imbrication et usinage</strong> : « Nest… » remplit une tôle avec des copies de la pièce ; l'onglet <strong>Machine</strong> se connecte en USB à un contrôleur GRBL / FluidNC et envoie le travail.",
    ],
    "browse_heading": "Parcourir par fonction",
    "appendix_num": "Annexe",
    "appendix_title": "Vue d'ensemble de la barre de menus",
    "appendix_desc": "Toutes les entrées des menus File / View / Help, ainsi que les boutons de la barre d'outils et les raccourcis clavier.",
    "site_title_suffix": "Manuel de FarisCAM",
}

CHAPTERS = {}

CHAPTERS["overview"] = {
    "title": "Vue d'ensemble et démarrage rapide",
    "summary": "Découvrez les 7 zones principales de la fenêtre, la barre d'outils et les trois menus, puis produisez votre premier fichier G-code en cinq minutes.",
    "lead": "Ce chapitre vous présente d'abord l'interface de FarisCAM : ce que fait chacune des 7 zones numérotées, ce que contiennent les trois menus et la barre d'outils, et comment dérouler en quelques minutes le cycle « ouvrir un dessin → vérifier la trajectoire → exporter le G-code → simuler ».",
    "body": """
    <h2 id="what">1. Ce que fait FarisCAM, et ce qu'il ne fait pas</h2>
    <p>FarisCAM est un outil de <strong>CAM 2D</strong> pour la découpe de plaques planes (fibre de carbone, aluminium, acrylique…) : il lit les dessins au format DXF, calcule la trajectoire de l'outil le long de chaque contour et produit du <strong>G-code compatible GRBL</strong> exécutable par une fraiseuse CNC. Le flux complet :</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Étape</th><th>Ce qui se passe</th><th>Où dans FarisCAM</th></tr></thead>
        <tbody>
          <tr><td>1. Lire le dessin</td><td>Lire le fichier DXF et classer chaque boucle fermée en contour extérieur, trou ou îlot</td><td><code>Open DXF…</code> (<kbd>⌘O</kbd>) ou <code>Demo part</code> intégré</td></tr>
          <tr><td>2. Générer la trajectoire</td><td>Calculer pour chaque contour la compensation de rayon d'outil, les passes en profondeur et les languettes</td><td><strong>Inspector → CAM</strong> à droite, aperçu en direct sur le canevas</td></tr>
          <tr><td>3. Exporter le G-code</td><td>Écrire la trajectoire dans un fichier <code>.nc</code> au dialecte GRBL</td><td><code>Export G-code…</code> (<kbd>⌘S</kbd>)</td></tr>
          <tr><td>4. Vérifier</td><td>Relire n'importe quel fichier <code>.nc</code> et contrôler collisions, dépassements et coupes dans le vide</td><td><code>Simulate G-code…</code> et le panneau Simulation en bas</td></tr>
          <tr><td>5. Usiner sur la machine</td><td>Envoyer le travail au contrôleur GRBL / FluidNC par port série USB</td><td><strong>Inspector → Machine</strong> à droite (optionnel ; les étapes 1–4 se font aussi sans machine)</td></tr>
        </tbody>
      </table>
    </div>
    <div class="note">
      <span class="tag">Remarque</span>FarisCAM n'est pas un logiciel de dessin CAO : il ne dessine rien. Dessinez la pièce dans votre logiciel de CAO habituel (Fusion 360, FreeCAD, AutoCAD, LightBurn…), exportez en DXF, puis ouvrez-la ici. Les étapes 1–4 ne nécessitent aucune fraiseuse ; seule l'étape 5 demande du matériel.
    </div>

    <h2 id="layout">2. La fenêtre principale en un coup d'œil</h2>
    <p>FarisCAM n'a qu'une fenêtre principale, divisée en quatre zones : en haut la barre d'onglets d'espaces de travail et la barre d'outils, à gauche le canevas, à droite l'inspecteur (Inspector), en bas le panneau de simulation (Simulation). Les deux grands onglets en haut — <strong>2D Sheet cutting</strong> et <strong>3D Modeling &amp; machining</strong> — basculent entre l'espace 2D et l'espace 3D ; chaque espace de travail a sa propre barre d'outils et ses propres onglets d'inspecteur. Les numéros de la capture correspondent au tableau ci-dessous.</p>

    <figure class="shot">
      <img src="{{P}}images/interface-overview.png" alt="Vue d'ensemble de la fenêtre principale de FarisCAM avec 7 repères numérotés">
      <figcaption><b>Fig. 1-1</b>　Vue d'ensemble de l'interface : les numéros 1–7 correspondent aux zones du tableau ci-dessous (interface anglaise, pièce de démo chargée)</figcaption>
    </figure>

    <div class="table-wrap">
      <table>
        <thead><tr><th>N°</th><th>Zone</th><th>Nom dans l'interface anglaise</th><th>Rôle</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>Onglets d'espaces de travail et barre d'outils</td><td>2D Sheet cutting / 3D Modeling &amp; machining, puis Open DXF… / Demo part / Fit view / Nest… / Export G-code… / Simulate G-code…</td><td>Les deux grands onglets changent d'espace de travail. La barre d'outils 2D contient les six actions ci-dessous ; l'espace 3D affiche une barre plus courte (3D example, Fit view, Export G-code…, Simulate G-code…) et masque les boutons Open DXF… et Nest… réservés au 2D.</td></tr>
          <tr><td>2</td><td>Canevas</td><td>—</td><td>Canevas sombre de style CAO : contours de la pièce et trajectoire vert menthe. Molette pour zoomer, glisser avec le bouton enfoncé pour déplacer, <kbd>F</kbd> pour ajuster la vue. Contour extérieur doré, trous corail, îlots verts, lignes ouvertes ambre ; les pointillés gris sont les déplacements rapides.</td></tr>
          <tr><td>3</td><td>Onglets de l'inspecteur</td><td>Inspector → CAM / Machine (2D) · Machine / 3D (3D)</td><td>Le panneau latéral droit. Dans l'espace 2D il a deux onglets : <strong>CAM</strong> pour les paramètres de procédé et les préréglages, <strong>Machine</strong> pour la connexion au contrôleur ; dans l'espace 3D l'onglet CAM est masqué et l'onglet <strong>3D</strong> apparaît à côté de <strong>Machine</strong>.</td></tr>
          <tr><td>4</td><td>Panneau préréglage et paramètres</td><td>Preset / Save… / ✕ / champs de paramètres</td><td>Onglet <strong>CAM</strong> : choisissez d'abord un préréglage intégré ou personnalisé, puis affinez le diamètre d'outil, la profondeur, la descente par passe, l'avance, la broche, le Z de sécurité et les languettes. La trajectoire est recalculée immédiatement.</td></tr>
          <tr><td>5</td><td>Case d'aperçu et export</td><td>Show toolpath preview / Export G-code…</td><td>La case active/désactive la superposition de la trajectoire en direct sur le canevas ; le bouton bordeaux <strong>Export G-code…</strong> enregistre la pièce et les paramètres courants dans un fichier <code>.nc</code>.</td></tr>
          <tr><td>6</td><td>Panneau de simulation</td><td>Simulation</td><td>Barre de lecture en bas pour le programme G-code chargé : Restart, Play / Pause, Next move, curseur de progression, temps écoulé/total, lecture Z, vitesse (1×–300×) et résultat des contrôles automatiques.</td></tr>
          <tr><td>7</td><td>Barre d'état</td><td>—</td><td>Tout à gauche, un badge coloré d'espace de travail (« 2D Sheet cutting » bordeaux ou « 3D Modeling &amp; machining » doré). À côté, résumé de la pièce ou du résultat d'imbrication (dimensions, nombre de contours, longueur de coupe totale) ou message bref comme « Saved … ». À droite, coordonnées du curseur en direct (mm).</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="toolbar">3. Les boutons de la barre d'outils</h2>
    <p>La barre d'outils ci-dessous appartient à l'espace <strong>2D</strong>. L'espace <strong>3D</strong> affiche sa propre barre, plus courte : <code>3D example ▾</code>, <code>Fit view</code>, <code>Export G-code…</code> et <code>Simulate G-code…</code> (Open DXF… et Nest… sont réservés au 2D).</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Bouton</th><th>Raccourci</th><th>Rôle</th></tr></thead>
        <tbody>
          <tr><td>Open DXF…</td><td><kbd>⌘O</kbd></td><td>Ouvre la boîte de dialogue pour charger un dessin <code>.dxf</code>, convertit automatiquement en millimètres et reconnaît chaque contour. En cas de succès, la barre d'état affiche dimensions et nombre de contours par type.</td></tr>
          <tr><td>Demo part</td><td>—</td><td>Recharge la platine quadrirotor 90 × 70 mm intégrée (1 contour extérieur, 7 trous) : retour immédiat à un exemple connu comme correct.</td></tr>
          <tr><td>Fit view</td><td><kbd>F</kbd></td><td>Après zoom ou déplacement, réajuste la pièce entière (ou le programme G-code chargé) dans le canevas.</td></tr>
          <tr><td>Nest…</td><td>—</td><td>Ouvre la boîte d'imbrication pour placer plusieurs copies de la pièce courante sur une tôle aux dimensions choisies, voir <a href="nest.html">Imbrication sur tôle</a>.</td></tr>
          <tr><td>Export G-code…</td><td><kbd>⌘S</kbd></td><td>Génère la trajectoire avec les paramètres courants et l'enregistre dans un fichier <code>.nc</code> compatible GRBL, voir <a href="export.html">Exporter le G-code</a>.</td></tr>
          <tr><td>Simulate G-code…</td><td>—</td><td>Ouvre un fichier <code>.nc</code> / <code>.gcode</code> dans le simulateur : lecture, marqueur d'outil et contrôles automatiques, voir <a href="simulate.html">Simulation et vérification</a>.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="menus">4. Vue d'ensemble de la barre de menus</h2>
    <p>FarisCAM utilise la barre de menus native de macOS en haut de l'écran (pas dans la fenêtre) :</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Menu</th><th>Entrées</th><th>Description</th></tr></thead>
        <tbody>
          <tr><td>File</td><td>Open DXF… (<kbd>⌘O</kbd>) · Open project… (<kbd>⌘⇧O</kbd>) · Recent projects · Save project… (<kbd>⌘⇧S</kbd>) · Export G-code… (<kbd>⌘S</kbd>) · Simulate G-code… · Run G-code on machine… · Quit FarisCAM (<kbd>⌘Q</kbd>)</td><td>Toutes les actions liées aux fichiers et aux travaux ; « Run G-code on machine… » exige une connexion préalable dans l'onglet Machine.</td></tr>
          <tr><td>View</td><td>2D Workspace (<kbd>⌘1</kbd>) · 3D Workspace (<kbd>⌘2</kbd>) · Fit view (<kbd>F</kbd>) · Language → 简体中文 / English / العربية / Deutsch / Français / Español</td><td>Le changement de langue actualise toute l'interface immédiatement (l'arabe passe automatiquement en disposition de droite à gauche) ; le choix est mémorisé pour le prochain démarrage. Les entrées d'espace de travail correspondent aux deux grands onglets en haut de la fenêtre.</td></tr>
          <tr><td>Help</td><td>About FarisCAM</td><td>Affiche le nom et le numéro de version de l'application.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="quickstart">5. Votre première pièce en cinq minutes</h2>
    <p>Ce parcours n'utilise que la pièce de démo intégrée et le fichier G-code d'exemple, sans aucune connexion machine :</p>
    <ol class="steps">
      <li><strong>Lancer FarisCAM</strong> : la platine de démo est déjà chargée ; contour extérieur doré, trous corail et trajectoire vert menthe sont bien visibles. Au premier lancement, l'interface suit automatiquement la langue de macOS (l'anglais si elle ne fait pas partie des six langues prises en charge) ; changez-la à tout moment dans <strong>View → Language</strong>.</li>
      <li><strong>Apprivoiser le canevas</strong> : molette pour zoomer, glisser au bouton gauche pour déplacer, <kbd>F</kbd> (ou « Fit view ») pour ajuster. Les coordonnées du curseur s'affichent en bas à droite.</li>
      <li><strong>Essayer les préréglages</strong> : dans l'onglet <strong>CAM</strong>, passez la liste de « Carbon fibre 3 mm · ⌀3 » à « Aluminium 3 mm · ⌀3 » — avance et descente par passe changent, l'aperçu est recalculé aussitôt. Revenez à « Carbon fibre 3 mm · ⌀3 » ou modifiez n'importe quel champ numérique pour voir l'effet.</li>
      <li><strong>Ouvrir un dessin (optionnel)</strong> : cliquez sur <code>Open DXF…</code> (<kbd>⌘O</kbd>) et choisissez <code>examples/quad_plate.dxf</code> du dépôt — la même pièce, mais issue d'un vrai fichier DXF.</li>
      <li><strong>Exporter le G-code</strong> : cliquez sur <code>Export G-code…</code> (<kbd>⌘S</kbd>), gardez le nom par défaut <code>quad_plate.nc</code> et enregistrez. La barre d'état affiche « Saved … » ; ce fichier est le produit final.</li>
      <li><strong>Simuler</strong> : cliquez sur <code>Simulate G-code…</code> et choisissez le fichier qui vient d'être enregistré (ou <code>examples/quad_plate_cf3.nc</code> du dépôt). Dans le panneau Simulation en bas, appuyez sur ▶ à 25× et regardez le marqueur d'outil suivre chaque trajectoire ; « ✓ No issues » doit s'afficher en dessous.</li>
      <li><strong>Sur la machine (seulement si vous en avez une)</strong> : branchez le contrôleur GRBL / FluidNC en USB, ouvrez <strong>Inspector → Machine</strong>, choisissez le port et cliquez sur <strong>Connect</strong>, puis sur <strong>Run G-code on machine…</strong> pour choisir le fichier <code>.nc</code> exporté, voir <a href="machine.html">Contrôle GRBL / FluidNC</a>.</li>
    </ol>
    <div class="tip">
      <span class="tag">Astuce</span>Retenez l'ordre des boutons : <strong>ouvrir le DXF → régler les paramètres → exporter le G-code → simuler → (avec machine) lancer</strong>. Les chapitres suivants détaillent chaque étape.
    </div>

    <h2 id="next">6. Étape suivante</h2>
    <ul class="checks">
      <li>Pas encore installé, ou avertissement macOS au premier lancement ? Voir <a href="install.html">Installation, lancement et fichiers</a>.</li>
      <li>Vous voulez importer votre propre dessin ? Voir <a href="dxf.html">Import DXF et analyse des contours</a>.</li>
      <li>Vous voulez régler outil, profondeur, vitesse et languettes ? Voir <a href="toolpath.html">Trajectoires et préréglages</a>.</li>
      <li>Vous voulez plusieurs copies sur une tôle ? Voir <a href="nest.html">Imbrication sur tôle</a>.</li>
      <li>Prêt à écrire le fichier <code>.nc</code> ? Voir <a href="export.html">Exporter le G-code</a>.</li>
      <li>Vous voulez contrôler le programme avant d'attaquer la matière ? Voir <a href="simulate.html">Simulation et vérification</a>.</li>
      <li>Vous voulez piloter une vraie machine ? Voir <a href="machine.html">Contrôle GRBL / FluidNC</a>.</li>
      <li>Un problème ? Voir <a href="faq.html">FAQ et dépannage</a>.</li>
    </ul>
    """,
}

CHAPTERS["install"] = {
    "title": "Installation, lancement et fichiers",
    "summary": "Installer depuis le DMG, gérer l'alerte Gatekeeper de macOS, lancer depuis les sources, et savoir où sont enregistrés réglages, préréglages et exemples.",
    "lead": "Ce chapitre explique comment installer FarisCAM sur votre Mac, ce qu'il faut faire au premier lancement, et où se trouvent les fichiers qu'il lit, écrit et enregistre — utile pour désinstaller proprement ou travailler depuis les sources.",
    "body": """
    <h2 id="download">1. Installer depuis le DMG</h2>
    <p>Téléchargez la dernière version sur <a href="https://github.com/Kboushi/fariscam/releases/latest" target="_blank" rel="noopener">github.com/Kboushi/fariscam/releases</a>. Il n'y a qu'un seul DMG d'installation : <code>FarisCAM-0.4.0-arm64.dmg</code>, avec un texte d'aide en anglais dans la fenêtre d'installation. Nécessite un <strong>Mac avec puce Apple Silicon</strong> (M1 / M2 / M3 / M4, arm64).</p>
    <ol class="steps">
      <li>Double-cliquez sur <code>FarisCAM-0.4.0-arm64.dmg</code> pour afficher la fenêtre d'installation.</li>
      <li>Glissez <strong>FarisCAM</strong> sur l'icône du dossier <strong>Applications</strong> à droite ; macOS copie l'application dans <code>/Applications/FarisCAM.app</code>.</li>
      <li>Éjectez l'image disque avec ⌘E, puis ouvrez FarisCAM depuis Launchpad ou Applications.</li>
    </ol>
    <p>Toutes les dépendances (exécutable Python, PySide6, ezdxf, shapely, pyserial…) sont embarquées dans <code>FarisCAM.app</code> : inutile d'installer Python ou un autre logiciel.</p>

    <h2 id="gatekeeper">2. Premier lancement et alerte macOS</h2>
    <p>FarisCAM est signé ad hoc et non notarié par Apple ; macOS peut donc afficher au premier lancement <strong>« Apple could not verify ‘FarisCAM’ is free of malware… »</strong>. Ce n'est pas une alerte de virus — cliquez sur <strong>Done</strong> (pas sur « Move to Trash »), puis exécutez dans le Terminal la commande suivante pour retirer l'attribut de quarantaine, et rouvrez l'application :</p>
    <pre><code>xattr -dr com.apple.quarantine /Applications/FarisCAM.app</code></pre>
    <div class="note">
      <span class="tag">Remarque</span>Aucun réglage initial n'est nécessaire : au démarrage, l'interface suit automatiquement la langue de macOS et utilise l'anglais si cette langue ne fait pas partie des six prises en charge (简体中文, English, العربية, Deutsch, Français, Español). Vous pouvez la changer à tout moment dans <strong>View → Language</strong> ; votre choix manuel est mémorisé.
    </div>

    <h2 id="source">3. Lancer ou compiler depuis les sources</h2>
    <p>Pour le développement, installez d'abord <a href="https://docs.astral.sh/uv/" target="_blank" rel="noopener">uv</a>. À la racine du dépôt :</p>
    <pre><code>uv sync
uv run fariscam
./packaging/build_dmg.sh</code></pre>
    <p><code>uv sync</code> installe les dépendances avec la version de Python fixée dans <code>.python-version</code> (3.15) ; <code>uv run fariscam</code> lance l'application directement ; <code>./packaging/build_dmg.sh</code> construit <code>dist/FarisCAM-0.4.0-arm64.dmg</code> avec PyInstaller. Pour régénérer l'icône :</p>
    <pre><code>QT_QPA_PLATFORM=offscreen uv run python packaging/make_icon.py</code></pre>

    <h2 id="files">4. Où sont les fichiers</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Élément</th><th>Emplacement</th><th>Description</th></tr></thead>
        <tbody>
          <tr><td>L'application</td><td><code>/Applications/FarisCAM.app</code></td><td>Un seul paquet autonome ; pour désinstaller, direction la corbeille.</td></tr>
          <tr><td>Préférences d'interface</td><td><code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code></td><td>Enregistre la langue choisie manuellement dans View → Language (clé <code>ui/language</code>).</td></tr>
          <tr><td>Préréglages personnalisés</td><td><code>~/Library/Application Support/FarisCAM/presets.json</code></td><td>Créé lors du clic sur <strong>Save…</strong> dans le panneau CAM ; supprimez le fichier pour revenir aux préréglages d'origine.</td></tr>
          <tr><td>Fichiers d'exemple</td><td><code>examples/quad_plate.dxf</code>, <code>examples/quad_plate_cf3.nc</code>, <code>honeycomb.dxf</code>, <code>gear.dxf</code>, <code>robot_arm.dxf</code>, <code>truss.dxf</code>, <code>wrench.dxf</code></td><td>Dans le dépôt : la platine quadrirotor avec son G-code, plus cinq autres pièces d'exemple (panneau nid d'abeille, engrenage, biellette de bras robot, support treillis hexagonal, clé plate). Le bouton <strong>Demo part ▾</strong> de la barre d'outils charge directement les six exemples intégrés, sans ouvrir de fichier.</td></tr>
          <tr><td>G-code exporté</td><td>l'emplacement de votre choix dans la boîte d'enregistrement</td><td>Noms par défaut : <code>quad_plate.nc</code> (d'après le DXF), <code>demo_plate.nc</code> ou <code>nested.nc</code>.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Désinstallation : quittez FarisCAM et glissez <code>/Applications/FarisCAM.app</code> dans la corbeille. Pour un nettoyage complet, supprimez aussi les fichiers de préférences et de préréglages ci-dessus.</p>

    <h2 id="formats">5. Fichiers lus et écrits par FarisCAM</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Sens</th><th>Format</th><th>Usage</th></tr></thead>
        <tbody>
          <tr><td>Lecture</td><td>DXF (<code>.dxf</code>)</td><td>Géométrie nécessaire au CAM : entités LINE, CIRCLE, ARC, ELLIPSE, SPLINE, LWPOLYLINE, POLYLINE, converties automatiquement en millimètres.</td></tr>
          <tr><td>Lecture</td><td>G-code (<code>.nc</code>, <code>.gcode</code>)</td><td>Lecture et contrôles automatiques dans le simulateur ; ce sont aussi les fichiers envoyés à la machine.</td></tr>
          <tr><td>Écriture</td><td>G-code (<code>.nc</code>)</td><td>Programme d'usinage compatible GRBL, avec commentaires d'en-tête décrivant outil et procédé.</td></tr>
          <tr><td>Écriture</td><td>JSON (<code>presets.json</code>)</td><td>Préréglages de procédé personnalisés.</td></tr>
          <tr><td>Écriture</td><td>Projet (<code>.fariscam</code>)</td><td>Enregistré via File → Save project… : source du dessin, paramètres CAM, outils, fixations et post-processeur.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">6. Étape suivante</h2>
    <ul class="checks">
      <li>Nouveau dans l'application ? Commencez par <a href="overview.html">Vue d'ensemble et démarrage rapide</a>.</li>
      <li>Prêt à charger un dessin ? Voir <a href="dxf.html">Import DXF et analyse des contours</a>.</li>
      <li>Problème d'installation ou de lancement ? Voir <a href="faq.html">FAQ et dépannage</a>.</li>
    </ul>
    """,
}

CHAPTERS["dxf"] = {
    "title": "Import DXF et analyse des contours",
    "summary": "Entités DXF et unités prises en charge, ouverture du dessin, classement en contour extérieur / trou / îlot / ouvert, et ce qu'il faut vérifier après l'import.",
    "lead": "Déchet en entrée, déchet en sortie : la qualité de la trajectoire dépend d'un dessin 2D propre et fermé. Ce chapitre explique ce que FarisCAM lit dans un DXF, comment il classe chaque boucle et ce qu'il faut contrôler juste après l'import.",
    "body": """
    <h2 id="formats">1. Ce que l'on peut importer</h2>
    <p>FarisCAM lit l'<strong>espace objet (Model Space)</strong> du DXF et discrétise chaque courbe 2D en polyligne avec une tolérance de 0,05 mm. Types d'entités pris en charge :</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Entité</th><th>Description</th></tr></thead>
        <tbody>
          <tr><td>LINE</td><td>Segment droit. Les extrémités doivent se toucher exactement pour former une boucle fermée usinable.</td></tr>
          <tr><td>LWPOLYLINE / POLYLINE</td><td>Le plus pratique pour les contours ; dans la CAO, marquez la polyligne comme <em>fermée</em>.</td></tr>
          <tr><td>CIRCLE</td><td>Fermé par nature — c'est en général un trou de fixation.</td></tr>
          <tr><td>ARC</td><td>Ne compte comme contour fermé que s'il rejoint d'autres entités pour former une boucle.</td></tr>
          <tr><td>ELLIPSE</td><td>Approché par une polyligne fermée.</td></tr>
          <tr><td>SPLINE</td><td>Approché par une polyligne ; s'il doit être un contour extérieur ou un trou, fermez-le dans la CAO.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Les <strong>unités</strong> viennent de l'en-tête du DXF (<code>$INSUNITS</code>) et sont converties en millimètres : pouce ×25,4, pied ×304,8, millimètre ×1, centimètre ×10, mètre ×1000. Si l'unité n'est pas définie (ou peu courante), FarisCAM considère des millimètres. Textes, cotations, hachures, solides 3D et autres entités non tracées sont ignorés.</p>
    <div class="tip">
      <span class="tag">Astuce</span>Avant d'exporter depuis la CAO : gardez tout dans le plan XY, placez la géométrie dans l'espace objet (explosez les blocs / INSERT), fermez chaque contour extérieur et chaque trou, et exportez en DXF ASCII (R2010 ou plus récent convient).
    </div>

    <h2 id="import">2. Ouvrir un DXF</h2>
    <p>Cliquez sur <strong>Open DXF…</strong> dans la barre d'outils (ou <strong>File → Open DXF…</strong>, ou <kbd>⌘O</kbd>) et choisissez un fichier <code>.dxf</code>. Après chargement, la barre d'état affiche un résumé, par exemple :</p>
    <pre><code>examples/quad_plate.dxf  ·  90.0 × 70.0 mm  ·  1 outer / 7 holes / 0 islands / 0 open  ·  cut 1358 mm</code></pre>
    <figure class="shot">
      <img src="{{P}}images/dxf-loaded.png" alt="FarisCAM après le chargement de examples/quad_plate.dxf">
      <figcaption><b>Fig. 3-1</b>　Le dessin importé : la barre d'état donne le nom du fichier, la boîte englobante, le nombre de contours par type et la longueur de coupe ; la trajectoire s'affiche aussitôt en aperçu</figcaption>
    </figure>
    <p>Si le fichier ne se lit pas, une boîte d'avertissement affiche l'erreur ; s'il s'ouvre sans aucun tracé utilisable, un message indique l'absence de géométrie. À tout moment, <strong>Demo part</strong> ramène à l'exemple intégré.</p>

    <h2 id="classification">3. Comment les contours sont classés</h2>
    <p>Chaque boucle fermée est comparée aux autres par inclusion : ce qui n'est dans aucune boucle est un <strong>outer</strong> (contour extérieur) ; ce qui est dans le contour extérieur est un <strong>hole</strong> (trou) ; ce qui est dans un trou est un <strong>island</strong> (îlot, matière conservée). Les lignes, arcs ou polylignes non fermés sont des <strong>open</strong> (ouverts). Le canevas les distingue par couleur :</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Type</th><th>Couleur</th><th>Signification</th><th>Usinage</th></tr></thead>
        <tbody>
          <tr><td>outer</td><td>Doré</td><td>Bord fermé le plus extérieur de la pièce</td><td>Outil décalé vers l'extérieur ; usiné en dernier, avec languettes (Tabs) sur la dernière passe</td></tr>
          <tr><td>hole</td><td>Corail</td><td>Boucle fermée à l'intérieur du contour extérieur</td><td>Outil décalé vers l'intérieur ; usiné en premier pour que la pièce reste maintenue</td></tr>
          <tr><td>island</td><td>Vert</td><td>Boucle fermée dans un trou (matière à conserver)</td><td>Outil décalé vers l'extérieur ; usiné après les trous et avant le contour extérieur</td></tr>
          <tr><td>open</td><td>Ambre</td><td>Ligne, arc ou polyligne non fermé</td><td>Pas usiné comme une poche, mais en un seul trait le long de la ligne ; si c'était un trou, vérifiez le dessin</td></tr>
        </tbody>
      </table>
    </div>
    <p>Les traits vert menthe superposés aux contours sont le trajet du centre de l'outil (résultat du décalage du rayon) ; les pointillés gris sont les déplacements rapides entre éléments à la hauteur Safe Z.</p>

    <h2 id="check">4. Que vérifier après l'import</h2>
    <ul class="checks">
      <li><strong>Dimensions :</strong> comparez <code>W × H</code> dans la barre d'état aux dimensions réelles du dessin. Un facteur 25,4 (ou 1/25,4) signale une unité erronée — corrigez-la dans la CAO et réexportez.</li>
      <li><strong>Nombres :</strong> la platine de démo affiche <code>1 outer / 7 holes / 0 islands / 0 open</code>. Pour une pièce censée être entièrement fermée, une valeur non nulle pour <code>open</code> signifie qu'une boucle est interrompue.</li>
      <li><strong>Trous :</strong> chaque trou dessiné doit apparaître en corail. Les trous plus petits que le diamètre d'outil sont ignorés automatiquement, avec un avertissement après la longueur de coupe (par ex. <code>⚠ hole loop skipped: too small for ⌀6 mm tool</code>).</li>
      <li><strong>Trajectoire :</strong> le tracé vert doit longer chaque contour avec un décalage régulier. Activez/désactivez-le avec la case <strong>Show toolpath preview</strong> de l'onglet CAM ; molette pour zoomer, glisser pour déplacer, <kbd>F</kbd> pour ajuster.</li>
    </ul>

    <h2 id="report">5. Rapport d'import, blocs et rôles de calques</h2>
    <p>Avant le chargement, FarisCAM développe récursivement les blocs (INSERT) et ouvre le <strong>rapport d'import DXF</strong>. Il liste chaque calque avec son rôle et le nombre de contours fermés, de chemins ouverts et d'auto-intersections :</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Rôle du calque</th><th>Nom du calque</th><th>Usinage</th></tr></thead>
        <tbody>
          <tr><td>Découpe (Cut through)</td><td>tout autre calque</td><td>Découpe normale des contours / trous</td></tr>
          <tr><td>Poche (Pocket)</td><td><code>POCKET*</code></td><td>Évidé jusqu'à la profondeur de poche ; les contours des autres calques à l'intérieur restent des îlots</td></tr>
          <tr><td>Perçage (Drill)</td><td><code>DRILL*</code></td><td>Perçage à pics au centre du cercle jusqu'à Cut depth</td></tr>
          <tr><td>Ignoré (Ignored)</td><td><code>DEFPOINTS</code>, <code>CONSTRUCTION*</code></td><td>Non importé (cochez la ligne pour l'importer quand même)</td></tr>
        </tbody>
      </table>
    </div>
    <ul class="checks">
      <li><strong>Choisir les calques :</strong> décochez les calques inutiles puis cliquez sur <strong>Import selected layers</strong>.</li>
      <li><strong>Réparation :</strong> les contours auto-sécants sont réparés automatiquement ; les chemins ouverts dont les extrémités sont à moins de 0,05 mm sont refermés si l'option de fermeture automatique est cochée ; le rapport compte les deux corrections.</li>
      <li><strong>Unités :</strong> le rapport indique la conversion appliquée lorsque l'en-tête n'a pas d'unité ou une unité autre que le millimètre.</li>
      <li><strong>Entités ignorées :</strong> TEXT, MTEXT, HATCH et solides 3D sont signalés par « N ignorés » pour que rien ne disparaisse en silence.</li>
    </ul>

    <h2 id="troubleshooting">6. Problèmes d'import courants</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Symptôme</th><th>Cause probable</th><th>Solution</th></tr></thead>
        <tbody>
          <tr><td>Pièce 25,4 fois trop grande/petite</td><td>DXF en pouces ou unité mal définie</td><td>Définissez la bonne unité dans la CAO et réexportez ; ou multipliez/divisez la géométrie par 25,4.</td></tr>
          <tr><td>Canevas vide / « aucune géométrie »</td><td>Objets dans l'espace papier, dans des blocs, ou pas des tracés 2D</td><td>Placez la géométrie dans l'espace objet, explosez blocs (INSERT) et objets 3D en courbes 2D, puis réexportez.</td></tr>
          <tr><td>Le compte apparaît dans <code>open</code> au lieu des trous</td><td>Lacunes entre extrémités de polylignes ou d'arcs</td><td>Fermez la boucle dans la CAO (accrochage des extrémités, ou JOIN / CLOSE), puis réexportez.</td></tr>
          <tr><td>Avertissement « loop skipped: too small for ⌀… mm tool »</td><td>Trou plus petit que l'outil</td><td>Dans l'onglet CAM, choisissez un outil de plus petit diamètre, ou ignorez / supprimez ce trou.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">7. Étape suivante</h2>
    <ul class="checks">
      <li>Régler outil, profondeur, avance et languettes : voir <a href="toolpath.html">Trajectoires et préréglages</a>.</li>
      <li>Placer plusieurs copies sur une tôle : voir <a href="nest.html">Imbrication sur tôle</a>.</li>
      <li>Enregistrer le programme : voir <a href="export.html">Exporter le G-code</a>.</li>
    </ul>
    """,
}

CHAPTERS["toolpath"] = {
    "title": "Trajectoires et préréglages",
    "summary": "Le rôle de chaque champ du panneau CAM, les quatre préréglages intégrés, comment enregistrer vos propres préréglages et comment la trajectoire est calculée (décalage, passes, languettes, ordre).",
    "lead": "L'onglet CAM de l'inspecteur est le cœur de FarisCAM : il transforme les contours en stratégie d'usinage. Ce chapitre explique chaque paramètre, les préréglages intégrés, la création de vos propres préréglages et ce que fait exactement l'aperçu vert.",
    "body": """
    <h2 id="params">1. Le panneau CAM</h2>
    <p>Dans l'inspecteur à droite, choisissez l'onglet <strong>CAM</strong>. De haut en bas : ligne de préréglage, formulaire de paramètres, case d'aperçu et bouton <strong>Export G-code…</strong>. Toute modification numérique recalcule la trajectoire immédiatement et le canevas reflète toujours les paramètres courants.</p>
    <figure class="shot">
      <img src="{{P}}images/cam-preset.png" alt="Onglet CAM de FarisCAM avec le préréglage Carbon fibre 2 mm sélectionné">
      <figcaption><b>Fig. 4-1</b>　Onglet CAM après sélection d'un autre préréglage : le préréglage remplit tous les champs et l'aperçu se met à jour aussitôt</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Champ (interface anglaise)</th><th>Plage / défaut</th><th>Signification</th></tr></thead>
        <tbody>
          <tr><td>Tool ⌀ (mm)</td><td>0.5 – 12.0, défaut 3.00</td><td>Diamètre de la fraise montée. La trajectoire du centre de l'outil est décalée d'une demi-valeur : vers l'extérieur pour contour extérieur et îlots, vers l'intérieur pour les trous.</td></tr>
          <tr><td>Cut depth (mm)</td><td>0.5 – 50.0, défaut 3.00</td><td>Profondeur totale de coupe depuis Z0 (face supérieure de la tôle). Réglez-la sur l'épaisseur de la tôle pour découper entièrement. Le simulateur s'en sert pour repérer les coupes sous le dessous de la tôle.</td></tr>
          <tr><td>Step-down (mm)</td><td>0.1 – 20.0, défaut 1.00</td><td>Descente maximale par passe. À 3 mm de profondeur et 1 mm par passe, l'outil fait trois passes : −1, −2, −3 mm.</td></tr>
          <tr><td>Feed (mm/min)</td><td>50 – 5000, défaut 800</td><td>Avance de coupe horizontale le long du contour (G1 avec F).</td></tr>
          <tr><td>Plunge (mm/min)</td><td>20 – 2000, défaut 300</td><td>Vitesse de plongée verticale dans la matière.</td></tr>
          <tr><td>Spindle (rpm)</td><td>1000 – 30000, défaut 12000</td><td>Vitesse de broche, écrite en <code>M3 S…</code>. Restez dans les limites de votre machine et de la fraise.</td></tr>
          <tr><td>Safe Z (mm)</td><td>1.0 – 50.0, défaut 5.0</td><td>Hauteur de relevé pour les déplacements rapides (G0) entre éléments. Doit dépasser la matière et tous les serrages.</td></tr>
          <tr><td>Tabs</td><td>0 – 12, défaut 4</td><td>Nombre de languettes (Tabs) réparties régulièrement sur le contour extérieur, laissant un petit pont de matière pour que la pièce ne se détache pas en fin de coupe. 0 = aucune languette.</td></tr>
          <tr><td>Tab width (mm)</td><td>1.0 – 30.0, défaut 6.0</td><td>Largeur de chaque languette le long du contour.</td></tr>
          <tr><td>Tab thickness (mm)</td><td>0.0 – 5.0, défaut 0.80</td><td>Épaisseur de matière conservée sous chaque languette sur la dernière passe ; doit être inférieure à Cut depth ; 0 supprime les languettes. Retirez-les ensuite à la main ou à l'ébavureur.</td></tr>
          <tr><td>Show toolpath preview</td><td>activé par défaut</td><td>Affiche/masque la superposition vert menthe de la trajectoire sur le canevas, sans modifier les paramètres.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="extra">2. Champs de procédé supplémentaires</h2>
    <p>Sous les champs classiques, le panneau CAM comporte un second groupe pour les stratégies 2.5D et les contrôles d'outil :</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Champ (interface anglaise)</th><th>Plage / défaut</th><th>Signification</th></tr></thead>
        <tbody>
          <tr><td>Material</td><td>Carbon fibre (défaut), Aluminium, Acrylic, Wood, PCB, Generic</td><td>Utilisé par l'indication de charge par dent : chaque matière a une plage recommandée par dent.</td></tr>
          <tr><td>Flutes</td><td>1 – 6, défaut 2</td><td>Nombre d'arêtes coupantes. Charge par dent = avance ÷ (broche × dents).</td></tr>
          <tr><td>Stick-out (mm)</td><td>3.0 – 100.0, défaut 15.0</td><td>Longueur de l'outil sortant du porte-pince (de la pointe à la ligne de référence). Une profondeur supérieure à saillie − 2 mm donne une erreur / alerte ; en 3D le profil du porte-outil commence à cette hauteur.</td></tr>
          <tr><td>Flute length (mm)</td><td>1.0 – 100.0, défaut 12.0</td><td>Longueur de coupe. Supérieure à la saillie, c'est une erreur (le porte-outil serrerait les arêtes) ; la tige commence au-dessus.</td></tr>
          <tr><td>Shank ⌀ (0 = cutter)</td><td>0.0 – 50.0, défaut 0.00</td><td>Diamètre de tige ; 0 = identique à la fraise. S'il dépasse la fraise, les contrôles 3D testent le frottement de la tige au-dessus des arêtes.</td></tr>
          <tr><td>Holder</td><td>ER11 (défaut) / ER16 / ER20 / ER25 / None</td><td>Profil du porte-outil (écrou + corps) utilisé par le contrôle de collision 3D ; None ne vérifie que l'outil.</td></tr>
          <tr><td>Entry</td><td>Ramp (défaut) / Plunge</td><td>Mode d'entrée à chaque passe : Ramp descend le long du contour selon Ramp angle ; Plunge descend verticalement à l'avance Plunge.</td></tr>
          <tr><td>Ramp angle (°)</td><td>0.5 – 30.0, défaut 5.0</td><td>Pente de la rampe ; des angles plus faibles ménagent la fraise.</td></tr>
          <tr><td>Lead-in (mm)</td><td>0.0 – 10.0, défaut 1.0</td><td>Ligne d'approche et de sortie tangentielle avant et après chaque contour fermé (limitée à 45 % du segment voisin pour ne pas toucher la paroi).</td></tr>
          <tr><td>Arc tolerance (mm)</td><td>0.0 – 0.5, défaut 0.02</td><td>Les segments droits consécutifs de même Z et même avance sont approchés par des arcs G2/G3 dans cette tolérance de corde ; 0 désactive les arcs.</td></tr>
          <tr><td>Pocket depth (mm)</td><td>0.1 – 50.0, défaut 2.0</td><td>Profondeur finale des poches des calques <code>POCKET*</code>.</td></tr>
          <tr><td>Pocket stepover (%)</td><td>5 – 95, défaut 45</td><td>Distance entre passes de poche, en pourcentage du diamètre d'outil.</td></tr>
          <tr><td>Peck depth (mm)</td><td>0.1 – 20.0, défaut 1.0</td><td>Profondeur de chaque pic lors du perçage des trous <code>DRILL*</code> ; l'outil ressort complètement entre les pics.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="presets">3. Les préréglages intégrés</h2>
    <p>La liste en haut de l'onglet CAM propose quatre points de départ éprouvés ; la sélection remplit immédiatement tous les paramètres :</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Nom du préréglage</th><th>Outil ⌀</th><th>Profondeur</th><th>Passe</th><th>Avance</th><th>Plongée</th><th>Broche</th><th>Languettes (nombre × largeur × épaisseur)</th></tr></thead>
        <tbody>
          <tr><td>Carbon fibre 3 mm · ⌀3</td><td>3 mm</td><td>3 mm</td><td>1.0 mm</td><td>800</td><td>300</td><td>12000</td><td>4 × 6.0 × 0.8 mm</td></tr>
          <tr><td>Carbon fibre 2 mm · ⌀2</td><td>2 mm</td><td>2 mm</td><td>0.7 mm</td><td>500</td><td>200</td><td>14000</td><td>4 × 5.0 × 0.6 mm</td></tr>
          <tr><td>Aluminium 3 mm · ⌀3</td><td>3 mm</td><td>3 mm</td><td>0.5 mm</td><td>400</td><td>120</td><td>14000</td><td>4 × 6.0 × 0.8 mm</td></tr>
          <tr><td>Acrylic 5 mm · ⌀3</td><td>3 mm</td><td>5 mm</td><td>1.5 mm</td><td>600</td><td>200</td><td>12000</td><td>4 × 8.0 × 1.0 mm</td></tr>
        </tbody>
      </table>
    </div>
    <div class="warn">
      <span class="tag">Attention</span>Ces valeurs ne sont que des points de départ pour les fraiseuses de bureau et petites fraises courantes. Chaque machine, broche et tôle diffère : commencez avec une avance prudente, faites un passage à vide, observez la coupe réelle puis augmentez progressivement.
    </div>

    <h2 id="custom">4. Enregistrer vos préréglages</h2>
    <ol class="steps">
      <li>Ajustez les paramètres (ou partez d'un préréglage intégré) jusqu'à ce que la trajectoire convienne à votre matière et à votre outil.</li>
      <li>Cliquez sur <strong>Save…</strong> à côté de la liste, saisissez un nom dans la boîte « Save preset » et validez.</li>
      <li>Le nouveau préréglage apparaît dans la liste et est enregistré dans <code>~/Library/Application Support/FarisCAM/presets.json</code> ; il reste disponible au prochain lancement.</li>
      <li>Supprimer un préréglage personnalisé : sélectionnez-le et cliquez sur le petit bouton <strong>✕</strong>. Les préréglages intégrés ne peuvent pas être supprimés ; un nouveau nom ne doit pas reprendre celui d'un préréglage intégré (un message demande alors un autre nom).</li>
    </ol>

    <h2 id="calculation">5. Comment la trajectoire est calculée</h2>
    <ul class="checks">
      <li><strong>Compensation de rayon :</strong> chaque boucle fermée est décalée géométriquement du rayon d'outil — vers l'extérieur pour contour extérieur et îlots, vers l'intérieur pour les trous — afin que la pièce usinée corresponde au dessin.</li>
      <li><strong>Fraisage en avalant :</strong> contour extérieur et îlots dans le sens antihoraire, trous dans le sens horaire ; avec une fraise hélicoïdale standard coupant à droite, c'est du fraisage en avalant (climb).</li>
      <li><strong>Passes en profondeur :</strong> descente progressive de −step-down jusqu'à <code>−cut_depth</code> (la dernière passe atteint exactement la profondeur cible). L'outil remonte à Safe Z après chaque contour.</li>
      <li><strong>Languettes :</strong> sur la dernière passe du contour extérieur, l'outil remonte à <code>−(cut_depth − tab_thickness)</code> aux Tabs emplacements sur une largeur Tab width, puis retrouve la profondeur pleine après la languette.</li>
      <li><strong>Ordre :</strong> priorité trous → îlots → lignes ouvertes → contour extérieur ; dans chaque groupe, l'élément le plus proche de la position courante est choisi gloutonnement et la coupe démarre au point le plus proche de la boucle pour réduire les déplacements à vide.</li>
      <li><strong>Petits éléments :</strong> les trous plus petits que l'outil ne sont pas usinables : ils sont ignorés, avec un avertissement dans la barre d'état et dans les avertissements de trajectoire CAM.</li>
    </ul>

    <h2 id="strategies">6. Entrée, approche, arcs, poches et perçage</h2>
    <ul class="checks">
      <li><strong>Entrée en rampe :</strong> au lieu de plonger verticalement, l'outil descend progressivement en suivant le contour et atteint la profondeur de passe après une distance fixée par Ramp angle. Les contours courts atteignent la profondeur en un tour ; la rampe utilise l'avance de plongée, le contour l'avance de coupe.</li>
      <li><strong>Entrée / sortie :</strong> les contours fermés démarrent au milieu de leur plus long segment droit avec une courte entrée tangentielle et sortent par une ligne symétrique, pour que le point de plongée ne marque pas la paroi.</li>
      <li><strong>Poches :</strong> chaque boucle fermée d'un calque <code>POCKET*</code> est décalée vers l'intérieur du rayon d'outil puis évidée par anneaux concentriques espacés de Pocket stepover × diamètre d'outil, de l'intérieur vers l'extérieur, passe par passe jusqu'à Pocket depth ; les contours des autres calques à l'intérieur restent des îlots.</li>
      <li><strong>Perçage à pics :</strong> chaque cercle d'un calque <code>DRILL*</code> est percé en son centre par pics de Peck depth jusqu'à Cut depth. GRBL n'a pas de G81/G83 : les pics sont écrits en mouvements G0/G1 avec remontée complète entre eux.</li>
      <li><strong>Arcs :</strong> lorsque la trajectoire suit une courbe, FarisCAM convertit les segments droits en mouvements <code>G2</code>/<code>G3</code> avec décalages I/J, en séparant les arcs de plus de 180°. Mettez Arc tolerance à 0 pour une sortie G0/G1 pure.</li>
      <li><strong>Ordre :</strong> pour un même outil, perçage d'abord, puis poches, puis découpe ; entre outils, le programme est regroupé par numéro d'outil (T1, T2, …).</li>
    </ul>

    <h2 id="tools">7. Outils, fixations et conseils de procédé</h2>
    <p><strong>Affectation des outils.</strong> L'outil modifié en haut du panneau CAM est toujours T1 (outil principal). Sous les champs numériques, trois listes — <strong>Cut tool</strong>, <strong>Pocket tool</strong>, <strong>Drill tool</strong> — choisissent l'outil de chaque opération ; « T1 primary » utilise les champs principaux. Cliquez sur <strong>Tools…</strong> pour ouvrir la table des outils et ajouter T2, T3, … avec nom, diamètre, dents et type (Flat, Ball, Drill). T1 n'y figure pas ; modifiez son diamètre et ses dents dans les champs principaux. Une autre affectation régénère la trajectoire en sections distinctes et exporte le programme  Chaque outil — T1 dans les champs principaux et chaque ligne T2+ — a sa propre saillie, longueur de coupe, ⌀ de tige et porte-outil.regroupé par outil.</p>
    <p><strong>Fixations / brides.</strong> Cliquez sur <strong>Fixtures…</strong> pour ajouter des zones rectangulaires interdites (X0, Y0, X1, Y1, Height). Tout mouvement de coupe qui descend sous la hauteur d'une fixation en pénétrant dans le rectangle élargi du rayon d'outil — ou un déplacement rapide sous cette hauteur qui le traverse — est signalé comme collision avec son numéro de ligne. Laissez la liste vide si rien ne dépasse de la plaque.</p>
    <p><strong>Conseils de procédé.</strong> Une barre de conseils sous les champs se met à jour à la saisie :</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Icône</th><th>Signification</th><th>Que faire</th></tr></thead>
        <tbody>
          <tr><td>✖ erreur</td><td>La saillie n'est pas supérieure à la profondeur de coupe — le porte-pince toucherait la matière</td><td>Augmenter Stick-out ou réduire Cut depth / step-down.</td></tr>
          <tr><td>✖ erreur</td><td>La longueur de coupe dépasse la saillie — le porte-outil serrerait les arêtes</td><td>Réglez Flute length au plus égal à la saillie, ou augmentez Stick-out.</td></tr>
          <tr><td>⚠ alerte</td><td>La profondeur de coupe est à moins de 2 mm de la saillie</td><td>Laisser plus de saillie pour l'évacuation des copeaux.</td></tr>
          <tr><td>ℹ conseil</td><td>Charge par dent = avance ÷ (broche × dents) hors plage pour la matière choisie</td><td>Le message nomme la matière, la charge actuelle et l'avance suggérée à la borne basse ou haute — reportez cette valeur dans Feed.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">8. Étape suivante</h2>
    <ul class="checks">
      <li>Placer plusieurs copies sur une tôle : voir <a href="nest.html">Imbrication sur tôle</a>.</li>
      <li>Transformer la trajectoire en fichier <code>.nc</code> : voir <a href="export.html">Exporter le G-code</a>.</li>
      <li>Relire et vérifier le programme : voir <a href="simulate.html">Simulation et vérification</a>.</li>
    </ul>
    """,
}

CHAPTERS["nest"] = {
    "title": "Imbrication sur tôle",
    "summary": "Utiliser la boîte Nest pour placer plusieurs copies sur une tôle avec marge, espacement et rotation à 90°, et lire le taux d'utilisation.",
    "lead": "L'imbrication (Nesting) place plusieurs copies d'une même pièce sur une tôle pour qu'un seul travail en produise plusieurs. Ce chapitre décrit la boîte Nest, la façon dont FarisCAM dispose les copies et ce que la barre d'état indique ensuite.",
    "body": """
    <h2 id="dialog">1. Ouvrir la boîte d'imbrication</h2>
    <p>Chargez la pièce à dupliquer, puis cliquez sur <strong>Nest…</strong> dans la barre d'outils (entre « Fit view » et « Export G-code… »). La boîte demande les dimensions de la tôle et les réglages des copies :</p>
    <figure class="shot">
      <img src="{{P}}images/nest-dialog.png" alt="Boîte de dialogue d'imbrication de FarisCAM">
      <figcaption><b>Fig. 5-1</b>　Boîte Nest : dimensions de la tôle, marge, espacement entre pièces, nombre de copies et rotation à 90°</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Champ (interface anglaise)</th><th>Plage / défaut</th><th>Signification</th></tr></thead>
        <tbody>
          <tr><td>Sheet width</td><td>10 – 3000 mm, défaut 300.0 mm</td><td>Largeur de la tôle en X.</td></tr>
          <tr><td>Sheet height</td><td>10 – 3000 mm, défaut 200.0 mm</td><td>Hauteur de la tôle en Y.</td></tr>
          <tr><td>Margin</td><td>0 – 100 mm, défaut 5.0 mm</td><td>Marge de sécurité sur les quatre bords. Attention : la trajectoire déborde du contour extérieur d'un rayon d'outil ; la marge doit donc dépasser le rayon d'outil (avec un peu de réserve).</td></tr>
          <tr><td>Gap between parts</td><td>0 – 100 mm, défaut 5.0 mm</td><td>Espacement entre pièces voisines. Au moins égal au diamètre d'outil pour que la fraise passe entre elles (en tenant compte des languettes qui dépassent).</td></tr>
          <tr><td>Copies</td><td>1 – 100, défaut 1</td><td>Nombre de copies de la pièce courante à placer.</td></tr>
          <tr><td>Allow 90° rotation</td><td>coché par défaut</td><td>Autorise l'imbrication à tourner les copies de 90° pour en placer davantage.</td></tr>
        </tbody>
      </table>
    </div>
    <p><strong>OK</strong> calcule la disposition ; <strong>Cancel</strong> laisse la pièce d'origine inchangée.</p>

    <h2 id="result">2. Le résultat</h2>
    <p>FarisCAM utilise un placement en étagères (shelf) « first-fit » : les pièces sont placées ligne par ligne de gauche à droite dans la première étagère où elles tiennent, avec rotation à 90° si nécessaire. Le résultat remplace la pièce sur le canevas :</p>
    <figure class="shot">
      <img src="{{P}}images/nesting.png" alt="FarisCAM avec 3 pièces imbriquées sur une tôle de 300 × 200 mm">
      <figcaption><b>Fig. 5-2</b>　3 copies sur une tôle 300 × 200 mm : chacune a sa trajectoire et ses languettes ; la barre d'état affiche le taux d'utilisation</figcaption>
    </figure>
    <ul class="checks">
      <li><strong>Canevas :</strong> chaque copie a ses contours, sa trajectoire et ses languettes. <kbd>F</kbd> ajuste toute la tôle.</li>
      <li><strong>Barre d'état :</strong> commence par un résumé du type <code>Nested: 3 parts on 300 × 200 mm · utilization 27.4%</code>, suivi des dimensions globales et du nombre de contours par type. Utilisation = surface totale des pièces / surface de la tôle.</li>
      <li><strong>Copies non placées :</strong> si certaines copies ne tiennent pas, un message indique combien ; agrandissez la tôle, réduisez Margin / Gap, activez la rotation ou diminuez Copies.</li>
      <li><strong>Aucune pièce ne tient :</strong> un message s'affiche et la pièce d'origine reste inchangée.</li>
      <li><strong>Export :</strong> la disposition imbriquée est fusionnée en une seule trajectoire et un seul travail G-code. « Export G-code… » propose <code>nested.nc</code> ; « Simulate G-code… » et « Run G-code on machine… » l'utilisent normalement.</li>
    </ul>

    <h2 id="tips">3. Conseils pour une bonne imbrication</h2>
    <ul class="checks">
      <li><strong>Pensez à la fraise :</strong> la trajectoire décalée se trouve <em>à l'extérieur</em> de chaque contour extérieur d'un demi-diamètre d'outil, et les languettes dépassent encore un peu ; si Margin et Gap ne le prévoient pas, la trajectoire peut sortir de la tôle ou toucher une pièce voisine.</li>
      <li><strong>Privilégiez la rotation :</strong> laisser « Allow 90° rotation » coché économise presque toujours de la matière pour les pièces longues et fines.</li>
      <li><strong>Un seul type de pièce à la fois :</strong> l'imbrication duplique la pièce chargée. Pour mélanger des pièces, imbriquez/exportez-les séparément ou utilisez un DXF contenant toutes les pièces.</li>
      <li><strong>Surveillez l'utilisation :</strong> un taux bas n'est pas grave pour les petites séries ; en série, essayez d'autres dimensions de tôle.</li>
    </ul>

    <h2 id="workflow">4. Usiner en série en quatre étapes</h2>
    <ol class="steps">
      <li>Ouvrez ou chargez la pièce et choisissez un préréglage dans <strong>Inspector → CAM</strong>.</li>
      <li>Cliquez sur <strong>Nest…</strong>, renseignez dimensions, marge, espacement et copies, puis <strong>OK</strong>.</li>
      <li>Cliquez sur <strong>Export G-code…</strong> et enregistrez <code>nested.nc</code>.</li>
      <li>Cliquez sur <strong>Simulate G-code…</strong>, ouvrez <code>nested.nc</code> et vérifiez avant de lancer la coupe.</li>
    </ol>

    <h2 id="next">5. Étape suivante</h2>
    <ul class="checks">
      <li>Ce que contient le fichier <code>.nc</code> : voir <a href="export.html">Exporter le G-code</a>.</li>
      <li>Vérifier le programme imbriqué : voir <a href="simulate.html">Simulation et vérification</a>.</li>
    </ul>
    """,
}

CHAPTERS["export"] = {
    "title": "Exporter le G-code",
    "summary": "Enregistrer la pièce ou l'imbrication dans un fichier .nc compatible GRBL, comprendre son contenu et les vérifications indispensables avant la coupe.",
    "lead": "L'export est le moment où le dessin devient programme machine. Ce chapitre explique comment enregistrer le fichier .nc, ce que contient le G-code produit et les contrôles à ne jamais sauter avant l'envoi à la fraiseuse.",
    "body": """
    <h2 id="export">1. Pas à pas</h2>
    <ol class="steps">
      <li>Vérifiez que la pièce, l'imbrication et les paramètres CAM sont ceux voulus — l'export régénère toujours la trajectoire avec les valeurs courantes.</li>
      <li>Cliquez sur <strong>Export G-code…</strong> à l'un des trois endroits : barre d'outils, bouton bordeaux en bas de l'onglet CAM, ou <strong>File → Export G-code…</strong> (<kbd>⌘S</kbd>).</li>
      <li>Choisissez le dossier et le nom dans la boîte d'enregistrement. Le nom par défaut vient du dessin : <code>quad_plate.dxf</code> propose <code>quad_plate.nc</code> ; la pièce de démo propose <code>demo_plate.nc</code> ; une imbrication propose <code>nested.nc</code>.</li>
      <li>Cliquez sur Enregistrer. La barre d'état affiche <code>Saved /chemin/nom.nc</code> ; annuler la boîte n'écrit rien.</li>
    </ol>

    <h2 id="format">2. Ce que contient le fichier</h2>
    <p>La sortie est du G-code texte au dialecte GRBL, ouvrable dans n'importe quel éditeur. L'en-tête contient des commentaires décrivant le procédé, puis vient le programme :</p>
    <pre><code>%
( FarisCAM )
( quad_plate_cf3.nc )
( tool dia 3 mm, depth 3 mm, stepdown 1 mm )
( feed 800 mm/min, plunge 300 mm/min, tabs 4 x 6 x 0.8 mm )
G21
G90
G17
G94
M3 S12000
G0 Z5.000
G0 X8.132 Y2.467 Z5.000
G1 Z-1.000 F300
G1 X8.335 Y1.658
...
G0 Z5.000
M5
M30
%</code></pre>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Code</th><th>Signification dans les fichiers FarisCAM</th></tr></thead>
        <tbody>
          <tr><td><code>%</code></td><td>Marqueurs de début / fin de programme (GRBL les accepte et les ignore).</td></tr>
          <tr><td><code>( … )</code></td><td>Commentaire : nom de l'application, du fichier, diamètre d'outil, profondeur, avance et paramètres des languettes, pour vérification rapide.</td></tr>
          <tr><td><code>G21</code> / <code>G90</code> / <code>G17</code> / <code>G94</code></td><td>Millimètres, coordonnées absolues, plan XY, avance par minute.</td></tr>
          <tr><td><code>M3 S12000</code></td><td>Broche en marche avant à la vitesse RPM réglée.</td></tr>
          <tr><td><code>G0 Z5.000</code> / <code>G0 X… Y… Z…</code></td><td>Déplacements rapides à Safe Z : entre contours et vers le début de l'élément suivant.</td></tr>
          <tr><td><code>G1 Z… F…</code></td><td>Plongée verticale dans la matière à la vitesse Plunge.</td></tr>
          <tr><td><code>G1 X… Y…</code></td><td>Coupe linéaire à la vitesse Feed (F omis s'il ne change pas).</td></tr>
          <tr><td><code>M5</code> / <code>M30</code></td><td>Arrêt de la broche, fin de programme.</td></tr>
        </tbody>
      </table>
    </div>
    <p>FarisCAM émet des mouvements linéaires <code>G0</code>/<code>G1</code> et des arcs <code>G2</code>/<code>G3</code> ajustés, omet volontairement les commandes modales pour garder le fichier compact, et arrondit les coordonnées au 0,001 mm. Avec plusieurs outils, chacun a sa propre section après une pause M0 (ou Tn M6). Le fichier <code>examples/quad_plate_cf3.nc</code> du dépôt a été produit ainsi depuis <code>examples/quad_plate.dxf</code> avec le préréglage « Carbon fibre 3 mm · ⌀3 ».</p>

    <h2 id="safety">3. Avant la coupe</h2>
    <div class="warn">
      <span class="tag">Attention</span>Avant d'envoyer le fichier à la machine, affichez toujours l'aperçu de la trajectoire et passez <strong>Simulate G-code…</strong> sur le fichier exporté. Vérifiez que diamètre d'outil, profondeur et languettes correspondent à la tôle et à la fraise réelles. Ne sautez jamais ces contrôles sous prétexte que l'export n'a pas échoué — un export réussi signifie seulement que le G-code a pu être écrit, pas que la fraise supportera la coupe.
    </div>
    <ul class="checks">
      <li><strong>Outil et profondeur :</strong> les valeurs des commentaires d'en-tête doivent correspondre à la fraise montée et à l'épaisseur de la tôle.</li>
      <li><strong>Origine :</strong> les coordonnées G-code sont relatives à l'origine pièce de la machine (X0 Y0 Z0 = face supérieure de la tôle). Réglez l'origine dans l'onglet Machine avant de lancer.</li>
      <li><strong>Languettes :</strong> pour une découpe complète, laissez quelques languettes pour que la pièce ne s'échappe pas à la dernière passe.</li>
      <li><strong>Simulation :</strong> confirmez « ✓ No issues » et relisez pour repérer d'éventuels déplacements rapides ou coupes dans le vide.</li>
    </ul>

    <h2 id="posts">4. Post-processeurs et contrôles d'export</h2>
    <p>En bas du panneau CAM, <strong>Post-processor</strong> choisit le dialecte G-code :</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Post-processeur</th><th>En-tête / pied</th><th>Changement d'outil</th></tr></thead>
        <tbody>
          <tr><td>GRBL 1.1 / FluidNC (défaut)</td><td><code>%</code>, G21 G90 G17 G94, M5 M30, <code>%</code></td><td>M5, commentaire, pause <code>M0</code> pour un changement manuel — ou cochez <strong>Emit Tn M6 tool change</strong> pour émettre <code>Tn M6</code></td></tr>
          <tr><td>LinuxCNC</td><td><code>%</code>, G21 G90 G17 G94 G40 G49 G80 G54, M2, <code>%</code></td><td><code>Tn M6</code> avant chaque section d'outil</td></tr>
          <tr><td>Fanuc</td><td><code>%</code>, <code>O1234 (FARISCAM)</code>, G21 G17 G40 G49 G80 G90 G94, G91 G28 Z0. / G90, M30, <code>%</code></td><td><code>Tn M6</code> + <code>G43 Hn</code> avant chaque section d'outil</td></tr>
        </tbody>
      </table>
    </div>
    <p>Le choix <strong>Fanuc</strong> affiche un champ <strong>Program number (O)</strong> (1 – 9999, défaut 1000). Avec plusieurs outils, le programme est découpé en une section par outil par numéro croissant ; les programmes mono-outil n'ont aucune ligne de changement.</p>
    <p>Chaque export passe par un lint : la barre d'état affiche <code>Saved …</code> si tout est propre, sinon <code>Exported file.nc with N check issue(s): …</code> avec le premier problème. Le lint couvre les codes non pris en charge par GRBL (G41/G42, G43/G44, G81/G83, M6, mots T isolés, G18/G19, G inconnus) et les invariants de chaque dialecte (% début/fin, numéro O, G40 G49 G80, G28, Tn M6, M2/M30).</p>

    <h2 id="projects">5. Fichiers de projet</h2>
    <p>Utilisez <strong>File → Save project…</strong> (<kbd>⌘⇧S</kbd>) pour tout enregistrer dans un seul fichier JSON <code>.fariscam</code>, et <strong>File → Open project…</strong> (<kbd>⌘⇧O</kbd>) pour le rouvrir plus tard. <strong>File → Recent projects</strong> liste les huit derniers projets enregistrés ou ouverts.</p>
    <ul class="checks">
      <li><strong>Contenu enregistré :</strong> la source du dessin (chemin du fichier DXF ou pièce d'exemple intégrée), tous les paramètres CAM, la table et l'affectation des outils, les fixations et les options de post-processeur.</li>
      <li><strong>Projets DXF :</strong> le chemin du DXF est stocké en absolu ; si le fichier a été déplacé ou supprimé, FarisCAM vous prévient à l'ouverture au lieu de charger le mauvais dessin.</li>
      <li><strong>État du simulateur :</strong> un programme G-code chargé ne fait pas partie du projet ; après ouverture, vous retrouvez l'aperçu de trajectoire en direct.</li>
    </ul>

    <h2 id="regen">6. Que faire si vous modifiez ensuite</h2>
    <p>Si un programme est chargé dans le simulateur, l'aperçu de trajectoire en direct est désactivé. Changer de pièce, choisir un préréglage ou modifier un paramètre CAM efface le programme du simulateur et revient à l'aperçu vert en direct. Exportez simplement à nouveau après toute modification, ou enregistrez toute la configuration comme fichier de projet (voir « Fichiers de projet » ci-dessus) pour la rouvrir plus tard.</p>

    <h2 id="next">7. Étape suivante</h2>
    <ul class="checks">
      <li>Vérifier en détail le programme exporté : voir <a href="simulate.html">Simulation et vérification</a>.</li>
      <li>L'envoyer au contrôleur : voir <a href="machine.html">Contrôle GRBL / FluidNC</a>.</li>
      <li>Les fichiers d'exemple se trouvent dans le dossier <code>examples/</code> du dépôt.</li>
    </ul>
    """,
}

CHAPTERS["simulate"] = {
    "title": "Simulation et vérification",
    "summary": "Charger un fichier .nc, le relire dans le panneau Simulation et comprendre les contrôles automatiques : limites logicielles, collision en rapide, profondeur et coupe dans le vide.",
    "lead": "Le simulateur est votre filet de sécurité : il relit n'importe quel fichier G-code avant la machine. Ce chapitre explique comment charger un programme, utiliser la barre de lecture et interpréter chaque contrôle automatique.",
    "body": """
    <h2 id="open">1. Charger un programme</h2>
    <p>Cliquez sur <strong>Simulate G-code…</strong> dans la barre d'outils ou <strong>File → Simulate G-code…</strong>, puis choisissez un fichier <code>.nc</code> ou <code>.gcode</code> — pour un premier essai, prenez <code>examples/quad_plate_cf3.nc</code> du dépôt ou le fichier que vous venez d'exporter. Après chargement :</p>
    <ul class="checks">
      <li>La barre d'état affiche <code>Loaded quad_plate_cf3.nc: 1645 moves, 0 issue(s)</code>.</li>
      <li>Le canevas bascule sur la trajectoire du programme, le marqueur d'outil se place au départ ; la case d'aperçu en direct se décoche automatiquement.</li>
      <li>Le panneau <strong>Simulation</strong> en bas devient actif : boutons, curseur et choix de vitesse auparavant grisés sont disponibles.</li>
      <li>Le résultat des contrôles s'affiche sous la barre de lecture.</li>
    </ul>

    <h2 id="controls">2. Les commandes de lecture</h2>
    <figure class="shot">
      <img src="{{P}}images/simulation.png" alt="Panneau Simulation de FarisCAM relisant quad_plate_cf3.nc à 42 %">
      <figcaption><b>Fig. 7-1</b>　Simulation à 42 % : les trajets déjà parcourus s'éclairent, les suivants s'assombrissent, le marqueur ivoire suit l'outil et la ligne de contrôle annonce l'absence de problème</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Commande</th><th>Rôle</th></tr></thead>
        <tbody>
          <tr><td>⏮ Restart</td><td>Retour au début du programme ; marqueur et temps remis à zéro.</td></tr>
          <tr><td>▶ Play / Pause</td><td>Démarre/arrête la lecture ; le symbole alterne ▶ et ⏸. En fin de programme, l'outil reste sur le dernier mouvement.</td></tr>
          <tr><td>⏭ Next move</td><td>Avance exactement d'un mouvement G-code (rapide ou coupe) — pour un examen minutieux.</td></tr>
          <tr><td>Curseur</td><td>Glisser ou cliquer pour sauter à n'importe quel instant ; le canevas montre la position synchronisée de l'outil.</td></tr>
          <tr><td>Temps</td><td>Temps écoulé / total estimé (<code>m:ss</code>), par ex. <code>2:10 / 5:11</code>.</td></tr>
          <tr><td>Lecture Z</td><td>Hauteur actuelle de l'outil, par ex. <code>Z: -1.00</code> — pratique pour suivre les passes.</td></tr>
          <tr><td>Vitesse</td><td>Vitesse de lecture : 1×, 5×, 10×, 25× (défaut), 100× ou 300×. La durée de lecture est estimée d'après l'avance et la vitesse de plongée du fichier.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Sur le canevas, les coupes déjà parcourues sont vert menthe, les trajets restants assombris, les rapides en gris pointillé ; la croix ivoire marque la position courante de l'outil.</p>

    <h2 id="checks">3. Les contrôles automatiques</h2>
    <p>À chaque chargement, FarisCAM compare le programme à la pièce affichée sur le canevas et à la profondeur CAM courante. Les résultats s'affichent avec icône et numéro de ligne G-code :</p>
    <figure class="shot">
      <img src="{{P}}images/simulation-issues.png" alt="Le simulateur de FarisCAM signale 3 problèmes">
      <figcaption><b>Fig. 7-2</b>　Un programme de test volontairement cassé : le panneau liste erreurs (✖) et indications (ℹ) avec leurs numéros de ligne</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Icône / niveau</th><th>Message (interface anglaise)</th><th>Signification et traitement</th></tr></thead>
        <tbody>
          <tr><td>✖ error</td><td>exceeds soft limits</td><td>Un mouvement dépasse les limites logicielles sûres du simulateur (X ou Y au-delà de ±300 mm, Z hors de −50 … 100 mm). Vérifiez l'origine du programme et les dimensions de la tôle ; corrigez le programme si besoin.</td></tr>
          <tr><td>✖ error</td><td>rapid move below material top crosses the workpiece</td><td>Un déplacement rapide G0 à Z négatif traverse la pièce chargée — la fraise s'enfoncerait dans la matière. Corrigez la trajectoire / augmentez Safe Z / vérifiez le programme.</td></tr>
          <tr><td>✖ error</td><td>rapid XY move below Z0</td><td>Sans pièce chargée, un G0 à Z négatif déclenche ce message ; avec une pièce chargée, c'est le précédent qui s'affiche.</td></tr>
          <tr><td>⚠ warning</td><td>cuts below plate bottom (Z &lt; −3)</td><td>La profondeur de coupe du programme dépasse le <strong>Cut depth</strong> courant (ici 3 mm). Le programme vient souvent d'un autre préréglage : choisissez le bon préréglage avant de charger le fichier.</td></tr>
          <tr><td>ℹ hint</td><td>N cutting move(s) above the plate top (Z ≥ 0) cut air</td><td>Un ou plusieurs mouvements G1 se font à Z0 ou au-dessus, sans couper la matière. Sans danger mais du temps perdu — vérifiez la trajectoire ou le programme.</td></tr>
          <tr><td>⚠ warning</td><td>avertissements du parseur (M-code non pris en charge ignoré, G-code non pris en charge ignoré, choix de plan, G93, arc invalide, pas d'avance, pas de vitesse de broche)</td><td>Lignes que le simulateur ne peut interpréter comme prévu ; contrôlez-les d'après leur numéro de ligne.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Le panneau affiche au plus 4 lignes à la fois, puis ajoute <code>… and N more</code>. Si le programme est parfait, il affiche par ex. <code>✓ No issues · 1645 moves · cut 1358 mm / travel 155 mm</code> : <em>cut</em> est la longueur totale de coupe, <em>travel</em> la longueur totale à vide, utiles pour estimer durée et usure d'outil.</p>

    <h2 id="extra">4. Fixations, conseils de procédé et lint GRBL</h2>
    <ul class="checks">
      <li><strong>Collisions avec les fixations :</strong> lorsque des fixations sont définies dans le panneau CAM, tout mouvement de coupe qui descend sous la hauteur d'une fixation dans son rectangle (élargi du rayon d'outil) est signalé comme erreur « collides with fixture #N (height H mm) » à la première ligne concernée.</li>
      <li><strong>Problèmes de procédé :</strong> les problèmes de saillie et de charge par dent du panneau CAM sont listés avec les contrôles du programme ; ils n'ont pas de numéro de ligne car ils concernent les réglages, pas une ligne de G-code.</li>
      <li><strong>Lint GRBL :</strong> les instructions que GRBL 1.1 ne peut pas exécuter — compensation G41/G42, correction de longueur G43/G44, cycles fixes G73/G81/G82/G83/G98/G99, changement d'outil M6 / T, choix de plan G18/G19, temps inverse G93 et tout G inconnu — sont listées en avertissements avec leur numéro de ligne, tandis que G40, G43.1, G49, G54–G59, G61, G80, G91.1 et G94 sont acceptés sans bruit.</li>
    </ul>

    <h2 id="issues">5. Comprendre et traiter les résultats</h2>
    <ol class="steps">
      <li><strong>Gardez le même contexte.</strong> Les contrôles comparent le fichier à la pièce affichée et à la profondeur CAM courante. Avant de simuler, chargez la même DXF (ou Demo part) et le même préréglage que lors de l'export.</li>
      <li><strong>D'abord les erreurs ✖.</strong> Toute erreur signifie dépassement ou collision ; régénérez avec des paramètres plus prudents ou vérifiez la ligne signalée.</li>
      <li><strong>Ensuite les avertissements ⚠.</strong> « cuts below plate bottom » disparaît généralement avec le bon préréglage ; les avertissements du parseur indiquent un fichier modifié à la main ou d'origine externe.</li>
      <li><strong>Profitez des indications et des statistiques.</strong> L'indication de coupe dans le vide et les longueurs cut/travel aident à juger de l'efficacité et à repérer ce qui n'est pas coupé.</li>
      <li><strong>Relisez une fois en entier.</strong> À 25× ou 100×, observez l'ordre : trous d'abord, puis contour extérieur et languettes — comme la machine.</li>
    </ol>

    <h2 id="next">6. Étape suivante</h2>
    <ul class="checks">
      <li>Envoyer le fichier validé à la machine : voir <a href="machine.html">Contrôle GRBL / FluidNC</a>.</li>
      <li>Besoin de modifier la trajectoire ou l'export ? Voir <a href="toolpath.html">Trajectoires et préréglages</a> et <a href="export.html">Exporter le G-code</a>.</li>
      <li>Un message de contrôle incompréhensible ? Voir <a href="faq.html">FAQ et dépannage</a>.</li>
    </ul>
    """,
}

CHAPTERS["machine"] = {
    "title": "Contrôle GRBL / FluidNC",
    "summary": "Se connecter à un contrôleur GRBL / FluidNC par port série USB, envoyer un travail avec état et progression en direct, et utiliser pause, prise d'origine, remises à zéro, arrêt d'urgence et déverrouillage.",
    "lead": "Avec une fraiseuse GRBL ou FluidNC, l'onglet Machine permet de lancer un travail directement depuis FarisCAM, sans logiciel d'envoi supplémentaire. Ce chapitre présente la connexion, l'envoi, chaque bouton et les règles de sécurité à respecter sur une vraie machine.",
    "body": """
    <div class="warn">
      <span class="tag">Sécurité d'abord</span>Une fraiseuse CNC n'est pas un jouet : une origine erronée, un serrage desserré ou une longueur d'outil fausse peuvent casser la fraise, abîmer la pièce ou la machine. Simulez d'abord, faites un passage à vide, puis coupez la matière ; gardez l'arrêt d'urgence physique à portée de main et ne laissez jamais un travail sans surveillance. Le bouton E-STOP du logiciel envoie une réinitialisation logicielle et ne remplace pas l'arrêt d'urgence matériel.
    </div>

    <h2 id="connect">1. Connecter le contrôleur</h2>
    <ol class="steps">
      <li>Branchez la carte contrôleur (GRBL 1.1 ou FluidNC) au Mac avec un câble USB de données, puis allumez la machine.</li>
      <li>Ouvrez l'inspecteur à droite et cliquez sur l'onglet <strong>Machine</strong>.</li>
      <li>Choisissez le contrôleur dans la <strong>liste des ports</strong> (par ex. <code>/dev/cu.usbserial-…</code>). Si la liste est vide, elle affiche « (no serial ports found) » : vérifiez le câble puis cliquez sur <strong>⟳</strong> pour rafraîchir, fermez les autres logiciels série (Arduino IDE, Candle…), ou essayez un autre câble de données / un port USB direct.</li>
      <li>Choisissez le <strong>débit (baud)</strong> : 115200 est le défaut de GRBL et convient à la plupart des cartes ; FluidNC utilise généralement 115200 aussi. Autres choix : 250000, 230400, 57600.</li>
      <li>Cliquez sur <strong>Connect</strong>. Le bouton devient « Disconnect » et les lectures s'actualisent : <strong>State</strong> (Idle / Run / Hold / Alarm…), <strong>Position</strong> (X, Y, Z) et <strong>Feed / S</strong> (avance et broche en direct).</li>
    </ol>
    <p>Dès la connexion, FarisCAM envoie <code>$I</code> et <code>$$</code>. La version du firmware et la course réelle (<code>$130</code> X, <code>$131</code> Y, <code>$132</code> Z) s'affichent dans la ligne <strong>Controller</strong> ; pendant la connexion, le contrôle des limites logicielles du simulateur utilise ces valeurs réelles au lieu des 300 mm par défaut.</p>
    <figure class="shot">
      <img src="{{P}}images/machine-panel.png" alt="Onglet Machine de l'inspecteur FarisCAM">
      <figcaption><b>Fig. 8-1</b>　Onglet Machine : choix du port et rafraîchissement, débit et Connect, lectures en direct, progression du travail, puis boutons lancer / origine / remises à zéro / arrêt d'urgence</figcaption>
    </figure>
    <p>Avant la connexion, tous les boutons de commande sauf Connect sont grisés. Pendant l'envoi d'un travail, seuls Pause, Resume et E-STOP sont disponibles.</p>

    <h2 id="run">2. Envoyer un programme</h2>
    <ol class="steps">
      <li>Connectez d'abord le contrôleur (voir ci-dessus).</li>
      <li>Cliquez sur <strong>Run G-code on machine…</strong> (ou <strong>File → Run G-code on machine…</strong>) et choisissez le fichier <code>.nc</code> exporté et vérifié dans le simulateur.</li>
      <li>Le travail est envoyé ligne par ligne avec le contrôle de flux par comptage de caractères de GRBL, sans saturer le tampon du contrôleur. La barre avance, l'étiquette affiche par ex. <code>Sending… 240 / 1658 lines</code>.</li>
      <li>Une fois la dernière ligne acquittée, l'étiquette affiche <code>Done ✓ (N lines)</code> ; si le contrôleur signale une erreur, elle affiche <code>Error ✖ — press E-STOP, then Unlock $X</code>.</li>
    </ol>
    <p>Si un travail s'arrête sur une alarme : cliquez sur <strong>E-STOP</strong> (réinitialisation logicielle), éliminez la cause, puis cliquez sur <strong>Unlock $X</strong> pour lever l'alarme avant de relancer.</p>

    <h2 id="controls">3. Les boutons de commande</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Bouton (interface anglaise)</th><th>G-code / action</th><th>Disponible quand…</th></tr></thead>
        <tbody>
          <tr><td>Connect / Disconnect</td><td>Ouvre / ferme le port série, démarre / arrête l'interrogation d'état.</td><td>toujours (port choisi).</td></tr>
          <tr><td>Run G-code on machine…</td><td>Choisir un fichier <code>.nc</code> / <code>.gcode</code> et l'envoyer au contrôleur.</td><td>connecté et aucun travail en cours.</td></tr>
          <tr><td>Pause</td><td>Maintien d'avance (<code>!</code>) — arrête le mouvement en conservant la position.</td><td>connecté (pendant un travail).</td></tr>
          <tr><td>Resume</td><td>Départ cycle (<code>~</code>) — reprend après une pause.</td><td>connecté (pendant un travail).</td></tr>
          <tr><td>$H Home</td><td>Prise d'origine, recherche des fins de course.</td><td>connecté et aucun travail en cours.</td></tr>
          <tr><td>Zero XY</td><td><code>G10 L20 P1 X0 Y0</code> — définit la position X/Y courante comme origine pièce.</td><td>connecté et aucun travail en cours.</td></tr>
          <tr><td>Zero Z</td><td><code>G10 L20 P1 Z0</code> — définit la position Z courante comme origine pièce (face supérieure de la tôle).</td><td>connecté et aucun travail en cours.</td></tr>
          <tr><td>E-STOP</td><td>Réinitialisation logicielle (Ctrl-X) — arrête immédiatement le mouvement, GRBL passe en état réinitialisé.</td><td>connecté.</td></tr>
          <tr><td>Unlock $X</td><td>Lève le verrouillage d'alarme GRBL après avoir vérifié que la machine est sûre.</td><td>connecté et aucun travail en cours.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="flow">4. Liste de contrôle pour le premier usinage</h2>
    <ol class="steps">
      <li>Simuler le fichier <code>.nc</code> dans FarisCAM et vérifier l'absence d'erreurs ✖.</li>
      <li>Serrer fermement la tôle, monter la bonne fraise et vérifier son serrage.</li>
      <li>Allumer la machine, se connecter dans l'onglet Machine et exécuter <strong>$H Home</strong> (machines avec fins de course ; sinon déplacer manuellement en position sûre).</li>
      <li>Aller à l'origine pièce voulue et cliquer sur <strong>Zero XY</strong> ; faire toucher légèrement la face supérieure de la tôle avec la pointe et cliquer sur <strong>Zero Z</strong>.</li>
      <li>Faire un <strong>passage à vide</strong> (outil surélevé ou sans matière) : lancer avec <strong>Run G-code on machine…</strong>, main près du E-STOP, et vérifier que l'outil suit les contours et revient à Safe Z.</li>
      <li>Lancer la coupe réelle, surveiller les premières passes et l'aspiration ; au moindre son ou phénomène anormal, cliquer sur <strong>Pause</strong>.</li>
      <li>À la fin, broche à l'arrêt (M5), outil relevé ; retirer la pièce et éliminer les languettes.</li>
    </ol>

    <h2 id="safety">5. Sécurité et limites</h2>
    <ul class="checks">
      <li>E-STOP est une <strong>réinitialisation logicielle</strong> ; seul l'arrêt d'urgence physique coupant l'alimentation des moteurs arrête réellement la machine.</li>
      <li>Le contrôle des limites logicielles de FarisCAM s'effectue pendant la simulation sur le Mac et ne vérifie pas les limites du contrôleur — configurez aussi les courses dans GRBL / FluidNC.</li>
      <li>FarisCAM n'ouvre le port série qu'au clic sur Connect ; il le libère à la fermeture de la fenêtre ou au clic sur Disconnect.</li>
      <li>Utilisez la même version de FarisCAM et les mêmes réglages pour simuler et usiner ; après un changement de paramètres, réexportez et resimulez.</li>
    </ul>

    <h2 id="next">6. Étape suivante</h2>
    <ul class="checks">
      <li>Changer la langue ou le thème : voir <a href="appearance.html">Apparence, langue et raccourcis</a>.</li>
      <li>La connexion échoue ou le travail a échoué ? Voir <a href="faq.html">FAQ et dépannage</a>.</li>
    </ul>
    """,
}

CHAPTERS["appearance"] = {
    "title": "Apparence, langue et raccourcis",
    "summary": "Apparence claire / sombre selon macOS, six langues d'interface (l'arabe de droite à gauche), tous les raccourcis clavier et souris, et la fenêtre À propos.",
    "lead": "FarisCAM veut ressembler à une vraie application Mac. Ce chapitre présente l'apparence claire et sombre, les six langues d'interface et les raccourcis clavier et souris qui font gagner du temps.",
    "body": """
    <h2 id="theme">1. Apparence claire et sombre</h2>
    <p>FarisCAM suit automatiquement l'apparence de macOS : passez du clair au sombre dans Réglages Système → Apparence et l'application s'actualise aussitôt — clair sur fond crème avec accents bordeaux et détails dorés ; sombre sur fond anthracite avec la même palette raffinée. Le canevas reste sombre dans les deux thèmes pour que contours et trajectoires gardent un bon contraste.</p>
    <figure class="shot">
      <img src="{{P}}images/dark-theme.png" alt="FarisCAM en apparence sombre">
      <figcaption><b>Fig. 9-1</b>　Apparence sombre : la même pièce de démo et la même trajectoire dans la palette sombre</figcaption>
    </figure>

    <h2 id="language">2. Six langues d'interface</h2>
    <p>FarisCAM est disponible dans six langues : <strong>简体中文, English, العربية, Deutsch, Français, Español</strong>. L'arabe fait passer toute la mise en page de droite à gauche.</p>
    <ul class="checks">
      <li><strong>Par défaut :</strong> au lancement, FarisCAM suit la langue de macOS ; si elle ne fait pas partie des six langues prises en charge, il utilise l'<strong>anglais</strong>. Aucune boîte de choix n'apparaît au premier lancement.</li>
      <li><strong>Changer à tout moment :</strong> choisissez <strong>View → Language → Français</strong> (ou 简体中文 / English / العربية / Deutsch / Español). Toute l'interface — barre d'outils, menus, panneaux, boîtes de dialogue, messages d'état et contrôles de simulation — s'actualise immédiatement.</li>
      <li><strong>Choix mémorisé :</strong> la langue choisie manuellement est enregistrée dans les préférences (clé <code>ui/language</code> dans <code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code>) et prioritaire sur la langue système au lancement suivant.</li>
      <li><strong>Revenir à la langue système :</strong> pour que FarisCAM suive de nouveau macOS, supprimez la préférence <code>ui/language</code> dans le Terminal (par ex. <code>defaults delete com.fariscam.FarisCAM ui/language</code>) et relancez l'application.</li>
    </ul>
    <p>Toutes les captures de ce manuel montrent l'interface anglaise ; la mise en page et les contrôles sont identiques dans les autres langues, seuls les textes sont traduits.</p>

    <h2 id="shortcuts">3. Raccourcis clavier et souris</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Raccourci</th><th>Action</th><th>Emplacement</th></tr></thead>
        <tbody>
          <tr><td><kbd>⌘O</kbd></td><td>Open DXF… — charger un dessin</td><td>Menu File / barre d'outils</td></tr>
          <tr><td><kbd>⌘S</kbd></td><td>Export G-code… — enregistrer la trajectoire courante en <code>.nc</code></td><td>Menu File / barre d'outils / onglet CAM</td></tr>
          <tr><td><kbd>F</kbd></td><td>Fit view — ajuster la pièce ou le programme chargé dans le canevas</td><td>Menu View / barre d'outils</td></tr>
          <tr><td><kbd>⌘Q</kbd></td><td>Quitter FarisCAM</td><td>Menu File</td></tr>
          <tr><td>Molette</td><td>Zoom avant / arrière sur le canevas</td><td>Canevas</td></tr>
          <tr><td>Glisser au bouton gauche</td><td>Déplacer le canevas</td><td>Canevas</td></tr>
          <tr><td>Survol du curseur</td><td>Coordonnées du curseur en direct (mm) en bas à droite</td><td>Canevas → barre d'état</td></tr>
          <tr><td>Clic sur une capture</td><td>Agrandissement dans une lightbox (re-clic ou <kbd>Esc</kbd> pour fermer)</td><td>Ce manuel</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="about">4. À propos et vie privée</h2>
    <p><strong>Help → About FarisCAM</strong> affiche le nom et la version (<code>0.4.0</code>). FarisCAM fonctionne entièrement en local : le port série n'est ouvert qu'au clic sur Connect et rien n'est envoyé sur Internet. Les préférences d'interface se trouvent dans <code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code>, les préréglages personnalisés dans <code>~/Library/Application Support/FarisCAM/presets.json</code>. Les dessins DXF et G-code exportés restent uniquement aux emplacements que vous choisissez.</p>

    <h2 id="next">5. Étape suivante</h2>
    <ul class="checks">
      <li>Chercher une solution : voir <a href="faq.html">FAQ et dépannage</a>.</li>
      <li>Revenir à la vue d'ensemble : voir <a href="overview.html">Vue d'ensemble et démarrage rapide</a>.</li>
    </ul>
    """,
}

CHAPTERS["faq"] = {
    "title": "FAQ et dépannage",
    "summary": "Le flux complet en une page, la liste de contrôle avant la coupe et les solutions des problèmes les plus fréquents en DXF, trajectoire, simulation, machine et langue.",
    "lead": "Ce chapitre rassemble les questions les plus fréquentes des débutants : le flux complet en une page, la liste de contrôle sécurité avant la coupe, et un tableau « symptôme → cause → solution » pour l'import DXF, la trajectoire, la simulation, la connexion machine et la langue.",
    "body": """
    <h2 id="flow">1. Le flux complet en un coup d'œil</h2>
    <ol class="steps">
      <li><strong>Dessiner la pièce</strong> : dans un logiciel de CAO, tracez un contour extérieur 2D fermé et des trous fermés, exportez en DXF (unité définie, géométrie dans l'espace objet).</li>
      <li>Dans FarisCAM, <strong>Open DXF…</strong> (<kbd>⌘O</kbd>), puis vérifiez dimensions et nombre de contours dans la barre d'état (<code>outer / holes / islands / open</code>).</li>
      <li>Dans <strong>Inspector → CAM</strong>, <strong>choisissez un préréglage</strong> (par ex. « Carbon fibre 3 mm · ⌀3 ») et ajustez diamètre, profondeur, passe, avance, broche et languettes.</li>
      <li><strong>Optionnel — Nest… :</strong> remplissez la tôle avec vos dimensions, marge, espacement et nombre de copies.</li>
      <li><strong>Export G-code…</strong> (<kbd>⌘S</kbd>) enregistre le fichier <code>.nc</code>.</li>
      <li><strong>Simulate G-code…</strong> : ouvrez le fichier exporté, relisez-le et éliminez toutes les erreurs ✖.</li>
      <li><strong>Optionnel — onglet Machine :</strong> connectez en USB, réglez l'origine pièce (Zero XY / Zero Z), cliquez sur <strong>Run G-code on machine…</strong> pour choisir le fichier validé.</li>
    </ol>
    <div class="tip">
      <span class="tag">Astuce</span>Les étapes 1–6 ne demandent qu'un Mac ; seule l'étape 7 nécessite une fraiseuse GRBL / FluidNC.
    </div>

    <h2 id="checklist">2. Liste de contrôle avant la coupe</h2>
    <ul class="checks">
      <li>Diamètre d'outil dans FarisCAM = fraise réellement montée dans la broche.</li>
      <li>Pour une découpe complète, Cut depth = épaisseur de la tôle ; les languettes sont actives (4 languettes de 6–8 mm de large est un bon défaut) et plus fines que la tôle.</li>
      <li>Descente par passe, avance et plongée conviennent à la matière (les préréglages intégrés sont de bons points de départ).</li>
      <li>En cas d'imbrication : Margin et Gap suffisent pour le rayon d'outil et les languettes en saillie.</li>
      <li>La simulation affiche « ✓ No issues » sans coupe dans le vide inattendue.</li>
      <li>Machine : tôle bien serrée, origine pièce (Zero XY / Zero Z) sur la face supérieure, arrêt d'urgence physique à portée, premier passage à vide.</li>
    </ul>

    <h2 id="common">3. Questions fréquentes et solutions</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Symptôme</th><th>Cause probable</th><th>Solution</th></tr></thead>
        <tbody>
          <tr><td>Dimensions fausses après import</td><td>Unité DXF non définie ou erronée</td><td>Définissez l'unité dans la CAO et réexportez ; comparez <code>W × H</code> dans la barre d'état aux dimensions réelles.</td></tr>
          <tr><td>Message « No geometry » ou canevas vide</td><td>Le dessin ne contient que des entités ignorées, ou la géométrie est dans des blocs / l'espace papier / en 3D</td><td>Placez la géométrie dans l'espace objet, explosez les blocs, utilisez des entités 2D LINE / LWPOLYLINE / CIRCLE / ARC / ELLIPSE / SPLINE.</td></tr>
          <tr><td>Un contour apparaît dans <code>open</code> au lieu de extérieur / trou</td><td>Lacunes entre polylignes ou arcs</td><td>Fermez la boucle dans la CAO (JOIN, CLOSE, accrochage des extrémités), puis réexportez.</td></tr>
          <tr><td>« hole loop skipped: too small for ⌀X mm tool »</td><td>Trou plus petit que l'outil</td><td>Utilisez une fraise plus petite, ou ne coupez pas ce trou.</td></tr>
          <tr><td>Avertissement « cuts below plate bottom (Z &lt; −…) »</td><td>Le <strong>Cut depth</strong> CAM est inférieur à la profondeur du programme</td><td>Sélectionnez le préréglage utilisé lors de l'export avant de cliquer sur Simulate G-code… (ou réglez Cut depth sur l'épaisseur de la tôle).</td></tr>
          <tr><td>La simulation signale « exceeds soft limits »</td><td>X/Y hors de ±300 mm ou Z hors plage</td><td>Vérifiez la position du dessin dans la CAO / les dimensions de la tôle imbriquée ; placez le programme dans la zone contrôlée ou dans la zone attendue.</td></tr>
          <tr><td>L'onglet Machine affiche « (no serial ports found) »</td><td>Câble, pilote, ou port utilisé par un autre programme</td><td>Utilisez un câble USB de données et un port direct, fermez les autres logiciels d'envoi (Arduino IDE, Candle), rebranchez, cliquez sur ⟳ puis choisissez le nouveau port.</td></tr>
          <tr><td>Le travail s'arrête sur erreur</td><td>Alarme du contrôleur (fin de course, réinitialisation, ligne fautive)</td><td>Cliquez sur <strong>E-STOP</strong> (réinitialisation logicielle), éliminez la cause, cliquez sur <strong>Unlock $X</strong>, vérifiez le fichier et relancez.</td></tr>
          <tr><td>macOS bloque le premier lancement</td><td>Signature ad hoc, non notariée</td><td>Cliquez sur <strong>Done</strong>, exécutez <code>xattr -dr com.apple.quarantine /Applications/FarisCAM.app</code> puis rouvrez. Voir <a href="install.html">Installation, lancement et fichiers</a>.</td></tr>
          <tr><td>Langue d'interface inattendue</td><td>FarisCAM suit la langue système jusqu'à un choix manuel</td><td>Choisissez dans <strong>View → Language → Français / English / …</strong> ; le choix est mémorisé. Voir <a href="appearance.html">Apparence, langue et raccourcis</a>.</td></tr>
          <tr><td>Impossible de supprimer un préréglage / d'enregistrer un nom</td><td>Les préréglages intégrés sont protégés ; les doublons sont refusés</td><td>Seuls les préréglages personnalisés enregistrés via <strong>Save…</strong> se suppriment avec ✕ ; en cas de conflit avec un préréglage intégré, choisissez un autre nom.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">4. En savoir plus</h2>
    <ul class="checks">
      <li>Page du projet et téléchargement : <a href="https://github.com/Kboushi/fariscam" target="_blank" rel="noopener">github.com/Kboushi/fariscam</a> ; dernier DMG dans Releases.</li>
      <li>Compilation en ligne de commande et régénération de l'icône : voir <a href="install.html">Installation, lancement et fichiers</a>.</li>
      <li>Fichiers d'exemple : <code>examples/quad_plate.dxf</code> et <code>examples/quad_plate_cf3.nc</code> dans le dépôt.</li>
      <li>Toujours bloqué ? Consultez le chapitre correspondant : <a href="overview.html">Démarrage rapide</a>, <a href="dxf.html">Import DXF</a>, <a href="toolpath.html">Trajectoires</a>, <a href="nest.html">Imbrication</a>, <a href="export.html">Exporter le G-code</a>, <a href="simulate.html">Simulation et vérification</a>, <a href="machine.html">Contrôle machine</a>.</li>
    </ul>
    """,
}

import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from fariscam_docs_3d import CHAPTERS_3D
CHAPTERS["threed"] = CHAPTERS_3D['fr']
