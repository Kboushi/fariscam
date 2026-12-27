"""3D workspace inspector: model features, export, view and 3D CAM controls."""

from __future__ import annotations

import copy
from pathlib import Path

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMenu,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from .cam3d import MODES3D, TOOL_KINDS3D, Cam3DParams
from .examples3d import EXAMPLE3D_IDS, example3d_model
from .i18n import t
from .solid import (
    Feature,
    Model3D,
    ModelHistory,
    Sketch,
    read_mesh,
    revolve_profile,
)

_OPS = ("extrude", "pocket", "intersect", "revolve", "chamfer", "fillet", "shell", "pattern")
_SHAPES = ("rect", "circle", "slot", "polygon")
_PROFILES = ("dome", "cone", "cylinder", "taper")
_DISPLAYS = ("faces", "edges", "translucent")

# rows of the add-feature form that each operation shows
_OP_ROWS = {
    "extrude": ("shape", "a", "b", "x", "y", "z0", "height"),
    "pocket": ("shape", "a", "b", "x", "y", "depth", "through"),
    "intersect": ("shape", "a", "b", "x", "y"),
    "revolve": ("profile", "a", "x", "y", "z0", "height"),
    "chamfer": ("size",),
    "fillet": ("size",),
    "shell": ("thickness",),
    "pattern": ("count", "dx", "dy", "circular", "x", "y"),
}


def _dspin(value: float, lo: float, hi: float, step: float, dec: int) -> QDoubleSpinBox:
    sb = QDoubleSpinBox()
    sb.setDecimals(dec)
    sb.setRange(lo, hi)
    sb.setSingleStep(step)
    sb.setValue(value)
    sb.setFixedWidth(96)
    return sb


class Panel3D(QWidget):
    modelChanged = Signal(object)
    generateRequested = Signal()
    simulateRequested = Signal()
    exportRequested = Signal(str)
    statusMessage = Signal(str)

    def __init__(self, view, parent=None) -> None:
        super().__init__(parent)
        self.view = view
        self.history: ModelHistory | None = None
        self.solid = None
        self.error = ""
        self._updating = False
        self._rows: dict[str, tuple[QLabel, QWidget]] = {}
        self._labels: list[tuple[str, QLabel]] = []
        self._tips: list[tuple[QWidget, str]] = []
        self._sections: list[tuple[str, QLabel]] = []
        self._last_measure = ""
        self._build()
        self.view.measureChanged.connect(self._on_measure)
        self.set_model(Model3D("model"), reset_history=True)

    # ------------------------------------------------------------------ build

    def _section(self, layout: QVBoxLayout, key: str) -> None:
        lbl = QLabel()
        lbl.setObjectName("sectionLabel")
        self._sections.append((key, lbl))
        layout.addWidget(lbl)

    def _label(self, text_key: str) -> QLabel:
        lbl = QLabel()
        self._labels.append((text_key, lbl))
        return lbl

    def _tip(self, widget: QWidget, key: str) -> None:
        self._tips.append((widget, key))

    def _add_row(self, form: QFormLayout, key: str, text_key: str, widget: QWidget) -> None:
        # check boxes carry their own caption, so the row label stays empty for them
        lbl = QLabel() if isinstance(widget, QCheckBox) else self._label(text_key)
        lbl.setBuddy(widget)
        form.addRow(lbl, widget)
        self._rows[key] = (lbl, widget)

    def _build(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 4, 14, 12)
        layout.setSpacing(8)

        # ---- model --------------------------------------------------------
        self._section(layout, "3d.model")
        self.feat_list = QListWidget()
        self.feat_list.setMinimumHeight(104)
        self.feat_list.setMaximumHeight(168)
        self.feat_list.itemChanged.connect(self._on_item_changed)
        self.feat_list.currentRowChanged.connect(lambda _r: self._sync_buttons())
        layout.addWidget(self.feat_list)
        row = QHBoxLayout()
        row.setSpacing(4)
        self.btn_up = QPushButton("↑")
        self.btn_down = QPushButton("↓")
        self.btn_del = QPushButton("✕")
        self.btn_undo = QPushButton("↶")
        self.btn_redo = QPushButton("↷")
        for btn, key, slot in (
            (self.btn_up, "3d.move_up", self._move_up),
            (self.btn_down, "3d.move_down", self._move_down),
            (self.btn_del, "3d.delete", self._delete_feature),
            (self.btn_undo, "3d.undo", self.undo),
            (self.btn_redo, "3d.redo", self.redo),
        ):
            btn.setFixedWidth(34)
            btn.clicked.connect(slot)
            row.addWidget(btn)
            self._tip(btn, key)
        layout.addLayout(row)

        self.hint_label = QLabel()
        self.hint_label.setWordWrap(True)
        self.hint_label.setObjectName("hintLabel")
        layout.addWidget(self.hint_label)

        row = QHBoxLayout()
        row.setSpacing(6)
        self.btn_demo = QPushButton()
        self._demo_menu = QMenu(self)
        self._demo_actions: dict[str, QAction] = {}
        for eid in EXAMPLE3D_IDS:
            act = QAction(self)
            act.triggered.connect(lambda checked=False, e=eid: self.load_example(e))
            self._demo_menu.addAction(act)
            self._demo_actions[eid] = act
        self.btn_demo.setMenu(self._demo_menu)
        self._tip(self.btn_demo, "3d.demo_tip")
        self.btn_import = QPushButton()
        self.btn_import.clicked.connect(self.import_mesh)
        row.addWidget(self.btn_demo, 1)
        row.addWidget(self.btn_import, 1)
        layout.addLayout(row)

        self.info_label = QLabel()
        self.info_label.setWordWrap(True)
        self.info_label.setObjectName("hintLabel")
        layout.addWidget(self.info_label)

        # ---- add feature --------------------------------------------------
        self._section(layout, "3d.add_feature")
        form = QFormLayout()
        form.setContentsMargins(0, 4, 0, 2)
        form.setHorizontalSpacing(10)
        form.setVerticalSpacing(7)
        self._form = form

        self.op_combo = QComboBox()
        for op in _OPS:
            self.op_combo.addItem("", op)
        self.op_combo.currentIndexChanged.connect(self._sync_op_rows)
        self._add_row(form, "op", "3d.op", self.op_combo)

        self.shape_combo = QComboBox()
        for shape in _SHAPES:
            self.shape_combo.addItem("", shape)
        self._add_row(form, "shape", "3d.shape", self.shape_combo)

        self.profile_combo = QComboBox()
        for prof in _PROFILES:
            self.profile_combo.addItem("", prof)
        self._add_row(form, "profile", "3d.profile", self.profile_combo)

        self.sp_a = _dspin(20.0, 0.1, 500.0, 1.0, 2)
        self.sp_b = _dspin(10.0, 0.1, 500.0, 1.0, 2)
        self.sp_x = _dspin(0.0, -1000.0, 1000.0, 1.0, 2)
        self.sp_y = _dspin(0.0, -1000.0, 1000.0, 1.0, 2)
        self.sp_z0 = _dspin(0.0, -200.0, 500.0, 0.5, 2)
        self.sp_height = _dspin(6.0, 0.1, 500.0, 0.5, 2)
        self.sp_depth = _dspin(2.0, 0.1, 500.0, 0.5, 2)
        self.sp_size = _dspin(1.0, 0.05, 50.0, 0.25, 2)
        self.sp_thick = _dspin(1.5, 0.1, 50.0, 0.25, 2)
        self.sp_count = QSpinBox()
        self.sp_count.setRange(2, 60)
        self.sp_count.setValue(3)
        self.sp_count.setFixedWidth(96)
        self.sp_dx = _dspin(10.0, -500.0, 500.0, 1.0, 2)
        self.sp_dy = _dspin(0.0, -500.0, 500.0, 1.0, 2)
        self.chk_through = QCheckBox()
        self.chk_circular = QCheckBox()
        self._add_row(form, "a", "3d.a", self.sp_a)
        self._add_row(form, "b", "3d.b", self.sp_b)
        self._add_row(form, "x", "3d.x", self.sp_x)
        self._add_row(form, "y", "3d.y", self.sp_y)
        self._add_row(form, "z0", "3d.z0", self.sp_z0)
        self._add_row(form, "height", "3d.height", self.sp_height)
        self._add_row(form, "depth", "3d.depth", self.sp_depth)
        self._add_row(form, "through", "3d.through", self.chk_through)
        self._add_row(form, "size", "3d.size", self.sp_size)
        self._add_row(form, "thickness", "3d.thickness", self.sp_thick)
        self._add_row(form, "count", "3d.count", self.sp_count)
        self._add_row(form, "dx", "3d.dx", self.sp_dx)
        self._add_row(form, "dy", "3d.dy", self.sp_dy)
        self._add_row(form, "circular", "3d.circular", self.chk_circular)
        layout.addLayout(form)
        self.btn_add = QPushButton()
        self.btn_add.clicked.connect(self._add_feature)
        layout.addWidget(self.btn_add)

        # ---- export -------------------------------------------------------
        self._section(layout, "3d.export")
        row = QHBoxLayout()
        row.setSpacing(4)
        for kind, text in (("stl", "STL"), ("step", "STEP"), ("obj", "OBJ")):
            btn = QPushButton(text)
            btn.clicked.connect(lambda _c=False, k=kind: self.exportRequested.emit(k))
            row.addWidget(btn)
        layout.addLayout(row)
        self.btn_section = QPushButton()
        self.btn_section.clicked.connect(lambda: self.exportRequested.emit("section"))
        layout.addWidget(self.btn_section)

        # ---- view ---------------------------------------------------------
        self._section(layout, "3d.view")
        vform = QFormLayout()
        vform.setContentsMargins(0, 4, 0, 2)
        vform.setHorizontalSpacing(10)
        vform.setVerticalSpacing(7)
        self.display_combo = QComboBox()
        for mode in _DISPLAYS:
            self.display_combo.addItem("", mode)
        self.display_combo.currentIndexChanged.connect(self._on_display)
        vform.addRow(self._label("3d.display"), self.display_combo)
        sec_row = QHBoxLayout()
        sec_row.setSpacing(6)
        self.chk_section = QCheckBox()
        self.chk_section.toggled.connect(self._on_section)
        self.sec_z = _dspin(2.0, -200.0, 1000.0, 0.5, 2)
        self.sec_z.setEnabled(False)
        self.sec_z.valueChanged.connect(self._on_section_value)
        self._tip(self.sec_z, "3d.section_z")
        sec_row.addWidget(self.chk_section, 1)
        sec_row.addWidget(self.sec_z)
        vform.addRow(sec_row)
        self.chk_measure = QCheckBox()
        self.chk_measure.toggled.connect(self._on_measure_toggled)
        vform.addRow(self.chk_measure)
        layout.addLayout(vform)
        self.measure_label = QLabel()
        self.measure_label.setWordWrap(True)
        self.measure_label.setObjectName("hintLabel")
        layout.addWidget(self.measure_label)
        self.btn_fit = QPushButton()
        self.btn_fit.clicked.connect(self.view.fit)
        layout.addWidget(self.btn_fit)
        self.view_hint = QLabel()
        self.view_hint.setWordWrap(True)
        self.view_hint.setObjectName("hintLabel")
        layout.addWidget(self.view_hint)

        # ---- 3D CAM -------------------------------------------------------
        self._section(layout, "3d.cam")
        cform = QFormLayout()
        cform.setContentsMargins(0, 4, 0, 2)
        cform.setHorizontalSpacing(10)
        cform.setVerticalSpacing(7)
        self.mode_combo = QComboBox()
        for mode in MODES3D:
            self.mode_combo.addItem("", mode)
        self.mode_combo.setCurrentIndex(MODES3D.index("finish_parallel"))
        cform.addRow(self._label("3d.mode"), self.mode_combo)
        self.cutter_combo = QComboBox()
        for kind in TOOL_KINDS3D:
            self.cutter_combo.addItem("", kind)
        cform.addRow(self._label("3d.cutter"), self.cutter_combo)
        self.sp_corner = _dspin(0.5, 0.0, 50.0, 0.25, 2)
        self.sp_zstep = _dspin(1.0, 0.1, 100.0, 0.25, 2)
        self.sp_stepover = _dspin(0.0, 0.0, 100.0, 0.25, 2)
        self.sp_scallop = _dspin(0.05, 0.005, 5.0, 0.01, 3)
        self.sp_allow = _dspin(0.2, 0.0, 20.0, 0.1, 2)
        self.sp_pathstep = _dspin(0.5, 0.1, 20.0, 0.1, 2)
        self.dir_combo = QComboBox()
        for d in ("x", "y"):
            self.dir_combo.addItem("", d)
        cform.addRow(self._label("3d.direction"), self.dir_combo)
        self.sp_stocktop = _dspin(0.0, 0.0, 1000.0, 0.5, 2)
        cform.addRow(self._label("3d.corner_r"), self.sp_corner)
        cform.addRow(self._label("3d.z_step"), self.sp_zstep)
        cform.addRow(self._label("3d.stepover"), self.sp_stepover)
        cform.addRow(self._label("3d.scallop"), self.sp_scallop)
        cform.addRow(self._label("3d.allowance"), self.sp_allow)
        cform.addRow(self._label("3d.path_step"), self.sp_pathstep)
        cform.addRow(self._label("3d.stock_top"), self.sp_stocktop)
        layout.addLayout(cform)
        self.btn_gen = QPushButton()
        self.btn_gen.setProperty("primary", True)
        self.btn_gen.clicked.connect(self.generateRequested.emit)
        layout.addWidget(self.btn_gen)
        row = QHBoxLayout()
        row.setSpacing(6)
        self.btn_sim = QPushButton()
        self.btn_sim.clicked.connect(self.simulateRequested.emit)
        self.btn_gexp = QPushButton()
        self.btn_gexp.clicked.connect(lambda: self.exportRequested.emit("gcode"))
        row.addWidget(self.btn_sim, 1)
        row.addWidget(self.btn_gexp, 1)
        layout.addLayout(row)
        self.cam_info = QLabel()
        self.cam_info.setWordWrap(True)
        self.cam_info.setObjectName("hintLabel")
        layout.addWidget(self.cam_info)
        layout.addStretch(1)

        self._sync_op_rows()
        self.retranslate()

    # ------------------------------------------------------------------ i18n

    def retranslate(self) -> None:
        for key, lbl in self._sections:
            lbl.setText(t(key))
        for key, lbl in self._labels:
            lbl.setText(t(key))
        for widget, key in self._tips:
            widget.setToolTip(t(key))
        for combo, prefix in (
            (self.op_combo, "3d.op."),
            (self.shape_combo, "3d.shape."),
            (self.profile_combo, "3d.profile."),
            (self.display_combo, "3d.display."),
            (self.mode_combo, "3d.mode."),
            (self.cutter_combo, "3d.cutter."),
            (self.dir_combo, "3d.dir."),
        ):
            for i in range(combo.count()):
                combo.setItemText(i, t(prefix + str(combo.itemData(i))))
        self.chk_through.setText(t("3d.through"))
        self.chk_circular.setText(t("3d.circular"))
        self.chk_section.setText(t("3d.section"))
        self.chk_measure.setText(t("3d.measure"))
        self.btn_demo.setText(t("3d.demo"))
        for eid, act in self._demo_actions.items():
            act.setText(t(f"example3d.{eid}"))
        self.btn_import.setText(t("3d.import_mesh"))
        self.btn_add.setText(t("3d.add"))
        self.btn_section.setText(t("3d.export_section"))
        self.btn_fit.setText(t("3d.fit"))
        self.btn_gen.setText(t("3d.generate"))
        self.btn_sim.setText(t("3d.simulate"))
        self.btn_gexp.setText(t("toolbar.export"))
        self.view_hint.setText(t("3d.view_hint"))
        self._refresh_info()
        self._refresh_feature_list()
        self._on_measure(self._last_measure)

    # ------------------------------------------------------------------ model

    def model(self) -> Model3D:
        return self.history.current

    def set_model(self, model: Model3D | None, reset_history: bool = False) -> None:
        model = model if model is not None else Model3D("model")
        if self.history is None or reset_history:
            self.history = ModelHistory(model)
            self.chk_section.setChecked(False)
            self.chk_measure.setChecked(False)
            self.feat_list.setCurrentRow(-1)
        else:
            self.history.commit(model)
        self._reevaluate()

    def _commit(self, model: Model3D) -> None:
        self.history.commit(model)
        self._reevaluate()

    def undo(self) -> None:
        if self.history is not None and self.history.can_undo():
            self.history.undo()
            self._reevaluate()

    def redo(self) -> None:
        if self.history is not None and self.history.can_redo():
            self.history.redo()
            self._reevaluate()

    def _reevaluate(self) -> None:
        model = self.history.current
        self.error = ""
        solid = None
        if model.features:
            try:
                solid = model.evaluate()
            except Exception as exc:  # surface kernel errors in the panel instead of crashing
                self.error = str(exc) or exc.__class__.__name__
            else:
                if not len(solid.mesh.tris):
                    solid = None
        self.solid = solid
        self._sync_section_range()
        self._refresh_feature_list()
        self._refresh_info()
        self._sync_buttons()
        self.modelChanged.emit(solid)
        if self.chk_section.isChecked():
            self.view.set_section(float(self.sec_z.value()))

    def _sync_section_range(self) -> None:
        if self.solid is not None:
            lo, hi = self.solid.zmap.zmin(), self.solid.zmap.height()
            if hi - lo < 1e-3:
                hi = lo + 1.0
        else:
            lo, hi = -200.0, 1000.0
        self.sec_z.blockSignals(True)
        self.sec_z.setRange(lo, hi)
        self.sec_z.blockSignals(False)

    def _feature_text(self, f: Feature) -> str:
        if f.kind in _OPS:
            label = t(f"3d.op.{f.kind}")
            if f.name and f.name != label:
                label = f"{f.name} · {label}"
            if f.kind == "pattern":
                label = f"{label} ×{f.count}"
            return label
        return f.name or f.kind.upper()

    def _refresh_feature_list(self) -> None:
        self._updating = True
        sel = self.feat_list.currentRow()
        self.feat_list.clear()
        model = self.history.current if self.history is not None else None
        for f in model.features if model is not None else []:
            item = QListWidgetItem(self._feature_text(f))
            item.setFlags(
                Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable | Qt.ItemFlag.ItemIsUserCheckable
            )
            item.setCheckState(Qt.CheckState.Checked if f.enabled else Qt.CheckState.Unchecked)
            self.feat_list.addItem(item)
        if 0 <= sel < self.feat_list.count():
            self.feat_list.setCurrentRow(sel)
        self._updating = False
        self._sync_buttons()

    def _refresh_info(self) -> None:
        self.hint_label.setText(t("3d.features_hint"))
        if self.error:
            self.info_label.setText(t("3d.err", msg=self.error))
            return
        if self.solid is None:
            self.info_label.setText(t("3d.none"))
            return
        b = self.solid.zmap.bounds()
        self.info_label.setText(
            t(
                "3d.info",
                w=f"{b[2] - b[0]:.1f}",
                d=f"{b[3] - b[1]:.1f}",
                h=f"{self.solid.zmap.height():.2f}",
                vol=f"{self.solid.volume():.0f}",
                tris=len(self.solid.mesh.tris),
            )
        )

    def _flash(self, msg: str) -> None:
        self.hint_label.setText(t("3d.err", msg=msg))

    def _sync_buttons(self) -> None:
        n = len(self.history.current.features) if self.history is not None else 0
        sel = self.feat_list.currentRow()
        self.btn_up.setEnabled(0 < sel < n)
        self.btn_down.setEnabled(0 <= sel < n - 1)
        self.btn_del.setEnabled(0 <= sel < n)
        self.btn_undo.setEnabled(bool(self.history is not None and self.history.can_undo()))
        self.btn_redo.setEnabled(bool(self.history is not None and self.history.can_redo()))

    def _on_item_changed(self, item: QListWidgetItem) -> None:
        if self._updating:
            return
        row = self.feat_list.row(item)
        model = self.history.current
        if not (0 <= row < len(model.features)):
            return
        new = model.copy()
        new.features[row].enabled = item.checkState() == Qt.CheckState.Checked
        self._commit(new)

    def _move_selected(self, delta: int) -> None:
        row = self.feat_list.currentRow()
        model = self.history.current.copy()
        dst = row + delta
        if not (0 <= row < len(model.features)) or not (0 <= dst < len(model.features)):
            return
        feats = model.features
        feats[row], feats[dst] = feats[dst], feats[row]
        self._commit(model)
        self.feat_list.setCurrentRow(dst)

    def _move_up(self) -> None:
        self._move_selected(-1)

    def _move_down(self) -> None:
        self._move_selected(1)

    def _delete_feature(self) -> None:
        row = self.feat_list.currentRow()
        model = self.history.current.copy()
        if not (0 <= row < len(model.features)):
            return
        del model.features[row]
        self._commit(model)
        nxt = min(row, len(model.features) - 1)
        self.feat_list.setCurrentRow(nxt if nxt >= 0 else -1)

    def load_example(self, example_id: str | None = None) -> None:
        eid = example_id if example_id in EXAMPLE3D_IDS else EXAMPLE3D_IDS[0]
        self.set_model(example3d_model(eid, cell=0.5))

    def load_demo(self) -> None:
        self.load_example(EXAMPLE3D_IDS[0])

    def import_mesh(self) -> None:
        filename, _ = QFileDialog.getOpenFileName(
            self, t("dialog.import_mesh"), str(Path.home()), t("filter.mesh")
        )
        if not filename:
            return
        path = Path(filename).resolve()
        try:
            mesh = read_mesh(path)
        except Exception as exc:
            QMessageBox.warning(self, "FarisCAM", t("msg.could_not_read", filename=path.name, exc=exc))
            return
        if not len(mesh.tris):
            QMessageBox.warning(self, "FarisCAM", t("msg.no_geometry"))
            return
        model = self.history.current.copy()
        model.features.append(Feature(kind="mesh", name=path.stem, mesh=mesh, mesh_path=str(path)))
        self._commit(model)
        self.feat_list.setCurrentRow(len(model.features) - 1)
        self.statusMessage.emit(t("status.mesh_imported", filename=path.name, tris=len(mesh.tris)))

    # ------------------------------------------------------------------ add feature

    def _sync_op_rows(self) -> None:
        op = self.op_combo.currentData()
        visible = set(_OP_ROWS.get(op, ())) | {"op"}
        for key, (lbl, _w) in self._rows.items():
            self._form.setRowVisible(lbl, key in visible)

    def _make_sketch(self, shape: str, a: float, b: float, x: float, y: float) -> Sketch:
        if shape == "rect":
            return Sketch.rect(a, b, x, y)
        if shape == "circle":
            return Sketch.circle(a / 2.0, x, y)
        if shape == "slot":
            return Sketch.slot(a, b, x, y)
        return Sketch.polygon(int(round(b)), a, x, y)

    def _make_feature(self, op: str, model: Model3D) -> Feature | None:
        a = float(self.sp_a.value())
        b = float(self.sp_b.value())
        x = float(self.sp_x.value())
        y = float(self.sp_y.value())
        z0 = float(self.sp_z0.value())
        height = float(self.sp_height.value())
        if op in ("extrude", "pocket", "intersect"):
            sk = self._make_sketch(self.shape_combo.currentData(), a, b, x, y)
            if op == "extrude":
                return Feature(kind="extrude", sketch=sk, z0=z0, height=height)
            if op == "pocket":
                return Feature(kind="pocket", sketch=sk, depth=float(self.sp_depth.value()), through=self.chk_through.isChecked())
            return Feature(kind="intersect", sketch=sk)
        if op == "revolve":
            prof = [(r, z + z0) for r, z in revolve_profile(self.profile_combo.currentData(), a, height)]
            return Feature(kind="revolve", profile=prof, center=(x, y), z0=z0)
        if op in ("chamfer", "fillet"):
            return Feature(kind=op, size=float(self.sp_size.value()))
        if op == "shell":
            return Feature(kind="shell", thickness=float(self.sp_thick.value()))
        if op == "pattern":
            row = self.feat_list.currentRow()
            if not (0 <= row < len(model.features)):
                return None
            src = model.features[row]
            child = src.child if src.kind == "pattern" else src
            if child is None:
                return None
            return Feature(
                kind="pattern",
                child=copy.deepcopy(child),
                count=int(self.sp_count.value()),
                dx=float(self.sp_dx.value()),
                dy=float(self.sp_dy.value()),
                circular=self.chk_circular.isChecked(),
                center=(x, y),
            )
        return None

    def _add_feature(self) -> None:
        op = self.op_combo.currentData()
        model = self.history.current.copy()
        feat = self._make_feature(op, model)
        if feat is None:
            self._flash(t("3d.need_selection"))
            return
        model.features.append(feat)
        self._commit(model)
        self.feat_list.setCurrentRow(len(model.features) - 1)

    # ------------------------------------------------------------------ view

    def section_z(self) -> float:
        return float(self.sec_z.value())

    def _on_display(self) -> None:
        self.view.set_display_mode(self.display_combo.currentData())

    def _on_section(self) -> None:
        on = self.chk_section.isChecked()
        self.sec_z.setEnabled(on)
        self.view.set_section(float(self.sec_z.value()) if on else None)

    def _on_section_value(self) -> None:
        if self.chk_section.isChecked():
            self.view.set_section(float(self.sec_z.value()))

    def _on_measure_toggled(self, on: bool) -> None:
        self.view.set_measure(on)

    def _on_measure(self, text: str) -> None:
        self._last_measure = text
        if text == "1":
            self.measure_label.setText(t("3d.measure_first"))
        elif text:
            parts = text.split("\n")
            if len(parts) == 4:
                self.measure_label.setText(
                    t("3d.measure_result", dist=parts[0], dx=parts[1], dy=parts[2], dz=parts[3])
                )
            else:
                self.measure_label.setText(text)
        else:
            self.measure_label.setText("")

    # ------------------------------------------------------------------ 3D CAM

    def cam3d_params(self) -> Cam3DParams:
        return Cam3DParams(
            mode=str(self.mode_combo.currentData()),
            tool_kind=str(self.cutter_combo.currentData()),
            corner_radius=float(self.sp_corner.value()),
            z_step=float(self.sp_zstep.value()),
            stepover=float(self.sp_stepover.value()),
            scallop=float(self.sp_scallop.value()),
            allowance=float(self.sp_allow.value()),
            path_step=float(self.sp_pathstep.value()),
            direction=str(self.dir_combo.currentData()),
            stock_top=float(self.sp_stocktop.value()),
        )

    def set_cam3d(self, p3: Cam3DParams) -> None:
        self.mode_combo.setCurrentIndex(max(0, self.mode_combo.findData(p3.mode)))
        self.cutter_combo.setCurrentIndex(max(0, self.cutter_combo.findData(p3.tool_kind)))
        self.dir_combo.setCurrentIndex(max(0, self.dir_combo.findData(p3.direction)))
        self.sp_corner.setValue(p3.corner_radius)
        self.sp_zstep.setValue(p3.z_step)
        self.sp_stepover.setValue(p3.stepover)
        self.sp_scallop.setValue(p3.scallop)
        self.sp_allow.setValue(p3.allowance)
        self.sp_pathstep.setValue(p3.path_step)
        self.sp_stocktop.setValue(p3.stock_top)

    def set_cam_info(self, text: str) -> None:
        self.cam_info.setText(text)
