# FarisCAM

[English](README.md) | [简体中文](README.zh.md) | [العربية](README.ar.md) | **Deutsch** | [Français](README.fr.md) | [Español](README.es.md)

<img src="https://kboushi.github.io/fariscam/images/icon.png" width="120" alt="FarisCAM-Symbol">

FarisCAM ist eine Desktop-2D/3D-CAD-&-CAM-Anwendung für macOS zum CNC-Blechzuschnitt und 3D-Fräsen, entwickelt mit Python, PySide6, ezdxf, shapely und pyserial. Sie verwandelt eine DXF-Zeichnung — etwa eine Drohnenrahmenplatte aus Kohlefaser — in sauberen, GRBL-kompatiblen G-Code: Zeichnung importieren und anzeigen, Konturen klassifizieren, Werkzeugwege erzeugen, Teile auf einem Blech verschachteln, das Programm simulieren und es über die USB-Serienschnittstelle an einen GRBL-/FluidNC-Controller streamen. Die Oberfläche ist in sechs Sprachen verfügbar.

![FarisCAM-Hauptfenster](https://kboushi.github.io/fariscam/screenshot.png)

**Benutzerhandbuch:** [kboushi.github.io/fariscam](https://kboushi.github.io/fariscam/) ist eine Schritt-für-Schritt-Anleitung mit Screenshots, in allen sechs Sprachen.

## Funktionen

- **DXF-Import und Konturanalyse:** LINE-, CIRCLE-, ARC-, SPLINE- und LWPOLYLINE-Entitäten werden in Polylinien umgewandelt (Einheiten werden automatisch in Millimeter umgerechnet) und in Außenkonturen, Bohrungen, Inseln und offene Linien klassifiziert. Blöcke (INSERT) werden aufgelöst, Layer-Rollen erkannt (`POCKET*` = Tasche, `DRILL*` = Bohren, `DEFPOINTS`- und Konstruktionslayer ignoriert), und ein Importbericht zeigt je Layer die Anzahl geschlossener / offener / selbstschneidender Konturen, sodass Sie die zu importierenden Layer auswählen können. Selbstüberschneidungen werden repariert, kleine Lücken automatisch geschlossen und fehlende Einheiten ausdrücklich umgerechnet. Eine 90 × 70 mm große Quadrokopter-Platte ist als Demo enthalten.
- **Werkzeugweg-Engine:** Werkzeugradius-Kompensation mit shapely-Offsets, Gleichlauffräsen (Climb Milling), Tiefenzustellungen mit Step-down, senkrechtes oder rampenförmiges Eintauchen, tangentiales An- und Ausfahren, Haltestege (Tabs) an Außenkonturen, Taschenfräsen mit Inseln, Pendelbohren, Bohrungen zuerst und kürzeste Fahrwege zwischen den Features. Geschlossene Konturen werden innerhalb der Bogentoleranz auf G2/G3-Bögen abgebildet. Bohrungen, die kleiner als das Werkzeug sind, werden mit Warnung übersprungen.
- **G-Code-Export und Postprozessoren:** GRBL 1.1 / FluidNC, LinuxCNC und eine Fanuc-Teilmenge (Programmnummer O, %-Start/Ende, G40 G49 G80, G28-Referenzfahrt) mit modalem Vorschub und nur geänderten Wörtern pro Zeile. Mehrwerkzeug-Programme werden nach Werkzeug gruppiert und mit M0-Pause für den manuellen Werkzeugwechsel (oder `Tn M6` für Firmware-Makros) getrennt; jeder Export läuft automatisch durch ein Lint.
- **Werkzeugtabelle und Projektdateien:** Werkzeugtabelle (T1 im CAM-Register, ab T2: Durchmesser, Schneiden, Flach / Kugel / Bohrer, Schneidenlänge, Auskragung, Schaft-⌀ und ER-Spannzangenprofil ER11 / ER16 / ER20 / ER25 oder keins) mit eigenem Werkzeug für Durchgang, Tasche und Bohren; ‎.fariscam‎-Projektdateien speichern DXF oder Beispiel, Parameter, Werkzeuge, Fixturen und Postprozessor, dazu ein Menü für zuletzt geöffnete Projekte.
- **Blech-Verschachtelung:** Regal-basierte Verschachtelung auf beliebig großen Blechen mit Rand, Abstand, 90°-Drehung, Kopien und Ausnutzungsanzeige; nicht passende Teile werden gemeldet.
- **Prozess-Voreinstellungen:** Integrierte Voreinstellungen für 3 mm und 2 mm Kohlefaser, 3 mm Aluminium und 5 mm Acryl; eigene Voreinstellungen lassen sich speichern.
- **Simulator und Prüfungen:** Wiedergabe mit Abspielen, Pause, Einzelschritt, Scrubben, 1×–300× Geschwindigkeit und Live-Werkzeugmarker. Prüfungen melden Soft-Limit-Überschreitungen, Eilgänge durch das Werkstück, Schnitte unterhalb des Blechs, Schnitte in der Luft, Schneiden bei ausgeschalteter Spindel und Kollisionen mit rechteckigen Fixturen / Spannpratzen. Prozesshinweise prüfen Werkzeugauskragung und Zerspanungslast gegen das gewählte Material, und das GRBL-Lint meldet nicht unterstützte Befehle mit Zeilennummer.
- **3D-CAD-Modellierung:** eigener 3D-Arbeitsbereich (View → 3D Workspace, ⌘2) mit Feature-Stack-Modellierer auf einem 0,5-mm-Höhenfeld-Kern: Extrudieren, Tasche (blind oder durch), Zuschnitt auf Skizze, Rotation (Kuppel, Kegel, Zylinder, Kegelstumpf), lineare und runde Muster, Fase, Rundung und Schale, aus Rechteck-, Kreis-, Langloch- und Vieleck-Skizzen, mit Ein-/Ausblenden, Umsortieren, Rückgängig / Wiederholen, zwölf integrierten 3D-Beispielen und STL-/OBJ-Netzimport. Export als STL, STEP AP214, OBJ oder Schnitt-DXF; die 3D-Ansicht dreht, verschiebt, zoomt, schneidet bei beliebigem Z, misst Punkt zu Punkt und wechselt zwischen schattiert, Drahtmodell und durchscheinend.
- **3D-CAM:** sechs Strategien (2.5D-Ebenen, Schrupp-Waterline, Schrupp-parallel, Schlicht-parallel, Schlicht-Waterline, Schlicht-Projektion) mit Flach-, Kugel- und Torusfräsern, Scallop-gesteuertem automatischem Stepover, Schlichtzugabe und optionaler Rohteil-Oberkante. Die Materialabtrags-Simulation zeigt abgetragenes, verbliebenes und überschnittenes Volumen live; die 3D-Prüfungen ergänzen Eilgang durchs Rohteil, Schnitt unter der Unterkante, Überschnitt in die Modelloberfläche und eine Kollisionsprüfung der ganzen Werkzeugbaugruppe zu den 2D-Prüfungen: Schneide, Schaft und das Profil des gewählten ER-Spannzangenfutters (ER11 / ER16 / ER20 / ER25) werden gegen das Teil geprüft, und die Meldung nennt die kleinste kollisionsfreie Auskragung; in der 3D-Simulation wird der Halter gezeichnet. 3D-Modelle und CAM-Einstellungen werden in `.fariscam`-Projekten gespeichert.
- **GRBL-/FluidNC-Maschinensteuerung:** Verbindung über USB-Serie, Job-Streaming mit GRBL-1.1-Zeichenzähl-Flusskontrolle, Live-Anzeige von Maschinenstatus, Position, Vorschub und Fortschritt sowie Pause / Fortsetzen, Referenzfahrt ($H), XY- und Z-Nullung, E-STOP-Soft-Reset und Entriegeln ($X). Beim Verbinden liest sie den Controller aus ($I, $$), zeigt Firmware-Version und echten Verfahrweg ($130/$131/$132) im Maschinenbereich an, und die Softlimit-Prüfung des Simulators nutzt diesen Verfahrweg, solange die Verbindung besteht.
- **Getrennte 2D- und 3D-Oberflächen:** Zwei große Register oben im Fenster (2D Sheet cutting / 3D Modeling & machining) wechseln den Arbeitsbereich; jeder hat seine eigene Werkzeugleiste, Inspektor-Register, Akzentfarbe und ein Abzeichen in der Statuszeile, sodass Plattenzuschnitt und 3D-Arbeit nie durcheinandergeraten.
- **macOS-Optik:** Helles und dunkles Erscheinungsbild folgen dem System, mit einer edlen Palette aus Creme, Burgunder und Gold und einer nativen Menüleiste.
- **Oberfläche in sechs Sprachen:** 简体中文, English, العربية (von rechts nach links), Deutsch, Français und Español. FarisCAM folgt standardmäßig Ihrer macOS-Systemsprache und verwendet Englisch, wenn sie keine dieser sechs Sprachen ist; Sie können die Sprache jederzeit unter Darstellung → Sprache wechseln — eine manuelle Auswahl wird gespeichert.

## Download und Installation

Laden Sie die neueste Version herunter: [FarisCAM 0.4.0 für Apple Silicon (arm64)](https://github.com/Kboushi/fariscam/releases/latest).

Es gibt ein Installations-DMG; der Hinweistext im Installationsfenster ist englisch. Die Oberfläche folgt automatisch Ihrer macOS-Sprache; Sie können die Sprache auch unter Darstellung → Sprache wechseln.

1. Öffnen Sie `FarisCAM-0.4.0-arm64.dmg`.
2. Ziehen Sie **FarisCAM** in den Ordner **Applications** und werfen Sie das Disk-Image aus.
3. Starten Sie FarisCAM über Launchpad oder Programme. Die Oberfläche folgt Ihrer macOS-Sprache (Englisch bei nicht unterstützter Sprache); ändern Sie sie jederzeit unter Darstellung → Sprache.

Wenn macOS eine Warnung wie **„Apple could not verify ‘FarisCAM’ is free of malware…“** anzeigt, klicken Sie auf **Done** (nicht auf **Move to Trash**). Das liegt daran, dass die App nur ad-hoc signiert und nicht von Apple notarisiert ist — es wurde keine Malware gefunden. Führen Sie mit FarisCAM in Applications im Terminal den folgenden Befehl aus, um das Quarantäne-Flag zu entfernen, und öffnen Sie die App danach erneut:

```bash
xattr -dr com.apple.quarantine /Applications/FarisCAM.app
```

Erfordert einen Mac mit Apple Silicon (M1/M2/M3/M4, arm64).

## Aus dem Quellcode bauen

```bash
uv sync
uv run fariscam
./packaging/build_dmg.sh
```

`uv` verwendet automatisch Python 3.15 wie in `.python-version` angegeben. Das Build-Skript erzeugt `dist/FarisCAM-<version>-arm64.dmg`. Anwendungssymbol neu erzeugen:

```bash
QT_QPA_PLATFORM=offscreen uv run python packaging/make_icon.py
```

## Beispiele

- `examples/quad_plate.dxf` — 90 × 70 mm Quadrokopter-Rahmenplatte (eine Außenkontur, sieben Bohrungen).
- `examples/quad_plate_cf3.nc` — aus dieser DXF erzeugter G-Code mit der Voreinstellung *Carbon fibre 3 mm · ⌀3*.
- `examples/honeycomb.dxf` — 160 × 100 mm Waben-Leichtbauplatte (90 sechseckige Taschen).
- `examples/gear.dxf` — 14-zahniges Stirnrad mit Bohrung und fünf Leichtbaulöchern.
- `examples/robot_arm.dxf` — 180 × 44 mm Roboterarm-Glied mit zwei Bohrungen und Schraubenkreisen.
- `examples/truss.dxf` — 147 × 170 mm Sechskant-Fachwerkträger mit sechs dreieckigen Taschen.
- `examples/wrench.dxf` — 187 × 46 mm Gabelschlüssel.

Die Schaltfläche *Demo part ▾* in der Werkzeugleiste wechselt direkt zwischen allen sechs eingebauten Beispielen (Quad-Platte, Wabenplatte, Zahnrad, Roboterarm-Glied, Sechskant-Fachwerkträger, Gabelschlüssel), ohne eine Datei zu öffnen. In der 3D-Arbeitsfläche wird dieselbe Schaltfläche zu *3D example ▾* und listet zwölf eingebaute 3D-Modelle (Demo-Platte, Stufenblock, Flansch, Kuppelturm, Sechskantmutter, L-Winkel, Schale, Spule, Kühlkörper, Langloch-Lasche, Sterngriff, Flanschdeckel) – ein 3D-Beispiel bleibt in 3D, die 2D-Beispiele erscheinen nur in 2D.

Prüfen Sie immer die Werkzeugweg-Vorschau und lassen Sie die Simulation laufen, bevor Sie ein Programm an eine echte Maschine senden.

## Projektstruktur

```text
src/fariscam/app.py        Hauptfenster, Dialoge, Menüs, Sprachumschaltung
src/fariscam/geometry.py   DXF-Import, Konturklassifizierung, Demo-Teil
src/fariscam/examples.py   Eingebaute Beispielteile (6 Teile, DXF-Export)
src/fariscam/examples3d.py   Eingebaute 3D-Beispielmodelle (12 Modelle)
src/fariscam/cam.py        Werkzeugweg-Engine und G-Code-Schreiber
src/fariscam/tools.py      Werkzeugtabelle und Werkzeugzuordnung je Operation
src/fariscam/post.py       Postprozessoren (GRBL, LinuxCNC, Fanuc) und Export-Lint
src/fariscam/project.py    .fariscam-Projektdateien und zuletzt geöffnete Projekte
src/fariscam/nest.py       Blech-Verschachtelung
src/fariscam/presets.py    Integrierte und eigene Voreinstellungen
src/fariscam/sim.py        G-Code-Parser, Wiedergabedaten, Programmprüfungen
src/fariscam/machine.py    GRBL-Seriencontroller
src/fariscam/solid.py     3D-Feature-Kern, Höhenfeld, STL-/OBJ-/STEP-/Schnitt-Export
src/fariscam/cam3d.py     3D-Werkzeugweg-Strategien, 3D-Prüfungen, Materialabtrags-Simulation
src/fariscam/view3d.py    3D-Ansicht (Drehen, Verschieben, Zoomen, Schnitt, Messen)
src/fariscam/panel3d.py   Inspektor für 3D-Modell und 3D-CAM
src/fariscam/canvas.py     CAD-artige Zeichenfläche
src/fariscam/theme.py      macOS-Hell-/Dunkel-Theme
src/fariscam/i18n.py       Übersetzungen in sechs Sprachen
src/fariscam/assets/       Anwendungssymbol
packaging/                 DMG-Build-Skripte und Installationshinweise
examples/                  Beispiel-DXF und G-Code
docs/                      Handbuch-Website (GitHub Pages; englische Startseite unter docs/index.html)
docs/requirements.md       Phasenweise Anforderungen (Chinesisch)
tools/export_examples.py   Beispielteile nach examples/*.dxf exportieren
tools/docs_site/           Generator der Handbuch-Website
```

## Datenschutz

FarisCAM arbeitet vollständig lokal. Ein serieller Anschluss wird nur beim Klick auf „Verbinden“ geöffnet, und es wird nichts hochgeladen. Eigene Voreinstellungen liegen in `~/Library/Application Support/FarisCAM/presets.json`, Oberflächeneinstellungen in `~/Library/Preferences/com.fariscam.FarisCAM.plist`.

## Lizenz

Copyright © 2026 Kboushi.

Lizenziert unter der [Apache License, Version 2.0](LICENSE).
