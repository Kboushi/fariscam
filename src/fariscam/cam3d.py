"""3D CAM for FarisCAM (Phase 12).

Works on the top height field (``ZMap``) produced by :mod:`fariscam.solid`:

* 2.5D layers   — reuse the 2D pocket/contour clearing on each Z level
* rough waterline / parallel — layered roughing with finish allowance
* finish parallel / waterline / contour (projection) — ball / bull / flat cutter
* scallop-based auto stepover, cutter nose compensation via offset surface
* 3D collision checks (overcut, rapid through stock, holder/collet, fixtures, limits)
* stock removal simulation (``StockSim``) with removed / residual / overcut volume

Coordinates: the model bottom sits at model Z = 0 and the stock top at
``stock_top`` (default = model height).  G-code Z is ``model_z - stock_top``
so the top of the stock is Z0, identical to the 2D workflow.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from .cam import (
    CamParams,
    Move,
    ToolSection,
    Toolpath,
    _closed_path,
    _dedupe,
    _emit_path,
    _rapid,
    _rings,
)
from .sim import Fixture, GProgram, Issue, _below_geom, point_on_step
from .solid import ZMap, Point, contour_loops, sample_field
from .tools import HOLDER_MARGIN, AssemblySegment, Tool

MODES3D = (
    "layers",
    "rough_waterline",
    "rough_parallel",
    "finish_parallel",
    "finish_waterline",
    "finish_project",
)

TOOL_KINDS3D = ("flat", "ball", "bull")


@dataclass
class Cam3DParams:
    mode: str = "finish_parallel"
    tool_kind: str = "flat"  # flat | ball | bull
    corner_radius: float = 0.0  # bull nose corner radius (0 = auto half radius)
    z_step: float = 1.0
    stepover: float = 0.0  # 0 = auto from scallop
    scallop: float = 0.05
    allowance: float = 0.2
    path_step: float = 0.5
    direction: str = "x"  # x | y for parallel strategies
    stock_top: float = 0.0  # 0 = model height


@dataclass
class Cutter:
    radius: float = 1.5
    kind: str = "flat"
    corner_radius: float = 0.0

    @classmethod
    def from_params(cls, params: CamParams | None = None, p3: Cam3DParams | None = None, diameter: float | None = None) -> "Cutter":
        p3 = p3 or Cam3DParams()
        if diameter is None:
            diameter = params.tool_diameter if params is not None else 3.0
        radius = max(float(diameter) / 2.0, 0.05)
        kind = p3.tool_kind if p3.tool_kind in TOOL_KINDS3D else "flat"
        if kind == "ball":
            rc = radius
        elif kind == "bull":
            rc = float(p3.corner_radius) if p3.corner_radius > 0 else radius / 2.0
        else:
            rc = 0.0
        rc = min(max(rc, 0.0), radius)
        return cls(radius, kind, rc)

    def height(self, d):
        return cutter_height(d, self.radius, self.corner_radius)

    def diameter(self) -> float:
        return 2.0 * self.radius


def cutter_height(d, radius: float, corner_radius: float):
    """Tool profile height above the tip at horizontal distance d from the axis."""
    d_arr = np.asarray(d, dtype=float)
    rc = min(max(float(corner_radius), 0.0), float(radius))
    if rc <= 1e-12:
        return np.zeros_like(d_arr)
    inner = float(radius) - rc
    x = np.clip(d_arr - inner, 0.0, rc)
    return np.where(d_arr > inner, rc - np.sqrt(np.maximum(rc * rc - x * x, 0.0)), 0.0)


def auto_stepover(cutter: Cutter, scallop: float) -> float:
    """Stepover for a requested cusp height (scallop) in mm."""
    R = cutter.radius
    rc = min(cutter.corner_radius, R)
    if cutter.kind == "flat" or rc <= 1e-9:
        return max(0.05, 0.6 * 2.0 * R)
    s = max(float(scallop), 0.001)
    if s >= rc:
        return max(0.05, 2.0 * R)
    chord = 2.0 * math.sqrt(max(2.0 * rc * s - s * s, 0.0))
    return max(0.05, min(chord, 2.0 * R))


def _air_level(zmap: ZMap) -> float:
    """Synthetic ground level for empty cells: below any part bottom."""
    bot = zmap.bot[np.isfinite(zmap.bot)]
    bottom = float(bot.min()) if bot.size else 0.0
    return bottom - 1.0


def offset_surface(zmap: ZMap, cutter: Cutter, allowance: float = 0.0) -> np.ndarray:
    """Tool-tip Z surface (no-gouge) for the cutter: max-plus dilation of the top field.

    Empty cells are lifted to a ground level one unit below the part bottom so the
    result is continuous everywhere and can be contoured and sampled safely.
    """
    R = cutter.radius
    cell = zmap.cell
    top = zmap.top
    air = _air_level(zmap)
    T = np.where(np.isfinite(top), top + allowance, air)
    k = int(math.ceil(R / cell))
    ny, nx = zmap.ny, zmap.nx
    pad = np.full((ny + 2 * k, nx + 2 * k), -np.inf)
    pad[k : k + ny, k : k + nx] = T
    out = np.full((ny, nx), -np.inf)
    for dj in range(-k, k + 1):
        for di in range(-k, k + 1):
            d = math.hypot(di, dj) * cell
            if d > R + 1e-9:
                continue
            h = float(cutter_height(d, R, cutter.corner_radius))
            shifted = pad[k + dj : k + dj + ny, k + di : k + di + nx] - h
            np.maximum(out, shifted, out=out)
    return out


def _field(arr: np.ndarray) -> np.ndarray:
    return np.where(np.isfinite(arr), arr, -1e9)


def _loops_region(loops) -> object:
    from shapely.geometry import Polygon

    geom = None
    for loop in loops:
        if len(loop) < 3:
            continue
        g = Polygon(loop)
        if not g.is_valid:
            g = g.buffer(0)
        if g.is_empty:
            continue
        geom = g if geom is None else geom.symmetric_difference(g)
    if geom is None:
        return Polygon()
    return geom


def _allowed_region(field_arr: np.ndarray, level: float, zmap: ZMap, clip_box):
    """Region where the tool tip at ``level`` does not gouge: {field <= level} inside clip_box."""
    loops = contour_loops(field_arr, zmap.x0, zmap.y0, zmap.cell, level)
    high = _loops_region(loops)
    if high.is_empty:
        return clip_box
    return clip_box.difference(high)


def _region_from_mask(mask: np.ndarray, zmap: ZMap):
    from shapely.geometry import Polygon
    from shapely.ops import unary_union

    loops = contour_loops(mask.astype(float), zmap.x0, zmap.y0, zmap.cell, 0.5)
    if not loops:
        return Polygon()
    geoms = []
    for loop in loops:
        if len(loop) < 3:
            continue
        g = Polygon(loop)
        if not g.is_valid:
            g = g.buffer(0)
        if not g.is_empty:
            geoms.append(g)
    if not geoms:
        return Polygon()
    if len(geoms) == 1:
        return geoms[0]
    return unary_union(geoms)


def _line_pieces(geom) -> list[list[Point]]:
    if geom is None or geom.is_empty:
        return []
    if geom.geom_type == "LineString":
        return [[(float(x), float(y)) for x, y in geom.coords]]
    if geom.geom_type in ("MultiLineString", "GeometryCollection"):
        out: list[list[Point]] = []
        for g in geom.geoms:
            if g.geom_type == "LineString":
                out.append([(float(x), float(y)) for x, y in g.coords])
        return out
    return []


def _emit_clearing(moves, st, region, params: CamParams, z_g: float, z_prev_g: float, stepover: float) -> None:
    """Pocket-style ring clearing of the tool-centre allowed region at depth z_g."""
    stepover = max(float(stepover), 0.05)
    levels = []
    g = region
    guard = 0
    while not g.is_empty and guard < 300:
        levels.append(g)
        g = g.buffer(-stepover, quad_segs=6)
        guard += 1
    rings: list[list[Point]] = []
    for g in reversed(levels):
        for ring in _rings(g):
            if len(ring) >= 3:
                rings.append(ring)
    safe = params.safe_z
    for ring in rings:
        path, loop_s0, _len, _ref = _closed_path(ring, 0.0)
        path = _dedupe(path)
        if len(path) < 2:
            continue
        _rapid(moves, st, path[0][0], path[0][1], z_prev_g, safe)
        cz = _emit_path(moves, path, z_g, z_prev_g, params, loop_s0, None, None, st[2])
        st[:] = [path[-1][0], path[-1][1], cz]
        moves.append(Move(True, path[-1][0], path[-1][1], safe))
        st[2] = safe


def _emit_raster(moves, st, region, params: CamParams, z_g: float, z_prev_g: float, stepover: float, direction: str) -> None:
    """Parallel raster clearing of the allowed region at depth z_g."""
    from shapely.geometry import LineString

    stepover = max(float(stepover), 0.05)
    minx, miny, maxx, maxy = region.bounds
    along_x = direction != "y"
    if along_x:
        lo, hi = miny, maxy
    else:
        lo, hi = minx, maxx
    n = max(1, int(math.ceil((hi - lo) / stepover - 1e-9)))
    positions = [lo + k * stepover for k in range(n + 1)]
    if hi - positions[-1] > 1e-6:
        positions.append(hi)
    safe = params.safe_z
    pad = 1.0
    for k, pos in enumerate(positions):
        if along_x:
            line = LineString([(minx - pad, pos), (maxx + pad, pos)])
        else:
            line = LineString([(pos, miny - pad), (pos, maxy + pad)])
        pieces = _line_pieces(region.intersection(line))
        if k % 2 == 1:
            pieces = [list(reversed(p)) for p in pieces[::-1]]
        for piece in pieces:
            path = _dedupe(piece)
            if len(path) < 2:
                continue
            _rapid(moves, st, path[0][0], path[0][1], z_prev_g, safe)
            cz = _emit_path(moves, path, z_g, z_prev_g, params, 0.0, None, None, st[2])
            st[:] = [path[-1][0], path[-1][1], cz]
            moves.append(Move(True, path[-1][0], path[-1][1], safe))
            st[2] = safe


def _emit_cut_chain(moves, st, pts: np.ndarray, params: CamParams) -> None:
    """Rapid to the first point (at safe height), plunge to Z, then G1 through pts (machine coords)."""
    if len(pts) < 2:
        return
    safe = params.safe_z
    x0, y0, z0 = (float(v) for v in pts[0])
    if abs(st[2] - safe) > 1e-9:
        moves.append(Move(True, st[0], st[1], safe))
        st[2] = safe
    if abs(st[0] - x0) > 1e-9 or abs(st[1] - y0) > 1e-9:
        moves.append(Move(True, x0, y0, safe))
        st[0], st[1] = x0, y0
    if abs(st[2] - z0) > 1e-9:
        moves.append(Move(False, x0, y0, z0, params.plunge_rate))
        st[2] = z0
    for x, y, z in pts[1:].tolist():
        moves.append(Move(False, float(x), float(y), float(z), params.feed_rate))
        st[0], st[1], st[2] = float(x), float(y), float(z)
    moves.append(Move(True, st[0], st[1], safe))
    st[2] = safe


def _densify_run(xy: np.ndarray, zv: np.ndarray, sampler, dev: float = 0.1, depth: int = 3) -> tuple[np.ndarray, np.ndarray]:
    """Subdivide segments where the straight chord would cut below the sampled surface."""
    px = np.asarray(xy[:, 0], dtype=float)
    py = np.asarray(xy[:, 1], dtype=float)
    pz = np.asarray(zv, dtype=float)
    if len(px) < 2 or depth <= 0:
        return np.column_stack([px, py]), pz
    for _ in range(depth):
        dx = px[1:] - px[:-1]
        dy = py[1:] - py[:-1]
        dz = pz[1:] - pz[:-1]
        need = np.zeros(len(px) - 1, dtype=bool)
        for frac in (0.25, 0.5, 0.75):
            fz = sampler(px[:-1] + dx * frac, py[:-1] + dy * frac)
            need |= (fz - (pz[:-1] + dz * frac) > dev) & np.isfinite(fz)
        if not need.any():
            break
        mx = 0.5 * (px[:-1] + px[1:])
        my = 0.5 * (py[:-1] + py[1:])
        mz = sampler(mx, my)
        safe_mid = need & np.isfinite(mz)
        npx = np.empty(2 * len(px) - 1)
        npy = np.empty(2 * len(py) - 1)
        npz = np.empty(2 * len(pz) - 1)
        npx[0::2] = px
        npy[0::2] = py
        npz[0::2] = pz
        npx[1::2] = mx
        npy[1::2] = my
        npz[1::2] = np.where(safe_mid, mz, np.nan)
        keep = np.ones(len(npx), dtype=bool)
        keep[1::2] = safe_mid
        px, py, pz = npx[keep], npy[keep], npz[keep]
    return np.column_stack([px, py]), pz


def generate_toolpath_3d(zmap: ZMap, params: CamParams, p3: Cam3DParams, cutter: Cutter | None = None) -> Toolpath:
    """Generate a 3D toolpath for the given strategy."""
    tp = Toolpath()
    if zmap is None or not np.isfinite(zmap.top).any():
        tp.warnings.append("3D model is empty")
        return tp
    cut = cutter or Cutter.from_params(params, p3)
    tool = Tool(
        number=1,
        name="",
        diameter=2.0 * cut.radius,
        flutes=max(int(getattr(params, "flutes", 2) or 2), 1),
        kind="ball" if cut.kind == "ball" else "flat",
    )
    sec = ToolSection(tool)
    moves = sec.moves
    safe = params.safe_z
    st = [0.0, 0.0, safe]
    H = zmap.height()
    if p3.stock_top and p3.stock_top >= H:
        H = float(p3.stock_top)
    bottom = min(zmap.zmin(), 0.0) if np.isfinite(zmap.bot).any() else 0.0

    def gz(z_model: float) -> float:
        return float(z_model) - H

    mode = p3.mode if p3.mode in MODES3D else "finish_parallel"
    direction = "y" if p3.direction == "y" else "x"
    stepover = p3.stepover if p3.stepover > 0 else auto_stepover(cut, p3.scallop)
    cell = zmap.cell
    path_step = min(max(float(p3.path_step), 0.05), max(cell * 0.5, 0.05))
    floor_z = _air_level(zmap) + 1.0
    air = _air_level(zmap)
    dev = 0.05 * cell

    def sample_bil(field, xs, ys):
        return sample_field(field, zmap.x0, zmap.y0, cell, xs, ys, fill=air)

    def sample_reach(reach, xs, ys):
        return sample_field(reach.astype(float), zmap.x0, zmap.y0, cell, xs, ys, fill=0.0)

    def finish_field():
        """Offset surface restricted to the cutter reach zone around the part.

        Outside the reach zone the bilinear offset field ramps down to the air level;
        extending the boundary ring keeps that ramp from dragging finish paths below
        the part surface, and ``reach`` marks where the cutter can actually touch.
        """
        off = offset_surface(zmap, cut, 0.0)
        mat = np.isfinite(zmap.top)
        R = cut.radius
        k = int(math.ceil(R / cell))
        ny, nx = zmap.ny, zmap.nx
        pad = np.zeros((ny + 2 * k, nx + 2 * k), dtype=bool)
        pad[k : k + ny, k : k + nx] = mat
        reach = np.zeros((ny, nx), dtype=bool)
        for dj in range(-k, k + 1):
            for di in range(-k, k + 1):
                if math.hypot(di, dj) * cell <= R + 1e-9:
                    reach |= pad[k + dj : k + dj + ny, k + di : k + di + nx]
        ext = np.where(reach, off, air)
        ssum = np.zeros((ny, nx))
        scnt = np.zeros((ny, nx))
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                ys0, ys1 = max(0, -dy), ny - max(0, dy)
                xs0, xs1 = max(0, -dx), nx - max(0, dx)
                nb = reach[ys0 + dy : ys1 + dy, xs0 + dx : xs1 + dx]
                ssum[ys0:ys1, xs0:xs1] += np.where(nb, off[ys0 + dy : ys1 + dy, xs0 + dx : xs1 + dx], 0.0)
                scnt[ys0:ys1, xs0:xs1] += nb
        ring = (~reach) & (scnt > 0)
        ext[ring] = ssum[ring] / scnt[ring]
        return ext, reach

    def stock_box():
        from shapely.geometry import box

        return box(zmap.x0 + cell * 1.5, zmap.y0 + cell * 1.5, zmap.x1 - cell * 1.5, zmap.y1 - cell * 1.5)

    if mode in ("layers", "rough_waterline", "rough_parallel"):
        allowance = 0.0 if mode == "layers" else max(float(p3.allowance), 0.0)
        field = _field(offset_surface(zmap, cut, allowance=allowance))
        z_step = max(float(p3.z_step), 0.05)
        levels: list[float] = []
        z = H - z_step
        guard = 0
        while z > bottom + 1e-9 and guard < 2000:
            levels.append(z)
            z -= z_step
            guard += 1
        if not levels or abs(levels[-1] - bottom) > 1e-6:
            levels.append(bottom)
        box = stock_box()
        z_prev = 0.0
        for z_model in levels:
            low_mask = (~np.isfinite(zmap.top)) | (zmap.top + allowance <= z_model + 1e-6)
            if not low_mask.any():
                continue
            low_region = _region_from_mask(low_mask, zmap)
            cover = low_region.buffer(cut.radius + 0.5 * cell, quad_segs=8).intersection(box)
            if cover.is_empty:
                continue
            allowed = _allowed_region(field, z_model, zmap, box)
            if allowed.is_empty:
                continue
            region = allowed.intersection(cover)
            if region.is_empty:
                continue
            z_g = gz(z_model)
            if mode == "rough_parallel":
                _emit_raster(moves, st, region, params, z_g, z_prev, stepover, direction)
            else:
                _emit_clearing(moves, st, region, params, z_g, z_prev, stepover)
            z_prev = z_g
        if not moves:
            tp.warnings.append("no material to remove")
    elif mode == "finish_parallel":
        field, reach = finish_field()
        ys, xs = np.nonzero(reach)
        if len(xs) == 0:
            tp.warnings.append("3D model is empty")
        else:
            x_min = zmap.x0 + (int(xs.min()) + 0.5) * cell
            x_max = zmap.x0 + (int(xs.max()) + 0.5) * cell
            y_min = zmap.y0 + (int(ys.min()) + 0.5) * cell
            y_max = zmap.y0 + (int(ys.max()) + 0.5) * cell
            along_x = direction != "y"
            lo, hi = (y_min, y_max) if along_x else (x_min, x_max)
            n = max(1, int(math.ceil((hi - lo) / max(stepover, 0.05) - 1e-9)))
            rows = [lo + k * max(stepover, 0.05) for k in range(n + 1)]
            if hi - rows[-1] > stepover * 0.25:
                rows.append(hi)
            elif hi > rows[-1] + 1e-9:
                rows[-1] = hi
            if along_x:
                samples = np.arange(x_min, x_max + 1e-9, path_step)
                if samples[-1] < x_max - 1e-9:
                    samples = np.append(samples, x_max)
            else:
                samples = np.arange(y_min, y_max + 1e-9, path_step)
                if samples[-1] < y_max - 1e-9:
                    samples = np.append(samples, y_max)
            for k, pos in enumerate(rows):
                if along_x:
                    rx = samples
                    ry = np.full(samples.shape, pos)
                else:
                    rx = np.full(samples.shape, pos)
                    ry = samples
                zz = sample_bil(field, rx, ry)
                valid = (zz > floor_z - 1e-6) & (sample_reach(reach, rx, ry) >= 0.5 - 1e-9)
                if not valid.any():
                    continue
                if k % 2 == 1:
                    rx = rx[::-1]
                    ry = ry[::-1]
                    zz = zz[::-1]
                    valid = valid[::-1]
                i = 0
                npts = len(valid)
                while i < npts:
                    if not valid[i]:
                        i += 1
                        continue
                    j = i
                    while j + 1 < npts and valid[j + 1]:
                        j += 1
                    if j > i:
                        cxy, cz = _densify_run(
                            np.column_stack([rx[i : j + 1], ry[i : j + 1]]),
                            zz[i : j + 1],
                            lambda xs, ys: sample_bil(field, xs, ys),
                            dev,
                        )
                        pts = np.column_stack([cxy, cz - H])
                        _emit_cut_chain(moves, st, pts, params)
                    i = j + 1
    elif mode == "finish_waterline":
        field, reach = finish_field()
        if not reach.any():
            tp.warnings.append("3D model is empty")
        else:
            top_off = float(field[reach].max())
            bottom_z = float(zmap.bot[np.isfinite(zmap.bot)].min()) if np.isfinite(zmap.bot).any() else 0.0
            z_step = max(float(p3.z_step), 0.05)
            levels: list[float] = []
            z = top_off - z_step * 0.5
            guard = 0
            while z > bottom_z + z_step * 0.25 and guard < 3000:
                levels.append(z)
                z -= z_step
                guard += 1
            for level in levels:
                loops = contour_loops(field, zmap.x0, zmap.y0, cell, level)
                if not loops:
                    continue
                for loop in loops:
                    if len(loop) < 3:
                        continue
                    arr = np.array(loop, dtype=float)
                    # drop consecutive duplicates only (keep cell-resolution detail)
                    keep = [0]
                    for idx in range(1, len(arr)):
                        if math.hypot(arr[idx, 0] - arr[keep[-1], 0], arr[idx, 1] - arr[keep[-1], 1]) > 1e-6:
                            keep.append(idx)
                    arr = arr[keep]
                    if len(arr) < 3:
                        continue
                    zz = sample_bil(field, arr[:, 0], arr[:, 1])
                    ok = zz > floor_z - 1e-6
                    if not ok.all():
                        arr = arr[ok]
                        zz = zz[ok]
                        if len(arr) < 3:
                            continue
                    arr = np.vstack([arr, arr[:1]])
                    zz = np.append(zz, zz[0])
                    cxy, cz = _densify_run(arr, zz, lambda xs, ys: sample_bil(field, xs, ys), dev)
                    chain = np.column_stack([cxy, cz - H])
                    _emit_cut_chain(moves, st, chain, params)
    elif mode == "finish_project":
        field, reach = finish_field()
        mask = reach
        if not mask.any():
            tp.warnings.append("3D model is empty")
        else:
            region = _region_from_mask(mask, zmap)
            if not region.is_empty:
                step = max(stepover, 0.05)
                rings: list[list[Point]] = []
                g = region.buffer(-0.75 * cell, quad_segs=6)
                guard = 0
                while not g.is_empty and guard < 300:
                    for ring in _rings(g):
                        if len(ring) >= 3:
                            rings.append(ring)
                    g = g.buffer(-step, quad_segs=6)
                    guard += 1
                for ring in rings:
                    coords = ring + [ring[0]]
                    n = len(coords)
                    # resample to path_step pitch
                    pts: list[Point] = []
                    for a, b in zip(coords, coords[1:]):
                        seg = math.hypot(b[0] - a[0], b[1] - a[1])
                        k = max(1, int(math.ceil(seg / path_step)))
                        for i in range(k):
                            t = i / k
                            pts.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
                    arr = np.array(pts, dtype=float)
                    zz = sample_bil(field, arr[:, 0], arr[:, 1])
                    valid = zz > floor_z - 1e-6
                    if not valid.any():
                        continue
                    # close the loop
                    zz = np.append(zz, zz[0])
                    arr = np.vstack([arr, arr[:1]])
                    valid = np.append(valid, valid[0])
                    i = 0
                    npts = len(valid)
                    while i < npts:
                        if not valid[i]:
                            i += 1
                            continue
                        j = i
                        while j + 1 < npts and valid[j + 1]:
                            j += 1
                        if j > i:
                            cxy, cz = _densify_run(
                                arr[i : j + 1], zz[i : j + 1], lambda xs, ys: sample_bil(field, xs, ys), dev
                            )
                            chunk = np.column_stack([cxy, cz - H])
                            _emit_cut_chain(moves, st, chunk, params)
                        i = j + 1
    tp.moves = moves
    tp.sections = [sec]
    return tp


# --------------------------------------------------------------------------- checks


def check_3d(
    prog: GProgram,
    zmap: ZMap | None,
    cutter: Cutter,
    stock_top: float | None = None,
    fixtures: list[Fixture] | None = None,
    stickout: float = 0.0,
    holder_radius: float = 10.0,
    travel: tuple[float, float, float] | None = None,
    overcut_tol: float = 0.05,
    assembly: list[AssemblySegment] | None = None,
) -> list[Issue]:
    if travel is not None:
        limit_x, limit_y, limit_z = (float(v) for v in travel)
        z_lo, z_hi = -limit_z, limit_z
    else:
        limit_x = limit_y = 300.0
        z_lo, z_hi = -50.0, 100.0
    issues: list[Issue] = []
    H = zmap.height() if zmap is not None else 0.0
    if stock_top and zmap is not None and stock_top > H:
        H = float(stock_top)
    cell = zmap.cell if zmap is not None else 0.5
    tol = max(float(overcut_tol), 0.3 * cell)
    bottom = zmap.zmin() if zmap is not None and np.isfinite(zmap.bot).any() else 0.0
    air = _air_level(zmap) if zmap is not None else 0.0
    if zmap is None or stickout <= 0:
        segs: list[AssemblySegment] = []
    elif assembly is not None:
        segs = [s for s in assembly if s.radius > 1e-6]
    else:
        segs = (
            [AssemblySegment(float(holder_radius), float(stickout), float(stickout) + 1000.0, "holder")]
            if holder_radius > 1e-6
            else []
        )
    gouge = _field(offset_surface(zmap, cutter, 0.0)) if zmap is not None else None
    clear_fields: dict[float, np.ndarray] = {}
    for seg in segs:
        key = round(seg.radius, 4)
        if key not in clear_fields:
            clear_fields[key] = _field(offset_surface(zmap, Cutter(float(seg.radius), "flat", 0.0), 0.0))

    fix_polys = []
    for idx, fx in enumerate(fixtures or []):
        from shapely.geometry import box

        x0, x1 = sorted((float(fx.x0), float(fx.x1)))
        y0, y1 = sorted((float(fx.y0), float(fx.y1)))
        if x1 - x0 <= 1e-9 or y1 - y0 <= 1e-9:
            continue
        poly = box(x0, y0, x1, y1)
        if cutter.radius > 0:
            poly = poly.buffer(cutter.radius)
        fix_polys.append((idx + 1, float(fx.height), poly))
    hit_fixtures: set[int] = set()
    stock_x0 = zmap.x0 if zmap is not None else 0.0
    stock_y0 = zmap.y0 if zmap is not None else 0.0
    stock_x1 = zmap.x1 if zmap is not None else 0.0
    stock_y1 = zmap.y1 if zmap is not None else 0.0

    # sample every cutting move and evaluate the exact no-gouge / holder surfaces in one batch
    steps = prog.steps
    cut_cols: dict[int, np.ndarray] = {}
    for idx, st in enumerate(steps):
        if st.kind != "cut" or zmap is None:
            continue
        length = max(st.len_xy, abs(st.z1 - st.z0))
        n = max(2, min(24, int(math.ceil(length / max(cell * 0.5, 0.1))) + 1))
        cut_cols[idx] = np.array([point_on_step(st, k / (n - 1)) for k in range(n)], dtype=float)
    gouge_vals: dict[int, np.ndarray] = {}
    holder_vals: dict[int, np.ndarray] = {}
    if cut_cols:
        idxs = list(cut_cols)
        allc = np.vstack([cut_cols[i] for i in idxs])
        inside = (
            (allc[:, 0] >= stock_x0 - cell)
            & (allc[:, 0] <= stock_x1 + cell)
            & (allc[:, 1] >= stock_y0 - cell)
            & (allc[:, 1] <= stock_y1 + cell)
        )
        gs_all = np.full(len(allc), air)
        cs_all = {key: np.full(len(allc), air) for key in clear_fields}
        if inside.any():
            gs_all[inside] = sample_field(gouge, stock_x0, stock_y0, cell, allc[inside, 0], allc[inside, 1], fill=air)
            for key, arr in clear_fields.items():
                cs_all[key][inside] = sample_field(
                    arr, stock_x0, stock_y0, cell, allc[inside, 0], allc[inside, 1], fill=air
                )
        pos = 0
        for i in idxs:
            n = len(cut_cols[i])
            gouge_vals[i] = gs_all[pos : pos + n]
            if segs:
                holder_vals[i] = [(seg, cs_all[round(seg.radius, 4)][pos : pos + n]) for seg in segs]
            pos += n

    overcut_reported = 0
    rapid_reported = 0
    below_reported = 0
    last_overcut_line = -1
    last_holder_line = -1
    last_shank_line = -1
    last_rapid_line = -1
    last_below_line = -1
    need_stickout = 0.0
    need_flute = 0.0
    shank_flute = 0.0
    for idx, st in enumerate(steps):
        for fx, fy, fz in ((st.x0, st.y0, st.z0), (st.x1, st.y1, st.z1)):
            if abs(fx) > limit_x or abs(fy) > limit_y or fz < z_lo or fz > z_hi:
                issues.append(Issue(st.line_no, "error", "exceeds soft limits", "issue.limits"))
                break
        if fix_polys and min(st.z0, st.z1) < max(fh for _, fh, _ in fix_polys):
            for fno, fh, fpoly in fix_polys:
                if fno in hit_fixtures or min(st.z0, st.z1) >= fh - 1e-9:
                    continue
                geom = _below_geom(st, fh)
                if geom is not None and geom.intersects(fpoly):
                    hit_fixtures.add(fno)
                    issues.append(
                        Issue(
                            st.line_no,
                            "error",
                            f"tool hits fixture #{fno} below its height {fh:g} mm",
                            "issue.fixture",
                            {"n": fno, "height": f"{fh:g}"},
                        )
                    )
        if st.kind == "rapid":
            if st.len_xy > 0.5 and min(st.z0, st.z1) < -1e-6 and zmap is not None:
                xmin = min(st.x0, st.x1)
                xmax = max(st.x0, st.x1)
                ymin = min(st.y0, st.y1)
                ymax = max(st.y0, st.y1)
                if (
                    xmax > stock_x0 + cell * 1.5
                    and xmin < stock_x1 - cell * 1.5
                    and ymax > stock_y0 + cell * 1.5
                    and ymin < stock_y1 - cell * 1.5
                    and st.line_no != last_rapid_line
                ):
                    last_rapid_line = st.line_no
                    rapid_reported += 1
                    issues.append(
                        Issue(
                            st.line_no,
                            "error",
                            "rapid move below the stock top crosses the workpiece",
                            "issue3d.rapid_stock",
                        )
                    )
            continue
        if st.kind != "cut" or zmap is None:
            continue
        if min(st.z0, st.z1) < -H + bottom - 0.01 and st.line_no != last_below_line:
            last_below_line = st.line_no
            below_reported += 1
            issues.append(
                Issue(
                    st.line_no,
                    "warning",
                    f"cuts below stock bottom (Z < {-H + bottom:g})",
                    "issue3d.below_bottom",
                    {"depth": f"{-H + bottom:g}"},
                )
            )
        gs = gouge_vals[idx]
        hold = holder_vals.get(idx)
        n = len(gs)
        if hold:
            zmodel = st.z0 + (st.z1 - st.z0) * np.linspace(0.0, 1.0, n) + H
            for seg, vals in hold:
                mask = (vals > air + 1e-6) & (vals > zmodel + seg.bottom + tol)
                if not mask.any():
                    continue
                if seg.part == "shank":
                    need = float(np.max(vals[mask] - zmodel[mask]))
                    if need > need_flute:
                        need_flute = need
                        shank_flute = seg.bottom
                        last_shank_line = st.line_no
                else:
                    need = float(np.max(vals[mask] - zmodel[mask] - (seg.bottom - stickout)))
                    if need > need_stickout:
                        need_stickout = need
                        last_holder_line = st.line_no
        worst = 0.0
        for k in range(n):
            z = st.z0 + (st.z1 - st.z0) * (k / (n - 1))
            g = float(gs[k])
            if g <= air + 1e-6:
                continue
            depth = g - (z + H)
            if depth > tol and depth > worst:
                worst = depth
        if worst > 0 and st.line_no != last_overcut_line:
            last_overcut_line = st.line_no
            overcut_reported += 1
            issues.append(
                Issue(
                    st.line_no,
                    "error",
                    f"cuts below the model surface by {worst:.2f} mm",
                    "issue3d.overcut",
                    {"depth": f"{worst:.2f}"},
                )
            )
    if need_stickout > 0:
        need = float(math.ceil(need_stickout + HOLDER_MARGIN - 1e-9))
        if need <= stickout:
            need = float(math.floor(stickout)) + 1.0
        issues.append(
            Issue(
                last_holder_line,
                "error",
                f"holder hits the part - stick-out {stickout:g} mm is too short, use at least {need:g} mm",
                "issue3d.holder",
                {"stickout": f"{stickout:g}", "need": f"{need:g}"},
            )
        )
    if need_flute > 0:
        need_fl = float(math.ceil(need_flute + HOLDER_MARGIN - 1e-9))
        if need_fl <= shank_flute:
            need_fl = float(math.floor(shank_flute)) + 1.0
        issues.append(
            Issue(
                last_shank_line,
                "error",
                f"shank rubs the part - flute length {shank_flute:g} mm is too short, use at least {need_fl:g} mm",
                "issue3d.shank",
                {"flute": f"{shank_flute:g}", "need": f"{need_fl:g}"},
            )
        )
    if overcut_reported > 1:
        issues.append(
            Issue(
                last_overcut_line,
                "hint",
                f"{overcut_reported} cutting moves gouge the model",
                "issue3d.overcut_more",
                {"n": overcut_reported},
            )
        )
    for idx, (ln, msg) in enumerate(prog.warnings):
        key, kwargs = prog.warning_keys[idx] if idx < len(prog.warning_keys) else ("", {})
        issues.append(Issue(ln, "warning", msg, key, kwargs))
    issues.sort(key=lambda i: ({"error": 0, "warning": 1, "hint": 2}[i.severity], i.line_no))
    return issues


_MISSING = -1e12


# --------------------------------------------------------------------------- stock simulation


class StockSim:
    """Incremental stock removal simulation driven by program time."""

    def __init__(
        self,
        prog: GProgram,
        zmap: ZMap,
        cutter: Cutter,
        stock_top: float | None = None,
    ) -> None:
        self.prog = prog
        self.zmap = zmap
        self.cutter = cutter
        self.cell = zmap.cell
        self.x0 = zmap.x0
        self.y0 = zmap.y0
        H = zmap.height()
        if stock_top and stock_top > 0:
            H = max(float(stock_top), H)
        self.stock_top = H
        self.part_top = zmap.top.copy()
        self.part_bot = zmap.bot.copy()
        ny, nx = zmap.top.shape
        interior = np.zeros((ny, nx), dtype=bool)
        if nx > 2 and ny > 2:
            interior[1:-1, 1:-1] = True
        self._interior = interior
        self.stock = np.where(interior, H, np.nan)
        self.samples: list[tuple[float, float, float, float]] = []
        pitch = max(self.cell * 0.6, 0.08)
        cum = prog.cumulative
        for idx, st in enumerate(prog.steps):
            if st.kind != "cut":
                continue
            t0 = cum[idx - 1] if idx > 0 else 0.0
            t1 = cum[idx]
            total = max(st.len_xy, abs(st.z1 - st.z0))
            n = max(2, int(math.ceil(total / pitch)) + 1) if total > 1e-9 else 1
            for k in range(n):
                f = k / (n - 1) if n > 1 else 1.0
                x, y, z = point_on_step(st, f)
                self.samples.append((t0 + (t1 - t0) * f, x, y, z + H))
        self._cursor = 0
        self._t = 0.0

    @property
    def total_time(self) -> float:
        return float(self.prog.total_time)

    def reset(self) -> None:
        self.stock[:] = np.where(self._interior, self.stock_top, np.nan)
        self._cursor = 0
        self._t = 0.0

    def _apply_point(self, x: float, y: float, z_model: float) -> None:
        R = self.cutter.radius
        cell = self.cell
        ny, nx = self.stock.shape
        i0 = max(0, int(math.floor((x - self.x0 - R) / cell)))
        i1 = min(nx - 1, int(math.ceil((x - self.x0 + R) / cell)))
        j0 = max(0, int(math.floor((y - self.y0 - R) / cell)))
        j1 = min(ny - 1, int(math.ceil((y - self.y0 + R) / cell)))
        if i0 > i1 or j0 > j1:
            return
        xs = self.x0 + (np.arange(i0, i1 + 1) + 0.5) * cell
        ys = self.y0 + (np.arange(j0, j1 + 1) + 0.5) * cell
        d = np.hypot(xs[None, :] - x, ys[:, None] - y)
        inside = d <= R + 1e-9
        if not inside.any():
            return
        surf = z_model + self.cutter.height(d)
        sub = self.stock[j0 : j1 + 1, i0 : i1 + 1]
        sub[inside] = np.minimum(sub[inside], surf[inside])

    def set_time(self, t: float) -> None:
        t = max(0.0, float(t))
        if t < self._t - 1e-9:
            self.reset()
        n = len(self.samples)
        while self._cursor < n and self.samples[self._cursor][0] <= t + 1e-9:
            _ts, x, y, zm = self.samples[self._cursor]
            self._apply_point(x, y, zm)
            self._cursor += 1
        self._t = t

    def current_zmap(self) -> ZMap:
        return ZMap(self.zmap.x0, self.zmap.y0, self.cell, self.stock.copy(), np.zeros_like(self.stock))

    def metrics(self) -> dict:
        cell2 = self.cell * self.cell
        stock = self.stock
        inside = np.isfinite(stock)
        part_top = self.part_top
        mat = np.isfinite(part_top) & self._interior
        removed = float(np.nansum(self.stock_top - stock) * cell2) if inside.any() else 0.0
        dif = np.where(mat, part_top - stock, 0.0)
        over = mat & (dif > 0.05)
        overcut_vol = float(np.sum(np.where(over, dif, 0.0)) * cell2)
        target = np.where(mat, part_top, 0.0)
        resid = inside & self._interior & (stock > target + 0.05)
        residual_vol = float(np.sum(np.where(resid, stock - target, 0.0)) * cell2)
        return {
            "removed": removed,
            "overcut": overcut_vol,
            "residual": residual_vol,
            "overcut_cells": int(over.sum()),
            "residual_cells": int(resid.sum()),
        }
