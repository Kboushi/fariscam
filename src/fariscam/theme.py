from __future__ import annotations

import os
import tempfile
from pathlib import Path

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import (
    QColor,
    QFontDatabase,
    QGuiApplication,
    QPainter,
    QPalette,
    QPen,
    QPixmap,
)
from PySide6.QtWidgets import QApplication, QStyleFactory

_LIGHT = {
    "window": "#f3efe6",
    "text": "#1e1b18",
    "secondary": "#7a7166",
    "disabled": "#b3aa9d",
    "border": "#d9d1c2",
    "border_soft": "#e6dfd2",
    "border_strong": "#c4b9a5",
    "field": "#fffdf8",
    "field_disabled": "#efeae0",
    "btn_bg": "#fbf8f1",
    "btn_hover": "#f5f0e6",
    "btn_pressed": "#ebe4d6",
    "btn_disabled_bg": "#efeae0",
    "hover": "rgba(30, 27, 24, 0.06)",
    "pressed": "rgba(30, 27, 24, 0.11)",
    "accent": "#7a1626",
    "accent_hover": "#8e1f31",
    "accent_pressed": "#5e0f1c",
    "gold": "#8a6a2a",
    "gold_chip": "#8a6a2a",
    "wsbar_bg": "#ece5d7",
    "wsbar_border": "#d8cfc0",
    "ws_tab_bg": "#f6f2ea",
    "track": "#ddd4c4",
    "handle": "#fffdf8",
    "handle_border": "#9c7b4b",
    "menu_bg": "#fffdf8",
    "tooltip_bg": "#fffdf8",
    "danger": "#c8102e",
    "danger_disabled": "#e3b9bf",
    "scrollbar": "#c9bfae",
}

_DARK = {
    "window": "#171513",
    "text": "#f4eee4",
    "secondary": "#a79c8b",
    "disabled": "#5f584e",
    "border": "#38322a",
    "border_soft": "#2a2621",
    "border_strong": "#4a4237",
    "field": "#100e0c",
    "field_disabled": "#1d1a17",
    "btn_bg": "#2a2520",
    "btn_hover": "#342e28",
    "btn_pressed": "#3e372f",
    "btn_disabled_bg": "#201c18",
    "hover": "rgba(244, 238, 228, 0.08)",
    "pressed": "rgba(244, 238, 228, 0.15)",
    "accent": "#8e2131",
    "accent_hover": "#a32b3d",
    "accent_pressed": "#6f1523",
    "gold": "#c9a55c",
    "gold_chip": "#8a6a2a",
    "wsbar_bg": "#1f1c19",
    "wsbar_border": "#38322a",
    "ws_tab_bg": "#2a2520",
    "track": "#3a332b",
    "handle": "#f4eee4",
    "handle_border": "#b79b6b",
    "menu_bg": "#262220",
    "tooltip_bg": "#38322a",
    "danger": "#d9303f",
    "danger_disabled": "#6b3a3f",
    "scrollbar": "#5a5247",
}

_QSS = """
QWidget {{
    color: {text};
    font-size: 13px;
}}
QMainWindow, QDialog {{
    background: {window};
}}
QLabel {{
    background: transparent;
}}
QLabel#issueLabel {{
    color: {secondary};
    font-size: 12px;
}}
QLabel#sectionLabel {{
    color: {secondary};
    font-size: 11px;
    font-weight: 600;
    padding-top: 8px;
}}
QListWidget {{
    background: {field};
    border: 1px solid {border};
    border-radius: 6px;
    padding: 2px;
    outline: 0;
}}
QListWidget::item {{
    padding: 3px 4px;
    border-radius: 4px;
}}
QListWidget::item:hover {{
    background: {hover};
}}
QListWidget::item:selected {{
    background: {accent};
    color: #ffffff;
}}
QToolBar {{
    background: {window};
    border: none;
    padding: 6px 10px 4px 10px;
    spacing: 2px;
}}
QToolBar::separator {{
    width: 1px;
    background: {border};
    margin: 3px 6px;
}}
QToolButton {{
    color: {text};
    background: transparent;
    border: 1px solid transparent;
    border-radius: 6px;
    padding: 5px 10px;
}}
QToolButton:hover {{
    background: {hover};
}}
QToolButton:pressed {{
    background: {pressed};
}}
QToolBar#workspaceBar {{
    background: {wsbar_bg};
    border: none;
    border-bottom: 1px solid {wsbar_border};
    padding: 4px 10px 0 10px;
    spacing: 4px;
}}
QToolBar#workspaceBar::separator {{
    width: 0px;
    background: transparent;
    margin: 0;
}}
QToolBar#workspaceBar QToolButton {{
    color: {secondary};
    background: transparent;
    border: none;
    border-bottom: 3px solid transparent;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    padding: 6px 18px 7px 18px;
    font-size: 15px;
    font-weight: 700;
}}
QToolBar#workspaceBar QToolButton:hover {{
    color: {text};
    background: transparent;
}}
QToolBar#workspaceBar QToolButton:pressed {{
    background: {hover};
}}
QToolBar#workspaceBar QToolButton#wsTab2d:checked {{
    color: {accent};
    border-bottom: 3px solid {accent};
    background: {ws_tab_bg};
}}
QToolBar#workspaceBar QToolButton#wsTab3d:checked {{
    color: {gold};
    border-bottom: 3px solid {gold};
    background: {ws_tab_bg};
}}
QToolBar[role="main"] {{
    border: none;
    border-bottom: 3px solid {accent};
    padding: 6px 10px 4px 10px;
}}
QToolBar[role="main"][mode="3d"] {{
    border-bottom: 3px solid {gold};
}}
QDockWidget {{
    color: {secondary};
    font-size: 11px;
    font-weight: 600;
}}
QDockWidget::title {{
    background: transparent;
    padding: 10px 14px 2px 14px;
    text-align: left;
}}
QTabWidget::pane {{
    border: none;
    background: transparent;
}}
QTabWidget::tab-bar {{
    left: 0;
}}
QTabBar {{
    background: transparent;
    qproperty-drawBase: 0;
}}
QTabBar::tab {{
    background: transparent;
    color: {secondary};
    border: 1px solid transparent;
    border-radius: 6px;
    padding: 5px 14px;
    margin: 0 4px 6px 0;
    font-weight: 600;
}}
QTabBar::tab:hover {{
    background: {hover};
}}
QTabBar::tab:selected {{
    background: {field};
    color: {text};
    border: 1px solid {border};
}}
QStatusBar {{
    background: {window};
    border: none;
    color: {secondary};
    font-size: 11px;
}}
QStatusBar::item {{
    border: none;
}}
QStatusBar QLabel {{
    color: {secondary};
    font-size: 11px;
}}
QStatusBar QLabel#modeChip {{
    color: #ffffff;
    background: {accent};
    border-radius: 8px;
    padding: 1px 10px;
    margin: 2px 8px 2px 2px;
    font-size: 11px;
    font-weight: 600;
}}
QStatusBar QLabel#modeChip[mode="3d"] {{
    background: {gold_chip};
}}
QComboBox, QAbstractSpinBox, QLineEdit {{
    background: {field};
    color: {text};
    border: 1px solid {border};
    border-radius: 6px;
    padding: 4px 8px;
    min-height: 18px;
    selection-background-color: {accent};
    selection-color: #ffffff;
}}
QComboBox:hover, QAbstractSpinBox:hover, QLineEdit:hover {{
    border-color: {border_strong};
}}
QComboBox:focus, QAbstractSpinBox:focus, QLineEdit:focus {{
    border-color: {accent};
}}
QComboBox:disabled, QAbstractSpinBox:disabled, QLineEdit:disabled {{
    background: {field_disabled};
    color: {disabled};
    border-color: {border_soft};
}}
QComboBox {{
    padding-right: 22px;
}}
QComboBox::drop-down {{
    border: none;
    width: 22px;
}}
QComboBox::down-arrow {{
    image: url("{arrow_down}");
    width: 12px;
    height: 12px;
    margin-right: 6px;
}}
QComboBox::down-arrow:disabled {{
    image: url("{arrow_down_disabled}");
}}
QAbstractSpinBox {{
    padding-right: 20px;
}}
QAbstractSpinBox::up-button, QAbstractSpinBox::down-button {{
    subcontrol-origin: border;
    width: 18px;
    height: 9px;
    border: none;
    background: transparent;
}}
QAbstractSpinBox::up-button {{
    subcontrol-position: top right;
    margin: 3px 3px 0 0;
}}
QAbstractSpinBox::down-button {{
    subcontrol-position: bottom right;
    margin: 0 3px 3px 0;
}}
QAbstractSpinBox::up-button:hover, QAbstractSpinBox::down-button:hover {{
    background: {hover};
    border-radius: 3px;
}}
QAbstractSpinBox::up-arrow {{
    image: url("{arrow_up}");
    width: 10px;
    height: 10px;
}}
QAbstractSpinBox::down-arrow {{
    image: url("{arrow_down}");
    width: 10px;
    height: 10px;
}}
QAbstractSpinBox::up-arrow:disabled, QAbstractSpinBox::up-arrow:off {{
    image: url("{arrow_up_disabled}");
}}
QAbstractSpinBox::down-arrow:disabled, QAbstractSpinBox::down-arrow:off {{
    image: url("{arrow_down_disabled}");
}}
QPushButton {{
    color: {text};
    background: {btn_bg};
    border: 1px solid {border};
    border-radius: 6px;
    padding: 5px 12px;
    min-height: 18px;
}}
QPushButton:hover {{
    background: {btn_hover};
}}
QPushButton:pressed {{
    background: {btn_pressed};
}}
QPushButton:disabled {{
    color: {disabled};
    background: {btn_disabled_bg};
    border-color: {border_soft};
}}
QPushButton:checked {{
    color: #ffffff;
    background: {accent};
    border-color: {accent};
}}
QPushButton#iconBtn {{
    padding: 5px 0;
}}
QPushButton[primary="true"] {{
    color: #ffffff;
    background: {accent};
    border: 1px solid {accent};
    font-weight: 600;
}}
QPushButton[primary="true"]:hover {{
    background: {accent_hover};
}}
QPushButton[primary="true"]:pressed {{
    background: {accent_pressed};
}}
QPushButton[primary="true"]:disabled {{
    color: {disabled};
    background: {btn_disabled_bg};
    border-color: {border_soft};
}}
QPushButton#estopBtn {{
    color: #ffffff;
    background: {danger};
    border: 1px solid {danger};
    font-weight: 700;
}}
QPushButton#estopBtn:pressed {{
    background: {danger_pressed};
}}
QPushButton#estopBtn:disabled {{
    color: #ffffff;
    background: {danger_disabled};
    border-color: {danger_disabled};
}}
QCheckBox {{
    spacing: 7px;
    background: transparent;
}}
QCheckBox::indicator {{
    width: 16px;
    height: 16px;
}}
QCheckBox::indicator:unchecked {{
    image: url("{cb_off}");
}}
QCheckBox::indicator:unchecked:hover {{
    image: url("{cb_off_hover}");
}}
QCheckBox::indicator:checked {{
    image: url("{cb_on}");
}}
QCheckBox::indicator:unchecked:disabled {{
    image: url("{cb_off_disabled}");
}}
QCheckBox::indicator:checked:disabled {{
    image: url("{cb_on_disabled}");
}}
QSlider::groove:horizontal {{
    height: 4px;
    background: {track};
    border-radius: 2px;
}}
QSlider::sub-page:horizontal {{
    background: {accent};
    border-radius: 2px;
}}
QSlider::add-page:horizontal {{
    background: {track};
    border-radius: 2px;
}}
QSlider::sub-page:horizontal:disabled {{
    background: {border};
}}
QSlider::handle:horizontal {{
    width: 14px;
    height: 14px;
    margin: -6px 0;
    border-radius: 8px;
    background: {handle};
    border: 1px solid {handle_border};
}}
QSlider::handle:horizontal:hover {{
    border-color: {accent};
}}
QSlider::handle:horizontal:disabled {{
    background: {btn_disabled_bg};
    border-color: {border_soft};
}}
QProgressBar {{
    background: {field};
    border: 1px solid {border};
    border-radius: 5px;
}}
QProgressBar::chunk {{
    background: {accent};
    border-radius: 4px;
}}
QMenu {{
    background: {menu_bg};
    border: 1px solid {border};
    border-radius: 8px;
    padding: 4px;
}}
QMenu::item {{
    padding: 5px 24px 5px 10px;
    border-radius: 4px;
    background: transparent;
}}
QMenu::item:selected {{
    background: {accent};
    color: #ffffff;
}}
QMenu::separator {{
    height: 1px;
    background: {border};
    margin: 4px 6px;
}}
QComboBox QAbstractItemView {{
    background: {menu_bg};
    border: 1px solid {border};
    selection-background-color: {accent};
    selection-color: #ffffff;
    outline: 0;
    padding: 4px;
}}
QToolTip {{
    color: {text};
    background: {tooltip_bg};
    border: 1px solid {border};
    padding: 4px 8px;
    border-radius: 4px;
    font-size: 12px;
}}
QScrollBar:vertical {{
    background: transparent;
    width: 10px;
    margin: 0;
}}
QScrollBar::handle:vertical {{
    background: {scrollbar};
    border-radius: 5px;
    min-height: 30px;
    margin: 2px;
}}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    height: 0;
}}
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
    background: transparent;
}}
QScrollBar:horizontal {{
    background: transparent;
    height: 10px;
    margin: 0;
}}
QScrollBar::handle:horizontal {{
    background: {scrollbar};
    border-radius: 5px;
    min-width: 30px;
    margin: 2px;
}}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
    width: 0;
}}
QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {{
    background: transparent;
}}
"""


def _icon_dir() -> Path:
    d = Path(tempfile.gettempdir()) / "fariscam_theme_icons"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _save_chevron(path: Path, color: str, up: bool) -> None:
    pm = QPixmap(24, 24)
    pm.setDevicePixelRatio(2.0)
    pm.fill(Qt.GlobalColor.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    pen = QPen(QColor(color), 1.5)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
    p.setPen(pen)
    if up:
        pts = [QPointF(3.5, 7.0), QPointF(6.0, 4.5), QPointF(8.5, 7.0)]
    else:
        pts = [QPointF(3.5, 4.5), QPointF(6.0, 7.0), QPointF(8.5, 4.5)]
    for a, b in zip(pts, pts[1:]):
        p.drawLine(a, b)
    p.end()
    pm.save(str(path))


def _save_checkbox(
    path: Path, fill: str, border: str, check: str | None = None
) -> None:
    pm = QPixmap(32, 32)
    pm.setDevicePixelRatio(2.0)
    pm.fill(Qt.GlobalColor.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    p.setPen(QPen(QColor(border), 1.0))
    p.setBrush(QColor(fill))
    p.drawRoundedRect(QRectF(0.75, 0.75, 14.5, 14.5), 4.0, 4.0)
    if check is not None:
        pen = QPen(QColor(check), 1.8)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
        p.setPen(pen)
        pts = [QPointF(4.4, 8.3), QPointF(6.9, 10.8), QPointF(11.6, 5.5)]
        for a, b in zip(pts, pts[1:]):
            p.drawLine(a, b)
    p.end()
    pm.save(str(path))


def _use_dark() -> bool:
    override = os.environ.get("FARISCAM_THEME", "").strip().lower()
    if override == "dark":
        return True
    if override == "light":
        return False
    return QGuiApplication.styleHints().colorScheme() == Qt.ColorScheme.Dark


def _apply(app: QApplication) -> None:
    dark = _use_dark()
    t = dict(_DARK if dark else _LIGHT)
    t["danger_pressed"] = "#b02634" if dark else "#a60d26"
    icons = _icon_dir()
    arrows = {
        "arrow_down": (t["secondary"], False),
        "arrow_up": (t["secondary"], True),
        "arrow_down_disabled": (t["disabled"], False),
        "arrow_up_disabled": (t["disabled"], True),
    }
    for key, (color, up) in arrows.items():
        _save_chevron(icons / f"{key}.png", color, up)
        t[key] = (icons / f"{key}.png").as_posix()
    boxes = {
        "cb_off": (t["field"], t["border_strong"], None),
        "cb_off_hover": (t["field"], t["accent"], None),
        "cb_on": (t["accent"], t["accent"], "#ffffff"),
        "cb_off_disabled": (t["field_disabled"], t["border_soft"], None),
        "cb_on_disabled": (t["border"], t["border"], t["btn_disabled_bg"]),
    }
    for key, (fill, border, check) in boxes.items():
        _save_checkbox(icons / f"{key}.png", fill, border, check)
        t[key] = (icons / f"{key}.png").as_posix()
    app.setStyle(QStyleFactory.create("Fusion"))
    font = QFontDatabase.systemFont(QFontDatabase.SystemFont.GeneralFont)
    app.setFont(font)

    pal = QPalette()
    roles = QPalette.ColorRole
    pal.setColor(roles.Window, QColor(t["window"]))
    pal.setColor(roles.WindowText, QColor(t["text"]))
    pal.setColor(roles.Base, QColor(t["field"]))
    pal.setColor(roles.AlternateBase, QColor(t["btn_hover"]))
    pal.setColor(roles.Text, QColor(t["text"]))
    pal.setColor(roles.Button, QColor(t["btn_bg"]))
    pal.setColor(roles.ButtonText, QColor(t["text"]))
    pal.setColor(roles.ToolTipBase, QColor(t["tooltip_bg"]))
    pal.setColor(roles.ToolTipText, QColor(t["text"]))
    pal.setColor(roles.Highlight, QColor(t["accent"]))
    pal.setColor(roles.HighlightedText, QColor("#ffffff"))
    pal.setColor(roles.PlaceholderText, QColor(t["secondary"]))
    pal.setColor(roles.BrightText, QColor(t["danger"]))
    for role in (roles.Text, roles.ButtonText, roles.WindowText):
        pal.setColor(QPalette.ColorGroup.Disabled, role, QColor(t["disabled"]))
    app.setPalette(pal)
    app.setStyleSheet(_QSS.format(**t))


def apply_theme(app: QApplication | None = None) -> None:
    app = app or QApplication.instance()
    if app is None:
        return
    _apply(app)
    if not getattr(app, "_fariscam_theme_hooked", False):
        app._fariscam_theme_hooked = True
        app.styleHints().colorSchemeChanged.connect(lambda *_: _apply(app))
