# FarisCAM

**English** | [简体中文](README.zh.md) | [العربية](README.ar.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md)

<img src="https://kboushi.github.io/fariscam/images/icon.png" width="120" alt="FarisCAM icon">

FarisCAM is a macOS desktop 2D/3D CAD & CAM application for CNC plate cutting and 3D milling, built with Python, PySide6, ezdxf, shapely, and pyserial. It turns a DXF drawing — for example a carbon-fibre drone frame plate — into clean GRBL-compatible G-code: import and preview the drawing, classify contours, generate toolpaths, nest parts on a sheet, simulate the program, and stream it to a GRBL / FluidNC controller over USB serial. The interface is available in six languages.

![FarisCAM main window](https://kboushi.github.io/fariscam/screenshot.png)

**User guide:** [kboushi.github.io/fariscam](https://kboushi.github.io/fariscam/) is a step-by-step walkthrough with screenshots, available in all six languages.

## Features

- **DXF import and contour analysis:** LINE, CIRCLE, ARC, SPLINE, and LWPOLYLINE entities are flattened into polylines (units are converted to millimetres automatically) and classified into outer contours, holes, islands, and open lines. Blocks (INSERT) are expanded, layer roles are detected (`POCKET*` = pocket, `DRILL*` = drill, `DEFPOINTS` and construction layers ignored), and an import report lists closed / open / self-intersecting counts per layer so you can tick which layers to import. Self-intersections are repaired, small gaps auto-closed, and missing units are spelled out. A 90 × 70 mm quadcopter plate demo is built in.
- **Toolpath engine:** tool-radius compensation with shapely offsets, climb milling, depth passes with step-down, ramp or straight plunge entry, tangential lead-in / lead-out, holding tabs on outer contours, pocket clearing with islands, peck drilling, hole-first ordering, and nearest-neighbour travel between features. Closed loops are fitted to G2/G3 arcs within the arc tolerance. Holes too small for the tool are skipped with a warning.
- **G-code export and post-processors:** GRBL 1.1 / FluidNC, LinuxCNC, and a Fanuc subset (O program number, % start / end, G40 G49 G80, G28 home) with modal feed rates and only changed words on each line. Multi-tool programs are grouped by tool with an M0 pause for a manual tool change (or `Tn M6` for firmware macros), and every export is linted automatically.
- **Tools and project files:** tool table (T1 on the CAM tab and from T2: diameter, flutes, flat / ball / drill, flute length, stick-out, shank ⌀, and an ER holder profile ER11 / ER16 / ER20 / ER25 or none) with a separate tool for cut, pocket, and drill; `.fariscam` project files store the DXF or example, parameters, tools, fixtures, and post-processor, with a Recent Projects menu.
- **Sheet nesting:** shelf-based nesting on any sheet size with margin, gap, 90° rotation, copies, and a utilization readout; parts that do not fit are reported.
- **Process presets:** built-in presets for 3 mm and 2 mm carbon fibre, 3 mm aluminium, and 5 mm acrylic; save your own custom presets.
- **Simulator and checks:** playback with play, pause, step, scrub, 1×–300× speed, and a live tool marker. Checks flag soft-limit violations, rapid moves crossing the workpiece, cuts below the plate, cuts in the air, cutting before the spindle is on, and collisions with rectangular fixture / clamp keep-out boxes. Process hints check tool stick-out and chip load against the selected material, and GRBL lint reports unsupported instructions with line numbers.
- **3D CAD modeling:** a dedicated 3D workspace (View → 3D Workspace, ⌘2) with a feature-stack modeler on a 0.5 mm height-field kernel: extrude, pocket (blind or through), trim to sketch, revolve (dome, cone, cylinder, taper), linear and circular patterns, chamfer, fillet, and shell, from rectangle, circle, slot, and polygon sketches, with enable / reorder / undo / redo, twelve built-in 3D examples, and STL / OBJ mesh import. Export STL, STEP AP214, OBJ, or a section DXF; the 3D view orbits, pans, zooms, cuts at any Z, measures point to point, and switches between shaded, wireframe, and translucent.
- **3D CAM:** six strategies (2.5D layers, rough waterline, rough parallel, finish parallel, finish waterline, finish projection) with flat, ball-nose, and bull-nose cutters, scallop-driven automatic stepover, finish allowance, and an optional stock top. Stock-removal simulation reports removed, residual, and overcut volume live; 3D checks add rapid-through-stock, below-bottom, surface overcut, and a tool-assembly clash check on top of the 2D checks: the cutter, the shank, and the selected ER collet chuck profile are tested against the part, and the error names the smallest stick-out that clears it; the holder is drawn in the 3D simulation. 3D models and CAM settings are saved in `.fariscam` projects.
- **GRBL / FluidNC machine control:** connect over USB serial, stream jobs with GRBL 1.1 character-count flow control, follow live machine state, position, feed, and progress, and use pause / resume, homing ($H), XY and Z zeroing, E-STOP soft reset, and unlock ($X). On connect it reads the controller ($I, $$) to show the firmware version and real travel limits ($130/$131/$132) in the Machine panel, and while connected the simulator's soft-limit check uses that travel.
- **Separate 2D and 3D interfaces:** two large tabs at the top of the window (2D Sheet cutting / 3D Modeling & machining) switch workspaces; each has its own toolbar, Inspector tabs, accent colour and status-bar badge, so plate cutting and 3D work never get mixed up.
- **macOS look and feel:** light and dark appearance follow the system, with a refined cream, burgundy, and gold palette and a native menu bar.
- **Six-language interface:** 简体中文, English, العربية (right-to-left), Deutsch, Français, and Español. FarisCAM follows your macOS system language by default, falling back to English when it is not one of the six; you can switch anytime in View → Language and your manual choice is remembered.

## Download and install

Download the latest release: [FarisCAM 0.4.0 for Apple Silicon (arm64)](https://github.com/Kboushi/fariscam/releases/latest).

There is one installer DMG, with an English prompt in the installation window. The app interface automatically follows your macOS language; you can also switch languages from View → Language.

1. Open `FarisCAM-0.4.0-arm64.dmg`.
2. Drag **FarisCAM** into the **Applications** folder, then eject the disk image.
3. Launch FarisCAM from Launchpad or Applications. The interface follows your macOS language (English if unsupported); change it anytime in View → Language.

If macOS shows a warning such as **“Apple could not verify ‘FarisCAM’ is free of malware…”**, click **Done** (do not click **Move to Trash**). This happens because the app is ad-hoc signed and not notarized by Apple, not because malware was detected. With FarisCAM in Applications, run the following command in Terminal to remove the quarantine flag, then open the app again:

```bash
xattr -dr com.apple.quarantine /Applications/FarisCAM.app
```

Requires a Mac with Apple Silicon (M1/M2/M3/M4, arm64).

## Build from source

```bash
uv sync
uv run fariscam
./packaging/build_dmg.sh
```

`uv` automatically uses Python 3.15 as specified in `.python-version`. The build script generates `dist/FarisCAM-<version>-arm64.dmg`. To regenerate the application icon:

```bash
QT_QPA_PLATFORM=offscreen uv run python packaging/make_icon.py
```

## Examples

- `examples/quad_plate.dxf` — 90 × 70 mm quadcopter frame plate (one outer contour, seven holes).
- `examples/quad_plate_cf3.nc` — G-code generated from that DXF with the *Carbon fibre 3 mm · ⌀3* preset.
- `examples/honeycomb.dxf` — 160 × 100 mm honeycomb lightening panel (90 hexagonal pockets).
- `examples/gear.dxf` — 14-tooth spur gear with bore and five lightening holes.
- `examples/robot_arm.dxf` — 180 × 44 mm robot arm link with two bores and bolt circles.
- `examples/truss.dxf` — 147 × 170 mm hexagonal truss bracket with six triangular pockets.
- `examples/wrench.dxf` — 187 × 46 mm open-end wrench.

The toolbar's *Demo part ▾* button switches between all six built-in examples (quad plate, honeycomb panel, gear wheel, robot arm link, hex truss bracket, open-end wrench) without opening a file. The 3D workspace turns the same button into *3D example ▾* and lists twelve built-in 3D models (demo plate, stepped block, flange, dome tower, hex nut, L-bracket, bowl, spool, heat sink, slot link plate, star knob, flanged cover) — picking a 3D example stays in 3D, and the 2D examples only appear in 2D.

Always preview the toolpath and run the simulator before sending a program to a real machine.

## Project layout

```text
src/fariscam/app.py        Main window, dialogs, menus, language switching
src/fariscam/geometry.py   DXF loading, contour classification, demo part
src/fariscam/examples.py   Built-in example parts (6 parts, DXF export)
src/fariscam/examples3d.py   Built-in 3D example models (12 models)
src/fariscam/cam.py        Toolpath engine and G-code writer
src/fariscam/tools.py      Tool table and per-operation tool assignment
src/fariscam/post.py       Post-processors (GRBL, LinuxCNC, Fanuc) and export lint
src/fariscam/project.py    .fariscam project files and recent projects
src/fariscam/nest.py       Sheet nesting
src/fariscam/presets.py    Built-in and custom process presets
src/fariscam/sim.py        G-code parser, playback data, program checks
src/fariscam/machine.py    GRBL serial controller
src/fariscam/solid.py     3D feature kernel, height field, STL / OBJ / STEP / section export
src/fariscam/cam3d.py     3D toolpath strategies, 3D checks, stock-removal simulation
src/fariscam/view3d.py    3D viewport (orbit, pan, zoom, section, measure)
src/fariscam/panel3d.py   3D model and 3D CAM inspector panel
src/fariscam/canvas.py     CAD-style canvas
src/fariscam/theme.py      macOS-style light / dark theme
src/fariscam/i18n.py       Translations for six languages
src/fariscam/assets/       Application icon
packaging/                 DMG build scripts and installation notes
examples/                  Sample DXF and G-code
docs/                      User guide website (GitHub Pages; English home is docs/index.html)
docs/requirements.md       Phased requirements (Chinese)
tools/export_examples.py   Export the example parts to examples/*.dxf
tools/docs_site/           Generator for the user guide website
```

## Privacy

FarisCAM works locally. It opens a serial port only when you press Connect, and nothing is uploaded anywhere. Custom presets are stored in `~/Library/Application Support/FarisCAM/presets.json`; interface preferences are stored in `~/Library/Preferences/com.fariscam.FarisCAM.plist`.

## License

Copyright © 2026 Kboushi.

Licensed under the [Apache License, Version 2.0](LICENSE).
