"""UI translations for FarisCAM.

Each key maps to a tuple of strings in the order of ``LANGUAGE_ORDER``:
Chinese, English, Arabic, German, French, Spanish.
"""

from __future__ import annotations

from PySide6.QtCore import QLocale

LANGUAGE_ORDER = ("zh", "en", "ar", "de", "fr", "es")

LANGUAGES: dict[str, str] = {
    "zh": "简体中文",
    "en": "English",
    "ar": "العربية",
    "de": "Deutsch",
    "fr": "Français",
    "es": "Español",
}

DEFAULT_LANGUAGE = "en"
RTL_LANGUAGES = frozenset({"ar"})

_STRINGS: dict[str, tuple[str, str, str, str, str, str]] = {
    # Common
    "common.ok": ("确定", "OK", "موافق", "OK", "OK", "Aceptar"),
    "common.cancel": ("取消", "Cancel", "إلغاء", "Abbrechen", "Annuler", "Cancelar"),
    # Menus
    "menu.file": ("文件", "File", "ملف", "Datei", "Fichier", "Archivo"),
    "menu.view": ("视图", "View", "عرض", "Darstellung", "Affichage", "Ver"),
    "menu.language": ("语言", "Language", "اللغة", "Sprache", "Langue", "Idioma"),
    "menu.help": ("帮助", "Help", "مساعدة", "Hilfe", "Aide", "Ayuda"),
    "menu.about": (
        "关于 FarisCAM",
        "About FarisCAM",
        "حول FarisCAM",
        "Über FarisCAM",
        "À propos de FarisCAM",
        "Acerca de FarisCAM",
    ),
    "menu.quit": (
        "退出 FarisCAM",
        "Quit FarisCAM",
        "إنهاء FarisCAM",
        "FarisCAM beenden",
        "Quitter FarisCAM",
        "Salir de FarisCAM",
    ),
    "about.text": (
        "FarisCAM {version}\n用于 CNC 板材切割的桌面 2D CAM 工具 —— 输入 DXF，输出 G 代码。",
        "FarisCAM {version}\nDesktop 2D CAM for CNC plate cutting — DXF in, G-code out.",
        "FarisCAM {version}\nأداة CAM مكتبية ثنائية الأبعاد لقطع الصفائح على CNC — DXF للداخل، G-code للخارج.",
        "FarisCAM {version}\nDesktop-2D-CAM für CNC-Blechzuschnitt — DXF rein, G-Code raus.",
        "FarisCAM {version}\nCAM 2D de bureau pour la découpe de tôles CNC — DXF en entrée, G-code en sortie.",
        "FarisCAM {version}\nCAM 2D de escritorio para corte de chapa CNC — DXF de entrada, G-code de salida.",
    ),
    # Toolbar
    "toolbar.open": (
        "打开 DXF…",
        "Open DXF…",
        "فتح DXF…",
        "DXF öffnen…",
        "Ouvrir un DXF…",
        "Abrir DXF…",
    ),
    "toolbar.demo": (
        "示例零件",
        "Demo part",
        "قطعة تجريبية",
        "Beispielteil",
        "Pièce de démo",
        "Pieza de ejemplo",
    ),
    "toolbar.demo_tip": (
        "载入示例零件，点右侧箭头可切换其他示例",
        "Load the demo part; use the arrow to pick another example",
        "تحميل قطعة تجريبية؛ استخدم السهم لاختيار مثال آخر",
        "Beispielteil laden; über den Pfeil ein anderes Beispiel wählen",
        "Charger la pièce de démo ; utilisez la flèche pour un autre exemple",
        "Cargar la pieza de ejemplo; usa la flecha para elegir otro ejemplo",
    ),
    "example.quad_plate": (
        "四轴机架板（90 × 70）",
        "Quad frame plate (90 × 70)",
        "لوحة هيكل رباعية (90 × 70)",
        "Quad-Platte (90 × 70)",
        "Plaque quadri (90 × 70)",
        "Placa quad (90 × 70)",
    ),
    "example.honeycomb": (
        "蜂窝减重板（160 × 100）",
        "Honeycomb panel (160 × 100)",
        "لوحة خلايا النحل (160 × 100)",
        "Wabenplatte (160 × 100)",
        "Panneau nid d'abeille (160 × 100)",
        "Panel panal de abeja (160 × 100)",
    ),
    "example.gear": (
        "齿轮（14 齿）",
        "Gear wheel (14 teeth)",
        "ترس (14 سنًّا)",
        "Zahnrad (14 Zähne)",
        "Engrenage (14 dents)",
        "Engranaje (14 dientes)",
    ),
    "example.robot_arm": (
        "机械臂连杆（180 × 44）",
        "Robot arm link (180 × 44)",
        "وصلة ذراع روبوت (180 × 44)",
        "Roboterarm-Glied (180 × 44)",
        "Biellette de bras robot (180 × 44)",
        "Eslabón de brazo robótico (180 × 44)",
    ),
    "example.truss": (
        "六角桁架支架（147 × 170）",
        "Hex truss bracket (147 × 170)",
        "دعامة جمالون سداسية (147 × 170)",
        "Sechskant-Fachwerkträger (147 × 170)",
        "Support treillis hexagonal (147 × 170)",
        "Soporte de celosía hexagonal (147 × 170)",
    ),
    "example.wrench": (
        "开口扳手（187 × 46）",
        "Open-end wrench (187 × 46)",
        "مفتاح ربط (187 × 46)",
        "Gabelschlüssel (187 × 46)",
        "Clé plate (187 × 46)",
        "Llave fija (187 × 46)",
    ),
    "toolbar.fit": (
        "适应视图",
        "Fit view",
        "ملاءمة العرض",
        "Ansicht einpassen",
        "Ajuster la vue",
        "Ajustar vista",
    ),
    "toolbar.nest": (
        "排版…",
        "Nest…",
        "الترتيب…",
        "Verschachteln…",
        "Imbriquer…",
        "Anidar…",
    ),
    "toolbar.export": (
        "导出 G 代码…",
        "Export G-code…",
        "تصدير G-code…",
        "G-Code exportieren…",
        "Exporter le G-code…",
        "Exportar G-code…",
    ),
    "toolbar.simulate": (
        "仿真 G 代码…",
        "Simulate G-code…",
        "محاكاة G-code…",
        "G-Code simulieren…",
        "Simuler le G-code…",
        "Simular G-code…",
    ),
    # Inspector
    "inspector.title": ("检查器", "Inspector", "المفتش", "Inspektor", "Inspecteur", "Inspector"),
    "inspector.cam": ("CAM", "CAM", "CAM", "CAM", "CAM", "CAM"),
    "inspector.machine": ("机床", "Machine", "الآلة", "Maschine", "Machine", "Máquina"),
    # CAM panel
    "cam.save": ("保存…", "Save…", "حفظ…", "Speichern…", "Enregistrer…", "Guardar…"),
    "cam.save_tip": (
        "将当前参数保存为预设",
        "Save current parameters as a preset",
        "حفظ المعلمات الحالية كإعداد مسبق",
        "Aktuelle Parameter als Voreinstellung speichern",
        "Enregistrer les paramètres actuels comme préréglage",
        "Guardar los parámetros actuales como preajuste",
    ),
    "cam.delete_tip": (
        "删除选中的自定义预设",
        "Delete selected custom preset",
        "حذف الإعداد المسبق المخصص المحدد",
        "Ausgewählte eigene Voreinstellung löschen",
        "Supprimer le préréglage personnalisé sélectionné",
        "Eliminar el preajuste personalizado seleccionado",
    ),
    "cam.tool_diameter": (
        "刀具 ⌀ (mm)",
        "Tool ⌀ (mm)",
        "قطر الأداة ⌀ (مم)",
        "Werkzeug ⌀ (mm)",
        "Outil ⌀ (mm)",
        "Herramienta ⌀ (mm)",
    ),
    "cam.cut_depth": (
        "切割深度 (mm)",
        "Cut depth (mm)",
        "عمق القطع (مم)",
        "Schnitttiefe (mm)",
        "Profondeur de coupe (mm)",
        "Profundidad de corte (mm)",
    ),
    "cam.step_down": (
        "每层下刀 (mm)",
        "Step-down (mm)",
        "النزول التدريجي (مم)",
        "Zustellung (mm)",
        "Descente par passe (mm)",
        "Bajada por pasada (mm)",
    ),
    "cam.feed_rate": (
        "进给速度 (mm/min)",
        "Feed (mm/min)",
        "سرعة التغذية (مم/دقيقة)",
        "Vorschub (mm/min)",
        "Avance (mm/min)",
        "Avance (mm/min)",
    ),
    "cam.plunge_rate": (
        "下刀速度 (mm/min)",
        "Plunge (mm/min)",
        "سرعة الغطس (مم/دقيقة)",
        "Eintauchgeschwindigkeit (mm/min)",
        "Plongée (mm/min)",
        "Penetración (mm/min)",
    ),
    "cam.spindle_rpm": (
        "主轴转速 (rpm)",
        "Spindle (rpm)",
        "المغزل (دورة/دقيقة)",
        "Spindel (U/min)",
        "Broche (tr/min)",
        "Husillo (rpm)",
    ),
    "cam.safe_z": (
        "安全高度 Z (mm)",
        "Safe Z (mm)",
        "ارتفاع آمن Z (مم)",
        "Sicherheits-Z (mm)",
        "Z de sécurité (mm)",
        "Z de seguridad (mm)",
    ),
    "cam.tabs": (
        "连接桥",
        "Tabs",
        "وصلات التثبيت",
        "Haltestege",
        "Languettes",
        "Pestañas",
    ),
    "cam.tab_width": (
        "连接桥宽度 (mm)",
        "Tab width (mm)",
        "عرض وصلة التثبيت (مم)",
        "Stegbreite (mm)",
        "Largeur de languette (mm)",
        "Ancho de pestaña (mm)",
    ),
    "cam.tab_thickness": (
        "连接桥厚度 (mm)",
        "Tab thickness (mm)",
        "سماكة وصلة التثبيت (مم)",
        "Stegdicke (mm)",
        "Épaisseur de languette (mm)",
        "Grosor de pestaña (mm)",
    ),
    "cam.show_preview": (
        "显示刀路预览",
        "Show toolpath preview",
        "إظهار معاينة مسار الأداة",
        "Werkzeugweg-Vorschau anzeigen",
        "Afficher l'aperçu de la trajectoire",
        "Mostrar vista previa de la trayectoria",
    ),
    # Simulation
    "sim.title": ("仿真", "Simulation", "المحاكاة", "Simulation", "Simulation", "Simulación"),
    "sim.restart": ("重新开始", "Restart", "إعادة التشغيل", "Neu starten", "Redémarrer", "Reiniciar"),
    "sim.play": (
        "播放 / 暂停",
        "Play / Pause",
        "تشغيل / إيقاف مؤقت",
        "Wiedergabe / Pause",
        "Lecture / Pause",
        "Reproducir / Pausa",
    ),
    "sim.step": (
        "下一步移动",
        "Next move",
        "الحركة التالية",
        "Nächster Schritt",
        "Étape suivante",
        "Siguiente movimiento",
    ),
    "sim.no_issues": (
        "✓ 未发现问题 · {moves} 步移动 · 切割 {cut} mm / 空程 {rapid} mm",
        "✓ No issues · {moves} moves · cut {cut} mm / travel {rapid} mm",
        "✓ لا توجد مشكلات · {moves} حركة · قطع {cut} مم / تنقل {rapid} مم",
        "✓ Keine Probleme · {moves} Bewegungen · Schnitt {cut} mm / Leerfahrt {rapid} mm",
        "✓ Aucun problème · {moves} mouvements · coupe {cut} mm / trajet {rapid} mm",
        "✓ Sin problemas · {moves} movimientos · corte {cut} mm / recorrido {rapid} mm",
    ),
    "sim.line": (
        "{icon} 第 {line} 行：{msg}",
        "{icon} line {line}: {msg}",
        "{icon} السطر {line}: {msg}",
        "{icon} Zeile {line}: {msg}",
        "{icon} ligne {line} : {msg}",
        "{icon} línea {line}: {msg}",
    ),
    "sim.more": (
        "… 另有 {n} 条",
        "… and {n} more",
        "… و{n} أخرى",
        "… und {n} weitere",
        "… et {n} de plus",
        "… y {n} más",
    ),
    # Status bar
    "status.loaded": (
        "已加载 {name}：{moves} 步移动，{issues} 个问题",
        "Loaded {name}: {moves} moves, {issues} issue(s)",
        "تم تحميل {name}: {moves} حركة، {issues} مشكلة",
        "{name} geladen: {moves} Bewegungen, {issues} Problem(e)",
        "{name} chargé : {moves} mouvements, {issues} problème(s)",
        "{name} cargado: {moves} movimientos, {issues} problema(s)",
    ),
    "status.saved": (
        "已保存 {filename}",
        "Saved {filename}",
        "تم حفظ {filename}",
        "{filename} gespeichert",
        "{filename} enregistré",
        "{filename} guardado",
    ),
    "status.soft_reset": (
        "已发送软复位 (Ctrl-X)",
        "Soft reset sent (Ctrl-X)",
        "تم إرسال إعادة الضبط اللينة (Ctrl-X)",
        "Soft-Reset gesendet (Strg-X)",
        "Réinitialisation logicielle envoyée (Ctrl-X)",
        "Reinicio por software enviado (Ctrl-X)",
    ),
    "status.part": (
        "{source}  ·  {w} × {h} mm  ·  外轮廓 {outer} / 孔 {hole} / 岛 {island} / 开放 {open}",
        "{source}  ·  {w} × {h} mm  ·  {outer} outer / {hole} holes / {island} islands / {open} open",
        "{source}  ·  {w} × {h} مم  ·  خارجي {outer} / فتحات {hole} / جزر {island} / مفتوح {open}",
        "{source}  ·  {w} × {h} mm  ·  {outer} außen / {hole} Bohrungen / {island} Inseln / {open} offen",
        "{source}  ·  {w} × {h} mm  ·  {outer} externes / {hole} trous / {island} îlots / {open} ouverts",
        "{source}  ·  {w} × {h} mm  ·  {outer} exteriores / {hole} agujeros / {island} islas / {open} abiertos",
    ),
    "status.cut": (
        "  ·  切割 {cut} mm",
        "  ·  cut {cut} mm",
        "  ·  قطع {cut} مم",
        "  ·  Schnitt {cut} mm",
        "  ·  coupe {cut} mm",
        "  ·  corte {cut} mm",
    ),
    "source.demo": (
        "示例：90 × 70 mm 四轴机架板",
        "Demo: 90 × 70 mm quad plate",
        "تجريبي: لوحة رباعية 90 × 70 مم",
        "Demo: 90 × 70 mm Quad-Platte",
        "Démo : plaque quadri 90 × 70 mm",
        "Demo: placa quad 90 × 70 mm",
    ),
    "source.nested": (
        "排版：{n} 个零件 · {sheet} mm · 利用率 {util}%",
        "Nested: {n} parts on {sheet} mm · utilization {util}%",
        "مرتب: {n} قطعة على {sheet} مم · الاستفادة {util}%",
        "Verschachtelt: {n} Teile auf {sheet} mm · Ausnutzung {util}%",
        "Imbriqué : {n} pièces sur {sheet} mm · utilisation {util} %",
        "Anidado: {n} piezas en {sheet} mm · utilización {util}%",
    ),
    # Machine panel
    "machine.no_ports": (
        "（未发现串口）",
        "(no serial ports found)",
        "(لم يتم العثور على منافذ تسلسلية)",
        "(keine seriellen Anschlüsse gefunden)",
        "(aucun port série trouvé)",
        "(no se encontraron puertos serie)",
    ),
    "machine.refresh_tip": (
        "刷新串口列表",
        "Refresh serial ports",
        "تحديث المنافذ التسلسلية",
        "Serielle Anschlüsse aktualisieren",
        "Actualiser les ports série",
        "Actualizar puertos serie",
    ),
    "machine.connect": ("连接", "Connect", "اتصال", "Verbinden", "Connecter", "Conectar"),
    "machine.disconnect": (
        "断开",
        "Disconnect",
        "قطع الاتصال",
        "Trennen",
        "Déconnecter",
        "Desconectar",
    ),
    "machine.state": ("状态", "State", "الحالة", "Status", "État", "Estado"),
    "machine.position": ("位置", "Position", "الموضع", "Position", "Position", "Posición"),
    "machine.feed_s": (
        "进给 / 转速",
        "Feed / S",
        "التغذية / S",
        "Vorschub / S",
        "Avance / S",
        "Avance / S",
    ),
    "machine.controller": (
        "控制器",
        "Controller",
        "المتحكم",
        "Steuerung",
        "Contrôleur",
        "Controlador",
    ),
    "machine.info": (
        "{ver} · 行程 {x} × {y} × {z} mm",
        "{ver} · travel {x} × {y} × {z} mm",
        "{ver} · المدى {x} × {y} × {z} مم",
        "{ver} · Verfahrweg {x} × {y} × {z} mm",
        "{ver} · course {x} × {y} × {z} mm",
        "{ver} · recorrido {x} × {y} × {z} mm",
    ),
    "machine.no_program": (
        "无程序",
        "No program",
        "لا يوجد برنامج",
        "Kein Programm",
        "Aucun programme",
        "Sin programa",
    ),
    "machine.run": (
        "在机床上运行 G 代码…",
        "Run G-code on machine…",
        "تشغيل G-code على الآلة…",
        "G-Code auf Maschine ausführen…",
        "Exécuter le G-code sur la machine…",
        "Ejecutar G-code en la máquina…",
    ),
    "machine.pause": ("暂停", "Pause", "إيقاف مؤقت", "Pause", "Pause", "Pausa"),
    "machine.resume": ("继续", "Resume", "استئناف", "Fortsetzen", "Reprendre", "Reanudar"),
    "machine.home": (
        "回零 $H",
        "$H Home",
        "$H العودة إلى الصفر",
        "$H Referenzfahrt",
        "$H Origine",
        "$H Origen",
    ),
    "machine.zero_xy": (
        "清零 XY",
        "Zero XY",
        "تصفير XY",
        "XY nullen",
        "Zéro XY",
        "Cero XY",
    ),
    "machine.zero_z": ("清零 Z", "Zero Z", "تصفير Z", "Z nullen", "Zéro Z", "Cero Z"),
    "machine.unlock": (
        "解锁 $X",
        "Unlock $X",
        "فتح $X",
        "Entriegeln $X",
        "Déverrouiller $X",
        "Desbloquear $X",
    ),
    "machine.sending": (
        "发送中…",
        "Sending…",
        "جارٍ الإرسال…",
        "Senden…",
        "Envoi…",
        "Enviando…",
    ),
    "machine.done": (
        "完成 ✓（{n} 行）",
        "Done ✓ ({n} lines)",
        "تم ✓ ({n} سطرًا)",
        "Fertig ✓ ({n} Zeilen)",
        "Terminé ✓ ({n} lignes)",
        "Hecho ✓ ({n} líneas)",
    ),
    "machine.error": (
        "错误 ✖ — 按 E-STOP，然后解锁 $X",
        "Error ✖ — press E-STOP, then Unlock $X",
        "خطأ ✖ — اضغط E-STOP ثم فتح $X",
        "Fehler ✖ — E-STOP drücken, dann Entriegeln $X",
        "Erreur ✖ — appuyez sur E-STOP, puis Déverrouiller $X",
        "Error ✖ — pulsa E-STOP y luego Desbloquear $X",
    ),
    "machine.stopped": (
        "已停止（{sent} / {total} 行）",
        "Stopped ({sent} / {total} lines)",
        "متوقف ({sent} / {total} سطرًا)",
        "Gestoppt ({sent} / {total} Zeilen)",
        "Arrêté ({sent} / {total} lignes)",
        "Detenido ({sent} / {total} líneas)",
    ),
    "machine.lines": (
        "{sent} / {total} 行",
        "{sent} / {total} lines",
        "{sent} / {total} سطرًا",
        "{sent} / {total} Zeilen",
        "{sent} / {total} lignes",
        "{sent} / {total} líneas",
    ),
    # File dialogs
    "dialog.open_dxf": ("打开 DXF", "Open DXF", "فتح DXF", "DXF öffnen", "Ouvrir un DXF", "Abrir DXF"),
    "dialog.export_gcode": (
        "导出 G 代码",
        "Export G-code",
        "تصدير G-code",
        "G-Code exportieren",
        "Exporter le G-code",
        "Exportar G-code",
    ),
    "dialog.simulate": (
        "仿真 G 代码",
        "Simulate G-code",
        "محاكاة G-code",
        "G-Code simulieren",
        "Simuler le G-code",
        "Simular G-code",
    ),
    "dialog.run_machine": (
        "在机床上运行 G 代码",
        "Run G-code on machine",
        "تشغيل G-code على الآلة",
        "G-Code auf Maschine ausführen",
        "Exécuter le G-code sur la machine",
        "Ejecutar G-code en la máquina",
    ),
    "filter.dxf": (
        "DXF 文件 (*.dxf);;所有文件 (*)",
        "DXF files (*.dxf);;All files (*)",
        "ملفات DXF (*.dxf);;كل الملفات (*)",
        "DXF-Dateien (*.dxf);;Alle Dateien (*)",
        "Fichiers DXF (*.dxf);;Tous les fichiers (*)",
        "Archivos DXF (*.dxf);;Todos los archivos (*)",
    ),
    "filter.gcode": (
        "G-code (*.nc *.gcode *.tap *.txt);;所有文件 (*)",
        "G-code (*.nc *.gcode *.tap *.txt);;All files (*)",
        "G-code (*.nc *.gcode *.tap *.txt);;كل الملفات (*)",
        "G-Code (*.nc *.gcode *.tap *.txt);;Alle Dateien (*)",
        "G-code (*.nc *.gcode *.tap *.txt);;Tous les fichiers (*)",
        "G-code (*.nc *.gcode *.tap *.txt);;Todos los archivos (*)",
    ),
    "filter.gcode_save": (
        "G-code (*.nc *.gcode *.tap);;所有文件 (*)",
        "G-code (*.nc *.gcode *.tap);;All files (*)",
        "G-code (*.nc *.gcode *.tap);;كل الملفات (*)",
        "G-Code (*.nc *.gcode *.tap);;Alle Dateien (*)",
        "G-code (*.nc *.gcode *.tap);;Tous les fichiers (*)",
        "G-code (*.nc *.gcode *.tap);;Todos los archivos (*)",
    ),
    # Message boxes
    "msg.could_not_read": (
        "无法读取 {filename}：\n{exc}",
        "Could not read {filename}:\n{exc}",
        "تعذرت قراءة {filename}:\n{exc}",
        "{filename} konnte nicht gelesen werden:\n{exc}",
        "Impossible de lire {filename} :\n{exc}",
        "No se pudo leer {filename}:\n{exc}",
    ),
    "msg.no_motion": (
        "文件中没有运动指令。",
        "No motion commands found in this file.",
        "لم يتم العثور على أوامر حركة في هذا الملف.",
        "Keine Bewegungsbefehle in dieser Datei gefunden.",
        "Aucune commande de mouvement dans ce fichier.",
        "No se encontraron comandos de movimiento en este archivo.",
    ),
    "msg.no_port": (
        "未选择串口。\n请插上控制器并点击 ⟳ 刷新。",
        "No serial port selected.\nPlug in the controller and press ⟳ to refresh.",
        "لم يتم تحديد منفذ تسلسلي.\nوصّل وحدة التحكم واضغط ⟳ للتحديث.",
        "Kein serieller Anschluss ausgewählt.\nSteuerung anschließen und ⟳ zum Aktualisieren drücken.",
        "Aucun port série sélectionné.\nBranchez le contrôleur et appuyez sur ⟳ pour actualiser.",
        "No hay puerto serie seleccionado.\nConecta el controlador y pulsa ⟳ para actualizar.",
    ),
    "msg.could_not_open": (
        "无法打开 {port}：\n{exc}",
        "Could not open {port}:\n{exc}",
        "تعذر فتح {port}:\n{exc}",
        "{port} konnte nicht geöffnet werden:\n{exc}",
        "Impossible d'ouvrir {port} :\n{exc}",
        "No se pudo abrir {port}:\n{exc}",
    ),
    "msg.could_not_start": (
        "无法开始任务（机床忙或文件为空）。",
        "Could not start the job (machine busy or empty file).",
        "تعذر بدء المهمة (الآلة مشغولة أو الملف فارغ).",
        "Auftrag konnte nicht gestartet werden (Maschine beschäftigt oder Datei leer).",
        "Impossible de démarrer la tâche (machine occupée ou fichier vide).",
        "No se pudo iniciar el trabajo (máquina ocupada o archivo vacío).",
    ),
    "msg.could_not_load": (
        "无法加载 {filename}：\n{exc}",
        "Could not load {filename}:\n{exc}",
        "تعذر تحميل {filename}:\n{exc}",
        "{filename} konnte nicht geladen werden:\n{exc}",
        "Impossible de charger {filename} :\n{exc}",
        "No se pudo cargar {filename}:\n{exc}",
    ),
    "msg.no_geometry": (
        "此 DXF 中没有受支持的几何图形。",
        "No supported geometry found in this DXF.",
        "لم يتم العثور على هندسة مدعومة في ملف DXF هذا.",
        "Keine unterstützten Geometrien in dieser DXF gefunden.",
        "Aucune géométrie prise en charge dans ce DXF.",
        "No se encontró geometría compatible en este DXF.",
    ),
    "msg.builtin_name": (
        "该名称属于内置预设，请换一个名称。",
        "That name belongs to a built-in preset. Choose another name.",
        "هذا الاسم يخص إعدادًا مسبقًا مدمجًا. اختر اسمًا آخر.",
        "Dieser Name gehört zu einer integrierten Voreinstellung. Wählen Sie einen anderen Namen.",
        "Ce nom appartient à un préréglage intégré. Choisissez un autre nom.",
        "Ese nombre pertenece a un preajuste integrado. Elige otro nombre.",
    ),
    "msg.no_fit": (
        "使用这些设置，没有任何零件能放到板材上。",
        "No parts fit on the sheet with these settings.",
        "لا توجد قطع تتسع على الصفيحة بهذه الإعدادات.",
        "Mit diesen Einstellungen passt kein Teil auf das Blech.",
        "Aucune pièce ne tient sur la tôle avec ces réglages.",
        "Ninguna pieza cabe en la chapa con esta configuración.",
    ),
    "msg.unplaced": (
        "有 {n} 个零件放不下，已跳过。",
        "{n} part(s) did not fit on the sheet and were skipped.",
        "لم تتسع {n} قطعة على الصفيحة وتم تخطيها.",
        "{n} Teil(e) passten nicht auf das Blech und wurden übersprungen.",
        "{n} pièce(s) ne tenaient pas sur la tôle et ont été ignorées.",
        "{n} pieza(s) no cupieron en la chapa y se omitieron.",
    ),
    # Nest dialog
    "nest.title": (
        "板材排版",
        "Nest parts on sheet",
        "ترتيب القطع على الصفيحة",
        "Teile auf Blech verschachteln",
        "Imbriquer les pièces sur la tôle",
        "Anidar piezas en la chapa",
    ),
    "nest.sheet_w": (
        "板材宽度",
        "Sheet width",
        "عرض الصفيحة",
        "Blechbreite",
        "Largeur de la tôle",
        "Ancho de chapa",
    ),
    "nest.sheet_h": (
        "板材高度",
        "Sheet height",
        "ارتفاع الصفيحة",
        "Blechhöhe",
        "Hauteur de la tôle",
        "Alto de chapa",
    ),
    "nest.margin": ("边距", "Margin", "الهامش", "Rand", "Marge", "Margen"),
    "nest.gap": (
        "零件间距",
        "Gap between parts",
        "المسافة بين القطع",
        "Abstand zwischen Teilen",
        "Espace entre pièces",
        "Separación entre piezas",
    ),
    "nest.copies": ("份数", "Copies", "النسخ", "Kopien", "Copies", "Copias"),
    "nest.rotate": (
        "允许旋转 90°",
        "Allow 90° rotation",
        "السماح بالتدوير 90°",
        "90°-Drehung erlauben",
        "Autoriser la rotation à 90°",
        "Permitir rotación de 90°",
    ),
    # Preset dialog
    "preset.title": (
        "保存预设",
        "Save preset",
        "حفظ الإعداد المسبق",
        "Voreinstellung speichern",
        "Enregistrer le préréglage",
        "Guardar preajuste",
    ),
    "preset.name": (
        "预设名称：",
        "Preset name:",
        "اسم الإعداد المسبق:",
        "Name der Voreinstellung:",
        "Nom du préréglage :",
        "Nombre del preajuste:",
    ),
    # Simulation issues
    "issue.limits": (
        "超出软限位",
        "exceeds soft limits",
        "يتجاوز الحدود اللينة",
        "überschreitet Soft-Limits",
        "dépasse les limites logicielles",
        "supera los límites suaves",
    ),
    "issue.rapid_material": (
        "材料顶面以下的快速移动会穿过工件",
        "rapid move below material top crosses the workpiece",
        "حركة سريعة أسفل سطح المادة تعبر قطعة العمل",
        "Eilgang unter Materialoberkante kreuzt das Werkstück",
        "déplacement rapide sous le dessus de la matière traverse la pièce",
        "movimiento rápido bajo la superficie del material cruza la pieza",
    ),
    "issue.rapid_z0": (
        "快速 XY 移动位于 Z0 以下",
        "rapid XY move below Z0",
        "حركة سريعة XY أسفل Z0",
        "XY-Eilgang unterhalb Z0",
        "déplacement rapide XY sous Z0",
        "movimiento rápido XY por debajo de Z0",
    ),
    "issue.below_bottom": (
        "切割低于板材底面 (Z < -{depth})",
        "cuts below plate bottom (Z < -{depth})",
        "القطع أسفل قاع الصفيحة (Z < -{depth})",
        "schneidet unterhalb der Blechunterseite (Z < -{depth})",
        "coupe sous le bas de la tôle (Z < -{depth})",
        "corta por debajo de la cara inferior de la chapa (Z < -{depth})",
    ),
    "issue.air": (
        "板材顶面以上（Z >= 0）有 {n} 步切割在空走",
        "{n} cutting move(s) above the plate top (Z >= 0) cut air",
        "{n} حركة قطع فوق سطح الصفيحة (Z >= 0) تقطع الهواء",
        "{n} Schneidbewegung(en) über der Blechoberseite (Z >= 0) schneiden in der Luft",
        "{n} mouvement(s) de coupe au-dessus du dessus de la tôle (Z >= 0) coupent dans le vide",
        "{n} movimiento(s) de corte por encima de la cara superior de la chapa (Z >= 0) cortan al aire",
    ),
    # Parser warnings
    "warn.mcode_ignored": (
        "已忽略 M{code}",
        "M{code} ignored",
        "تم تجاهل M{code}",
        "M{code} ignoriert",
        "M{code} ignoré",
        "M{code} ignorado",
    ),
    "warn.plane": (
        "不支持 G18/G19 平面；按 G17 处理",
        "G18/G19 planes unsupported; treated as G17",
        "المستويان G18/G19 غير مدعومين؛ تمت المعالجة كـ G17",
        "G18/G19-Ebenen nicht unterstützt; als G17 behandelt",
        "Plans G18/G19 non pris en charge ; traités comme G17",
        "Planos G18/G19 no compatibles; tratados como G17",
    ),
    "warn.g93": (
        "不支持 G93 反比时间进给；改用 F 速度",
        "G93 inverse-time feed unsupported; using F rate",
        "تغذية G93 بالزمن العكسي غير مدعومة؛ يتم استخدام سرعة F",
        "G93 zeitumgekehrter Vorschub nicht unterstützt; F-Rate wird verwendet",
        "Avance inversée G93 non prise en charge ; utilisation du débit F",
        "Avance inversa G93 no compatible; se usa la velocidad F",
    ),
    "warn.gcode_ignored": (
        "已忽略 G{code}",
        "G{code} ignored",
        "تم تجاهل G{code}",
        "G{code} ignoriert",
        "G{code} ignoré",
        "G{code} ignorado",
    ),
    "warn.invalid_arc": (
        "无效圆弧；按直线处理",
        "invalid arc; treated as straight line",
        "قوس غير صالح؛ تمت المعالجة كخط مستقيم",
        "ungültiger Bogen; als Gerade behandelt",
        "arc invalide ; traité comme une ligne droite",
        "arco no válido; tratado como línea recta",
    ),
    "warn.no_feed": (
        "从未设置进给速度；假设为 F100",
        "feed rate never set; assuming F100",
        "لم يتم تعيين سرعة التغذية؛ بافتراض F100",
        "Vorschub nie gesetzt; F100 wird angenommen",
        "avance jamais défini ; F100 supposé",
        "velocidad de avance nunca definida; se asume F100",
    ),
    "warn.no_spindle": (
        "主轴启动 (M3) 前开始切割",
        "cutting before spindle start (M3)",
        "القطع قبل تشغيل المغزل (M3)",
        "Schneiden vor Spindelstart (M3)",
        "coupe avant le démarrage de la broche (M3)",
        "corte antes de encender el husillo (M3)",
    ),
}

TRANSLATIONS: dict[str, dict[str, str]] = {
    code: {key: values[index] for key, values in _STRINGS.items()}
    for index, code in enumerate(LANGUAGE_ORDER)
}

_current_language = DEFAULT_LANGUAGE


def get_language() -> str:
    return _current_language


def set_language(code: str) -> str:
    global _current_language
    value = str(code or "")
    _current_language = value if value in LANGUAGES else DEFAULT_LANGUAGE
    return _current_language


def system_language(locale: QLocale | None = None) -> str:
    locales = [locale] if locale is not None else [QLocale(), QLocale.system()]
    for loc in locales:
        for name in loc.uiLanguages():
            code = str(name).replace("_", "-").split("-")[0].lower()
            if code in LANGUAGES:
                return code
    return DEFAULT_LANGUAGE


def is_rtl(language: str | None = None) -> bool:
    return (language or _current_language) in RTL_LANGUAGES


def t(key: str, **kwargs) -> str:
    text = TRANSLATIONS.get(_current_language, {}).get(key)
    if text is None:
        text = TRANSLATIONS[DEFAULT_LANGUAGE].get(key, key)
    if kwargs:
        try:
            return text.format(**kwargs)
        except (KeyError, IndexError, ValueError):
            return text
    return text
