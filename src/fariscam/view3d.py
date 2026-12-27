"""3D viewport widget for FarisCAM (Phase 11 / 12).

A lightweight orthographic 3D renderer drawn with QPainter: orbit / pan / zoom,
faces / edges / translucent display modes, section cut, point measurement,
toolpath overlay and stock-removal simulation playback driven by ``StockSim``.
"""

from __future__ import annotations

import math
import time

import numpy as np
from PySide6.QtCore import QLineF, QPointF, QRectF, Qt, Signal
from PySide6.QtGui import QColor, QPainter, QPen, QPolygonF
from PySide6.QtWidgets import QWidget

from .sim import GProgram, locate, point_on_step
from .solid import ZMap, Solid, mesh_from_zmap, section_loops

_BG = QColor("#12110f")
_EDGE = QColor("#14120f")
_EDGE_LIGHT = QColor("#cfc4b0")
_CUT = QColor("#4fd6a5")
_RAPID = QColor("#3e382f")
_FUTURE = QColor("#2a2620")
_GOLD = QColor("#e3c27e")
_TOOL = QColor("#f4eee4")
_AXES = (QColor("#e07a5f"), QColor("#6fb79b"), QColor("#7aa2e3"))
_PART_RGB = (0.82, 0.71, 0.54)
_STOCK_RGB = (0.55, 0.54, 0.51)
_LIGHT = np.array([0.32, -0.50, 0.80])
_LIGHT = _LIGHT / np.linalg.norm(_LIGHT)
_BUCKETS = 12


def _subdivide(V: np.ndarray, T: np.ndarray, tile: float):
    """Split large triangles into barycentric subtriangles of max edge ~tile.

    Painter's depth sort is only reliable for small faces, greedy quads can be huge.
    Returns (verts, tris, parent_index).
    """
    if len(T) == 0 or tile <= 0:
        return V, T, np.arange(len(T))
    pts = V[T]
    ext = (pts.max(axis=1) - pts.min(axis=1)).max(axis=1)
    nmax = np.ceil(ext / tile).astype(int)
    if int(nmax.max()) <= 1:
        return V, T, np.arange(len(T))
    new_v = [V]
    new_t: list[tuple[int, int, int]] = []
    parent: list[int] = []
    vcount = len(V)
    for ti in range(len(T)):
        n = int(nmax[ti])
        if n <= 1:
            new_t.append(tuple(int(x) for x in T[ti]))
            parent.append(ti)
            continue
        a, b, c = pts[ti]
        da = (b - a) / n
        dc = (c - a) / n
        loc = {}
        lattice = []
        for u in range(n + 1):
            for v in range(n + 1 - u):
                loc[(u, v)] = vcount + len(lattice)
                lattice.append(a + da * u + dc * v)
        new_v.append(np.array(lattice))
        vcount += len(lattice)
        for u in range(n):
            for v in range(n - u):
                new_t.append((loc[(u, v)], loc[(u + 1, v)], loc[(u, v + 1)]))
                parent.append(ti)
                if u + v < n - 1:
                    new_t.append((loc[(u + 1, v)], loc[(u + 1, v + 1)], loc[(u, v + 1)]))
                    parent.append(ti)
    return np.vstack(new_v), np.array(new_t, dtype=np.int32), np.array(parent, dtype=np.int32)


def _zmap_edges(zmap: ZMap) -> np.ndarray:
    """Display edges straight from the height field: step contours plus vertical risers
    at corners / silhouette ends. Returns an (M, 2, 3) array of segment endpoints."""
    top = zmap.top
    mat = np.isfinite(top)
    if not mat.any():
        return np.zeros((0, 2, 3))
    bot = zmap.bot
    botf = np.where(mat, np.where(np.isfinite(bot), bot, 0.0), np.nan)
    ny, nx = top.shape
    cell, x0, y0 = zmap.cell, zmap.x0, zmap.y0
    tp = np.full((ny + 2, nx + 2), np.nan)
    bp = np.full((ny + 2, nx + 2), np.nan)
    tp[1:-1, 1:-1] = np.where(mat, top, np.nan)
    bp[1:-1, 1:-1] = botf
    segs: list[np.ndarray] = []
    eps = 1e-7

    def flat_lines(TA, TB, BA, BB, XA, XB, YA, YB):
        finA, finB = np.isfinite(TA), np.isfinite(TB)
        both = finA & finB
        anym = finA | finB
        if not anym.any():
            return
        xa, xb = np.broadcast_to(XA, TA.shape), np.broadcast_to(XB, TA.shape)
        ya, yb = np.broadcast_to(YA, TA.shape), np.broadcast_to(YB, TA.shape)
        hi_t = np.where(both, np.maximum(TA, TB), np.where(finA, TA, TB))
        for mask, z in (
            (anym & (~both | (np.abs(TA - TB) > eps)), hi_t),
            (anym & (~both | (np.abs(BA - BB) > eps)), np.where(both, np.minimum(BA, BB), np.where(finA, BA, BB))),
        ):
            if not mask.any():
                continue
            zz = z[mask]
            p0 = np.column_stack([xa[mask], ya[mask], zz])
            p1 = np.column_stack([xb[mask], yb[mask], zz])
            segs.append(np.stack([p0, p1], axis=1))

    ka = np.arange(nx + 1)[None, :]
    ra = np.arange(ny + 2)[:, None]
    flat_lines(tp[:, :-1], tp[:, 1:], bp[:, :-1], bp[:, 1:], x0 + ka * cell, x0 + ka * cell, y0 + (ra - 1) * cell, y0 + ra * cell)
    ja = np.arange(ny + 1)[:, None]
    ca = np.arange(nx + 2)[None, :]
    flat_lines(tp[:-1, :], tp[1:, :], bp[:-1, :], bp[1:, :], x0 + (ca - 1) * cell, x0 + ca * cell, y0 + ja * cell, y0 + ja * cell)

    # vertical risers at grid vertices (quadrants TL, TR, BR, BL)
    Qt = [tp[:-1, :-1], tp[:-1, 1:], tp[1:, 1:], tp[1:, :-1]]
    Qb = [bp[:-1, :-1], bp[:-1, 1:], bp[1:, 1:], bp[1:, :-1]]
    Mt = [np.isfinite(q) for q in Qt]
    anym = Mt[0] | Mt[1] | Mt[2] | Mt[3]
    allmat = Mt[0] & Mt[1] & Mt[2] & Mt[3]

    def eq(A, B):
        return (A == B) | (np.isnan(A) & np.isnan(B))

    T0, T1, T2, T3 = Qt
    B0, B1, B2, B3 = Qb
    straight = (eq(T0, T1) & eq(T2, T3) & ~eq(T0, T2) & eq(B0, B1) & eq(B2, B3) & ~eq(B0, B2)) | (
        eq(T0, T3) & eq(T1, T2) & ~eq(T0, T1) & eq(B0, B3) & eq(B1, B2) & ~eq(B0, B1)
    )
    topp = np.stack([np.where(m, np.nan_to_num(q), np.nan) for m, q in zip(Mt, Qt)])
    botq = np.stack([np.where(m, np.nan_to_num(q), np.nan) for m, q in zip(Mt, Qb)])
    zmax = np.fmin.reduce(topp, axis=0)
    zmin = np.fmax.reduce(botq, axis=0)
    ta = np.where(allmat, zmax, -np.inf)
    bb = np.where(allmat, zmin, np.inf)
    hi = anym & ~straight
    lo1 = np.maximum(zmin, ta)
    v1 = hi & (zmax - lo1 > eps)
    hi2 = np.minimum(zmax, bb)
    v2 = hi & (hi2 - zmin > eps)
    merge = v1 & v2 & (lo1 <= hi2 + eps)
    jj, ii = np.nonzero(anym)
    vx = x0 + ii * cell
    vy = y0 + jj * cell
    for mask, za, zb in (
        (merge, zmin, zmax),
        (v1 & ~merge, lo1, zmax),
        (v2 & ~merge, zmin, hi2),
    ):
        if not mask.any():
            continue
        j2, i2 = np.nonzero(mask)
        p0 = np.column_stack([x0 + i2 * cell, y0 + j2 * cell, za[mask]])
        p1 = np.column_stack([x0 + i2 * cell, y0 + j2 * cell, zb[mask]])
        segs.append(np.stack([p0, p1], axis=1))
    return np.concatenate([s for s in segs if len(s)]) if segs else np.zeros((0, 2, 3))


def _prepare(mesh, zmap: ZMap | None = None, tile: float = 3.0) -> dict:
    if mesh is None:
        return {"verts": np.zeros((0, 3)), "tris": np.zeros((0, 3), int), "bucket": np.zeros(0, int), "edges": np.zeros((0, 2, 3))}
    V = np.asarray(mesh.verts, dtype=float).reshape(-1, 3)
    T = np.asarray(mesh.tris, dtype=np.int32).reshape(-1, 3)
    if len(T) == 0:
        return {"verts": V, "tris": T, "bucket": np.zeros(0, int), "edges": np.zeros((0, 2, 3))}
    p0, p1, p2 = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]
    n = np.cross(p1 - p0, p2 - p0)
    ln = np.linalg.norm(n, axis=1)
    n = n / np.maximum(ln, 1e-12)[:, None]
    k = 0.40 + 0.60 * np.abs(n @ _LIGHT)
    bucket = np.clip(np.round((k - 0.40) / 0.60 * (_BUCKETS - 1)), 0, _BUCKETS - 1).astype(int)
    edges = _zmap_edges(zmap) if zmap is not None else _sharp_edges(V, T, n)
    sv, st, parent = _subdivide(V, T, tile)
    return {"verts": sv, "tris": st, "bucket": bucket[parent], "edges": edges}


def _sharp_edges(V: np.ndarray, T: np.ndarray, n: np.ndarray, cos_limit: float = 0.906) -> np.ndarray:
    """Boundary edges, non-manifold edges and creases (normals differ by > ~25 deg).

    Edges are matched by quantized vertex position, so unwelded quads still merge.
    Returns an (M, 2, 3) array of segment endpoints.
    """
    if len(T) == 0:
        return np.zeros((0, 2, 3))
    e = np.vstack([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]])
    face = np.tile(np.arange(len(T), dtype=np.int64), 3)
    q = np.round(V * 1e4).astype(np.int64)
    A, B = q[e[:, 0]], q[e[:, 1]]
    a_first = (A[:, 0] < B[:, 0]) | (
        (A[:, 0] == B[:, 0]) & ((A[:, 1] < B[:, 1]) | ((A[:, 1] == B[:, 1]) & (A[:, 2] < B[:, 2])))
    )
    lo = np.where(a_first[:, None], A, B)
    hi = np.where(a_first[:, None], B, A)
    _, inv, counts = np.unique(np.hstack([lo, hi]), axis=0, return_inverse=True, return_counts=True)
    inv = inv.reshape(-1)
    order = np.argsort(inv, kind="stable")
    invs = inv[order]
    fs = face[order]
    es = e[order]
    _, start, counts = np.unique(invs, return_index=True, return_counts=True)
    sharp = counts != 2
    two = counts == 2
    if two.any():
        s = start[two]
        dots = np.abs(np.einsum("ij,ij->i", n[fs[s]], n[fs[s + 1]]))
        sharp[two] = dots < cos_limit
    sel = es[start[sharp]]
    return np.stack([V[sel[:, 0]], V[sel[:, 1]]], axis=1)


def _palette(rgb, alpha: int = 255) -> list[QColor]:
    out = []
    for i in range(_BUCKETS):
        k = 0.34 + 0.66 * i / (_BUCKETS - 1)
        r, g, b = (min(1.0, c * k) for c in rgb)
        out.append(QColor(int(r * 255), int(g * 255), int(b * 255), alpha))
    return out


def _coarse_zmap(zt: ZMap, target_cells: int = 1400) -> ZMap:
    ny, nx = zt.top.shape
    stride = max(1, int(math.ceil(math.sqrt(ny * nx / float(target_cells)))))
    if stride <= 1:
        return zt
    ny2, nx2 = ny // stride, nx // stride
    if ny2 < 2 or nx2 < 2:
        return zt
    block = zt.top[: ny2 * stride, : nx2 * stride].reshape(ny2, stride, nx2, stride)
    with np.errstate(invalid="ignore"):
        top = np.nanmin(block, axis=(1, 3))
    bot = np.where(np.isfinite(top), 0.0, np.nan)
    return ZMap(zt.x0, zt.y0, zt.cell * stride, top, bot)


class View3D(QWidget):
    measureChanged = Signal(str)

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.StrongFocus)
        self.setMinimumSize(200, 160)
        self.solid: Solid | None = None
        self.mode = "faces"
        self.section_z: float | None = None
        self.measure_on = False
        self.yaw = -35.0
        self.pitch = 28.0
        self._scale = 6.0
        self._pan = [0.0, 0.0]
        self._center = np.zeros(3)
        self._needs_fit = True
        self._drag: tuple[str, QPointF] | None = None
        self._prep = _prepare(None)
        self._prep_part = _prepare(None)
        self._prep_sec = _prepare(None)
        self._sec_loops: list = []
        self._pal_part = _palette(_PART_RGB)
        self._pal_sec = _palette(_PART_RGB)
        self._pal_stock = _palette(_STOCK_RGB)
        self._pal_stock_tr = _palette(_STOCK_RGB, 150)
        self._tp_cut = np.zeros((0, 6))
        self._tp_rap = np.zeros((0, 6))
        self._prog: GProgram | None = None
        self._sim = None
        self._stock_prep: dict | None = None
        self._sim_time = 0.0
        self._last_mesh_build = 0.0
        self._tool: tuple[float, float, float] | None = None
        self._assembly: list = []
        self._sim_idx = 0
        self._sim_frac = 0.0
        self._measure: list[tuple[float, float, float]] = []

    # ------------------------------------------------------------------ data

    def set_solid(self, solid: Solid | None) -> None:
        if self._prog is not None:
            self.clear_program()
        self.solid = solid
        self._measure = []
        self._refresh_solid()
        self._needs_fit = True
        self.fit()

    def _refresh_solid(self) -> None:
        self._sec_loops = []
        self._prep_part = _prepare(None)
        self._prep_sec = _prepare(None)
        if self.solid is None:
            self._prep = self._prep_part
            return
        self._prep_part = _prepare(self.solid.mesh, self.solid.zmap)
        if self.section_z is not None:
            zm = self.solid.zmap.clip_above(self.section_z)
            self._prep_sec = _prepare(mesh_from_zmap(zm), zm)
            self._sec_loops = section_loops(self.solid.zmap, self.section_z)
            self._prep = self._prep_sec
        else:
            self._prep = self._prep_part
        self.update()

    def set_display_mode(self, mode: str) -> None:
        self.mode = mode if mode in ("faces", "edges", "translucent") else "faces"
        self.update()

    def set_section(self, z: float | None) -> None:
        self.section_z = None if z is None else float(z)
        self._refresh_solid()

    def set_measure(self, flag: bool) -> None:
        self.measure_on = bool(flag)
        if not flag:
            self._measure = []
            self.measureChanged.emit("")
        self.update()

    def set_toolpath(self, moves, height: float = 0.0) -> None:
        cut, rap = [], []
        if moves:
            prev = moves[0]
            pz = prev.z + height
            for mv in moves[1:]:
                z = mv.z + height
                if mv.travel:
                    if abs(mv.x - prev.x) + abs(mv.y - prev.y) > 1e-9:
                        rap.append((prev.x, prev.y, pz, mv.x, mv.y, z))
                elif abs(mv.x - prev.x) + abs(mv.y - prev.y) + abs(mv.z - prev.z) > 1e-9:
                    cut.append((prev.x, prev.y, pz, mv.x, mv.y, z))
                prev = mv
                pz = z
        self._tp_cut = np.array(cut, dtype=float) if cut else np.zeros((0, 6))
        self._tp_rap = np.array(rap, dtype=float) if rap else np.zeros((0, 6))
        self.update()

    def set_program(self, prog: GProgram | None, sim=None, height: float = 0.0, assembly=None) -> None:
        if prog is None or sim is None:
            self.clear_program()
            return
        self._prog = prog
        self._sim = sim
        self._height = float(height)
        self._assembly = list(assembly or [])
        self._sim_time = 0.0
        self._last_mesh_build = 0.0
        self._tool = None
        self._stock_prep = None
        self._measure = []
        self.measureChanged.emit("")
        self._needs_fit = True
        self.fit()
        self.set_sim_time(0.0)

    def clear_program(self) -> None:
        self._prog = None
        self._sim = None
        self._stock_prep = None
        self._tool = None
        self._assembly = []
        self._sim_time = 0.0
        self.update()

    def set_sim_time(self, t: float) -> None:
        if self._prog is None or self._sim is None or not self._prog.steps:
            return
        self._sim_time = float(t)
        self._sim.set_time(float(t))
        self._sim_idx, self._sim_frac = locate(self._prog, float(t))
        self._tool = point_on_step(self._prog.steps[self._sim_idx], self._sim_frac)
        now = time.monotonic()
        done = t <= 1e-9 or t >= self._prog.total_time - 1e-9
        if self._stock_prep is None or (now - self._last_mesh_build > 0.1) or done:
            cz = _coarse_zmap(self._sim.current_zmap())
            self._stock_prep = _prepare(mesh_from_zmap(cz), cz)
            self._last_mesh_build = now
        self.update()

    def tool_pos(self) -> tuple[float, float, float] | None:
        if self._tool is None:
            return None
        return (self._tool[0], self._tool[1], self._tool[2] + self._height)

    def _view_zmap(self) -> ZMap | None:
        if self.solid is None:
            return None
        if self.section_z is not None:
            return self.solid.zmap.clip_above(self.section_z)
        return self.solid.zmap

    # ---------------------------------------------------------------- camera

    def _basis(self):
        yaw = math.radians(self.yaw)
        pitch = math.radians(self.pitch)
        cy, sy = math.cos(yaw), math.sin(yaw)
        cp, sp = math.cos(pitch), math.sin(pitch)
        view = np.array([cp * cy, cp * sy, sp])
        right = np.array([-sy, cy, 0.0])
        up = np.array([-sp * cy, -sp * sy, cp])
        return view, right, up

    def _project(self, pts: np.ndarray):
        view, right, up = self._basis()
        rel = np.asarray(pts, dtype=float).reshape(-1, 3) - self._center
        w, h = self.width(), self.height()
        sx = w / 2 + self._pan[0] + (rel @ right) * self._scale
        sy = h / 2 + self._pan[1] - (rel @ up) * self._scale
        depth = rel @ view
        return sx, sy, depth

    def _bbox(self) -> tuple[float, float, float, float, float, float] | None:
        if self._prog is not None and self.solid is not None:
            z0 = self.solid.zmap.zmin()
            z1 = self._sim.stock_top if self._sim is not None else self.solid.zmap.height()
            b = self.solid.zmap.bounds()
            return (b[0], b[1], b[2], b[3], min(z0, 0.0), z1)
        if self.solid is not None and len(self.solid.mesh.tris):
            return self.solid.mesh.bbox()
        return None

    def fit(self) -> None:
        bbox = self._bbox()
        w, h = self.width(), self.height()
        if bbox is None or w < 50 or h < 50:
            self._needs_fit = True
            return
        x0, y0, x1, y1, z0, z1 = bbox
        self._center = np.array([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
        corners = np.array([[x, y, z] for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)])
        view, right, up = self._basis()
        rel = corners - self._center
        rx = rel @ right
        uy = rel @ up
        bw = max(float(rx.max() - rx.min()), 1e-6)
        bh = max(float(uy.max() - uy.min()), 1e-6)
        self._scale = min(w * 0.80 / bw, h * 0.80 / bh)
        self._pan = [
            -float(rx.max() + rx.min()) / 2 * self._scale,
            float(uy.max() + uy.min()) / 2 * self._scale,
        ]
        self._needs_fit = False
        self.update()

    def zoom_by(self, factor: float) -> None:
        self._scale = max(0.2, min(500.0, self._scale * factor))
        self.update()

    # ---------------------------------------------------------------- events

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        if self._needs_fit:
            self.fit()

    def wheelEvent(self, event) -> None:
        delta = event.angleDelta().y()
        if not delta:
            return
        self.zoom_by(1.0015 ** delta)

    def mousePressEvent(self, event) -> None:
        pos = event.position()
        if self.measure_on and event.button() == Qt.LeftButton:
            hit = self._pick(pos.x(), pos.y())
            if hit is not None:
                if len(self._measure) >= 2:
                    self._measure = []
                self._measure.append(hit)
                self._emit_measure()
                self.update()
            return
        if event.button() == Qt.LeftButton and not (event.modifiers() & Qt.ShiftModifier):
            self._drag = ("orbit", pos)
            self.setCursor(Qt.ClosedHandCursor)
        elif event.button() in (Qt.RightButton, Qt.MiddleButton) or (
            event.button() == Qt.LeftButton and (event.modifiers() & Qt.ShiftModifier)
        ):
            self._drag = ("pan", pos)
            self.setCursor(Qt.SizeAllCursor)

    def mouseMoveEvent(self, event) -> None:
        if self._drag is None:
            return
        pos = event.position()
        kind, last = self._drag
        dx = pos.x() - last.x()
        dy = pos.y() - last.y()
        if kind == "orbit":
            self.yaw = (self.yaw - dx * 0.45) % 360.0
            self.pitch = max(-5.0, min(89.0, self.pitch + dy * 0.4))
        else:
            self._pan[0] += dx
            self._pan[1] += dy
        self._drag = (kind, pos)
        self.update()

    def mouseReleaseEvent(self, event) -> None:
        self._drag = None
        self.unsetCursor()

    def mouseDoubleClickEvent(self, event) -> None:
        self.fit()

    def keyPressEvent(self, event) -> None:
        if event.key() == Qt.Key_F:
            self.fit()
        elif event.key() in (Qt.Key_Left, Qt.Key_Right, Qt.Key_Up, Qt.Key_Down):
            step = 4.0
            if event.key() == Qt.Key_Left:
                self.yaw = (self.yaw + step) % 360.0
            elif event.key() == Qt.Key_Right:
                self.yaw = (self.yaw - step) % 360.0
            elif event.key() == Qt.Key_Up:
                self.pitch = min(89.0, self.pitch + step)
            else:
                self.pitch = max(-5.0, self.pitch - step)
            self.update()
        else:
            super().keyPressEvent(event)

    def _emit_measure(self) -> None:
        if len(self._measure) == 2:
            a, b = self._measure
            dx, dy, dz = b[0] - a[0], b[1] - a[1], b[2] - a[2]
            dist = math.sqrt(dx * dx + dy * dy + dz * dz)
            self.measureChanged.emit(f"{dist:.3f}\n{abs(dx):.3f}\n{abs(dy):.3f}\n{abs(dz):.3f}")
        elif len(self._measure) == 1:
            self.measureChanged.emit("1")
        else:
            self.measureChanged.emit("")

    def _pick(self, mx: float, my: float) -> tuple[float, float, float] | None:
        zmap = self._view_zmap()
        if zmap is None:
            return None
        view, right, up = self._basis()
        rx = (mx - self.width() / 2 - self._pan[0]) / self._scale
        ru = -(my - self.height() / 2 - self._pan[1]) / self._scale
        base = self._center + right * rx + up * ru
        diag = math.hypot(zmap.x1 - zmap.x0, zmap.y1 - zmap.y0)
        D = 0.6 * diag + max(zmap.height() - zmap.zmin(), 1.0) + 10.0
        step = max(zmap.cell * 0.4, 0.2)
        n = int(2 * D / step) + 1
        prev = D
        hit_d = None
        for k in range(n + 1):
            d = D - k * step
            p = base + view * d
            top = zmap.cell_top(p[0], p[1])
            if math.isfinite(top) and p[2] <= top + 1e-9:
                hit_d = d
                break
            prev = d
        if hit_d is None:
            return None
        lo, hi = hit_d, prev
        for _ in range(16):
            mid = 0.5 * (lo + hi)
            q = base + view * mid
            t2 = zmap.cell_top(q[0], q[1])
            if math.isfinite(t2) and q[2] <= t2:
                lo = mid
            else:
                hi = mid
        q = base + view * lo
        t2 = zmap.cell_top(q[0], q[1])
        if not math.isfinite(t2):
            return None
        return (float(q[0]), float(q[1]), float(t2))

    # ---------------------------------------------------------------- paint

    def paintEvent(self, event) -> None:
        p = QPainter(self)
        p.fillRect(self.rect(), _BG)
        if self.solid is None:
            p.setPen(QPen(_RAPID, 1.0))
            p.drawText(self.rect(), Qt.AlignCenter, "3D")
            p.end()
            return
        if self._prog is not None and self._stock_prep is not None:
            self._paint_sim(p)
        else:
            self._paint_solid(p)
            self._paint_toolpath(p)
        self._paint_measure(p)
        self._paint_axes(p)
        p.end()

    def _paint_solid(self, p: QPainter) -> None:
        prep = self._prep
        if len(prep["tris"]) == 0:
            return
        if self.mode == "faces":
            self._fill_mesh(p, prep, self._pal_sec if self.section_z is not None else self._pal_part, 255)
            self._edge_mesh(p, prep, _EDGE, 1.0)
        elif self.mode == "translucent":
            self._fill_mesh(p, prep, self._pal_sec if self.section_z is not None else self._pal_part, 130)
            self._edge_mesh(p, prep, _EDGE_LIGHT, 0.8)
        else:
            self._edge_mesh(p, prep, _GOLD, 1.0)
        if self._sec_loops:
            lines: list[QLineF] = []
            for loop in self._sec_loops:
                if len(loop) < 2:
                    continue
                arr = np.column_stack([np.array(loop, dtype=float), np.full(len(loop), self.section_z)])
                lx, ly, _ = self._project(arr)
                lx = lx.tolist()
                ly = ly.tolist()
                for i in range(len(lx) - 1):
                    lines.append(QLineF(lx[i], ly[i], lx[i + 1], ly[i + 1]))
                lines.append(QLineF(lx[-1], ly[-1], lx[0], ly[0]))
            if lines:
                pen = QPen(_CUT, 1.6)
                pen.setCosmetic(True)
                p.setRenderHint(QPainter.Antialiasing, True)
                p.setPen(pen)
                p.drawLines(lines)
                p.setRenderHint(QPainter.Antialiasing, False)

    def _fill_mesh(self, p: QPainter, prep: dict, palette: list[QColor], alpha: int) -> None:
        V = prep["verts"]
        T = prep["tris"]
        sx, sy, depth = self._project(V)
        order = np.argsort(depth[T].mean(axis=1), kind="stable")
        tris = T[order]
        bucket = prep["bucket"][order]
        # inflate each triangle ~0.4 px about its centroid to hide hairline seams
        px = sx[tris]
        py = sy[tris]
        cx = px.mean(axis=1, keepdims=True)
        cy = py.mean(axis=1, keepdims=True)
        dx = px - cx
        dy = py - cy
        r = np.sqrt(dx * dx + dy * dy).max(axis=1, keepdims=True)
        k = 1.0 + 0.4 / np.maximum(r, 0.5)
        px = cx + dx * k
        py = cy + dy * k
        sxl = px.tolist()
        syl = py.tolist()
        w, h = self.width(), self.height()
        p.setRenderHint(QPainter.Antialiasing, False)
        last = -1
        for t in range(len(tris)):
            x0, y0 = sxl[t][0], syl[t][0]
            x1, y1 = sxl[t][1], syl[t][1]
            x2, y2 = sxl[t][2], syl[t][2]
            if (x0 < 0 and x1 < 0 and x2 < 0) or (x0 > w and x1 > w and x2 > w):
                continue
            if (y0 < 0 and y1 < 0 and y2 < 0) or (y0 > h and y1 > h and y2 > h):
                continue
            b = int(bucket[t])
            if b != last:
                col = palette[b]
                p.setPen(QPen(col, 1.0))
                p.setBrush(col)
                last = b
            p.drawPolygon(QPolygonF([QPointF(x0, y0), QPointF(x1, y1), QPointF(x2, y2)]))

    def _edge_mesh(self, p: QPainter, prep: dict, color: QColor, width: float) -> None:
        edges = prep["edges"]
        if len(edges) == 0:
            return
        self._draw_segments(p, edges.reshape(-1, 6), color, width)

    def _draw_segments(self, p: QPainter, segs: np.ndarray, color: QColor, width: float, dash: bool = False) -> None:
        if len(segs) == 0:
            return
        sx, sy, _ = self._project(segs.reshape(-1, 3))
        n = len(segs)
        sxl = sx.tolist()
        syl = sy.tolist()
        lines = [QLineF(sxl[2 * i], syl[2 * i], sxl[2 * i + 1], syl[2 * i + 1]) for i in range(n)]
        pen = QPen(color, width, Qt.DashLine if dash else Qt.SolidLine)
        pen.setCosmetic(True)
        p.setRenderHint(QPainter.Antialiasing, True)
        p.setPen(pen)
        p.drawLines(lines)
        p.setRenderHint(QPainter.Antialiasing, False)

    def _paint_toolpath(self, p: QPainter) -> None:
        if self._sim is None and (len(self._tp_cut) or len(self._tp_rap)):
            self._draw_segments(p, self._tp_rap, _RAPID, 1.0, dash=True)
            self._draw_segments(p, self._tp_cut, _CUT, 1.3)

    def _paint_sim(self, p: QPainter) -> None:
        if self._stock_prep is not None:
            self._fill_mesh(p, self._stock_prep, self._pal_stock, 255)
        prog = self._prog
        if prog is None:
            return
        h = self._height
        H3 = np.array([0.0, 0.0, h])
        idx = self._sim_idx
        frac = self._sim_frac
        cuts_done: list[tuple] = []
        raps_done: list[tuple] = []
        cuts_todo: list[tuple] = []
        raps_todo: list[tuple] = []
        for i, st in enumerate(prog.steps):
            a = np.array([st.x0, st.y0, st.z0]) + H3
            b = np.array([st.x1, st.y1, st.z1]) + H3
            is_cut = st.kind == "cut"
            if i < idx:
                (cuts_done if is_cut else raps_done).append((a, b))
            elif i == idx:
                # split the current step at frac
                end = a + (b - a) * frac
                (cuts_done if is_cut else raps_done).append((a, end))
                if is_cut and frac < 1.0 - 1e-9:
                    cuts_todo.append((end, b))
            elif is_cut:
                cuts_todo.append((a, b))
            elif abs(st.x1 - st.x0) + abs(st.y1 - st.y0) > 1e-9:
                raps_todo.append((a, b))
        if cuts_todo:
            self._draw_segments(p, np.array(cuts_todo, dtype=float), _FUTURE, 1.0)
        if raps_todo:
            self._draw_segments(p, np.array(raps_todo, dtype=float), _FUTURE, 1.0, dash=True)
        if raps_done:
            self._draw_segments(p, np.array(raps_done, dtype=float), _RAPID, 1.0, dash=True)
        if cuts_done:
            self._draw_segments(p, np.array(cuts_done, dtype=float), _CUT, 1.3)
        if self._tool is not None:
            tx, ty, tz = self._tool[0], self._tool[1], self._tool[2] + h
            up_len = max(6.0, 2.0 * getattr(self._sim.cutter, "radius", 1.5) + 3.0)
            if self._assembly:
                up_len = max(up_len, self._assembly[0].bottom)
            pts = np.array([[tx, ty, tz], [tx, ty, tz + up_len]])
            sx, sy, _ = self._project(pts)
            pen = QPen(_TOOL, 1.8)
            pen.setCosmetic(True)
            p.setRenderHint(QPainter.Antialiasing, True)
            p.setPen(pen)
            p.drawLine(QLineF(sx[0], sy[0], sx[1], sy[1]))
            rad = max(2.5, 1.5)
            p.setBrush(_TOOL)
            p.drawEllipse(QPointF(sx[0], sy[0]), rad, rad)
            p.setBrush(Qt.NoBrush)
            self._paint_assembly(p, tx, ty, tz)
            p.setRenderHint(QPainter.Antialiasing, False)

    def _paint_assembly(self, p: QPainter, tx: float, ty: float, tz: float) -> None:
        if not self._assembly:
            return
        fills = {"holder": QColor(176, 170, 160, 96), "shank": QColor(208, 202, 190, 96)}
        edge = QPen(_TOOL, 1.2)
        edge.setCosmetic(True)
        for seg in self._assembly:
            if seg.radius <= 1e-6 or seg.top <= seg.bottom:
                continue
            sx, sy, _ = self._project(np.array([[tx, ty, tz + seg.bottom], [tx, ty, tz + seg.top]]))
            w = max(1.5, seg.radius * self._scale)
            rect = QRectF(sx[0] - w, sy[1], 2.0 * w, sy[0] - sy[1])
            p.setPen(edge)
            p.setBrush(fills.get(seg.part, fills["holder"]))
            p.drawRect(rect)
        p.setBrush(Qt.NoBrush)

    def _paint_measure(self, p: QPainter) -> None:
        if not self._measure:
            return
        pts = np.array(self._measure, dtype=float)
        sx, sy, _ = self._project(pts)
        p.setRenderHint(QPainter.Antialiasing, True)
        pen = QPen(_TOOL, 1.6)
        pen.setCosmetic(True)
        p.setPen(pen)
        p.setBrush(_GOLD)
        for i in range(len(pts)):
            p.drawEllipse(QPointF(sx[i], sy[i]), 4.0, 4.0)
        p.setBrush(Qt.NoBrush)
        if len(pts) == 2:
            p.drawLine(QLineF(sx[0], sy[0], sx[1], sy[1]))
            dx, dy, dz = pts[1] - pts[0]
            dist = math.sqrt(float(dx * dx + dy * dy + dz * dz))
            mx = (sx[0] + sx[1]) / 2 + 8
            my = (sy[0] + sy[1]) / 2 - 8
            p.setPen(QPen(_TOOL, 1.0))
            p.drawText(QPointF(mx, my), f"{dist:.3f} mm")
        p.setRenderHint(QPainter.Antialiasing, False)

    def _paint_axes(self, p: QPainter) -> None:
        view, right, up = self._basis()
        ox, oy = 46.0, self.height() - 46.0
        L = 28.0
        p.setRenderHint(QPainter.Antialiasing, True)
        for axis, col, name in (
            (np.array([1.0, 0.0, 0.0]), _AXES[0], "X"),
            (np.array([0.0, 1.0, 0.0]), _AXES[1], "Y"),
            (np.array([0.0, 0.0, 1.0]), _AXES[2], "Z"),
        ):
            ex = ox + float(axis @ right) * L
            ey = oy - float(axis @ up) * L
            pen = QPen(col, 1.8)
            pen.setCosmetic(True)
            p.setPen(pen)
            p.drawLine(QLineF(ox, oy, ex, ey))
            p.drawText(QPointF(ex + (4 if ex >= ox else -12), ey + (-4 if ey <= oy else 12)), name)
        p.setRenderHint(QPainter.Antialiasing, False)
