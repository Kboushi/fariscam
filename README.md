# FarisCAM

**English** | [简体中文](README.zh.md) | [العربية](README.ar.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md)

<img src="src/fariscam/assets/icon.png" width="120" alt="FarisCAM icon">

FarisCAM is a macOS desktop 2D CAM application for CNC plate cutting, built with Python, PySide6, ezdxf, shapely, and pyserial. It turns a DXF drawing — for example a carbon-fibre drone frame plate — into clean GRBL-compatible G-code: import and preview the drawing, classify contours, generate toolpaths, nest parts on a sheet, simulate the program, and stream it to a GRBL / FluidNC controller over USB serial. The interface is available in six languages.

![FarisCAM main window](https://github.com/user-attachments/assets/ce3b2cd6-e5ed-47d3-a762-1fec2a5d0c45)

**User guide:** [kboushi.github.io/fariscam](https://kboushi.github.io/fariscam/) is a step-by-step walkthrough with screenshots, available in all six languages.

## Features

- **DXF import and contour analysis:** LINE, CIRCLE, ARC, SPLINE, and LWPOLYLINE entities are flattened into polylines (units are converted to millimetres automatically) and classified into outer contours, holes, islands, and open lines. A 90 × 70 mm quadcopter plate demo is built in.
- **Toolpath engine:** tool-radius compensation with shapely offsets, climb milling, depth passes with step-down, holding tabs on outer contours, hole-first ordering, and nearest-neighbour travel between features. Holes too small for the tool are skipped with a warning.
- **G-code export:** GRBL-compatible output (G21, G90, G17, G94, M3/M5/M30) with modal feed rates and only changed words on each line.
- **Sheet nesting:** shelf-based nesting on any sheet size with margin, gap, 90° rotation, copies, and a utilization readout; parts that do not fit are reported.
- **Process presets:** built-in presets for 3 mm and 2 mm carbon fibre, 3 mm aluminium, and 5 mm acrylic; save your own custom presets.
- **Simulator and checks:** playback with play, pause, step, scrub, 1×–300× speed, and a live tool marker. Checks flag soft-limit violations, rapid moves crossing the workpiece, cuts below the plate, cuts in the air, and cutting before the spindle is on.
- **GRBL / FluidNC machine control:** connect over USB serial, stream jobs with GRBL 1.1 character-count flow control, follow live machine state, position, feed, and progress, and use pause / resume, homing ($H), XY and Z zeroing, E-STOP soft reset, and unlock ($X). On connect it reads the controller ($I, $$) to show the firmware version and real travel limits ($130/$131/$132) in the Machine panel, and while connected the simulator's soft-limit check uses that travel.
- **macOS look and feel:** light and dark appearance follow the system, with a refined cream, burgundy, and gold palette and a native menu bar.
- **Six-language interface:** 简体中文, English, العربية (right-to-left), Deutsch, Français, and Español. FarisCAM follows your macOS system language by default, falling back to English when it is not one of the six; you can switch anytime in View → Language and your manual choice is remembered.

## Download and install

Download the latest release: [FarisCAM 0.1.0 for Apple Silicon (arm64)](https://github.com/Kboushi/fariscam/releases/latest).

There is one installer DMG, with an English prompt in the installation window. The app interface automatically follows your macOS language; you can also switch languages from View → Language.

1. Open `FarisCAM-0.1.0-arm64.dmg`.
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

The toolbar's *Demo part ▾* button switches between all six built-in examples (quad plate, honeycomb panel, gear wheel, robot arm link, hex truss bracket, open-end wrench) without opening a file.

Always preview the toolpath and run the simulator before sending a program to a real machine.

## Project layout

```text
src/fariscam/app.py        Main window, dialogs, menus, language switching
src/fariscam/geometry.py   DXF loading, contour classification, demo part
src/fariscam/examples.py   Built-in example parts (6 parts, DXF export)
src/fariscam/cam.py        Toolpath engine and G-code writer
src/fariscam/nest.py       Sheet nesting
src/fariscam/presets.py    Built-in and custom process presets
src/fariscam/sim.py        G-code parser, playback data, program checks
src/fariscam/machine.py    GRBL serial controller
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
