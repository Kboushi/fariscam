UI = {
    "meta_description": "Manual de usuario de FarisCAM, aplicación de escritorio macOS de CAD y CAM 2D/3D: capítulos ilustrados por función, con capturas en interfaz inglesa y guías paso a paso.",
    "brand_sub": "Manual de usuario",
    "nav_aria": "Cambiar índice",
    "quick": "Inicio rápido",
    "groups": {
        "start": "Para empezar",
        "workflow": "El flujo principal",
        "run": "Verificar y mecanizar",
        "threed": "CAD y CAM 3D",
        "reference": "Ajustes y referencia",
    },
    "footer": "Manual de FarisCAM · para FarisCAM v0.4.0 · capturas en interfaz inglesa",
    "back": "← Anterior",
    "next": "Siguiente →",
    "home": "Inicio del manual",
    "hero_eyebrow": "FARISCAM v0.4.0 · MANUAL DE USUARIO",
    "hero_title": "Manual de usuario de FarisCAM",
    "hero_p": "FarisCAM es una aplicación de escritorio macOS de CAD y CAM 2D/3D para cortar chapa y fresar en 3D con CNC. Este manual tiene 11 capítulos independientes e ilustrados que te llevan paso a paso de un dibujo DXF a una máquina: qué hacer primero y qué hacer después, incluido el envío directo a tu fresadora GRBL / FluidNC.",
    "hero_tags": [
        "Importación DXF y análisis de contornos",
        "Trayectorias y preajustes de proceso",
        "Anidado en chapa",
        "Exportación de G-code compatible con GRBL",
        "Simulación y comprobación del programa",
        "Control de máquina GRBL / FluidNC",
        "Modelado CAD 3D y CAM 3D",
        "Seis idiomas de interfaz",
    ],
    "hero_img_alt": "Vista general de la ventana principal de FarisCAM con 7 llamadas numeradas",
    "hero_caption": "<b>Vista general de la interfaz</b>: los siete números de la imagen señalan, en orden, la barra de herramientas, el lienzo, las pestañas del inspector, el panel de preajuste y parámetros, la casilla de vista previa y el botón de exportación, el panel de simulación y la barra de estado (detalles en «Vista general e inicio rápido»).",
    "meta_note": "<b>Sobre las capturas y los nombres</b>: este manual está en español, pero todas las capturas muestran la <b>interfaz inglesa</b> de FarisCAM (View → Language → English). Por eso los nombres de los controles se citan tal como aparecen en la aplicación, por ejemplo «Open DXF…», para que los localices en las capturas. Haz clic en cualquier captura para ampliarla.",
    "start_heading": "Empieza aquí",
    "start_steps": [
        "<strong>Abre un dibujo o usa la pieza de ejemplo</strong>: al arrancar, FarisCAM carga sola la placa de cuadricóptero de 90 × 70 mm y genera la trayectoria al instante. Pulsa «Open DXF…» (<kbd>⌘O</kbd>) para cargar tu dibujo o «Demo part» para volver a la pieza de ejemplo.",
        "<strong>Elige un preajuste</strong>: en la pestaña <strong>CAM</strong> del inspector derecho elige un preajuste integrado (por ejemplo «Carbon fibre 3 mm · ⌀3») o ajusta diámetro de herramienta, profundidad, bajada por pasada, avance y pestañas. La vista previa se actualiza al momento.",
        "<strong>Exporta el G-code</strong>: pulsa «Export G-code…» (<kbd>⌘S</kbd>) para guardar un archivo <code>.nc</code>. Ese archivo es el programa que leerá la máquina.",
        "<strong>Simula y comprueba</strong>: pulsa «Simulate G-code…», abre el archivo exportado, reproduce y revisa el resultado de las comprobaciones automáticas. Resuelve todos los errores ✖ antes de ir a la máquina.",
        "<strong>Opcional: anidar y mecanizar</strong>: «Nest…» llena una chapa con copias de la pieza; la pestaña <strong>Machine</strong> se conecta por USB a un controlador GRBL / FluidNC y envía el trabajo.",
    ],
    "browse_heading": "Explorar por función",
    "appendix_num": "Apéndice",
    "appendix_title": "Vista general de la barra de menús",
    "appendix_desc": "Todos los elementos de los menús File / View / Help, además de los botones de la barra de herramientas y los atajos de teclado.",
    "site_title_suffix": "Manual de FarisCAM",
}

CHAPTERS = {}

CHAPTERS["overview"] = {
    "title": "Vista general e inicio rápido",
    "summary": "Conoce las 7 zonas principales de la ventana, la barra de herramientas y los tres menús, y crea tu primer archivo G-code en cinco minutos.",
    "lead": "Este capítulo te presenta primero la interfaz de FarisCAM: qué hace cada una de las 7 zonas numeradas, qué contienen los tres menús y la barra de herramientas, y cómo recorrer en unos minutos el ciclo «abrir dibujo → revisar trayectoria → exportar G-code → simular».",
    "body": """
    <h2 id="what">1. Qué hace FarisCAM y qué no hace</h2>
    <p>FarisCAM es una herramienta de <strong>CAM 2D</strong> para corte de placas planas (fibra de carbono, aluminio, acrílico…): lee dibujos en formato DXF, calcula el recorrido de la herramienta por cada contorno y genera <strong>G-code compatible con GRBL</strong> que puede ejecutar una fresadora CNC. El flujo completo:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Paso</th><th>Qué ocurre</th><th>Dónde en FarisCAM</th></tr></thead>
        <tbody>
          <tr><td>1. Leer el dibujo</td><td>Lee el archivo DXF y clasifica cada lazo cerrado como contorno exterior, agujero o isla</td><td><code>Open DXF…</code> (<kbd>⌘O</kbd>) o <code>Demo part</code> integrado</td></tr>
          <tr><td>2. Generar trayectoria</td><td>Calcula para cada contorno la compensación de radio de herramienta, las pasadas por profundidad y las pestañas</td><td><strong>Inspector → CAM</strong> a la derecha, vista previa en vivo en el lienzo</td></tr>
          <tr><td>3. Exportar G-code</td><td>Escribe la trayectoria en un archivo <code>.nc</code> en dialecto GRBL</td><td><code>Export G-code…</code> (<kbd>⌘S</kbd>)</td></tr>
          <tr><td>4. Verificar</td><td>Reproduce cualquier archivo <code>.nc</code> y comprueba colisiones, límites y cortes en el aire</td><td><code>Simulate G-code…</code> y el panel Simulation abajo</td></tr>
          <tr><td>5. Mecanizar en la máquina</td><td>Envía el trabajo al controlador GRBL / FluidNC por puerto serie USB</td><td><strong>Inspector → Machine</strong> a la derecha (opcional; los pasos 1–4 también se hacen sin máquina)</td></tr>
        </tbody>
      </table>
    </div>
    <div class="note">
      <span class="tag">Nota</span>FarisCAM no es un programa de dibujo CAD: no dibuja. Dibuja la pieza en tu CAD habitual (Fusion 360, FreeCAD, AutoCAD, LightBurn…), expórtala en DXF y ábrela aquí. Los pasos 1–4 no necesitan ninguna fresadora; solo el paso 5 requiere hardware.
    </div>

    <h2 id="layout">2. La ventana principal de un vistazo</h2>
    <p>FarisCAM tiene una única ventana principal dividida en cuatro zonas: arriba la barra de pestañas de espacios de trabajo y la barra de herramientas, a la izquierda el lienzo, a la derecha el inspector (Inspector) y abajo el panel de simulación (Simulation). Las dos pestañas grandes de arriba — <strong>2D Sheet cutting</strong> y <strong>3D Modeling &amp; machining</strong> — cambian entre el espacio 2D y el espacio 3D; cada espacio de trabajo tiene su propia barra de herramientas y sus propias pestañas de inspector. Los números de la captura corresponden a la tabla siguiente.</p>

    <figure class="shot">
      <img src="{{P}}images/interface-overview.png" alt="Vista general de la ventana principal de FarisCAM con 7 llamadas numeradas">
      <figcaption><b>Fig. 1-1</b>　Vista general de la interfaz: los números 1–7 corresponden a las zonas de la tabla (interfaz inglesa con la pieza de ejemplo cargada)</figcaption>
    </figure>

    <div class="table-wrap">
      <table>
        <thead><tr><th>N.º</th><th>Zona</th><th>Nombre en la interfaz inglesa</th><th>Función</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>Pestañas de espacio de trabajo y barra de herramientas</td><td>2D Sheet cutting / 3D Modeling &amp; machining, luego Open DXF… / Demo part / Fit view / Nest… / Export G-code… / Simulate G-code…</td><td>Las dos pestañas grandes cambian de espacio de trabajo. La barra 2D contiene las seis acciones de abajo; el espacio 3D muestra una barra más corta (3D example, Fit view, Export G-code…, Simulate G-code…) y oculta los botones Open DXF… y Nest…, exclusivos de 2D.</td></tr>
          <tr><td>2</td><td>Lienzo</td><td>—</td><td>Lienzo oscuro de estilo CAD: muestra los contornos de la pieza y la trayectoria en verde menta. Rueda para acercar, arrastrar con el botón pulsado para desplazar, <kbd>F</kbd> para ajustar la vista. Contorno exterior dorado, agujeros coral, islas verde, líneas abiertas ámbar; las líneas grises discontinuas son desplazamientos rápidos.</td></tr>
          <tr><td>3</td><td>Pestañas del inspector</td><td>Inspector → CAM / Machine (2D) · Machine / 3D (3D)</td><td>El panel lateral derecho. En el espacio 2D tiene dos pestañas: <strong>CAM</strong> para parámetros de proceso y preajustes y <strong>Machine</strong> para conectar el controlador; en el espacio 3D la pestaña CAM se oculta y la pestaña <strong>3D</strong> aparece junto a <strong>Machine</strong>.</td></tr>
          <tr><td>4</td><td>Panel de preajuste y parámetros</td><td>Preset / Save… / ✕ / campos de parámetros</td><td>Pestaña <strong>CAM</strong>: elige primero un preajuste integrado o personalizado y afina después diámetro, profundidad, bajada por pasada, avance, husillo, Z de seguridad y pestañas. La trayectoria se recalcula al instante.</td></tr>
          <tr><td>5</td><td>Casilla de vista previa y exportación</td><td>Show toolpath preview / Export G-code…</td><td>La casilla activa o desactiva la superposición de la trayectoria en vivo en el lienzo; el botón burdeos <strong>Export G-code…</strong> guarda la pieza y los parámetros actuales en un archivo <code>.nc</code>.</td></tr>
          <tr><td>6</td><td>Panel de simulación</td><td>Simulation</td><td>Barra de reproducción inferior para el programa G-code cargado: Restart, Play / Pause, Next move, deslizador de progreso, tiempo transcurrido/total, lectura Z, velocidad (1×–300×) y resultado de las comprobaciones.</td></tr>
          <tr><td>7</td><td>Barra de estado</td><td>—</td><td>En el extremo izquierdo, una insignia de color del espacio de trabajo («2D Sheet cutting» granate o «3D Modeling &amp; machining» dorada). Junto a ella, el resumen de la pieza o del resultado del anidado (dimensiones, número de contornos, longitud total de corte) o un mensaje breve como «Saved …». A la derecha, coordenadas del cursor en vivo (mm).</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="toolbar">3. Botones de la barra de herramientas</h2>
    <p>La barra de herramientas de abajo pertenece al espacio <strong>2D</strong>. El espacio <strong>3D</strong> muestra su propia barra más corta: <code>3D example ▾</code>, <code>Fit view</code>, <code>Export G-code…</code> y <code>Simulate G-code…</code> (Open DXF… y Nest… solo existen en 2D).</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Botón</th><th>Atajo</th><th>Función</th></tr></thead>
        <tbody>
          <tr><td>Open DXF…</td><td><kbd>⌘O</kbd></td><td>Abre el diálogo para cargar un dibujo <code>.dxf</code>, convierte automáticamente a milímetros y reconoce cada contorno. Si tiene éxito, la barra de estado muestra dimensiones y número de contornos por tipo.</td></tr>
          <tr><td>Demo part</td><td>—</td><td>Recarga la placa de cuadricóptero de 90 × 70 mm integrada (1 contorno exterior, 7 agujeros); vuelve en cualquier momento a un ejemplo conocido correcto.</td></tr>
          <tr><td>Fit view</td><td><kbd>F</kbd></td><td>Tras acercar o desplazar, vuelve a encajar toda la pieza (o el programa G-code cargado) en el lienzo.</td></tr>
          <tr><td>Nest…</td><td>—</td><td>Abre el diálogo de anidado para colocar varias copias de la pieza actual en una chapa de las dimensiones que elijas, ver <a href="nest.html">Anidado en chapa</a>.</td></tr>
          <tr><td>Export G-code…</td><td><kbd>⌘S</kbd></td><td>Genera la trayectoria con los parámetros actuales y la guarda en un archivo <code>.nc</code> compatible con GRBL, ver <a href="export.html">Exportar G-code</a>.</td></tr>
          <tr><td>Simulate G-code…</td><td>—</td><td>Abre un archivo <code>.nc</code> / <code>.gcode</code> en el simulador: reproducción, marcador de herramienta y comprobaciones automáticas, ver <a href="simulate.html">Simulación y verificación</a>.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="menus">4. Vista general de la barra de menús</h2>
    <p>FarisCAM usa la barra de menús nativa de macOS en la parte superior de la pantalla (no dentro de la ventana):</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Menú</th><th>Elementos</th><th>Descripción</th></tr></thead>
        <tbody>
          <tr><td>File</td><td>Open DXF… (<kbd>⌘O</kbd>) · Open project… (<kbd>⌘⇧O</kbd>) · Recent projects · Save project… (<kbd>⌘⇧S</kbd>) · Export G-code… (<kbd>⌘S</kbd>) · Simulate G-code… · Run G-code on machine… · Quit FarisCAM (<kbd>⌘Q</kbd>)</td><td>Todas las acciones de archivo y trabajo; «Run G-code on machine…» requiere conexión previa en la pestaña Machine.</td></tr>
          <tr><td>View</td><td>2D Workspace (<kbd>⌘1</kbd>) · 3D Workspace (<kbd>⌘2</kbd>) · Fit view (<kbd>F</kbd>) · Language → 简体中文 / English / العربية / Deutsch / Français / Español</td><td>Al cambiar el idioma toda la interfaz se actualiza al instante (el árabe pasa automáticamente a maquetación de derecha a izquierda) y la elección se recuerda para el siguiente inicio. Las entradas de espacio de trabajo equivalen a las dos pestañas grandes de la parte superior.</td></tr>
          <tr><td>Help</td><td>About FarisCAM</td><td>Muestra el nombre y la versión de la aplicación.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="quickstart">5. Tu primera pieza en cinco minutos</h2>
    <p>Este recorrido usa solo la pieza integrada y el archivo G-code de ejemplo, sin conectar ninguna máquina:</p>
    <ol class="steps">
      <li><strong>Inicia FarisCAM</strong>: la placa de ejemplo ya está cargada; el contorno exterior dorado, los agujeros coral y la trayectoria verde menta se ven con claridad. En el primer arranque la interfaz sigue automáticamente el idioma de macOS (inglés si no es uno de los seis admitidos); cámbialo cuando quieras en <strong>View → Language</strong>.</li>
      <li><strong>Familiarízate con el lienzo</strong>: rueda para acercar, arrastrar con el botón izquierdo para desplazar, <kbd>F</kbd> (o «Fit view») para encajar. Las coordenadas aparecen abajo a la derecha.</li>
      <li><strong>Prueba los preajustes</strong>: en la pestaña <strong>CAM</strong> cambia la lista de «Carbon fibre 3 mm · ⌀3» a «Aluminium 3 mm · ⌀3» — cambian el avance y la bajada por pasada, y la vista previa se recalcula al instante. Vuelve a «Carbon fibre 3 mm · ⌀3» o modifica cualquier campo numérico para ver el efecto.</li>
      <li><strong>Abre un dibujo (opcional)</strong>: pulsa <code>Open DXF…</code> (<kbd>⌘O</kbd>) y elige <code>examples/quad_plate.dxf</code> del repositorio: es la misma pieza, pero procedente de un archivo DXF real.</li>
      <li><strong>Exporta el G-code</strong>: pulsa <code>Export G-code…</code> (<kbd>⌘S</kbd>), mantén el nombre predeterminado <code>quad_plate.nc</code> y guarda. La barra de estado muestra «Saved …»; ese archivo es el producto final.</li>
      <li><strong>Simula</strong>: pulsa <code>Simulate G-code…</code> y elige el archivo recién guardado (o <code>examples/quad_plate_cf3.nc</code> del repositorio). En el panel Simulation inferior pulsa ▶ a 25× y observa cómo el marcador de herramienta recorre cada trayectoria; abajo debe aparecer «✓ No issues».</li>
      <li><strong>En la máquina (solo si tienes una)</strong>: conecta el controlador GRBL / FluidNC por USB, abre <strong>Inspector → Machine</strong>, elige el puerto y pulsa <strong>Connect</strong>, luego <strong>Run G-code on machine…</strong> y elige el archivo <code>.nc</code> exportado, ver <a href="machine.html">Control GRBL / FluidNC</a>.</li>
    </ol>
    <div class="tip">
      <span class="tag">Consejo</span>Recuerda el orden de los botones: <strong>abrir DXF → ajustar parámetros → exportar G-code → simular → (con máquina) ejecutar</strong>. Los capítulos siguientes explican cada paso en detalle.
    </div>

    <h2 id="next">6. Siguiente paso</h2>
    <ul class="checks">
      <li>¿Aún no lo has instalado o macOS muestra un aviso al abrir por primera vez? Ver <a href="install.html">Instalación, inicio y archivos</a>.</li>
      <li>¿Quieres importar tu propio dibujo? Ver <a href="dxf.html">Importar DXF y análisis de contornos</a>.</li>
      <li>¿Quieres ajustar herramienta, profundidad, velocidad y pestañas? Ver <a href="toolpath.html">Trayectorias y preajustes</a>.</li>
      <li>¿Quieres varias copias en una chapa? Ver <a href="nest.html">Anidado en chapa</a>.</li>
      <li>¿Listo para escribir el archivo <code>.nc</code>? Ver <a href="export.html">Exportar G-code</a>.</li>
      <li>¿Quieres revisar el programa antes de cortar? Ver <a href="simulate.html">Simulación y verificación</a>.</li>
      <li>¿Vas a conectar una máquina real? Ver <a href="machine.html">Control GRBL / FluidNC</a>.</li>
      <li>¿Algún problema? Ver <a href="faq.html">Preguntas frecuentes y solución de problemas</a>.</li>
    </ul>
    """,
}

CHAPTERS["install"] = {
    "title": "Instalación, inicio y archivos",
    "summary": "Instalar desde el DMG, gestionar el aviso de Gatekeeper de macOS, ejecutar desde el código fuente y saber dónde se guardan ajustes, preajustes y ejemplos.",
    "lead": "Este capítulo explica cómo instalar FarisCAM en tu Mac, qué hacer en el primer arranque y dónde están los archivos que lee, escribe y guarda, útil para desinstalar por completo o trabajar desde el código fuente.",
    "body": """
    <h2 id="download">1. Instalar desde el DMG</h2>
    <p>Descarga la última versión en <a href="https://github.com/Kboushi/fariscam/releases/latest" target="_blank" rel="noopener">github.com/Kboushi/fariscam/releases</a>. Hay un único DMG de instalación: <code>FarisCAM-0.4.0-arm64.dmg</code>, con texto de ayuda en inglés en la ventana de instalación. Requiere un <strong>Mac con Apple Silicon</strong> (M1 / M2 / M3 / M4, arm64).</p>
    <ol class="steps">
      <li>Haz doble clic en <code>FarisCAM-0.4.0-arm64.dmg</code> para abrir la ventana de instalación.</li>
      <li>Arrastra <strong>FarisCAM</strong> al icono de la carpeta <strong>Applications</strong> de la derecha; macOS copia la app a <code>/Applications/FarisCAM.app</code>.</li>
      <li>Expulsa la imagen de disco con ⌘E y abre FarisCAM desde Launchpad o Aplicaciones.</li>
    </ol>
    <p>Todas las dependencias (entorno de Python, PySide6, ezdxf, shapely, pyserial…) están incluidas dentro de <code>FarisCAM.app</code>: no hace falta instalar Python ni otro software.</p>

    <h2 id="gatekeeper">2. Primer arranque y aviso de macOS</h2>
    <p>FarisCAM está firmada de forma ad hoc y no notarizada por Apple, así que la primera vez macOS puede mostrar <strong>«Apple could not verify ‘FarisCAM’ is free of malware…»</strong>. No es un aviso de virus: pulsa <strong>Done</strong> (no pulses «Move to Trash»), ejecuta en Terminal el comando siguiente para quitar la marca de cuarentena y vuelve a abrir la app:</p>
    <pre><code>xattr -dr com.apple.quarantine /Applications/FarisCAM.app</code></pre>
    <div class="note">
      <span class="tag">Nota</span>No hace falta configuración inicial: al arrancar, la interfaz sigue automáticamente el idioma de macOS y usa inglés si no es uno de los seis admitidos (简体中文, English, العربية, Deutsch, Français, Español). Puedes cambiarlo en cualquier momento en <strong>View → Language</strong>; tu elección manual se recuerda.
    </div>

    <h2 id="source">3. Ejecutar o compilar desde el código fuente</h2>
    <p>Para desarrollar, instala primero <a href="https://docs.astral.sh/uv/" target="_blank" rel="noopener">uv</a>. En la raíz del repositorio:</p>
    <pre><code>uv sync
uv run fariscam
./packaging/build_dmg.sh</code></pre>
    <p><code>uv sync</code> instala las dependencias con la versión de Python fijada en <code>.python-version</code> (3.15); <code>uv run fariscam</code> inicia la app directamente; <code>./packaging/build_dmg.sh</code> construye <code>dist/FarisCAM-0.4.0-arm64.dmg</code> con PyInstaller. Para regenerar el icono:</p>
    <pre><code>QT_QPA_PLATFORM=offscreen uv run python packaging/make_icon.py</code></pre>

    <h2 id="files">4. Dónde están los archivos</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Elemento</th><th>Ubicación</th><th>Descripción</th></tr></thead>
        <tbody>
          <tr><td>La aplicación</td><td><code>/Applications/FarisCAM.app</code></td><td>Un único paquete autónomo; para desinstalar, arrástralo a la papelera.</td></tr>
          <tr><td>Preferencias de interfaz</td><td><code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code></td><td>Guarda el idioma elegido manualmente en View → Language (clave <code>ui/language</code>).</td></tr>
          <tr><td>Preajustes personalizados</td><td><code>~/Library/Application Support/FarisCAM/presets.json</code></td><td>Se crea al pulsar <strong>Save…</strong> en el panel CAM; borrarlo restaura los preajustes de fábrica.</td></tr>
          <tr><td>Archivos de ejemplo</td><td><code>examples/quad_plate.dxf</code>, <code>examples/quad_plate_cf3.nc</code>, <code>honeycomb.dxf</code>, <code>gear.dxf</code>, <code>robot_arm.dxf</code>, <code>truss.dxf</code>, <code>wrench.dxf</code></td><td>En el repositorio: la placa de cuadricóptero con su G-code y otras cinco piezas de ejemplo (panel panal de abeja, engranaje, eslabón de brazo robótico, soporte de celosía hexagonal, llave fija). El botón <strong>Demo part ▾</strong> de la barra de herramientas carga directamente los seis ejemplos integrados, sin abrir ningún archivo.</td></tr>
          <tr><td>G-code exportado</td><td>el lugar que elijas en el diálogo de guardado</td><td>Nombres predeterminados: <code>quad_plate.nc</code> (del DXF), <code>demo_plate.nc</code> o <code>nested.nc</code>.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Desinstalar: cierra FarisCAM y arrastra <code>/Applications/FarisCAM.app</code> a la papelera. Para una limpieza total, borra también los archivos de preferencias y preajustes anteriores.</p>

    <h2 id="formats">5. Archivos que FarisCAM lee y escribe</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Sentido</th><th>Formato</th><th>Uso</th></tr></thead>
        <tbody>
          <tr><td>Lectura</td><td>DXF (<code>.dxf</code>)</td><td>Geometría necesaria para CAM: entidades LINE, CIRCLE, ARC, ELLIPSE, SPLINE, LWPOLYLINE y POLYLINE, convertidas automáticamente a milímetros.</td></tr>
          <tr><td>Lectura</td><td>G-code (<code>.nc</code>, <code>.gcode</code>)</td><td>Reproducción y comprobaciones automáticas en el simulador; también son los archivos que se envían a la máquina.</td></tr>
          <tr><td>Escritura</td><td>G-code (<code>.nc</code>)</td><td>Programa de mecanizado compatible con GRBL, con comentarios de cabecera que describen herramienta y proceso.</td></tr>
          <tr><td>Escritura</td><td>JSON (<code>presets.json</code>)</td><td>Preajustes de proceso personalizados.</td></tr>
          <tr><td>Escritura</td><td>Proyecto (<code>.fariscam</code>)</td><td>Se guarda con File → Save project…: origen del dibujo, parámetros CAM, herramientas, fijaciones y postprocesador.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">6. Siguiente paso</h2>
    <ul class="checks">
      <li>¿Nuevo en la app? Empieza por <a href="overview.html">Vista general e inicio rápido</a>.</li>
      <li>¿Listo para cargar un dibujo? Ver <a href="dxf.html">Importar DXF y análisis de contornos</a>.</li>
      <li>¿Problemas de instalación o arranque? Ver <a href="faq.html">Preguntas frecuentes y solución de problemas</a>.</li>
    </ul>
    """,
}

CHAPTERS["dxf"] = {
    "title": "Importar DXF y análisis de contornos",
    "summary": "Entidades DXF y unidades admitidas, cómo abrir el dibujo, cómo se clasifican los contornos en exterior / agujero / isla / abierto y qué revisar tras importar.",
    "lead": "Basura entra, basura sale: la calidad de la trayectoria depende de un dibujo 2D limpio y cerrado. Este capítulo explica qué lee FarisCAM de un DXF, cómo clasifica cada lazo y qué debes comprobar nada más importar.",
    "body": """
    <h2 id="formats">1. Qué se puede importar</h2>
    <p>FarisCAM lee el <strong>espacio de modelo (Model Space)</strong> del DXF y convierte cada curva 2D en polilínea con una tolerancia de 0,05 mm. Tipos de entidad admitidos:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Entidad</th><th>Descripción</th></tr></thead>
        <tbody>
          <tr><td>LINE</td><td>Segmento recto. Los extremos deben tocarse para formar un lazo cerrado mecanizable.</td></tr>
          <tr><td>LWPOLYLINE / POLYLINE</td><td>La mejor opción para contornos; en CAD marca la polilínea como <em>cerrada</em>.</td></tr>
          <tr><td>CIRCLE</td><td>Cerrado por naturaleza: normalmente un agujero de montaje.</td></tr>
          <tr><td>ARC</td><td>Solo cuenta como contorno cerrado si se une a otras entidades formando un lazo.</td></tr>
          <tr><td>ELLIPSE</td><td>Se aproxima mediante polilínea cerrada.</td></tr>
          <tr><td>SPLINE</td><td>Se aproxima mediante polilínea; si ha de ser contorno exterior o agujero, ciérralo en CAD.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Las <strong>unidades</strong> se toman de la cabecera DXF (<code>$INSUNITS</code>) y se convierten a milímetros: pulgada ×25,4, pie ×304,8, milímetro ×1, centímetro ×10, metro ×1000. Si el archivo no define unidades (o usa una poco común), FarisCAM lo trata como milímetros. Textos, cotas, tramas, sólidos 3D y demás entidades que no son trazados se ignoran.</p>
    <div class="tip">
      <span class="tag">Consejo</span>Antes de exportar desde CAD: mantén todo en el plano XY, coloca la geometría en el espacio de modelo (descompón bloques / INSERT), cierra cada contorno exterior y cada agujero, y exporta en DXF ASCII (R2010 o posterior sirve).
    </div>

    <h2 id="import">2. Abrir un DXF</h2>
    <p>Pulsa <strong>Open DXF…</strong> en la barra de herramientas (o <strong>File → Open DXF…</strong>, o <kbd>⌘O</kbd>) y elige un archivo <code>.dxf</code>. Tras cargarlo, la barra de estado muestra un resumen, por ejemplo:</p>
    <pre><code>examples/quad_plate.dxf  ·  90.0 × 70.0 mm  ·  1 outer / 7 holes / 0 islands / 0 open  ·  cut 1358 mm</code></pre>
    <figure class="shot">
      <img src="{{P}}images/dxf-loaded.png" alt="FarisCAM tras cargar examples/quad_plate.dxf">
      <figcaption><b>Fig. 3-1</b>　El dibujo importado: la barra de estado muestra el archivo, la caja envolvente, el número de contornos por tipo y la longitud total de corte; la trayectoria ya se ve en la vista previa</figcaption>
    </figure>
    <p>Si el archivo no se puede analizar, aparece un diálogo de aviso con el error; si se abre pero no contiene trazados utilizables, se avisa de que no hay geometría. En cualquier momento puedes pulsar <strong>Demo part</strong> para volver al ejemplo integrado.</p>

    <h2 id="classification">3. Cómo se clasifican los contornos</h2>
    <p>Cada lazo cerrado se compara con los demás por inclusión: lo que no está dentro de ningún lazo es <strong>outer</strong> (contorno exterior); lo que está dentro del contorno exterior es <strong>hole</strong> (agujero); lo que está dentro de un agujero es <strong>island</strong> (isla, material que se conserva). Las líneas, arcos o polilíneas sin cerrar son <strong>open</strong> (abiertos). El lienzo los distingue por color:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Tipo</th><th>Color</th><th>Significado</th><th>Mecanizado</th></tr></thead>
        <tbody>
          <tr><td>outer</td><td>Dorado</td><td>Borde cerrado más exterior de la pieza</td><td>Herramienta desplazada hacia fuera; se mecaniza al final, con pestañas (Tabs) en la última pasada</td></tr>
          <tr><td>hole</td><td>Coral</td><td>Lazo cerrado dentro del contorno exterior</td><td>Herramienta desplazada hacia dentro; se mecaniza primero para que la pieza siga sujeta</td></tr>
          <tr><td>island</td><td>Verde</td><td>Lazo cerrado dentro de un agujero (material que debe quedar)</td><td>Herramienta desplazada hacia fuera; se mecaniza tras los agujeros y antes del contorno exterior</td></tr>
          <tr><td>open</td><td>Ámbar</td><td>Línea, arco o polilínea sin cerrar</td><td>No se vacía como bolsa, sino con un único corte a lo largo de la línea; si pretendías un agujero, revisa el dibujo</td></tr>
        </tbody>
      </table>
    </div>
    <p>Las líneas verde menta superpuestas a los contornos son el recorrido del centro de la herramienta (resultado del desplazamiento por el radio); las líneas grises discontinuas son desplazamientos rápidos a altura Safe Z entre elementos.</p>

    <h2 id="check">4. Qué comprobar tras importar</h2>
    <ul class="checks">
      <li><strong>Dimensiones:</strong> compara <code>W × H</code> de la barra de estado con las medidas reales de tu dibujo. Un factor 25,4 (o 1/25,4) indica unidad incorrecta: corrígela en CAD y vuelve a exportar.</li>
      <li><strong>Cantidades:</strong> la placa de ejemplo muestra <code>1 outer / 7 holes / 0 islands / 0 open</code>. En una pieza que debería ser toda cerrada, un valor distinto de 0 en <code>open</code> indica un lazo roto.</li>
      <li><strong>Agujeros:</strong> cada agujero dibujado debe aparecer en coral. Los agujeros más pequeños que el diámetro de herramienta se omiten automáticamente, con un aviso tras la longitud de corte (por ejemplo <code>⚠ hole loop skipped: too small for ⌀6 mm tool</code>).</li>
      <li><strong>Trayectoria:</strong> el trazo verde debe acompañar cada contorno con un desplazamiento uniforme. Actívalo o desactívalo con <strong>Show toolpath preview</strong> en la pestaña CAM; rueda para acercar, arrastra para desplazar, <kbd>F</kbd> para encajar.</li>
    </ul>

    <h2 id="report">5. Informe de importación, bloques y roles de capas</h2>
    <p>Antes de cargar el dibujo, FarisCAM expande los bloques (INSERT) de forma recursiva y abre el <strong>informe de importación DXF</strong>. Muestra cada capa con su rol y el número de contornos cerrados, caminos abiertos y autointersecciones:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Rol de la capa</th><th>Nombre de la capa</th><th>Cómo se mecaniza</th></tr></thead>
        <tbody>
          <tr><td>Corte completo (Cut through)</td><td>cualquier otra capa</td><td>Corte normal de contornos / agujeros</td></tr>
          <tr><td>Bolsillo (Pocket)</td><td><code>POCKET*</code></td><td>Vaciado hasta la profundidad de bolsillo; los contornos de otras capas dentro quedan como islas</td></tr>
          <tr><td>Taladrado (Drill)</td><td><code>DRILL*</code></td><td>Taladrado con picoteo en el centro del círculo hasta Cut depth</td></tr>
          <tr><td>Ignorado (Ignored)</td><td><code>DEFPOINTS</code>, <code>CONSTRUCTION*</code></td><td>No se importa (marca la fila para importarla igualmente)</td></tr>
        </tbody>
      </table>
    </div>
    <ul class="checks">
      <li><strong>Elegir capas:</strong> desmarca las capas que no quieras en el trabajo y pulsa <strong>Import selected layers</strong>.</li>
      <li><strong>Reparación:</strong> los contornos autointersectados se reparan automáticamente; los caminos abiertos cuyos extremos distan menos de 0,05 mm se cierran si la opción de cierre automático está marcada; el informe cuenta ambas correcciones.</li>
      <li><strong>Unidades:</strong> el informe indica la conversión aplicada cuando la cabecera no tiene unidad o tiene una unidad distinta del milímetro.</li>
      <li><strong>Entidades ignoradas:</strong> TEXT, MTEXT, HATCH y sólidos 3D se informan como «N ignorados» para que nada desaparezca en silencio.</li>
    </ul>

    <h2 id="troubleshooting">6. Problemas de importación frecuentes</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Síntoma</th><th>Causa probable</th><th>Solución</th></tr></thead>
        <tbody>
          <tr><td>Pieza 25,4 veces más grande o pequeña</td><td>DXF en pulgadas o unidad mal definida</td><td>Define la unidad correcta en CAD y vuelve a exportar; o escala la geometría ×25,4 / ÷25,4.</td></tr>
          <tr><td>Lienzo vacío / «no geometry»</td><td>Objetos en espacio de presentación, en bloques, o no son trazados 2D</td><td>Lleva la geometría al espacio de modelo, descompón bloques (INSERT) y objetos 3D en curvas 2D y vuelve a exportar.</td></tr>
          <tr><td>El recuento aparece en <code>open</code> en vez de agujeros</td><td>Huecos entre extremos de polilíneas o arcos</td><td>Cierra el lazo en CAD (ajuste de extremos, o JOIN / CLOSE) y vuelve a exportar.</td></tr>
          <tr><td>Aviso «loop skipped: too small for ⌀… mm tool»</td><td>Agujero más pequeño que la herramienta</td><td>Elige una herramienta de menor diámetro en la pestaña CAM, o ignora / elimina ese agujero.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">7. Siguiente paso</h2>
    <ul class="checks">
      <li>Ajustar herramienta, profundidad, avance y pestañas: ver <a href="toolpath.html">Trayectorias y preajustes</a>.</li>
      <li>Colocar varias copias en una chapa: ver <a href="nest.html">Anidado en chapa</a>.</li>
      <li>Guardar el programa: ver <a href="export.html">Exportar G-code</a>.</li>
    </ul>
    """,
}

CHAPTERS["toolpath"] = {
    "title": "Trayectorias y preajustes",
    "summary": "El significado de cada campo del panel CAM, los cuatro preajustes integrados, cómo guardar tus propios preajustes y cómo se calcula la trayectoria (desplazamiento, pasadas, pestañas, orden).",
    "lead": "La pestaña CAM del inspector es el corazón de FarisCAM: convierte los contornos en estrategia de mecanizado. Este capítulo explica cada parámetro, los preajustes integrados, cómo crear los tuyos y qué hace exactamente la vista previa verde.",
    "body": """
    <h2 id="params">1. El panel CAM</h2>
    <p>En el inspector derecho elige la pestaña <strong>CAM</strong>. De arriba abajo: fila de preajuste, formulario de parámetros, casilla de vista previa y botón <strong>Export G-code…</strong>. Cualquier cambio numérico recalcula la trayectoria al instante y el lienzo refleja siempre los parámetros actuales.</p>
    <figure class="shot">
      <img src="{{P}}images/cam-preset.png" alt="Pestaña CAM de FarisCAM con el preajuste Carbon fibre 2 mm seleccionado">
      <figcaption><b>Fig. 4-1</b>　Pestaña CAM tras elegir otro preajuste: el preajuste rellena todos los campos y la vista previa se actualiza al instante</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Campo (interfaz inglesa)</th><th>Rango / valor inicial</th><th>Significado</th></tr></thead>
        <tbody>
          <tr><td>Tool ⌀ (mm)</td><td>0.5 – 12.0, pred. 3.00</td><td>Diámetro de la fresa montada. El recorrido del centro de la herramienta se desplaza la mitad de este valor: hacia fuera en contorno exterior e islas, hacia dentro en agujeros.</td></tr>
          <tr><td>Cut depth (mm)</td><td>0.5 – 50.0, pred. 3.00</td><td>Profundidad total de corte medida desde Z0 (cara superior de la chapa). Para cortar del todo, ajústala al espesor de la chapa. El simulador la usa para detectar cortes por debajo de la cara inferior.</td></tr>
          <tr><td>Step-down (mm)</td><td>0.1 – 20.0, pred. 1.00</td><td>Bajada máxima por pasada. Con profundidad 3 mm y bajada 1 mm, la fresa hace tres pasadas: −1, −2, −3 mm.</td></tr>
          <tr><td>Feed (mm/min)</td><td>50 – 5000, pred. 800</td><td>Avance de corte horizontal a lo largo del contorno (G1 con F).</td></tr>
          <tr><td>Plunge (mm/min)</td><td>20 – 2000, pred. 300</td><td>Velocidad de penetración vertical en el material.</td></tr>
          <tr><td>Spindle (rpm)</td><td>1000 – 30000, pred. 12000</td><td>Velocidad del husillo, escrita como <code>M3 S…</code>. Mantenla dentro de lo que permiten tu máquina y tu fresa.</td></tr>
          <tr><td>Safe Z (mm)</td><td>1.0 – 50.0, pred. 5.0</td><td>Altura a la que se eleva la herramienta en desplazamientos rápidos (G0) entre elementos. Debe quedar por encima del material y de todas las sujeciones.</td></tr>
          <tr><td>Tabs</td><td>0 – 12, pred. 4</td><td>Número de pestañas (Tabs) repartidas uniformemente en el contorno exterior que dejan un pequeño puente de material para que la pieza no se desprenda al final. 0 = sin pestañas.</td></tr>
          <tr><td>Tab width (mm)</td><td>1.0 – 30.0, pred. 6.0</td><td>Ancho de cada pestaña a lo largo del contorno.</td></tr>
          <tr><td>Tab thickness (mm)</td><td>0.0 – 5.0, pred. 0.80</td><td>Espesor de material que queda bajo cada pestaña en la última pasada; debe ser menor que Cut depth; 0 las suprime. Retíralas después a mano o con desbarbador.</td></tr>
          <tr><td>Show toolpath preview</td><td>activada por defecto</td><td>Muestra u oculta la superposición verde menta de la trayectoria en el lienzo, sin cambiar parámetros.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="extra">2. Campos de proceso adicionales</h2>
    <p>Debajo de los campos clásicos, el panel CAM tiene un segundo grupo para las estrategias 2.5D y las comprobaciones de herramienta:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Campo (interfaz inglesa)</th><th>Rango / valor</th><th>Significado</th></tr></thead>
        <tbody>
          <tr><td>Material</td><td>Carbon fibre (valor), Aluminium, Acrylic, Wood, PCB, Generic</td><td>Lo usa la sugerencia de carga por filo: cada material tiene un rango recomendado por filo.</td></tr>
          <tr><td>Flutes</td><td>1 – 6, valor 2</td><td>Número de filos. Carga por filo = avance ÷ (husillo × filos).</td></tr>
          <tr><td>Stick-out (mm)</td><td>3.0 – 100.0, valor 15.0</td><td>Cuánto sobresale la herramienta de la pinza (de la punta a la línea de referencia). Cortar más profundo que voladizo − 2 mm da error / aviso; en 3D el perfil del portaherramientas empieza a esta altura.</td></tr>
          <tr><td>Flute length (mm)</td><td>1.0 – 100.0, valor 12.0</td><td>Longitud de corte. Mayor que el voladizo es un error (el portaherramientas sujetaría los filos); el mango empieza por encima.</td></tr>
          <tr><td>Shank ⌀ (0 = cutter)</td><td>0.0 – 50.0, valor 0.00</td><td>Diámetro del mango; 0 = igual que la fresa. Si es mayor que la fresa, las comprobaciones 3D prueban el roce del mango sobre los filos.</td></tr>
          <tr><td>Holder</td><td>ER11 (valor) / ER16 / ER20 / ER25 / None</td><td>Perfil del portaherramientas (tuerca + cuerpo) que usa la comprobación de colisión 3D; None solo comprueba la herramienta.</td></tr>
          <tr><td>Entry</td><td>Ramp (valor) / Plunge</td><td>Cómo entra la herramienta en cada pasada: Ramp desciende siguiendo el contorno según Ramp angle; Plunge baja en vertical a la velocidad Plunge.</td></tr>
          <tr><td>Ramp angle (°)</td><td>0.5 – 30.0, valor 5.0</td><td>Pendiente de la entrada en rampa; ángulos menores tratan mejor la fresa.</td></tr>
          <tr><td>Lead-in (mm)</td><td>0.0 – 10.0, valor 1.0</td><td>Línea tangencial de entrada y salida antes y después de cada contorno cerrado (limitada al 45 % del segmento contiguo para no chocar con la pared).</td></tr>
          <tr><td>Arc tolerance (mm)</td><td>0.0 – 0.5, valor 0.02</td><td>Los segmentos rectos consecutivos con igual Z y avance se ajustan a arcos G2/G3 dentro de esta tolerancia de cuerda; 0 desactiva los arcos.</td></tr>
          <tr><td>Pocket depth (mm)</td><td>0.1 – 50.0, valor 2.0</td><td>Profundidad final de los bolsillos en capas <code>POCKET*</code>.</td></tr>
          <tr><td>Pocket stepover (%)</td><td>5 – 95, valor 45</td><td>Distancia entre pasadas de vaciado como porcentaje del diámetro de herramienta.</td></tr>
          <tr><td>Peck depth (mm)</td><td>0.1 – 20.0, valor 1.0</td><td>Profundidad de cada picoteo al taladrar agujeros <code>DRILL*</code>; la herramienta sale del todo entre picoteos.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="presets">3. Los preajustes integrados</h2>
    <p>La lista desplegable de la parte superior de la pestaña CAM ofrece cuatro puntos de partida probados; al elegir uno se rellenan todos los parámetros:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Nombre del preajuste</th><th>Herramienta ⌀</th><th>Profundidad</th><th>Pasada</th><th>Avance</th><th>Penetración</th><th>Husillo</th><th>Pestañas (número × ancho × grosor)</th></tr></thead>
        <tbody>
          <tr><td>Carbon fibre 3 mm · ⌀3</td><td>3 mm</td><td>3 mm</td><td>1.0 mm</td><td>800</td><td>300</td><td>12000</td><td>4 × 6.0 × 0.8 mm</td></tr>
          <tr><td>Carbon fibre 2 mm · ⌀2</td><td>2 mm</td><td>2 mm</td><td>0.7 mm</td><td>500</td><td>200</td><td>14000</td><td>4 × 5.0 × 0.6 mm</td></tr>
          <tr><td>Aluminium 3 mm · ⌀3</td><td>3 mm</td><td>3 mm</td><td>0.5 mm</td><td>400</td><td>120</td><td>14000</td><td>4 × 6.0 × 0.8 mm</td></tr>
          <tr><td>Acrylic 5 mm · ⌀3</td><td>3 mm</td><td>5 mm</td><td>1.5 mm</td><td>600</td><td>200</td><td>12000</td><td>4 × 8.0 × 1.0 mm</td></tr>
        </tbody>
      </table>
    </div>
    <div class="warn">
      <span class="tag">Atención</span>Estos valores son solo puntos de partida para fresadoras de escritorio y fresas pequeñas habituales. Cada máquina, husillo y chapa es distinta: empieza con avances prudentes, haz una pasada en vacío, observa el corte real y sube la velocidad poco a poco.
    </div>

    <h2 id="custom">4. Guardar tus propios preajustes</h2>
    <ol class="steps">
      <li>Ajusta los parámetros (o parte de un preajuste integrado) hasta que la trayectoria encaje con tu material y tu herramienta.</li>
      <li>Pulsa <strong>Save…</strong> junto a la lista, escribe un nombre en el diálogo «Save preset» y confirma.</li>
      <li>El nuevo preajuste aparece en la lista y se guarda en <code>~/Library/Application Support/FarisCAM/presets.json</code>; seguirá disponible en el próximo arranque.</li>
      <li>Borrar un preajuste personalizado: selecciónalo y pulsa el pequeño botón <strong>✕</strong> a su lado. Los preajustes integrados no se pueden borrar; un nombre nuevo no puede coincidir con uno integrado (se pedirá otro nombre).</li>
    </ol>

    <h2 id="calculation">5. Cómo se calcula la trayectoria</h2>
    <ul class="checks">
      <li><strong>Compensación de radio:</strong> cada lazo cerrado se desplaza geométricamente el radio de la herramienta: hacia fuera en contorno exterior e islas, hacia dentro en agujeros, para que la pieza mecanizada coincida con el dibujo.</li>
      <li><strong>Fresado concordante:</strong> contorno exterior e islas en sentido antihorario, agujeros en sentido horario; con una fresa helicoidal estándar de corte a derecha eso es fresado concordante (climb).</li>
      <li><strong>Pasadas en profundidad:</strong> bajada progresiva de −step-down hasta <code>−cut_depth</code> (la última pasada llega exactamente a la profundidad objetivo). La herramienta sube a Safe Z tras cada contorno.</li>
      <li><strong>Pestañas:</strong> en la última pasada del contorno exterior la herramienta sube a <code>−(cut_depth − tab_thickness)</code> en los Tabs puntos, con un ancho Tab width cada uno, y recupera la profundidad completa tras la pestaña.</li>
      <li><strong>Orden:</strong> prioridad agujeros → islas → líneas abiertas → contorno exterior; dentro de cada grupo se elige de forma voraz el elemento más cercano a la posición actual y se empieza por el punto más próximo del lazo para reducir desplazamientos vacíos.</li>
      <li><strong>Elementos pequeños:</strong> los agujeros más pequeños que la herramienta no se pueden mecanizar y se omiten, con un aviso en la barra de estado y en los avisos de trayectoria CAM.</li>
    </ul>

    <h2 id="strategies">6. Entrada, aproximación, arcos, bolsillos y taladrado</h2>
    <ul class="checks">
      <li><strong>Entrada en rampa:</strong> en vez de bajar en vertical, la herramienta desciende poco a poco siguiendo el contorno y alcanza la profundidad de pasada tras una distancia fijada por Ramp angle. Los contornos cortos alcanzan la profundidad en una vuelta; la rampa usa el avance de penetración y el contorno el avance de corte.</li>
      <li><strong>Entrada / salida:</strong> los contornos cerrados empiezan en el punto medio de su segmento recto más largo con una breve entrada tangencial y salen con una línea simétrica, para que el punto de penetración no deje marca en la pared.</li>
      <li><strong>Bolsillos:</strong> cada lazo cerrado de una capa <code>POCKET*</code> se desplaza hacia dentro el radio de la herramienta y se vacía con anillos concéntricos separados por Pocket stepover × diámetro de herramienta, de dentro hacia fuera, pasada a pasada hasta Pocket depth; los contornos de otras capas dentro quedan como islas.</li>
      <li><strong>Taladrado con picoteo:</strong> cada círculo de una capa <code>DRILL*</code> se taladra en su centro con picoteos de Peck depth hasta Cut depth. GRBL no tiene G81/G83, así que los picoteos se escriben como movimientos G0/G1 con retirada completa entre ellos.</li>
      <li><strong>Arcos:</strong> cuando la trayectoria sigue una curva, FarisCAM convierte los segmentos rectos en movimientos <code>G2</code>/<code>G3</code> con desplazamientos I/J, dividiendo los arcos de más de 180°. Pon Arc tolerance en 0 para salida G0/G1 pura.</li>
      <li><strong>Orden:</strong> dentro de una herramienta primero va el taladrado, luego los bolsillos y por último el corte; entre herramientas el programa se agrupa por número de herramienta (T1, T2, …).</li>
    </ul>

    <h2 id="tools">7. Herramientas, fijaciones y sugerencias de proceso</h2>
    <p><strong>Asignación de herramientas.</strong> La herramienta editada arriba del panel CAM es siempre T1 (herramienta principal). Bajo los campos numéricos, tres listas — <strong>Cut tool</strong>, <strong>Pocket tool</strong>, <strong>Drill tool</strong> — eligen la herramienta de cada operación; «T1 primary» usa los campos principales. Pulsa <strong>Tools…</strong> para abrir la tabla de herramientas y añadir T2, T3, … con nombre, diámetro, filos y tipo (Flat, Ball, Drill). T1 no aparece allí; edita su diámetro y filos en los campos principales. Asignar otra herramienta regenera la trayectoria en secciones separadas y exporta el programa  Cada herramienta — T1 en los campos principales y cada fila T2+ — tiene su propio voladizo, longitud de corte, ⌀ de mango y portaherramientas.agrupado por herramienta.</p>
    <p><strong>Fijaciones / bridas.</strong> Pulsa <strong>Fixtures…</strong> para añadir zonas rectangulares prohibidas (X0, Y0, X1, Y1, Height). Cualquier movimiento de corte que baje por debajo de la altura de una fijación y entre en el rectángulo ampliado por el radio de herramienta — o un rápido que pase por él por debajo de esa altura — se señala como error de colisión con su número de línea. Deja la lista vacía si nada sobresale de la placa.</p>
    <p><strong>Sugerencias de proceso.</strong> Una barra bajo los campos se actualiza mientras escribes:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Icono</th><th>Significado</th><th>Qué hacer</th></tr></thead>
        <tbody>
          <tr><td>✖ error</td><td>El voladizo no es mayor que la profundidad de corte — la pinza tocaría el material</td><td>Aumenta Stick-out o reduce Cut depth / step-down.</td></tr>
          <tr><td>✖ error</td><td>La longitud de corte supera el voladizo — el portaherramientas sujetaría los filos</td><td>Ajusta Flute length a no más que el voladizo, o aumenta Stick-out.</td></tr>
          <tr><td>⚠ aviso</td><td>La profundidad de corte está a menos de 2 mm del voladizo</td><td>Deja más voladizo para evacuar bien la viruta.</td></tr>
          <tr><td>ℹ sugerencia</td><td>Carga por filo = avance ÷ (husillo × filos) fuera del rango del material elegido</td><td>El mensaje indica el material, la carga actual y el avance sugerido en el límite bajo o alto — usa ese valor en Feed.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">8. Siguiente paso</h2>
    <ul class="checks">
      <li>Colocar varias copias en una chapa: ver <a href="nest.html">Anidado en chapa</a>.</li>
      <li>Convertir la trayectoria en un archivo <code>.nc</code>: ver <a href="export.html">Exportar G-code</a>.</li>
      <li>Reproducir y verificar el programa: ver <a href="simulate.html">Simulación y verificación</a>.</li>
    </ul>
    """,
}

CHAPTERS["nest"] = {
    "title": "Anidado en chapa",
    "summary": "Usar el diálogo Nest para colocar varias copias en una chapa con margen, separación y giro de 90°, y leer el aprovechamiento.",
    "lead": "El anidado (Nesting) coloca varias copias de una misma pieza en una chapa para que un solo trabajo produzca varias unidades. Este capítulo presenta el diálogo Nest, cómo reparte FarisCAM las copias y qué indica la barra de estado después.",
    "body": """
    <h2 id="dialog">1. Abrir el diálogo de anidado</h2>
    <p>Carga la pieza que quieras duplicar y pulsa <strong>Nest…</strong> en la barra de herramientas (entre «Fit view» y «Export G-code…»). El diálogo pide las dimensiones de la chapa y los ajustes de copias:</p>
    <figure class="shot">
      <img src="{{P}}images/nest-dialog.png" alt="Diálogo de anidado de FarisCAM">
      <figcaption><b>Fig. 5-1</b>　Diálogo Nest: dimensiones de la chapa, margen, separación entre piezas, número de copias y giro de 90°</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Campo (interfaz inglesa)</th><th>Rango / valor inicial</th><th>Significado</th></tr></thead>
        <tbody>
          <tr><td>Sheet width</td><td>10 – 3000 mm, pred. 300.0 mm</td><td>Ancho de la chapa en X.</td></tr>
          <tr><td>Sheet height</td><td>10 – 3000 mm, pred. 200.0 mm</td><td>Alto de la chapa en Y.</td></tr>
          <tr><td>Margin</td><td>0 – 100 mm, pred. 5.0 mm</td><td>Margen de seguridad en los cuatro bordes. Ten en cuenta que la trayectoria sobresale del contorno exterior un radio de herramienta; el margen debe superar ese radio (con algo de holgura).</td></tr>
          <tr><td>Gap between parts</td><td>0 – 100 mm, pred. 5.0 mm</td><td>Separación entre piezas vecinas. Al menos igual al diámetro de herramienta para que la fresa pase entre ellas (más lo que sobresalen las pestañas).</td></tr>
          <tr><td>Copies</td><td>1 – 100, pred. 1</td><td>Número de copias de la pieza actual que se colocarán.</td></tr>
          <tr><td>Allow 90° rotation</td><td>marcada por defecto</td><td>Permite al anidado girar las copias 90° para colocar más.</td></tr>
        </tbody>
      </table>
    </div>
    <p><strong>OK</strong> calcula la disposición; <strong>Cancel</strong> deja la pieza original como estaba.</p>

    <h2 id="result">2. El resultado</h2>
    <p>FarisCAM usa empaquetado en estantes (shelf) first-fit: coloca las piezas fila a fila de izquierda a derecha en el primer estante donde caben, girando 90° si hace falta. El resultado sustituye la pieza en el lienzo:</p>
    <figure class="shot">
      <img src="{{P}}images/nesting.png" alt="FarisCAM con 3 piezas anidadas en una chapa de 300 × 200 mm">
      <figcaption><b>Fig. 5-2</b>　3 copias en una chapa de 300 × 200 mm: cada una tiene su trayectoria y sus pestañas; la barra de estado muestra el aprovechamiento</figcaption>
    </figure>
    <ul class="checks">
      <li><strong>Lienzo:</strong> cada copia tiene sus contornos, trayectoria y pestañas. Pulsa <kbd>F</kbd> para encajar toda la chapa.</li>
      <li><strong>Barra de estado:</strong> empieza con un resumen como <code>Nested: 3 parts on 300 × 200 mm · utilization 27.4%</code>, seguido de las dimensiones totales y el número de contornos por tipo. Aprovechamiento = área total de piezas / área de la chapa.</li>
      <li><strong>Copias que no caben:</strong> si algunas no caben, un mensaje indica cuántas; amplía la chapa, reduce Margin / Gap, activa el giro o reduce Copies.</li>
      <li><strong>No cabe ninguna:</strong> si no cabe ni una, aparece un aviso y la pieza original no cambia.</li>
      <li><strong>Exportación:</strong> la disposición anidada se fusiona en una trayectoria y un trabajo G-code. «Export G-code…» propone <code>nested.nc</code>; «Simulate G-code…» y «Run G-code on machine…» lo usan como de costumbre.</li>
    </ul>

    <h2 id="tips">3. Claves para un buen anidado</h2>
    <ul class="checks">
      <li><strong>Cuenta con la herramienta:</strong> la trayectoria desplazada queda <em>fuera</em> de cada contorno exterior en medio diámetro de herramienta, y las pestañas sobresalen algo más; si Margin y Gap no lo contemplan, la trayectoria puede salirse de la chapa o tocar una pieza vecina.</li>
      <li><strong>Prefiere el giro:</strong> mantener «Allow 90° rotation» marcada casi siempre ahorra material en piezas largas y estrechas.</li>
      <li><strong>Una pieza cada vez:</strong> el anidado duplica solo la pieza cargada. Para mezclar piezas, anida/exporta cada una por separado o usa un DXF que las contenga todas.</li>
      <li><strong>Mira el aprovechamiento:</strong> un porcentaje bajo no importa en series pequeñas; en producción, prueba otras medidas de chapa.</li>
    </ul>

    <h2 id="workflow">4. Mecanizar en serie en cuatro pasos</h2>
    <ol class="steps">
      <li>Abre o carga la pieza y elige un preajuste en <strong>Inspector → CAM</strong>.</li>
      <li>Pulsa <strong>Nest…</strong>, rellena dimensiones, margen, separación y copias, y pulsa <strong>OK</strong>.</li>
      <li>Pulsa <strong>Export G-code…</strong> y guarda <code>nested.nc</code>.</li>
      <li>Pulsa <strong>Simulate G-code…</strong>, abre <code>nested.nc</code> y verifica antes de cortar.</li>
    </ol>

    <h2 id="next">5. Siguiente paso</h2>
    <ul class="checks">
      <li>Qué contiene el archivo <code>.nc</code>: ver <a href="export.html">Exportar G-code</a>.</li>
      <li>Verificar el programa anidado: ver <a href="simulate.html">Simulación y verificación</a>.</li>
    </ul>
    """,
}

CHAPTERS["export"] = {
    "title": "Exportar G-code",
    "summary": "Guardar la pieza o el anidado en un archivo .nc compatible con GRBL, entender qué contiene y qué comprobaciones son obligatorias antes de cortar.",
    "lead": "La exportación es el momento en que el dibujo se convierte en programa de máquina. Este capítulo explica cómo guardar el archivo .nc, qué contiene el G-code generado y qué controles no debes saltarte antes de enviarlo a la fresadora.",
    "body": """
    <h2 id="export">1. Paso a paso</h2>
    <ol class="steps">
      <li>Comprueba que la pieza, el anidado y los parámetros CAM son los que quieres: al exportar siempre se regenera la trayectoria con los valores actuales.</li>
      <li>Pulsa <strong>Export G-code…</strong> en cualquiera de los tres sitios: barra de herramientas, botón burdeos al final de la pestaña CAM o <strong>File → Export G-code…</strong> (<kbd>⌘S</kbd>).</li>
      <li>Elige carpeta y nombre en el diálogo de guardado. El nombre predeterminado viene del dibujo: <code>quad_plate.dxf</code> propone <code>quad_plate.nc</code>; la pieza de ejemplo, <code>demo_plate.nc</code>; un anidado, <code>nested.nc</code>.</li>
      <li>Pulsa Guardar. La barra de estado muestra <code>Saved /ruta/nombre.nc</code>; si cancelas el diálogo no se escribe nada.</li>
    </ol>

    <h2 id="format">2. Qué contiene el archivo</h2>
    <p>La salida es G-code de texto en dialecto GRBL, que se abre con cualquier editor. Al principio hay comentarios con los datos del proceso y luego el programa:</p>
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
        <thead><tr><th>Código</th><th>Significado en los archivos de FarisCAM</th></tr></thead>
        <tbody>
          <tr><td><code>%</code></td><td>Marcas de inicio / fin de programa (GRBL lo acepta e ignora).</td></tr>
          <tr><td><code>( … )</code></td><td>Comentario: nombre de la app, del archivo, diámetro de herramienta, profundidad, avance y datos de pestañas para comprobación rápida.</td></tr>
          <tr><td><code>G21</code> / <code>G90</code> / <code>G17</code> / <code>G94</code></td><td>Milímetros, coordenadas absolutas, plano XY, avance por minuto.</td></tr>
          <tr><td><code>M3 S12000</code></td><td>Husillo en marcha adelante a las RPM configuradas.</td></tr>
          <tr><td><code>G0 Z5.000</code> / <code>G0 X… Y… Z…</code></td><td>Desplazamientos rápidos a Safe Z: entre contornos y al inicio del siguiente elemento.</td></tr>
          <tr><td><code>G1 Z… F…</code></td><td>Penetración vertical en el material a velocidad Plunge.</td></tr>
          <tr><td><code>G1 X… Y…</code></td><td>Corte lineal a velocidad Feed (F se omite si no cambia).</td></tr>
          <tr><td><code>M5</code> / <code>M30</code></td><td>Apagado del husillo, fin de programa.</td></tr>
        </tbody>
      </table>
    </div>
    <p>FarisCAM emite movimientos lineales <code>G0</code>/<code>G1</code> y arcos <code>G2</code>/<code>G3</code> ajustados, omite a propósito las órdenes modales para mantener el archivo compacto y redondea las coordenadas a 0,001 mm. Con más de una herramienta, cada una tiene su propia sección tras una pausa M0 (o Tn M6). El archivo <code>examples/quad_plate_cf3.nc</code> del repositorio se generó así desde <code>examples/quad_plate.dxf</code> con el preajuste «Carbon fibre 3 mm · ⌀3».</p>

    <h2 id="safety">3. Antes de cortar</h2>
    <div class="warn">
      <span class="tag">Atención</span>Antes de enviar el archivo a la máquina, muestra siempre la vista previa de la trayectoria y pasa <strong>Simulate G-code…</strong> sobre el archivo exportado. Comprueba que diámetro de herramienta, profundidad y pestañas coinciden con la chapa y la fresa reales. No te fíes solo de que la exportación no dio error: exportar bien solo significa que se pudo escribir el G-code, no que la fresa vaya a aguantar el corte.
    </div>
    <ul class="checks">
      <li><strong>Herramienta y profundidad:</strong> los valores de los comentarios de cabecera deben coincidir con la fresa montada y el espesor de la chapa.</li>
      <li><strong>Origen:</strong> las coordenadas G-code son relativas al origen de pieza de la máquina (X0 Y0 Z0 = cara superior de la chapa). Fija el origen en la pestaña Machine antes de ejecutar.</li>
      <li><strong>Pestañas:</strong> para corte completo deja algunas pestañas para que la pieza no salte en la última pasada.</li>
      <li><strong>Simulación:</strong> confirma «✓ No issues» y reproduce para detectar desplazamientos rápidos o cortes en el aire inesperados.</li>
    </ul>

    <h2 id="posts">4. Postprocesadores y comprobaciones de exportación</h2>
    <p>Al final del panel CAM, <strong>Post-processor</strong> elige el dialecto de G-code:</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Postprocesador</th><th>Cabecera / pie</th><th>Cambio de herramienta</th></tr></thead>
        <tbody>
          <tr><td>GRBL 1.1 / FluidNC (valor)</td><td><code>%</code>, G21 G90 G17 G94, M5 M30, <code>%</code></td><td>M5, comentario, pausa <code>M0</code> para cambio manual — o marca <strong>Emit Tn M6 tool change</strong> para emitir <code>Tn M6</code></td></tr>
          <tr><td>LinuxCNC</td><td><code>%</code>, G21 G90 G17 G94 G40 G49 G80 G54, M2, <code>%</code></td><td><code>Tn M6</code> antes de cada sección de herramienta</td></tr>
          <tr><td>Fanuc</td><td><code>%</code>, <code>O1234 (FARISCAM)</code>, G21 G17 G40 G49 G80 G90 G94, G91 G28 Z0. / G90, M30, <code>%</code></td><td><code>Tn M6</code> + <code>G43 Hn</code> antes de cada sección de herramienta</td></tr>
        </tbody>
      </table>
    </div>
    <p>Al elegir <strong>Fanuc</strong> aparece el campo <strong>Program number (O)</strong> (1 – 9999, valor 1000). Con más de una herramienta, el programa se divide en una sección por herramienta en orden ascendente; los programas de una sola herramienta no llevan líneas de cambio.</p>
    <p>Cada exportación pasa por un lint: la barra de estado muestra <code>Saved …</code> si está limpia, o <code>Exported file.nc with N check issue(s): …</code> con el primer problema. El lint cubre códigos no admitidos por GRBL (G41/G42, G43/G44, G81/G83, M6, palabras T sueltas, G18/G19, G desconocidos) y las invariantes de cada dialecto (% inicio/fin, número O, G40 G49 G80, G28, Tn M6, M2/M30).</p>

    <h2 id="projects">5. Archivos de proyecto</h2>
    <p>Usa <strong>File → Save project…</strong> (<kbd>⌘⇧S</kbd>) para guardarlo todo en un único archivo JSON <code>.fariscam</code>, y <strong>File → Open project…</strong> (<kbd>⌘⇧O</kbd>) para recuperarlo después. <strong>File → Recent projects</strong> muestra los ocho últimos proyectos guardados o abiertos.</p>
    <ul class="checks">
      <li><strong>Qué se guarda:</strong> el origen del dibujo (ruta del archivo DXF o pieza de ejemplo integrada), todos los parámetros CAM, la tabla y asignación de herramientas, las fijaciones y las opciones de postprocesador.</li>
      <li><strong>Proyectos DXF:</strong> la ruta del DXF se guarda en absoluto; si el archivo se movió o se borró al abrir el proyecto, FarisCAM te avisa en lugar de cargar el dibujo equivocado.</li>
      <li><strong>Estado del simulador:</strong> un programa G-code cargado no forma parte del proyecto; al abrir un proyecto vuelves a la vista previa de trayectoria en directo.</li>
    </ul>

    <h2 id="regen">6. Qué hacer si cambias algo después</h2>
    <p>Si cargaste un programa en el simulador, la vista previa de trayectoria en directo se desactiva. Cambiar la pieza, elegir un preajuste o editar cualquier parámetro CAM borra el programa del simulador y vuelve a la vista previa verde en directo. Vuelve a exportar tras cualquier cambio, o guarda toda la configuración como archivo de proyecto (consulta «Archivos de proyecto» arriba) para reabrirla más adelante.</p>

    <h2 id="next">7. Siguiente paso</h2>
    <ul class="checks">
      <li>Revisar en detalle el programa exportado: ver <a href="simulate.html">Simulación y verificación</a>.</li>
      <li>Enviarlo al controlador: ver <a href="machine.html">Control GRBL / FluidNC</a>.</li>
      <li>Los archivos de ejemplo están en la carpeta <code>examples/</code> del repositorio.</li>
    </ul>
    """,
}

CHAPTERS["simulate"] = {
    "title": "Simulación y verificación",
    "summary": "Cargar un archivo .nc, reproducirlo en el panel Simulation y entender las comprobaciones automáticas de límites, colisión en rápido, profundidad y corte en el aire.",
    "lead": "El simulador es tu red de seguridad: reproduce cualquier archivo G-code antes que la máquina. Este capítulo explica cómo cargar un programa, cómo usar la barra de reproducción y qué significa cada comprobación automática.",
    "body": """
    <h2 id="open">1. Cargar un programa</h2>
    <p>Pulsa <strong>Simulate G-code…</strong> en la barra de herramientas o <strong>File → Simulate G-code…</strong> y elige un archivo <code>.nc</code> o <code>.gcode</code>; para la primera prueba puedes usar <code>examples/quad_plate_cf3.nc</code> del repositorio o el archivo que acabas de exportar. Tras cargarlo:</p>
    <ul class="checks">
      <li>La barra de estado muestra <code>Loaded quad_plate_cf3.nc: 1645 moves, 0 issue(s)</code>.</li>
      <li>El lienzo pasa a mostrar el recorrido del programa y el marcador de herramienta se sitúa al inicio; la casilla de vista previa en vivo se desmarca automáticamente.</li>
      <li>El panel <strong>Simulation</strong> inferior se activa: botones, deslizador y selector de velocidad antes atenuados ya están disponibles.</li>
      <li>El resultado de las comprobaciones aparece bajo la barra de reproducción.</li>
    </ul>

    <h2 id="controls">2. Controles de reproducción</h2>
    <figure class="shot">
      <img src="{{P}}images/simulation.png" alt="Panel Simulation de FarisCAM reproduciendo quad_plate_cf3.nc al 42 %">
      <figcaption><b>Fig. 7-1</b>　Simulación al 42 %: los recorridos ya hechos se iluminan, los pendientes se atenúan, el marcador marfil sigue a la herramienta y la línea de comprobación anuncia que no hay problemas</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Control</th><th>Función</th></tr></thead>
        <tbody>
          <tr><td>⏮ Restart</td><td>Vuelve al inicio del programa; marcador y tiempo a cero.</td></tr>
          <tr><td>▶ Play / Pause</td><td>Inicia o detiene la reproducción; el símbolo alterna ▶ y ⏸. Al final, la herramienta se queda en el último movimiento.</td></tr>
          <tr><td>⏭ Next move</td><td>Avanza exactamente un movimiento G-code (rápido o corte) para examinar con detalle.</td></tr>
          <tr><td>Deslizador</td><td>Arrastrar o hacer clic salta a cualquier instante; el lienzo muestra la posición sincronizada de la herramienta.</td></tr>
          <tr><td>Tiempo</td><td>Tiempo transcurrido / total estimado (<code>m:ss</code>), por ejemplo <code>2:10 / 5:11</code>.</td></tr>
          <tr><td>Lectura Z</td><td>Altura actual de la herramienta, por ejemplo <code>Z: -1.00</code>; útil para comprobar las pasadas.</td></tr>
          <tr><td>Velocidad</td><td>Velocidad de reproducción: 1×, 5×, 10×, 25× (predeterminada), 100× o 300×. El tiempo se estima a partir del avance y la velocidad de penetración del archivo.</td></tr>
        </tbody>
      </table>
    </div>
    <p>En el lienzo, los cortes ya realizados son verde menta, los recorridos pendientes se atenúan, los rápidos son gris discontinuo; la cruz marfil marca la posición actual de la herramienta.</p>

    <h2 id="checks">3. Comprobaciones automáticas</h2>
    <p>Al cargar cualquier archivo, FarisCAM compara el programa con la pieza mostrada en el lienzo y la profundidad CAM actual. Los resultados se listan con icono y número de línea G-code:</p>
    <figure class="shot">
      <img src="{{P}}images/simulation-issues.png" alt="El simulador de FarisCAM informa de 3 problemas">
      <figcaption><b>Fig. 7-2</b>　Un programa de prueba roto a propósito: el panel lista errores (✖) y pistas (ℹ) con sus números de línea</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Icono / nivel</th><th>Mensaje (interfaz inglesa)</th><th>Significado y tratamiento</th></tr></thead>
        <tbody>
          <tr><td>✖ error</td><td>exceeds soft limits</td><td>Un movimiento excede los límites lógicos seguros del simulador (X o Y más allá de ±300 mm, Z fuera de −50 … 100 mm). Revisa el origen del programa y las dimensiones de la chapa anidada; corrige el programa si hace falta.</td></tr>
          <tr><td>✖ error</td><td>rapid move below material top crosses the workpiece</td><td>Un desplazamiento rápido G0 con Z negativa atraviesa la pieza cargada: la fresa entraría en el material. Corrige la trayectoria / sube Safe Z / revisa el programa.</td></tr>
          <tr><td>✖ error</td><td>rapid XY move below Z0</td><td>Sin pieza cargada, un G0 con Z negativa muestra este mensaje; con pieza cargada se muestra el anterior.</td></tr>
          <tr><td>⚠ warning</td><td>cuts below plate bottom (Z &lt; −3)</td><td>La profundidad de corte del programa supera el <strong>Cut depth</strong> actual (aquí 3 mm). Suele pasar cuando el programa se generó con otro preajuste: elige el preajuste correcto antes de cargar el archivo.</td></tr>
          <tr><td>ℹ hint</td><td>N cutting move(s) above the plate top (Z ≥ 0) cut air</td><td>Uno o varios movimientos G1 se realizan a Z0 o por encima y no cortan el material. Inocuo pero pierde tiempo: revisa la trayectoria o el programa.</td></tr>
          <tr><td>⚠ warning</td><td>avisos del analizador (M-code no admitido ignorado, G-code no admitido ignorado, selección de plano, G93, arco inválido, sin avance, sin velocidad de husillo)</td><td>Líneas que el simulador no puede interpretar como se espera; revísalas según el número de línea indicado.</td></tr>
        </tbody>
      </table>
    </div>
    <p>El panel muestra como máximo 4 líneas a la vez y añade <code>… and N more</code> si hay más. Si el programa es perfecto, aparece por ejemplo <code>✓ No issues · 1645 moves · cut 1358 mm / travel 155 mm</code>: <em>cut</em> es la longitud total de corte y <em>travel</em> la de recorrido en vacío, útiles para estimar tiempo y desgaste.</p>

    <h2 id="extra">4. Fijaciones, sugerencias de proceso y lint GRBL</h2>
    <ul class="checks">
      <li><strong>Colisiones con fijaciones:</strong> cuando hay fijaciones definidas en el panel CAM, todo movimiento de corte que baja por debajo de la altura de una fijación dentro de su rectángulo (ampliado por el radio de herramienta) se informa como error «collides with fixture #N (height H mm)» en la primera línea afectada.</li>
      <li><strong>Problemas de proceso:</strong> los problemas de voladizo y carga por filo del panel CAM se listan junto con las comprobaciones del programa; no tienen número de línea porque afectan a los ajustes, no a una línea de G-code.</li>
      <li><strong>Lint GRBL:</strong> las instrucciones que GRBL 1.1 no puede ejecutar — compensación G41/G42, corrección de longitud G43/G44, ciclos fijos G73/G81/G82/G83/G98/G99, cambio de herramienta M6 / T, selección de plano G18/G19, tiempo inverso G93 y cualquier G desconocido — se listan como avisos con su número de línea, mientras que G40, G43.1, G49, G54–G59, G61, G80, G91.1 y G94 se aceptan sin ruido.</li>
    </ul>

    <h2 id="issues">5. Entender y resolver los resultados</h2>
    <ol class="steps">
      <li><strong>Mantén el contexto.</strong> Las comprobaciones comparan el archivo con la pieza mostrada y la profundidad CAM actual. Antes de simular, carga el mismo DXF (o Demo part) y el mismo preajuste usados al exportar.</li>
      <li><strong>Primero los errores ✖.</strong> Cualquier error implica exceso de límites o colisión; regenera con parámetros más prudentes o revisa la línea indicada.</li>
      <li><strong>Después los avisos ⚠.</strong> «cuts below plate bottom» suele desaparecer con el preajuste correcto; los avisos del analizador indican archivos editados a mano o de otro programa.</li>
      <li><strong>Aprovecha las pistas y las cifras.</strong> El aviso de corte en el aire y las longitudes cut/travel ayudan a saber si el trabajo es eficiente y si queda algo sin cortar.</li>
      <li><strong>Reproduce una vez completo.</strong> A 25× o 100×, observa el orden: primero agujeros, luego contorno exterior y pestañas, igual que la máquina.</li>
    </ol>

    <h2 id="next">6. Siguiente paso</h2>
    <ul class="checks">
      <li>Enviar el archivo validado a la máquina: ver <a href="machine.html">Control GRBL / FluidNC</a>.</li>
      <li>¿Necesitas cambiar la trayectoria o la exportación? Ver <a href="toolpath.html">Trayectorias y preajustes</a> y <a href="export.html">Exportar G-code</a>.</li>
      <li>¿No entiendes un mensaje? Ver <a href="faq.html">Preguntas frecuentes y solución de problemas</a>.</li>
    </ul>
    """,
}

CHAPTERS["machine"] = {
    "title": "Control GRBL / FluidNC",
    "summary": "Conectar un controlador GRBL / FluidNC por puerto serie USB, enviar trabajos con estado y progreso en vivo y usar pausa, origen, puesta a cero, parada de emergencia y desbloqueo.",
    "lead": "Si tienes una fresadora GRBL o FluidNC, la pestaña Machine te permite lanzar trabajos directamente desde FarisCAM sin software de envío extra. Este capítulo muestra la conexión, el envío, cada botón y las reglas de seguridad obligatorias en una máquina real.",
    "body": """
    <div class="warn">
      <span class="tag">Seguridad primero</span>Una fresadora CNC no es un juguete: un origen mal puesto, una sujeción floja o una longitud de herramienta incorrecta pueden romper la fresa, dañar la pieza o la máquina. Simula primero, haz después una pasada en vacío y solo entonces corta; mantén el paro de emergencia físico a mano y no dejes un trabajo sin vigilancia. El botón E-STOP del software envía un reinicio lógico y no sustituye al paro de emergencia físico.
    </div>

    <h2 id="connect">1. Conectar el controlador</h2>
    <ol class="steps">
      <li>Conecta la placa controladora (GRBL 1.1 o FluidNC) al Mac con un cable USB de datos y enciende la máquina.</li>
      <li>Abre el inspector derecho y pulsa la pestaña <strong>Machine</strong>.</li>
      <li>Elige el controlador en la <strong>lista de puertos</strong> (por ejemplo <code>/dev/cu.usbserial-…</code>). Si la lista está vacía muestra «(no serial ports found)»: comprueba el cable, pulsa el botón <strong>⟳</strong> para actualizar, cierra otros programas serie (Arduino IDE, Candle…) o prueba otro cable de datos / puerto USB directo.</li>
      <li>Elige la <strong>velocidad (baudios)</strong>: 115200 es el valor predeterminado de GRBL y sirve para la mayoría de placas; FluidNC suele usar también 115200. Alternativas: 250000, 230400, 57600.</li>
      <li>Pulsa <strong>Connect</strong>. El botón pasa a «Disconnect» y las lecturas empiezan a actualizarse: <strong>State</strong> (Idle / Run / Hold / Alarm…), <strong>Position</strong> (X, Y, Z) y <strong>Feed / S</strong> (avance y husillo en vivo).</li>
    </ol>
    <p>Nada más conectar, FarisCAM envía <code>$I</code> y <code>$$</code>. La versión del firmware y el recorrido real (<code>$130</code> X, <code>$131</code> Y, <code>$132</code> Z) aparecen en la fila <strong>Controller</strong>; mientras hay conexión, la comprobación de límites suaves del simulador usa esos valores reales en lugar de los 300 mm predeterminados.</p>
    <figure class="shot">
      <img src="{{P}}images/machine-panel.png" alt="Pestaña Machine del inspector de FarisCAM">
      <figcaption><b>Fig. 8-1</b>　Pestaña Machine: lista de puertos y actualización, velocidad y Connect, lecturas en vivo, progreso del trabajo y botones de ejecutar / origen / puestas a cero / emergencia</figcaption>
    </figure>
    <p>Antes de conectar, todos los botones de comando excepto Connect están atenuados. Durante el envío solo están disponibles Pause, Resume y E-STOP.</p>

    <h2 id="run">2. Enviar un programa</h2>
    <ol class="steps">
      <li>Conecta primero el controlador (ver arriba).</li>
      <li>Pulsa <strong>Run G-code on machine…</strong> (o <strong>File → Run G-code on machine…</strong>) y elige el archivo <code>.nc</code> exportado y verificado en el simulador.</li>
      <li>El trabajo se envía línea a línea con el control de flujo por conteo de caracteres de GRBL, sin desbordar el búfer del controlador. La barra avanza y la etiqueta muestra algo como <code>Sending… 240 / 1658 lines</code>.</li>
      <li>Cuando se confirma la última línea, la etiqueta muestra <code>Done ✓ (N lines)</code>; si el controlador informa de un error, muestra <code>Error ✖ — press E-STOP, then Unlock $X</code>.</li>
    </ol>
    <p>Si el trabajo se detiene por una alarma: pulsa <strong>E-STOP</strong> (reinicio lógico), elimina la causa y pulsa <strong>Unlock $X</strong> para quitar la alarma antes de relanzar.</p>

    <h2 id="controls">3. Botones de control</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Botón (interfaz inglesa)</th><th>G-code / acción</th><th>Disponible cuando…</th></tr></thead>
        <tbody>
          <tr><td>Connect / Disconnect</td><td>Abre / cierra el puerto serie e inicia / detiene la consulta de estado.</td><td>siempre (con puerto elegido).</td></tr>
          <tr><td>Run G-code on machine…</td><td>Elegir un archivo <code>.nc</code> / <code>.gcode</code> y enviarlo al controlador.</td><td>conectado y sin trabajo en curso.</td></tr>
          <tr><td>Pause</td><td>Retención de avance (<code>!</code>): detiene el movimiento manteniendo la posición.</td><td>conectado (durante un trabajo).</td></tr>
          <tr><td>Resume</td><td>Inicio de ciclo (<code>~</code>): continúa desde la pausa.</td><td>conectado (durante un trabajo).</td></tr>
          <tr><td>$H Home</td><td>Hace el origen máquina buscando los finales de carrera.</td><td>conectado y sin trabajo en curso.</td></tr>
          <tr><td>Zero XY</td><td><code>G10 L20 P1 X0 Y0</code>: define la posición X/Y actual como origen de pieza.</td><td>conectado y sin trabajo en curso.</td></tr>
          <tr><td>Zero Z</td><td><code>G10 L20 P1 Z0</code>: define la posición Z actual como origen de pieza (cara superior de la chapa).</td><td>conectado y sin trabajo en curso.</td></tr>
          <tr><td>E-STOP</td><td>Reinicio lógico (Ctrl-X): detiene el movimiento de inmediato; GRBL pasa a estado reiniciado.</td><td>conectado.</td></tr>
          <tr><td>Unlock $X</td><td>Quita el bloqueo de alarma de GRBL tras confirmar que la máquina está segura.</td><td>conectado y sin trabajo en curso.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="flow">4. Lista de comprobación para el primer mecanizado</h2>
    <ol class="steps">
      <li>Simula el archivo <code>.nc</code> en FarisCAM y confirma que no hay errores ✖.</li>
      <li>Sujeta firmemente la chapa, monta la fresa correcta y comprueba su apriete.</li>
      <li>Enciende la máquina, conéctate en la pestaña Machine y ejecuta <strong>$H Home</strong> (máquinas con finales de carrera; si no los tiene, mueve a mano a una posición segura).</li>
      <li>Ve al origen de pieza deseado y pulsa <strong>Zero XY</strong>; haz que la punta toque suavemente la cara superior de la chapa y pulsa <strong>Zero Z</strong>.</li>
      <li>Haz una <strong>pasada en vacío</strong> (herramienta elevada o sin material): lanza con <strong>Run G-code on machine…</strong>, con la mano cerca del E-STOP, y comprueba que la fresa sigue los contornos y vuelve a Safe Z.</li>
      <li>Empieza el corte real, vigila las primeras pasadas y la aspiración; ante cualquier ruido o imagen anómala pulsa <strong>Pause</strong>.</li>
      <li>Al terminar, husillo apagado (M5) y herramienta elevada; retira la pieza y limpia las pestañas.</li>
    </ol>

    <h2 id="safety">5. Seguridad y límites</h2>
    <ul class="checks">
      <li>E-STOP es un <strong>reinicio lógico</strong>; solo el paro de emergencia físico, que corta la alimentación de los motores, detiene la máquina de verdad.</li>
      <li>La comprobación de límites lógicos de FarisCAM se hace al simular en el Mac y no revisa los límites del propio controlador: configura también los recorridos en GRBL / FluidNC.</li>
      <li>FarisCAM solo abre el puerto serie al pulsar Connect y lo libera al cerrar la ventana o pulsar Disconnect.</li>
      <li>Usa la misma versión de FarisCAM y los mismos ajustes para simular y mecanizar; si cambias parámetros a medias, vuelve a exportar y simular.</li>
    </ul>

    <h2 id="next">6. Siguiente paso</h2>
    <ul class="checks">
      <li>Cambiar idioma o tema: ver <a href="appearance.html">Aspecto, idioma y atajos</a>.</li>
      <li>¿No conecta o falló el trabajo? Ver <a href="faq.html">Preguntas frecuentes y solución de problemas</a>.</li>
    </ul>
    """,
}

CHAPTERS["appearance"] = {
    "title": "Aspecto, idioma y atajos",
    "summary": "Aspecto claro / oscuro según macOS, seis idiomas de interfaz (árabe de derecha a izquierda), todos los atajos de teclado y ratón y la ventana Acerca de.",
    "lead": "FarisCAM quiere sentirse como una app nativa de Mac. Este capítulo presenta el aspecto claro y oscuro, los seis idiomas de interfaz y los atajos de teclado y ratón que agilizan el trabajo.",
    "body": """
    <h2 id="theme">1. Aspecto claro y oscuro</h2>
    <p>FarisCAM sigue automáticamente el aspecto de macOS: cambia entre claro y oscuro en Ajustes del Sistema → Apariencia y la app se actualiza al instante — claro sobre fondo crema con acentos burdeos y detalles dorados; oscuro sobre fondo antracita con la misma paleta refinada. El lienzo permanece oscuro en ambos temas para mantener buen contraste en contornos y trayectorias.</p>
    <figure class="shot">
      <img src="{{P}}images/dark-theme.png" alt="FarisCAM en aspecto oscuro">
      <figcaption><b>Fig. 9-1</b>　Aspecto oscuro: la misma pieza y trayectoria de ejemplo en la paleta oscura</figcaption>
    </figure>

    <h2 id="language">2. Seis idiomas de interfaz</h2>
    <p>FarisCAM está disponible en seis idiomas: <strong>简体中文, English, العربية, Deutsch, Français, Español</strong>. El árabe cambia toda la maquetación a derecha a izquierda.</p>
    <ul class="checks">
      <li><strong>Por defecto:</strong> al arrancar sigue el idioma de macOS; si no es uno de los seis admitidos, usa <strong>inglés</strong>. No aparece ningún diálogo de selección en el primer inicio.</li>
      <li><strong>Cambiar cuando quieras:</strong> elige <strong>View → Language → Español</strong> (o 简体中文 / English / العربية / Deutsch / Français). Toda la interfaz —barra de herramientas, menús, paneles, diálogos, mensajes de estado y comprobaciones de simulación— se actualiza al instante.</li>
      <li><strong>Elección recordada:</strong> el idioma elegido manualmente se guarda en las preferencias (clave <code>ui/language</code> en <code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code>) y tiene prioridad sobre el idioma del sistema en el siguiente arranque.</li>
      <li><strong>Volver a seguir al sistema:</strong> para que FarisCAM vuelva a seguir a macOS, borra la preferencia <code>ui/language</code> en Terminal (por ejemplo <code>defaults delete com.fariscam.FarisCAM ui/language</code>) y reinicia la app.</li>
    </ul>
    <p>Todas las capturas de este manual muestran la interfaz inglesa; la maquetación y los controles son idénticos en los demás idiomas, solo cambian los textos traducidos.</p>

    <h2 id="shortcuts">3. Atajos de teclado y ratón</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Atajo</th><th>Acción</th><th>Ubicación</th></tr></thead>
        <tbody>
          <tr><td><kbd>⌘O</kbd></td><td>Open DXF… — cargar un dibujo</td><td>Menú File / barra de herramientas</td></tr>
          <tr><td><kbd>⌘S</kbd></td><td>Export G-code… — guardar la trayectoria actual en <code>.nc</code></td><td>Menú File / barra de herramientas / pestaña CAM</td></tr>
          <tr><td><kbd>F</kbd></td><td>Fit view — encajar la pieza o el programa cargado en el lienzo</td><td>Menú View / barra de herramientas</td></tr>
          <tr><td><kbd>⌘Q</kbd></td><td>Salir de FarisCAM</td><td>Menú File</td></tr>
          <tr><td>Rueda del ratón</td><td>Acercar / alejar el lienzo</td><td>Lienzo</td></tr>
          <tr><td>Arrastrar con botón izquierdo</td><td>Desplazar el lienzo</td><td>Lienzo</td></tr>
          <tr><td>Pasar el cursor</td><td>Coordenadas del cursor en vivo (mm) abajo a la derecha</td><td>Lienzo → barra de estado</td></tr>
          <tr><td>Clic en una captura</td><td>Ampliar en una lightbox (otro clic o <kbd>Esc</kbd> para cerrar)</td><td>Este manual</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="about">4. Acerca de y privacidad</h2>
    <p><strong>Help → About FarisCAM</strong> muestra el nombre y la versión (<code>0.4.0</code>). FarisCAM funciona por completo en local: solo abre un puerto serie al pulsar Connect y no sube nada a ningún sitio. Las preferencias de interfaz están en <code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code> y los preajustes personalizados en <code>~/Library/Application Support/FarisCAM/presets.json</code>. Los dibujos DXF y el G-code exportado solo se guardan en los lugares que elijas.</p>

    <h2 id="next">5. Siguiente paso</h2>
    <ul class="checks">
      <li>Buscar una solución: ver <a href="faq.html">Preguntas frecuentes y solución de problemas</a>.</li>
      <li>Volver a la vista general: ver <a href="overview.html">Vista general e inicio rápido</a>.</li>
    </ul>
    """,
}

CHAPTERS["faq"] = {
    "title": "Preguntas frecuentes y solución de problemas",
    "summary": "El flujo completo en una página, la lista de comprobación antes de cortar y las soluciones a los problemas más comunes de DXF, trayectoria, simulación, máquina e idioma.",
    "lead": "Este capítulo reúne las preguntas más frecuentes de los principiantes: el flujo completo en una página, la lista de comprobación de seguridad antes de cortar y una tabla «síntoma → causa → solución» para importación DXF, trayectoria, simulación, conexión de máquina e idioma.",
    "body": """
    <h2 id="flow">1. El flujo completo de un vistazo</h2>
    <ol class="steps">
      <li><strong>Dibujar la pieza</strong>: en un CAD traza un contorno exterior 2D cerrado y agujeros cerrados, y exporta DXF (unidad definida, geometría en el espacio de modelo).</li>
      <li>En FarisCAM pulsa <strong>Open DXF…</strong> (<kbd>⌘O</kbd>) y revisa dimensiones y recuento de contornos en la barra de estado (<code>outer / holes / islands / open</code>).</li>
      <li>En <strong>Inspector → CAM</strong> <strong>elige un preajuste</strong> (por ejemplo «Carbon fibre 3 mm · ⌀3») y ajusta diámetro, profundidad, pasada, avance, husillo y pestañas.</li>
      <li><strong>Opcional — Nest…:</strong> llena una chapa con tus dimensiones, margen, separación y copias.</li>
      <li><strong>Export G-code…</strong> (<kbd>⌘S</kbd>) guarda el archivo <code>.nc</code>.</li>
      <li><strong>Simulate G-code…</strong>: abre el archivo exportado, reprodúcelo y elimina todos los errores ✖.</li>
      <li><strong>Opcional — pestaña Machine:</strong> conecta por USB, fija el origen de pieza (Zero XY / Zero Z) y pulsa <strong>Run G-code on machine…</strong> para elegir el archivo validado.</li>
    </ol>
    <div class="tip">
      <span class="tag">Consejo</span>Los pasos 1–6 solo necesitan un Mac; solo el paso 7 requiere una fresadora GRBL / FluidNC.
    </div>

    <h2 id="checklist">2. Lista de comprobación antes de cortar</h2>
    <ul class="checks">
      <li>Diámetro de herramienta en FarisCAM = fresa realmente montada en el husillo.</li>
      <li>Para corte completo, Cut depth = espesor de la chapa; pestañas activas (4 pestañas de 6–8 mm de ancho es un buen valor por defecto) y más finas que la chapa.</li>
      <li>Bajada por pasada, avance y penetración adecuados al material (los preajustes integrados son buenos puntos de partida).</li>
      <li>Si usaste anidado: Margin y Gap suficientes para el radio de herramienta y las pestañas que sobresalen.</li>
      <li>La simulación muestra «✓ No issues» sin cortes en el aire inesperados.</li>
      <li>Máquina: chapa bien sujeta, origen de pieza (Zero XY / Zero Z) en la cara superior, paro de emergencia físico a mano, primera pasada en vacío.</li>
    </ul>

    <h2 id="common">3. Preguntas frecuentes y soluciones</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Síntoma</th><th>Causa probable</th><th>Solución</th></tr></thead>
        <tbody>
          <tr><td>Dimensiones incorrectas tras importar</td><td>Unidad DXF no definida o errónea</td><td>Define la unidad en CAD y vuelve a exportar; compara <code>W × H</code> de la barra de estado con las medidas reales.</td></tr>
          <tr><td>Mensaje «No geometry» o lienzo vacío</td><td>El dibujo solo contiene entidades ignoradas, o la geometría está en bloques / espacio de presentación / 3D</td><td>Lleva la geometría al espacio de modelo, descompón bloques y usa entidades 2D LINE / LWPOLYLINE / CIRCLE / ARC / ELLIPSE / SPLINE.</td></tr>
          <tr><td>Un contorno aparece en <code>open</code> en vez de exterior / agujero</td><td>Huecos entre polilíneas o arcos</td><td>Cierra el lazo en CAD (JOIN, CLOSE, ajuste de extremos) y vuelve a exportar.</td></tr>
          <tr><td>«hole loop skipped: too small for ⌀X mm tool»</td><td>Agujero más pequeño que la herramienta</td><td>Usa una fresa de menor diámetro o no cortes ese agujero.</td></tr>
          <tr><td>Aviso «cuts below plate bottom (Z &lt; −…)»</td><td>El <strong>Cut depth</strong> CAM es menor que la profundidad del programa</td><td>Elige el preajuste usado al exportar antes de pulsar Simulate G-code… (o pon Cut depth igual al espesor de la chapa).</td></tr>
          <tr><td>La simulación indica «exceeds soft limits»</td><td>X/Y fuera de ±300 mm o Z fuera de rango</td><td>Revisa la posición del dibujo en CAD / las dimensiones de la chapa anidada; sitúa el programa dentro del rango comprobado o en la zona esperada.</td></tr>
          <tr><td>La pestaña Machine muestra «(no serial ports found)»</td><td>Cable, controlador o puerto ocupado por otro programa</td><td>Usa cable USB de datos y puerto directo, cierra otros programas de envío (Arduino IDE, Candle), reconecta, pulsa ⟳ y elige el nuevo puerto.</td></tr>
          <tr><td>El trabajo se detiene con error</td><td>Alarma del controlador (finales de carrera, reinicio, línea errónea)</td><td>Pulsa <strong>E-STOP</strong> (reinicio lógico), elimina la causa, pulsa <strong>Unlock $X</strong>, revisa el archivo y relanza.</td></tr>
          <tr><td>macOS bloquea el primer arranque</td><td>Firma ad hoc, no notarizada</td><td>Pulsa <strong>Done</strong>, ejecuta <code>xattr -dr com.apple.quarantine /Applications/FarisCAM.app</code> y vuelve a abrir. Ver <a href="install.html">Instalación, inicio y archivos</a>.</td></tr>
          <tr><td>Idioma de interfaz inesperado</td><td>FarisCAM sigue el idioma del sistema hasta que elijas uno manualmente</td><td>Elige en <strong>View → Language → Español / English / …</strong>; la elección se recuerda. Ver <a href="appearance.html">Aspecto, idioma y atajos</a>.</td></tr>
          <tr><td>No se puede borrar un preajuste / guardar un nombre</td><td>Los preajustes integrados están protegidos; los nombres duplicados se rechazan</td><td>Solo se borran con ✕ los preajustes personalizados guardados con <strong>Save…</strong>; si el nombre choca con uno integrado, elige otro.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">4. Más información</h2>
    <ul class="checks">
      <li>Página del proyecto y descarga: <a href="https://github.com/Kboushi/fariscam" target="_blank" rel="noopener">github.com/Kboushi/fariscam</a>; último DMG en Releases.</li>
      <li>Compilación por línea de comandos y regeneración del icono: ver <a href="install.html">Instalación, inicio y archivos</a>.</li>
      <li>Archivos de ejemplo: <code>examples/quad_plate.dxf</code> y <code>examples/quad_plate_cf3.nc</code> en el repositorio.</li>
      <li>¿Sigue sin resolverse? Consulta el capítulo correspondiente: <a href="overview.html">Inicio rápido</a>, <a href="dxf.html">Importar DXF</a>, <a href="toolpath.html">Trayectorias</a>, <a href="nest.html">Anidado</a>, <a href="export.html">Exportar G-code</a>, <a href="simulate.html">Simulación y verificación</a>, <a href="machine.html">Control de máquina</a>.</li>
    </ul>
    """,
}

import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from fariscam_docs_3d import CHAPTERS_3D
CHAPTERS["threed"] = CHAPTERS_3D['es']
