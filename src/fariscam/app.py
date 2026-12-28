from __future__ import annotations

import re
import sys
from bisect import bisect_right
from pathlib import Path

from PySide6.QtCore import QSettings, Qt, QTimer
from PySide6.QtGui import QAction, QActionGroup, QIcon, QKeySequence
from PySide6.QtWidgets import (
    QApplication,
    QButtonGroup,
    QCheckBox,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QDockWidget,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QInputDialog,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMenu,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QScrollArea,
    QSlider,
    QSpinBox,
    QStackedWidget,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QToolBar,
    QToolButton,
    QVBoxLayout,
    QWidget,
)

from . import __version__
from .cam import CamParams, Toolpath, generate_toolpath, to_gcode
from .cam3d import Cutter, StockSim, check_3d, generate_toolpath_3d
from .canvas import Canvas
from .examples import EXAMPLE_IDS, example_id, example_part
from .examples3d import EXAMPLE3D_IDS, example3d_id
from .geometry import ImportReport, Part, demo_part, load_dxf
from .i18n import (
    LANGUAGE_ORDER,
    LANGUAGES,
    get_language,
    is_rtl,
    set_language,
    system_language,
    t,
)
from .machine import ControllerInfo, GrblController, MachineStatus, list_serial_ports
from .nest import NestParams, nest, split_part
from .panel3d import Panel3D
from .post import POSTS, PostOptions, lint_export
from .presets import all_presets, save_custom_presets
from .project import (
    load_project,
    project_cam3d,
    project_fixtures,
    project_model,
    project_params,
    project_post,
    project_workspace,
    push_recent,
    save_project as write_project,
)
from .sim import Fixture, GProgram, Issue, check_process, check_program, parse_gcode
from .solid import write_obj, write_section_dxf, write_stl, write_step_ap214
from .theme import apply_theme
from .tools import DEFAULT_HOLDER, HOLDERS, KINDS, Tool, normalize_holder, normalize_tools, primary_tool, tool_assembly
from .view3d import View3D


def _asset_path(name: str) -> Path:
    candidates: list[Path] = []
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        candidates.append(Path(meipass) / "fariscam" / "assets" / name)
    exe_dir = Path(sys.executable).resolve().parent
    candidates.append(exe_dir.parent / "Resources" / "fariscam" / "assets" / name)
    candidates.append(exe_dir.parent / "Frameworks" / "fariscam" / "assets" / name)
    candidates.append(Path(__file__).resolve().parent / "assets" / name)
    for c in candidates:
        if c.exists():
            return c
    return candidates[-1]


def _fmt_time(t_: float) -> str:
    t_ = max(0.0, t_)
    return f"{int(t_ // 60)}:{int(t_ % 60):02d}"


def _direction(language: str | None) -> Qt.LayoutDirection:
    return Qt.LayoutDirection.RightToLeft if is_rtl(language) else Qt.LayoutDirection.LeftToRight


def _repolish(widget: QWidget) -> None:
    style = widget.style()
    style.unpolish(widget)
    style.polish(widget)
    widget.update()


class NestDialog(QDialog):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle(t("nest.title"))
        form = QFormLayout(self)
        d = NestParams()
        self.sw = QDoubleSpinBox()
        self.sw.setRange(10.0, 3000.0)
        self.sw.setDecimals(1)
        self.sw.setValue(d.sheet_w)
        self.sw.setSuffix(" mm")
        self.sh = QDoubleSpinBox()
        self.sh.setRange(10.0, 3000.0)
        self.sh.setDecimals(1)
        self.sh.setValue(d.sheet_h)
        self.sh.setSuffix(" mm")
        self.margin = QDoubleSpinBox()
        self.margin.setRange(0.0, 100.0)
        self.margin.setDecimals(1)
        self.margin.setValue(d.margin)
        self.margin.setSuffix(" mm")
        self.gap = QDoubleSpinBox()
        self.gap.setRange(0.0, 100.0)
        self.gap.setDecimals(1)
        self.gap.setValue(d.gap)
        self.gap.setSuffix(" mm")
        self.copies = QSpinBox()
        self.copies.setRange(1, 100)
        self.copies.setValue(d.copies)
        self.rotate = QCheckBox(t("nest.rotate"))
        self.rotate.setChecked(d.allow_rotate)
        form.addRow(t("nest.sheet_w"), self.sw)
        form.addRow(t("nest.sheet_h"), self.sh)
        form.addRow(t("nest.margin"), self.margin)
        form.addRow(t("nest.gap"), self.gap)
        form.addRow(t("nest.copies"), self.copies)
        form.addRow("", self.rotate)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.button(QDialogButtonBox.Ok).setText(t("common.ok"))
        btns.button(QDialogButtonBox.Cancel).setText(t("common.cancel"))
        btns.accepted.connect(self.accept)
        btns.rejected.connect(self.reject)
        form.addRow(btns)

    def params(self) -> NestParams:
        return NestParams(
            sheet_w=self.sw.value(),
            sheet_h=self.sh.value(),
            margin=self.margin.value(),
            gap=self.gap.value(),
            copies=self.copies.value(),
            allow_rotate=self.rotate.isChecked(),
        )


class ToolDialog(QDialog):
    def __init__(self, tools: list[Tool], parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle(t("tools.title"))
        self.setMinimumWidth(880)
        v = QVBoxLayout(self)
        hint = QLabel(t("tools.hint"))
        hint.setWordWrap(True)
        hint.setObjectName("hintLabel")
        v.addWidget(hint)
        self.table = QTableWidget(0, 9)
        self.table.setHorizontalHeaderLabels(
            [
                t("tools.col_no"),
                t("tools.col_name"),
                t("tools.col_dia"),
                t("tools.col_flutes"),
                t("tools.col_kind"),
                t("tools.col_stickout"),
                t("tools.col_flute"),
                t("tools.col_shank"),
                t("tools.col_holder"),
            ]
        )
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        for tool in tools:
            self._add_row(tool)
        self.table.resizeColumnsToContents()
        self.table.horizontalHeader().setStretchLastSection(True)
        v.addWidget(self.table)
        row = QHBoxLayout()
        add_btn = QPushButton(t("tools.add"))
        add_btn.clicked.connect(lambda: self._add_row(None))
        rm_btn = QPushButton(t("tools.remove"))
        rm_btn.clicked.connect(self._remove_row)
        row.addWidget(add_btn)
        row.addWidget(rm_btn)
        row.addStretch(1)
        v.addLayout(row)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.button(QDialogButtonBox.Ok).setText(t("common.ok"))
        btns.button(QDialogButtonBox.Cancel).setText(t("common.cancel"))
        btns.accepted.connect(self.accept)
        btns.rejected.connect(self.reject)
        v.addWidget(btns)

    def _next_number(self) -> int:
        used = {self.table.cellWidget(r, 0).value() for r in range(self.table.rowCount())}
        n = 2
        while n in used:
            n += 1
        return n

    def _add_row(self, tool: Tool | None) -> None:
        number = tool.number if tool else self._next_number()
        r = self.table.rowCount()
        self.table.insertRow(r)
        no = QSpinBox()
        no.setRange(2, 99)
        no.setValue(number)
        no.setFixedWidth(64)
        self.table.setCellWidget(r, 0, no)
        name = QLineEdit(tool.name if tool else t("tools.default_name"))
        self.table.setCellWidget(r, 1, name)
        dia = QDoubleSpinBox()
        dia.setDecimals(2)
        dia.setRange(0.1, 50.0)
        dia.setSingleStep(0.5)
        dia.setValue(tool.diameter if tool else 3.0)
        dia.setFixedWidth(90)
        self.table.setCellWidget(r, 2, dia)
        flutes = QSpinBox()
        flutes.setRange(1, 6)
        flutes.setValue(tool.flutes if tool else 2)
        flutes.setFixedWidth(64)
        self.table.setCellWidget(r, 3, flutes)
        kind = QComboBox()
        for k in KINDS:
            kind.addItem(t(f"tools.kind.{k}"), k)
        kind.setCurrentIndex(max(0, kind.findData(tool.kind if tool else "flat")))
        self.table.setCellWidget(r, 4, kind)
        stick = QDoubleSpinBox()
        stick.setDecimals(1)
        stick.setRange(0.0, 150.0)
        stick.setSingleStep(1.0)
        stick.setValue(tool.stickout if tool else 15.0)
        stick.setFixedWidth(78)
        self.table.setCellWidget(r, 5, stick)
        flute = QDoubleSpinBox()
        flute.setDecimals(1)
        flute.setRange(0.0, 100.0)
        flute.setSingleStep(1.0)
        flute.setValue(tool.flute_length if tool else 12.0)
        flute.setFixedWidth(78)
        self.table.setCellWidget(r, 6, flute)
        shank = QDoubleSpinBox()
        shank.setDecimals(2)
        shank.setRange(0.0, 50.0)
        shank.setSingleStep(0.5)
        shank.setValue(tool.shank_diameter if tool else 0.0)
        shank.setFixedWidth(78)
        shank.setToolTip(t("tools.col_shank_tip"))
        self.table.setCellWidget(r, 7, shank)
        holder = QComboBox()
        for hid, h in HOLDERS.items():
            holder.addItem(t(f"tools.holder.{hid}"), hid)
            if h.segments:
                dims = " + ".join(f"⌀{d:g}×{l:g}" for d, l in h.segments)
                holder.setItemData(holder.count() - 1, dims, Qt.ItemDataRole.ToolTipRole)
        holder.setCurrentIndex(max(0, holder.findData(normalize_holder(tool.holder if tool else DEFAULT_HOLDER))))
        self.table.setCellWidget(r, 8, holder)
        self.table.resizeColumnsToContents()
        self.table.horizontalHeader().setStretchLastSection(True)

    def _remove_row(self) -> None:
        r = self.table.currentRow()
        if r >= 0:
            self.table.removeRow(r)

    def tools(self) -> list[Tool]:
        out: list[Tool] = []
        for r in range(self.table.rowCount()):
            name = self.table.cellWidget(r, 1).text().strip() or t("tools.default_name")
            out.append(
                Tool(
                    number=int(self.table.cellWidget(r, 0).value()),
                    name=name,
                    diameter=float(self.table.cellWidget(r, 2).value()),
                    flutes=int(self.table.cellWidget(r, 3).value()),
                    kind=str(self.table.cellWidget(r, 4).currentData() or "flat"),
                    stickout=float(self.table.cellWidget(r, 5).value()),
                    flute_length=float(self.table.cellWidget(r, 6).value()),
                    shank_diameter=float(self.table.cellWidget(r, 7).value()),
                    holder=str(self.table.cellWidget(r, 8).currentData() or DEFAULT_HOLDER),
                )
            )
        return normalize_tools(out)


class FixtureDialog(QDialog):
    def __init__(self, fixtures: list[Fixture], parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle(t("fixtures.title"))
        self.setMinimumWidth(540)
        v = QVBoxLayout(self)
        hint = QLabel(t("fixtures.hint"))
        hint.setWordWrap(True)
        hint.setObjectName("hintLabel")
        v.addWidget(hint)
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(
            ["X0", "Y0", "X1", "Y1", t("fixtures.col_h")]
        )
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        for fx in fixtures:
            self._add_row(fx)
        self.table.resizeColumnsToContents()
        self.table.horizontalHeader().setStretchLastSection(True)
        v.addWidget(self.table)
        row = QHBoxLayout()
        add_btn = QPushButton(t("fixtures.add"))
        add_btn.clicked.connect(lambda: self._add_row(None))
        rm_btn = QPushButton(t("fixtures.remove"))
        rm_btn.clicked.connect(self._remove_row)
        row.addWidget(add_btn)
        row.addWidget(rm_btn)
        row.addStretch(1)
        v.addLayout(row)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.button(QDialogButtonBox.Ok).setText(t("common.ok"))
        btns.button(QDialogButtonBox.Cancel).setText(t("common.cancel"))
        btns.accepted.connect(self.accept)
        btns.rejected.connect(self.reject)
        v.addWidget(btns)

    def _add_row(self, fx: Fixture | None) -> None:
        r = self.table.rowCount()
        self.table.insertRow(r)
        vals = [fx.x0, fx.y0, fx.x1, fx.y1, fx.height] if fx else [0.0, 0.0, 20.0, 20.0, 10.0]
        for c, val in enumerate(vals):
            sb = QDoubleSpinBox()
            sb.setDecimals(1)
            sb.setRange(-2000.0, 2000.0)
            sb.setSingleStep(1.0)
            sb.setValue(val)
            sb.setFixedWidth(92)
            self.table.setCellWidget(r, c, sb)
        self.table.resizeColumnsToContents()
        self.table.horizontalHeader().setStretchLastSection(True)

    def _remove_row(self) -> None:
        r = self.table.currentRow()
        if r >= 0:
            self.table.removeRow(r)

    def fixtures(self) -> list[Fixture]:
        out: list[Fixture] = []
        for r in range(self.table.rowCount()):
            vals = [self.table.cellWidget(r, c).value() for c in range(5)]
            x0, x1 = sorted((vals[0], vals[2]))
            y0, y1 = sorted((vals[1], vals[3]))
            if x1 - x0 <= 1e-6 or y1 - y0 <= 1e-6:
                continue
            out.append(Fixture(x0, y0, x1, y1, vals[4]))
        return out


class ImportDialog(QDialog):
    def __init__(self, report: ImportReport, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle(t("import.title"))
        self.setMinimumWidth(540)
        layout = QVBoxLayout(self)
        code, scale = report.units_code, report.unit_scale
        if code == 4:
            units_text = t("import.units_mm")
        elif code == 0:
            units_text = t("import.units_missing")
        elif code in (1, 2, 5, 6):
            units_text = t("import.units_converted", code=code, scale=f"{scale:g}")
        else:
            units_text = t("import.units_unsupported", code=code)
        units_label = QLabel(units_text)
        units_label.setObjectName("hintLabel")
        layout.addWidget(units_label)

        table = QTableWidget(len(report.layers), 5)
        table.setHorizontalHeaderLabels(
            [
                t("import.col_layer"),
                t("import.col_role"),
                t("import.col_closed"),
                t("import.col_open"),
                t("import.col_fix"),
            ]
        )
        table.verticalHeader().setVisible(False)
        table.setSelectionMode(QTableWidget.SelectionMode.NoSelection)
        table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        for row, info in enumerate(report.layers):
            layer_item = QTableWidgetItem(info.name)
            layer_item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsUserCheckable)
            layer_item.setCheckState(
                Qt.CheckState.Unchecked if info.role == "ignore" else Qt.CheckState.Checked
            )
            table.setItem(row, 0, layer_item)
            table.setItem(row, 1, QTableWidgetItem(t(f"import.role.{info.role}")))
            table.setItem(row, 2, QTableWidgetItem(str(info.closed)))
            table.setItem(row, 3, QTableWidgetItem(str(info.open)))
            table.setItem(row, 4, QTableWidgetItem(str(info.self_intersections)))
        table.resizeColumnsToContents()
        table.horizontalHeader().setStretchLastSection(True)
        table.setMinimumHeight(min(260, 56 + 26 * max(1, len(report.layers))))
        layout.addWidget(table)
        self._table = table

        layout.addWidget(
            QLabel(
                t(
                    "import.summary",
                    blocks=report.blocks_expanded,
                    repaired=report.repaired,
                    closed=report.auto_closed,
                )
            )
        )
        if any(report.ignored.values()):
            ig = report.ignored
            layout.addWidget(
                QLabel(
                    t(
                        "import.ignored",
                        text=ig.get("text", 0),
                        hatch=ig.get("hatch", 0),
                        d3=ig.get("3d", 0),
                        other=ig.get("other", 0),
                    )
                )
            )
        for warning in report.warnings[:3]:
            warn_label = QLabel(warning)
            warn_label.setWordWrap(True)
            layout.addWidget(warn_label)

        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.button(QDialogButtonBox.Ok).setText(t("import.import_btn"))
        btns.button(QDialogButtonBox.Cancel).setText(t("common.cancel"))
        btns.accepted.connect(self.accept)
        btns.rejected.connect(self.reject)
        layout.addWidget(btns)

    def selected_layers(self) -> set[str]:
        names: set[str] = set()
        for row in range(self._table.rowCount()):
            item = self._table.item(row, 0)
            if item is not None and item.checkState() == Qt.CheckState.Checked:
                names.add(item.text())
        return names


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        apply_theme()
        super().__init__()
        self._settings = QSettings("FarisCAM", "FarisCAM")
        icon = _asset_path("icon.png")
        if icon.exists():
            self.setWindowIcon(QIcon(str(icon)))
        self.setWindowTitle("FarisCAM")
        self.resize(1280, 800)
        self.part: Part | None = None
        self.toolpath: Toolpath | None = None
        self.prog: GProgram | None = None
        self._last_issues: list[Issue] | None = None
        self._job_status: tuple[str, dict] = ("machine.no_program", {})
        self._sim_t = 0.0
        self._job_sent = 0
        self._job_total = 0
        self._controller_info = ControllerInfo()
        self.fixtures: list[Fixture] = []
        self.tools: list[Tool] = []
        self._last_export_lint: list[str] = []
        raw_recent = self._settings.value("project/recent", [])
        if isinstance(raw_recent, str):
            self._recent_projects = [raw_recent] if raw_recent else []
        else:
            self._recent_projects = [str(p) for p in (raw_recent or [])]
        self._timer = QTimer(self)
        self._timer.setInterval(33)
        self._timer.timeout.connect(self._on_tick)
        self.controller = GrblController(self)
        self.canvas = Canvas(self)
        self.view3d = View3D(self)
        self.stack = QStackedWidget(self)
        self.stack.addWidget(self.canvas)
        self.stack.addWidget(self.view3d)
        self.setCentralWidget(self.stack)
        self.workspace = "2d"
        self._prog_is3d = False
        self._tp3d = None
        self._cutter3d = None
        self._sim_zmap = None
        self._height3d = 0.0
        self._assembly3d: list = []
        self._stock_sim = None

        self.mode_chip = QLabel("")
        self.mode_chip.setObjectName("modeChip")
        self.coord_label = QLabel("X: —   Y: —")
        self.info_label = QLabel("")
        self.statusBar().addWidget(self.mode_chip)
        self.statusBar().addWidget(self.info_label)
        self.statusBar().addPermanentWidget(self.coord_label)
        self.statusBar().messageChanged.connect(lambda msg: self.info_label.setVisible(not msg))
        self.canvas.cursorMoved.connect(self._on_cursor)

        self._build_actions()
        self._build_toolbar()
        self._build_menus()
        self._build_panel()
        self._build_3d_panel()
        self._build_sim_bar()
        self._build_machine_dock()
        self._wire_controller()
        self.set_part(demo_part())
        self._apply_direction()
        self._retranslate()

    # ------------------------------------------------------------------ i18n

    def _apply_direction(self) -> None:
        app = QApplication.instance()
        direction = _direction(None)
        if app is not None:
            app.setLayoutDirection(direction)
        self.setLayoutDirection(direction)
        self._sync_language_actions()

    def _sync_language_actions(self) -> None:
        current = get_language()
        for code, action in self._lang_actions.items():
            action.setChecked(code == current)

    def change_language(self, code: str) -> None:
        set_language(code)
        self._settings.setValue("ui/language", code)
        self._apply_direction()
        self._retranslate()

    def _retranslate(self) -> None:
        self.act_open.setText(t("toolbar.open"))
        self._sync_demo_action()
        for eid, action in self._example_actions.items():
            action.setText(t(f"example.{eid}"))
        for eid, action in self._example3d_actions.items():
            action.setText(t(f"example3d.{eid}"))
        self.act_fit.setText(t("toolbar.fit"))
        self.act_ws2d.setText(t("menu.workspace2d"))
        self.act_ws3d.setText(t("menu.workspace3d"))
        self.ws_btn_2d.setText(t("workspace.2d").replace("&", "&&"))
        self.ws_btn_3d.setText(t("workspace.3d").replace("&", "&&"))
        self._sync_workspace_chrome()
        self.act_nest.setText(t("toolbar.nest"))
        self.act_export.setText(t("toolbar.export"))
        self.act_simulate.setText(t("toolbar.simulate"))
        self.act_run.setText(t("machine.run"))
        self.act_quit.setText(t("menu.quit"))
        self.act_about.setText(t("menu.about"))
        self.act_open_project.setText(t("menu.open_project"))
        self.act_save_project.setText(t("menu.save_project"))
        self._recent_menu.setTitle(t("menu.recent"))
        self._rebuild_recent_menu()
        self._file_menu.setTitle(t("menu.file"))
        self._view_menu.setTitle(t("menu.view"))
        self._lang_menu.setTitle(t("menu.language"))
        self._help_menu.setTitle(t("menu.help"))

        self._inspector_dock.setWindowTitle(t("inspector.title"))
        self.inspector_tabs.setTabText(0, t("inspector.cam"))
        self.inspector_tabs.setTabText(1, t("inspector.machine"))
        self.inspector_tabs.setTabText(2, t("inspector.3d"))
        self.panel3d.retranslate()
        self._sim_dock.setWindowTitle(t("sim.title"))

        self.save_btn.setText(t("cam.save"))
        self.save_btn.setToolTip(t("cam.save_tip"))
        self.del_preset_btn.setToolTip(t("cam.delete_tip"))
        for key, label in self._spin_labels:
            label.setText(t(key))
        self.entry_label.setText(t("cam.entry"))
        self.entry_combo.setItemText(0, t("cam.entry.ramp"))
        self.entry_combo.setItemText(1, t("cam.entry.plunge"))
        self.material_label.setText(t("cam.material"))
        for idx in range(self.material_combo.count()):
            self.material_combo.setItemText(idx, t(f"material.{self.material_combo.itemData(idx)}"))
        self.holder_label.setText(t("cam.holder"))
        for idx in range(self.holder_combo.count()):
            self.holder_combo.setItemText(idx, t(f"tools.holder.{self.holder_combo.itemData(idx)}"))
        self.layer_hint.setText(t("cam.layer_hint"))
        self.fixtures_btn.setText(t("fixtures.button"))
        for key, label in self.tool_labels:
            label.setText(t(key))
        self.tools_btn.setText(t("tools.button"))
        self._refresh_tool_combos()
        self.post_label.setText(t("post.label"))
        for idx in range(self.post_combo.count()):
            self.post_combo.setItemText(idx, t(f"post.{self.post_combo.itemData(idx)}"))
        self.progno_label.setText(t("post.progno"))
        self.m6_cb.setText(t("post.m6"))
        self._refresh_hints()
        self.show_path_cb.setText(t("cam.show_preview"))
        self.export_btn.setText(t("toolbar.export"))

        self.btn_restart.setToolTip(t("sim.restart"))
        self.btn_play.setToolTip(t("sim.play"))
        self.btn_step.setToolTip(t("sim.step"))
        if self.prog is not None:
            self._apply_sim(self._sim_t)
            if self._last_issues is not None:
                self._show_issues(self._last_issues)
        else:
            self.time_label.setText("0:00 / 0:00")
            self.z_label.setText("Z: —")

        self.refresh_btn.setToolTip(t("machine.refresh_tip"))
        self.connect_btn.setText(
            t("machine.disconnect") if self.controller.is_connected else t("machine.connect")
        )
        for key, label in self._machine_labels:
            label.setText(t(key))
        self._render_machine_info()
        if self.port_combo.count() == 1 and self.port_combo.itemData(0) == "":
            self.port_combo.setItemText(0, t("machine.no_ports"))
        self.run_btn.setText(t("machine.run"))
        self.pause_btn.setText(t("machine.pause"))
        self.resume_btn.setText(t("machine.resume"))
        self.home_btn.setText(t("machine.home"))
        self.zero_xy_btn.setText(t("machine.zero_xy"))
        self.zero_z_btn.setText(t("machine.zero_z"))
        self.unlock_btn.setText(t("machine.unlock"))
        self._render_job_label()
        self._update_status()

    def _render_job_label(self) -> None:
        key, kwargs = self._job_status
        self.job_label.setText(t(key, **kwargs))

    def _set_job_status(self, key: str, **kwargs) -> None:
        self._job_status = (key, kwargs)
        self._render_job_label()

    # --------------------------------------------------------------- building

    def _build_actions(self) -> None:
        self.act_open = QAction(self)
        self.act_open.setShortcut(QKeySequence.Open)
        self.act_open.triggered.connect(self.open_dxf)

        self.act_demo = QAction(self)
        self.act_demo.triggered.connect(self._load_default_example)

        self.act_open_project = QAction(self)
        self.act_open_project.setShortcut("Ctrl+Shift+O")
        self.act_open_project.triggered.connect(self.open_project)

        self.act_save_project = QAction(self)
        self.act_save_project.setShortcut("Ctrl+Shift+S")
        self.act_save_project.triggered.connect(self.save_project)

        self._recent_menu = QMenu(self)
        self._rebuild_recent_menu()

        self._examples_menu = QMenu(self)
        self._example_actions: dict[str, QAction] = {}
        for eid in EXAMPLE_IDS:
            action = QAction(self)
            action.triggered.connect(lambda checked=False, e=eid: self.load_example(e))
            self._example_actions[eid] = action
        self._example3d_actions: dict[str, QAction] = {}
        for eid in EXAMPLE3D_IDS:
            action = QAction(self)
            action.triggered.connect(lambda checked=False, e=eid: self.load_example3d(e))
            self._example3d_actions[eid] = action
        self._rebuild_examples_menu()

        self.act_fit = QAction(self)
        self.act_fit.setShortcut("F")
        self.act_fit.triggered.connect(self.fit_view)

        self._ws_group = QActionGroup(self)
        self._ws_group.setExclusive(True)
        self.act_ws2d = QAction(self)
        self.act_ws2d.setCheckable(True)
        self.act_ws2d.setChecked(True)
        self.act_ws2d.setShortcut("Ctrl+1")
        self.act_ws2d.triggered.connect(lambda: self.switch_workspace("2d"))
        self.act_ws3d = QAction(self)
        self.act_ws3d.setCheckable(True)
        self.act_ws3d.setShortcut("Ctrl+2")
        self.act_ws3d.triggered.connect(lambda: self.switch_workspace("3d"))
        self._ws_group.addAction(self.act_ws2d)
        self._ws_group.addAction(self.act_ws3d)

        self.act_nest = QAction(self)
        self.act_nest.triggered.connect(self._nest)

        self.act_export = QAction(self)
        self.act_export.setShortcut(QKeySequence.Save)
        self.act_export.triggered.connect(self.export_gcode)

        self.act_simulate = QAction(self)
        self.act_simulate.triggered.connect(self._open_gcode)

        self.act_run = QAction(self)
        self.act_run.triggered.connect(self._run_on_machine)

        self.act_quit = QAction(self)
        self.act_quit.setShortcut(QKeySequence.Quit)
        self.act_quit.setMenuRole(QAction.MenuRole.QuitRole)
        self.act_quit.triggered.connect(self.close)

        self.act_about = QAction(self)
        self.act_about.setMenuRole(QAction.MenuRole.AboutRole)
        self.act_about.triggered.connect(self._about)

    def _build_toolbar(self) -> None:
        wsbar = self.addToolBar("Workspace")
        wsbar.setObjectName("workspaceBar")
        wsbar.setMovable(False)
        wsbar.setFloatable(False)
        self.ws_btn_2d = QToolButton(wsbar)
        self.ws_btn_2d.setObjectName("wsTab2d")
        self.ws_btn_3d = QToolButton(wsbar)
        self.ws_btn_3d.setObjectName("wsTab3d")
        self._ws_buttons = QButtonGroup(self)
        self._ws_buttons.setExclusive(True)
        for btn, name in ((self.ws_btn_2d, "2d"), (self.ws_btn_3d, "3d")):
            btn.setCheckable(True)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda checked=False, n=name: self.switch_workspace(n))
            self._ws_buttons.addButton(btn)
            wsbar.addWidget(btn)
        self.addToolBarBreak()

        tb = self.addToolBar("Main 2D")
        tb.setProperty("role", "main")
        tb.setProperty("mode", "2d")
        tb.setMovable(False)
        tb.addAction(self.act_open)
        tb.addWidget(self._demo_button())
        tb.addAction(self.act_fit)
        tb.addSeparator()
        tb.addAction(self.act_nest)
        tb.addSeparator()
        tb.addAction(self.act_export)
        tb.addAction(self.act_simulate)
        self._toolbar = tb
        self._toolbar_2d = tb

        tb3 = self.addToolBar("Main 3D")
        tb3.setProperty("role", "main")
        tb3.setProperty("mode", "3d")
        tb3.setMovable(False)
        tb3.addWidget(self._demo_button())
        tb3.addAction(self.act_fit)
        tb3.addSeparator()
        tb3.addAction(self.act_export)
        tb3.addAction(self.act_simulate)
        self._toolbar_3d = tb3

    def _demo_button(self) -> QToolButton:
        btn = QToolButton()
        btn.setDefaultAction(self.act_demo)
        btn.setMenu(self._examples_menu)
        btn.setPopupMode(QToolButton.ToolButtonPopupMode.MenuButtonPopup)
        return btn

    def _build_menus(self) -> None:
        bar = self.menuBar()
        self._file_menu = bar.addMenu("")
        for action in (self.act_open, self.act_open_project):
            self._file_menu.addAction(action)
        self._file_menu.addMenu(self._recent_menu)
        for action in (
            self.act_save_project,
            self.act_export,
            self.act_simulate,
            self.act_run,
        ):
            self._file_menu.addAction(action)
        self._file_menu.addSeparator()
        self._file_menu.addAction(self.act_quit)

        self._view_menu = bar.addMenu("")
        self._view_menu.addAction(self.act_ws2d)
        self._view_menu.addAction(self.act_ws3d)
        self._view_menu.addSeparator()
        self._view_menu.addAction(self.act_fit)
        self._view_menu.addSeparator()
        self._lang_menu = self._view_menu.addMenu("")
        self._lang_group = QActionGroup(self)
        self._lang_group.setExclusive(True)
        self._lang_actions: dict[str, QAction] = {}
        for code in LANGUAGE_ORDER:
            action = QAction(LANGUAGES[code], self)
            action.setCheckable(True)
            action.setData(code)
            action.triggered.connect(lambda checked=False, c=code: self.change_language(c))
            self._lang_group.addAction(action)
            self._lang_menu.addAction(action)
            self._lang_actions[code] = action

        self._help_menu = bar.addMenu("")
        self._help_menu.addAction(self.act_about)

    def _about(self) -> None:
        QMessageBox.about(self, t("menu.about"), t("about.text", version=__version__))

    def _build_panel(self) -> None:
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(14, 4, 14, 12)
        layout.setSpacing(8)
        preset_row = QHBoxLayout()
        preset_row.setSpacing(6)
        self.preset_combo = QComboBox()
        self.preset_combo.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        self.preset_combo.setMinimumContentsLength(18)
        self.preset_combo.activated.connect(self._apply_preset)
        self.preset_combo.currentIndexChanged.connect(self._sync_preset_buttons)
        self.save_btn = QPushButton()
        self.save_btn.clicked.connect(self._save_preset)
        self.del_preset_btn = QPushButton("✕")
        self.del_preset_btn.setObjectName("iconBtn")
        self.del_preset_btn.setFixedWidth(32)
        self.del_preset_btn.clicked.connect(self._delete_preset)
        preset_row.addWidget(self.preset_combo, 1)
        preset_row.addWidget(self.save_btn)
        preset_row.addWidget(self.del_preset_btn)
        layout.addLayout(preset_row)
        self.cam_hints = QLabel()
        self.cam_hints.setWordWrap(True)
        self.cam_hints.setObjectName("hintLabel")
        self.cam_hints.setVisible(False)
        layout.addWidget(self.cam_hints)
        form = QFormLayout()
        form.setContentsMargins(0, 4, 0, 2)
        form.setHorizontalSpacing(10)
        form.setVerticalSpacing(7)
        self._spins: dict[str, QDoubleSpinBox | QSpinBox] = {}
        self._spin_labels: list[tuple[str, QLabel]] = []
        self.entry_label = QLabel()
        self.entry_combo = QComboBox()
        self.entry_combo.addItem("", "ramp")
        self.entry_combo.addItem("", "plunge")
        self.entry_combo.currentIndexChanged.connect(self._refresh_toolpath)
        form.addRow(self.entry_label, self.entry_combo)
        self.material_label = QLabel()
        self.material_combo = QComboBox()
        for key in ("carbon", "aluminium", "acrylic", "wood", "pcb", "generic"):
            self.material_combo.addItem("", key)
        self.material_combo.currentIndexChanged.connect(self._refresh_toolpath)
        form.addRow(self.material_label, self.material_combo)
        specs = [
            ("tool_diameter", "cam.tool_diameter", 3.0, 0.5, 12.0, 0.5, 2),
            ("flutes", "cam.flutes", 2, 1, 6, 1, 0),
            ("stickout", "cam.stickout", 15.0, 3.0, 100.0, 1.0, 1),
            ("flute_length", "cam.flute_length", 12.0, 1.0, 100.0, 1.0, 1),
            ("shank_diameter", "cam.shank_diameter", 0.0, 0.0, 50.0, 0.5, 2),
            ("cut_depth", "cam.cut_depth", 3.0, 0.5, 50.0, 0.5, 2),
            ("step_down", "cam.step_down", 1.0, 0.1, 20.0, 0.1, 2),
            ("feed_rate", "cam.feed_rate", 800.0, 50.0, 5000.0, 50.0, 0),
            ("plunge_rate", "cam.plunge_rate", 300.0, 20.0, 2000.0, 20.0, 0),
            ("spindle_rpm", "cam.spindle_rpm", 12000, 1000, 30000, 500, 0),
            ("safe_z", "cam.safe_z", 5.0, 1.0, 50.0, 1.0, 1),
            ("tab_count", "cam.tabs", 4, 0, 12, 1, 0),
            ("tab_width", "cam.tab_width", 6.0, 1.0, 30.0, 0.5, 1),
            ("tab_thickness", "cam.tab_thickness", 0.8, 0.0, 5.0, 0.1, 2),
            ("ramp_angle", "cam.ramp_angle", 5.0, 0.5, 45.0, 0.5, 1),
            ("lead_length", "cam.lead_length", 1.0, 0.0, 10.0, 0.5, 1),
            ("arc_tolerance", "cam.arc_tolerance", 0.02, 0.0, 0.2, 0.01, 2),
            ("pocket_depth", "cam.pocket_depth", 2.0, 0.5, 50.0, 0.5, 2),
            ("pocket_stepover_pct", "cam.pocket_stepover", 45, 5, 95, 5, 0),
            ("drill_peck", "cam.drill_peck", 1.0, 0.2, 10.0, 0.2, 1),
        ]
        for key, label_key, val, lo, hi, step, dec in specs:
            if isinstance(val, int):
                sb: QDoubleSpinBox | QSpinBox = QSpinBox()
                sb.setRange(int(lo), int(hi))
                sb.setSingleStep(int(step))
                sb.setValue(val)
            else:
                sb = QDoubleSpinBox()
                sb.setDecimals(dec)
                sb.setRange(lo, hi)
                sb.setSingleStep(step)
                sb.setValue(val)
            sb.setFixedWidth(96)
            sb.valueChanged.connect(self._refresh_toolpath)
            label = QLabel()
            self._spins[key] = sb
            self._spin_labels.append((label_key, label))
            form.addRow(label, sb)
        self.holder_label = QLabel()
        self.holder_combo = QComboBox()
        for hid, holder in HOLDERS.items():
            self.holder_combo.addItem(t(f"tools.holder.{hid}"), hid)
            if holder.segments:
                dims = " + ".join(f"⌀{d:g}×{l:g}" for d, l in holder.segments)
                self.holder_combo.setItemData(self.holder_combo.count() - 1, dims, Qt.ItemDataRole.ToolTipRole)
        self.holder_combo.setCurrentIndex(max(0, self.holder_combo.findData(DEFAULT_HOLDER)))
        self.holder_combo.currentIndexChanged.connect(self._refresh_toolpath)
        form.insertRow(2 + list(self._spins).index("shank_diameter") + 1, self.holder_label, self.holder_combo)
        layout.addLayout(form)
        tools_form = QFormLayout()
        tools_form.setContentsMargins(0, 4, 0, 2)
        tools_form.setHorizontalSpacing(10)
        tools_form.setVerticalSpacing(7)
        self.tool_labels: list[tuple[str, QLabel]] = []
        self.tool_combos: dict[str, QComboBox] = {}
        for role in ("cut", "pocket", "drill"):
            tlabel = QLabel()
            combo = QComboBox()
            combo.currentIndexChanged.connect(self._refresh_toolpath)
            self.tool_labels.append((f"cam.tool_{role}", tlabel))
            self.tool_combos[role] = combo
            tools_form.addRow(tlabel, combo)
        layout.addLayout(tools_form)
        self.tools_btn = QPushButton()
        self.tools_btn.clicked.connect(self.edit_tools)
        layout.addWidget(self.tools_btn)
        self._refresh_tool_combos()
        self.layer_hint = QLabel()
        self.layer_hint.setWordWrap(True)
        self.layer_hint.setObjectName("hintLabel")
        layout.addWidget(self.layer_hint)
        self.fixtures_btn = QPushButton()
        self.fixtures_btn.clicked.connect(self.edit_fixtures)
        layout.addWidget(self.fixtures_btn)
        self._reload_presets()

        self.show_path_cb = QCheckBox()
        self.show_path_cb.setChecked(True)
        self.show_path_cb.toggled.connect(self._refresh_toolpath)
        layout.addWidget(self.show_path_cb)

        post_form = QFormLayout()
        post_form.setContentsMargins(0, 4, 0, 2)
        post_form.setHorizontalSpacing(10)
        post_form.setVerticalSpacing(7)
        self.post_label = QLabel()
        self.post_combo = QComboBox()
        for pname in POSTS:
            self.post_combo.addItem("", pname)
        self.post_combo.currentIndexChanged.connect(self._sync_post_ui)
        post_form.addRow(self.post_label, self.post_combo)
        self.progno_label = QLabel()
        self.progno_spin = QSpinBox()
        self.progno_spin.setRange(1, 9999)
        self.progno_spin.setValue(1000)
        self.progno_spin.setFixedWidth(96)
        post_form.addRow(self.progno_label, self.progno_spin)
        layout.addLayout(post_form)
        self.m6_cb = QCheckBox()
        layout.addWidget(self.m6_cb)
        self._sync_post_ui()

        self.export_btn = QPushButton()
        self.export_btn.setProperty("primary", True)
        self.export_btn.clicked.connect(self.export_gcode)
        layout.addWidget(self.export_btn)
        layout.addStretch(1)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setWidget(panel)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self._cam_panel = scroll

    def _build_3d_panel(self) -> None:
        self.panel3d = Panel3D(self.view3d)
        self.panel3d.modelChanged.connect(self._on_model3d_changed)
        self.panel3d.generateRequested.connect(self.generate_3d)
        self.panel3d.simulateRequested.connect(self.simulate_3d)
        self.panel3d.exportRequested.connect(self._on_export3d_requested)
        self.panel3d.statusMessage.connect(lambda msg: self.statusBar().showMessage(msg, 5000))
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setWidget(self.panel3d)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self._panel3d_scroll = scroll

    def _build_sim_bar(self) -> None:
        bar = QWidget()
        v = QVBoxLayout(bar)
        v.setContentsMargins(14, 8, 14, 8)
        v.setSpacing(6)
        row = QHBoxLayout()
        row.setSpacing(8)
        self.btn_restart = QPushButton("⏮")
        self.btn_play = QPushButton("▶")
        self.btn_step = QPushButton("⏭")
        self.btn_restart.setFixedWidth(36)
        self.btn_play.setFixedWidth(40)
        self.btn_step.setFixedWidth(36)
        self.btn_restart.clicked.connect(self._sim_restart)
        self.btn_play.clicked.connect(self._sim_toggle)
        self.btn_step.clicked.connect(self._sim_step)
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, 0)
        self.slider.valueChanged.connect(self._sim_scrub)
        self.time_label = QLabel("0:00 / 0:00")
        self.z_label = QLabel("Z: —")
        self.speed_combo = QComboBox()
        for label, mult in (("1×", 1), ("5×", 5), ("10×", 10), ("25×", 25), ("100×", 100), ("300×", 300)):
            self.speed_combo.addItem(label, mult)
        self.speed_combo.setCurrentIndex(3)
        row.addWidget(self.btn_restart)
        row.addWidget(self.btn_play)
        row.addWidget(self.btn_step)
        row.addWidget(self.slider, 1)
        row.addWidget(self.time_label)
        row.addWidget(self.z_label)
        row.addWidget(self.speed_combo)
        v.addLayout(row)
        self.issue_label = QLabel("")
        self.issue_label.setObjectName("issueLabel")
        self.issue_label.setWordWrap(True)
        self.issue_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        v.addWidget(self.issue_label)

        dock = QDockWidget("Simulation", self)
        dock.setObjectName("simDock")
        dock.setFeatures(QDockWidget.DockWidgetMovable)
        dock.setWidget(bar)
        self.addDockWidget(Qt.BottomDockWidgetArea, dock)
        self._sim_dock = dock
        self._set_sim_enabled(False)

    def _set_sim_enabled(self, flag: bool) -> None:
        for w in (self.btn_restart, self.btn_play, self.btn_step, self.slider, self.speed_combo):
            w.setEnabled(flag)

    def _open_gcode(self) -> None:
        filename, _ = QFileDialog.getOpenFileName(
            self, t("dialog.simulate"), "", t("filter.gcode")
        )
        if not filename:
            return
        try:
            text = Path(filename).read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            QMessageBox.warning(self, "FarisCAM", t("msg.could_not_read", filename=filename, exc=exc))
            return
        prog = parse_gcode(text, source=filename)
        if not prog.steps:
            QMessageBox.information(self, "FarisCAM", t("msg.no_motion"))
            return
        self._load_program(prog)

    def _load_program(self, prog: GProgram, is3d: bool = False) -> None:
        self._timer.stop()
        self.btn_play.setText("▶")
        target = "3d" if is3d else "2d"
        if self.workspace != target:
            self.switch_workspace(target)
        self.prog = prog
        self._prog_is3d = bool(is3d)
        self._sim_t = 0.0
        self.show_path_cb.blockSignals(True)
        self.show_path_cb.setChecked(False)
        self.show_path_cb.blockSignals(False)
        if is3d:
            self.canvas.set_program(None)
            self.view3d.set_program(prog, self._stock_sim, height=self._height3d, assembly=self._assembly3d)
        else:
            self.view3d.clear_program()
            self.canvas.set_program(prog)
        self.slider.blockSignals(True)
        self.slider.setRange(0, max(1, int(prog.total_time * 1000)))
        self.slider.setValue(0)
        self.slider.blockSignals(False)
        self._set_sim_enabled(True)
        self._apply_sim(0.0)
        issues = self._collect_issues()
        self._show_issues(issues)
        self.statusBar().showMessage(
            t(
                "status.loaded",
                name=Path(prog.source).name,
                moves=len(prog.steps),
                issues=len(issues),
            ),
            5000,
        )

    def _show_issues(self, issues: list[Issue]) -> None:
        if self.prog is None:
            return
        self._last_issues = list(issues)
        if not issues:
            self.issue_label.setText(
                t(
                    "sim.no_issues",
                    moves=len(self.prog.steps),
                    cut=f"{self.prog.cut_length:.0f}",
                    rapid=f"{self.prog.rapid_length:.0f}",
                )
            )
            return
        icons = {"error": "✖", "warning": "⚠", "hint": "ℹ"}
        lines = []
        for i in issues:
            msg = t(i.key, **i.kwargs) if i.key else i.message
            if i.line_no > 0:
                lines.append(t("sim.line", icon=icons[i.severity], line=i.line_no, msg=msg))
            else:
                lines.append(f"{icons[i.severity]} {msg}")
        shown = lines[:4]
        if len(lines) > 4:
            shown.append(t("sim.more", n=len(lines) - 4))
        self.issue_label.setText("\n".join(shown))

    def _clear_program(self) -> None:
        self._timer.stop()
        self.btn_play.setText("▶")
        self.prog = None
        self._prog_is3d = False
        self._stock_sim = None
        self._last_issues = None
        self._sim_t = 0.0
        self.canvas.set_program(None)
        self.view3d.clear_program()
        self._set_sim_enabled(False)
        self.slider.blockSignals(True)
        self.slider.setRange(0, 0)
        self.slider.blockSignals(False)
        self.time_label.setText("0:00 / 0:00")
        self.z_label.setText("Z: —")
        self.issue_label.setText("")

    def _sim_toggle(self) -> None:
        if self.prog is None:
            return
        if self._timer.isActive():
            self._timer.stop()
            self.btn_play.setText("▶")
            return
        if self._sim_t >= self.prog.total_time - 1e-9:
            self._apply_sim(0.0)
        self._timer.start()
        self.btn_play.setText("⏸")

    def _sim_restart(self) -> None:
        if self.prog is None:
            return
        self._timer.stop()
        self.btn_play.setText("▶")
        self._apply_sim(0.0)

    def _sim_step(self) -> None:
        if self.prog is None:
            return
        self._timer.stop()
        self.btn_play.setText("▶")
        idx = bisect_right(self.prog.cumulative, self._sim_t + 1e-9)
        if idx < len(self.prog.cumulative):
            t_ = self.prog.cumulative[idx]
        else:
            t_ = self.prog.total_time
        self._apply_sim(t_)

    def _sim_scrub(self, value: int) -> None:
        if self.prog is None:
            return
        self._apply_sim(value / 1000.0)

    def _on_tick(self) -> None:
        if self.prog is None:
            return
        speed = self.speed_combo.currentData() or 1
        t_ = self._sim_t + self._timer.interval() / 1000.0 * speed
        if t_ >= self.prog.total_time:
            self._apply_sim(self.prog.total_time)
            self._timer.stop()
            self.btn_play.setText("▶")
        else:
            self._apply_sim(t_)

    def _apply_sim(self, t_: float) -> None:
        if self.prog is None:
            return
        self._sim_t = t_
        if self._prog_is3d:
            self.view3d.set_sim_time(t_)
            tool = self.view3d.tool_pos()
            sim = self._stock_sim
            if sim is not None:
                m = sim.metrics()
                self.panel3d.set_cam_info(
                    t(
                        "3d.metrics",
                        time=_fmt_time(sim.total_time),
                        removed=f"{m['removed']:.0f}",
                        residual=f"{m['residual']:.1f}",
                        overcut=f"{m['overcut']:.2f}",
                    )
                )
        else:
            self.canvas.set_sim_time(t_)
            tool = self.canvas.tool_pos()
        self.slider.blockSignals(True)
        self.slider.setValue(int(t_ * 1000))
        self.slider.blockSignals(False)
        self.time_label.setText(f"{_fmt_time(t_)} / {_fmt_time(self.prog.total_time)}")
        self.z_label.setText(f"Z: {tool[2]:.2f}" if tool is not None else "Z: —")

    def _build_machine_dock(self) -> None:
        panel = QWidget()
        v = QVBoxLayout(panel)
        v.setContentsMargins(14, 4, 14, 12)
        v.setSpacing(8)
        row = QHBoxLayout()
        row.setSpacing(6)
        self.port_combo = QComboBox()
        self.port_combo.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        self.port_combo.setMinimumContentsLength(14)
        self._refresh_ports()
        self.refresh_btn = QPushButton("⟳")
        self.refresh_btn.setObjectName("iconBtn")
        self.refresh_btn.setFixedWidth(32)
        self.refresh_btn.clicked.connect(self._refresh_ports)
        row.addWidget(self.port_combo, 1)
        row.addWidget(self.refresh_btn)
        v.addLayout(row)
        row = QHBoxLayout()
        row.setSpacing(6)
        self.baud_combo = QComboBox()
        self.baud_combo.setFixedWidth(100)
        for b in ("115200", "250000", "230400", "57600"):
            self.baud_combo.addItem(b)
        self.connect_btn = QPushButton()
        self.connect_btn.setCheckable(True)
        self.connect_btn.toggled.connect(self._toggle_connect)
        row.addWidget(self.baud_combo)
        row.addWidget(self.connect_btn, 1)
        v.addLayout(row)

        form = QFormLayout()
        form.setContentsMargins(0, 2, 0, 2)
        form.setHorizontalSpacing(10)
        form.setVerticalSpacing(6)
        self.m_state = QLabel("—")
        self.m_pos = QLabel("—")
        self.m_feed = QLabel("—")
        self._machine_labels: list[tuple[str, QLabel]] = []
        for key, widget in (
            ("machine.state", self.m_state),
            ("machine.position", self.m_pos),
            ("machine.feed_s", self.m_feed),
        ):
            label = QLabel()
            self._machine_labels.append((key, label))
            form.addRow(label, widget)
        self.m_info = QLabel("—")
        self.m_info.setWordWrap(True)
        self.m_info.setTextInteractionFlags(Qt.TextSelectableByMouse)
        label = QLabel()
        self._machine_labels.append(("machine.controller", label))
        form.addRow(label, self.m_info)
        v.addLayout(form)

        self.job_bar = QProgressBar()
        self.job_bar.setRange(0, 1000)
        self.job_bar.setValue(0)
        self.job_bar.setTextVisible(False)
        self.job_bar.setFixedHeight(8)
        v.addWidget(self.job_bar)
        self.job_label = QLabel()
        v.addWidget(self.job_label)

        self.run_btn = QPushButton()
        self.run_btn.setProperty("primary", True)
        self.run_btn.clicked.connect(self._run_on_machine)
        v.addWidget(self.run_btn)
        row = QHBoxLayout()
        self.pause_btn = QPushButton()
        self.resume_btn = QPushButton()
        self.pause_btn.clicked.connect(self.controller.feed_hold)
        self.resume_btn.clicked.connect(self.controller.cycle_start)
        row.addWidget(self.pause_btn)
        row.addWidget(self.resume_btn)
        v.addLayout(row)
        row = QHBoxLayout()
        self.home_btn = QPushButton()
        self.zero_xy_btn = QPushButton()
        self.zero_z_btn = QPushButton()
        self.home_btn.clicked.connect(lambda: self.controller.send_command("$H"))
        self.zero_xy_btn.clicked.connect(lambda: self.controller.send_command("G10 L20 P1 X0 Y0"))
        self.zero_z_btn.clicked.connect(lambda: self.controller.send_command("G10 L20 P1 Z0"))
        row.addWidget(self.home_btn)
        row.addWidget(self.zero_xy_btn)
        row.addWidget(self.zero_z_btn)
        v.addLayout(row)
        row = QHBoxLayout()
        self.estop_btn = QPushButton("E-STOP")
        self.estop_btn.setObjectName("estopBtn")
        self.estop_btn.clicked.connect(self._estop)
        self.unlock_btn = QPushButton()
        self.unlock_btn.clicked.connect(lambda: self.controller.send_command("$X"))
        row.addWidget(self.estop_btn)
        row.addWidget(self.unlock_btn)
        v.addLayout(row)
        v.addStretch(1)

        self._machine_panel = panel
        self._idle_buttons = [self.run_btn, self.home_btn, self.zero_xy_btn, self.zero_z_btn, self.unlock_btn]
        self._run_buttons = [self.pause_btn, self.resume_btn, self.estop_btn]
        self._update_machine_ui()
        self._build_inspector_dock()

    def _build_inspector_dock(self) -> None:
        self.inspector_tabs = QTabWidget()
        self.inspector_tabs.setDocumentMode(True)
        self.inspector_tabs.tabBar().setExpanding(False)
        self.inspector_tabs.addTab(self._cam_panel, "")
        self.inspector_tabs.addTab(self._machine_panel, "")
        self.inspector_tabs.addTab(self._panel3d_scroll, "")
        dock = QDockWidget("", self)
        dock.setObjectName("inspectorDock")
        dock.setFeatures(QDockWidget.DockWidgetMovable)
        dock.setWidget(self.inspector_tabs)
        self.addDockWidget(Qt.RightDockWidgetArea, dock)
        self._inspector_dock = dock

    def _wire_controller(self) -> None:
        self.controller.connectedChanged.connect(self._on_connected_changed)
        self.controller.statusChanged.connect(self._on_machine_status)
        self.controller.infoChanged.connect(self._on_controller_info)
        self.controller.progress.connect(self._on_progress)
        self.controller.jobState.connect(self._on_job_state)
        self.controller.logLine.connect(lambda msg: self.statusBar().showMessage(msg, 4000))
        self.controller.errorOccurred.connect(
            lambda msg: self.statusBar().showMessage(f"⚠ {msg}", 8000)
        )

    def _refresh_ports(self) -> None:
        self.port_combo.clear()
        ports = list_serial_ports()
        if ports:
            for p in ports:
                self.port_combo.addItem(p, p)
        else:
            self.port_combo.addItem(t("machine.no_ports"), "")

    def _toggle_connect(self, checked: bool) -> None:
        if checked:
            port = self.port_combo.currentData() or ""
            if not port:
                self.connect_btn.blockSignals(True)
                self.connect_btn.setChecked(False)
                self.connect_btn.blockSignals(False)
                QMessageBox.information(self, "FarisCAM", t("msg.no_port"))
                return
            try:
                self.controller.connect_port(str(port), int(self.baud_combo.currentText()))
            except Exception as exc:
                self.connect_btn.blockSignals(True)
                self.connect_btn.setChecked(False)
                self.connect_btn.blockSignals(False)
                QMessageBox.warning(self, "FarisCAM", t("msg.could_not_open", port=port, exc=exc))
        else:
            self.controller.disconnect()

    def _on_connected_changed(self, connected: bool) -> None:
        self.connect_btn.blockSignals(True)
        self.connect_btn.setChecked(connected)
        self.connect_btn.blockSignals(False)
        self.connect_btn.setText(t("machine.disconnect") if connected else t("machine.connect"))
        self.port_combo.setEnabled(not connected)
        self.baud_combo.setEnabled(not connected)
        if not connected:
            self._on_machine_status(MachineStatus())
            self.job_bar.setValue(0)
            self._set_job_status("machine.no_program")
        self._update_machine_ui()

    def _on_controller_info(self, info: ControllerInfo) -> None:
        self._controller_info = info
        self._render_machine_info()
        if self.prog is not None and self._last_issues is not None:
            self._show_issues(self._collect_issues())

    def _render_machine_info(self) -> None:
        info = self._controller_info
        travel = info.travel()
        if travel is None:
            self.m_info.setText(info.version or "—")
            return
        x, y, z = (f"{v:g}" for v in travel)
        self.m_info.setText(t("machine.info", ver=info.version or "GRBL", x=x, y=y, z=z))

    def _on_machine_status(self, st: MachineStatus) -> None:
        self.m_state.setText(st.state)
        pos = st.pos()
        self.m_pos.setText(
            f"X {pos[0]:.2f}  Y {pos[1]:.2f}  Z {pos[2]:.2f}" if pos is not None else "—"
        )
        self.m_feed.setText(f"F {st.feed:g}  S {st.spindle:g}")

    def _on_progress(self, sent: int, total: int) -> None:
        self._job_sent, self._job_total = sent, total
        self.job_bar.setValue(int(1000 * sent / max(total, 1)))
        self._set_job_status("machine.lines", sent=sent, total=total)

    def _on_job_state(self, state: str) -> None:
        if state == "running":
            self._set_job_status("machine.sending")
        elif state == "done":
            self._set_job_status("machine.done", n=self._job_total)
        elif state == "error":
            self._set_job_status("machine.error")
        elif state == "reset":
            self._set_job_status("machine.stopped", sent=self._job_sent, total=self._job_total)
        self._update_machine_ui()

    def _update_machine_ui(self) -> None:
        connected = self.controller.is_connected
        in_job = self.controller.in_job
        for w in self._run_buttons:
            w.setEnabled(connected)
        for w in self._idle_buttons:
            w.setEnabled(connected and not in_job)

    def _run_on_machine(self) -> None:
        if not self.controller.is_connected:
            return
        filename, _ = QFileDialog.getOpenFileName(
            self, t("dialog.run_machine"), "", t("filter.gcode")
        )
        if not filename:
            return
        try:
            text = Path(filename).read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            QMessageBox.warning(self, "FarisCAM", t("msg.could_not_read", filename=filename, exc=exc))
            return
        if not self.controller.start_job(text.splitlines()):
            QMessageBox.information(self, "FarisCAM", t("msg.could_not_start"))

    def _estop(self) -> None:
        self.controller.soft_reset()
        self.statusBar().showMessage(t("status.soft_reset"), 4000)

    def closeEvent(self, event) -> None:
        self.controller.disconnect()
        super().closeEvent(event)

    def params(self) -> CamParams:
        s = self._spins
        return CamParams(
            tool_diameter=s["tool_diameter"].value(),
            cut_depth=s["cut_depth"].value(),
            step_down=s["step_down"].value(),
            feed_rate=s["feed_rate"].value(),
            plunge_rate=s["plunge_rate"].value(),
            spindle_rpm=int(s["spindle_rpm"].value()),
            safe_z=s["safe_z"].value(),
            tab_count=int(s["tab_count"].value()),
            tab_width=s["tab_width"].value(),
            tab_thickness=s["tab_thickness"].value(),
            entry=self.entry_combo.currentData() or "ramp",
            ramp_angle=s["ramp_angle"].value(),
            lead_length=s["lead_length"].value(),
            pocket_depth=s["pocket_depth"].value(),
            pocket_stepover=s["pocket_stepover_pct"].value() / 100.0,
            drill_peck=s["drill_peck"].value(),
            arc_tolerance=s["arc_tolerance"].value(),
            flutes=int(s["flutes"].value()),
            stickout=s["stickout"].value(),
            flute_length=s["flute_length"].value(),
            shank_diameter=s["shank_diameter"].value(),
            holder=str(self.holder_combo.currentData() or DEFAULT_HOLDER),
            material=self.material_combo.currentData() or "carbon",
            tools=list(self.tools),
            tool_cut=int(self.tool_combos["cut"].currentData() or 0),
            tool_pocket=int(self.tool_combos["pocket"].currentData() or 0),
            tool_drill=int(self.tool_combos["drill"].currentData() or 0),
        )

    def post_options(self) -> PostOptions:
        return PostOptions(
            name=self.post_combo.currentData() or "grbl",
            program_number=int(self.progno_spin.value()),
            use_m6=self.m6_cb.isChecked(),
        )

    def set_post_options(self, opts: PostOptions) -> None:
        self.post_combo.blockSignals(True)
        self.post_combo.setCurrentIndex(max(0, self.post_combo.findData(opts.name)))
        self.post_combo.blockSignals(False)
        self.progno_spin.blockSignals(True)
        self.progno_spin.setValue(int(opts.program_number))
        self.progno_spin.blockSignals(False)
        self.m6_cb.blockSignals(True)
        self.m6_cb.setChecked(bool(opts.use_m6))
        self.m6_cb.blockSignals(False)
        self._sync_post_ui()

    def _sync_post_ui(self, *_args) -> None:
        post = self.post_combo.currentData() or "grbl"
        self.progno_label.setVisible(post == "fanuc")
        self.progno_spin.setVisible(post == "fanuc")
        self.m6_cb.setVisible(post == "grbl")

    def _reload_presets(self, select: str | None = None) -> None:
        builtin, custom = all_presets()
        self._presets: dict[str, CamParams] = {}
        self.preset_combo.blockSignals(True)
        self.preset_combo.clear()
        for name, params in builtin.items():
            self.preset_combo.addItem(name, False)
            self._presets[name] = params
        for name, params in custom.items():
            self.preset_combo.addItem(name, True)
            self._presets[name] = params
        if select and select in self._presets:
            self.preset_combo.setCurrentText(select)
        elif self.preset_combo.currentIndex() < 0 and self._presets:
            self.preset_combo.setCurrentIndex(0)
        self.preset_combo.blockSignals(False)
        self._sync_preset_buttons()

    def _sync_preset_buttons(self, *_args) -> None:
        idx = self.preset_combo.currentIndex()
        data = self.preset_combo.itemData(idx) if idx >= 0 else None
        self.del_preset_btn.setEnabled(bool(data))

    def _set_params_ui(self, params: CamParams) -> None:
        for key, sb in self._spins.items():
            if key == "pocket_stepover_pct":
                val = params.pocket_stepover * 100.0
            else:
                val = getattr(params, key)
            sb.blockSignals(True)
            sb.setValue(val)
            sb.blockSignals(False)
        self.entry_combo.blockSignals(True)
        self.entry_combo.setCurrentIndex(max(0, self.entry_combo.findData(params.entry)))
        self.entry_combo.blockSignals(False)
        self.material_combo.blockSignals(True)
        self.material_combo.setCurrentIndex(max(0, self.material_combo.findData(params.material)))
        self.material_combo.blockSignals(False)
        self.holder_combo.blockSignals(True)
        self.holder_combo.setCurrentIndex(max(0, self.holder_combo.findData(normalize_holder(params.holder))))
        self.holder_combo.blockSignals(False)
        self.tools = list(params.tools)
        self._refresh_tool_combos(
            assign={
                "cut": int(params.tool_cut),
                "pocket": int(params.tool_pocket),
                "drill": int(params.tool_drill),
            }
        )
        self._refresh_toolpath()

    def _apply_preset(self, index: int) -> None:
        params = self._presets.get(self.preset_combo.itemText(index))
        if params is None:
            return
        self._set_params_ui(params)

    def _refresh_tool_combos(self, assign: dict[str, int] | None = None) -> None:
        dia = f"{self._spins['tool_diameter'].value():g}"
        primary_label = t("cam.tool_primary", dia=dia)
        for role, combo in self.tool_combos.items():
            current = combo.currentData() if assign is None else assign.get(role, 0)
            combo.blockSignals(True)
            combo.clear()
            combo.addItem(primary_label, 0)
            for tool in self.tools:
                combo.addItem(f"T{tool.number} {tool.name} ⌀{tool.diameter:g}", int(tool.number))
            idx = combo.findData(int(current or 0))
            combo.setCurrentIndex(idx if idx >= 0 else 0)
            combo.blockSignals(False)

    def edit_tools(self) -> None:
        dlg = ToolDialog(self.tools, self)
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return
        assigned = {role: int(c.currentData() or 0) for role, c in self.tool_combos.items()}
        self.tools = dlg.tools()
        valid = {tool.number for tool in self.tools}
        assigned = {r: (n if (n in valid or n == 0) else 0) for r, n in assigned.items()}
        self._refresh_tool_combos(assign=assigned)
        self._refresh_toolpath()

    def _save_preset(self) -> None:
        name, ok = QInputDialog.getText(self, t("preset.title"), t("preset.name"))
        name = (name or "").strip()
        if not ok or not name:
            return
        builtin, custom = all_presets()
        if name in builtin:
            QMessageBox.information(self, "FarisCAM", t("msg.builtin_name"))
            return
        custom[name] = self.params()
        save_custom_presets(custom)
        self._reload_presets(select=name)

    def _delete_preset(self) -> None:
        idx = self.preset_combo.currentIndex()
        if idx < 0 or not self.preset_combo.itemData(idx):
            return
        name = self.preset_combo.itemText(idx)
        builtin, custom = all_presets()
        if name in custom:
            del custom[name]
            save_custom_presets(custom)
        self._reload_presets()
        if self.preset_combo.currentIndex() >= 0:
            self._apply_preset(self.preset_combo.currentIndex())

    def _nest(self) -> None:
        if self.part is None:
            return
        dlg = NestDialog(self)
        if not dlg.exec():
            return
        params = dlg.params()
        units = split_part(self.part) * params.copies
        res = nest(units, params)
        if not res.placements:
            QMessageBox.information(self, "FarisCAM", t("msg.no_fit"))
            return
        self.set_part(res.part())
        if res.unplaced:
            QMessageBox.information(self, "FarisCAM", t("msg.unplaced", n=res.unplaced))

    def open_dxf(self) -> None:
        filename, _ = QFileDialog.getOpenFileName(
            self, t("dialog.open_dxf"), "", t("filter.dxf")
        )
        if not filename:
            return
        report = ImportReport()
        try:
            load_dxf(filename, layers=set(), report=report)
        except Exception as exc:
            QMessageBox.warning(self, "FarisCAM", t("msg.could_not_load", filename=filename, exc=exc))
            return
        dialog = ImportDialog(report, self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        chosen = dialog.selected_layers()
        if not chosen:
            QMessageBox.information(self, "FarisCAM", t("msg.no_layers"))
            return
        try:
            part = load_dxf(filename, layers=chosen)
        except Exception as exc:
            QMessageBox.warning(self, "FarisCAM", t("msg.could_not_load", filename=filename, exc=exc))
            return
        if not part.loops:
            QMessageBox.information(self, "FarisCAM", t("msg.no_geometry"))
            return
        self.set_part(part)

    def _rebuild_examples_menu(self) -> None:
        self._examples_menu.clear()
        actions = self._example3d_actions if self.workspace == "3d" else self._example_actions
        for action in actions.values():
            self._examples_menu.addAction(action)

    def _sync_demo_action(self) -> None:
        prefix = "toolbar.demo3d" if self.workspace == "3d" else "toolbar.demo"
        self.act_demo.setText(t(prefix))
        self.act_demo.setToolTip(t(prefix + "_tip"))

    def _load_default_example(self) -> None:
        if self.workspace == "3d":
            self.load_example3d(EXAMPLE3D_IDS[0])
        else:
            self.set_part(demo_part())

    def load_example(self, example_id_: str) -> None:
        self.set_part(example_part(example_id_))

    def load_example3d(self, example_id_: str) -> None:
        self.panel3d.load_example(example_id_)
        self.switch_workspace("3d")

    def set_part(self, part: Part) -> None:
        self.switch_workspace("2d")
        self._clear_program()
        if not self.show_path_cb.isChecked():
            self.show_path_cb.blockSignals(True)
            self.show_path_cb.setChecked(True)
            self.show_path_cb.blockSignals(False)
        self.part = part
        self.canvas.set_part(part)
        self.canvas.fit()
        self._refresh_toolpath()

    def _refresh_hints(self) -> None:
        hints = check_process(self.params())
        icons = {"error": "✖", "warning": "⚠", "hint": "ℹ"}
        lines = []
        for i in hints:
            msg = t(i.key, **i.kwargs) if i.key else i.message
            lines.append(f"{icons[i.severity]} {msg}")
        self.cam_hints.setText("\n".join(lines))
        self.cam_hints.setVisible(bool(lines))

    def edit_fixtures(self) -> None:
        dlg = FixtureDialog(self.fixtures, self)
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return
        self.fixtures = dlg.fixtures()
        self._refresh_toolpath()
        if self.prog is not None and self._last_issues is not None:
            self._show_issues(self._collect_issues())

    def _collect_issues(self) -> list[Issue]:
        if self.prog is None:
            return []
        params = self.params()
        travel = self.controller.info.travel()
        if self._prog_is3d:
            if self._sim_zmap is None or self._cutter3d is None:
                return check_process(params)
            issues = check_3d(
                self.prog,
                self._sim_zmap,
                self._cutter3d,
                stock_top=self._height3d,
                fixtures=self.fixtures,
                stickout=params.stickout,
                assembly=tool_assembly(primary_tool(params)),
                travel=travel,
            )
            return issues + check_process(params)
        issues = check_program(
            self.prog,
            self.part,
            params.cut_depth,
            travel=travel,
            fixtures=self.fixtures,
            tool_radius=params.tool_diameter / 2.0,
        )
        return issues + check_process(params)

    def _refresh_toolpath(self, *_args) -> None:
        if self.part is None:
            return
        self._refresh_tool_combos()
        self._refresh_hints()
        if self.show_path_cb.isChecked():
            if self.prog is not None:
                self._clear_program()
            self.toolpath = generate_toolpath(self.part, self.params())
            self.canvas.set_toolpath(self.toolpath.moves)
        else:
            self.toolpath = None
            if self.prog is None:
                self.canvas.set_toolpath(None)
        self._update_status()

    def _source_label(self, source: str) -> str:
        if source.startswith("Demo:"):
            eid = example_id(source)
            return t(f"example.{eid}") if eid else t("source.demo")
        m = re.match(r"^Nested: (\d+) parts? on (.+?) mm · utilization ([\d.]+)%$", source)
        if m:
            return t("source.nested", n=m.group(1), sheet=m.group(2), util=m.group(3))
        return source

    def _update_status(self) -> None:
        if self.workspace == "3d":
            model = self.panel3d.model()
            solid = self.panel3d.solid
            name = model.name if model is not None else ""
            eid = example3d_id(name)
            if eid:
                name = t(f"example3d.{eid}")
            if solid is None:
                self.info_label.setText(name)
                return
            b = solid.zmap.bounds()
            text = t(
                "status.model3d",
                name=name,
                w=f"{b[2] - b[0]:.1f}",
                d=f"{b[3] - b[1]:.1f}",
                h=f"{solid.zmap.height():.2f}",
                vol=f"{solid.volume():.0f}",
            )
            if self._tp3d is not None:
                text += t("status.cut", cut=f"{self._tp3d.cut_length():.0f}")
            self.info_label.setText(text)
            return
        if self.part is None:
            self.info_label.setText("")
            return
        x0, y0, x1, y1 = self.part.bbox()
        c = self.part.counts()
        text = t(
            "status.part",
            source=self._source_label(self.part.source),
            w=f"{x1 - x0:.1f}",
            h=f"{y1 - y0:.1f}",
            outer=c["outer"],
            hole=c["hole"],
            island=c["island"],
            open=c["open"],
        )
        if self.toolpath is not None:
            text += t("status.cut", cut=f"{self.toolpath.cut_length():.0f}")
            if self.toolpath.warnings:
                text += "  ·  ⚠ " + self.toolpath.warnings[0]
        self.info_label.setText(text)

    # ------------------------------------------------------------ 3D workspace

    def switch_workspace(self, name: str) -> None:
        name = "3d" if name == "3d" else "2d"
        changed = name != self.workspace
        self.workspace = name
        self._sync_workspace_chrome()
        self.stack.setCurrentIndex(1 if name == "3d" else 0)
        if changed:
            self.inspector_tabs.setCurrentIndex(2 if name == "3d" else 0)
        if name == "3d":
            if not self.panel3d.model().features:
                self.panel3d.load_demo()
            self.view3d.fit()
        else:
            self.canvas.fit()
        self._rebuild_examples_menu()
        self._sync_demo_action()
        self._update_status()

    def _sync_workspace_chrome(self) -> None:
        is3d = self.workspace == "3d"
        self.act_ws2d.setChecked(not is3d)
        self.act_ws3d.setChecked(is3d)
        self.ws_btn_2d.setChecked(not is3d)
        self.ws_btn_3d.setChecked(is3d)
        self.inspector_tabs.setTabVisible(0, not is3d)
        self.inspector_tabs.setTabVisible(2, is3d)
        self._toolbar_2d.setVisible(not is3d)
        self._toolbar_3d.setVisible(is3d)
        self.mode_chip.setText("●  " + t("workspace.3d" if is3d else "workspace.2d"))
        self.mode_chip.setProperty("mode", "3d" if is3d else "2d")
        _repolish(self.mode_chip)
        self.setWindowTitle("FarisCAM 3D" if is3d else "FarisCAM 2D")

    def fit_view(self) -> None:
        if self.workspace == "3d":
            self.view3d.fit()
        else:
            self.canvas.fit()

    def _on_model3d_changed(self, solid) -> None:
        if self._prog_is3d:
            self._clear_program()
        self._tp3d = None
        self._cutter3d = None
        self._sim_zmap = None
        self._height3d = 0.0
        self.panel3d.set_cam_info("")
        self.view3d.set_toolpath(None)
        self.view3d.set_solid(solid)
        if self.workspace == "3d":
            self._update_status()

    def _toolpath_3d(self):
        solid = self.panel3d.solid
        if solid is None:
            return None
        params = self.params()
        p3 = self.panel3d.cam3d_params()
        cutter = Cutter.from_params(params, p3, diameter=params.tool_diameter)
        h = solid.zmap.height()
        if p3.stock_top and p3.stock_top >= h:
            h = float(p3.stock_top)
        self._height3d = h
        return solid, generate_toolpath_3d(solid.zmap, params, p3, cutter), cutter

    def generate_3d(self) -> bool:
        res = self._toolpath_3d()
        if res is None:
            self.panel3d.set_cam_info(t("3d.err", msg=self.panel3d.error or t("3d.none")))
            return False
        solid, tp, cutter = res
        self._tp3d = tp
        self._cutter3d = cutter
        self._sim_zmap = solid.zmap
        if self._prog_is3d:
            self._clear_program()
        self.view3d.set_toolpath(tp.moves, height=self._height3d)
        info = t("3d.info_moves", moves=len(tp.moves), cut=f"{tp.cut_length():.0f}")
        if tp.warnings:
            info += "\n⚠ " + tp.warnings[0]
        self.panel3d.set_cam_info(info)
        self._update_status()
        return True

    def simulate_3d(self) -> None:
        res = self._toolpath_3d()
        if res is None:
            self.panel3d.set_cam_info(t("3d.err", msg=self.panel3d.error or t("3d.none")))
            return
        solid, tp, cutter = res
        self._tp3d = tp
        self._cutter3d = cutter
        self._sim_zmap = solid.zmap
        self.view3d.set_toolpath(tp.moves, height=self._height3d)
        params = self.params()
        post = self.post_options()
        name = re.sub(r"[^A-Za-z0-9_-]+", "_", self.panel3d.model().name or "model3d").strip("_") or "model3d"
        text = to_gcode(
            tp,
            params,
            title=name + ".nc",
            post=post.name,
            program_number=post.program_number,
            use_m6=post.use_m6,
        )
        prog = parse_gcode(text, source=name + ".nc")
        if not prog.steps:
            self.panel3d.set_cam_info(t("3d.err", msg=t("msg.no_motion")))
            return
        self._stock_sim = StockSim(prog, solid.zmap, cutter, stock_top=self._height3d)
        self._assembly3d = tool_assembly(primary_tool(params))
        self._load_program(prog, is3d=True)

    def _on_export3d_requested(self, kind: str) -> None:
        if kind == "gcode":
            self._export_gcode_3d()
        else:
            self.export_model(kind)

    def export_model(self, kind: str) -> None:
        solid = self.panel3d.solid
        if solid is None or not len(solid.mesh.tris):
            return
        stem = re.sub(r"[^A-Za-z0-9_-]+", "_", self.panel3d.model().name or "model").strip("_") or "model"
        if kind == "section":
            z = self.panel3d.section_z()
            filename, _ = QFileDialog.getSaveFileName(
                self, t("dialog.export_section"), f"{stem}_z{z:g}.dxf", t("filter.dxf")
            )
            if not filename:
                return
            try:
                n = write_section_dxf(solid.zmap, z, filename)
            except Exception as exc:
                QMessageBox.warning(self, "FarisCAM", t("msg.could_not_save", filename=filename, exc=exc))
                return
            self.statusBar().showMessage(t("status.section_saved", filename=Path(filename).name, n=n), 5000)
            return
        writers = {
            "stl": ("dialog.export_stl", "filter.stl", ".stl", lambda m, p: write_stl(m, p)),
            "step": (
                "dialog.export_step",
                "filter.step",
                ".step",
                lambda m, p: write_step_ap214(m, p, stem.upper()),
            ),
            "obj": ("dialog.export_obj", "filter.obj", ".obj", lambda m, p: write_obj(m, p)),
        }
        spec = writers.get(kind)
        if spec is None:
            return
        title_key, filter_key, ext, writer = spec
        filename, _ = QFileDialog.getSaveFileName(self, t(title_key), stem + ext, t(filter_key))
        if not filename:
            return
        try:
            writer(solid.mesh, filename)
        except Exception as exc:
            QMessageBox.warning(self, "FarisCAM", t("msg.could_not_save", filename=filename, exc=exc))
            return
        self.statusBar().showMessage(t("status.saved", filename=filename), 5000)

    def _export_gcode_3d(self) -> None:
        res = self._toolpath_3d()
        if res is None:
            self.panel3d.set_cam_info(t("3d.err", msg=self.panel3d.error or t("3d.none")))
            return
        solid, tp, cutter = res
        self._tp3d = tp
        self._cutter3d = cutter
        self._sim_zmap = solid.zmap
        self.view3d.set_toolpath(tp.moves, height=self._height3d)
        params = self.params()
        stem = re.sub(r"[^A-Za-z0-9_-]+", "_", self.panel3d.model().name or "model3d").strip("_") or "model3d"
        filename, _ = QFileDialog.getSaveFileName(
            self, t("dialog.export_gcode"), stem + ".nc", t("filter.gcode_save")
        )
        if not filename:
            return
        post = self.post_options()
        text = to_gcode(
            tp,
            params,
            title=Path(filename).name,
            post=post.name,
            program_number=post.program_number,
            use_m6=post.use_m6,
        )
        try:
            Path(filename).write_text(text, encoding="utf-8")
        except OSError as exc:
            QMessageBox.warning(self, "FarisCAM", t("msg.could_not_save", filename=filename, exc=exc))
            return
        problems = lint_export(text, post.name)
        self._last_export_lint = problems
        if problems:
            self.statusBar().showMessage(
                t("status.export_lint", filename=Path(filename).name, n=len(problems), first=problems[0]),
                8000,
            )
        else:
            self.statusBar().showMessage(t("status.saved", filename=filename), 5000)

    def export_gcode(self) -> None:
        if self.workspace == "3d":
            self._export_gcode_3d()
            return
        if self.part is None:
            return
        params = self.params()
        tp = generate_toolpath(self.part, params)
        self.toolpath = tp
        stem = Path(self.part.source).stem
        if not self.part.source.lower().endswith(".dxf"):
            eid = example_id(self.part.source)
            stem = "nested" if self.part.source.startswith("Nested") else (eid or "demo_plate")
        stem = re.sub(r"[^A-Za-z0-9_-]+", "_", stem).strip("_") or "part"
        filename, _ = QFileDialog.getSaveFileName(
            self, t("dialog.export_gcode"), stem + ".nc", t("filter.gcode_save")
        )
        if not filename:
            return
        post = self.post_options()
        text = to_gcode(
            tp,
            params,
            title=Path(filename).name,
            post=post.name,
            program_number=post.program_number,
            use_m6=post.use_m6,
        )
        Path(filename).write_text(text, encoding="utf-8")
        problems = lint_export(text, post.name)
        self._last_export_lint = problems
        if problems:
            self.statusBar().showMessage(
                t(
                    "status.export_lint",
                    filename=Path(filename).name,
                    n=len(problems),
                    first=problems[0],
                ),
                8000,
            )
        else:
            self.statusBar().showMessage(t("status.saved", filename=filename), 5000)

    # --------------------------------------------------------------- project

    def _rebuild_recent_menu(self) -> None:
        self._recent_menu.clear()
        if not self._recent_projects:
            act = self._recent_menu.addAction(t("menu.recent_empty"))
            act.setEnabled(False)
            return
        for path in self._recent_projects:
            act = self._recent_menu.addAction(Path(path).name)
            act.setToolTip(path)
            act.triggered.connect(lambda checked=False, p=path: self.open_project_path(p))

    def _remember_recent(self, filename: str) -> None:
        self._recent_projects = push_recent(self._recent_projects, filename)
        self._settings.setValue("project/recent", self._recent_projects)
        self._rebuild_recent_menu()

    def save_project(self) -> None:
        if self.workspace == "3d":
            model = self.panel3d.model()
            stem = re.sub(r"[^A-Za-z0-9_-]+", "_", model.name or "model").strip("_") or "model"
            source = f"Model:{model.name}"
        else:
            if self.part is None:
                return
            if self.part.source.lower().endswith(".dxf"):
                stem = Path(self.part.source).stem
            else:
                stem = example_id(self.part.source) or "project"
            stem = re.sub(r"[^A-Za-z0-9_-]+", "_", stem).strip("_") or "project"
            source = self.part.source
        filename, _ = QFileDialog.getSaveFileName(
            self, t("dialog.save_project"), stem + ".fariscam", t("filter.project")
        )
        if not filename:
            return
        if not filename.lower().endswith(".fariscam"):
            filename += ".fariscam"
        model3d = self.panel3d.model()
        try:
            write_project(
                filename,
                source,
                self.params(),
                self.fixtures,
                self.post_options(),
                model=model3d if model3d.features else None,
                cam3d=self.panel3d.cam3d_params(),
                workspace=self.workspace,
            )
        except OSError as exc:
            QMessageBox.warning(self, "FarisCAM", t("msg.could_not_save", filename=filename, exc=exc))
            return
        self._remember_recent(filename)
        self.statusBar().showMessage(t("status.project_saved", filename=filename), 5000)

    def open_project(self) -> None:
        filename, _ = QFileDialog.getOpenFileName(
            self, t("dialog.open_project"), "", t("filter.project")
        )
        if filename:
            self.open_project_path(filename)

    def open_project_path(self, filename: str) -> None:
        try:
            data = load_project(filename)
        except Exception as exc:
            QMessageBox.warning(self, "FarisCAM", t("msg.bad_project", exc=exc))
            return
        src = data.get("source") if isinstance(data.get("source"), dict) else {}
        kind = src.get("kind")
        if kind == "model3d" or project_workspace(data) == "3d":
            model = project_model(data)
            if model is None:
                QMessageBox.warning(self, "FarisCAM", t("msg.bad_project", exc="3D model missing"))
                return
            self.fixtures = project_fixtures(data)
            self.set_post_options(project_post(data))
            self._set_params_ui(project_params(data))
            self.panel3d.set_model(model, reset_history=True)
            self.panel3d.set_cam3d(project_cam3d(data))
            self.switch_workspace("3d")
            if project_workspace(data) == "2d":
                self.switch_workspace("2d")
            self._remember_recent(filename)
            self.statusBar().showMessage(t("status.project_opened", filename=filename), 5000)
            return
        if kind == "example" and src.get("id") in EXAMPLE_IDS:
            part = example_part(str(src["id"]))
        elif kind == "dxf":
            path = str(src.get("path", ""))
            if not path or not Path(path).exists():
                QMessageBox.warning(self, "FarisCAM", t("msg.missing_source", path=path))
                return
            try:
                part = load_dxf(path)
            except Exception as exc:
                QMessageBox.warning(self, "FarisCAM", t("msg.could_not_load", filename=path, exc=exc))
                return
        else:
            part = demo_part()
        self.fixtures = project_fixtures(data)
        self.set_post_options(project_post(data))
        self._set_params_ui(project_params(data))
        self.set_part(part)
        model3d = project_model(data)
        if model3d is not None:
            self.panel3d.set_model(model3d, reset_history=True)
            self.panel3d.set_cam3d(project_cam3d(data))
        self._remember_recent(filename)
        self.statusBar().showMessage(t("status.project_opened", filename=filename), 5000)

    def _on_cursor(self, x, y) -> None:
        if x is None:
            self.coord_label.setText("X: —   Y: —")
        else:
            self.coord_label.setText(f"X: {x:.2f}   Y: {y:.2f} mm")


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("FarisCAM")
    app.setOrganizationName("FarisCAM")
    apply_theme(app)
    icon = _asset_path("icon.png")
    if icon.exists():
        app.setWindowIcon(QIcon(str(icon)))
    settings = QSettings("FarisCAM", "FarisCAM")
    saved = settings.value("ui/language", "")
    set_language(str(saved) if saved in LANGUAGES else system_language())
    win = MainWindow()
    win.show()
    return app.exec()
