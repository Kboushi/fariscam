UI = {
    "meta_description": "FarisCAM desktop 2D/3D CAD & CAM app for macOS user guide: chapter-by-chapter features with English UI screenshots and step-by-step workflows.",
    "brand_sub": "User Guide",
    "nav_aria": "Toggle navigation",
    "quick": "Quick Start",
    "groups": {
        "start": "Getting Started",
        "workflow": "Core Workflow",
        "run": "Check & Run",
        "threed": "3D CAD & CAM",
        "reference": "Settings & Reference",
    },
    "footer": "FarisCAM User Guide · Applies to FarisCAM v0.4.0 · Screenshots use the English UI",
    "back": "← Back",
    "next": "Next →",
    "home": "Docs Home",
    "hero_eyebrow": "FARISCAM v0.4.0 · USER GUIDE",
    "hero_title": "FarisCAM User Guide",
    "hero_p": "FarisCAM is a desktop 2D/3D CAD & CAM app for macOS for CNC plate cutting and 3D milling. This manual is split into 11 chapters, each with its own page and detailed sections. Together with interface screenshots, it guides you from a DXF drawing to a verified G-code file — and, if you have one, onto a GRBL / FluidNC machine — step by step: what to do first, and what to do next.",
    "hero_tags": [
        "DXF import &amp; contour analysis",
        "Toolpaths &amp; process presets",
        "Sheet nesting",
        "GRBL-compatible G-code export",
        "Simulator &amp; program checks",
        "GRBL / FluidNC machine control",
        "3D CAD modeling &amp; 3D CAM",
        "Six-language interface",
    ],
    "hero_img_alt": "FarisCAM main interface overview with 7 numbered callouts",
    "hero_caption": "<b>Main interface overview</b>: the 7 numbers in the image correspond, in order, to the toolbar, canvas, Inspector tabs, preset &amp; parameter panel, preview toggle &amp; Export button, Simulation dock, and the status bar (see \"Interface Overview &amp; Quick Start\" for details).",
    "meta_note": "<b>About screenshots and names</b>: This guide is written in English, and all screenshots use FarisCAM's <b>English interface</b> (View → Language → English). Interface names in the text are written exactly as they appear in the app, for example \"Open DXF…\", so you can easily follow along with the screenshots. Click any screenshot to enlarge it.",
    "start_heading": "Start Here",
    "start_steps": [
        "<strong>Open a drawing or use the demo part</strong>: When FarisCAM starts it loads the built-in 90 × 70 mm quadcopter plate and generates its toolpath right away. Click \"Open DXF…\" (<kbd>⌘O</kbd>) to load your own drawing, or \"Demo part\" to return to the sample.",
        "<strong>Pick a process preset</strong>: In the <strong>CAM</strong> tab of the Inspector, choose a built-in preset such as \"Carbon fibre 3 mm · ⌀3\", or adjust tool diameter, cut depth, step-down, feed and tabs by hand. The toolpath preview updates as you type.",
        "<strong>Export G-code</strong>: Click \"Export G-code…\" (<kbd>⌘S</kbd>) and save a <code>.nc</code> file. This file is what the machine actually reads.",
        "<strong>Simulate and check</strong>: Click \"Simulate G-code…\", open the exported file, press play, and read the automatic checks. Fix any ✖ error before going near a real machine.",
        "<strong>Optional: nest and cut on the machine</strong>: \"Nest…\" repeats the part across a sheet; the <strong>Machine</strong> tab connects to a GRBL / FluidNC controller over USB to stream the job.",
    ],
    "browse_heading": "Browse by Feature",
    "appendix_num": "Appendix",
    "appendix_title": "Menu Bar at a Glance",
    "appendix_desc": "Every entry in File / View / Help, plus the toolbar buttons and their shortcuts.",
    "site_title_suffix": "FarisCAM User Guide",
}

CHAPTERS = {}

CHAPTERS["overview"] = {
    "title": "Interface Overview & Quick Start",
    "summary": "Get to know the 7 main areas of the window, the toolbar, the three menus, and finish your first G-code file in five minutes.",
    "lead": "This chapter introduces the FarisCAM main window: what each of the 7 numbered areas does, what is inside the three menus and the toolbar, and how to complete the full flow of \"open a drawing → check toolpath → export G-code → simulate\" in just a few minutes.",
    "body": """
    <h2 id="what">1. What FarisCAM Does (and What It Does Not)</h2>
    <p>FarisCAM is a <strong>2D CAM</strong> tool for flat plate cutting (carbon fibre, aluminium, acrylic and similar). It takes a drawing in DXF format, works out how the cutter must travel around every contour, and writes <strong>GRBL-compatible G-code</strong> that a CNC router can run. The whole pipeline is:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Step</th><th>What happens</th><th>Where in FarisCAM</th></tr></thead>
        <tbody>
          <tr><td>1. Drawing in</td><td>A DXF file is read and every closed loop is classified as outer contour, hole or island</td><td><code>Open DXF…</code> (<kbd>⌘O</kbd>) or the built-in <code>Demo part</code></td></tr>
          <tr><td>2. Toolpath</td><td>Tool radius compensation, step-down passes and holding tabs are calculated for each contour</td><td>Right side — <strong>Inspector → CAM</strong>, previewed live on the canvas</td></tr>
          <tr><td>3. G-code out</td><td>The toolpath is written to a <code>.nc</code> file in GRBL dialect</td><td><code>Export G-code…</code> (<kbd>⌘S</kbd>)</td></tr>
          <tr><td>4. Verify</td><td>Any <code>.nc</code> file is played back and checked for collisions, limits and air cuts</td><td><code>Simulate G-code…</code> and the Simulation dock at the bottom</td></tr>
          <tr><td>5. Cut</td><td>The job is streamed over USB serial to a GRBL / FluidNC controller</td><td>Right side — <strong>Inspector → Machine</strong> (hardware optional)</td></tr>
        </tbody>
      </table>
    </div>
    <div class="note">
      <span class="tag">Note</span>FarisCAM is not a CAD program: it does not draw shapes. Draw the part in your favourite CAD tool (Fusion 360, FreeCAD, AutoCAD, LightBurn and so on), export a DXF, and open that DXF here. Steps 1–4 work completely without a CNC machine connected; only step 5 needs hardware.
    </div>

    <h2 id="layout">2. Main Interface at a Glance</h2>
    <p>FarisCAM opens in a single window with four regions: the workspace tab bar and toolbar across the top, the canvas on the left, the Inspector on the right, and the Simulation dock along the bottom. The two large tabs at the top left — <strong>2D Sheet cutting</strong> and <strong>3D Modeling &amp; machining</strong> — switch between the 2D workspace and the 3D workspace; each workspace has its own toolbar and Inspector tabs. The numbers in the screenshot match the table below.</p>

    <figure class="shot">
      <img src="{{P}}images/interface-overview.png" alt="FarisCAM main interface overview with 7 numbered callouts">
      <figcaption><b>Figure 1-1</b>　Main interface overview: numbers 1–7 correspond to the areas in the table below (English UI, demo part loaded)</figcaption>
    </figure>

    <div class="table-wrap">
      <table>
        <thead><tr><th>No.</th><th>Area</th><th>English UI name</th><th>Purpose</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>Workspace tabs &amp; toolbar</td><td>2D Sheet cutting / 3D Modeling &amp; machining, then Open DXF… / Demo part / Fit view / Nest… / Export G-code… / Simulate G-code…</td><td>The two big tabs switch workspaces. The 2D toolbar holds the six actions below; the 3D workspace shows a shorter toolbar (3D example, Fit view, Export G-code…, Simulate G-code…) and hides the 2D-only Open DXF… and Nest… buttons.</td></tr>
          <tr><td>2</td><td>Canvas</td><td>—</td><td>CAD-style dark canvas: shows the part contours and, in mint green, the toolpath. Scroll to zoom, drag to pan, press <kbd>F</kbd> to fit. Outer contours are gold, holes coral, islands green, open lines amber; dashed grey lines are rapid travels.</td></tr>
          <tr><td>3</td><td>Inspector dock</td><td>Inspector → CAM / Machine (2D) · Machine / 3D (3D)</td><td>The dock on the right edge. In the 2D workspace it has two tabs: <strong>CAM</strong> for process parameters and presets and <strong>Machine</strong> for connecting to a controller; in the 3D workspace the CAM tab is hidden and the <strong>3D</strong> tab appears next to <strong>Machine</strong>.</td></tr>
          <tr><td>4</td><td>Preset &amp; parameter panel</td><td>Preset dropdown / Save… / ✕ / parameter fields</td><td>The <strong>CAM</strong> tab: choose a built-in or custom preset, then fine-tune tool diameter, cut depth, step-down, feed rates, spindle speed, safe Z and tabs. The toolpath recalculates instantly.</td></tr>
          <tr><td>5</td><td>Preview toggle &amp; Export</td><td>Show toolpath preview / Export G-code…</td><td>The checkbox switches the live toolpath overlay on and off; the burgundy <strong>Export G-code…</strong> button saves the current part and parameters as a <code>.nc</code> file.</td></tr>
          <tr><td>6</td><td>Simulation dock</td><td>Simulation</td><td>Bottom playback bar for a loaded G-code program: Restart, Play / Pause, Next move, timeline slider, elapsed / total time, Z readout, speed (1×–300×), and the automatic check results.</td></tr>
          <tr><td>7</td><td>Status bar</td><td>—</td><td>Far left: a coloured workspace badge (burgundy "2D Sheet cutting" or gold "3D Modeling &amp; machining"). Next to it: summary of the loaded part or nesting result (size, contour counts, cut length) or a transient message such as "Saved …". Right: live cursor position in millimetres.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="toolbar">3. Toolbar Buttons</h2>
    <p>The toolbar below belongs to the <strong>2D</strong> workspace. The <strong>3D</strong> workspace shows its own shorter toolbar: <code>3D example ▾</code>, <code>Fit view</code>, <code>Export G-code…</code> and <code>Simulate G-code…</code> (Open DXF… and Nest… are 2D-only).</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Button</th><th>Shortcut</th><th>What it does</th></tr></thead>
        <tbody>
          <tr><td>Open DXF…</td><td><kbd>⌘O</kbd></td><td>Opens a file dialog to load a <code>.dxf</code> drawing, converts it to millimetres and classifies every contour. On success the status bar shows size and contour counts.</td></tr>
          <tr><td>Demo part</td><td>—</td><td>Reloads the built-in 90 × 70 mm quadcopter frame plate (1 outer contour, 7 holes) so you can always come back to a known-good sample.</td></tr>
          <tr><td>Fit view</td><td><kbd>F</kbd></td><td>Fits the whole part (or loaded G-code program) into the canvas again after zooming or panning.</td></tr>
          <tr><td>Nest…</td><td>—</td><td>Opens the nesting dialog to place several copies of the current part on a sheet of a given size. See <a href="nest.html">Nesting Parts on a Sheet</a>.</td></tr>
          <tr><td>Export G-code…</td><td><kbd>⌘S</kbd></td><td>Generates the toolpath with the current parameters and saves it as a GRBL-compatible <code>.nc</code> file. See <a href="export.html">Exporting G-code</a>.</td></tr>
          <tr><td>Simulate G-code…</td><td>—</td><td>Opens a <code>.nc</code> / <code>.gcode</code> file in the simulator: playback, tool marker and automatic checks. See <a href="simulate.html">Simulation &amp; Checks</a>.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="menus">4. Menu Bar at a Glance</h2>
    <p>FarisCAM uses the native macOS menu bar at the top of the screen (not inside the window):</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Menu</th><th>Entries</th><th>Notes</th></tr></thead>
        <tbody>
          <tr><td>File</td><td>Open DXF… (<kbd>⌘O</kbd>) · Open project… (<kbd>⌘⇧O</kbd>) · Recent projects · Save project… (<kbd>⌘⇧S</kbd>) · Export G-code… (<kbd>⌘S</kbd>) · Simulate G-code… · Run G-code on machine… · Quit FarisCAM (<kbd>⌘Q</kbd>)</td><td>Everything you can do with files and jobs; "Run G-code on machine…" requires a connection on the Machine tab.</td></tr>
          <tr><td>View</td><td>2D Workspace (<kbd>⌘1</kbd>) · 3D Workspace (<kbd>⌘2</kbd>) · Fit view (<kbd>F</kbd>) · Language → 简体中文 / English / العربية / Deutsch / Français / Español</td><td>Language switches the whole interface instantly (Arabic uses right-to-left layout) and the choice is remembered for next launch. The two workspace entries mirror the large tabs at the top of the window.</td></tr>
          <tr><td>Help</td><td>About FarisCAM</td><td>Shows the app name and version number.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="quickstart">5. Finish Your First Part in Five Minutes</h2>
    <p>The following walkthrough uses only the built-in demo part and the sample G-code file; no machine is needed:</p>
    <ol class="steps">
      <li><strong>Launch FarisCAM</strong>: the demo plate is already loaded, with gold outer contour, coral holes and a mint-green toolpath around each of them. On first launch the interface follows your macOS language (English if your language is not one of the six supported); change it anytime in <strong>View → Language</strong>.</li>
      <li><strong>Move around the canvas</strong>: scroll to zoom, drag with the left mouse button to pan, press <kbd>F</kbd> (or "Fit view") to fit everything. The cursor coordinates appear at the bottom right.</li>
      <li><strong>Try a preset</strong>: in the right-hand <strong>CAM</strong> tab, change the preset dropdown from "Carbon fibre 3 mm · ⌀3" to "Aluminium 3 mm · ⌀3" — the feed rates and step-down change and the preview recomputes. Switch back to "Carbon fibre 3 mm · ⌀3", or edit any numeric field directly to see the effect.</li>
      <li><strong>Open a drawing (optional)</strong>: click <code>Open DXF…</code> (<kbd>⌘O</kbd>) and pick <code>examples/quad_plate.dxf</code> from the repository — this is the same part as the demo, loaded from a real DXF file.</li>
      <li><strong>Export G-code</strong>: click <code>Export G-code…</code> (<kbd>⌘S</kbd>), keep the default name <code>quad_plate.nc</code> and press Save. The status bar confirms "Saved …". That file is the finished product.</li>
      <li><strong>Simulate it</strong>: click <code>Simulate G-code…</code> and open the file you just saved (or the bundled <code>examples/quad_plate_cf3.nc</code>). In the bottom Simulation dock press ▶ at 25× speed and watch the tool marker trace every cut; the panel below should report "✓ No issues".</li>
      <li><strong>Cut on a machine (only if you have one)</strong>: plug in a GRBL / FluidNC controller by USB, open <strong>Inspector → Machine</strong>, choose the port, click <strong>Connect</strong>, then <strong>Run G-code on machine…</strong> and pick the exported <code>.nc</code> file. See <a href="machine.html">GRBL / FluidNC Machine Control</a>.</li>
    </ol>
    <div class="tip">
      <span class="tag">Tip</span>Remember the button order: <strong>Open DXF → tune parameters → Export G-code → Simulate → (if you have a machine) Run</strong>. The rest of this guide explains each step in detail.
    </div>

    <h2 id="next">6. Next Steps</h2>
    <ul class="checks">
      <li>Not installed yet, or macOS showed a warning on first launch? See <a href="install.html">Installing, Launching &amp; Files</a>.</li>
      <li>Want to import your own drawings? See <a href="dxf.html">Importing DXF &amp; Contour Analysis</a>.</li>
      <li>Want to tune tool, depth, speed and tabs? See <a href="toolpath.html">Toolpaths &amp; Process Presets</a>.</li>
      <li>Want to cut several copies on one sheet? See <a href="nest.html">Nesting Parts on a Sheet</a>.</li>
      <li>Ready to write the <code>.nc</code> file? See <a href="export.html">Exporting G-code</a>.</li>
      <li>Want to check a file before cutting? See <a href="simulate.html">Simulation &amp; Checks</a>.</li>
      <li>Connecting a real machine? See <a href="machine.html">GRBL / FluidNC Machine Control</a>.</li>
      <li>Something not working? See <a href="faq.html">Troubleshooting &amp; FAQ</a>.</li>
    </ul>
    """,
}

CHAPTERS["install"] = {
    "title": "Installing, Launching & Files",
    "summary": "Install from the DMG, get past the macOS Gatekeeper warning, run from source, and know where settings, presets and examples live.",
    "lead": "This chapter covers getting FarisCAM onto a Mac, opening it for the first time, and understanding which files it reads, writes and stores — so you can also uninstall it cleanly or run it from source.",
    "body": """
    <h2 id="download">1. Install from the DMG</h2>
    <p>Download the latest release from <a href="https://github.com/Kboushi/fariscam/releases/latest" target="_blank" rel="noopener">github.com/Kboushi/fariscam/releases</a>. There is one installer DMG, <code>FarisCAM-0.4.0-arm64.dmg</code>, and the helper text in the installer window is in English. A Mac with <strong>Apple Silicon</strong> (M1 / M2 / M3 / M4, arm64) is required.</p>
    <ol class="steps">
      <li>Double-click <code>FarisCAM-0.4.0-arm64.dmg</code> to open the installer window.</li>
      <li>Drag <strong>FarisCAM</strong> onto the <strong>Applications</strong> folder icon. macOS copies the app to <code>/Applications/FarisCAM.app</code>.</li>
      <li>Eject the disk image (⌘E) and launch FarisCAM from Launchpad or Applications.</li>
    </ol>
    <p>Everything the app needs (Python runtime, PySide6, ezdxf, shapely, pyserial) is bundled inside <code>FarisCAM.app</code>; you do not need to install Python or any other software.</p>

    <h2 id="gatekeeper">2. First Launch and the macOS Warning</h2>
    <p>FarisCAM is ad-hoc signed and not notarized by Apple, so on first launch macOS may show <strong>"Apple could not verify 'FarisCAM' is free of malware…"</strong>. This is not a virus warning — click <strong>Done</strong> (do <em>not</em> click "Move to Trash"), then run one command in Terminal to remove the quarantine flag and reopen the app:</p>
    <pre><code>xattr -dr com.apple.quarantine /Applications/FarisCAM.app</code></pre>
    <div class="note">
      <span class="tag">Note</span>No first-run setup is needed: on launch the interface follows your macOS system language, using English when the system language is not one of the six supported ones (简体中文, English, العربية, Deutsch, Français, Español). You can switch at any time via <strong>View → Language</strong>; the manual choice is remembered.
    </div>

    <h2 id="source">3. Run or Build from Source</h2>
    <p>For development you need <a href="https://docs.astral.sh/uv/" target="_blank" rel="noopener">uv</a>. From the repository root:</p>
    <pre><code>uv sync
uv run fariscam
./packaging/build_dmg.sh</code></pre>
    <p><code>uv sync</code> installs the dependencies using the Python version pinned in <code>.python-version</code> (3.15). <code>uv run fariscam</code> starts the app directly; <code>./packaging/build_dmg.sh</code> builds <code>dist/FarisCAM-0.4.0-arm64.dmg</code> with PyInstaller. To regenerate the application icon:</p>
    <pre><code>QT_QPA_PLATFORM=offscreen uv run python packaging/make_icon.py</code></pre>

    <h2 id="files">4. Where Your Files Live</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Item</th><th>Location</th><th>Notes</th></tr></thead>
        <tbody>
          <tr><td>Application</td><td><code>/Applications/FarisCAM.app</code></td><td>A single self-contained bundle; dragging it to the Trash uninstalls the app.</td></tr>
          <tr><td>Interface preferences</td><td><code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code></td><td>Stores your manual language choice (<code>ui/language</code>) when you use View → Language.</td></tr>
          <tr><td>Custom presets</td><td><code>~/Library/Application Support/FarisCAM/presets.json</code></td><td>Created when you press <strong>Save…</strong> in the CAM panel. Deleting this file restores the factory presets.</td></tr>
          <tr><td>Example files</td><td><code>examples/quad_plate.dxf</code>, <code>examples/quad_plate_cf3.nc</code>, <code>honeycomb.dxf</code>, <code>gear.dxf</code>, <code>robot_arm.dxf</code>, <code>truss.dxf</code>, <code>wrench.dxf</code></td><td>In the repository: the quadcopter plate with its matching G-code, plus five more example parts (honeycomb panel, gear wheel, robot arm link, hex truss bracket, open-end wrench). The toolbar's <strong>Demo part ▾</strong> button loads all six built-in examples directly, without opening a file.</td></tr>
          <tr><td>Exported G-code</td><td>Wherever you choose in the Save dialog</td><td>Default names: <code>quad_plate.nc</code> (from DXF name), <code>demo_plate.nc</code>, or <code>nested.nc</code>.</td></tr>
        </tbody>
      </table>
    </div>
    <p>To uninstall on macOS, quit FarisCAM and drag <code>/Applications/FarisCAM.app</code> to the Trash. Optionally delete the preferences and preset files above to remove every trace.</p>

    <h2 id="formats">5. Files FarisCAM Reads and Writes</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Direction</th><th>Format</th><th>Used for</th></tr></thead>
        <tbody>
          <tr><td>Read</td><td>DXF (<code>.dxf</code>)</td><td>Part geometry for CAM: LINE, CIRCLE, ARC, ELLIPSE, SPLINE, LWPOLYLINE and POLYLINE entities, converted automatically to millimetres.</td></tr>
          <tr><td>Read</td><td>G-code (<code>.nc</code>, <code>.gcode</code>)</td><td>Simulation playback and automatic checks; also the file sent to the machine.</td></tr>
          <tr><td>Write</td><td>G-code (<code>.nc</code>)</td><td>GRBL-compatible cutting program with tool information in the header comments.</td></tr>
          <tr><td>Write</td><td>JSON (<code>presets.json</code>)</td><td>Custom process presets.</td></tr>
          <tr><td>Write</td><td>Project (<code>.fariscam</code>)</td><td>Saved with File → Save project…: drawing source, CAM parameters, tools, fixtures and post-processor.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">6. Next Steps</h2>
    <ul class="checks">
      <li>New to the app? Start with <a href="overview.html">Interface Overview &amp; Quick Start</a>.</li>
      <li>Ready to load a drawing? See <a href="dxf.html">Importing DXF &amp; Contour Analysis</a>.</li>
      <li>Hitting an install or launch problem? See <a href="faq.html">Troubleshooting &amp; FAQ</a>.</li>
    </ul>
    """,
}

CHAPTERS["dxf"] = {
    "title": "Importing DXF & Contour Analysis",
    "summary": "Supported DXF entities and units, how to open a drawing, how contours become outer / hole / island / open, and what to check after importing.",
    "lead": "Garbage in, garbage out: the quality of the toolpath depends on a clean, closed 2D drawing. This chapter explains what FarisCAM reads from a DXF file, how it classifies every loop, and what to verify right after importing.",
    "body": """
    <h2 id="formats">1. What You Can Import</h2>
    <p>FarisCAM reads the DXF <strong>Model Space</strong> and flattens every 2D curve into a polyline with a 0.05 mm tolerance. The following entity types are supported:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Entity</th><th>Notes</th></tr></thead>
        <tbody>
          <tr><td>LINE</td><td>Straight segments. Must be joined end-to-end into a closed loop to become a contour.</td></tr>
          <tr><td>LWPOLYLINE / POLYLINE</td><td>Ideal for outlines; set the polyline to <em>closed</em> in your CAD program.</td></tr>
          <tr><td>CIRCLE</td><td>Always closed — typically a mounting hole.</td></tr>
          <tr><td>ARC</td><td>Closed only when combined with other entities into a loop.</td></tr>
          <tr><td>ELLIPSE</td><td>Flattened to a closed polyline.</td></tr>
          <tr><td>SPLINE</td><td>Flattened to a polyline; close it in CAD if it is meant to be a contour.</td></tr>
        </tbody>
      </table>
    </div>
    <p><strong>Units</strong> are taken from the DXF header (<code>$INSUNITS</code>) and converted to millimetres: inches ×25.4, feet ×304.8, millimetres ×1, centimetres ×10, metres ×1000. If the header has no unit (or an unusual one), FarisCAM assumes millimetres. Text, dimensions, hatches, 3D solids and other non-path entities are ignored.</p>
    <div class="tip">
      <span class="tag">Tip</span>Before exporting from your CAD program: keep everything 2D in the XY plane, put the geometry directly in Model Space (explode blocks / inserts), close every outline and hole, and export as ASCII DXF (R2010 or newer works well).
    </div>

    <h2 id="import">2. Opening a DXF</h2>
    <p>Click <strong>Open DXF…</strong> in the toolbar (or <strong>File → Open DXF…</strong>, or press <kbd>⌘O</kbd>) and pick a <code>.dxf</code> file. After loading, the status bar summarises the drawing, for example:</p>
    <pre><code>examples/quad_plate.dxf  ·  90.0 × 70.0 mm  ·  1 outer / 7 holes / 0 islands / 0 open  ·  cut 1358 mm</code></pre>
    <figure class="shot">
      <img src="{{P}}images/dxf-loaded.png" alt="FarisCAM after loading examples/quad_plate.dxf">
      <figcaption><b>Figure 3-1</b>　A DXF drawing after import: the status bar shows the file name, bounding box, contour counts and cut length; the toolpath is already previewed</figcaption>
    </figure>
    <p>If the file cannot be parsed, a warning dialog shows the error. If it opens but contains no usable paths, an information dialog tells you so. Use <strong>Demo part</strong> at any time to return to the built-in sample.</p>

    <h2 id="classification">3. How Contours Are Classified</h2>
    <p>Every closed loop is compared with the others by containment: a loop that sits inside nothing is an <strong>outer</strong> contour; a loop inside an outer contour is a <strong>hole</strong>; a loop inside a hole is an <strong>island</strong> (solid material again). Lines that do not form a closed loop are <strong>open</strong>. The canvas colour tells you which is which:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Kind</th><th>Canvas colour</th><th>Meaning</th><th>How it is machined</th></tr></thead>
        <tbody>
          <tr><td>outer</td><td>Gold</td><td>Largest closed boundary of the part</td><td>Tool offset outward; cut last, with holding tabs on the final passes</td></tr>
          <tr><td>hole</td><td>Coral</td><td>Closed loop inside an outer contour</td><td>Tool offset inward; cut first so the part stays supported</td></tr>
          <tr><td>island</td><td>Green</td><td>Closed loop inside a hole (material that stays)</td><td>Tool offset outward; cut after holes, before the outer contour</td></tr>
          <tr><td>open</td><td>Amber</td><td>Line, arc or polyline that is not closed</td><td>Not a pocket — it is machined as an open groove; check your drawing if you expected a hole</td></tr>
        </tbody>
      </table>
    </div>
    <p>The mint-green lines overlaid on the contours are the tool centre paths (offset by the tool radius); dashed grey lines are rapid moves at Safe Z between features.</p>

    <h2 id="check">4. Checking the Import</h2>
    <ul class="checks">
      <li><strong>Size:</strong> compare the <code>W × H</code> in the status bar with your drawing. A factor of 25.4 (or 1/25.4) means a unit mismatch — fix the units in CAD and re-export.</li>
      <li><strong>Counts:</strong> for the demo plate the status bar reads <code>1 outer / 7 holes / 0 islands / 0 open</code>. If <code>open</code> is not 0 on a part that should only have closed contours, a loop is broken.</li>
      <li><strong>Holes:</strong> every hole you drew should show as coral. Holes smaller than the tool diameter are skipped automatically and reported as a warning next to the cut length (for example <code>⚠ hole loop skipped: too small for ⌀6 mm tool</code>).</li>
      <li><strong>Toolpath:</strong> the green path should hug every contour at an even offset. Use <strong>Show toolpath preview</strong> in the CAM tab to hide or show it; scroll to zoom, drag to pan, press <kbd>F</kbd> to fit.</li>
    </ul>

    <h2 id="report">5. Import Report, Blocks &amp; Layer Roles</h2>
    <p>Before the drawing is loaded, FarisCAM expands blocks (INSERT) recursively and opens the <strong>DXF import report</strong>. It lists every layer with its role and the number of closed contours, open paths and self-intersections:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Layer role</th><th>Layer name</th><th>How it is machined</th></tr></thead>
        <tbody>
          <tr><td>Cut through</td><td>any other layer</td><td>Normal contour / hole cutting</td></tr>
          <tr><td>Pocket</td><td><code>POCKET*</code></td><td>Cleared as a pocket down to Pocket depth; contours of other layers inside stay as islands</td></tr>
          <tr><td>Drill</td><td><code>DRILL*</code></td><td>Peck-drilled at the circle centre down to Cut depth</td></tr>
          <tr><td>Ignored</td><td><code>DEFPOINTS</code>, <code>CONSTRUCTION*</code></td><td>Not imported (tick the row to import anyway)</td></tr>
        </tbody>
      </table>
    </div>
    <ul class="checks">
      <li><strong>Choose layers:</strong> untick any layer you do not want in the job, then click <strong>Import selected layers</strong>.</li>
      <li><strong>Repair:</strong> self-intersecting contours are repaired automatically; open paths whose ends are within 0.05 mm are closed when the auto-close option is ticked; the report counts both fixes.</li>
      <li><strong>Units:</strong> the report states which conversion was applied when the header has no unit or a non-millimetre unit.</li>
      <li><strong>Ignored entities:</strong> TEXT, MTEXT, HATCH and 3D solids are reported as "N ignored" so nothing disappears silently.</li>
    </ul>

    <h2 id="troubleshooting">6. Common Import Problems</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Symptom</th><th>Likely cause</th><th>Fix</th></tr></thead>
        <tbody>
          <tr><td>The part is 25.4× too big or too small</td><td>DXF units are inches or not set correctly</td><td>Set the drawing units in CAD and re-export; or scale the geometry by 25.4 / ÷25.4.</td></tr>
          <tr><td>Nothing appears / "no geometry"</td><td>Geometry is in Paper Space, inside blocks, or not 2D paths</td><td>Move geometry to Model Space, explode blocks (INSERT), explode 3D objects into 2D curves, re-export.</td></tr>
          <tr><td>Counts show <code>open</code> instead of holes</td><td>A gap in a polyline or arc chain</td><td>Close the loop in CAD (snap endpoints, or use JOIN / CLOSE), re-export.</td></tr>
          <tr><td>Warning "loop skipped: too small for ⌀… mm tool"</td><td>The hole is smaller than the cutter</td><td>Use a smaller tool diameter in the CAM tab, or remove/ignore that hole.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">7. Next Steps</h2>
    <ul class="checks">
      <li>Set tool, depth, feeds and tabs: see <a href="toolpath.html">Toolpaths &amp; Process Presets</a>.</li>
      <li>Arrange several copies on a sheet: see <a href="nest.html">Nesting Parts on a Sheet</a>.</li>
      <li>Save the program: see <a href="export.html">Exporting G-code</a>.</li>
    </ul>
    """,
}

CHAPTERS["toolpath"] = {
    "title": "Toolpaths & Process Presets",
    "summary": "Every field of the CAM panel, the four built-in presets, how to save your own, and how the toolpath is calculated (offsets, passes, tabs, order).",
    "lead": "The Inspector's CAM tab is the heart of FarisCAM: it turns contours into a cutting strategy. This chapter explains every parameter, the built-in presets and how to add your own, and what the green toolpath preview actually does.",
    "body": """
    <h2 id="params">1. The CAM Panel</h2>
    <p>Select the <strong>CAM</strong> tab in the Inspector on the right. From top to bottom you find the preset row, the parameter form, the preview checkbox and the <strong>Export G-code…</strong> button. Every numeric field recalculates the toolpath immediately, so the canvas always shows the result of the current settings.</p>
    <figure class="shot">
      <img src="{{P}}images/cam-preset.png" alt="FarisCAM CAM tab with the Carbon fibre 2 mm preset selected">
      <figcaption><b>Figure 4-1</b>　The CAM tab with a different preset selected: selecting a preset fills every field and the toolpath preview updates right away</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Field (English UI)</th><th>Range / default</th><th>What it means</th></tr></thead>
        <tbody>
          <tr><td>Tool ⌀ (mm)</td><td>0.5 – 12.0, default 3.00</td><td>Diameter of the installed cutter. The centre path is offset by half of this value: outward for outer contours and islands, inward for holes.</td></tr>
          <tr><td>Cut depth (mm)</td><td>0.5 – 50.0, default 3.00</td><td>Total depth to cut, measured from Z0 (the top surface of the plate). For a through cut set it to the sheet thickness. The simulation uses this value to warn about cuts below the plate bottom.</td></tr>
          <tr><td>Step-down (mm)</td><td>0.1 – 20.0, default 1.00</td><td>Maximum depth removed per pass. With a 3 mm cut depth and 1 mm step-down the tool makes three passes: −1, −2, −3 mm.</td></tr>
          <tr><td>Feed (mm/min)</td><td>50 – 5000, default 800</td><td>Horizontal cutting speed while following the contour (G1 with F).</td></tr>
          <tr><td>Plunge (mm/min)</td><td>20 – 2000, default 300</td><td>Vertical entry speed when lowering into the material.</td></tr>
          <tr><td>Spindle (rpm)</td><td>1000 – 30000, default 12000</td><td>Spindle speed written as <code>M3 S…</code>. Keep it within your router and bit limits.</td></tr>
          <tr><td>Safe Z (mm)</td><td>1.0 – 50.0, default 5.0</td><td>Height above the part used for rapid travel (G0) between features. Must be above the material and any clamps.</td></tr>
          <tr><td>Tabs</td><td>0 – 12, default 4</td><td>Number of holding tabs (small bridges left uncut) spaced around the outer contour so the part does not come loose. 0 means no tabs.</td></tr>
          <tr><td>Tab width (mm)</td><td>1.0 – 30.0, default 6.0</td><td>Length of each tab along the contour.</td></tr>
          <tr><td>Tab thickness (mm)</td><td>0.0 – 5.0, default 0.80</td><td>How much material stays under each tab on the final pass. Must be smaller than Cut depth; 0 disables tabs. Remove tabs by hand or with a finishing pass after cutting.</td></tr>
          <tr><td>Show toolpath preview</td><td>On by default</td><td>Switches the mint-green toolpath overlay on the canvas on / off without changing any parameter.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="extra">2. Additional Process Fields</h2>
    <p>Below the classic fields the CAM tab has a second group for the 2.5D strategies and for tool checks:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Field (English UI)</th><th>Range / default</th><th>What it means</th></tr></thead>
        <tbody>
          <tr><td>Material</td><td>Carbon fibre (default), Aluminium, Acrylic, Wood, PCB, Generic</td><td>Used by the chip-load hint: each material has a recommended chip-load range per flute.</td></tr>
          <tr><td>Flutes</td><td>1 – 6, default 2</td><td>Number of cutting edges. Chip load = feed ÷ (spindle × flutes).</td></tr>
          <tr><td>Stick-out (mm)</td><td>3.0 – 100.0, default 15.0</td><td>How far the tool protrudes from the collet (tool tip to the gauge line). Cutting deeper than stick-out − 2 mm gives an error / warning; in 3D the holder profile starts at this height.</td></tr>
          <tr><td>Flute length (mm)</td><td>1.0 – 100.0, default 12.0</td><td>Cutting length of the flutes. Longer than the stick-out is an error (the holder would grip the flutes); the shank starts above it.</td></tr>
          <tr><td>Shank ⌀ (0 = cutter)</td><td>0.0 – 50.0, default 0.00</td><td>Shank diameter; 0 means the same as the cutter. When larger than the cutter, 3D checks test the shank above the flutes for rubbing.</td></tr>
          <tr><td>Holder</td><td>ER11 (default) / ER16 / ER20 / ER25 / None</td><td>Collet chuck profile (nut + body segments) used by the 3D holder collision check; None checks the cutter only.</td></tr>
          <tr><td>Entry</td><td>Ramp (default) / Plunge</td><td>How the tool enters each depth pass: Ramp descends along the contour at Ramp angle; Plunge goes straight down at the Plunge rate.</td></tr>
          <tr><td>Ramp angle (°)</td><td>0.5 – 30.0, default 5.0</td><td>Slope of the ramp entry; smaller angles are gentler on the bit.</td></tr>
          <tr><td>Lead-in (mm)</td><td>0.0 – 10.0, default 1.0</td><td>Tangential approach and exit line before and after each closed contour (capped at 45% of the adjacent segment so it cannot hit a wall).</td></tr>
          <tr><td>Arc tolerance (mm)</td><td>0.0 – 0.5, default 0.02</td><td>Consecutive straight moves at the same Z and feed are fitted to G2/G3 arcs within this chord tolerance; 0 disables arcs.</td></tr>
          <tr><td>Pocket depth (mm)</td><td>0.1 – 50.0, default 2.0</td><td>Final depth of pockets on <code>POCKET*</code> layers.</td></tr>
          <tr><td>Pocket stepover (%)</td><td>5 – 95, default 45</td><td>Distance between pocket passes as a percentage of the tool diameter.</td></tr>
          <tr><td>Peck depth (mm)</td><td>0.1 – 20.0, default 1.0</td><td>Depth of each peck when drilling <code>DRILL*</code> holes; the tool retracts fully between pecks.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="presets">3. Built-in Process Presets</h2>
    <p>The preset dropdown at the top of the CAM tab starts with four tested starting points. Selecting one instantly fills all parameters:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Preset</th><th>Tool ⌀</th><th>Depth</th><th>Step-down</th><th>Feed</th><th>Plunge</th><th>Spindle</th><th>Tabs (count × width × thickness)</th></tr></thead>
        <tbody>
          <tr><td>Carbon fibre 3 mm · ⌀3</td><td>3 mm</td><td>3 mm</td><td>1.0 mm</td><td>800</td><td>300</td><td>12000</td><td>4 × 6.0 × 0.8 mm</td></tr>
          <tr><td>Carbon fibre 2 mm · ⌀2</td><td>2 mm</td><td>2 mm</td><td>0.7 mm</td><td>500</td><td>200</td><td>14000</td><td>4 × 5.0 × 0.6 mm</td></tr>
          <tr><td>Aluminium 3 mm · ⌀3</td><td>3 mm</td><td>3 mm</td><td>0.5 mm</td><td>400</td><td>120</td><td>14000</td><td>4 × 6.0 × 0.8 mm</td></tr>
          <tr><td>Acrylic 5 mm · ⌀3</td><td>3 mm</td><td>5 mm</td><td>1.5 mm</td><td>600</td><td>200</td><td>12000</td><td>4 × 8.0 × 1.0 mm</td></tr>
        </tbody>
      </table>
    </div>
    <div class="warn">
      <span class="tag">Caution</span>These values are starting points for typical hobby routers and small bits. Every machine, spindle and sheet of material is different: start with conservative feeds, do an air cut, and increase speed only after watching the first real cut.
    </div>

    <h2 id="custom">4. Saving Your Own Presets</h2>
    <ol class="steps">
      <li>Adjust the parameters (or start from a built-in preset) until the toolpath matches your material and bit.</li>
      <li>Click <strong>Save…</strong> next to the dropdown. Type a name in the <em>Save preset</em> dialog and confirm.</li>
      <li>Your preset appears in the dropdown and is saved to <code>~/Library/Application Support/FarisCAM/presets.json</code>, so it is available next launch.</li>
      <li>To remove a custom preset, select it and click the small <strong>✕</strong> button. Built-in presets cannot be deleted, and new presets may not reuse a built-in name (you get a message asking for another name).</li>
    </ol>

    <h2 id="calculation">5. How the Toolpath Is Calculated</h2>
    <ul class="checks">
      <li><strong>Radius compensation:</strong> every closed contour is offset by half the tool diameter with a geometric buffer — outward for outer contours and islands, inward for holes — so the finished part matches the drawing size.</li>
      <li><strong>Climb milling:</strong> outer contours and islands are cut counter-clockwise, holes clockwise, giving climb milling with a standard right-hand spiral bit.</li>
      <li><strong>Depth passes:</strong> the cut is split into passes at −step-down increments until <code>−cut_depth</code> is reached (the last pass is never deeper than needed). Between contours the tool retracts to Safe Z.</li>
      <li><strong>Tabs:</strong> on the outer contour, Tabs × Tab width positions are left as bridges on the final pass: the tool lifts to <code>−(cut_depth − tab_thickness)</code> over each tab segment, then resumes the full depth.</li>
      <li><strong>Order:</strong> features are machined in the order holes → islands → open lines → outer contours, picking the nearest feature first inside each group and starting at the nearest point of the loop, to keep rapid travel short.</li>
      <li><strong>Small features:</strong> a hole smaller than the tool cannot be cut; it is skipped and reported as a warning in the status bar and in the CAM toolpath.</li>
    </ul>

    <h2 id="strategies">6. Entry, Lead-in, Arcs, Pockets &amp; Drilling</h2>
    <ul class="checks">
      <li><strong>Ramp entry:</strong> instead of plunging straight down, the tool descends gradually while moving along the contour, reaching the pass depth after a distance set by Ramp angle. Short contours reach the depth within one loop; ramps use the plunge rate, the contour uses the feed rate.</li>
      <li><strong>Lead-in / lead-out:</strong> closed contours start at the midpoint of their longest straight segment with a short tangential lead-in and leave with a matching lead-out, so the entry point leaves no plunge mark on the wall.</li>
      <li><strong>Pockets:</strong> every closed loop on a <code>POCKET*</code> layer is offset inward by the tool radius and cleared with concentric rings spaced by Pocket stepover × tool diameter, from the inside out, layer by layer down to Pocket depth. Closed contours of other layers inside the pocket are kept as islands.</li>
      <li><strong>Peck drilling:</strong> every circle on a <code>DRILL*</code> layer is drilled at its centre in pecks of Peck depth down to Cut depth. GRBL has no G81/G83, so pecks are written as G0/G1 moves with a full retract between them.</li>
      <li><strong>Arcs:</strong> where the toolpath follows a curve, FarisCAM converts the straight segments into <code>G2</code>/<code>G3</code> moves with I/J centre offsets, splitting arcs longer than 180°. Set Arc tolerance to 0 for plain G0/G1 output.</li>
      <li><strong>Order:</strong> within one tool, drilling runs first, then pockets, then cutting; between tools the program is grouped by tool number (T1, T2, …).</li>
    </ul>

    <h2 id="tools">7. Tools, Fixtures &amp; Process Hints</h2>
    <p><strong>Tool assignment.</strong> The tool edited at the top of the CAM panel is always T1 (the primary tool). Below the numeric fields, three dropdowns — <strong>Cut tool</strong>, <strong>Pocket tool</strong>, <strong>Drill tool</strong> — choose which tool performs each operation; "T1 primary" uses the main fields. Click <strong>Tools…</strong> to open the tool table and add T2, T3, … with a name, diameter, flutes and type (Flat, Ball, Drill). T1 itself is not listed there; edit its diameter and flutes with the main fields. Assigning a different tool regenerates the toolpath in separate sections and exports the program  Each tool — T1 in the main fields and every T2+ row — has its own Stick-out, Flute length, Shank ⌀ and Holder.grouped by tool.</p>
    <p><strong>Fixtures / clamps.</strong> Click <strong>Fixtures…</strong> to add rectangular keep-out zones (X0, Y0, X1, Y1, Height). Any cutting move that drops below a fixture's height and comes within the tool radius of the rectangle — or a rapid below its height passing through it — is reported as a collision error with its line number. Leave the list empty if nothing stands above the plate.</p>
    <p><strong>Process hints.</strong> A hint bar under the fields updates as you type:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Icon</th><th>Meaning</th><th>What to do</th></tr></thead>
        <tbody>
          <tr><td>✖ error</td><td>Stick-out is not greater than Cut depth — the collet would touch the stock</td><td>Increase Stick-out or reduce Cut depth / step-down.</td></tr>
          <tr><td>✖ error</td><td>Flute length exceeds Stick-out — the holder would grip the flutes</td><td>Set Flute length to at most the stick-out, or increase Stick-out.</td></tr>
          <tr><td>⚠ warning</td><td>Cut depth is within 2 mm of the stick-out</td><td>Leave more stick-out for safe chip clearing.</td></tr>
          <tr><td>ℹ hint</td><td>Chip load = feed ÷ (spindle × flutes) is outside the range for the selected material</td><td>The message names the material, the current chip load and the suggested feed at the low or high boundary — use that value in the Feed field.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">8. Next Steps</h2>
    <ul class="checks">
      <li>Place multiple copies on one sheet: see <a href="nest.html">Nesting Parts on a Sheet</a>.</li>
      <li>Turn the toolpath into a <code>.nc</code> file: see <a href="export.html">Exporting G-code</a>.</li>
      <li>Play back and verify the program: see <a href="simulate.html">Simulation &amp; Checks</a>.</li>
    </ul>
    """,
}

CHAPTERS["nest"] = {
    "title": "Nesting Parts on a Sheet",
    "summary": "Use the Nest dialog to place several copies of the part on a sheet with margins, spacing and 90° rotation, and read the utilization result.",
    "lead": "Nesting repeats one part across a sheet so you can cut several copies in a single job. This chapter describes the Nest dialog, how FarisCAM arranges the copies and what the resulting status bar tells you.",
    "body": """
    <h2 id="dialog">1. Opening the Nest Dialog</h2>
    <p>Load the part you want to repeat, then click <strong>Nest…</strong> in the toolbar (it sits between "Fit view" and "Export G-code…"). The dialog asks for the sheet and the copy settings:</p>
    <figure class="shot">
      <img src="{{P}}images/nest-dialog.png" alt="FarisCAM Nest parts on sheet dialog">
      <figcaption><b>Figure 5-1</b>　Nest dialog: sheet size, edge margin, gap between parts, number of copies and 90° rotation</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Field (English UI)</th><th>Range / default</th><th>What it means</th></tr></thead>
        <tbody>
          <tr><td>Sheet width</td><td>10 – 3000 mm, default 300.0 mm</td><td>Width of your stock sheet along X.</td></tr>
          <tr><td>Sheet height</td><td>10 – 3000 mm, default 200.0 mm</td><td>Height of your stock sheet along Y.</td></tr>
          <tr><td>Margin</td><td>0 – 100 mm, default 5.0 mm</td><td>Clear border kept around the sheet edge. Remember the tool cuts outside the outer contour by the tool radius, so keep the margin at least the tool radius (plus a little safety).</td></tr>
          <tr><td>Gap between parts</td><td>0 – 100 mm, default 5.0 mm</td><td>Spacing between neighbouring parts. Should be at least the tool diameter so the cutter can pass between them (plus the tabs that stick out around each part).</td></tr>
          <tr><td>Copies</td><td>1 – 100, default 1</td><td>How many copies of the current part to place.</td></tr>
          <tr><td>Allow 90° rotation</td><td>Checked by default</td><td>Lets the arranger turn copies by 90° when that fits more of them on the sheet.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Press <strong>OK</strong> to compute the layout, or <strong>Cancel</strong> to keep the original part.</p>

    <h2 id="result">2. What You Get</h2>
    <p>FarisCAM arranges the copies with a shelf-based first-fit algorithm: parts are placed row by row, left to right, into the first shelf with free space, optionally rotated 90°. The result replaces the part on the canvas:</p>
    <figure class="shot">
      <img src="{{P}}images/nesting.png" alt="FarisCAM after nesting 3 parts on a 300 × 200 mm sheet">
      <figcaption><b>Figure 5-2</b>　Three nested copies on a 300 × 200 mm sheet: every copy has its own toolpath and holding tabs, and the status bar reports the utilization</figcaption>
    </figure>
    <ul class="checks">
      <li><strong>Canvas:</strong> each copy appears with its own contours, toolpaths and holding tabs. Use <kbd>F</kbd> to fit the whole sheet.</li>
      <li><strong>Status bar:</strong> starts with the nesting summary, for example <code>Nested: 3 parts on 300 × 200 mm · utilization 27.4%</code>, followed by the overall size and contour counts. Utilization is the total part area divided by the sheet area.</li>
      <li><strong>Unplaced copies:</strong> if some copies do not fit, a message reports how many could not be placed; increase the sheet size, reduce Margin / Gap, enable rotation or lower Copies.</li>
      <li><strong>No fit at all:</strong> if not even one part fits, a message explains it and the original part stays unchanged.</li>
      <li><strong>Export:</strong> the nested layout becomes a single toolpath and G-code job. "Export G-code…" defaults the file name to <code>nested.nc</code>; "Simulate G-code…" or "Run G-code on machine…" work on that file as usual.</li>
    </ul>

    <h2 id="tips">3. Tips for Good Layouts</h2>
    <ul class="checks">
      <li><strong>Keep the cutter in mind:</strong> the offset toolpath lies half a tool diameter <em>outside</em> each outer contour, and the tabs stick out even further; a Margin and Gap that ignore this can push the path off the sheet edge or into a neighbour.</li>
      <li><strong>Rotate first:</strong> keeping "Allow 90° rotation" on is almost always beneficial for elongated parts.</li>
      <li><strong>One part type at a time:</strong> nesting repeats the currently loaded part. To mix different parts, nest them in separate jobs (or import a DXF that already contains all of them).</li>
      <li><strong>Check utilization:</strong> a low percentage is fine for tiny batches; for production, try a different sheet size to raise it.</li>
    </ul>

    <h2 id="workflow">4. Full Nested Job in Four Steps</h2>
    <ol class="steps">
      <li>Open or load the part and choose the process preset in <strong>Inspector → CAM</strong>.</li>
      <li>Click <strong>Nest…</strong>, enter sheet size, margin, gap and copies, then <strong>OK</strong>.</li>
      <li>Click <strong>Export G-code…</strong> and save the <code>nested.nc</code> file.</li>
      <li>Click <strong>Simulate G-code…</strong>, open <code>nested.nc</code>, play it back and check the results before cutting.</li>
    </ol>

    <h2 id="next">5. Next Steps</h2>
    <ul class="checks">
      <li>Learn what goes into the <code>.nc</code> file: see <a href="export.html">Exporting G-code</a>.</li>
      <li>Verify the nested program: see <a href="simulate.html">Simulation &amp; Checks</a>.</li>
    </ul>
    """,
}

CHAPTERS["export"] = {
    "title": "Exporting G-code",
    "summary": "Export the current part or nested layout as a GRBL-compatible .nc file, understand what is inside it, and know which checks to run before cutting.",
    "lead": "Exporting is the moment the drawing becomes a machine program. This chapter shows how to save the .nc file, what the generated G-code contains and which checks you should always do before sending it to a router.",
    "body": """
    <h2 id="export">1. Export Steps</h2>
    <ol class="steps">
      <li>Make sure the part, nesting layout and CAM parameters are what you want — the export always regenerates the toolpath from the current values.</li>
      <li>Click <strong>Export G-code…</strong> in any of its three places: the toolbar, the burgundy button at the bottom of the CAM tab, or <strong>File → Export G-code…</strong> (<kbd>⌘S</kbd>).</li>
      <li>In the save dialog choose a folder and file name. The suggested name comes from the drawing: a DXF named <code>quad_plate.dxf</code> suggests <code>quad_plate.nc</code>; the demo part suggests <code>demo_plate.nc</code>; a nested layout suggests <code>nested.nc</code>.</li>
      <li>Press Save. The status bar shows <code>Saved /path/to/file.nc</code>; if you cancel the dialog, nothing is written.</li>
    </ol>

    <h2 id="format">2. What's Inside the File</h2>
    <p>The output is plain-text G-code in the GRBL dialect, readable in any text editor. The first lines are comments with the process information, followed by the program:</p>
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
        <thead><tr><th>Code</th><th>Meaning in a FarisCAM file</th></tr></thead>
        <tbody>
          <tr><td><code>%</code></td><td>Program start / end marker (GRBL accepts it and ignores it).</td></tr>
          <tr><td><code>( … )</code></td><td>Comments: app name, file name, tool diameter, depths, feed rates and tab settings for quick reference.</td></tr>
          <tr><td><code>G21</code> / <code>G90</code> / <code>G17</code> / <code>G94</code></td><td>Millimetres, absolute coordinates, XY plane, feed rate per minute.</td></tr>
          <tr><td><code>M3 S12000</code></td><td>Spindle on clockwise at the chosen RPM.</td></tr>
          <tr><td><code>G0 Z5.000</code> / <code>G0 X… Y… Z…</code></td><td>Rapid travel at Safe Z between contours and to the start of the next feature.</td></tr>
          <tr><td><code>G1 Z… F…</code></td><td>Plunge into the material at the Plunge rate.</td></tr>
          <tr><td><code>G1 X… Y…</code></td><td>Linear cutting move at the Feed rate (the F word is omitted when it has not changed).</td></tr>
          <tr><td><code>M5</code> / <code>M30</code></td><td>Spindle off, end of program.</td></tr>
        </tbody>
      </table>
    </div>
    <p>FarisCAM writes linear <code>G0</code>/<code>G1</code> moves plus fitted <code>G2</code>/<code>G3</code> arcs, modal words are omitted on purpose to keep files compact, and coordinates are rounded to 0.001 mm. With more than one tool, each tool gets its own section behind an M0 pause (or Tn M6). The bundled <code>examples/quad_plate_cf3.nc</code> was produced this way from <code>examples/quad_plate.dxf</code> with the "Carbon fibre 3 mm · ⌀3" preset.</p>

    <h2 id="safety">3. Before You Cut</h2>
    <div class="warn">
      <span class="tag">Caution</span>Always preview the toolpath and run <strong>Simulate G-code…</strong> on the exported file before sending it to a machine. Check that tool diameter, cut depth and tabs match the real sheet and bit. Never skip the checks simply because a file exported without errors — export only proves the G-code could be written, not that the cutter will survive it.
    </div>
    <ul class="checks">
      <li><strong>Tool and depth:</strong> the values in the header comments must match the bit in the spindle and the thickness of the sheet.</li>
      <li><strong>Origin:</strong> G-code coordinates are relative to the machine work origin (X0 Y0 Z0 = top surface of the plate). Set the origin on the Machine tab before running.</li>
      <li><strong>Tabs:</strong> for through cuts keep a few tabs so the part does not jump loose on the final pass.</li>
      <li><strong>Simulation:</strong> confirm "✓ No issues" and watch the playback for unexpected rapids or air cuts.</li>
    </ul>

    <h2 id="posts">4. Post-processors &amp; Export Checks</h2>
    <p>At the bottom of the CAM tab, <strong>Post-processor</strong> chooses the G-code dialect:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Post-processor</th><th>Header / footer</th><th>Tool change</th></tr></thead>
        <tbody>
          <tr><td>GRBL 1.1 / FluidNC (default)</td><td><code>%</code>, G21 G90 G17 G94, M5 M30, <code>%</code></td><td>M5, comment, <code>M0</code> pause for a manual change — or tick <strong>Emit Tn M6 tool change</strong> to output <code>Tn M6</code> instead</td></tr>
          <tr><td>LinuxCNC</td><td><code>%</code>, G21 G90 G17 G94 G40 G49 G80 G54, M2, <code>%</code></td><td><code>Tn M6</code> before each tool section</td></tr>
          <tr><td>Fanuc</td><td><code>%</code>, <code>O1234 (FARISCAM)</code>, G21 G17 G40 G49 G80 G90 G94, G91 G28 Z0. / G90, M30, <code>%</code></td><td><code>Tn M6</code> + <code>G43 Hn</code> before each tool section</td></tr>
        </tbody>
      </table>
    </div>
    <p>Selecting <strong>Fanuc</strong> shows a <strong>Program number (O)</strong> field (1 – 9999, default 1000). With more than one tool, the program is split into one section per tool in ascending tool order; single-tool programs have no tool-change lines at all.</p>
    <p>Every export is linted: the status bar shows <code>Saved …</code> when clean, or <code>Exported file.nc with N check issue(s): …</code> with the first problem. The lint covers unsupported GRBL codes (G41/G42, G43/G44, G81/G83, M6, bare T words, G18/G19, unknown G codes) and each dialect's invariants (% start/end, O number, G40 G49 G80, G28, Tn M6, M2/M30).</p>

    <h2 id="projects">5. Project Files</h2>
    <p>Use <strong>File → Save project…</strong> (<kbd>⌘⇧S</kbd>) to store everything in a single <code>.fariscam</code> JSON file and <strong>File → Open project…</strong> (<kbd>⌘⇧O</kbd>) to restore it later. <strong>File → Recent projects</strong> lists the last eight project files you saved or opened.</p>
    <ul class="checks">
      <li><strong>What is saved:</strong> the drawing source (the path of the DXF file, or the built-in example part), every CAM parameter, the tool table and tool assignments, fixtures, and the post-processor options.</li>
      <li><strong>DXF projects:</strong> the DXF path is stored as an absolute path; if the file has moved or been deleted when you open the project, FarisCAM warns you instead of loading the wrong drawing.</li>
      <li><strong>Simulator state:</strong> a loaded G-code program is not part of the project; after opening a project you are back to the live toolpath preview.</li>
    </ul>

    <h2 id="regen">6. Changing Something Afterwards</h2>
    <p>If you loaded a program in the simulator, the live toolpath preview is switched off. Changing the part, selecting a preset or editing any CAM parameter clears the simulator program and returns to the live green toolpath preview. Simply export again after any change, or save the whole setup as a project file (see Project Files above) so you can reopen it next time.</p>

    <h2 id="next">7. Next Steps</h2>
    <ul class="checks">
      <li>Check the exported program in detail: see <a href="simulate.html">Simulation &amp; Checks</a>.</li>
      <li>Send it to a controller: see <a href="machine.html">GRBL / FluidNC Machine Control</a>.</li>
      <li>Pick up the example files in the repository's <code>examples/</code> folder.</li>
    </ul>
    """,
}

CHAPTERS["simulate"] = {
    "title": "Simulation & Checks",
    "summary": "Load a .nc file, play it back with the Simulation dock, and read the automatic checks for soft limits, rapid collisions, depths and air cuts.",
    "lead": "The simulator is your safety net: it replays any G-code file before the machine does. This chapter explains how to load a program, how the playback controls work and what each automatic check means.",
    "body": """
    <h2 id="open">1. Loading a Program</h2>
    <p>Click <strong>Simulate G-code…</strong> in the toolbar or <strong>File → Simulate G-code…</strong>, then choose a <code>.nc</code> or <code>.gcode</code> file — for a first try use the bundled <code>examples/quad_plate_cf3.nc</code>, or a file you exported yourself. When the file is loaded:</p>
    <ul class="checks">
      <li>The status bar reports <code>Loaded quad_plate_cf3.nc: 1645 moves, 0 issue(s)</code>.</li>
      <li>The canvas switches to the program path, with the tool marker at the start; the live toolpath preview checkbox is switched off automatically.</li>
      <li>The bottom <strong>Simulation</strong> dock becomes active: its buttons, slider and speed selector were greyed out until now.</li>
      <li>The check results appear below the playback row.</li>
    </ul>

    <h2 id="controls">2. Playback Controls</h2>
    <figure class="shot">
      <img src="{{P}}images/simulation.png" alt="FarisCAM simulation dock playing back quad_plate_cf3.nc at 42%">
      <figcaption><b>Figure 7-1</b>　Simulation playback at 42%: executed moves are bright, remaining moves are dim, the ivory crosshair follows the tool, and the check line reports no issues</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Control</th><th>What it does</th></tr></thead>
        <tbody>
          <tr><td>⏮ Restart</td><td>Jumps back to the start of the program and resets the tool marker and time to 0:00.</td></tr>
          <tr><td>▶ Play / Pause</td><td>Starts and pauses playback; the button shows ▶ or ⏸ accordingly. When the end is reached the tool stops at the last move.</td></tr>
          <tr><td>⏭ Next move</td><td>Advances exactly one G-code move for close inspection (rapid or cut).</td></tr>
          <tr><td>Timeline slider</td><td>Scrubs the playback: drag or click to jump to any time in the program; the canvas updates to the tool position at that time.</td></tr>
          <tr><td>Time readout</td><td>Elapsed time / total estimated time, in <code>m:ss</code> format, e.g. <code>2:10 / 5:11</code>.</td></tr>
          <tr><td>Z readout</td><td>Current tool height, e.g. <code>Z: -1.00</code>; useful against the contour layers.</td></tr>
          <tr><td>Speed selector</td><td>Playback speed: 1×, 5×, 10×, 25× (default), 100× or 300×. Playback time is estimated from the feed rates and plunge rates in the file.</td></tr>
        </tbody>
      </table>
    </div>
    <p>On the canvas, executed cutting moves are drawn in mint green, remaining moves are dimmed, and rapid moves are dashed grey. The ivory crosshair marks where the tool is at the current playback time.</p>

    <h2 id="checks">3. Automatic Checks</h2>
    <p>Each time a file is loaded, FarisCAM checks the program using the currently loaded part and the current CAM cut depth. Issues are listed in the dock with an icon and the G-code line number:</p>
    <figure class="shot">
      <img src="{{P}}images/simulation-issues.png" alt="FarisCAM simulation showing three issues">
      <figcaption><b>Figure 7-2</b>　A deliberately broken test program: the dock lists errors (✖) and hints (ℹ) with their line numbers</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Icon / severity</th><th>Message (English UI)</th><th>What it means and what to do</th></tr></thead>
        <tbody>
          <tr><td>✖ error</td><td>exceeds soft limits</td><td>A move goes outside the simulator's safe travel box (X or Y beyond ±300 mm, Z outside −50 … 100 mm). Check the program origin and nesting sheet; edit the program if needed.</td></tr>
          <tr><td>✖ error</td><td>rapid move below material top crosses the workpiece</td><td>A G0 travel at negative Z crosses the loaded part — the tool would crash into the material. Fix the toolpath / raise Safe Z / check the program.</td></tr>
          <tr><td>✖ error</td><td>rapid XY move below Z0</td><td>A G0 travel at negative Z while no part is loaded; with a part loaded this is reported as the message above instead.</td></tr>
          <tr><td>⚠ warning</td><td>cuts below plate bottom (Z &lt; −3)</td><td>A cutting move goes deeper than the current CAM <strong>Cut depth</strong> (here 3 mm). Usually the program was generated with a different preset: select the matching preset before loading the file.</td></tr>
          <tr><td>ℹ hint</td><td>N cutting move(s) above the plate top (Z ≥ 0) cut air</td><td>One or more cutting moves stay at or above Z0, removing no material. Harmless but wasteful — check the toolpath or program.</td></tr>
          <tr><td>⚠ warning</td><td>Parser warnings (unsupported M-code ignored, unsupported G-code ignored, plane selection, G93, invalid arc, no feed rate, no spindle speed)</td><td>Lines the simulator could not interpret exactly as intended; review the mentioned line numbers in the program.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Up to four issues are shown at once; if there are more, a final line says <code>… and N more</code>. When the program is clean, the label reads for example <code>✓ No issues · 1645 moves · cut 1358 mm / travel 155 mm</code>, where <em>cut</em> is the total cutting distance and <em>travel</em> is the total rapid distance — handy for estimating machining time and wear.</p>

    <h2 id="extra">4. Fixtures, Process Hints &amp; GRBL Lint</h2>
    <ul class="checks">
      <li><strong>Fixture collisions:</strong> when fixtures are defined on the CAM tab, every cutting move that dips below a fixture's height inside its rectangle (inflated by the tool radius) is reported as an error "collides with fixture #N (height H mm)" at the first offending line.</li>
      <li><strong>Process issues:</strong> stick-out and chip-load problems from the CAM tab are listed together with the program checks; they have no line number because they concern the process settings, not a line of G-code.</li>
      <li><strong>GRBL lint:</strong> instructions GRBL 1.1 cannot run — G41/G42 cutter compensation, G43/G44 tool length offset, G73/G81/G82/G83/G98/G99 canned cycles, M6 / T tool changes, G18/G19 plane select, G93 inverse time and any unknown G code — are listed as warnings with their line number, while G40, G43.1, G49, G54–G59, G61, G80, G91.1 and G94 are accepted silently.</li>
    </ul>

    <h2 id="issues">5. Working Through Issues</h2>
    <ol class="steps">
      <li><strong>Match the context.</strong> The checks compare the file against the part loaded on the canvas and the current CAM cut depth. Before simulating, load the same DXF (or Demo part) and the same preset you used to export.</li>
      <li><strong>Start with ✖ errors.</strong> Any error means the machine would move out of bounds or crash; regenerate the file with safer parameters or inspect the listed line.</li>
      <li><strong>Review ⚠ warnings.</strong> "cuts below plate bottom" almost always disappears after choosing the right preset; parser warnings point to hand-edited or foreign G-code.</li>
      <li><strong>Use hints and stats.</strong> Air-cut hints and cut / travel lengths tell you whether the job is efficient and whether anything is missing.</li>
      <li><strong>Play it back.</strong> Run the playback at 25× or 100× and watch the marker order: holes first, then the outer contour with tabs — the same order the real machine will follow.</li>
    </ol>

    <h2 id="next">6. Next Steps</h2>
    <ul class="checks">
      <li>Send a verified file to the machine: see <a href="machine.html">GRBL / FluidNC Machine Control</a>.</li>
      <li>Need to fix the toolpath or export settings? See <a href="toolpath.html">Toolpaths &amp; Process Presets</a> and <a href="export.html">Exporting G-code</a>.</li>
      <li>Debugging a check message? See <a href="faq.html">Troubleshooting &amp; FAQ</a>.</li>
    </ul>
    """,
}

CHAPTERS["machine"] = {
    "title": "GRBL / FluidNC Machine Control",
    "summary": "Connect a GRBL / FluidNC controller over USB serial, stream a verified job with live state and progress, and use pause, homing, zeroing, E-STOP and unlock.",
    "lead": "If you have a GRBL or FluidNC CNC router, the Machine tab lets you run a job straight from FarisCAM without extra sender software. This chapter covers connecting, streaming, every control button and the safety rules that go with real cutting.",
    "body": """
    <div class="warn">
      <span class="tag">Safety first</span>A CNC router is a real machine: an incorrect zero, a loose clamp or a wrong tool length can break the bit, the workpiece or the machine. Always simulate first, do an air cut before cutting material, keep the physical emergency stop within reach, and never leave a running job unattended. The software E-STOP button sends a soft reset — it is not a replacement for a hardware emergency stop.
    </div>

    <h2 id="connect">1. Connecting to the Controller</h2>
    <ol class="steps">
      <li>Connect the control board (GRBL 1.1 or FluidNC) to the Mac with a USB data cable, then power the machine.</li>
      <li>Open the right-hand Inspector and click the <strong>Machine</strong> tab.</li>
      <li>Pick your controller in the <strong>port dropdown</strong> (for example <code>/dev/cu.usbserial-…</code>). If the list is empty it shows "(no serial ports found)": click the small <strong>⟳</strong> refresh button after plugging the cable in, close other serial programs (Arduino IDE, Candle, etc.), and try a different cable or a direct USB port.</li>
      <li>Choose the <strong>baud rate</strong>: 115200 is the GRBL default and works for most boards; FluidNC usually uses 115200 as well. Other choices are 250000, 230400 and 57600.</li>
      <li>Click <strong>Connect</strong>. The button turns into "Disconnect" and the readouts start updating: <strong>State</strong> (Idle / Run / Hold / Alarm …), <strong>Position</strong> (X, Y, Z), and <strong>Feed / S</strong> (live feed rate and spindle speed).</li>
    </ol>
    <p>Right after connecting, FarisCAM sends <code>$I</code> and <code>$$</code>. The controller's firmware version and its real travel limits (<code>$130</code> X, <code>$131</code> Y, <code>$132</code> Z) appear in the <strong>Controller</strong> row; while connected, the simulator's soft-limit check uses those travel values instead of the default 300 mm.</p>
    <figure class="shot">
      <img src="{{P}}images/machine-panel.png" alt="FarisCAM Inspector Machine tab">
      <figcaption><b>Figure 8-1</b>　The Machine tab: port selector and refresh, baud rate and Connect, live readouts, job progress, and the job / homing / zero / E-STOP buttons</figcaption>
    </figure>
    <p>All command buttons except Connect are greyed out until the controller is connected. While a job is streaming, only Pause, Resume and E-STOP are available.</p>

    <h2 id="run">2. Sending a Program</h2>
    <ol class="steps">
      <li>Connect to the controller (see above).</li>
      <li>Click <strong>Run G-code on machine…</strong> (or <strong>File → Run G-code on machine…</strong>), then select the <code>.nc</code> file you exported and verified in the simulator.</li>
      <li>The job starts streaming line by line with GRBL's character-count flow control, so the controller's buffer is never overrun. The progress bar fills and the label shows something like <code>Sending… 240 / 1658 lines</code>.</li>
      <li>When the last line is acknowledged the label reads <code>Done ✓ (N lines)</code>. If the controller reports an error the label shows <code>Error ✖ — press E-STOP, then Unlock $X</code>.</li>
    </ol>
    <p>If the job stops because of an alarm, click <strong>E-STOP</strong> (soft reset), fix the cause, then <strong>Unlock $X</strong> to clear the alarm state before running again.</p>

    <h2 id="controls">3. Control Buttons</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Button (English UI)</th><th>G-code / action</th><th>When it is enabled</th></tr></thead>
        <tbody>
          <tr><td>Connect / Disconnect</td><td>Opens / closes the serial port and starts / stops status polling.</td><td>Always (port chosen).</td></tr>
          <tr><td>Run G-code on machine…</td><td>Choose a <code>.nc</code> / <code>.gcode</code> file and stream it to the controller.</td><td>Connected and no job running.</td></tr>
          <tr><td>Pause</td><td>Feed hold (<code>!</code>) — pauses the motion while keeping the position.</td><td>Connected (during a job).</td></tr>
          <tr><td>Resume</td><td>Cycle start (<code>~</code>) — resumes after Pause.</td><td>Connected (during a job).</td></tr>
          <tr><td>$H Home</td><td>Runs the homing cycle to the limit switches.</td><td>Connected and no job running.</td></tr>
          <tr><td>Zero XY</td><td><code>G10 L20 P1 X0 Y0</code> — sets the current X/Y position as work zero.</td><td>Connected and no job running.</td></tr>
          <tr><td>Zero Z</td><td><code>G10 L20 P1 Z0</code> — sets the current Z position as work zero (top of the plate).</td><td>Connected and no job running.</td></tr>
          <tr><td>E-STOP</td><td>Soft reset (Ctrl-X) — aborts motion immediately and puts GRBL into its reset state.</td><td>Connected.</td></tr>
          <tr><td>Unlock $X</td><td>Clears the GRBL alarm lock after checking that the machine is safe.</td><td>Connected and no job running.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="flow">4. Recommended First Job Checklist</h2>
    <ol class="steps">
      <li>Simulate the <code>.nc</code> file in FarisCAM and confirm there are no ✖ errors.</li>
      <li>Clamp the sheet firmly, insert the correct bit and check its tightness.</li>
      <li>Power the machine, connect in the Machine tab and run <strong>$H Home</strong> (if your machine has limit switches; otherwise jog it manually to a known safe corner).</li>
      <li>Jog to the desired work origin, press <strong>Zero XY</strong>; touch the bit to the top of the sheet and press <strong>Zero Z</strong>.</li>
      <li>Do an <strong>air cut</strong> with the tool raised (or without material): use <strong>Run G-code on machine…</strong> and keep a hand near the E-STOP; verify the tool traces around the part and returns to Safe Z.</li>
      <li>Start the real cut, watch the first passes and dust extraction, and pause with <strong>Pause</strong> if anything sounds or looks wrong.</li>
      <li>When done, the spindle stops (M5) and the tool retracts; remove the part and clean the tabs.</li>
    </ol>

    <h2 id="safety">5. Safety and Limitations</h2>
    <ul class="checks">
      <li>The E-STOP button is a <strong>software soft reset</strong>; a physical emergency stop that cuts motor power is still the only truly safe stop.</li>
      <li>FarisCAM checks soft limits on the Mac while simulating, not the controller's own hard/soft limits — set the travel limits in your GRBL / FluidNC configuration too.</li>
      <li>FarisCAM only opens the serial port when you click Connect; when you close the window or click Disconnect the port is released.</li>
      <li>Always use the same FarisCAM version and settings for simulation and for the machine run; if you changed a parameter in between, export and simulate again.</li>
    </ul>

    <h2 id="next">6. Next Steps</h2>
    <ul class="checks">
      <li>Change the interface language or theme: see <a href="appearance.html">Appearance, Language &amp; Shortcuts</a>.</li>
      <li>Cannot connect or a job fails? See <a href="faq.html">Troubleshooting &amp; FAQ</a>.</li>
    </ul>
    """,
}

CHAPTERS["appearance"] = {
    "title": "Appearance, Language & Shortcuts",
    "summary": "Light and dark themes that follow macOS, the six interface languages with right-to-left Arabic, all keyboard and mouse shortcuts, and About.",
    "lead": "FarisCAM is meant to feel like a native Mac app. This chapter covers the light and dark appearance, the six interface languages and the keyboard and mouse shortcuts that make cutting work faster.",
    "body": """
    <h2 id="theme">1. Light and Dark Appearance</h2>
    <p>FarisCAM follows the macOS appearance automatically: switch your Mac between Light and Dark mode (System Settings → Appearance) and the app updates immediately — cream surface, burgundy accent and gold details in light mode; deep charcoal with the same refined palette in dark mode. The drawing canvas stays dark in both themes so contours and toolpaths keep good contrast.</p>
    <figure class="shot">
      <img src="{{P}}images/dark-theme.png" alt="FarisCAM in dark appearance">
      <figcaption><b>Figure 9-1</b>　Dark appearance: the same demo part and toolpath with the dark palette</figcaption>
    </figure>

    <h2 id="language">2. Six Interface Languages</h2>
    <p>FarisCAM is available in six languages: <strong>简体中文, English, العربية, Deutsch, Français, Español</strong>. Arabic switches the whole layout to right-to-left.</p>
    <ul class="checks">
      <li><strong>Default:</strong> FarisCAM follows your macOS system language on launch. If that language is not one of the six, it uses <strong>English</strong>. There is no first-launch language picker.</li>
      <li><strong>Change anytime:</strong> choose <strong>View → Language → 简体中文</strong> (or English / العربية / Deutsch / Français / Español). The entire interface — toolbar, menus, panels, dialogs, status messages and simulation check results — updates instantly.</li>
      <li><strong>Remembered:</strong> a manually chosen language is saved to your preferences (<code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code>, key <code>ui/language</code>) and used on the next launch instead of the system language.</li>
      <li><strong>Back to system language:</strong> if you want FarisCAM to follow macOS again, delete the <code>ui/language</code> preference (for example: <code>defaults delete com.fariscam.FarisCAM ui/language</code> in Terminal) and restart the app.</li>
    </ul>
    <p>The screenshots in this guide use the English interface; the other languages show the same layout and controls with translated labels.</p>

    <h2 id="shortcuts">3. Keyboard and Mouse Shortcuts</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Shortcut</th><th>Action</th><th>Where</th></tr></thead>
        <tbody>
          <tr><td><kbd>⌘O</kbd></td><td>Open DXF… — load a drawing</td><td>File menu / toolbar</td></tr>
          <tr><td><kbd>⌘S</kbd></td><td>Export G-code… — save the current toolpath as <code>.nc</code></td><td>File menu / toolbar / CAM tab</td></tr>
          <tr><td><kbd>F</kbd></td><td>Fit view — fit the part or loaded program into the canvas</td><td>View menu / toolbar</td></tr>
          <tr><td><kbd>⌘Q</kbd></td><td>Quit FarisCAM</td><td>File menu</td></tr>
          <tr><td>Mouse wheel</td><td>Zoom the canvas in and out</td><td>Canvas</td></tr>
          <tr><td>Left-button drag</td><td>Pan the canvas</td><td>Canvas</td></tr>
          <tr><td>Hover</td><td>Live cursor coordinates in millimetres at the bottom right</td><td>Canvas → status bar</td></tr>
          <tr><td>Click a screenshot</td><td>Enlarge it in a lightbox (click again or press <kbd>Esc</kbd> to close)</td><td>This guide</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="about">4. About and Privacy</h2>
    <p><strong>Help → About FarisCAM</strong> shows the application name and version (<code>0.4.0</code>). FarisCAM works completely locally: it opens a serial port only when you click Connect, and nothing is uploaded anywhere. Interface preferences live in <code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code>; custom presets live in <code>~/Library/Application Support/FarisCAM/presets.json</code>. DXF drawings and exported G-code stay exactly where you save them.</p>

    <h2 id="next">5. Next Steps</h2>
    <ul class="checks">
      <li>Look up a problem: see <a href="faq.html">Troubleshooting &amp; FAQ</a>.</li>
      <li>Back to the overview: see <a href="overview.html">Interface Overview &amp; Quick Start</a>.</li>
    </ul>
    """,
}

CHAPTERS["faq"] = {
    "title": "Troubleshooting & FAQ",
    "summary": "The complete workflow on one page, a pre-cut checklist, and fixes for the most common DXF, toolpath, simulation, machine and language problems.",
    "lead": "This chapter collects the questions new users ask most often: one-page workflow, a safety checklist before cutting, and a symptom → cause → fix table for DXF import, toolpath, simulation, machine connection and language issues.",
    "body": """
    <h2 id="flow">1. The Complete Workflow at a Glance</h2>
    <ol class="steps">
      <li><strong>Draw the part</strong> in a CAD program as closed 2D outlines and holes, and export a DXF (units set, geometry in Model Space).</li>
      <li><strong>Open DXF…</strong> (<kbd>⌘O</kbd>) in FarisCAM; confirm size and contour counts in the status bar (<code>outer / holes / islands / open</code>).</li>
      <li><strong>Choose a preset</strong> in <strong>Inspector → CAM</strong> (for example "Carbon fibre 3 mm · ⌀3") and adjust tool diameter, cut depth, step-down, feeds, spindle and tabs as needed.</li>
      <li><strong>Optional — Nest…:</strong> repeat the part on your sheet size with margin, gap and copies.</li>
      <li><strong>Export G-code…</strong> (<kbd>⌘S</kbd>) to save the <code>.nc</code> file.</li>
      <li><strong>Simulate G-code…</strong>: open the exported file, play it back, and clear every ✖ error.</li>
      <li><strong>Optional — Machine tab:</strong> connect by USB, set the work origin (Zero XY / Zero Z), then <strong>Run G-code on machine…</strong> and select the verified file.</li>
    </ol>
    <div class="tip">
      <span class="tag">Tip</span>You can do steps 1–6 with nothing but a Mac. Only step 7 needs a GRBL / FluidNC router.
    </div>

    <h2 id="checklist">2. Pre-Cut Checklist</h2>
    <ul class="checks">
      <li>Tool diameter in FarisCAM equals the bit actually in the spindle.</li>
      <li>Cut depth equals the sheet thickness for through cuts; tabs are enabled (4 tabs of 6–8 mm width are a good default) and thinner than the sheet.</li>
      <li>Step-down, feed and plunge suit the material (see the built-in presets as a starting point).</li>
      <li>If nesting: Margin and Gap are large enough for the tool radius and any tabs.</li>
      <li>Simulation reports "✓ No issues" and no unexpected air cuts.</li>
      <li>Machine: sheet clamped, work origin (Zero XY / Zero Z) set to the top of the sheet, physical E-STOP within reach, first pass done as an air cut.</li>
    </ul>

    <h2 id="common">3. Common Problems &amp; Fixes</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Symptom</th><th>Likely cause</th><th>What to do</th></tr></thead>
        <tbody>
          <tr><td>Part is the wrong size after import</td><td>DXF units not set or wrong</td><td>Set units in CAD and re-export; check the <code>W × H</code> in the status bar against the real dimensions.</td></tr>
          <tr><td>"No geometry" or nothing appears</td><td>Drawing only contains entities FarisCAM ignores, or geometry is in blocks / paper space / 3D</td><td>Move geometry to Model Space, explode blocks, use 2D LINE / LWPOLYLINE / CIRCLE / ARC / ELLIPSE / SPLINE entities.</td></tr>
          <tr><td>Contours show <code>open</code> instead of outer / holes</td><td>Gap in a polyline or arc chain</td><td>Close the loop in CAD (join, close, snap endpoints) and re-export.</td></tr>
          <tr><td>"hole loop skipped: too small for ⌀X mm tool"</td><td>The hole is smaller than the cutter</td><td>Use a smaller tool diameter or leave that hole out.</td></tr>
          <tr><td>Warning "cuts below plate bottom (Z &lt; −…)"</td><td>The CAM <strong>Cut depth</strong> is smaller than the depth in the program</td><td>Select the preset that was used for the export (or set Cut depth to the sheet thickness) before clicking Simulate G-code….</td></tr>
          <tr><td>"exceeds soft limits" in the simulator</td><td>Coordinates beyond ±300 mm in X/Y or out of the Z range</td><td>Check the CAD position / nesting sheet size; keep the program inside the check box or move it to the expected area.</td></tr>
          <tr><td>Machine tab shows "(no serial ports found)"</td><td>Cable, driver, or the port is in use by another program</td><td>Use a USB data cable and a direct port, quit Arduino IDE / Candle / other senders, close and reopen the machine or click ⟳, then pick the new port.</td></tr>
          <tr><td>Job stops with an error</td><td>Controller alarm (limit switch, reset, bad line)</td><td>Click <strong>E-STOP</strong> (soft reset), investigate, then <strong>Unlock $X</strong> and run again after checking the file.</td></tr>
          <tr><td>macOS blocks the first launch</td><td>Ad-hoc signature, not notarized</td><td>Click <strong>Done</strong> and run <code>xattr -dr com.apple.quarantine /Applications/FarisCAM.app</code>, then reopen. See <a href="install.html">Installing, Launching &amp; Files</a>.</td></tr>
          <tr><td>Wrong interface language</td><td>FarisCAM follows the system language until you pick one</td><td>Use <strong>View → Language → 简体中文 / English / …</strong>; the choice is remembered. See <a href="appearance.html">Appearance, Language &amp; Shortcuts</a>.</td></tr>
          <tr><td>Cannot delete a preset / cannot save a preset name</td><td>Built-in presets are protected; duplicate names are rejected</td><td>Only custom presets (saved with <strong>Save…</strong>) can be deleted with ✕; choose a different name if it clashes with a built-in preset.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">4. Learn More</h2>
    <ul class="checks">
      <li>Project home and downloads: <a href="https://github.com/Kboushi/fariscam" target="_blank" rel="noopener">github.com/Kboushi/fariscam</a>; latest DMG under Releases.</li>
      <li>Command-line build and icon regeneration: see <a href="install.html">Installing, Launching &amp; Files</a>.</li>
      <li>Example files: <code>examples/quad_plate.dxf</code> and <code>examples/quad_plate_cf3.nc</code> in the repository.</li>
      <li>Still stuck? Check the relevant chapter: <a href="overview.html">Quick Start</a>, <a href="dxf.html">DXF import</a>, <a href="toolpath.html">Toolpaths</a>, <a href="nest.html">Nesting</a>, <a href="export.html">Export</a>, <a href="simulate.html">Simulation</a>, <a href="machine.html">Machine control</a>.</li>
    </ul>
    """,
}

import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from fariscam_docs_3d import CHAPTERS_3D
CHAPTERS["threed"] = CHAPTERS_3D['en']
