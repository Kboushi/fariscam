from __future__ import annotations

from math import hypot

from PySide6.QtCore import QPointF, Qt, Signal
from PySide6.QtGui import QColor, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QWidget

from .geometry import Part
from .sim import GProgram, locate, point_on_step

_BG = QColor("#12110f")
_GRID = QColor("#1d1a16")
_AXIS = QColor("#3b352c")
_RAPID = QColor("#3e382f")
_CUT = QColor("#4fd6a5")
_FUTURE = QColor("#2a2620")
_TOOL = QColor("#f4eee4")
_COLORS = {
    "outer": QColor("#e3c27e"),
    "hole": QColor("#e07a5f"),
    "island": QColor("#6fb79b"),
    "open": QColor("#d9a441"),
}
_STEPS = [0.5, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000]


class Canvas(QWidget):
    cursorMoved = Signal(object, object)

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.StrongFocus)
        self.part: Part | None = None
        self._scale = 4.0
        self._center = (0.0, 0.0)
        self._drag_from: QPointF | None = None
        self._needs_fit = False
        self._rapids: list[tuple[tuple[float, float], tuple[float, float]]] = []
        self._cuts: list[tuple[tuple[float, float], tuple[float, float]]] = []
        self._prog: GProgram | None = None
        self._sim_idx = 0
        self._sim_frac = 0.0
        self._tool: tuple[float, float, float] | None = None

    def set_toolpath(self, moves) -> None:
        self._prog = None
        self._tool = None
        self._rapids = []
        self._cuts = []
        if moves:
            px, py = moves[0].x, moves[0].y
            for mv in moves:
                if hypot(mv.x - px, mv.y - py) > 1e-9:
                    seg = ((px, py), (mv.x, mv.y))
                    (self._cuts if not mv.travel else self._rapids).append(seg)
                px, py = mv.x, mv.y
        self.update()

    def set_program(self, prog: GProgram | None) -> None:
        self._prog = prog
        self._rapids = []
        self._cuts = []
        self._sim_idx = 0
        self._sim_frac = 0.0
        self._tool = None
        if prog is not None:
            self._needs_fit = True
            self.fit()
        self.update()

    def set_sim_time(self, t: float) -> None:
        if self._prog is None or not self._prog.steps:
            return
        self._sim_idx, self._sim_frac = locate(self._prog, t)
        self._tool = point_on_step(self._prog.steps[self._sim_idx], self._sim_frac)
        self.update()

    def tool_pos(self) -> tuple[float, float, float] | None:
        return self._tool

    def set_part(self, part: Part | None) -> None:
        self.part = part
        self._needs_fit = True
        self.fit()
        self.update()

    def _bbox(self) -> tuple[float, float, float, float] | None:
        if self._prog is not None and self._prog.steps:
            xs = [v for st in self._prog.steps for v in (st.x0, st.x1)]
            ys = [v for st in self._prog.steps for v in (st.y0, st.y1)]
            return (min(xs), min(ys), max(xs), max(ys))
        if self.part is not None and self.part.loops:
            return self.part.bbox()
        return None

    def fit(self) -> None:
        bbox = self._bbox()
        if bbox is None:
            return
        w, h = self.width(), self.height()
        if w < 50 or h < 50:
            return  # not laid out yet; resizeEvent will retry
        x0, y0, x1, y1 = bbox
        bw, bh = max(x1 - x0, 1e-6), max(y1 - y0, 1e-6)
        self._scale = min(w / bw, h / bh) * 0.82
        self._center = ((x0 + x1) / 2, (y0 + y1) / 2)
        self._needs_fit = False
        self.update()

    def _w2s(self, x: float, y: float) -> tuple[float, float]:
        return (
            self.width() / 2 + (x - self._center[0]) * self._scale,
            self.height() / 2 - (y - self._center[1]) * self._scale,
        )

    def _s2w(self, sx: float, sy: float) -> tuple[float, float]:
        return (
            (sx - self.width() / 2) / self._scale + self._center[0],
            -(sy - self.height() / 2) / self._scale + self._center[1],
        )

    def paintEvent(self, event) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.fillRect(self.rect(), _BG)
        self._paint_grid(p)
        if self.part:
            for loop in self.part.loops:
                if len(loop.points) < 2:
                    continue
                path = QPainterPath()
                sx, sy = self._w2s(*loop.points[0])
                path.moveTo(sx, sy)
                for pt in loop.points[1:]:
                    sx, sy = self._w2s(*pt)
                    path.lineTo(sx, sy)
                if loop.closed:
                    path.closeSubpath()
                pen = QPen(_COLORS.get(loop.kind, _COLORS["open"]), 2.0)
                pen.setCosmetic(True)
                p.setPen(pen)
                p.setBrush(Qt.NoBrush)
                p.drawPath(path)
        if self._prog is not None:
            self._paint_sim(p)
        else:
            self._paint_toolpath(p)
        p.end()

    def _paint_sim(self, p: QPainter) -> None:
        prog = self._prog
        if prog is None:
            return
        future_pen = QPen(_FUTURE, 1.0)
        future_pen.setCosmetic(True)
        rapid_pen = QPen(_RAPID, 1.0, Qt.DashLine)
        rapid_pen.setCosmetic(True)
        cut_pen = QPen(_CUT, 1.6)
        cut_pen.setCosmetic(True)
        idx = self._sim_idx
        for i, st in enumerate(prog.steps):
            if len(st.xy) < 2:
                continue
            if i < idx:
                pts = st.xy
                p.setPen(rapid_pen if st.kind == "rapid" else cut_pen)
            elif i == idx:
                pts = _partial_xy(st.xy, st.len_xy, self._sim_frac)
                p.setPen(rapid_pen if st.kind == "rapid" else cut_pen)
            else:
                pts = st.xy
                p.setPen(future_pen)
            if len(pts) < 2:
                continue
            sx, sy = self._w2s(*pts[0])
            path = QPainterPath()
            path.moveTo(sx, sy)
            for pt in pts[1:]:
                sx, sy = self._w2s(*pt)
                path.lineTo(sx, sy)
            p.drawPath(path)
        if self._tool is not None:
            sx, sy = self._w2s(self._tool[0], self._tool[1])
            pen = QPen(_TOOL, 1.8)
            pen.setCosmetic(True)
            p.setPen(pen)
            p.setBrush(Qt.NoBrush)
            p.drawEllipse(QPointF(sx, sy), 5.0, 5.0)
            p.drawLine(QPointF(sx - 9, sy), QPointF(sx + 9, sy))
            p.drawLine(QPointF(sx, sy - 9), QPointF(sx, sy + 9))

    def _paint_toolpath(self, p: QPainter) -> None:
        if self._rapids:
            pen = QPen(_RAPID, 1.0, Qt.DashLine)
            pen.setCosmetic(True)
            p.setPen(pen)
            for a, b in self._rapids:
                p.drawLine(QPointF(*self._w2s(*a)), QPointF(*self._w2s(*b)))
        if self._cuts:
            pen = QPen(_CUT, 1.4)
            pen.setCosmetic(True)
            p.setPen(pen)
            for a, b in self._cuts:
                p.drawLine(QPointF(*self._w2s(*a)), QPointF(*self._w2s(*b)))

    def _paint_grid(self, p: QPainter) -> None:
        step = _STEPS[-1]
        for s in _STEPS:
            if s * self._scale >= 48:
                step = s
                break
        x0, y1 = self._s2w(0, 0)
        x1, y0 = self._s2w(self.width(), self.height())
        pen = QPen(_GRID, 1.0)
        pen.setCosmetic(True)
        p.setPen(pen)

        def frange(start: float, end: float):
            v = start
            while v <= end:
                yield v
                v += step

        from math import ceil, floor

        for gx in frange(ceil(x0 / step) * step, x1):
            sx, _ = self._w2s(gx, 0)
            p.drawLine(QPointF(sx, 0), QPointF(sx, self.height()))
        for gy in frange(ceil(y0 / step) * step, y1):
            _, sy = self._w2s(0, gy)
            p.drawLine(QPointF(0, sy), QPointF(self.width(), sy))

        axis_pen = QPen(_AXIS, 1.0)
        axis_pen.setCosmetic(True)
        p.setPen(axis_pen)
        sx, sy = self._w2s(0, 0)
        p.drawLine(QPointF(sx, 0), QPointF(sx, self.height()))
        p.drawLine(QPointF(0, sy), QPointF(self.width(), sy))

    def wheelEvent(self, event) -> None:
        delta = event.angleDelta().y()
        if not delta:
            return
        pos = event.position()
        wx, wy = self._s2w(pos.x(), pos.y())
        self._scale = max(0.05, min(5000.0, self._scale * 1.0015 ** delta))
        self._center = (
            wx - (pos.x() - self.width() / 2) / self._scale,
            wy + (pos.y() - self.height() / 2) / self._scale,
        )
        self.update()

    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.LeftButton:
            self._drag_from = event.position()
            self.setCursor(Qt.ClosedHandCursor)

    def mouseMoveEvent(self, event) -> None:
        pos = event.position()
        if self._drag_from is not None:
            dx = pos.x() - self._drag_from.x()
            dy = pos.y() - self._drag_from.y()
            self._center = (
                self._center[0] - dx / self._scale,
                self._center[1] + dy / self._scale,
            )
            self._drag_from = pos
            self.update()
        wx, wy = self._s2w(pos.x(), pos.y())
        self.cursorMoved.emit(wx, wy)

    def mouseReleaseEvent(self, event) -> None:
        self._drag_from = None
        self.unsetCursor()

    def leaveEvent(self, event) -> None:
        self.cursorMoved.emit(None, None)

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        if self._needs_fit:
            self.fit()

    def zoom_by(self, factor: float) -> None:
        self._scale = max(0.05, min(5000.0, self._scale * factor))
        self.update()


def _partial_xy(xy, total: float, frac: float) -> list[tuple[float, float]]:
    if frac >= 1.0 or total <= 1e-12 or len(xy) < 2:
        return xy
    if frac <= 0.0:
        return [xy[0]]
    target = total * frac
    out = [xy[0]]
    acc = 0.0
    for a, b in zip(xy, xy[1:]):
        seg = hypot(b[0] - a[0], b[1] - a[1])
        if seg > 0 and acc + seg >= target:
            t = (target - acc) / seg
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
            return out
        out.append(b)
        acc += seg
    return out
