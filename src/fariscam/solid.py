"""3D modelling kernel for FarisCAM (Phase 11).

A small, headless 3D CAD core built for 3-axis CNC work:

* ``Sketch``   — 2D closed profiles (rectangle, circle, slot, polygon, DXF loops, offset)
* ``Feature``  — parametric features: extrude, pocket, revolve, pattern, chamfer,
                 fillet, shell, intersect (clip), imported mesh
* ``Model3D``  — ordered feature tree evaluated into a ``Solid`` (``ZMap`` + ``Mesh``)
* ``Mesh``     — triangle mesh with STL / OBJ / STEP (AP214 faceted brep) I/O
* ``ZMap``     — height-field representation used by 3D CAM, simulation and sections

The solid is represented as a top/bottom height field per cell plus a triangle
mesh rebuilt from it, which matches what a 3-axis machine can produce.  All
operations are pure Python + numpy + shapely and can be tested headlessly.
"""

from __future__ import annotations

import copy
import math
import re
import struct
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

Point = tuple[float, float]
Point3 = tuple[float, float, float]

FEATURE_KINDS = (
    "extrude",
    "pocket",
    "revolve",
    "pattern",
    "chamfer",
    "fillet",
    "shell",
    "intersect",
    "mesh",
)

_EMPTY = -1e9  # sentinel "no material" value used inside numpy height fields


# --------------------------------------------------------------------------- helpers


def _signed_area(pts: list[Point]) -> float:
    n = len(pts)
    a = 0.0
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        a += x0 * y1 - x1 * y0
    return a / 2.0


def _polys_of(geom) -> list:
    if geom is None or geom.is_empty:
        return []
    if geom.geom_type == "Polygon":
        return [geom]
    if geom.geom_type in ("MultiPolygon", "GeometryCollection"):
        out = []
        for g in geom.geoms:
            out.extend(_polys_of(g))
        return out
    return []


def _geom_to_polygons(geom) -> list[list[list[Point]]]:
    out: list[list[list[Point]]] = []
    for g in _polys_of(geom):
        if g.is_empty or g.area <= 1e-12:
            continue
        rings: list[list[Point]] = []
        for ring in [g.exterior, *g.interiors]:
            pts = [(float(x), float(y)) for x, y in ring.coords]
            if len(pts) > 1 and abs(pts[0][0] - pts[-1][0]) < 1e-9 and abs(pts[0][1] - pts[-1][1]) < 1e-9:
                pts.pop()
            if len(pts) >= 3:
                rings.append(pts)
        if rings:
            out.append(rings)
    return out


# --------------------------------------------------------------------------- Sketch


@dataclass
class Sketch:
    """2D closed region: a list of polygons, each a list of rings (outer + holes)."""

    polygons: list[list[list[Point]]] = field(default_factory=list)

    @classmethod
    def rect(cls, w: float, h: float, cx: float = 0.0, cy: float = 0.0) -> "Sketch":
        w = max(float(w), 1e-6)
        h = max(float(h), 1e-6)
        x0, x1 = cx - w / 2.0, cx + w / 2.0
        y0, y1 = cy - h / 2.0, cy + h / 2.0
        return cls([[[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]]])

    @classmethod
    def circle(cls, r: float, cx: float = 0.0, cy: float = 0.0, seg: int = 64) -> "Sketch":
        r = max(float(r), 1e-6)
        seg = max(8, int(seg))
        pts = [
            (cx + r * math.cos(2 * math.pi * i / seg), cy + r * math.sin(2 * math.pi * i / seg))
            for i in range(seg)
        ]
        return cls([[[(float(x), float(y)) for x, y in pts]]])

    @classmethod
    def slot(cls, length: float, width: float, cx: float = 0.0, cy: float = 0.0, angle: float = 0.0) -> "Sketch":
        length = max(float(length), 1e-6)
        width = max(float(width), 1e-6)
        r = width / 2.0
        if length <= width + 1e-9:
            return cls.circle(r, cx, cy)
        seg = 16
        half = math.pi / 2.0
        right = [
            (length - r + r * math.cos(-half + math.pi * i / seg), r * math.sin(-half + math.pi * i / seg))
            for i in range(seg + 1)
        ]
        left = [
            (r + r * math.cos(half + math.pi * i / seg), r * math.sin(half + math.pi * i / seg))
            for i in range(seg + 1)
        ]
        pts = right + left
        a = math.radians(angle)
        ca, sa = math.cos(a), math.sin(a)
        out = []
        for x, y in pts:
            x -= length / 2.0
            out.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
        if abs(out[0][0] - out[-1][0]) < 1e-9 and abs(out[0][1] - out[-1][1]) < 1e-9:
            out.pop()
        return cls([[[(float(x), float(y)) for x, y in out]]])

    @classmethod
    def polygon(cls, sides: int, r: float, cx: float = 0.0, cy: float = 0.0, angle: float = 0.0) -> "Sketch":
        n = max(3, int(sides))
        r = max(float(r), 1e-6)
        pts = []
        for k in range(n):
            a = math.radians(angle + 360.0 * k / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        return cls([[[(float(x), float(y)) for x, y in pts]]])

    @classmethod
    def from_geom(cls, geom) -> "Sketch":
        return cls(_geom_to_polygons(geom))

    @classmethod
    def from_loops(cls, loops) -> "Sketch":
        from shapely.geometry import Polygon

        geom = None
        for loop in loops:
            if not getattr(loop, "closed", False) or len(loop.points) < 3:
                continue
            poly = Polygon(loop.points)
            if not poly.is_valid:
                poly = poly.buffer(0)
            if poly.is_empty:
                continue
            geom = poly if geom is None else geom.symmetric_difference(poly)
        return cls.from_geom(geom)

    def to_dict(self) -> list:
        return [
            [[[float(x), float(y)] for x, y in ring] for ring in poly]
            for poly in self.polygons
        ]

    @classmethod
    def from_dict(cls, data) -> "Sketch":
        polys = []
        for poly in data or []:
            rings = []
            for ring in poly or []:
                pts = [(float(p[0]), float(p[1])) for p in ring if len(p) >= 2]
                if len(pts) >= 3:
                    rings.append(pts)
            if rings:
                polys.append(rings)
        return cls(polys)

    def shapely(self):
        from shapely.geometry import Polygon
        from shapely.ops import unary_union

        polys = []
        for poly_rings in self.polygons:
            if not poly_rings or len(poly_rings[0]) < 3:
                continue
            p = Polygon(poly_rings[0], poly_rings[1:])
            if not p.is_valid:
                p = p.buffer(0)
            if not p.is_empty:
                polys.extend(_polys_of(p))
        if not polys:
            return Polygon()
        union = unary_union(polys)
        return union

    def area(self) -> float:
        return float(self.shapely().area)

    def bbox(self) -> tuple[float, float, float, float] | None:
        xs = [p[0] for poly in self.polygons for ring in poly for p in ring]
        ys = [p[1] for poly in self.polygons for ring in poly for p in ring]
        if not xs:
            return None
        return (min(xs), min(ys), max(xs), max(ys))

    def offset(self, d: float) -> "Sketch":
        return Sketch.from_geom(self.shapely().buffer(float(d), quad_segs=8))

    def transformed(self, dx: float = 0.0, dy: float = 0.0, angle: float = 0.0, cx: float = 0.0, cy: float = 0.0) -> "Sketch":
        a = math.radians(angle)
        ca, sa = math.cos(a), math.sin(a)
        polys = []
        for poly_rings in self.polygons:
            rings = []
            for ring in poly_rings:
                pts = []
                for x, y in ring:
                    rx = cx + (x - cx) * ca - (y - cy) * sa
                    ry = cy + (x - cx) * sa + (y - cy) * ca
                    pts.append((rx + dx, ry + dy))
                rings.append(pts)
            polys.append(rings)
        return Sketch(polys)

    def translated(self, dx: float, dy: float) -> "Sketch":
        return self.transformed(dx=dx, dy=dy)

    def rotated(self, angle: float, cx: float = 0.0, cy: float = 0.0) -> "Sketch":
        return self.transformed(angle=angle, cx=cx, cy=cy)


# --------------------------------------------------------------------------- Mesh


@dataclass
class Mesh:
    verts: np.ndarray = field(default_factory=lambda: np.zeros((0, 3), dtype=np.float64))
    tris: np.ndarray = field(default_factory=lambda: np.zeros((0, 3), dtype=np.int32))

    def copy(self) -> "Mesh":
        return Mesh(self.verts.copy(), self.tris.copy())

    def bbox(self) -> tuple[float, float, float, float, float, float]:
        if len(self.verts) == 0:
            return (0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
        lo = self.verts.min(axis=0)
        hi = self.verts.max(axis=0)
        return (float(lo[0]), float(lo[1]), float(hi[0]), float(hi[1]), float(lo[2]), float(hi[2]))

    def volume(self) -> float:
        if len(self.tris) == 0:
            return 0.0
        v0 = self.verts[self.tris[:, 0]]
        v1 = self.verts[self.tris[:, 1]]
        v2 = self.verts[self.tris[:, 2]]
        return float(np.sum(np.einsum("ij,ij->i", v0, np.cross(v1, v2))) / 6.0)

    def area(self) -> float:
        if len(self.tris) == 0:
            return 0.0
        v0 = self.verts[self.tris[:, 0]]
        v1 = self.verts[self.tris[:, 1]]
        v2 = self.verts[self.tris[:, 2]]
        return float(np.linalg.norm(np.cross(v1 - v0, v2 - v0), axis=1).sum() / 2.0)

    def is_watertight(self) -> bool:
        """True when every directed triangle edge has exactly one opposite twin."""
        if len(self.tris) == 0:
            return False
        v = self.verts[self.tris]  # (m, 3, 3)
        keys = np.round(v.reshape(-1, 3) * 1e5).astype(np.int64)
        _uniq, inv = np.unique(keys, axis=0, return_inverse=True)
        idx = inv.reshape(-1, 3)
        counts: dict[tuple[int, int], int] = defaultdict(int)
        for tri in idx.tolist():
            if tri[0] == tri[1] or tri[1] == tri[2] or tri[0] == tri[2]:
                return False
            for a, b in ((tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])):
                counts[(a, b)] += 1
        for (a, b), n in counts.items():
            if n != 1 or counts.get((b, a), 0) != 1:
                return False
        return True


def mesh_from_zmap(zmap: "ZMap", greedy: bool = True) -> Mesh:
    """Build a triangle mesh from a height field (greedy-merged top/bottom quads)."""
    top, bot = zmap.top, zmap.bot
    ny, nx = top.shape
    cell = zmap.cell
    x0, y0 = zmap.x0, zmap.y0
    mat = np.isfinite(top)
    verts: list[Point3] = []
    tris: list[tuple[int, int, int]] = []

    def add_quad(p0, p1, p2, p3) -> None:
        i = len(verts)
        verts.extend([p0, p1, p2, p3])
        tris.append((i, i + 1, i + 2))
        tris.append((i, i + 2, i + 3))

    def emit_faces(arr: np.ndarray, up: bool) -> None:
        finite = np.isfinite(arr)
        if not greedy:
            for j in range(ny):
                for i in range(nx):
                    if not finite[j, i]:
                        continue
                    h = float(arr[j, i])
                    xa, xb = x0 + i * cell, x0 + (i + 1) * cell
                    ya, yb = y0 + j * cell, y0 + (j + 1) * cell
                    if up:
                        add_quad((xa, ya, h), (xb, ya, h), (xb, yb, h), (xa, yb, h))
                    else:
                        add_quad((xa, ya, h), (xa, yb, h), (xb, yb, h), (xb, ya, h))
            return
        visited = np.zeros(arr.shape, dtype=bool)
        for j in range(ny):
            i = 0
            while i < nx:
                if visited[j, i] or not finite[j, i]:
                    i += 1
                    continue
                h = float(arr[j, i])
                w = 1
                while (
                    i + w < nx
                    and not visited[j, i + w]
                    and finite[j, i + w]
                    and abs(float(arr[j, i + w]) - h) <= 1e-9
                ):
                    w += 1
                d = 1
                while j + d < ny:
                    if visited[j + d, i : i + w].any():
                        break
                    seg = arr[j + d, i : i + w]
                    if not finite[j + d, i : i + w].all() or float(np.abs(seg - h).max()) > 1e-9:
                        break
                    d += 1
                visited[j : j + d, i : i + w] = True
                xa, xb = x0 + i * cell, x0 + (i + w) * cell
                ya, yb = y0 + j * cell, y0 + (j + d) * cell
                if up:
                    add_quad((xa, ya, h), (xb, ya, h), (xb, yb, h), (xa, yb, h))
                else:
                    add_quad((xa, ya, h), (xa, yb, h), (xb, yb, h), (xb, ya, h))
                i += w

    emit_faces(top, True)
    emit_faces(bot, False)

    eps = 1e-9
    for j in range(ny):
        for i in range(nx):
            if not mat[j, i]:
                continue
            t, b = float(top[j, i]), float(bot[j, i])
            xa, xb = x0 + i * cell, x0 + (i + 1) * cell
            ya, yb = y0 + j * cell, y0 + (j + 1) * cell
            for di, dj, axis, sign in ((1, 0, "x", 1), (-1, 0, "x", -1), (0, 1, "y", 1), (0, -1, "y", -1)):
                jj, ii = j + dj, i + di
                if 0 <= jj < ny and 0 <= ii < nx and mat[jj, ii]:
                    nt, nb = float(top[jj, ii]), float(bot[jj, ii])
                    spans = []
                    if nt < t - eps:
                        spans.append((nt, t))
                    if nb > b + eps:
                        spans.append((b, nb))
                else:
                    spans = [(b, t)]
                for lo, hi in spans:
                    if hi - lo <= eps:
                        continue
                    if axis == "x":
                        x = xb if sign > 0 else xa
                        if sign > 0:
                            add_quad((x, ya, lo), (x, yb, lo), (x, yb, hi), (x, ya, hi))
                        else:
                            add_quad((x, ya, lo), (x, ya, hi), (x, yb, hi), (x, yb, lo))
                    else:
                        y = yb if sign > 0 else ya
                        if sign > 0:
                            add_quad((xa, y, lo), (xa, y, hi), (xb, y, hi), (xb, y, lo))
                        else:
                            add_quad((xa, y, lo), (xb, y, lo), (xb, y, hi), (xa, y, hi))
    return Mesh(
        np.array(verts, dtype=np.float64).reshape(-1, 3),
        np.array(tris, dtype=np.int32).reshape(-1, 3),
    )


def _raster_mesh(mesh: Mesh, X: np.ndarray, Y: np.ndarray, cell: float) -> tuple[np.ndarray, np.ndarray]:
    """Project mesh triangles onto the grid (cell centres X, Y): (top, bot) arrays."""
    ny, nx = X.shape
    top = np.full((ny, nx), -np.inf)
    bot = np.full((ny, nx), np.inf)
    if len(mesh.tris) == 0:
        return np.full((ny, nx), np.nan), np.full((ny, nx), np.nan)
    cx = X[0, :]
    cy = Y[:, 0]
    gx0 = float(cx[0]) - cell / 2.0
    gy0 = float(cy[0]) - cell / 2.0
    V = mesh.verts
    T = mesh.tris
    for tri in T:
        a, b, c = V[tri[0]], V[tri[1]], V[tri[2]]
        xmin = min(a[0], b[0], c[0])
        xmax = max(a[0], b[0], c[0])
        ymin = min(a[1], b[1], c[1])
        ymax = max(a[1], b[1], c[1])
        i0 = max(0, int(math.floor((xmin - gx0) / cell)) - 1)
        i1 = min(nx - 1, int(math.ceil((xmax - gx0) / cell)) + 1)
        j0 = max(0, int(math.floor((ymin - gy0) / cell)) - 1)
        j1 = min(ny - 1, int(math.ceil((ymax - gy0) / cell)) + 1)
        if i0 > i1 or j0 > j1:
            continue
        den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        if abs(den) < 1e-12:
            continue
        gx = cx[i0 : i1 + 1][None, :]
        gy = cy[j0 : j1 + 1][:, None]
        w0 = ((b[1] - c[1]) * (gx - c[0]) + (c[0] - b[0]) * (gy - c[1])) / den
        w1 = ((c[1] - a[1]) * (gx - c[0]) + (a[0] - c[0]) * (gy - c[1])) / den
        w2 = 1.0 - w0 - w1
        inside = (w0 >= -1e-9) & (w1 >= -1e-9) & (w2 >= -1e-9)
        if not inside.any():
            continue
        z = w0 * a[2] + w1 * b[2] + w2 * c[2]
        sub_t = top[j0 : j1 + 1, i0 : i1 + 1]
        sub_b = bot[j0 : j1 + 1, i0 : i1 + 1]
        sub_t[inside] = np.maximum(sub_t[inside], z[inside])
        sub_b[inside] = np.minimum(sub_b[inside], z[inside])
    top[~np.isfinite(top)] = np.nan
    bot[~np.isfinite(bot)] = np.nan
    return top, bot


# --------------------------------------------------------------------------- ZMap / Solid


def sample_field(
    field_arr: np.ndarray,
    x0: float,
    y0: float,
    cell: float,
    xs,
    ys,
    fill: float = -1e9,
) -> np.ndarray:
    """Bilinear sample of a (ny, nx) grid at model coordinates xs, ys."""
    arr = np.asarray(field_arr, dtype=float)
    ny, nx = arr.shape
    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    fx = (xs - x0) / cell - 0.5
    fy = (ys - y0) / cell - 0.5
    ix = np.floor(fx).astype(int)
    iy = np.floor(fy).astype(int)
    tx = fx - ix
    ty = fy - iy

    def grab(j, i):
        valid = (i >= 0) & (i < nx) & (j >= 0) & (j < ny)
        out = np.full(np.broadcast(i, j).shape, fill, dtype=float)
        ic = np.clip(i, 0, nx - 1)
        jc = np.clip(j, 0, ny - 1)
        vals = arr[jc, ic]
        out[valid] = vals[valid]
        return out

    a = grab(iy, ix)
    b = grab(iy, ix + 1)
    c = grab(iy + 1, ix + 1)
    d = grab(iy + 1, ix)
    res = (a * (1 - tx) + b * tx) * (1 - ty) + (d * (1 - tx) + c * tx) * ty
    inside = (fx >= -0.5) & (fx <= nx - 0.5) & (fy >= -0.5) & (fy <= ny - 0.5)
    return np.where(inside, res, fill)


@dataclass
class ZMap:
    """Height field: top / bottom Z per cell (nan = no material)."""

    x0: float
    y0: float
    cell: float
    top: np.ndarray
    bot: np.ndarray

    @property
    def nx(self) -> int:
        return int(self.top.shape[1])

    @property
    def ny(self) -> int:
        return int(self.top.shape[0])

    @property
    def x1(self) -> float:
        return self.x0 + self.nx * self.cell

    @property
    def y1(self) -> float:
        return self.y0 + self.ny * self.cell

    def copy(self) -> "ZMap":
        return ZMap(self.x0, self.y0, self.cell, self.top.copy(), self.bot.copy())

    def bounds(self) -> tuple[float, float, float, float]:
        return (self.x0, self.y0, self.x1, self.y1)

    def height(self) -> float:
        finite = self.top[np.isfinite(self.top)]
        return float(finite.max()) if finite.size else 0.0

    def zmin(self) -> float:
        finite = self.bot[np.isfinite(self.bot)]
        return float(finite.min()) if finite.size else 0.0

    def volume(self) -> float:
        m = np.isfinite(self.top)
        if not m.any():
            return 0.0
        return float(np.sum(self.top[m] - self.bot[m]) * self.cell * self.cell)

    def grid(self) -> tuple[np.ndarray, np.ndarray]:
        xs = self.x0 + (np.arange(self.nx) + 0.5) * self.cell
        ys = self.y0 + (np.arange(self.ny) + 0.5) * self.cell
        return np.meshgrid(xs, ys)

    def clip_above(self, z: float) -> "ZMap":
        z = float(z)
        top = np.minimum(self.top, z)
        bot = np.minimum(self.bot, z)
        gone = ~np.isfinite(top) | (bot >= z - 1e-9)
        top[gone] = np.nan
        bot[gone] = np.nan
        return ZMap(self.x0, self.y0, self.cell, top, bot)

    def to_mesh(self, greedy: bool = True) -> Mesh:
        return mesh_from_zmap(self, greedy=greedy)

    def sample_top(self, xs, ys) -> np.ndarray:
        arr = np.where(np.isfinite(self.top), self.top, _EMPTY)
        return sample_field(arr, self.x0, self.y0, self.cell, xs, ys, fill=_EMPTY)

    def cell_top(self, x: float, y: float) -> float:
        i = int(math.floor((x - self.x0) / self.cell))
        j = int(math.floor((y - self.y0) / self.cell))
        if 0 <= i < self.nx and 0 <= j < self.ny:
            return float(self.top[j, i])
        return float("nan")

    @classmethod
    def from_mesh(cls, mesh: Mesh, cell: float = 0.5, margin: int = 1) -> "ZMap":
        b = mesh.bbox()
        cell = max(float(cell), 0.05)
        x0 = b[0] - margin * cell
        y0 = b[1] - margin * cell
        nx = int(math.ceil((b[2] - b[0]) / cell)) + 2 * margin
        ny = int(math.ceil((b[3] - b[1]) / cell)) + 2 * margin
        xs = x0 + (np.arange(nx) + 0.5) * cell
        ys = y0 + (np.arange(ny) + 0.5) * cell
        X, Y = np.meshgrid(xs, ys)
        top, bot = _raster_mesh(mesh, X, Y, cell)
        return cls(x0, y0, cell, top, bot)


@dataclass
class Solid:
    zmap: ZMap
    mesh: Mesh

    def bbox(self) -> tuple[float, float, float, float, float, float]:
        return self.mesh.bbox()

    def volume(self) -> float:
        return self.zmap.volume()

    def height(self) -> float:
        return self.zmap.height()


# --------------------------------------------------------------------------- contouring


def contour_loops(field_arr, x0: float, y0: float, cell: float, level: float) -> list[list[Point]]:
    """Marching squares: closed iso-contours of a height field at ``level``.

    Loops are oriented CCW around regions above the level (holes CW).
    """
    F = np.asarray(field_arr, dtype=float)
    if F.ndim != 2 or F.size == 0:
        return []
    F = np.where(np.isnan(F), _EMPTY, F)
    ny, nx = F.shape
    P = np.full((ny + 2, nx + 2), _EMPTY)
    P[1:-1, 1:-1] = F
    above = P > level
    bits = (
        above[:-1, :-1].astype(np.int8)
        + above[:-1, 1:].astype(np.int8) * 2
        + above[1:, 1:].astype(np.int8) * 4
        + above[1:, :-1].astype(np.int8) * 8
    )
    ys, xs = np.nonzero((bits > 0) & (bits < 15))
    if len(xs) == 0:
        return []
    segs: list[tuple[Point, Point]] = []

    def e0(a, b, j, i):
        t = 0.5 if abs(b - a) < 1e-12 else (level - a) / (b - a)
        t = min(max(t, 0.0), 1.0)
        return (x0 + (i + t - 0.5) * cell, y0 + (j - 0.5) * cell)

    def e1(b, c, j, i):
        t = 0.5 if abs(c - b) < 1e-12 else (level - b) / (c - b)
        t = min(max(t, 0.0), 1.0)
        return (x0 + (i + 0.5) * cell, y0 + (j + t - 0.5) * cell)

    def e2(c, d, j, i):
        t = 0.5 if abs(d - c) < 1e-12 else (level - c) / (d - c)
        t = min(max(t, 0.0), 1.0)
        return (x0 + (i + 0.5 - t) * cell, y0 + (j + 0.5) * cell)

    def e3(d, a, j, i):
        t = 0.5 if abs(a - d) < 1e-12 else (level - d) / (a - d)
        t = min(max(t, 0.0), 1.0)
        return (x0 + (i - 0.5) * cell, y0 + (j + 0.5 - t) * cell)

    table = {
        1: ((0, 3),),
        2: ((0, 1),),
        3: ((1, 3),),
        4: ((1, 2),),
        6: ((0, 2),),
        7: ((2, 3),),
        8: ((2, 3),),
        9: ((0, 2),),
        11: ((1, 2),),
        12: ((1, 3),),
        13: ((0, 1),),
        14: ((0, 3),),
    }
    def bil(tx: float, ty: float, a: float, b: float, c: float, d: float) -> float:
        return a * (1.0 - tx) * (1.0 - ty) + b * tx * (1.0 - ty) + c * tx * ty + d * (1.0 - tx) * ty

    def refine(pa: Point, pb: Point, a: float, b: float, c: float, d: float, j: int, i: int) -> Point:
        # Newton step onto the bilinear level set: the linear edge crossing is a
        # chord of a hyperbola in corner cells; one or two steps pull it close.
        if min(a, b, c, d) < -1e8:
            return ((pa[0] + pb[0]) * 0.5, (pa[1] + pb[1]) * 0.5)
        ox = x0 + (i - 0.5) * cell
        oy = y0 + (j - 0.5) * cell
        tx = ((pa[0] + pb[0]) * 0.5 - ox) / cell
        ty = ((pa[1] + pb[1]) * 0.5 - oy) / cell
        best = (abs(bil(tx, ty, a, b, c, d) - level), tx, ty, 0.0)
        for _ in range(4):
            f = bil(tx, ty, a, b, c, d) - level
            gx = (b - a) * (1.0 - ty) + (c - d) * ty
            gy = (d - a) * (1.0 - tx) + (c - b) * tx
            g2 = gx * gx + gy * gy
            if g2 < 1e-18:
                break
            step = min(max(f / g2, -0.5), 0.5)
            tx = min(max(tx - step * gx, 0.0005), 0.9995)
            ty = min(max(ty - step * gy, 0.0005), 0.9995)
            r = abs(bil(tx, ty, a, b, c, d) - level)
            if r < best[0]:
                best = (r, tx, ty, 0.0)
            if r < 1e-6:
                break
        return (ox + best[1] * cell, oy + best[2] * cell)

    for j, i in zip(ys.tolist(), xs.tolist()):
        a = float(P[j, i])
        b = float(P[j, i + 1])
        c = float(P[j + 1, i + 1])
        d = float(P[j + 1, i])
        code = int(bits[j, i])
        if code == 5:
            center = (a + b + c + d) / 4.0
            pairs = ((0, 1), (2, 3)) if center > level else ((0, 3), (1, 2))
        elif code == 10:
            center = (a + b + c + d) / 4.0
            pairs = ((0, 3), (1, 2)) if center > level else ((0, 1), (2, 3))
        else:
            pairs = table.get(code, ())
        if not pairs:
            continue
        pts = [None, None, None, None]
        for e0i, e1i in pairs:
            for k in (e0i, e1i):
                if pts[k] is None:
                    if k == 0:
                        pts[k] = e0(a, b, j, i)
                    elif k == 1:
                        pts[k] = e1(b, c, j, i)
                    elif k == 2:
                        pts[k] = e2(c, d, j, i)
                    else:
                        pts[k] = e3(d, a, j, i)
            pa, pb = pts[e0i], pts[e1i]
            pm = refine(pa, pb, a, b, c, d, j, i)
            pm1 = refine(pa, pm, a, b, c, d, j, i)
            pm2 = refine(pm, pb, a, b, c, d, j, i)
            segs.append((pa, pm1))
            segs.append((pm1, pm))
            segs.append((pm, pm2))
            segs.append((pm2, pb))
    if not segs:
        return []

    def key(p: Point) -> tuple[float, float]:
        return (round(p[0], 5), round(p[1], 5))

    adj: dict[tuple[float, float], list[tuple[int, Point, tuple[float, float]]]] = defaultdict(list)
    for idx, (pa, pb) in enumerate(segs):
        adj[key(pa)].append((idx, pb, key(pb)))
        adj[key(pb)].append((idx, pa, key(pa)))
    used = [False] * len(segs)
    loops: list[list[Point]] = []
    for start in range(len(segs)):
        if used[start]:
            continue
        used[start] = True
        pa, pb = segs[start]
        loop = [pa, pb]
        start_k = key(pa)
        cur = key(pb)
        guard = 0
        while cur != start_k and guard < 200000:
            guard += 1
            nxt = None
            for idx, other, okey in adj[cur]:
                if not used[idx]:
                    nxt = (idx, other, okey)
                    break
            if nxt is None:
                break
            used[nxt[0]] = True
            loop.append(nxt[1])
            cur = nxt[2]
        if len(loop) >= 3:
            if key(loop[0]) == key(loop[-1]):
                loop.pop()
            if len(loop) >= 3:
                loops.append(loop)

    from shapely.geometry import Point as SPoint, Polygon

    polys = []
    for loop in loops:
        try:
            g = Polygon(loop)
            if not g.is_valid:
                g = g.buffer(0)
        except Exception:
            g = Polygon()
        polys.append(g)
    out: list[list[Point]] = []
    for i, loop in enumerate(loops):
        depth = 0
        probe = SPoint(loop[0])
        for j, g in enumerate(polys):
            if i != j and not g.is_empty and g.area > 1e-12 and g.contains(probe):
                depth += 1
        want_ccw = depth % 2 == 0
        if (_signed_area(loop) > 0) != want_ccw:
            loop = loop[::-1]
        out.append(loop)
    return out


def section_loops(zmap: ZMap, z: float) -> list[list[Point]]:
    field_arr = np.where(np.isfinite(zmap.top), zmap.top, _EMPTY)
    return contour_loops(field_arr, zmap.x0, zmap.y0, zmap.cell, float(z))


def write_section_dxf(zmap: ZMap, z: float, path: str | Path) -> int:
    import ezdxf

    loops = section_loops(zmap, z)
    doc = ezdxf.new("R2010")
    msp = doc.modelspace()
    n = 0
    for loop in loops:
        if len(loop) >= 3:
            msp.add_lwpolyline([(float(x), float(y)) for x, y in loop], close=True, dxfattribs={"layer": "SECTION"})
            n += 1
    doc.saveas(str(path))
    return n


# --------------------------------------------------------------------------- features


@dataclass
class Feature:
    kind: str = "extrude"
    name: str = ""
    sketch: Sketch | None = None
    z0: float = 0.0
    height: float = 3.0
    depth: float = 2.0
    through: bool = False
    profile: list[Point] = field(default_factory=list)
    center: Point = (0.0, 0.0)
    size: float = 0.5
    thickness: float = 1.0
    count: int = 2
    dx: float = 0.0
    dy: float = 0.0
    circular: bool = False
    child: "Feature | None" = None
    mesh: Mesh | None = None
    mesh_path: str = ""
    enabled: bool = True

    def to_dict(self) -> dict:
        d = {
            "kind": self.kind,
            "name": self.name,
            "sketch": self.sketch.to_dict() if self.sketch is not None else None,
            "z0": self.z0,
            "height": self.height,
            "depth": self.depth,
            "through": self.through,
            "profile": [[float(x), float(y)] for x, y in self.profile],
            "center": [float(self.center[0]), float(self.center[1])],
            "size": self.size,
            "thickness": self.thickness,
            "count": self.count,
            "dx": self.dx,
            "dy": self.dy,
            "circular": self.circular,
            "child": self.child.to_dict() if self.child is not None else None,
            "mesh_path": self.mesh_path,
            "enabled": self.enabled,
        }
        return d

    @classmethod
    def from_dict(cls, data: dict) -> "Feature":
        data = data if isinstance(data, dict) else {}
        kind = str(data.get("kind", "extrude"))
        if kind not in FEATURE_KINDS:
            kind = "extrude"
        sk = data.get("sketch")
        child = data.get("child")
        prof = []
        for p in data.get("profile") or []:
            try:
                prof.append((float(p[0]), float(p[1])))
            except (TypeError, ValueError, IndexError):
                continue
        center = data.get("center") or [0.0, 0.0]
        try:
            c = (float(center[0]), float(center[1]))
        except (TypeError, ValueError, IndexError):
            c = (0.0, 0.0)
        f = cls(
            kind=kind,
            name=str(data.get("name", "")),
            sketch=Sketch.from_dict(sk) if sk else None,
            z0=float(data.get("z0", 0.0)),
            height=float(data.get("height", 3.0)),
            depth=float(data.get("depth", 2.0)),
            through=bool(data.get("through", False)),
            profile=prof,
            center=c,
            size=float(data.get("size", 0.5)),
            thickness=float(data.get("thickness", 1.0)),
            count=int(data.get("count", 2)),
            dx=float(data.get("dx", 0.0)),
            dy=float(data.get("dy", 0.0)),
            circular=bool(data.get("circular", False)),
            child=cls.from_dict(child) if isinstance(child, dict) else None,
            mesh_path=str(data.get("mesh_path", "")),
            enabled=bool(data.get("enabled", True)),
        )
        return f


def revolve_profile(kind: str, radius: float, height: float) -> list[Point]:
    """Closed (r, z) outline for a lathe feature built around the Z axis."""
    r = max(float(radius), 1e-6)
    h = max(float(height), 1e-6)
    if kind == "cone":
        return [(0.0, 0.0), (r, 0.0), (0.0, h)]
    if kind == "cylinder":
        return [(0.0, 0.0), (r, 0.0), (r, h), (0.0, h)]
    if kind == "taper":
        return [(0.0, 0.0), (r, 0.0), (r * 0.5, h), (0.0, h)]
    # dome (quarter ellipse)
    pts: list[Point] = [(0.0, 0.0), (r, 0.0)]
    seg = 16
    for k in range(1, seg + 1):
        a = (math.pi / 2.0) * k / seg
        pts.append((r * math.cos(a), h * math.sin(a)))
    return pts


def _transform_feature(f: Feature, dx: float = 0.0, dy: float = 0.0, rotate: tuple[float, float, float] | None = None) -> Feature:
    g = copy.copy(f)
    if f.sketch is not None:
        sk = f.sketch
        if rotate is not None:
            sk = sk.rotated(rotate[0], rotate[1], rotate[2])
        if dx != 0.0 or dy != 0.0:
            sk = sk.translated(dx, dy)
        g.sketch = sk
    if f.kind == "revolve":
        cx, cy = f.center
        if rotate is not None:
            ang = math.radians(rotate[0])
            ox, oy = rotate[1], rotate[2]
            rx = ox + (cx - ox) * math.cos(ang) - (cy - oy) * math.sin(ang)
            ry = oy + (cx - ox) * math.sin(ang) + (cy - oy) * math.cos(ang)
            cx, cy = rx, ry
        g.center = (cx + dx, cy + dy)
        g.profile = list(f.profile)
    if f.kind == "pattern" and f.child is not None:
        g.child = _transform_feature(f.child, dx=dx, dy=dy, rotate=rotate)
    return g


def _feature_bbox(f: Feature) -> tuple[float, float, float, float, float | None, float | None] | None:
    if f.kind == "extrude" and f.sketch is not None:
        bb = f.sketch.bbox()
        if bb is None:
            return None
        z1 = f.z0 + f.height
        return (bb[0], bb[1], bb[2], bb[3], min(f.z0, z1), max(f.z0, z1))
    if f.kind in ("pocket", "intersect") and f.sketch is not None:
        bb = f.sketch.bbox()
        if bb is None:
            return None
        return (bb[0], bb[1], bb[2], bb[3], None, None)
    if f.kind == "revolve" and len(f.profile) >= 3:
        rs = [p[0] for p in f.profile]
        zs = [p[1] for p in f.profile]
        rmax = max(max(rs), 0.0)
        cx, cy = f.center
        return (cx - rmax, cy - rmax, cx + rmax, cy + rmax, min(zs), max(zs))
    if f.kind == "mesh" and f.mesh is not None and len(f.mesh.verts) > 0:
        return f.mesh.bbox()
    if f.kind == "pattern" and f.child is not None:
        cb = _feature_bbox(f.child)
        if cb is None:
            return None
        n = max(1, int(f.count))
        boxes = []
        if f.circular:
            cx, cy = f.center
            for k in range(1, n + 1):
                ang = math.radians(360.0 * k / n)
                for x, y in ((cb[0], cb[1]), (cb[0], cb[3]), (cb[2], cb[1]), (cb[2], cb[3])):
                    ux, uy = x - cx, y - cy
                    rx = cx + ux * math.cos(ang) - uy * math.sin(ang)
                    ry = cy + ux * math.sin(ang) + uy * math.cos(ang)
                    boxes.append((rx, ry, rx, ry))
        else:
            for k in range(1, n + 1):
                boxes.append((cb[0] + k * f.dx, cb[1] + k * f.dy, cb[2] + k * f.dx, cb[3] + k * f.dy))
        if not boxes:
            return None
        return (
            min(b[0] for b in boxes),
            min(b[1] for b in boxes),
            max(b[2] for b in boxes),
            max(b[3] for b in boxes),
            cb[4],
            cb[5],
        )
    return None


def _mask(geom, X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    import shapely

    if geom is None or geom.is_empty:
        return np.zeros(X.shape, dtype=bool)
    return np.asarray(shapely.contains_xy(geom, X, Y), dtype=bool)


def _boundary_distance(top: np.ndarray, cell: float, include_steps: bool) -> np.ndarray:
    """Approximate distance (mm) from each material cell to the nearest edge."""
    mat = np.isfinite(top)
    ny, nx = top.shape
    P = np.full((ny + 2, nx + 2), np.nan)
    P[1:-1, 1:-1] = top
    M = np.zeros((ny + 2, nx + 2), dtype=bool)
    M[1:-1, 1:-1] = mat
    center = P[1:-1, 1:-1]
    bnd = np.zeros((ny, nx), dtype=bool)
    for dj in (-1, 0, 1):
        for di in (-1, 0, 1):
            if di == 0 and dj == 0:
                continue
            nb = P[1 + dj : ny + 1 + dj, 1 + di : nx + 1 + di]
            nb_m = M[1 + dj : ny + 1 + dj, 1 + di : nx + 1 + di]
            if include_steps:
                bnd |= mat & (~nb_m | (np.abs(nb - center) > 1e-6))
            else:
                bnd |= mat & ~nb_m
    INF = 1e9
    # a cell touching the boundary sits half a cell away from the actual edge
    d = np.where(mat & bnd, 0.5, np.where(mat, INF, 0.0))
    SQ2 = 1.4142135623730951
    h, w = d.shape
    for j in range(h):
        row = d[j]
        prev = d[j - 1] if j > 0 else None
        for i in range(w):
            if mat[j, i] and not bnd[j, i]:
                v = row[i]
                if i > 0 and row[i - 1] + 1.0 < v:
                    v = row[i - 1] + 1.0
                if prev is not None:
                    if prev[i] + 1.0 < v:
                        v = prev[i] + 1.0
                    if i > 0 and prev[i - 1] + SQ2 < v:
                        v = prev[i - 1] + SQ2
                    if i < w - 1 and prev[i + 1] + SQ2 < v:
                        v = prev[i + 1] + SQ2
                row[i] = v
    for j in range(h - 1, -1, -1):
        row = d[j]
        nxt = d[j + 1] if j < h - 1 else None
        for i in range(w - 1, -1, -1):
            if mat[j, i] and not bnd[j, i]:
                v = row[i]
                if i < w - 1 and row[i + 1] + 1.0 < v:
                    v = row[i + 1] + 1.0
                if nxt is not None:
                    if nxt[i] + 1.0 < v:
                        v = nxt[i] + 1.0
                    if i > 0 and nxt[i - 1] + SQ2 < v:
                        v = nxt[i - 1] + SQ2
                    if i < w - 1 and nxt[i + 1] + SQ2 < v:
                        v = nxt[i + 1] + SQ2
                row[i] = v
    out = d * cell
    out[~mat] = 0.0
    return out


def _apply_revolve(top, bot, X, Y, cell, f: Feature) -> None:
    from shapely.geometry import LineString, Polygon

    if len(f.profile) < 3:
        return
    poly = Polygon(f.profile)
    if not poly.is_valid:
        poly = poly.buffer(0)
    for g in _polys_of(poly):
        if g.is_empty:
            continue
        minx, miny, maxx, maxy = g.bounds
        rmax = min(maxx, 1e6)
        nr = int(math.ceil(rmax / cell)) + 1
        ztop = np.full(nr, np.nan)
        zbot = np.full(nr, np.nan)
        zmin = float(miny) - 1.0
        zmax = float(maxy) + 1.0
        for k in range(nr):
            rb = (k + 0.5) * cell
            if rb > rmax:
                break
            inter = g.intersection(LineString([(rb, zmin), (rb, zmax)]))
            if inter.is_empty:
                continue
            _minx, iy0, _maxx, iy1 = inter.bounds
            zbot[k] = iy0
            ztop[k] = iy1
        if not np.isfinite(ztop).any():
            continue
        cx, cy = f.center
        r = np.hypot(X - cx, Y - cy)
        idx = np.floor(r / cell).astype(int)
        valid = idx < nr
        if valid.any():
            iv = idx[valid]
            t_v = ztop[iv]
            b_v = zbot[iv]
            ok = np.isfinite(t_v) & np.isfinite(b_v)
            cur_top = top[valid]
            cur_bot = bot[valid]
            empty = ~np.isfinite(cur_top)
            new_top = np.where(empty, t_v, np.maximum(cur_top, t_v))
            new_bot = np.where(empty, b_v, np.minimum(cur_bot, b_v))
            cur_top[ok] = new_top[ok]
            cur_bot[ok] = new_bot[ok]
            top[valid] = cur_top
            bot[valid] = cur_bot


def _apply_feature(top, bot, X, Y, cell, f: Feature) -> None:
    if not f.enabled:
        return
    kind = f.kind
    if kind == "mesh":
        if f.mesh is None or len(f.mesh.tris) == 0:
            return
        mt, mb = _raster_mesh(f.mesh, X, Y, cell)
        m = np.isfinite(mt)
        if not m.any():
            return
        empty = ~np.isfinite(top)
        new_top = np.where(empty, mt, np.where(np.isfinite(top), np.maximum(top, mt), mt))
        new_bot = np.where(empty, mb, np.where(np.isfinite(bot), np.minimum(bot, mb), mb))
        top[m] = new_top[m]
        bot[m] = new_bot[m]
        return
    if kind == "pattern":
        if f.child is None:
            return
        n = max(1, int(f.count))
        for k in range(1, n + 1):
            if f.circular:
                ang = 360.0 * k / n
                c2 = _transform_feature(f.child, rotate=(ang, f.center[0], f.center[1]))
            else:
                c2 = _transform_feature(f.child, dx=k * f.dx, dy=k * f.dy)
            _apply_feature(top, bot, X, Y, cell, c2)
        return
    if kind == "extrude":
        if f.sketch is None or f.height <= 0:
            return
        mask = _mask(f.sketch.shapely(), X, Y)
        if not mask.any():
            return
        z0 = float(f.z0)
        z1 = z0 + float(f.height)
        empty = ~np.isfinite(top)
        new_top = np.where(empty, z1, np.maximum(top, z1))
        new_bot = np.where(empty, z0, np.minimum(bot, z0))
        top[mask] = new_top[mask]
        bot[mask] = new_bot[mask]
        return
    if kind == "pocket":
        if f.sketch is None:
            return
        mask = _mask(f.sketch.shapely(), X, Y) & np.isfinite(top)
        if not mask.any():
            return
        if f.through:
            top[mask] = np.nan
            bot[mask] = np.nan
        else:
            floor = top - max(float(f.depth), 0.0)
            gone = floor <= bot + 1e-9
            top_new = np.where(gone, np.nan, floor)
            bot_new = np.where(gone, np.nan, bot)
            top[mask] = top_new[mask]
            bot[mask] = bot_new[mask]
        return
    if kind == "intersect":
        if f.sketch is None:
            return
        mask = _mask(f.sketch.shapely(), X, Y)
        out = ~mask
        top[out] = np.nan
        bot[out] = np.nan
        return
    if kind == "revolve":
        _apply_revolve(top, bot, X, Y, cell, f)
        return
    if kind in ("chamfer", "fillet"):
        size = float(f.size)
        if size <= 0:
            return
        dist = _boundary_distance(top, cell, include_steps=True)
        mat = np.isfinite(top)
        near = mat & (dist < size)
        if not near.any():
            return
        if kind == "chamfer":
            drop = np.maximum(size - dist, 0.0)
        else:
            drop = np.where(dist < size, size - np.sqrt(np.maximum(2.0 * size * dist - dist * dist, 0.0)), 0.0)
        new_top = top - drop
        gone = near & (new_top <= bot + 1e-9)
        top[near] = new_top[near]
        bot[near] = bot[near]
        top[gone] = np.nan
        bot[gone] = np.nan
        return
    if kind == "shell":
        thickness = float(f.thickness)
        if thickness <= 0:
            return
        dist = _boundary_distance(top, cell, include_steps=False)
        mat = np.isfinite(top)
        inner = mat & (dist > thickness)
        if not inner.any():
            return
        thin = inner & (top - bot <= thickness + 1e-9)
        keep = inner & ~thin
        top[keep] = bot[keep] + thickness
        top[thin] = np.nan
        bot[thin] = np.nan
        return


@dataclass
class Model3D:
    name: str = "Part"
    features: list[Feature] = field(default_factory=list)
    cell: float = 0.5

    def copy(self) -> "Model3D":
        return Model3D(self.name, copy.deepcopy(self.features), self.cell)

    def add(self, feature: Feature) -> Feature:
        self.features.append(feature)
        return feature

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "cell": self.cell,
            "features": [f.to_dict() for f in self.features],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Model3D":
        data = data if isinstance(data, dict) else {}
        feats = []
        for raw in data.get("features") or []:
            if isinstance(raw, dict):
                f = Feature.from_dict(raw)
                if f.kind == "mesh" and f.mesh is None and f.mesh_path and Path(f.mesh_path).is_file():
                    try:
                        f.mesh = read_mesh(f.mesh_path)
                    except (OSError, ValueError):
                        f.mesh = None
                feats.append(f)
        try:
            cell = float(data.get("cell", 0.5))
        except (TypeError, ValueError):
            cell = 0.5
        cell = min(max(cell, 0.1), 5.0)
        return cls(str(data.get("name", "Part")), feats, cell)

    def evaluate(self) -> Solid:
        feats = [f for f in self.features if f.enabled]
        boxes = [b for b in (_feature_bbox(f) for f in feats) if b is not None]
        if not boxes:
            empty = np.zeros((3, 3), dtype=float)
            empty[:] = np.nan
            zp = ZMap(-1.0, -1.0, 1.0, empty.copy(), empty.copy())
            return Solid(zp, Mesh())
        x0 = min(b[0] for b in boxes)
        y0 = min(b[1] for b in boxes)
        x1 = max(b[2] for b in boxes)
        y1 = max(b[3] for b in boxes)
        cell = max(float(self.cell), 0.05)
        nx = int(math.ceil((x1 - x0) / cell)) + 2
        ny = int(math.ceil((y1 - y0) / cell)) + 2
        if nx * ny > 1_500_000:
            raise ValueError("model too large for this grid resolution; use a coarser cell size")
        gx0 = x0 - cell
        gy0 = y0 - cell
        xs = gx0 + (np.arange(nx) + 0.5) * cell
        ys = gy0 + (np.arange(ny) + 0.5) * cell
        X, Y = np.meshgrid(xs, ys)
        top = np.full((ny, nx), np.nan)
        bot = np.full((ny, nx), np.nan)
        for f in feats:
            _apply_feature(top, bot, X, Y, cell, f)
        m = np.isfinite(top)
        bot = np.where(m, np.minimum(bot, top), np.nan)
        zp = ZMap(float(gx0), float(gy0), cell, top, bot)
        return Solid(zp, mesh_from_zmap(zp))


def demo_model(cell: float = 0.5) -> Model3D:
    """A small showcase part: plate + rectangular pocket + through hole + dome boss."""
    m = Model3D("demo_plate", cell=cell)
    m.add(Feature(kind="extrude", sketch=Sketch.rect(60.0, 40.0), z0=0.0, height=4.0, name="Plate"))
    m.add(Feature(kind="pocket", sketch=Sketch.rect(22.0, 14.0, -14.0, 0.0), depth=2.0, name="Pocket"))
    m.add(Feature(kind="pocket", sketch=Sketch.circle(3.5, 18.0, 9.0), through=True, name="Hole"))
    m.add(
        Feature(
            kind="revolve",
            profile=revolve_profile("dome", 7.0, 5.0),
            center=(18.0, -7.0),
            z0=4.0,
            name="Dome",
        )
    )
    # lift the dome onto the plate top (profile z starts at 0)
    m.features[-1].profile = [(r, z + 4.0) for r, z in m.features[-1].profile]
    return m


class ModelHistory:
    """Undo / redo stack of Model3D snapshots."""

    def __init__(self, model: Model3D | None = None, limit: int = 50) -> None:
        self.current = model.copy() if model is not None else Model3D()
        self._undo: list[Model3D] = []
        self._redo: list[Model3D] = []
        self.limit = max(1, int(limit))

    def commit(self, model: Model3D) -> None:
        self._undo.append(self.current.copy())
        if len(self._undo) > self.limit:
            self._undo.pop(0)
        self._redo.clear()
        self.current = model.copy()

    def can_undo(self) -> bool:
        return bool(self._undo)

    def can_redo(self) -> bool:
        return bool(self._redo)

    def undo(self) -> Model3D:
        if not self._undo:
            return self.current
        self._redo.append(self.current.copy())
        self.current = self._undo.pop()
        return self.current.copy()

    def redo(self) -> Model3D:
        if not self._redo:
            return self.current
        self._undo.append(self.current.copy())
        self.current = self._redo.pop()
        return self.current.copy()


# --------------------------------------------------------------------------- STL / OBJ / STEP


def write_stl(mesh: Mesh, path: str | Path) -> None:
    V = mesh.verts
    T = mesh.tris
    v0 = V[T[:, 0]] if len(T) else np.zeros((0, 3))
    v1 = V[T[:, 1]] if len(T) else np.zeros((0, 3))
    v2 = V[T[:, 2]] if len(T) else np.zeros((0, 3))
    n = np.cross(v1 - v0, v2 - v0)
    norm = np.linalg.norm(n, axis=1)
    norm[norm < 1e-12] = 1.0
    n = n / norm[:, None]
    with open(path, "wb") as fh:
        fh.write(b"FarisCAM binary STL".ljust(80, b" "))
        fh.write(struct.pack("<I", len(T)))
        for k in range(len(T)):
            fh.write(
                struct.pack(
                    "<12fH",
                    float(n[k, 0]),
                    float(n[k, 1]),
                    float(n[k, 2]),
                    float(v0[k, 0]),
                    float(v0[k, 1]),
                    float(v0[k, 2]),
                    float(v1[k, 0]),
                    float(v1[k, 1]),
                    float(v1[k, 2]),
                    float(v2[k, 0]),
                    float(v2[k, 1]),
                    float(v2[k, 2]),
                    0,
                )
            )


def _weld_mesh(tris: np.ndarray) -> Mesh:
    """Build a welded mesh from a (m, 3, 3) triangle soup."""
    if len(tris) == 0:
        return Mesh()
    flat = tris.reshape(-1, 3)
    keys = np.round(flat * 1e5).astype(np.int64)
    uniq, inv = np.unique(keys, axis=0, return_inverse=True)
    first = {}
    for i, idx in enumerate(inv.tolist()):
        if idx not in first:
            first[idx] = flat[i]
    verts = np.array([first[i] for i in range(len(uniq))], dtype=np.float64)
    faces = inv.reshape(-1, 3).astype(np.int32)
    good = (faces[:, 0] != faces[:, 1]) & (faces[:, 1] != faces[:, 2]) & (faces[:, 0] != faces[:, 2])
    return Mesh(verts, faces[good])


def read_stl(path: str | Path) -> Mesh:
    data = Path(path).read_bytes()
    if len(data) >= 84:
        n = struct.unpack_from("<I", data, 80)[0]
        if 84 + 50 * n == len(data):
            dt = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
            rec = np.frombuffer(data, dtype=dt, count=n, offset=84)
            tris = rec["v"].astype(np.float64)
            return _weld_mesh(tris)
    text = data.decode("utf-8", errors="replace")
    nums = re.findall(
        r"vertex\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)", text
    )
    if not nums or len(nums) % 3:
        return Mesh()
    arr = np.array([[float(a), float(b), float(c)] for a, b, c in nums], dtype=np.float64)
    return _weld_mesh(arr.reshape(-1, 3, 3))


def write_obj(mesh: Mesh, path: str | Path) -> None:
    lines = ["# FarisCAM OBJ", f"# {len(mesh.verts)} vertices, {len(mesh.tris)} faces"]
    for x, y, z in mesh.verts.tolist():
        lines.append(f"v {x:.6f} {y:.6f} {z:.6f}")
    for a, b, c in (mesh.tris + 1).tolist():
        lines.append(f"f {a} {b} {c}")
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def read_obj(path: str | Path) -> Mesh:
    verts: list[tuple[float, float, float]] = []
    faces: list[tuple[int, int, int]] = []
    for raw in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if line.startswith("v "):
            parts = line.split()
            if len(parts) >= 4:
                try:
                    verts.append((float(parts[1]), float(parts[2]), float(parts[3])))
                except ValueError:
                    continue
        elif line.startswith("f "):
            idx = []
            for tok in line.split()[1:]:
                try:
                    n = int(tok.split("/")[0])
                except ValueError:
                    idx = []
                    break
                if n < 0:
                    n = len(verts) + 1 + n
                idx.append(n - 1)
            for k in range(1, len(idx) - 1):
                a, b, c = idx[0], idx[k], idx[k + 1]
                if a != b and b != c and a != c and all(0 <= q < len(verts) for q in (a, b, c)):
                    faces.append((a, b, c))
    if not faces:
        return Mesh()
    return Mesh(
        np.array(verts, dtype=np.float64).reshape(-1, 3),
        np.array(faces, dtype=np.int32).reshape(-1, 3),
    )


def read_mesh(path: str | Path) -> Mesh:
    p = Path(path)
    if p.suffix.lower() == ".obj":
        return read_obj(p)
    return read_stl(p)


def _step_float(v: float) -> str:
    return f"{float(v):.6G}".replace("E", "E") if abs(v) >= 1e-4 or v == 0 else f"{float(v):.6E}"


def write_step_ap214(mesh: Mesh, path: str | Path, name: str = "PART") -> None:
    """Write a STEP AP214 file with a FACETED_BREP solid built from the mesh."""
    safe_name = re.sub(r"[^A-Za-z0-9_]+", "_", name).strip("_") or "PART"
    lines: list[str] = []
    nid = 0

    def add(text: str) -> int:
        nonlocal nid
        nid += 1
        lines.append(f"#{nid} = {text};")
        return nid

    V = mesh.verts
    T = mesh.tris
    header = [
        "ISO-10303-21;",
        "HEADER;",
        "FILE_DESCRIPTION(('FarisCAM tessellated solid'),'2;1');",
        f"FILE_NAME('{safe_name}.step','2026-01-01T00:00:00',('FarisCAM'),('FarisCAM'),'FarisCAM STEP writer','FarisCAM','');",
        "FILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 1 1 1 1 }'));",
        "ENDSEC;",
        "DATA;",
    ]
    app_ctx = add("APPLICATION_CONTEXT('core data for automotive mechanical design processes')")
    add(f"APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,#{app_ctx})")
    prod_ctx = add(f"PRODUCT_CONTEXT('',#{app_ctx},'mechanical')")
    prod = add(f"PRODUCT('{safe_name}','{safe_name}','',(#{prod_ctx}))")
    pdf = add(f"PRODUCT_DEFINITION_FORMATION_WITH_SPECIFIED_SOURCE('','',#{prod},.NOT_KNOWN.)")
    pdc = add(f"PRODUCT_DEFINITION_CONTEXT('part definition',#{app_ctx},'design')")
    pd = add(f"PRODUCT_DEFINITION('design','',#{pdf},#{pdc})")
    pds = add(f"PRODUCT_DEFINITION_SHAPE('','',#{pd})")
    len_unit = add("( LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.) )")
    ang_unit = add("( NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.) )")
    sol_unit = add("( NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT() )")
    unc = add(
        f"UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-05),#{len_unit},'distance_accuracy_value','confusion accuracy')"
    )
    ctx = add(
        f"( GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((#{unc})) "
        f"GLOBAL_UNIT_ASSIGNED_CONTEXT((#{len_unit},#{ang_unit},#{sol_unit})) "
        f"REPRESENTATION_CONTEXT('Context #1','3D Context with UNIT and UNCERTAINTY') )"
    )
    origin = add("CARTESIAN_POINT('Origin',(0.,0.,0.))")
    zdir = add("DIRECTION('Axis',(0.,0.,1.))")
    xdir = add("DIRECTION('RefDir',(1.,0.,0.))")
    placement = add(f"AXIS2_PLACEMENT_3D('Placement',#{origin},#{zdir},#{xdir})")

    point_ids: list[int] = []
    for x, y, z in V.tolist():
        point_ids.append(
            add(f"CARTESIAN_POINT('',({_step_float(x)},{_step_float(y)},{_step_float(z)}))")
        )
    face_ids: list[int] = []
    for tri in T.tolist():
        p0, p1, p2 = V[tri[0]], V[tri[1]], V[tri[2]]
        e1 = p1 - p0
        e2 = p2 - p0
        nrm = np.cross(e1, e2)
        ln = float(np.linalg.norm(nrm))
        if ln < 1e-12:
            nrm = np.array([0.0, 0.0, 1.0])
        else:
            nrm = nrm / ln
        ref = e1 / max(float(np.linalg.norm(e1)), 1e-12)
        nd = add(f"DIRECTION('',({_step_float(nrm[0])},{_step_float(nrm[1])},{_step_float(nrm[2])}))")
        xd = add(f"DIRECTION('',({_step_float(ref[0])},{_step_float(ref[1])},{_step_float(ref[2])}))")
        ax = add(f"AXIS2_PLACEMENT_3D('',#{point_ids[tri[0]]},#{nd},#{xd})")
        plane = add(f"PLANE('',#{ax})")
        loop = add(
            f"POLY_LOOP('',(#{point_ids[tri[0]]},#{point_ids[tri[1]]},#{point_ids[tri[2]]}))"
        )
        bound = add(f"FACE_OUTER_BOUND('',#{loop},.T.)")
        face = add(f"FACE_SURFACE('',(#{bound}),#{plane},.T.)")
        face_ids.append(face)
    shell = add(f"CLOSED_SHELL('',({','.join(f'#{f}' for f in face_ids)}))")
    brep = add(f"FACETED_BREP('{safe_name}',#{shell})")
    shape_rep = add(f"SHAPE_REPRESENTATION('{safe_name}',(#{placement},#{brep}),#{ctx})")
    add(f"SHAPE_DEFINITION_REPRESENTATION(#{pds},#{shape_rep})")
    text = "\n".join(header + lines + ["ENDSEC;", "END-ISO-10303-21;", ""])
    Path(path).write_text(text, encoding="utf-8")
