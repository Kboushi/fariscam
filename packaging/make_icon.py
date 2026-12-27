"""Render the FarisCAM application icon (1024x1024 PNG, vector-drawn).

A gantry CNC router cutting the letter A. Run with:

    QT_QPA_PLATFORM=offscreen uv run python packaging/make_icon.py
"""

from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import (
    QColor,
    QGuiApplication,
    QImage,
    QLinearGradient,
    QPainter,
    QPainterPath,
    QPen,
)

SIZE = 1024
OUT = Path(__file__).resolve().parent.parent / "src" / "fariscam" / "assets" / "icon.png"

INK = "#f4f1ea"
LETTER = "#f2b544"
TOOL = "#5ee0a0"
FEET = "#9fb4d6"
BG_TOP = "#32508a"
BG_BOTTOM = "#16233f"


def _pen(color: str, width: float) -> QPen:
    pen = QPen(QColor(color), width)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
    return pen


def render() -> QImage:
    image = QImage(SIZE, SIZE, QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(Qt.GlobalColor.transparent)
    p = QPainter(image)
    p.setRenderHint(QPainter.RenderHint.Antialiasing, True)

    # Squircle plate with a deep blue gradient.
    bg = QLinearGradient(0, 80, 0, 944)
    bg.setColorAt(0.0, QColor(BG_TOP))
    bg.setColorAt(1.0, QColor(BG_BOTTOM))
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(bg)
    p.drawRoundedRect(QRectF(72, 72, 880, 880), 205, 205)

    # Gantry frame: top beam + two columns.
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.setPen(_pen(INK, 34))
    beam_y = 318
    bed_y = 694
    left_x = 286
    right_x = 700
    p.translate(18, 0)
    p.drawLine(QPointF(266, beam_y), QPointF(722, beam_y))
    p.drawLine(QPointF(left_x, beam_y), QPointF(left_x, bed_y))
    p.drawLine(QPointF(right_x, beam_y), QPointF(right_x, bed_y))

    # Bed (work table) with short feet.
    p.setPen(_pen(INK, 34))
    p.drawLine(QPointF(230, bed_y), QPointF(756, bed_y))
    p.setPen(_pen(FEET, 20))
    p.drawLine(QPointF(242, bed_y + 42), QPointF(320, bed_y + 42))
    p.drawLine(QPointF(666, bed_y + 42), QPointF(744, bed_y + 42))

    # The letter A on the bed, gold cut path.
    cx = 494
    apex = QPointF(cx, 452)
    foot_l = QPointF(cx - 86, 662)
    foot_r = QPointF(cx + 86, 662)
    p.setPen(_pen(LETTER, 36))
    p.drawLine(apex, foot_l)
    p.drawLine(apex, foot_r)
    t = 0.70
    lx = apex.x() + (foot_l.x() - apex.x()) * t
    rx = apex.x() + (foot_r.x() - apex.x()) * t
    bar_y = apex.y() + (foot_l.y() - apex.y()) * t
    p.drawLine(QPointF(lx + 8, bar_y), QPointF(rx - 8, bar_y))

    # Spindle carriage on the beam + cutting tool touching the apex.
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(QColor(INK))
    p.drawRoundedRect(QRectF(cx - 58, beam_y - 46, 116, 92), 22, 22)
    p.setBrush(QColor(BG_TOP))
    p.drawEllipse(QPointF(cx, beam_y), 13, 13)
    p.setBrush(QColor(INK))
    p.drawRoundedRect(QRectF(cx - 25, beam_y + 40, 50, 58), 14, 14)
    p.setPen(_pen(TOOL, 15))
    p.drawLine(QPointF(cx, beam_y + 98), QPointF(cx, beam_y + 146))

    # Small cut chips next to the tool tip.
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(QColor(LETTER))
    p.drawEllipse(QPointF(cx - 28, beam_y + 132), 8, 8)
    p.setBrush(QColor(TOOL))
    p.drawEllipse(QPointF(cx + 28, beam_y + 120), 7, 7)

    p.end()
    return image


def main() -> int:
    app = QGuiApplication.instance() or QGuiApplication(sys.argv)
    image = render()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    image.save(str(OUT))
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
    return 0 if app is not None else 0


if __name__ == "__main__":
    raise SystemExit(main())
