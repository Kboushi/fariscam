UI = {
    "meta_description": "Benutzerhandbuch für die macOS-Desktop-App FarisCAM (2D/3D-CAD & CAM): bebilderte Kapitel nach Funktionen, mit englischen Screenshots und Schritt-für-Schritt-Anleitungen.",
    "brand_sub": "Benutzerhandbuch",
    "nav_aria": "Inhaltsverzeichnis wechseln",
    "quick": "Schnellstart",
    "groups": {
        "start": "Erste Schritte",
        "workflow": "Der Kern-Workflow",
        "run": "Prüfen und fräsen",
        "threed": "3D-CAD & CAM",
        "reference": "Einstellungen & Nachschlagen",
    },
    "footer": "FarisCAM-Handbuch · für FarisCAM v0.4.0 · Screenshots in englischer Oberfläche",
    "back": "← Zurück",
    "next": "Weiter →",
    "home": "Startseite des Handbuchs",
    "hero_eyebrow": "FARISCAM v0.4.0 · BENUTZERHANDBUCH",
    "hero_title": "FarisCAM-Benutzerhandbuch",
    "hero_p": "FarisCAM ist eine macOS-Desktop-App für 2D/3D-CAD & CAM zum CNC-Plattenzuschnitt und 3D-Fräsen. Dieses Handbuch besteht aus 11 eigenständigen, bebilderten Kapiteln und führt dich von einer DXF-Zeichnung Schritt für Schritt zu einer geprüften G-Code-Datei — und mit einer GRBL-/FluidNC-Fräse direkt bis auf die Maschine: was zuerst zu tun ist und was als Nächstes kommt.",
    "hero_tags": [
        "DXF-Import & Konturerkennung",
        "Werkzeugwege & Prozess-Voreinstellungen",
        "Blech-Verschachtelung",
        "GRBL-kompatibler G-Code-Export",
        "Simulation & Programmprüfung",
        "GRBL-/FluidNC-Maschinensteuerung",
        "3D-CAD-Modellierung &amp; 3D-CAM",
        "Sechs Oberflächensprachen",
    ],
    "hero_img_alt": "Überblick über das FarisCAM-Hauptfenster mit 7 nummerierten Markierungen",
    "hero_caption": "<b>Überblick über die Oberfläche</b>: Die sieben Nummern im Bild zeigen der Reihe nach auf Werkzeugleiste, Zeichenfläche, Inspektor-Register, Voreinstellungs- und Parameterleiste, Werkzeugweg-Vorschau und Export-Schaltfläche, Simulationsleiste und Statuszeile (ausführlich in „Überblick & Schnellstart“).",
    "meta_note": "<b>Zu Screenshots und Bezeichnungen</b>: Dieses Handbuch ist auf Deutsch, alle Screenshots zeigen FarisCAM jedoch mit <b>englischer Oberfläche</b> (View → Language → English). Die Namen von Schaltflächen und Feldern werden deshalb wie in der App in Englisch genannt, z. B. „Open DXF…“, damit du sie mit den Screenshots vergleichen kannst. Klicke auf einen Screenshot, um ihn zu vergrößern.",
    "start_heading": "Hier beginnen",
    "start_steps": [
        "<strong>Zeichnung öffnen oder Demo-Teil verwenden</strong>: Beim Start lädt FarisCAM automatisch die integrierte 90 × 70 mm Quadrokopter-Platte und berechnet sofort den Werkzeugweg. Mit „Open DXF…“ (<kbd>⌘O</kbd>) lädst du eigene Zeichnungen, mit „Demo part“ kommst du zum Demo-Teil zurück.",
        "<strong>Prozess-Voreinstellung wählen</strong>: Wähle im Register <strong>CAM</strong> des Inspektors rechts eine integrierte Voreinstellung (z. B. „Carbon fibre 3 mm · ⌀3“) oder passe Werkzeugdurchmesser, Schnitttiefe, Zustellung, Vorschub und Haltestege an. Die Vorschau wird bei jeder Änderung sofort aktualisiert.",
        "<strong>G-Code exportieren</strong>: Speichere mit „Export G-code…“ (<kbd>⌘S</kbd>) als <code>.nc</code>-Datei. Genau diese Datei liest die Maschine später.",
        "<strong>Simulieren und prüfen</strong>: Öffne mit „Simulate G-code…“ die eben exportierte Datei, starte die Wiedergabe und sieh dir das Prüfergebnis an. Behebe alle ✖-Fehler, bevor du auf die Maschine gehst.",
        "<strong>Optional: Verschachteln und fräsen</strong>: Mit „Nest…“ füllst du ein Blech mit Kopien des Teils; das Register <strong>Machine</strong> verbindet sich per USB mit einem GRBL-/FluidNC-Controller und sendet den Job.",
    ],
    "browse_heading": "Nach Funktion stöbern",
    "appendix_num": "Anhang",
    "appendix_title": "Menüleiste im Überblick",
    "appendix_desc": "Alle Einträge der Menüs File / View / Help sowie die Werkzeugleisten-Schaltflächen und Tastenkürzel.",
    "site_title_suffix": "FarisCAM-Benutzerhandbuch",
}

CHAPTERS = {}

CHAPTERS["overview"] = {
    "title": "Überblick & Schnellstart",
    "summary": "Die sieben Hauptbereiche des Hauptfensters, die Werkzeugleiste und die drei Menüs kennenlernen und in fünf Minuten die erste G-Code-Datei erstellen.",
    "lead": "Dieses Kapitel stellt die Oberfläche von FarisCAM vor: was die sieben nummerierten Bereiche tun, was sich in den drei Menüs und der Werkzeugleiste verbirgt und wie du in wenigen Minuten den kompletten Ablauf „Zeichnung öffnen → Werkzeugweg prüfen → G-Code exportieren → simulieren“ durchläufst.",
    "body": """
    <h2 id="what">1. Was FarisCAM kann – und was nicht</h2>
    <p>FarisCAM ist ein <strong>2D-CAM</strong>-Werkzeug für flache Zuschnitte (Kohlefaser, Alublech, Acryl usw.): Es liest Zeichnungen im DXF-Format, berechnet den Werkzeugweg entlang jeder Kontur und gibt <strong>GRBL-kompatiblen G-Code</strong> aus, den eine CNC-Fräse ausführen kann. Der komplette Ablauf:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Schritt</th><th>Was passiert</th><th>Wo in FarisCAM</th></tr></thead>
        <tbody>
          <tr><td>1. Zeichnung lesen</td><td>DXF-Datei lesen und jede geschlossene Schleife als Außenkontur, Bohrung oder Insel einordnen</td><td><code>Open DXF…</code> (<kbd>⌘O</kbd>) oder integriertes <code>Demo part</code></td></tr>
          <tr><td>2. Werkzeugweg erzeugen</td><td>Für jede Kontur Werkzeugradius-Kompensation, Tiefenzustellungen und Haltestege berechnen</td><td><strong>Inspector → CAM</strong> rechts, Live-Vorschau auf der Zeichenfläche</td></tr>
          <tr><td>3. G-Code ausgeben</td><td>Den Werkzeugweg als <code>.nc</code>-Datei im GRBL-Dialekt schreiben</td><td><code>Export G-code…</code> (<kbd>⌘S</kbd>)</td></tr>
          <tr><td>4. Prüfen</td><td>Beliebige <code>.nc</code>-Dateien abspielen und auf Kollisionen, Grenzüberschreitungen und Leerschnitte prüfen</td><td><code>Simulate G-code…</code> und die Leiste Simulation unten</td></tr>
          <tr><td>5. Auf der Maschine fräsen</td><td>Den Job per USB-Serienschnittstelle an einen GRBL-/FluidNC-Controller senden</td><td><strong>Inspector → Machine</strong> rechts (optional; die Schritte 1–4 gehen auch ohne Maschine)</td></tr>
        </tbody>
      </table>
    </div>
    <div class="note">
      <span class="tag">Hinweis</span>FarisCAM ist kein CAD-Zeichenprogramm – es zeichnet nichts. Zeichne dein Teil in deinem gewohnten CAD-Programm (Fusion 360, FreeCAD, AutoCAD, LightBurn …), exportiere DXF und öffne es hier. Die Schritte 1–4 brauchen überhaupt keine Fräse; nur Schritt 5 benötigt Hardware.
    </div>

    <h2 id="layout">2. Das Hauptfenster im Überblick</h2>
    <p>FarisCAM hat ein einziges Hauptfenster mit vier Bereichen: oben die Arbeitsbereich-Registerleiste und die Werkzeugleiste, links die Zeichenfläche, rechts der Inspektor (Inspector) und unten die Simulationsleiste (Simulation). Die beiden großen Register oben — <strong>2D Sheet cutting</strong> und <strong>3D Modeling &amp; machining</strong> — wechseln zwischen dem 2D- und dem 3D-Arbeitsbereich; jeder Arbeitsbereich hat seine eigene Werkzeugleiste und eigene Inspektor-Register. Die Nummern im Screenshot entsprechen der folgenden Tabelle.</p>

    <figure class="shot">
      <img src="{{P}}images/interface-overview.png" alt="Überblick über das FarisCAM-Hauptfenster mit 7 nummerierten Markierungen">
      <figcaption><b>Abb. 1-1</b>　Überblick über die Oberfläche: Nummern 1–7 entsprechen den Bereichen in der Tabelle (englische Oberfläche mit geladenem Demo-Teil)</figcaption>
    </figure>

    <div class="table-wrap">
      <table>
        <thead><tr><th>Nr.</th><th>Bereich</th><th>Name in der englischen Oberfläche</th><th>Funktion</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>Arbeitsbereich-Register &amp; Werkzeugleiste</td><td>2D Sheet cutting / 3D Modeling &amp; machining, dann Open DXF… / Demo part / Fit view / Nest… / Export G-code… / Simulate G-code…</td><td>Die beiden großen Register wechseln den Arbeitsbereich. Die 2D-Werkzeugleiste enthält die sechs Aktionen unten; im 3D-Arbeitsbereich erscheint eine kürzere Werkzeugleiste (3D example, Fit view, Export G-code…, Simulate G-code…), und die nur für 2D gedachten Schaltflächen Open DXF… und Nest… werden ausgeblendet.</td></tr>
          <tr><td>2</td><td>Zeichenfläche</td><td>—</td><td>Dunkle CAD-artige Fläche: Sie zeigt die Konturen des Teils und den minzgrünen Werkzeugweg. Mausrad zoomt, Ziehen mit gedrückter Taste verschiebt, <kbd>F</kbd> passt die Ansicht ein. Außenkontur gold, Bohrungen korall, Inseln grün, offene Linien bernsteinfarben; grau gestrichelt sind Eilgang-Fahrten.</td></tr>
          <tr><td>3</td><td>Inspektor-Register</td><td>Inspector → CAM / Machine (2D) · Machine / 3D (3D)</td><td>Der rechte Andockbereich. Im 2D-Arbeitsbereich hat er zwei Register: <strong>CAM</strong> für Prozessparameter und Voreinstellungen und <strong>Machine</strong> für die Controller-Verbindung; im 3D-Arbeitsbereich wird das CAM-Register ausgeblendet und das Register <strong>3D</strong> erscheint neben <strong>Machine</strong>.</td></tr>
          <tr><td>4</td><td>Voreinstellungs- und Parameterleiste</td><td>Preset / Save… / ✕ / Parameterfelder</td><td>Register <strong>CAM</strong>: erst eine integrierte oder eigene Voreinstellung wählen, dann Werkzeugdurchmesser, Schnitttiefe, Zustellung, Vorschub, Spindeldrehzahl, Sicherheits-Z und Haltestege feinjustieren. Der Werkzeugweg wird sofort neu berechnet.</td></tr>
          <tr><td>5</td><td>Vorschau-Schalter und Export</td><td>Show toolpath preview / Export G-code…</td><td>Das Kontrollkästchen schaltet die Live-Werkzeugweg-Überlagerung auf der Zeichenfläche ein und aus; die burgunderfarbene Schaltfläche <strong>Export G-code…</strong> speichert aktuelles Teil und Parameter als <code>.nc</code>-Datei.</td></tr>
          <tr><td>6</td><td>Simulationsleiste</td><td>Simulation</td><td>Wiedergabeleiste unten für das geladene G-Code-Programm: Restart, Play / Pause, Next move, Fortschrittsbalken, vergangene/gesamte Zeit, Z-Anzeige, Geschwindigkeit (1×–300×) und das Prüfergebnis.</td></tr>
          <tr><td>7</td><td>Statuszeile</td><td>—</td><td>Ganz links ein farbiges Arbeitsbereich-Abzeichen (weinrotes „2D Sheet cutting“ oder goldenes „3D Modeling &amp; machining“). Daneben die Zusammenfassung des Teils bzw. Verschachtelungsergebnisses (Maße, Anzahl Konturen, gesamte Schnittlänge) oder eine kurze Meldung wie „Saved …“. Rechts die Live-Mauskoordinaten in Millimetern.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="toolbar">3. Schaltflächen der Werkzeugleiste</h2>
    <p>Die Werkzeugleiste unten gehört zum <strong>2D</strong>-Arbeitsbereich. Der <strong>3D</strong>-Arbeitsbereich zeigt seine eigene, kürzere Werkzeugleiste: <code>3D example ▾</code>, <code>Fit view</code>, <code>Export G-code…</code> und <code>Simulate G-code…</code> (Open DXF… und Nest… gibt es nur in 2D).</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Schaltfläche</th><th>Kürzel</th><th>Funktion</th></tr></thead>
        <tbody>
          <tr><td>Open DXF…</td><td><kbd>⌘O</kbd></td><td>Öffnet den Dialog zum Laden einer <code>.dxf</code>-Zeichnung, rechnet automatisch in Millimeter um und erkennt jede Kontur. Danach zeigt die Statuszeile Maße und Anzahl jeder Konturart.</td></tr>
          <tr><td>Demo part</td><td>—</td><td>Lädt die integrierte 90 × 70 mm Quadrokopter-Platte neu (1 Außenkontur, 7 Bohrungen) – jederzeit zurück zu einem bekanntermaßen korrekten Beispiel.</td></tr>
          <tr><td>Fit view</td><td><kbd>F</kbd></td><td>Passt nach Zoom oder Verschieben das ganze Teil (oder das geladene G-Code-Programm) wieder in die Zeichenfläche ein.</td></tr>
          <tr><td>Nest…</td><td>—</td><td>Öffnet den Verschachtelungsdialog, um mehrere Kopien des aktuellen Teils auf einem Blech mit wählbaren Maßen anzuordnen, siehe <a href="nest.html">Verschachtelung auf dem Blech</a>.</td></tr>
          <tr><td>Export G-code…</td><td><kbd>⌘S</kbd></td><td>Erzeugt den Werkzeugweg mit den aktuellen Parametern und speichert ihn als GRBL-kompatible <code>.nc</code>-Datei, siehe <a href="export.html">G-Code exportieren</a>.</td></tr>
          <tr><td>Simulate G-code…</td><td>—</td><td>Öffnet eine <code>.nc</code>-/<code>.gcode</code>-Datei im Simulator: Wiedergabe, Werkzeugmarker und automatische Prüfung, siehe <a href="simulate.html">Simulation &amp; Prüfung</a>.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="menus">4. Menüleiste im Überblick</h2>
    <p>FarisCAM nutzt die native macOS-Menüleiste oben am Bildschirm (nicht im Fenster):</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Menü</th><th>Einträge</th><th>Beschreibung</th></tr></thead>
        <tbody>
          <tr><td>File</td><td>Open DXF… (<kbd>⌘O</kbd>) · Open project… (<kbd>⌘⇧O</kbd>) · Recent projects · Save project… (<kbd>⌘⇧S</kbd>) · Export G-code… (<kbd>⌘S</kbd>) · Simulate G-code… · Run G-code on machine… · Quit FarisCAM (<kbd>⌘Q</kbd>)</td><td>Alle datei- und jobbezogenen Aktionen; „Run G-code on machine…“ setzt eine Verbindung im Register Machine voraus.</td></tr>
          <tr><td>View</td><td>2D Workspace (<kbd>⌘1</kbd>) · 3D Workspace (<kbd>⌘2</kbd>) · Fit view (<kbd>F</kbd>) · Language → 简体中文 / English / العربية / Deutsch / Français / Español</td><td>Nach dem Sprachwechsel aktualisiert sich die gesamte Oberfläche sofort (Arabisch wechselt automatisch auf Rechts-nach-links-Layout); die Wahl wird gespeichert und beim nächsten Start beibehalten. Die Arbeitsbereich-Einträge entsprechen den beiden großen Registern oben im Fenster.</td></tr>
          <tr><td>Help</td><td>About FarisCAM</td><td>Zeigt App-Name und Versionsnummer.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="quickstart">5. Das erste Teil in fünf Minuten</h2>
    <p>Dieser Rundgang nutzt nur das integrierte Demo-Teil und die Beispiel-G-Code-Datei – ohne Maschinenverbindung:</p>
    <ol class="steps">
      <li><strong>FarisCAM starten</strong>: Die Demo-Platte ist bereits geladen; goldene Außenkontur, korallfarbene Bohrungen und der minzgrüne Werkzeugweg sind gut zu sehen. Beim ersten Start folgt die Oberfläche automatisch der macOS-Systemsprache (Englisch, wenn sie keine der sechs unterstützten Sprachen ist); wechseln kannst du jederzeit unter <strong>View → Language</strong>.</li>
      <li><strong>Zeichenfläche kennenlernen</strong>: Mausrad zoomt, Ziehen mit linker Taste verschiebt, <kbd>F</kbd> (oder „Fit view“) passt ein. Unten rechts stehen die Cursor-Koordinaten.</li>
      <li><strong>Voreinstellungen testen</strong>: Wechsle im Register <strong>CAM</strong> die Voreinstellung von „Carbon fibre 3 mm · ⌀3“ auf „Aluminium 3 mm · ⌀3“ – Vorschub und Zustellung pro Lage ändern sich, die Vorschau wird sofort neu berechnet. Wechsle zurück zu „Carbon fibre 3 mm · ⌀3“ oder ändere ein beliebiges Zahlenfeld und beobachte die Wirkung.</li>
      <li><strong>Zeichnung öffnen (optional)</strong>: Klicke auf <code>Open DXF…</code> (<kbd>⌘O</kbd>) und wähle <code>examples/quad_plate.dxf</code> aus dem Repository – dasselbe Teil, aber aus einer echten DXF-Datei.</li>
      <li><strong>G-Code exportieren</strong>: Klicke auf <code>Export G-code…</code> (<kbd>⌘S</kbd>), behalte den Standardnamen <code>quad_plate.nc</code> und speichere. Die Statuszeile meldet „Saved …“ – diese Datei ist das Endergebnis.</li>
      <li><strong>Simulieren</strong>: Klicke auf <code>Simulate G-code…</code> und wähle die gerade gespeicherte Datei (oder <code>examples/quad_plate_cf3.nc</code> aus dem Repository). Starte in der Simulation-Leiste unten mit ▶ bei 25× und beobachte, wie der Werkzeugmarker jeden Werkzeugweg abfährt; unten sollte „✓ No issues“ erscheinen.</li>
      <li><strong>Auf die Maschine (nur mit Fräse)</strong>: Verbinde den GRBL-/FluidNC-Controller per USB, öffne <strong>Inspector → Machine</strong>, wähle den Port und klicke auf <strong>Connect</strong>, dann auf <strong>Run G-code on machine…</strong> und wähle die exportierte <code>.nc</code>-Datei, siehe <a href="machine.html">GRBL-/FluidNC-Steuerung</a>.</li>
    </ol>
    <div class="tip">
      <span class="tag">Tipp</span>Merke dir die Reihenfolge der Schaltflächen: <strong>DXF öffnen → Parameter einstellen → G-Code exportieren → simulieren → (mit Maschine) ausführen</strong>. Die folgenden Kapitel erklären jeden Schritt im Detail.
    </div>

    <h2 id="next">6. Nächste Schritte</h2>
    <ul class="checks">
      <li>Noch nicht installiert oder macOS warnt beim ersten Öffnen? Siehe <a href="install.html">Installation, Start &amp; Dateien</a>.</li>
      <li>Eigene Zeichnung importieren? Siehe <a href="dxf.html">DXF-Import &amp; Konturerkennung</a>.</li>
      <li>Werkzeug, Tiefe, Tempo und Stege anpassen? Siehe <a href="toolpath.html">Werkzeugwege &amp; Voreinstellungen</a>.</li>
      <li>Mehrere Kopien auf einem Blech? Siehe <a href="nest.html">Verschachtelung</a>.</li>
      <li>Die <code>.nc</code>-Datei schreiben? Siehe <a href="export.html">G-Code exportieren</a>.</li>
      <li>Das Programm vor dem Fräsen prüfen? Siehe <a href="simulate.html">Simulation &amp; Prüfung</a>.</li>
      <li>Eine echte Maschine anbinden? Siehe <a href="machine.html">GRBL-/FluidNC-Steuerung</a>.</li>
      <li>Problem aufgetreten? Siehe <a href="faq.html">Häufige Fragen &amp; Fehlerbehebung</a>.</li>
    </ul>
    """,
}

CHAPTERS["install"] = {
    "title": "Installation, Start & Dateien",
    "summary": "Vom DMG installieren, die macOS-Gatekeeper-Warnung behandeln, aus dem Quellcode starten und nachsehen, wo Einstellungen, Voreinstellungen und Beispieldateien liegen.",
    "lead": "Dieses Kapitel erklärt, wie du FarisCAM auf deinem Mac installierst, was beim ersten Öffnen zu tun ist und wo die Dateien liegen, die es liest, schreibt und speichert – praktisch für saubere Deinstallation oder Betrieb aus dem Quellcode.",
    "body": """
    <h2 id="download">1. Installation vom DMG</h2>
    <p>Lade die neueste Version von <a href="https://github.com/Kboushi/fariscam/releases/latest" target="_blank" rel="noopener">github.com/Kboushi/fariscam/releases</a>. Es gibt nur ein Installations-DMG: <code>FarisCAM-0.4.0-arm64.dmg</code>; der Hinweistext im Installationsfenster ist englisch. Benötigt wird ein <strong>Mac mit Apple Silicon</strong> (M1 / M2 / M3 / M4, arm64).</p>
    <ol class="steps">
      <li>Doppelklicke auf <code>FarisCAM-0.4.0-arm64.dmg</code>, um das Installationsfenster zu öffnen.</li>
      <li>Ziehe <strong>FarisCAM</strong> auf das Ordner-Symbol <strong>Applications</strong> rechts; macOS kopiert die App automatisch nach <code>/Applications/FarisCAM.app</code>.</li>
      <li>Wirf das Disk-Image mit ⌘E aus und öffne FarisCAM über Launchpad oder „Programme“.</li>
    </ol>
    <p>Alle Abhängigkeiten (Python-Laufzeit, PySide6, ezdxf, shapely, pyserial …) stecken in <code>FarisCAM.app</code>; Python oder andere Software muss nicht installiert werden.</p>

    <h2 id="gatekeeper">2. Erstes Öffnen & macOS-Warnung</h2>
    <p>FarisCAM ist nur ad-hoc signiert und nicht von Apple notarisiert. Deshalb zeigt macOS beim ersten Öffnen eventuell <strong>„Apple could not verify ‘FarisCAM’ is free of malware…“</strong>. Das ist keine Virenwarnung – klicke auf <strong>Done</strong> (nicht auf „Move to Trash“), führe dann im Terminal folgenden Befehl aus, um das Quarantäne-Flag zu entfernen, und öffne die App erneut:</p>
    <pre><code>xattr -dr com.apple.quarantine /Applications/FarisCAM.app</code></pre>
    <div class="note">
      <span class="tag">Hinweis</span>Eine Ersteinrichtung ist nicht nötig: Beim Start folgt die Oberfläche automatisch der macOS-Systemsprache und verwendet Englisch, wenn die Systemsprache keine der sechs unterstützten (简体中文, English, العربية, Deutsch, Français, Español) ist. Wechseln kannst du jederzeit unter <strong>View → Language</strong>; deine manuelle Wahl wird gespeichert.
    </div>

    <h2 id="source">3. Aus dem Quellcode starten oder bauen</h2>
    <p>Für die Entwicklung muss <a href="https://docs.astral.sh/uv/" target="_blank" rel="noopener">uv</a> installiert sein. Im Repository-Stammverzeichnis:</p>
    <pre><code>uv sync
uv run fariscam
./packaging/build_dmg.sh</code></pre>
    <p><code>uv sync</code> installiert die Abhängigkeiten mit der in <code>.python-version</code> festgelegten Python-Version (3.15); <code>uv run fariscam</code> startet die App direkt; <code>./packaging/build_dmg.sh</code> baut mit PyInstaller <code>dist/FarisCAM-0.4.0-arm64.dmg</code>. Anwendungssymbol neu erzeugen:</p>
    <pre><code>QT_QPA_PLATFORM=offscreen uv run python packaging/make_icon.py</code></pre>

    <h2 id="files">4. Wo die Dateien liegen</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Element</th><th>Ort</th><th>Beschreibung</th></tr></thead>
        <tbody>
          <tr><td>Die App</td><td><code>/Applications/FarisCAM.app</code></td><td>Ein in sich geschlossenes App-Paket; zum Deinstallieren in den Papierkorb ziehen.</td></tr>
          <tr><td>Oberflächeneinstellungen</td><td><code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code></td><td>Hier wird die manuell unter View → Language gewählte Sprache gespeichert (Schlüssel <code>ui/language</code>).</td></tr>
          <tr><td>Eigene Voreinstellungen</td><td><code>~/Library/Application Support/FarisCAM/presets.json</code></td><td>Entsteht beim Klick auf <strong>Save…</strong> im CAM-Bereich; Datei löschen stellt die Werkseinstellungen wieder her.</td></tr>
          <tr><td>Beispieldateien</td><td><code>examples/quad_plate.dxf</code>, <code>examples/quad_plate_cf3.nc</code>, <code>honeycomb.dxf</code>, <code>gear.dxf</code>, <code>robot_arm.dxf</code>, <code>truss.dxf</code>, <code>wrench.dxf</code></td><td>Im Code-Repository: die Quadrokopter-Platte mit zugehörigem G-Code sowie fünf weitere Beispielteile (Wabenplatte, Zahnrad, Roboterarm-Glied, Sechskant-Fachwerkträger, Gabelschlüssel). Die Schaltfläche <strong>Demo part ▾</strong> in der Werkzeugleiste lädt alle sechs eingebauten Beispiele direkt, ohne eine Datei zu öffnen.</td></tr>
          <tr><td>Exportierter G-Code</td><td>beliebiger Ort im Speichern-Dialog</td><td>Standarddateinamen: <code>quad_plate.nc</code> (aus dem DXF-Namen), <code>demo_plate.nc</code> oder <code>nested.nc</code>.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Deinstallieren: FarisCAM beenden und <code>/Applications/FarisCAM.app</code> in den Papierkorb ziehen. Für vollständige Entfernung zusätzlich die genannten Einstellungs- und Voreinstellungsdateien löschen.</p>

    <h2 id="formats">5. Dateien, die FarisCAM liest und schreibt</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Richtung</th><th>Format</th><th>Zweck</th></tr></thead>
        <tbody>
          <tr><td>Lesen</td><td>DXF (<code>.dxf</code>)</td><td>Die für CAM benötigte Geometrie: LINE, CIRCLE, ARC, ELLIPSE, SPLINE, LWPOLYLINE, POLYLINE – automatisch in Millimeter umgerechnet.</td></tr>
          <tr><td>Lesen</td><td>G-Code (<code>.nc</code>, <code>.gcode</code>)</td><td>Wiedergabe und automatische Prüfung im Simulator; zugleich die Dateien, die an die Maschine gehen.</td></tr>
          <tr><td>Schreiben</td><td>G-Code (<code>.nc</code>)</td><td>GRBL-kompatibles Bearbeitungsprogramm; Kopfkommentare enthalten Werkzeug- und Prozessdaten.</td></tr>
          <tr><td>Schreiben</td><td>JSON (<code>presets.json</code>)</td><td>Eigene Prozess-Voreinstellungen.</td></tr>
          <tr><td>Schreiben</td><td>Projekt (<code>.fariscam</code>)</td><td>Über File → Save project… gespeichert: Zeichnungsquelle, CAM-Parameter, Werkzeuge, Vorrichtungen und Postprozessor.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">6. Nächste Schritte</h2>
    <ul class="checks">
      <li>Neu in der App? Beginne mit <a href="overview.html">Überblick &amp; Schnellstart</a>.</li>
      <li>Bereit zum Laden einer Zeichnung? Siehe <a href="dxf.html">DXF-Import &amp; Konturerkennung</a>.</li>
      <li>Probleme bei Installation oder Start? Siehe <a href="faq.html">Häufige Fragen &amp; Fehlerbehebung</a>.</li>
    </ul>
    """,
}

CHAPTERS["dxf"] = {
    "title": "DXF-Import & Konturerkennung",
    "summary": "Unterstützte DXF-Entitäten und Einheiten, Zeichnung öffnen, Einordnung in Außenkontur / Bohrung / Insel / offene Linie und was nach dem Import zu prüfen ist.",
    "lead": "Müll rein, Müll raus: Die Qualität des Werkzeugwegs hängt von einer sauberen, geschlossenen 2D-Zeichnung ab. Dieses Kapitel erklärt, was FarisCAM aus einer DXF liest, wie jede Schleife eingeordnet wird und was du nach dem Import sofort kontrollieren solltest.",
    "body": """
    <h2 id="formats">1. Was importiert werden kann</h2>
    <p>FarisCAM liest den <strong>Modellbereich (Model Space)</strong> der DXF und wandelt jede 2D-Kurve mit einer Toleranz von 0,05 mm in Polylinien um. Unterstützte Entitätstypen:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Entität</th><th>Beschreibung</th></tr></thead>
        <tbody>
          <tr><td>LINE</td><td>Gerade Linie. Die Endpunkte müssen lückenlos aneinanderliegen, um eine geschlossene Schleife zu bilden.</td></tr>
          <tr><td>LWPOLYLINE / POLYLINE</td><td>Am besten für Konturen geeignet; in CAD die Polylinie auf <em>geschlossen</em> stellen.</td></tr>
          <tr><td>CIRCLE</td><td>Von Natur aus geschlossen – meist ein Montageloch.</td></tr>
          <tr><td>ARC</td><td>Zählt nur dann als geschlossene Kontur, wenn er sich mit anderen Entitäten zu einer Schleife fügt.</td></tr>
          <tr><td>ELLIPSE</td><td>Wird als geschlossene Polylinie angenähert.</td></tr>
          <tr><td>SPLINE</td><td>Wird als Polylinie angenähert; soll er Außenkontur oder Bohrung sein, in CAD schließen.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Die <strong>Einheit</strong> kommt aus dem DXF-Dateikopf (<code>$INSUNITS</code>) und wird in Millimeter umgerechnet: Zoll ×25,4, Fuß ×304,8, Millimeter ×1, Zentimeter ×10, Meter ×1000. Fehlt die Einheit (oder ist sie ungewöhnlich), wird die Zeichnung als Millimeter behandelt. Text, Bemaßungen, Schraffuren, 3D-Körper und andere Nicht-Pfad-Entitäten werden ignoriert.</p>
    <div class="tip">
      <span class="tag">Tipp</span>Vor dem Export aus CAD: alles in der XY-Ebene halten, die Geometrie in den Modellbereich legen (Blöcke / INSERT auflösen), jede Außenkontur und Bohrung schließen und als ASCII-DXF exportieren (R2010 oder neuer ist in Ordnung).
    </div>

    <h2 id="import">2. DXF öffnen</h2>
    <p>Klicke in der Werkzeugleiste auf <strong>Open DXF…</strong> (oder <strong>File → Open DXF…</strong> bzw. <kbd>⌘O</kbd>) und wähle eine <code>.dxf</code>-Datei. Nach dem Laden zeigt die Statuszeile eine Zusammenfassung, z. B.:</p>
    <pre><code>examples/quad_plate.dxf  ·  90.0 × 70.0 mm  ·  1 outer / 7 holes / 0 islands / 0 open  ·  cut 1358 mm</code></pre>
    <figure class="shot">
      <img src="{{P}}images/dxf-loaded.png" alt="FarisCAM nach dem Laden von examples/quad_plate.dxf">
      <figcaption><b>Abb. 3-1</b>　Importierte DXF: Die Statuszeile zeigt Dateiname, Bounding-Box-Maße, Anzahl jeder Konturart und gesamte Schnittlänge; der Werkzeugweg wird sofort mitangezeigt</figcaption>
    </figure>
    <p>Lässt sich die Datei nicht parsen, erscheint ein Warndialog mit Fehlermeldung; lässt sie sich öffnen, enthält aber keine brauchbaren Pfade, wird „keine Geometrie“ gemeldet. Jederzeit kannst du mit <strong>Demo part</strong> zum integrierten Beispiel zurück.</p>

    <h2 id="classification">3. Wie Konturen eingeordnet werden</h2>
    <p>Jede geschlossene Schleife wird per Enthaltensein mit den anderen Schleifen verglichen: Was in keiner Schleife liegt, ist <strong>outer</strong> (Außenkontur); was innerhalb der Außenkontur liegt, ist <strong>hole</strong> (Bohrung); was innerhalb einer Bohrung liegt, ist <strong>island</strong> (Insel, also stehenbleibendes Material). Nicht geschlossene Linien, Bögen oder Polylinien sind <strong>open</strong> (offene Linie). Die Zeichenfläche unterscheidet sie farbig:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Typ</th><th>Farbe</th><th>Bedeutung</th><th>Bearbeitung</th></tr></thead>
        <tbody>
          <tr><td>outer</td><td>Gold</td><td>Äußerste geschlossene Grenze des Teils</td><td>Werkzeug nach außen versetzt; zuletzt bearbeitet, mit Haltestegen (Tabs) in der letzten Lage</td></tr>
          <tr><td>hole</td><td>Korall</td><td>Geschlossene Schleife innerhalb der Außenkontur</td><td>Werkzeug nach innen versetzt; zuerst bearbeitet, damit das Teil gestützt bleibt</td></tr>
          <tr><td>island</td><td>Grün</td><td>Geschlossene Schleife in einer Bohrung (Material, das erhalten bleibt)</td><td>Werkzeug nach außen versetzt; nach den Bohrungen und vor der Außenkontur</td></tr>
          <tr><td>open</td><td>Bernstein</td><td>Nicht geschlossene Linie, Bogen oder Polylinie</td><td>Nicht als Tasche ausgeräumt, sondern als einzelner Schnitt entlang der Linie; wenn eine Bohrung gemeint ist, die Zeichnung prüfen</td></tr>
        </tbody>
      </table>
    </div>
    <p>Die minzgrünen Linien über den Konturen sind der Werkzeugmittelpunktweg (Ergebnis des Versatzes um den Werkzeugradius); die grau gestrichelten Linien sind Eilgang-Fahrten auf Sicherheits-Z zwischen den Features.</p>

    <h2 id="check">4. Was nach dem Import zu prüfen ist</h2>
    <ul class="checks">
      <li><strong>Maße:</strong> Vergleiche <code>W × H</code> in der Statuszeile mit den echten Maßen deiner Zeichnung. Ein Faktor 25,4 (oder 1/25,4) bedeutet falsche Einheit – in CAD korrigieren und neu exportieren.</li>
      <li><strong>Anzahl:</strong> Die Demo-Platte zeigt <code>1 outer / 7 holes / 0 islands / 0 open</code>. Steht bei einem eigentlich durchweg geschlossenen Teil etwas anderes als 0 bei <code>open</code>, ist eine Schleife unterbrochen.</li>
      <li><strong>Bohrungen:</strong> Jede gezeichnete Bohrung sollte korall erscheinen. Bohrungen kleiner als der Werkzeugdurchmesser werden automatisch übersprungen; dahinter folgt eine Warnung (z. B. <code>⚠ hole loop skipped: too small for ⌀6 mm tool</code>).</li>
      <li><strong>Werkzeugweg:</strong> Der grüne Pfad sollte gleichmäßig versetzt an jeder Kontur anliegen. Mit <strong>Show toolpath preview</strong> im CAM-Register ein- und ausblenden; Mausrad zoomt, Ziehen verschiebt, <kbd>F</kbd> passt ein.</li>
    </ul>

    <h2 id="report">5. Importbericht, Blöcke &amp; Layer-Rollen</h2>
    <p>Vor dem Laden löst FarisCAM Blöcke (INSERT) verschachtelt auf und öffnet den <strong>DXF-Importbericht</strong>. Er listet je Layer die Rolle sowie die Anzahl geschlossener Konturen, offener Pfade und Selbstüberschneidungen:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Layer-Rolle</th><th>Layer-Name</th><th>Bearbeitung</th></tr></thead>
        <tbody>
          <tr><td>Durchschnitt (Cut through)</td><td>jeder andere Layer</td><td>Normales Schneiden von Konturen / Bohrungen</td></tr>
          <tr><td>Tasche (Pocket)</td><td><code>POCKET*</code></td><td>Ausgeräumt bis Taschentiefe; Konturen anderer Layer darin bleiben als Inseln erhalten</td></tr>
          <tr><td>Bohren (Drill)</td><td><code>DRILL*</code></td><td>Pendelbohren in der Kreismitte bis Cut depth</td></tr>
          <tr><td>Ignoriert (Ignored)</td><td><code>DEFPOINTS</code>, <code>CONSTRUCTION*</code></td><td>Nicht importiert (Häkchen setzen, um den Layer doch zu importieren)</td></tr>
        </tbody>
      </table>
    </div>
    <ul class="checks">
      <li><strong>Layer wählen:</strong> Haken Sie Layer ab, die nicht in den Job sollen, und klicken Sie auf <strong>Import selected layers</strong>.</li>
      <li><strong>Reparatur:</strong> Selbstschneidende Konturen werden automatisch repariert; offene Pfade mit einer Lücke unter 0,05 mm werden geschlossen, wenn die Option zur automatischen Schließung aktiv ist; der Bericht zählt beide Korrekturen.</li>
      <li><strong>Einheiten:</strong> Der Bericht nennt die angewendete Umrechnung, wenn dem Header die Einheit fehlt oder sie nicht Millimeter ist.</li>
      <li><strong>Ignorierte Entitäten:</strong> TEXT, MTEXT, HATCH und 3D-Körper werden als „N ignoriert“ gemeldet, damit nichts stillschweigend verschwindet.</li>
    </ul>

    <h2 id="troubleshooting">6. Häufige Importprobleme</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Symptom</th><th>Mögliche Ursache</th><th>Lösung</th></tr></thead>
        <tbody>
          <tr><td>Teil um Faktor 25,4 zu groß/klein</td><td>DXF in Zoll oder Einheit falsch gesetzt</td><td>In CAD die richtige Einheit setzen und neu exportieren; oder Geometrie ×25,4 bzw. ÷25,4 skalieren.</td></tr>
          <tr><td>Zeichenfläche leer / „keine Geometrie“</td><td>Objekte im Papierbereich, in Blöcken oder keine 2D-Pfade</td><td>Geometrie in den Modellbereich holen, Blöcke (INSERT) und 3D-Objekte in 2D-Kurven auflösen, neu exportieren.</td></tr>
          <tr><td>Anzahl erscheint unter <code>open</code> statt als Bohrungen</td><td>Lücken zwischen Polylinien- oder Bogenenden</td><td>In CAD die Schleife schließen (Endpunkte fangen oder JOIN / CLOSE), neu exportieren.</td></tr>
          <tr><td>Warnung „loop skipped: too small for ⌀… mm tool“</td><td>Bohrung kleiner als das Werkzeug</td><td>Im CAM-Register ein Werkzeug mit kleinerem Durchmesser wählen oder die Bohrung ignorieren / entfernen.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">7. Nächste Schritte</h2>
    <ul class="checks">
      <li>Werkzeug, Tiefe, Vorschub und Stege einstellen: siehe <a href="toolpath.html">Werkzeugwege &amp; Voreinstellungen</a>.</li>
      <li>Mehrere Kopien auf ein Blech legen: siehe <a href="nest.html">Verschachtelung</a>.</li>
      <li>Programm speichern: siehe <a href="export.html">G-Code exportieren</a>.</li>
    </ul>
    """,
}

CHAPTERS["toolpath"] = {
    "title": "Werkzeugwege & Voreinstellungen",
    "summary": "Bedeutung jedes Feldes im CAM-Bereich, die vier integrierten Voreinstellungen, eigene Voreinstellungen speichern und wie der Werkzeugweg berechnet wird (Versatz, Zustellung, Stege, Reihenfolge).",
    "lead": "Das Register CAM im Inspektor ist das Herz von FarisCAM: Es verwandelt Konturen in eine Bearbeitungsstrategie. Dieses Kapitel erklärt jeden Parameter, die integrierten Voreinstellungen und eigene Einträge sowie die grüne Werkzeugweg-Vorschau.",
    "body": """
    <h2 id="params">1. Der CAM-Bereich</h2>
    <p>Wähle im Inspektor rechts das Register <strong>CAM</strong>. Von oben nach unten: Voreinstellungszeile, Parameterformular, Vorschau-Kontrollkästchen und die Schaltfläche <strong>Export G-code…</strong>. Jede Zahlenänderung berechnet den Werkzeugweg sofort neu – die Zeichenfläche zeigt immer das Ergebnis der aktuellen Einstellungen.</p>
    <figure class="shot">
      <img src="{{P}}images/cam-preset.png" alt="FarisCAM-Register CAM mit gewählter Voreinstellung Carbon fibre 2 mm">
      <figcaption><b>Abb. 4-1</b>　CAM-Register nach Auswahl einer anderen Voreinstellung: Die Voreinstellung füllt alle Felder, die Vorschau wird sofort aktualisiert</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Feld (englische Oberfläche)</th><th>Bereich / Standard</th><th>Bedeutung</th></tr></thead>
        <tbody>
          <tr><td>Tool ⌀ (mm)</td><td>0.5 – 12.0, Standard 3.00</td><td>Durchmesser des eingesetzten Fräsers. Der Werkzeugmittelpunktweg wird um den halben Wert versetzt: nach außen bei Außenkontur und Inseln, nach innen bei Bohrungen.</td></tr>
          <tr><td>Cut depth (mm)</td><td>0.5 – 50.0, Standard 3.00</td><td>Gesamtschnitttiefe ab Z0 (Blechoberseite). Für Durchschnitt gleich der Blechdicke setzen. Der Simulator prüft damit, ob unter die Blechunterseite geschnitten wird.</td></tr>
          <tr><td>Step-down (mm)</td><td>0.1 – 20.0, Standard 1.00</td><td>Maximale Zustellung pro Lage. Bei Tiefe 3 mm und Zustellung 1 mm fährt der Fräser drei Lagen: −1, −2, −3 mm.</td></tr>
          <tr><td>Feed (mm/min)</td><td>50 – 5000, Standard 800</td><td>Vorschub beim horizontalen Schneiden entlang der Kontur (G1 mit F).</td></tr>
          <tr><td>Plunge (mm/min)</td><td>20 – 2000, Standard 300</td><td>Eintauchgeschwindigkeit senkrecht ins Material.</td></tr>
          <tr><td>Spindle (rpm)</td><td>1000 – 30000, Standard 12000</td><td>Spindeldrehzahl, geschrieben als <code>M3 S…</code>. Im zulässigen Bereich von Maschine und Fräser bleiben.</td></tr>
          <tr><td>Safe Z (mm)</td><td>1.0 – 50.0, Standard 5.0</td><td>Höhe, auf die bei Eilgängen (G0) zwischen Features angehoben wird. Muss über Material und allen Spannmitteln liegen.</td></tr>
          <tr><td>Tabs</td><td>0 – 12, Standard 4</td><td>Anzahl gleichmäßig verteilter Haltestege (Tabs) an der Außenkontur, die einen Rest Material stehen lassen, damit das Teil nicht wegspringt. 0 = keine Stege.</td></tr>
          <tr><td>Tab width (mm)</td><td>1.0 – 30.0, Standard 6.0</td><td>Breite jedes Stegs entlang der Kontur.</td></tr>
          <tr><td>Tab thickness (mm)</td><td>0.0 – 5.0, Standard 0.80</td><td>Materialstärke, die in der letzten Lage unter jedem Steg stehen bleibt; muss kleiner als Cut depth sein; 0 erzeugt keine Stege. Stege nach dem Schnitt von Hand oder mit Entgrater entfernen.</td></tr>
          <tr><td>Show toolpath preview</td><td>standardmäßig aktiv</td><td>Schaltet die minzgrüne Werkzeugweg-Überlagerung auf der Zeichenfläche ein/aus, ohne Parameter zu ändern.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="extra">2. Zusätzliche Prozessfelder</h2>
    <p>Unterhalb der klassischen Felder enthält der CAM-Bereich eine zweite Gruppe für die 2.5D-Strategien und Werkzeugprüfungen:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Feld (englische Oberfläche)</th><th>Bereich / Standard</th><th>Bedeutung</th></tr></thead>
        <tbody>
          <tr><td>Material</td><td>Carbon fibre (Standard), Aluminium, Acrylic, Wood, PCB, Generic</td><td>Wird für den Zerspanungslast-Hinweis genutzt: jedes Material hat einen empfohlenen Bereich pro Schneide.</td></tr>
          <tr><td>Flutes</td><td>1 – 6, Standard 2</td><td>Anzahl der Schneiden. Zerspanungslast = Vorschub ÷ (Drehzahl × Schneiden).</td></tr>
          <tr><td>Stick-out (mm)</td><td>3.0 – 100.0, Standard 15.0</td><td>Wie weit das Werkzeug aus der Spannzange ragt (Werkzeugspitze bis zur Spannkante). Schnitttiefe über Ausspannlänge − 2 mm ergibt Fehler / Warnung; in 3D beginnt hier das Halterprofil.</td></tr>
          <tr><td>Flute length (mm)</td><td>1.0 – 100.0, Standard 12.0</td><td>Schneidenlänge. Länger als die Ausspannlänge ist ein Fehler (der Halter würde die Schneiden spannen); darüber beginnt der Schaft.</td></tr>
          <tr><td>Shank ⌀ (0 = cutter)</td><td>0.0 – 50.0, Standard 0.00</td><td>Schaftdurchmesser; 0 = wie der Fräser. Ist er größer als der Fräser, prüfen die 3D-Checks den Schaft über den Schneiden auf Reiben.</td></tr>
          <tr><td>Holder</td><td>ER11 (Standard) / ER16 / ER20 / ER25 / None</td><td>Spannzangenfutter-Profil (Mutter + Körper) für die 3D-Halterkollision; None prüft nur das Werkzeug.</td></tr>
          <tr><td>Entry</td><td>Ramp (Standard) / Plunge</td><td>Eintauchart je Tiefenzustellung: Ramp fährt mit Ramp angle schräg entlang der Kontur ein; Plunge taucht mit dem Plunge-Vorschub senkrecht ein.</td></tr>
          <tr><td>Ramp angle (°)</td><td>0.5 – 30.0, Standard 5.0</td><td>Neigung der Rampe; kleinere Winkel sind schonender für den Fräser.</td></tr>
          <tr><td>Lead-in (mm)</td><td>0.0 – 10.0, Standard 1.0</td><td>Tangentiales An- und Ausfahren vor bzw. nach jeder geschlossenen Kontur (auf 45% des angrenzenden Segments begrenzt, damit es nicht an die Wand stößt).</td></tr>
          <tr><td>Arc tolerance (mm)</td><td>0.0 – 0.5, Standard 0.02</td><td>Aufeinanderfolgende Geraden mit gleichem Z und Vorschub werden innerhalb dieser Toleranz auf G2/G3-Bögen abgebildet; 0 schaltet Bögen ab.</td></tr>
          <tr><td>Pocket depth (mm)</td><td>0.1 – 50.0, Standard 2.0</td><td>Endtiefe der Taschen auf <code>POCKET*</code>-Ebenen.</td></tr>
          <tr><td>Pocket stepover (%)</td><td>5 – 95, Standard 45</td><td>Abstand der Taschenbahnen in Prozent des Werkzeugdurchmessers.</td></tr>
          <tr><td>Peck depth (mm)</td><td>0.1 – 20.0, Standard 1.0</td><td>Tiefe je Pendelhub beim Bohren von <code>DRILL*</code>-Löchern; zwischen den Hüben wird vollständig ausgefahren.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="presets">3. Integrierte Prozess-Voreinstellungen</h2>
    <p>Die Auswahlliste oben im CAM-Register enthält vier erprobte Ausgangspunkte; Auswahl füllt sofort alle Parameter:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Name der Voreinstellung</th><th>Werkzeug ⌀</th><th>Tiefe</th><th>Zustellung</th><th>Vorschub</th><th>Eintauchen</th><th>Spindel</th><th>Stege (Anzahl × Breite × Dicke)</th></tr></thead>
        <tbody>
          <tr><td>Carbon fibre 3 mm · ⌀3</td><td>3 mm</td><td>3 mm</td><td>1.0 mm</td><td>800</td><td>300</td><td>12000</td><td>4 × 6.0 × 0.8 mm</td></tr>
          <tr><td>Carbon fibre 2 mm · ⌀2</td><td>2 mm</td><td>2 mm</td><td>0.7 mm</td><td>500</td><td>200</td><td>14000</td><td>4 × 5.0 × 0.6 mm</td></tr>
          <tr><td>Aluminium 3 mm · ⌀3</td><td>3 mm</td><td>3 mm</td><td>0.5 mm</td><td>400</td><td>120</td><td>14000</td><td>4 × 6.0 × 0.8 mm</td></tr>
          <tr><td>Acrylic 5 mm · ⌀3</td><td>3 mm</td><td>5 mm</td><td>1.5 mm</td><td>600</td><td>200</td><td>12000</td><td>4 × 8.0 × 1.0 mm</td></tr>
        </tbody>
      </table>
    </div>
    <div class="warn">
      <span class="tag">Achtung</span>Diese Werte sind nur Ausgangspunkte für gängige Desktop-Fräsen und kleine Fräser. Maschine, Spindel und Blech unterscheiden sich: erst mit vorsichtigem Vorschub starten, einen Probelauf in der Luft machen, den echten Schnitt beobachten und dann schrittweise schneller werden.
    </div>

    <h2 id="custom">4. Eigene Voreinstellungen speichern</h2>
    <ol class="steps">
      <li>Parameter anpassen (oder von einer integrierten Voreinstellung starten), bis der Werkzeugweg zu Material und Fräser passt.</li>
      <li>Auf <strong>Save…</strong> neben der Auswahlliste klicken, im Dialog „Save preset“ einen Namen eingeben und bestätigen.</li>
      <li>Die neue Voreinstellung erscheint in der Liste und wird in <code>~/Library/Application Support/FarisCAM/presets.json</code> gespeichert; sie steht beim nächsten Start wieder zur Verfügung.</li>
      <li>Eigene Voreinstellung löschen: auswählen und auf das kleine <strong>✕</strong> daneben klicken. Integrierte Voreinstellungen lassen sich nicht löschen; ein neuer Name darf nicht mit einer integrierten Voreinstellung übereinstimmen (es erscheint eine Aufforderung, einen anderen Namen zu wählen).</li>
    </ol>

    <h2 id="calculation">5. Wie der Werkzeugweg berechnet wird</h2>
    <ul class="checks">
      <li><strong>Radiuskompensation:</strong> Jede geschlossene Kontur wird geometrisch um den Werkzeugradius versetzt – Außenkontur und Inseln nach außen, Bohrungen nach innen –, damit die gefräste Teilgröße der Zeichnung entspricht.</li>
      <li><strong>Gleichlauffräsen:</strong> Außenkontur und Inseln gegen den Uhrzeigersinn, Bohrungen im Uhrzeigersinn; mit einem üblichen rechts schneidenden Fräser ist das Gleichlauffräsen (Climb Milling).</li>
      <li><strong>Tiefenzustellung:</strong> schrittweise um −step-down nach unten bis <code>−cut_depth</code> (die letzte Lage fährt genau auf Ziel tiefe). Nach jeder Kontur wird auf Safe Z angehoben.</li>
      <li><strong>Stege:</strong> In der letzten Lage der Außenkontur wird an Tabs Stellen über die Breite Tab width auf <code>−(cut_depth − tab_thickness)</code> angehoben und nach dem Steg wieder auf volle Tiefe abgesenkt.</li>
      <li><strong>Reihenfolge:</strong> nach Priorität Bohrungen → Inseln → offene Linien → Außenkontur; innerhalb jeder Gruppe wird gierig das nächste Feature gewählt und an dessen nächstgelegenem Punkt begonnen, um Leerfahrten zu verringern.</li>
      <li><strong>Kleine Features:</strong> Bohrungen, die kleiner als das Werkzeug sind, lassen sich nicht bearbeiten und werden mit Hinweis in Statuszeile und CAM-Warnung übersprungen.</li>
    </ul>

    <h2 id="strategies">6. Einfahren, Anfahren, Bögen, Taschen &amp; Bohren</h2>
    <ul class="checks">
      <li><strong>Rampe:</strong> Statt senkrecht einzutauchen, sinkt das Werkzeug beim Fräsen entlang der Kontur allmählich ab und erreicht die Zusstufentiefe nach einer Strecke, die der Rampenwinkel vorgibt. Kurze Konturen erreichen die Tiefe in einem Umlauf; Rampen nutzen den Eintauchvorschub, die Kontur den Vorschub.</li>
      <li><strong>An- und Ausfahren:</strong> Geschlossene Konturen beginnen in der Mitte ihres längsten geraden Abschnitts mit einem kurzen tangentialen Anfahren und verlassen sie mit einem passenden Ausfahren, damit die Eintauchstelle keine Marke an der Wand hinterlässt.</li>
      <li><strong>Taschen:</strong> Jede geschlossene Kontur auf einem <code>POCKET*</code>-Layer wird um den Werkzeugradius nach innen versetzt und mit konzentrischen Ringen im Abstand Taschenüberlappung × Werkzeugdurchmesser von innen nach außen bis zur Taschentiefe geräumt; Konturen anderer Layer in der Tasche bleiben als Inseln erhalten.</li>
      <li><strong>Pendelbohren:</strong> Jeder Kreis auf einem <code>DRILL*</code>-Layer wird in der Mitte in Hüben von Peck depth bis Cut depth gebohrt. GRBL kennt kein G81/G83, daher werden die Hübe als G0/G1-Bewegungen mit vollständigem Ausfahren dazwischen geschrieben.</li>
      <li><strong>Bögen:</strong> Folgt der Werkzeugweg einer Kurve, wandelt FarisCAM die geraden Abschnitte in <code>G2</code>/<code>G3</code>-Bewegungen mit I/J-Mittelpunktversatz um und teilt Bögen über 180° auf. Bogentoleranz 0 ergibt reine G0/G1-Ausgabe.</li>
      <li><strong>Reihenfolge:</strong> Innerhalb eines Werkzeugs kommt erst Bohren, dann Taschen, dann Schneiden; zwischen Werkzeugen wird das Programm nach Werkzeugnummer gruppiert (T1, T2, …).</li>
    </ul>

    <h2 id="tools">7. Werkzeuge, Vorrichtungen &amp; Prozesshinweise</h2>
    <p><strong>Werkzeugzuordnung.</strong> Das oben im CAM-Bereich bearbeitete Werkzeug ist immer T1 (das Hauptwerkzeug). Unter den Zahlenfeldern wählen drei Auswahlfelder — <strong>Cut tool</strong>, <strong>Pocket tool</strong>, <strong>Drill tool</strong> — das Werkzeug jeder Operation; „T1 primary“ verwendet die Hauptfelder. Mit <strong>Tools…</strong> öffnen Sie die Werkzeugtabelle und legen T2, T3, … mit Name, Durchmesser, Schneiden und Typ (Flat, Ball, Drill) an. T1 steht nicht in der Tabelle; Durchmesser und Schneiden ändern Sie in den Hauptfeldern. Ein anderes Werkzeug erzeugt den Werkzeugweg in getrennten Abschnitten und exportiert das Programm  Jedes Werkzeug — T1 in den Hauptfeldern und jede T2+-Zeile — hat eigene Ausspannlänge, Schneidenlänge, Schaft-⌀ und Halter.nach Werkzeug gruppiert.</p>
    <p><strong>Vorrichtungen / Klemmen.</strong> Mit <strong>Fixtures…</strong> legen Sie rechteckige Sperrzonen an (X0, Y0, X1, Y1, Height). Jede Schneidbewegung, die unter die Höhe einer Vorrichtung taucht und dabei in den um den Werkzeugradius erweiterten Rechteckbereich gerät — oder ein Eilgang unterhalb dieser Höhe durch das Rechteck — wird als Kollisionsfehler mit Zeilennummer gemeldet. Lassen Sie die Liste leer, wenn nichts über die Platte ragt.</p>
    <p><strong>Prozesshinweise.</strong> Eine Hinweiszeile unter den Feldern aktualisiert sich beim Tippen:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Symbol</th><th>Bedeutung</th><th>Was tun</th></tr></thead>
        <tbody>
          <tr><td>✖ Fehler</td><td>Ausspannlänge ist nicht größer als die Schnitttiefe — die Spannzange würde das Material berühren</td><td>Ausspannlänge erhöhen oder Cut depth / Step-down verringern.</td></tr>
          <tr><td>✖ Fehler</td><td>Schneidenlänge überschreitet die Ausspannlänge — der Halter würde die Schneiden spannen</td><td>Flute length auf höchstens die Ausspannlänge setzen oder Stick-out erhöhen.</td></tr>
          <tr><td>⚠ Warnung</td><td>Schnitttiefe liegt weniger als 2 mm unter der Ausspannlänge</td><td>Mehr Ausspannlänge für sauberen Spanauswurf lassen.</td></tr>
          <tr><td>ℹ Hinweis</td><td>Zerspanungslast = Vorschub ÷ (Drehzahl × Schneiden) liegt außerhalb des Bereichs für das gewählte Material</td><td>Die Meldung nennt Material, aktuelle Last und den vorgeschlagenen Vorschub an der Unter- oder Obergrenze — diesen Wert ins Feld Feed übernehmen.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">8. Nächste Schritte</h2>
    <ul class="checks">
      <li>Mehrere Kopien auf ein Blech legen: siehe <a href="nest.html">Verschachtelung</a>.</li>
      <li>Werkzeugweg in eine <code>.nc</code>-Datei schreiben: siehe <a href="export.html">G-Code exportieren</a>.</li>
      <li>Programm abspielen und prüfen: siehe <a href="simulate.html">Simulation &amp; Prüfung</a>.</li>
    </ul>
    """,
}

CHAPTERS["nest"] = {
    "title": "Verschachtelung auf dem Blech",
    "summary": "Mit dem Nest-Dialog mehrere Kopien auf einem Blech anordnen – mit Rand, Abstand und 90°-Drehung – und die Ausnutzung ablesen.",
    "lead": "Verschachteln (Nesting) legt mehrere Kopien desselben Teils auf ein Blech, sodass ein Job viele Teile liefert. Dieses Kapitel zeigt den Nest-Dialog, wie FarisCAM die Kopien anordnet und was die Statuszeile danach mitteilt.",
    "body": """
    <h2 id="dialog">1. Den Nest-Dialog öffnen</h2>
    <p>Lade das zu kopierende Teil und klicke in der Werkzeugleiste auf <strong>Nest…</strong> (zwischen „Fit view“ und „Export G-code…“). Der Dialog fragt nach Blechgröße und Kopien-Einstellungen:</p>
    <figure class="shot">
      <img src="{{P}}images/nest-dialog.png" alt="Verschachtelungsdialog in FarisCAM">
      <figcaption><b>Abb. 5-1</b>　Nest-Dialog: Blechmaße, Rand, Abstand zwischen Teilen, Anzahl Kopien und 90°-Drehung</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Feld (englische Oberfläche)</th><th>Bereich / Standard</th><th>Bedeutung</th></tr></thead>
        <tbody>
          <tr><td>Sheet width</td><td>10 – 3000 mm, Standard 300.0 mm</td><td>Breite des Blechs in X-Richtung.</td></tr>
          <tr><td>Sheet height</td><td>10 – 3000 mm, Standard 200.0 mm</td><td>Höhe des Blechs in Y-Richtung.</td></tr>
          <tr><td>Margin</td><td>0 – 100 mm, Standard 5.0 mm</td><td>Sicherheitsrand rundum. Beachte, dass der Werkzeugweg um den Werkzeugradius über die Außenkontur hinausgeht; der Rand sollte daher größer als der Werkzeugradius sein (plus etwas Reserve).</td></tr>
          <tr><td>Gap between parts</td><td>0 – 100 mm, Standard 5.0 mm</td><td>Abstand zwischen benachbarten Teilen. Mindestens so breit wie der Werkzeugdurchmesser, damit der Fräser dazwischen durchkommt (plus die nach außen ragenden Stege).</td></tr>
          <tr><td>Copies</td><td>1 – 100, Standard 1</td><td>Anzahl der Kopien des aktuellen Teils.</td></tr>
          <tr><td>Allow 90° rotation</td><td>standardmäßig aktiv</td><td>Erlaubt der Verschachtelung, Kopien um 90° zu drehen, um mehr aufs Blech zu bekommen.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Mit <strong>OK</strong> wird die Anordnung berechnet; <strong>Cancel</strong> lässt das bisherige Teil unverändert.</p>

    <h2 id="result">2. Das Ergebnis</h2>
    <p>FarisCAM nutzt Shelf-Packing nach First-Fit: Die Teile werden zeilenweise von links nach rechts in das erste Regal gelegt, das Platz bietet, bei Bedarf um 90° gedreht. Das Ergebnis ersetzt das Teil auf der Zeichenfläche:</p>
    <figure class="shot">
      <img src="{{P}}images/nesting.png" alt="FarisCAM mit 3 verschachtelten Teilen auf einem 300 × 200 mm Blech">
      <figcaption><b>Abb. 5-2</b>　3 Kopien auf 300 × 200 mm: Jede Kopie hat ihren eigenen Werkzeugweg und eigene Stege; die Statuszeile zeigt die Ausnutzung</figcaption>
    </figure>
    <ul class="checks">
      <li><strong>Zeichenfläche:</strong> Jede Kopie hat eigene Konturen, Werkzeugwege und Stege. Mit <kbd>F</kbd> das ganze Blech einpassen.</li>
      <li><strong>Statuszeile:</strong> beginnt mit einer Zusammenfassung wie <code>Nested: 3 parts on 300 × 200 mm · utilization 27.4%</code>, danach Gesamtmaße und Anzahl jeder Konturart. Ausnutzung = gesamte Teilefläche / Blechfläche.</li>
      <li><strong>Nicht platzierte Kopien:</strong> Passen nicht alle Kopien, erscheint eine Meldung mit ihrer Anzahl; dann Blech vergrößern, Margin / Gap verkleinern, Drehung aktivieren oder Copies reduzieren.</li>
      <li><strong>Kein Platz für eine Kopie:</strong> Passt nicht einmal eine, erscheint eine Meldung und das bisherige Teil bleibt unverändert.</li>
      <li><strong>Export:</strong> Das verschachtelte Layout wird zu einem Werkzeugweg und einem G-Code-Job zusammengefasst. „Export G-code…“ schlägt <code>nested.nc</code> vor; „Simulate G-code…“ und „Run G-code on machine…“ verwenden diese Datei wie gewohnt.</li>
    </ul>

    <h2 id="tips">3. Tipps für gute Verschachtelung</h2>
    <ul class="checks">
      <li><strong>Werkzeug mitdenken:</strong> Der versetzte Werkzeugweg liegt <em>außen</em> an jeder Außenkontur um einen halben Werkzeugradius, die Stege ragen noch etwas weiter hinaus; sind Margin und Gap zu klein, kann der Weg über den Blechrand laufen oder ein Nachbarteil berühren.</li>
      <li><strong>Drehung bevorzugen:</strong> „Allow 90° rotation“ aktiv zu lassen spart bei langen, schmalen Teilen fast immer Material.</li>
      <li><strong>Ein Teil pro Lauf:</strong> Verschachtelt wird immer das aktuell geladene Teil. Für gemischte Teile einzeln verschachteln/exportieren oder eine DXF mit allen Teilen verwenden.</li>
      <li><strong>Auf die Ausnutzung achten:</strong> Bei Kleinserien ist ein niedriger Wert in Ordnung; für Serien andere Blechmaße ausprobieren.</li>
    </ul>

    <h2 id="workflow">4. Verschachtelt fräsen in vier Schritten</h2>
    <ol class="steps">
      <li>Teil öffnen bzw. laden und im Register <strong>Inspector → CAM</strong> eine Voreinstellung wählen.</li>
      <li>Auf <strong>Nest…</strong> klicken, Blechmaße, Rand, Abstand und Kopien eingeben, <strong>OK</strong>.</li>
      <li>Auf <strong>Export G-code…</strong> klicken und <code>nested.nc</code> speichern.</li>
      <li>Auf <strong>Simulate G-code…</strong> klicken, <code>nested.nc</code> öffnen und vor dem Fräsen prüfen.</li>
    </ol>

    <h2 id="next">5. Nächste Schritte</h2>
    <ul class="checks">
      <li>Was in der <code>.nc</code>-Datei steht: siehe <a href="export.html">G-Code exportieren</a>.</li>
      <li>Das verschachtelte Programm prüfen: siehe <a href="simulate.html">Simulation &amp; Prüfung</a>.</li>
    </ul>
    """,
}

CHAPTERS["export"] = {
    "title": "G-Code exportieren",
    "summary": "Aktuelles Teil oder Verschachtelung als GRBL-kompatible .nc-Datei speichern, verstehen was darin steht und welche Prüfungen vor dem Fräsen Pflicht sind.",
    "lead": "Mit dem Export wird aus der Zeichnung ein Maschinenprogramm. Dieses Kapitel erklärt, wie du die .nc-Datei speicherst, was der erzeugte G-Code enthält und welche Kontrollen vor dem Senden an die Fräse unbedingt nötig sind.",
    "body": """
    <h2 id="export">1. Schritt für Schritt exportieren</h2>
    <ol class="steps">
      <li>Prüfe, ob Teil, Verschachtelung und CAM-Parameter so sind, wie du sie willst – beim Export wird der Werkzeugweg immer mit den aktuellen Werten neu erzeugt.</li>
      <li>Klicke auf <strong>Export G-code…</strong> – an jedem der drei Orte: Werkzeugleiste, burgunderfarbene Schaltfläche unten im CAM-Register oder <strong>File → Export G-code…</strong> (<kbd>⌘S</kbd>).</li>
      <li>Wähle Ordner und Dateinamen im Speichern-Dialog. Der Standardname kommt von der Zeichnung: <code>quad_plate.dxf</code> schlägt <code>quad_plate.nc</code> vor; das Demo-Teil <code>demo_plate.nc</code>; eine Verschachtelung <code>nested.nc</code>.</li>
      <li>Auf Speichern klicken. Die Statuszeile zeigt <code>Saved /Pfad/Dateiname.nc</code>; bricht du den Dialog ab, wird nichts geschrieben.</li>
    </ol>

    <h2 id="format">2. Was in der Datei steht</h2>
    <p>Die Ausgabe ist reiner Text-G-Code im GRBL-Dialekt und lässt sich mit jedem Texteditor öffnen. Am Anfang stehen Kommentare mit den Prozessdaten, danach das eigentliche Programm:</p>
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
        <thead><tr><th>Code</th><th>Bedeutung in FarisCAM-Dateien</th></tr></thead>
        <tbody>
          <tr><td><code>%</code></td><td>Programm-Start/-Ende (GRBL akzeptiert und ignoriert es).</td></tr>
          <tr><td><code>( … )</code></td><td>Kommentar: App-Name, Dateiname, Werkzeugdurchmesser, Tiefe, Vorschub und Stegdaten zum schnellen Nachschauen.</td></tr>
          <tr><td><code>G21</code> / <code>G90</code> / <code>G17</code> / <code>G94</code></td><td>Millimeter, Absolutkoordinaten, XY-Ebene, Vorschub pro Minute.</td></tr>
          <tr><td><code>M3 S12000</code></td><td>Spindel im Uhrzeigersinn mit der eingestellten Drehzahl.</td></tr>
          <tr><td><code>G0 Z5.000</code> / <code>G0 X… Y… Z…</code></td><td>Eilgänge auf Sicherheits-Z: zwischen Konturen und zum Start des nächsten Features.</td></tr>
          <tr><td><code>G1 Z… F…</code></td><td>Senkrechtes Eintauchen ins Material mit Plunge-Geschwindigkeit.</td></tr>
          <tr><td><code>G1 X… Y…</code></td><td>Gerader Schnitt mit Feed-Geschwindigkeit (F wird weggelassen, wenn unverändert).</td></tr>
          <tr><td><code>M5</code> / <code>M30</code></td><td>Spindel aus, Programmende.</td></tr>
        </tbody>
      </table>
    </div>
    <p>FarisCAM gibt gerade <code>G0</code>-/<code>G1</code>-Bewegungen und angepasste <code>G2</code>/<code>G3</code>-Bögen aus; modale Befehle werden bewusst weggelassen, damit die Datei kompakt bleibt, Koordinaten werden auf 0,001 mm gerundet. Bei mehr als einem Werkzeug erhält jedes Werkzeug einen eigenen Abschnitt nach einer M0-Pause (oder Tn M6). Die Datei <code>examples/quad_plate_cf3.nc</code> im Repository wurde so mit der Voreinstellung „Carbon fibre 3 mm · ⌀3“ aus <code>examples/quad_plate.dxf</code> erzeugt.</p>

    <h2 id="safety">3. Vor dem Fräsen</h2>
    <div class="warn">
      <span class="tag">Achtung</span>Bevor du die Datei an die Maschine sendest, sieh dir immer die Werkzeugweg-Vorschau an und lasse <strong>Simulate G-code…</strong> über die exportierte Datei laufen. Werkzeugdurchmesser, Schnitttiefe und Stege müssen zu Blech und Fräser passen. Verlasse dich nie darauf, dass der Export ohne Fehler durchlief – ein erfolgreicher Export heißt nur, dass sich G-Code schreiben ließ, nicht dass der Fräser die Belastung aushält.
    </div>
    <ul class="checks">
      <li><strong>Werkzeug und Tiefe:</strong> Die Werte in den Kopfkommentaren müssen zu dem im Spannfutter steckenden Fräser und der Blechdicke passen.</li>
      <li><strong>Nullpunkt:</strong> G-Code-Koordinaten beziehen sich auf den Werkstück-Nullpunkt der Maschine (X0 Y0 Z0 = Blechoberseite). Setze den Nullpunkt vorher im Register Machine.</li>
      <li><strong>Stege:</strong> Beim Durchschnitt einige Stege stehen lassen, damit das Teil in der letzten Lage nicht wegspringt.</li>
      <li><strong>Simulation:</strong> „✓ No issues“ bestätigen und die Wiedergabe auf unerwartete Eilgänge oder Leerschnitte prüfen.</li>
    </ul>

    <h2 id="posts">4. Postprozessoren &amp; Exportprüfung</h2>
    <p>Am unteren Ende des CAM-Bereichs wählt <strong>Post-processor</strong> den G-Code-Dialekt:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Postprozessor</th><th>Kopf / Fuß</th><th>Werkzeugwechsel</th></tr></thead>
        <tbody>
          <tr><td>GRBL 1.1 / FluidNC (Standard)</td><td><code>%</code>, G21 G90 G17 G94, M5 M30, <code>%</code></td><td>M5, Kommentar, <code>M0</code>-Pause für manuellen Wechsel — oder <strong>Emit Tn M6 tool change</strong> anhaken für <code>Tn M6</code></td></tr>
          <tr><td>LinuxCNC</td><td><code>%</code>, G21 G90 G17 G94 G40 G49 G80 G54, M2, <code>%</code></td><td><code>Tn M6</code> vor jedem Werkzeugabschnitt</td></tr>
          <tr><td>Fanuc</td><td><code>%</code>, <code>O1234 (FARISCAM)</code>, G21 G17 G40 G49 G80 G90 G94, G91 G28 Z0. / G90, M30, <code>%</code></td><td><code>Tn M6</code> + <code>G43 Hn</code> vor jedem Werkzeugabschnitt</td></tr>
        </tbody>
      </table>
    </div>
    <p>Bei <strong>Fanuc</strong> erscheint das Feld <strong>Program number (O)</strong> (1 – 9999, Standard 1000). Bei mehr als einem Werkzeug wird das Programm in aufsteigender Werkzeugnummer in Abschnitte geteilt; Ein-Werkzeug-Programme enthalten keine Wechselzeilen.</p>
    <p>Jeder Export durchläuft ein Lint: Die Statuszeile zeigt <code>Saved …</code> bei Sauberkeit oder <code>Exported file.nc with N check issue(s): …</code> mit dem ersten Problem. Geprüft werden von GRBL nicht unterstützte Befehle (G41/G42, G43/G44, G81/G83, M6, freie T-Wörter, G18/G19, unbekannte G-Codes) sowie die Invarianten jedes Dialekts (%-Start/Ende, O-Nummer, G40 G49 G80, G28, Tn M6, M2/M30).</p>

    <h2 id="projects">5. Projektdateien</h2>
    <p>Mit <strong>File → Save project…</strong> (<kbd>⌘⇧S</kbd>) speichern Sie alles in einer einzigen <code>.fariscam</code>-JSON-Datei, mit <strong>File → Open project…</strong> (<kbd>⌘⇧O</kbd>) öffnen Sie sie später wieder. <strong>File → Recent projects</strong> listet die letzten acht gespeicherten oder geöffneten Projektdateien.</p>
    <ul class="checks">
      <li><strong>Gespeichert wird:</strong> die Zeichnungsquelle (Pfad der DXF-Datei oder das eingebaute Beispielteil), alle CAM-Parameter, Werkzeugtabelle und Werkzeugzuordnung, Vorrichtungen und Postprozessor-Optionen.</li>
      <li><strong>DXF-Projekte:</strong> Der DXF-Pfad wird absolut gespeichert; wurde die Datei verschoben oder gelöscht, warnt FarisCAM beim Öffnen, statt die falsche Zeichnung zu laden.</li>
      <li><strong>Simulatorzustand:</strong> Ein geladenes G-Code-Programm gehört nicht zum Projekt; nach dem Öffnen sind Sie wieder in der Live-Werkzeugwegvorschau.</li>
    </ul>

    <h2 id="regen">6. Was tun, wenn du danach etwas änderst</h2>
    <p>Wenn im Simulator ein Programm geladen ist, wird die Live-Vorschau des Werkzeugwegs abgeschaltet. Ändern des Teils, Auswahl einer Voreinstellung oder Bearbeiten eines CAM-Parameters löscht das Simulatorprogramm und kehrt zur grünen Live-Vorschau zurück. Exportieren Sie nach jeder Änderung einfach erneut, oder speichern Sie das ganze Setup als Projektdatei (siehe „Projektdateien“ oben), um es später wieder zu öffnen.</p>

    <h2 id="next">7. Nächste Schritte</h2>
    <ul class="checks">
      <li>Exportiertes Programm im Detail prüfen: siehe <a href="simulate.html">Simulation &amp; Prüfung</a>.</li>
      <li>An den Controller senden: siehe <a href="machine.html">GRBL-/FluidNC-Steuerung</a>.</li>
      <li>Beispieldateien liegen im Ordner <code>examples/</code> des Repositorys.</li>
    </ul>
    """,
}

CHAPTERS["simulate"] = {
    "title": "Simulation & Prüfung",
    "summary": ".nc-Datei laden, mit der Simulationsleiste abspielen und die automatischen Prüfungen zu Soft-Limits, Eilgang-Kollision, Tiefe und Leerschnitt verstehen.",
    "lead": "Der Simulator ist dein Sicherheitsnetz: Er spielt jede G-Code-Datei vor der Maschine ab. Dieses Kapitel zeigt, wie du ein Programm lädst, wie die Wiedergabesteuerung funktioniert und was jede automatische Prüfung bedeutet.",
    "body": """
    <h2 id="open">1. Programm laden</h2>
    <p>Klicke in der Werkzeugleiste auf <strong>Simulate G-code…</strong> oder <strong>File → Simulate G-code…</strong> und wähle eine <code>.nc</code>- bzw. <code>.gcode</code>-Datei – für den ersten Test eignet sich <code>examples/quad_plate_cf3.nc</code> aus dem Repository oder die gerade exportierte Datei. Nach dem Laden:</p>
    <ul class="checks">
      <li>Die Statuszeile meldet <code>Loaded quad_plate_cf3.nc: 1645 moves, 0 issue(s)</code>.</li>
      <li>Die Zeichenfläche zeigt den Programmweg, der Werkzeugmarker steht am Start; das Kontrollkästchen für die Live-Vorschau wird automatisch abgeschaltet.</li>
      <li>Die Simulationsleiste unten wird aktiv: zuvor ausgegraute Schaltflächen, Fortschrittsbalken und Geschwindigkeitsauswahl stehen zur Verfügung.</li>
      <li>Das Prüfergebnis erscheint unter der Wiedergabeleiste.</li>
    </ul>

    <h2 id="controls">2. Wiedergabesteuerung</h2>
    <figure class="shot">
      <img src="{{P}}images/simulation.png" alt="FarisCAM-Simulationsleiste bei 42 % von quad_plate_cf3.nc">
      <figcaption><b>Abb. 7-1</b>　Simulation bei 42 %: bereits gefahrene Wege leuchten, kommende sind gedimmt, der elfenbeinfarbene Marker folgt dem Werkzeug, die Prüfzeile meldet keine Probleme</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Steuerung</th><th>Funktion</th></tr></thead>
        <tbody>
          <tr><td>⏮ Restart</td><td>Zurück an den Programmanfang; Werkzeugmarker und Zeit auf null.</td></tr>
          <tr><td>▶ Play / Pause</td><td>Wiedergabe starten/anhalten; das Symbol wechselt zwischen ▶ und ⏸. Am Programmende bleibt das Werkzeug auf der letzten Bewegung stehen.</td></tr>
          <tr><td>⏭ Next move</td><td>Genau eine G-Code-Bewegung (Eilgang oder Schnitt) weiter – für genaue Kontrolle.</td></tr>
          <tr><td>Fortschrittsbalken</td><td>Ziehen oder klicken springt an jede Stelle des Programms; die Zeichenfläche zeigt synchron die Werkzeugposition.</td></tr>
          <tr><td>Zeitanzeige</td><td>Vergangene / geschätzte Gesamtzeit (<code>m:ss</code>), z. B. <code>2:10 / 5:11</code>.</td></tr>
          <tr><td>Z-Anzeige</td><td>Aktuelle Werkzeughöhe, z. B. <code>Z: -1.00</code> – praktisch zum Prüfen der Lagen.</td></tr>
          <tr><td>Geschwindigkeit</td><td>Wiedergabetempo: 1×, 5×, 10×, 25× (Standard), 100× oder 300×. Die Wiedergabezeit wird aus Vorschub und Eintauchgeschwindigkeit der Datei geschätzt.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Auf der Zeichenfläche sind bereits gefahrene Schnitte minzgrün, kommende Wege gedimmt, Eilgänge grau gestrichelt; das elfenbeinfarbene Kreuz markiert die aktuelle Werkzeugposition.</p>

    <h2 id="checks">3. Automatische Prüfung</h2>
    <p>Beim Laden jeder Datei vergleicht FarisCAM das Programm mit dem aktuell gezeigten Teil und der aktuellen CAM-Schnitttiefe. Ergebnisse erscheinen mit Symbol und G-Code-Zeilennummer in der Leiste:</p>
    <figure class="shot">
      <img src="{{P}}images/simulation-issues.png" alt="FarisCAM-Simulator meldet 3 Probleme">
      <figcaption><b>Abb. 7-2</b>　Ein absichtlich fehlerhaftes Testprogramm: Die Leiste listet Fehler (✖) und Hinweise (ℹ) mit Zeilennummern</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Symbol / Stufe</th><th>Meldung (englische Oberfläche)</th><th>Bedeutung und Behandlung</th></tr></thead>
        <tbody>
          <tr><td>✖ error</td><td>exceeds soft limits</td><td>Eine Bewegung überschreitet die sicheren Soft-Limits des Simulators (X oder Y über ±300 mm, Z außerhalb −50 … 100 mm). Programm-Nullpunkt und Blechmaße prüfen; Programm ggf. anpassen.</td></tr>
          <tr><td>✖ error</td><td>rapid move below material top crosses the workpiece</td><td>Ein G0-Eilgang mit negativem Z durchquert das aktuelle Teil – der Fräser würde ins Material fahren. Werkzeugweg korrigieren / Safe Z erhöhen / Programm prüfen.</td></tr>
          <tr><td>✖ error</td><td>rapid XY move below Z0</td><td>Ohne geladenes Teil meldet ein G0-Eilgang mit negativem Z diese Meldung; mit geladenem Teil erscheint stattdessen die vorige.</td></tr>
          <tr><td>⚠ warning</td><td>cuts below plate bottom (Z &lt; −3)</td><td>Die Schnitttiefe im Programm übersteigt <strong>Cut depth</strong> im aktuellen CAM (hier 3 mm). Meist wurde das Programm mit einer anderen Voreinstellung erzeugt: vor dem Laden passende Voreinstellung auswählen.</td></tr>
          <tr><td>ℹ hint</td><td>N cutting move(s) above the plate top (Z ≥ 0) cut air</td><td>Eine oder mehrere G1-Bewegungen fahren bei Z0 oder höher und schneiden nicht ins Material. Unschädlich, aber Zeitverschwendung – Werkzeugweg bzw. Programm prüfen.</td></tr>
          <tr><td>⚠ warning</td><td>Parser-Warnungen (nicht unterstützter M-Code ignoriert, nicht unterstützter G-Code ignoriert, Ebenenwahl, G93, ungültiger Bogen, kein Vorschub, keine Spindeldrehzahl)</td><td>Zeilen, die der Simulator nicht wie erwartet auslegen kann; anhand der gemeldeten Zeilennummer prüfen.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Angezeigt werden höchstens 4 Zeilen gleichzeitig, bei mehr folgt <code>… and N more</code>. Ist das Programm einwandfrei, erscheint z. B. <code>✓ No issues · 1645 moves · cut 1358 mm / travel 155 mm</code>; <em>cut</em> ist die gesamte Schnittlänge, <em>travel</em> die gesamte Leerfahrt – nützlich für Laufzeit- und Verschleißschätzung.</p>

    <h2 id="extra">4. Vorrichtungen, Prozesshinweise &amp; GRBL-Lint</h2>
    <ul class="checks">
      <li><strong>Kollisionen mit Vorrichtungen:</strong> Sind im CAM-Bereich Vorrichtungen definiert, wird jede Schneidbewegung, die unter die Höhe einer Vorrichtung und in ihr um den Werkzeugradius erweitertes Rechteck taucht, an der ersten betroffenen Zeile als Fehler „collides with fixture #N (height H mm)“ gemeldet.</li>
      <li><strong>Prozessprobleme:</strong> Ausspannlängen- und Zerspanungslastprobleme aus dem CAM-Bereich werden zusammen mit den Programmprüfungen aufgeführt; sie haben keine Zeilennummer, weil sie die Prozesseinstellungen betreffen, nicht eine G-Code-Zeile.</li>
      <li><strong>GRBL-Lint:</strong> Befehle, die GRBL 1.1 nicht ausführen kann — G41/G42 Werkzeugradiuskorrektur, G43/G44 Werkzeuglängskorrektur, G73/G81/G82/G83/G98/G99 Festzyklen, M6 / T Werkzeugwechsel, G18/G19 Ebenenwahl, G93 Zeitumkehr und unbekannte G-Codes — werden mit Zeilennummer als Warnung gemeldet; G40, G43.1, G49, G54–G59, G61, G80, G91.1 und G94 werden stillschweigend akzeptiert.</li>
    </ul>

    <h2 id="issues">5. Prüfergebnisse verstehen und beheben</h2>
    <ol class="steps">
      <li><strong>Kontext muss passen.</strong> Geprüft wird gegen das auf der Zeichenfläche gezeigte Teil und die aktuelle CAM-Tiefe. Lade vor dem Simulieren dieselbe DXF (oder Demo part) und dieselbe Voreinstellung, mit der du exportiert hast.</li>
      <li><strong>Zuerst ✖-Fehler.</strong> Jeder Fehler bedeutet Grenzüberschreitung oder Kollision; mit vorsichtigeren Parametern neu erzeugen oder die gemeldete Zeile prüfen.</li>
      <li><strong>Dann ⚠-Warnungen.</strong> „cuts below plate bottom“ verschwindet meist nach Wahl der richtigen Voreinstellung; Parser-Warnungen deuten auf von Hand geänderte oder fremde Dateien hin.</li>
      <li><strong>Hinweise und Zahlen nutzen.</strong> Leerschnitt-Hinweis sowie Schnitt- und Leerfahrtlänge zeigen, ob der Job effizient ist und ob etwas ungeschnitten bleibt.</li>
      <li><strong>Einmal komplett abspielen.</strong> Mit 25× oder 100× laufen lassen und die Reihenfolge beobachten: erst Bohrungen, dann Außenkontur mit Stegen – genau wie die Maschine.</li>
    </ol>

    <h2 id="next">6. Nächste Schritte</h2>
    <ul class="checks">
      <li>Geprüfte Datei an die Maschine senden: siehe <a href="machine.html">GRBL-/FluidNC-Steuerung</a>.</li>
      <li>Werkzeugweg oder Exporteinstellungen ändern? Siehe <a href="toolpath.html">Werkzeugwege &amp; Voreinstellungen</a> und <a href="export.html">G-Code exportieren</a>.</li>
      <li>Eine Prüfmeldung unklar? Siehe <a href="faq.html">Häufige Fragen &amp; Fehlerbehebung</a>.</li>
    </ul>
    """,
}

CHAPTERS["machine"] = {
    "title": "GRBL-/FluidNC-Steuerung",
    "summary": "GRBL-/FluidNC-Controller über USB-Serie verbinden, Jobs mit Live-Status und Fortschritt streamen und Pause, Referenzfahrt, Nullung, E-STOP und Entsperren nutzen.",
    "lead": "Mit einer GRBL- oder FluidNC-Fräse kannst du im Register Machine Jobs direkt aus FarisCAM senden – ohne zusätzliche Sender-Software. Dieses Kapitel zeigt Verbindung, Job-Übertragung, jede Schaltfläche und die Sicherheitsregeln für echte Maschinen.",
    "body": """
    <div class="warn">
      <span class="tag">Sicherheit zuerst</span>Eine CNC-Fräse ist keine Spielerei: falscher Nullpunkt, lockerer Aufspannung oder falsche Werkzeuglänge können Fräser, Werkstück oder Maschine beschädigen. Erst simulieren, dann in der Luft laufen lassen, erst dann schneiden; den physischen Not-Aus griffbereit halten und Jobs nie unbeaufsichtigt lassen. Die Schaltfläche E-STOP in der Software sendet einen Software-Reset und ersetzt keinen Hardware-Not-Aus.
    </div>

    <h2 id="connect">1. Controller verbinden</h2>
    <ol class="steps">
      <li>Verbinde das Controller-Board (GRBL 1.1 oder FluidNC) per USB-Datenkabel mit dem Mac und schalte die Maschine ein.</li>
      <li>Öffne den Inspektor rechts und klicke auf das Register <strong>Machine</strong>.</li>
      <li>Wähle den Controller in der <strong>Port-Auswahlliste</strong> (z. B. <code>/dev/cu.usbserial-…</code>). Ist die Liste leer, steht dort „(no serial ports found)“: Kabel prüfen, die Schaltfläche <strong>⟳</strong> zum Aktualisieren klicken, andere serielle Programme schließen (Arduino IDE, Candle …) oder anderes Datenkabel / direkten USB-Anschluss testen.</li>
      <li><strong>Baudrate</strong> wählen: 115200 ist GRBL-Standard und passt zu den meisten Boards; FluidNC nutzt meist ebenfalls 115200. Alternativen: 250000, 230400, 57600.</li>
      <li>Auf <strong>Connect</strong> klicken. Die Schaltfläche wird zu „Disconnect“, die Anzeigen aktualisieren sich: <strong>State</strong> (Idle / Run / Hold / Alarm …), <strong>Position</strong> (X, Y, Z) und <strong>Feed / S</strong> (Vorschub und Spindeldrehzahl live).</li>
    </ol>
    <p>Direkt nach dem Verbinden sendet FarisCAM <code>$I</code> und <code>$$</code>. Firmware-Version und echter Verfahrweg (<code>$130</code> X, <code>$131</code> Y, <code>$132</code> Z) erscheinen in der Zeile <strong>Controller</strong>; solange die Verbindung besteht, nutzt die Soft-Limit-Prüfung des Simulators diese echten Werte statt der Standard-300 mm.</p>
    <figure class="shot">
      <img src="{{P}}images/machine-panel.png" alt="Register Machine im FarisCAM-Inspektor">
      <figcaption><b>Abb. 8-1</b>　Machine-Register: Portauswahl und Aktualisieren, Baudrate und Connect, Live-Werte, Job-Fortschritt sowie Ausführen, Referenzfahrt, Nullung, E-STOP usw.</figcaption>
    </figure>
    <p>Vor dem Verbinden sind alle Befehlsschaltflächen außer Connect ausgegraut. Während ein Job läuft, stehen nur Pause, Resume und E-STOP zur Verfügung.</p>

    <h2 id="run">2. Programm senden</h2>
    <ol class="steps">
      <li>Zuerst den Controller verbinden (siehe oben).</li>
      <li>Auf <strong>Run G-code on machine…</strong> klicken (oder <strong>File → Run G-code on machine…</strong>) und die exportierte, im Simulator geprüfte <code>.nc</code>-Datei wählen.</li>
      <li>Der Job wird Zeile für Zeile mit GRBLs Zeichenzähl-Flusskontrolle gesendet, sodass der Puffer des Controllers nie überläuft. Der Balken läuft, die Beschriftung zeigt z. B. <code>Sending… 240 / 1658 lines</code>.</li>
      <li>Nach Bestätigung der letzten Zeile erscheint <code>Done ✓ (N lines)</code>; meldet der Controller einen Fehler, steht dort <code>Error ✖ — press E-STOP, then Unlock $X</code>.</li>
    </ol>
    <p>Wurde ein Job durch einen Alarm gestoppt: <strong>E-STOP</strong> (Software-Reset) drücken, Ursache beheben, dann <strong>Unlock $X</strong> zum Aufheben des Alarms und erneut starten.</p>

    <h2 id="controls">3. Die Steuerungsschaltflächen</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Schaltfläche (englische Oberfläche)</th><th>G-Code / Aktion</th><th>Verfügbar, wenn …</th></tr></thead>
        <tbody>
          <tr><td>Connect / Disconnect</td><td>Seriellen Port öffnen / schließen, Statusabfrage starten / stoppen.</td><td>immer (nach Portauswahl).</td></tr>
          <tr><td>Run G-code on machine…</td><td>Eine <code>.nc</code>-/<code>.gcode</code>-Datei wählen und an den Controller senden.</td><td>verbunden und kein Job läuft.</td></tr>
          <tr><td>Pause</td><td>Vorschubhalt (<code>!</code>) – Bewegung anhalten und Position halten.</td><td>verbunden (während eines Jobs).</td></tr>
          <tr><td>Resume</td><td>Zyklusstart (<code>~</code>) – von der Pause aus fortsetzen.</td><td>verbunden (während eines Jobs).</td></tr>
          <tr><td>$H Home</td><td>Referenzfahrt ausführen, Endschalter suchen.</td><td>verbunden und kein Job läuft.</td></tr>
          <tr><td>Zero XY</td><td><code>G10 L20 P1 X0 Y0</code> – aktuelle X/Y-Position als Werkstück-Nullpunkt setzen.</td><td>verbunden und kein Job läuft.</td></tr>
          <tr><td>Zero Z</td><td><code>G10 L20 P1 Z0</code> – aktuelle Z-Position als Werkstück-Nullpunkt setzen (Blechoberseite).</td><td>verbunden und kein Job läuft.</td></tr>
          <tr><td>E-STOP</td><td>Software-Reset (Ctrl-X) – Bewegung sofort abbrechen, GRBL geht in den Reset-Zustand.</td><td>verbunden.</td></tr>
          <tr><td>Unlock $X</td><td>GRBL-Alarmsperre aufheben, nachdem die Maschine als sicher bestätigt wurde.</td><td>verbunden und kein Job läuft.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="flow">4. Checkliste für den ersten Maschinenlauf</h2>
    <ol class="steps">
      <li>Die <code>.nc</code>-Datei in FarisCAM simulieren und sicherstellen, dass keine ✖-Fehler vorliegen.</li>
      <li>Blech fest aufspannen, den richtigen Fräser einsetzen und sicheren Sitz prüfen.</li>
      <li>Maschine einschalten, im Machine-Register verbinden und <strong>$H Home</strong> ausführen (bei Maschinen mit Endschaltern; sonst von Hand an eine sichere Position fahren).</li>
      <li>Zum gewünschten Werkstück-Nullpunkt fahren und <strong>Zero XY</strong> drücken; die Fräserspitze die Blechoberseite leicht berühren lassen und <strong>Zero Z</strong> drücken.</li>
      <li><strong>Probelauf in der Luft</strong> machen (Werkzeug hoch oder ohne Material): mit <strong>Run G-code on machine…</strong> starten, Hand am E-STOP, und prüfen, ob der Fräser den Konturen folgt und nach Safe Z zurückkehrt.</li>
      <li>Mit dem echten Schnitt beginnen, die ersten Lagen und die Absaugung beobachten; bei ungewohntem Geräusch oder Bild sofort <strong>Pause</strong>.</li>
      <li>Am Ende Spindel aus (M5), Werkzeug hebt ab; Teil entnehmen und Stege entfernen.</li>
    </ol>

    <h2 id="safety">5. Sicherheit und Grenzen</h2>
    <ul class="checks">
      <li>E-STOP ist ein <strong>Software-Reset</strong>; wirklich sicher stoppt nur der physische Not-Aus, der die Motorversorgung trennt.</li>
      <li>Die Soft-Limit-Prüfung läuft in FarisCAM beim Simulieren auf dem Mac – die eigenen Grenzen des Controllers werden nicht geprüft; Verfahrgrenzen bitte auch in GRBL / FluidNC konfigurieren.</li>
      <li>FarisCAM öffnet den seriellen Port nur beim Klick auf Connect und gibt ihn beim Schließen des Fensters oder Klick auf Disconnect frei.</li>
      <li>Für Simulation und Maschinenlauf dieselbe FarisCAM-Version und dieselben Einstellungen verwenden; nach Parameteränderungen neu exportieren und neu simulieren.</li>
    </ul>

    <h2 id="next">6. Nächste Schritte</h2>
    <ul class="checks">
      <li>Sprache oder Erscheinungsbild wechseln: siehe <a href="appearance.html">Erscheinungsbild, Sprache &amp; Kürzel</a>.</li>
      <li>Verbindung klappt nicht oder Job fehlgeschlagen? Siehe <a href="faq.html">Häufige Fragen &amp; Fehlerbehebung</a>.</li>
    </ul>
    """,
}

CHAPTERS["appearance"] = {
    "title": "Erscheinungsbild, Sprache & Kürzel",
    "summary": "Helles/dunkles Erscheinungsbild nach macOS, sechs Oberflächensprachen (Arabisch von rechts nach links), alle Tastatur- und Mauskürzel sowie das Info-Fenster.",
    "lead": "FarisCAM soll sich wie eine echte Mac-App anfühlen. Dieses Kapitel zeigt helles und dunkles Erscheinungsbild, die sechs Oberflächensprachen und die Tastatur- und Mauskürzel, die schneller machen.",
    "body": """
    <h2 id="theme">1. Helles & dunkles Erscheinungsbild</h2>
    <p>FarisCAM folgt automatisch dem macOS-Erscheinungsbild: In Systemeinstellungen → Erscheinungsbild zwischen Hell und Dunkel wechseln, und die App aktualisiert sich sofort – hell mit cremefarbenem Grund, burgunderfarbenen Akzenten und goldenen Details; dunkel mit tief anthrazitfarbenem Grund und derselben edlen Palette. Die Zeichenfläche bleibt in beiden Fällen dunkel, damit Konturen und Werkzeugwege gut erkennbar bleiben.</p>
    <figure class="shot">
      <img src="{{P}}images/dark-theme.png" alt="FarisCAM im dunklen Erscheinungsbild">
      <figcaption><b>Abb. 9-1</b>　Dunkles Erscheinungsbild: dasselbe Demo-Teil und derselbe Werkzeugweg in dunkler Palette</figcaption>
    </figure>

    <h2 id="language">2. Sechs Oberflächensprachen</h2>
    <p>FarisCAM gibt es in sechs Oberflächensprachen: <strong>简体中文, English, العربية, Deutsch, Français, Español</strong>. Bei Arabisch stellt sich das gesamte Layout auf rechts nach links um.</p>
    <ul class="checks">
      <li><strong>Standard:</strong> Beim Start folgt FarisCAM der macOS-Systemsprache; ist sie keine der sechs unterstützten Sprachen, wird <strong>Englisch</strong> verwendet. Beim ersten Start erscheint kein Auswahldialog.</li>
      <li><strong>Jederzeit wechseln:</strong> <strong>View → Language → Deutsch</strong> (oder 简体中文 / English / العربية / Français / Español) wählen. Die gesamte Oberfläche – Werkzeugleiste, Menüs, Bereiche, Dialoge, Statusmeldungen und Simulations-Prüfungen – aktualisiert sich sofort.</li>
      <li><strong>Auswahl wird gemerkt:</strong> Die manuell gewählte Sprache wird in den Einstellungen gespeichert (Schlüssel <code>ui/language</code> in <code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code>) und beim nächsten Start gegenüber der Systemsprache bevorzugt.</li>
      <li><strong>Zurück zur Systemsprache:</strong> Soll FarisCAM wieder macOS folgen, die Einstellung <code>ui/language</code> im Terminal löschen (z. B. <code>defaults delete com.fariscam.FarisCAM ui/language</code>) und die App neu starten.</li>
    </ul>
    <p>Alle Screenshots in diesem Handbuch zeigen die englische Oberfläche; Layout und Bedienelemente sind in den anderen Sprachen identisch, nur die Texte übersetzt.</p>

    <h2 id="shortcuts">3. Tastatur- und Mauskürzel</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Kürzel</th><th>Aktion</th><th>Ort</th></tr></thead>
        <tbody>
          <tr><td><kbd>⌘O</kbd></td><td>Open DXF… – Zeichnung laden</td><td>Menü File / Werkzeugleiste</td></tr>
          <tr><td><kbd>⌘S</kbd></td><td>Export G-code… – aktuellen Werkzeugweg als <code>.nc</code> speichern</td><td>Menü File / Werkzeugleiste / CAM-Register</td></tr>
          <tr><td><kbd>F</kbd></td><td>Fit view – Teil oder geladenes Programm einpassen</td><td>Menü View / Werkzeugleiste</td></tr>
          <tr><td><kbd>⌘Q</kbd></td><td>FarisCAM beenden</td><td>Menü File</td></tr>
          <tr><td>Mausrad</td><td>Zeichenfläche vergrößern / verkleinern</td><td>Zeichenfläche</td></tr>
          <tr><td>Linke Taste + Ziehen</td><td>Zeichenfläche verschieben</td><td>Zeichenfläche</td></tr>
          <tr><td>Mauszeiger</td><td>Cursor-Koordinaten (mm) live unten rechts</td><td>Zeichenfläche → Statuszeile</td></tr>
          <tr><td>Klick auf Screenshot</td><td>Vergrößert in einer Lightbox (erneuter Klick oder <kbd>Esc</kbd> schließt)</td><td>dieses Handbuch</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="about">4. Über FarisCAM & Datenschutz</h2>
    <p><strong>Help → About FarisCAM</strong> zeigt App-Name und Version (<code>0.4.0</code>). FarisCAM läuft vollständig lokal: Ein serieller Port wird nur beim Klick auf Connect geöffnet, Daten werden nirgendwohin hochgeladen. Oberflächeneinstellungen liegen in <code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code>, eigene Voreinstellungen in <code>~/Library/Application Support/FarisCAM/presets.json</code>. DXF-Zeichnungen und exportierte G-Code-Dateien bleiben nur an den von dir gewählten Speicherorten.</p>

    <h2 id="next">5. Nächste Schritte</h2>
    <ul class="checks">
      <li>Problemlösung: siehe <a href="faq.html">Häufige Fragen &amp; Fehlerbehebung</a>.</li>
      <li>Zurück zum Überblick: siehe <a href="overview.html">Überblick &amp; Schnellstart</a>.</li>
    </ul>
    """,
}

CHAPTERS["faq"] = {
    "title": "Häufige Fragen & Fehlerbehebung",
    "summary": "Der komplette Workflow auf einer Seite, die Checkliste vor dem Fräsen und Lösungen für die häufigsten Probleme bei DXF, Werkzeugweg, Simulation, Maschine und Sprache.",
    "lead": "Dieses Kapitel sammelt die häufigsten Anfängerfragen: der komplette Workflow auf einer Seite, die Sicherheits-Checkliste vor dem Schnitt und eine Tabelle „Symptom → Ursache → Lösung“ zu DXF-Import, Werkzeugweg, Simulation, Maschinenverbindung und Sprache.",
    "body": """
    <h2 id="flow">1. Der komplette Workflow auf einen Blick</h2>
    <ol class="steps">
      <li><strong>Teil zeichnen</strong>: In CAD eine geschlossene 2D-Außenkontur und geschlossene Bohrungen zeichnen und DXF exportieren (Einheit setzen, Geometrie im Modellbereich).</li>
      <li>In FarisCAM <strong>Open DXF…</strong> (<kbd>⌘O</kbd>), dann in der Statuszeile Maße und Konturanzahl prüfen (<code>outer / holes / islands / open</code>).</li>
      <li>Unter <strong>Inspector → CAM</strong> eine <strong>Voreinstellung wählen</strong> (z. B. „Carbon fibre 3 mm · ⌀3“) und Werkzeugdurchmesser, Tiefe, Zustellung, Vorschub, Spindel und Stege anpassen.</li>
      <li><strong>Optional – Nest…:</strong> Blech mit Maßen, Rand, Abstand und Kopien füllen.</li>
      <li><strong>Export G-code…</strong> (<kbd>⌘S</kbd>) speichert die <code>.nc</code>-Datei.</li>
      <li><strong>Simulate G-code…</strong>: exportierte Datei öffnen, abspielen und alle ✖-Fehler beheben.</li>
      <li><strong>Optional – Machine-Register:</strong> per USB verbinden, Nullpunkt setzen (Zero XY / Zero Z), mit <strong>Run G-code on machine…</strong> die geprüfte Datei wählen.</li>
    </ol>
    <div class="tip">
      <span class="tag">Tipp</span>Für die Schritte 1–6 genügt ein Mac; nur Schritt 7 braucht eine GRBL-/FluidNC-Fräse.
    </div>

    <h2 id="checklist">2. Checkliste vor dem Fräsen</h2>
    <ul class="checks">
      <li>Der Werkzeugdurchmesser in FarisCAM entspricht dem tatsächlich eingesetzten Fräser.</li>
      <li>Beim Durchschnitt ist Cut depth = Blechdicke; Stege sind aktiv (4 Stück, 6–8 mm breit ist ein guter Standard) und dünner als das Blech.</li>
      <li>Zustellung, Vorschub und Eintauchgeschwindigkeit passen zum Material (die integrierten Voreinstellungen sind gute Ausgangspunkte).</li>
      <li>Bei Verschachtelung: Margin und Gap reichen für Werkzeugradius und nach außen ragende Stege.</li>
      <li>Die Simulation meldet „✓ No issues“ ohne unerwartete Leerschnitte.</li>
      <li>Maschine: Blech fest gespannt, Nullpunkt (Zero XY / Zero Z) auf der Blechoberseite, physischer Not-Aus in Reichweite, erster Probelauf in der Luft.</li>
    </ul>

    <h2 id="common">3. Häufige Fragen und Lösungen</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Symptom</th><th>Mögliche Ursache</th><th>Lösung</th></tr></thead>
        <tbody>
          <tr><td>Teilgröße nach dem Import falsch</td><td>DXF-Einheit nicht gesetzt oder falsch</td><td>In CAD Einheit setzen und neu exportieren; <code>W × H</code> in der Statuszeile mit den echten Maßen vergleichen.</td></tr>
          <tr><td>Meldung „No geometry“ oder leere Zeichenfläche</td><td>Zeichnung enthält nur ignorierte Entitäten oder Geometrie in Blöcken / Papierbereich / 3D</td><td>Geometrie in den Modellbereich holen, Blöcke auflösen, 2D-Entitäten LINE / LWPOLYLINE / CIRCLE / ARC / ELLIPSE / SPLINE verwenden.</td></tr>
          <tr><td>Kontur erscheint unter <code>open</code> statt Außenkontur / Bohrung</td><td>Lücken zwischen Polylinien oder Bögen</td><td>In CAD schließen (JOIN, CLOSE, Endpunkte fangen) und neu exportieren.</td></tr>
          <tr><td>„hole loop skipped: too small for ⌀X mm tool“</td><td>Bohrung kleiner als das Werkzeug</td><td>Fräser mit kleinerem Durchmesser wählen oder diese Bohrung nicht schneiden.</td></tr>
          <tr><td>Warnung „cuts below plate bottom (Z &lt; −…)“</td><td><strong>Cut depth</strong> in CAM ist kleiner als die Schnitttiefe im Programm</td><td>Vor „Simulate G-code…“ die beim Export verwendete Voreinstellung wählen (oder Cut depth auf Blechdicke setzen).</td></tr>
          <tr><td>Simulation meldet „exceeds soft limits“</td><td>X/Y außerhalb ±300 mm oder Z außerhalb des Bereichs</td><td>Position der CAD-Geometrie / Blechmaße der Verschachtelung prüfen; Programm in den Prüfbereich legen oder in den erwarteten Bereich holen.</td></tr>
          <tr><td>Machine-Register zeigt „(no serial ports found)“</td><td>Kabel, Treiber oder Port von anderem Programm belegt</td><td>USB-Datenkabel und direkten Port verwenden, andere Sender (Arduino IDE, Candle) beenden, neu einstecken, ⟳ klicken und neuen Port wählen.</td></tr>
          <tr><td>Job stoppt mit Fehler</td><td>Controller-Alarm (Endschalter, Reset, fehlerhafte Zeile)</td><td><strong>E-STOP</strong> (Software-Reset) drücken, Ursache beheben, <strong>Unlock $X</strong> drücken, Datei prüfen und neu starten.</td></tr>
          <tr><td>macOS blockiert das erste Öffnen</td><td>Ad-hoc-Signatur, nicht notarisiert</td><td><strong>Done</strong> klicken, <code>xattr -dr com.apple.quarantine /Applications/FarisCAM.app</code> ausführen, neu öffnen. Siehe <a href="install.html">Installation, Start &amp; Dateien</a>.</td></tr>
          <tr><td>Falsche Oberflächensprache</td><td>FarisCAM folgt der Systemsprache, bis du manuell wählst</td><td>Unter <strong>View → Language → Deutsch / English / …</strong> wählen; die Wahl wird gemerkt. Siehe <a href="appearance.html">Erscheinungsbild, Sprache &amp; Kürzel</a>.</td></tr>
          <tr><td>Voreinstellung lässt sich nicht löschen / Name nicht speichern</td><td>Integrierte Voreinstellungen sind geschützt; doppelte Namen werden abgelehnt</td><td>Nur mit <strong>Save…</strong> gespeicherte eigene Voreinstellungen lassen sich per ✕ löschen; bei Namenskonflikt mit integrierten Voreinstellungen anderen Namen wählen.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">4. Mehr erfahren</h2>
    <ul class="checks">
      <li>Projektseite und Download: <a href="https://github.com/Kboushi/fariscam" target="_blank" rel="noopener">github.com/Kboushi/fariscam</a>; neuestes DMG unter Releases.</li>
      <li>Kommandozeilen-Build und Symbol neu erzeugen: siehe <a href="install.html">Installation, Start &amp; Dateien</a>.</li>
      <li>Beispieldateien: <code>examples/quad_plate.dxf</code> und <code>examples/quad_plate_cf3.nc</code> im Repository.</li>
      <li>Noch nicht gelöst? Passendes Kapitel nachsehen: <a href="overview.html">Schnellstart</a>, <a href="dxf.html">DXF-Import</a>, <a href="toolpath.html">Werkzeugwege</a>, <a href="nest.html">Verschachtelung</a>, <a href="export.html">G-Code exportieren</a>, <a href="simulate.html">Simulation &amp; Prüfung</a>, <a href="machine.html">Maschinensteuerung</a>.</li>
    </ul>
    """,
}

import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from fariscam_docs_3d import CHAPTERS_3D
CHAPTERS["threed"] = CHAPTERS_3D['de']
