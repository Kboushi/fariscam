# FarisCAM

[English](README.md) | [简体中文](README.zh.md) | [العربية](README.ar.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | **Español**

<img src="https://kboushi.github.io/fariscam/images/icon.png" width="120" alt="Icono de FarisCAM">

FarisCAM es una aplicación de escritorio CAD y CAM 2D/3D para macOS dedicada al corte de chapa y al fresado 3D en CNC, desarrollada con Python, PySide6, ezdxf, shapely y pyserial. Convierte un dibujo DXF —por ejemplo, una placa de chasis de dron de fibra de carbono— en G-code limpio y compatible con GRBL: importa y previsualiza el dibujo, clasifica los contornos, genera las trayectorias de herramienta, anida las piezas en una chapa, simula el programa y lo envía a un controlador GRBL / FluidNC por puerto serie USB. La interfaz está disponible en seis idiomas.

![Ventana principal de FarisCAM](https://kboushi.github.io/fariscam/screenshot.png)

**Manual de usuario:** [kboushi.github.io/fariscam](https://kboushi.github.io/fariscam/) es una guía paso a paso con capturas, disponible en los seis idiomas.

## Funciones

- **Importación de DXF y análisis de contornos:** las entidades LINE, CIRCLE, ARC, SPLINE y LWPOLYLINE se convierten en polilíneas (las unidades se convierten automáticamente a milímetros) y se clasifican en contornos exteriores, agujeros, islas y líneas abiertas. Los bloques (INSERT) se expanden, se detectan roles por capa (`POCKET*` = bolsillo, `DRILL*` = taladrado, capas `DEFPOINTS` y de construcción ignoradas), y un informe de importación muestra por capa los recuentos de cerrados / abiertos / autointersectados para elegir qué capas importar. Las autointersecciones se reparan, los huecos pequeños se cierran solos y las unidades ausentes se explican con claridad. Incluye una placa de cuadricóptero de 90 × 70 mm como demo.
- **Motor de trayectorias:** compensación del radio de herramienta mediante desplazamientos con shapely, fresado en concordancia, pasadas de profundidad con bajada escalonada, entrada recta o en rampa, entrada / salida tangencial, pestañas de sujeción en los contornos exteriores, vaciado de bolsillos con islas, taladrado con picoteo, agujeros primero y desplazamientos al vecino más cercano entre operaciones. Los lazos cerrados se ajustan a arcos G2/G3 dentro de la tolerancia de arco. Los agujeros más pequeños que la herramienta se omiten con un aviso.
- **Exportación de G-code y postprocesadores:** GRBL 1.1 / FluidNC, LinuxCNC y un subconjunto de Fanuc (número de programa O, inicio / fin con %, G40 G49 G80, retorno a origen G28) con avances modales y solo las palabras que cambian en cada línea. Los programas con varias herramientas se agrupan por herramienta con una pausa M0 para el cambio manual (o `Tn M6` para firmwares con macros), y antes de exportar se ejecuta un lint automático.
- **Tabla de herramientas y archivos de proyecto:** tabla de herramientas (T1 en la pestaña CAM, desde T2: diámetro, filos, tipo plano / bola / broca, longitud de corte, voladizo, ⌀ de mango y perfil de portaherramientas ER11 / ER16 / ER20 / ER25 o ninguno) con una herramienta distinta para contorno, bolsillo y taladrado; los archivos de proyecto ‎.fariscam‎ guardan el DXF o el ejemplo, los parámetros, las herramientas, las fijaciones y el postprocesador, con un menú de proyectos recientes.
- **Anidado en chapa:** anidado por estanterías en chapas de cualquier tamaño con margen, separación, rotación de 90°, copias y porcentaje de aprovechamiento; las piezas que no caben se notifican.
- **Preajustes de proceso:** preajustes integrados para fibra de carbono de 3 mm y 2 mm, aluminio de 3 mm y acrílico de 5 mm; también puedes guardar tus propios preajustes.
- **Simulador y comprobaciones:** reproducción con play, pausa, paso a paso, desplazamiento del deslizador, velocidad de 1× a 300× y marcador de herramienta en vivo. Las comprobaciones detectan excesos de límites suaves, movimientos rápidos que cruzan la pieza, cortes por debajo de la chapa, cortes al aire, corte antes de encender el husillo y colisiones con zonas prohibidas de fijaciones / bridas rectangulares. Las sugerencias de proceso comprueban el voladizo de la herramienta y la carga por filo según el material elegido, y el lint de GRBL avisa con número de línea de las instrucciones no admitidas.
- **Modelado CAD 3D:** un espacio de trabajo 3D propio (View → 3D Workspace, ⌘2) con modelador de pila de operaciones sobre un núcleo de campo de alturas de 0,5 mm: extrusión, cajera (ciega o pasante), recorte según croquis, revolución (cúpula, cono, cilindro, tronco de cono), matrices lineales y circulares, chaflán, redondeo y carcasa, a partir de croquis de rectángulo, círculo, ranura y polígono, con activar, reordenar, deshacer / rehacer, doce ejemplos 3D integrados e importación de mallas STL / OBJ. Exporta STL, STEP AP214, OBJ o sección DXF; la vista 3D orbita, desplaza, hace zoom, corta en cualquier Z, mide punto a punto y alterna entre sombreado, alambre y translúcido.
- **CAM 3D:** seis estrategias (capas 2.5D, desbaste waterline, desbaste paralelo, acabado paralelo, acabado waterline, acabado por proyección) con fresas planas, de bola y de punta redonda, paso lateral automático según la altura de cresta (scallop), sobreespesor de acabado y cara superior de bruto opcional. La simulación de arranque de material muestra en directo los volúmenes eliminado, restante y sobrecortado; las comprobaciones 3D añaden a las 2D el rápido a través del bruto, el corte bajo la base, el sobrecorte en la superficie del modelo y una comprobación de choque del conjunto completo de la herramienta: filos, mango y perfil del portaherramientas ER elegido (ER11 / ER16 / ER20 / ER25) se comprueban contra la pieza, y el mensaje indica el voladizo mínimo sin choque; el portaherramientas se dibuja en la simulación 3D. Los modelos 3D y los ajustes de CAM 3D se guardan en los proyectos `.fariscam`.
- **Control de máquina GRBL / FluidNC:** conexión por USB serie, envío de trabajos con control de flujo por conteo de caracteres de GRBL 1.1, estado, posición, avance y progreso en vivo, pausa / reanudar, origen ($H), puesta a cero de XY y Z, parada de emergencia E-STOP (reinicio por software) y desbloqueo ($X). Al conectar consulta el controlador ($I, $$) para mostrar la versión del firmware y el recorrido real ($130/$131/$132) en el panel Máquina, y mientras está conectado la comprobación de límites lógicos del simulador usa ese recorrido.
- **Interfaces 2D y 3D separadas:** dos pestañas grandes en la parte superior de la ventana (2D Sheet cutting / 3D Modeling & machining) cambian de espacio de trabajo; cada uno tiene su propia barra de herramientas, pestañas de inspector, color de acento e insignia en la barra de estado, para que corte de chapa y trabajo 3D nunca se mezclen.
- **Aspecto macOS:** los modos claro y oscuro siguen al sistema, con una paleta refinada de crema, burdeos y dorado y una barra de menús nativa.
- **Interfaz en seis idiomas:** 简体中文, English, العربية (de derecha a izquierda), Deutsch, Français y Español. FarisCAM sigue de forma predeterminada el idioma de macOS y usa inglés si no es uno de los seis admitidos; puedes cambiar de idioma en cualquier momento en Ver → Idioma y tu elección manual se recuerda.

## Descarga e instalación

Descarga la última versión: [FarisCAM 0.4.0 para Apple Silicon (arm64)](https://github.com/Kboushi/fariscam/releases/latest).

Hay un único DMG de instalación, con el texto de ayuda en inglés en la ventana de instalación. La interfaz de la aplicación sigue automáticamente el idioma de macOS; también puedes cambiar el idioma en Ver → Idioma.

1. Abre `FarisCAM-0.4.0-arm64.dmg`.
2. Arrastra **FarisCAM** a la carpeta **Applications** y expulsa la imagen de disco.
3. Abre FarisCAM desde Launchpad o Aplicaciones. La interfaz sigue el idioma de macOS (inglés si no es compatible); cámbialo en cualquier momento en Ver → Idioma.

Si macOS muestra un aviso como **«Apple could not verify ‘FarisCAM’ is free of malware…»**, pulsa **Done** (no pulses **Move to Trash**). Ocurre porque la aplicación tiene firma ad hoc y no está notarizada por Apple, no porque se haya detectado malware. Con FarisCAM en Applications, ejecuta en Terminal el siguiente comando para quitar la marca de cuarentena y vuelve a abrir la aplicación:

```bash
xattr -dr com.apple.quarantine /Applications/FarisCAM.app
```

Requiere un Mac con Apple Silicon (M1/M2/M3/M4, arm64).

## Compilar desde el código fuente

```bash
uv sync
uv run fariscam
./packaging/build_dmg.sh
```

`uv` usa automáticamente Python 3.15 según `.python-version`. El script de compilación genera `dist/FarisCAM-<version>-arm64.dmg`. Para regenerar el icono de la aplicación:

```bash
QT_QPA_PLATFORM=offscreen uv run python packaging/make_icon.py
```

## Ejemplos

- `examples/quad_plate.dxf` — placa de chasis de cuadricóptero de 90 × 70 mm (un contorno exterior, siete agujeros).
- `examples/quad_plate_cf3.nc` — G-code generado a partir de ese DXF con el preajuste *Carbon fibre 3 mm · ⌀3*.
- `examples/honeycomb.dxf` — panel aligerado en panal de abeja de 160 × 100 mm (90 cavidades hexagonales).
- `examples/gear.dxf` — engranaje recto de 14 dientes con taladro central y cinco agujeros de aligeramiento.
- `examples/robot_arm.dxf` — eslabón de brazo robótico de 180 × 44 mm con dos taladros y círculos de tornillos.
- `examples/truss.dxf` — soporte de celosía hexagonal de 147 × 170 mm con seis cavidades triangulares.
- `examples/wrench.dxf` — llave fija de 187 × 46 mm.

El botón *Demo part ▾* de la barra de herramientas cambia directamente entre los seis ejemplos integrados (placa quad, panel panal de abeja, engranaje, eslabón de brazo robótico, soporte de celosía hexagonal, llave fija) sin abrir ningún archivo. En el espacio 3D, ese mismo botón pasa a ser *3D example ▾* y lista doce modelos 3D integrados (placa de ejemplo, bloque escalonado, brida, torre con cúpula, tuerca hexagonal, escuadra en L, cuenco, carrete, disipador, placa con ranura, pomo estrella, tapa con brida): elegir un ejemplo 3D permanece en 3D y los ejemplos 2D solo aparecen en 2D.

Previsualiza siempre la trayectoria y ejecuta la simulación antes de enviar un programa a una máquina real.

## Estructura del proyecto

```text
src/fariscam/app.py        Ventana principal, diálogos, menús, cambio de idioma
src/fariscam/geometry.py   Lectura de DXF, clasificación de contornos, pieza de demo
src/fariscam/examples.py   Piezas de ejemplo integradas (6 piezas, exportación DXF)
src/fariscam/examples3d.py   Modelos de ejemplo 3D integrados (12 modelos)
src/fariscam/cam.py        Motor de trayectorias y escritura de G-code
src/fariscam/tools.py      Tabla de herramientas y asignación por operación
src/fariscam/post.py       Postprocesadores (GRBL, LinuxCNC, Fanuc) y lint de exportación
src/fariscam/project.py    Archivos de proyecto .fariscam y proyectos recientes
src/fariscam/nest.py       Anidado en chapa
src/fariscam/presets.py    Preajustes integrados y personalizados
src/fariscam/sim.py        Analizador de G-code, datos de reproducción, comprobaciones
src/fariscam/machine.py    Controlador serie GRBL
src/fariscam/solid.py     núcleo de operaciones 3D, campo de alturas, exportación STL / OBJ / STEP / sección
src/fariscam/cam3d.py     estrategias de trayectoria 3D, comprobaciones 3D, simulación de arranque
src/fariscam/view3d.py    vista 3D (órbita, desplazamiento, zoom, corte, medición)
src/fariscam/panel3d.py   panel de CAD 3D y CAM 3D del inspector
src/fariscam/canvas.py     Lienzo de estilo CAD
src/fariscam/theme.py      Tema claro / oscuro estilo macOS
src/fariscam/i18n.py       Traducciones en seis idiomas
src/fariscam/assets/       Icono de la aplicación
packaging/                 Scripts de compilación del DMG y notas de instalación
examples/                  Ejemplos de DXF y G-code
docs/                      Sitio del manual (GitHub Pages; inicio en inglés en docs/index.html)
docs/requirements.md       Requisitos por fases (chino)
tools/export_examples.py   Exportar las piezas de ejemplo a examples/*.dxf
tools/docs_site/           Generador del sitio del manual
```

## Privacidad

FarisCAM funciona por completo en local. Solo abre un puerto serie cuando pulsas «Conectar» y no sube nada a ningún sitio. Los preajustes personalizados se guardan en `~/Library/Application Support/FarisCAM/presets.json` y las preferencias de interfaz en `~/Library/Preferences/com.fariscam.FarisCAM.plist`.

## Licencia

Copyright © 2026 Kboushi.

Licenciado bajo la [Apache License, Version 2.0](LICENSE).
