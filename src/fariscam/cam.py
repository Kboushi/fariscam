from __future__ import annotations

from bisect import bisect_right
from dataclasses import dataclass, field, replace
from math import atan2, ceil, hypot, pi, radians, tan

from .geometry import loop_role
from .tools import Tool, normalize_holder, normalize_tools, resolve_tools

Point = tuple[float, float]


@dataclass
class CamParams:
    tool_diameter: float = 3.0
    cut_depth: float = 3.0
    step_down: float = 1.0
    feed_rate: float = 800.0
    plunge_rate: float = 300.0
    spindle_rpm: int = 12000
    safe_z: float = 5.0
    tab_count: int = 4
    tab_width: float = 6.0
    tab_thickness: float = 0.8
    entry: str = "ramp"  # "ramp" | "plunge"
    ramp_angle: float = 5.0
    lead_length: float = 1.0
    pocket_depth: float = 2.0
    pocket_stepover: float = 0.45
    drill_peck: float = 1.0
    arc_tolerance: float = 0.02
    flutes: int = 2
    stickout: float = 15.0
    flute_length: float = 12.0
    shank_diameter: float = 0.0  # 0 = same as the cutter diameter
    holder: str = "er11"
    material: str = "carbon"
    tools: list[Tool] = field(default_factory=list)
    tool_cut: int = 0  # 0 = primary T1 (tool_diameter / flutes above)
    tool_pocket: int = 0
    tool_drill: int = 0

    def __post_init__(self) -> None:
        if self.tools:
            self.tools = normalize_tools(self.tools)
        self.holder = normalize_holder(self.holder)


@dataclass
class Move:
    travel: bool  # True: G0 rapid, False: G1 feed
    x: float
    y: float
    z: float
    f: float | None = None
    arc: tuple[float, float] | None = None  # (I, J) offsets from start point
    cw: bool = False


@dataclass
class ToolSection:
    tool: Tool
    moves: list[Move] = field(default_factory=list)


@dataclass
class Toolpath:
    moves: list[Move] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    sections: list[ToolSection] = field(default_factory=list)

    def cut_length(self) -> float:
        total = 0.0
        px, py = self.moves[0].x, self.moves[0].y
        for mv in self.moves:
            if not mv.travel:
                total += hypot(mv.x - px, mv.y - py)
            px, py = mv.x, mv.y
        return total


def _signed_area(pts: list[Point]) -> float:
    a = 0.0
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        a += x0 * y1 - x1 * y0
    return a / 2.0


def _offset_loop(kind: str, points: list[Point], r: float) -> list[Point]:
    from shapely.geometry import Polygon

    poly = Polygon(points)
    if not poly.is_valid:
        poly = poly.buffer(0)
    # holes: tool centre path is offset inward; outer/island: outward
    grown = poly.buffer(-r if kind == "hole" else r, quad_segs=8)
    if grown.is_empty:
        return []
    ring = list(grown.exterior.coords)[:-1]
    # climb milling: outer/island CCW, holes CW
    want_ccw = kind != "hole"
    if (_signed_area(ring) > 0) != want_ccw:
        ring.reverse()
    return ring


def _perimeter(pts: list[Point]) -> float:
    n = len(pts)
    return sum(hypot(pts[(i + 1) % n][0] - pts[i][0], pts[(i + 1) % n][1] - pts[i][1]) for i in range(n))


def _tab_intervals(pts: list[Point], count: int, width: float) -> list[tuple[float, float]]:
    length = _perimeter(pts)
    if length <= 0:
        return []
    spacing = length / count
    half = min(width / 2.0, spacing * 0.45)
    return [((k + 0.5) * spacing - half, (k + 0.5) * spacing + half) for k in range(count)]


def _depths(total: float, step: float) -> list[float]:
    step = max(step, 1e-6)
    return [-min(total, i * step) for i in range(1, ceil(total / step - 1e-9) + 1)]


def _dedupe(points: list[Point]) -> list[Point]:
    out: list[Point] = []
    for p in points:
        if not out or hypot(p[0] - out[-1][0], p[1] - out[-1][1]) > 1e-9:
            out.append(p)
    return out


def _closed_path(pts: list[Point], lead: float) -> tuple[list[Point], float, float, list[Point]]:
    """Rotate a closed loop to start inside its longest segment.

    Returns (path, loop_s0, loop_len, ref): path is the open polyline to trace
    (with tangent lead-in/out of at most 45% of the longest segment), loop_s0 is
    the arclength along path where the loop starts, loop_len its perimeter, and
    ref the loop vertices ordered from the loop start (for tab placement).
    """
    n = len(pts)
    best = max(
        range(n),
        key=lambda k: hypot(pts[(k + 1) % n][0] - pts[k][0], pts[(k + 1) % n][1] - pts[k][1]),
    )
    a, b = pts[best], pts[(best + 1) % n]
    seg = hypot(b[0] - a[0], b[1] - a[1])
    mx, my = (a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0
    rot = pts[best + 1 :] + pts[: best + 1]  # b ... a
    loop_len = _perimeter(rot)
    eff = min(max(lead, 0.0), 0.45 * seg)
    if eff > 1e-9 and seg > 1e-9:
        ux, uy = (b[0] - a[0]) / seg, (b[1] - a[1]) / seg
        lead_in = (mx - ux * eff, my - uy * eff)
        lead_out = (mx + ux * eff, my + uy * eff)
        path = _dedupe([lead_in, (mx, my)] + rot + [(mx, my), lead_out])
        return path, eff + seg / 2.0, loop_len, [(mx, my)] + rot
    path = _dedupe(rot + [rot[0]])
    return path, 0.0, loop_len, rot


def _order_features(
    feats: list[tuple[str, list[Point], bool]],
) -> list[tuple[str, list[Point], bool]]:
    priority = {"hole": 0, "island": 1, "open": 2, "outer": 3}
    remaining = list(feats)
    ordered: list[tuple[str, list[Point], bool]] = []
    cur = (0.0, 0.0)
    while remaining:
        best = min(priority[f[0]] for f in remaining)
        group = [f for f in remaining if priority[f[0]] == best]
        pick = min(
            group,
            key=lambda f: min(
                hypot(p[0] - cur[0], p[1] - cur[1]) for p in (f[1][0], f[1][-1])
            ),
        )
        ordered.append(pick)
        remaining.remove(pick)
        pts = pick[1]
        cur = pts[-1] if not pick[2] else pts[0]
    return ordered


def _rapid(moves: list[Move], st: list[float], x: float, y: float, z: float, safe_z: float) -> None:
    """Move to (x, y, z) keeping any XY travel at safe height, then Z vertically."""
    cx, cy, cz = st
    if abs(cz - safe_z) > 1e-9:
        moves.append(Move(True, cx, cy, safe_z))
        cz = safe_z
    if abs(cx - x) > 1e-9 or abs(cy - y) > 1e-9:
        moves.append(Move(True, x, y, safe_z))
        cx, cy = x, y
    if abs(cz - z) > 1e-9:
        moves.append(Move(True, x, y, z))
        cz = z
    st[:] = [cx, cy, cz]


def _emit_path(
    moves: list[Move],
    path: list[Point],
    z_target: float,
    z_start: float,
    params: CamParams,
    loop_s0: float,
    tabs: list[tuple[float, float]] | None,
    tab_z: float | None,
    cur_z: float,
) -> float:
    """Trace path at depth z_target, entering from z_start (plunge or ramp)."""
    total = 0.0
    cum = [0.0]
    for a, b in zip(path, path[1:]):
        total += hypot(b[0] - a[0], b[1] - a[1])
        cum.append(total)
    if total <= 1e-12:
        return cur_z
    ramp_len = 0.0
    drop = z_start - z_target
    if params.entry == "ramp" and drop > 1e-9:
        ang = radians(max(params.ramp_angle, 0.5))
        ramp_len = min(drop / tan(ang), total)
    feed = params.feed_rate
    plunge_f = params.plunge_rate
    bounds: list[tuple[float, float]] = []
    crit = set(cum)
    if ramp_len > 0:
        crit.add(ramp_len)
    if tabs and tab_z is not None:
        for t0, t1 in tabs:
            s0 = min(max(loop_s0 + t0, 0.0), total)
            s1 = min(max(loop_s0 + t1, 0.0), total)
            if s1 > s0:
                bounds.append((s0, s1))
                crit.add(s0)
                crit.add(s1)
    cs = sorted(crit)

    def z_descent(s: float) -> float:
        if ramp_len <= 0:
            return z_target
        return z_start + (z_target - z_start) * min(1.0, s / ramp_len)

    def point_at(s: float) -> Point:
        k = bisect_right(cum, s) - 1
        if k >= len(path) - 1:
            return path[-1]
        a, b = path[k], path[k + 1]
        span = cum[k + 1] - cum[k]
        t = 0.0 if span <= 1e-12 else (s - cum[k]) / span
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

    cz = cur_z
    for i in range(len(cs) - 1):
        sa, sb = cs[i], cs[i + 1]
        if sb - sa < 1e-12:
            continue
        za = z_descent(sa)
        zb = z_descent(sb)
        if bounds and tab_z is not None and any(a <= (sa + sb) / 2.0 <= b for a, b in bounds):
            za = max(za, tab_z)
            zb = max(zb, tab_z)
        pa, pb = point_at(sa), point_at(sb)
        if abs(za - cz) > 1e-9:
            moves.append(Move(False, pa[0], pa[1], za, plunge_f))
            cz = za
        moves.append(Move(False, pb[0], pb[1], zb, feed))
        cz = zb
    return cz


def _cut_path(
    moves: list[Move],
    st: list[float],
    path: list[Point],
    loop_s0: float,
    params: CamParams,
    depths: list[float],
    tabs: list[tuple[float, float]] | None = None,
    tab_z: float | None = None,
) -> None:
    z_prev = 0.0
    for z in depths:
        _rapid(moves, st, path[0][0], path[0][1], z_prev, params.safe_z)
        pass_tabs = tabs if (tabs and tab_z is not None and z <= tab_z + 1e-9) else None
        cz = _emit_path(moves, path, z, z_prev, params, loop_s0, pass_tabs, tab_z, st[2])
        st[:] = [path[-1][0], path[-1][1], cz]
        moves.append(Move(True, path[-1][0], path[-1][1], params.safe_z))
        st[2] = params.safe_z
        z_prev = z


def _emit_drill(moves: list[Move], st: list[float], x: float, y: float, depth: float, params: CamParams) -> None:
    safe = params.safe_z
    _rapid(moves, st, x, y, 0.0, safe)
    peck = max(params.drill_peck, 0.1)
    z = 0.0
    while z > -depth + 1e-9:
        nz = max(z - peck, -depth)
        moves.append(Move(False, x, y, nz, params.plunge_rate))
        st[2] = nz
        if nz > -depth + 1e-9:
            moves.append(Move(True, x, y, 0.0))
            st[2] = 0.0
        z = nz
    moves.append(Move(True, x, y, safe))
    st[2] = safe


def _pocket_region(part):
    """Return (region, island_ids): pocket area minus islands, plus ids of loops kept standing."""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union

    pockets = []
    for loop in part.loops:
        if loop.closed and loop_role(loop) == "pocket" and len(loop.points) >= 3:
            poly = Polygon(loop.points)
            pockets.append(poly if poly.is_valid else poly.buffer(0))
    if not pockets:
        return None, set()
    region = unary_union(pockets)
    islands = []
    island_ids = set()
    for loop in part.loops:
        if loop.closed and loop_role(loop) != "pocket" and len(loop.points) >= 3:
            poly = Polygon(loop.points)
            poly = poly if poly.is_valid else poly.buffer(0)
            if not poly.is_empty and region.contains(poly.representative_point()):
                islands.append(poly)
                island_ids.add(id(loop))
    if islands:
        region = region.difference(unary_union(islands))
    return region, island_ids


def _rings(geom) -> list[list[Point]]:
    if geom.geom_type == "Polygon":
        polys = [geom]
    elif geom.geom_type in ("MultiPolygon", "GeometryCollection"):
        polys = [g for g in geom.geoms if g.geom_type == "Polygon"]
    else:
        return []
    out: list[list[Point]] = []
    for p in polys:
        out.append([(x, y) for x, y in p.exterior.coords[:-1]])
        for it in p.interiors:
            out.append([(x, y) for x, y in it.coords[:-1]])
    return out


def _drill_centers(part) -> list[Point]:
    from shapely.geometry import Polygon

    out: list[Point] = []
    for loop in part.loops:
        if loop.closed and loop_role(loop) == "drill" and len(loop.points) >= 3:
            poly = Polygon(loop.points)
            if not poly.is_valid:
                poly = poly.buffer(0)
            if poly.is_empty:
                continue
            c = poly.centroid
            if not poly.contains(c):
                c = poly.representative_point()
            out.append((c.x, c.y))
    return out


def _emit_group(
    moves: list[Move],
    warnings: list[str],
    st: list[float],
    part,
    region,
    island_ids: set[int],
    params: CamParams,
    roles: set[str],
) -> None:
    r = params.tool_diameter / 2.0
    safe = params.safe_z

    # 1. drills (nearest-neighbour order)
    if "drill" in roles:
        remaining = list(_drill_centers(part))
        while remaining:
            idx = min(
                range(len(remaining)),
                key=lambda k: hypot(remaining[k][0] - st[0], remaining[k][1] - st[1]),
            )
            x, y = remaining.pop(idx)
            _emit_drill(moves, st, x, y, params.cut_depth, params)

    # 2. pockets: concentric rings from the inside out
    if "pocket" in roles and region is not None and not region.is_empty:
        stepover = max(params.pocket_stepover, 0.05) * params.tool_diameter
        levels = []
        g = region.buffer(-r, quad_segs=8)
        guard = 0
        while not g.is_empty and guard < 500:
            levels.append(g)
            g = g.buffer(-stepover, quad_segs=8)
            guard += 1
        if not levels:
            warnings.append(f"pocket skipped: too small for ⌀{params.tool_diameter:g} mm tool")
        else:
            rings: list[list[Point]] = []
            for g in reversed(levels):
                for ring in _rings(g):
                    if len(ring) >= 3:
                        rings.append(ring)
            depths = _depths(params.pocket_depth, params.step_down)
            for ring in rings:
                path, loop_s0, _len, _ref = _closed_path(ring, params.lead_length)
                # rotate ring so the nearest point to the tool is not required; keep deterministic
                _cut_path(moves, st, path, loop_s0, params, depths)

    # 3. through-cuts and open lines
    if "cut" not in roles:
        return
    feats: list[tuple[str, list[Point], bool]] = []
    for loop in part.loops:
        if not loop.closed:
            feats.append(("open", list(loop.points), False))
            continue
        if loop_role(loop) in ("pocket", "drill") or id(loop) in island_ids:
            continue
        pts = _offset_loop(loop.kind, loop.points, r)
        if len(pts) < 3:
            warnings.append(f"{loop.kind} loop skipped: too small for ⌀{params.tool_diameter:g} mm tool")
            continue
        feats.append((loop.kind, pts, True))

    ordered = _order_features(feats)
    tab_z = -(params.cut_depth - params.tab_thickness) if params.tab_thickness > 0 else None
    depths = _depths(params.cut_depth, params.step_down)
    for kind, pts, closed in ordered:
        if closed:
            path, loop_s0, _len, ref = _closed_path(pts, params.lead_length)
            tabs = None
            if kind == "outer" and tab_z is not None and params.tab_count > 0 and params.tab_width > 0:
                tabs = _tab_intervals(ref, params.tab_count, params.tab_width)
            _cut_path(moves, st, path, loop_s0, params, depths, tabs, tab_z)
            continue
        if len(pts) < 2:
            continue
        if hypot(pts[-1][0] - st[0], pts[-1][1] - st[1]) < hypot(pts[0][0] - st[0], pts[0][1] - st[1]):
            pts = pts[::-1]
        path = _dedupe(list(pts))
        if len(path) < 2:
            continue
        lead = min(max(params.lead_length, 0.0), 0.45 * hypot(path[1][0] - path[0][0], path[1][1] - path[0][1]))
        if lead > 1e-9:
            d0 = hypot(path[1][0] - path[0][0], path[1][1] - path[0][1])
            u0x, u0y = (path[1][0] - path[0][0]) / d0, (path[1][1] - path[0][1]) / d0
            d1 = hypot(path[-1][0] - path[-2][0], path[-1][1] - path[-2][1])
            u1x, u1y = (path[-1][0] - path[-2][0]) / d1, (path[-1][1] - path[-2][1]) / d1
            path = _dedupe(
                [(path[0][0] - u0x * lead, path[0][1] - u0y * lead)]
                + path
                + [(path[-1][0] + u1x * lead, path[-1][1] + u1y * lead)]
            )
        _cut_path(moves, st, path, 0.0, params, depths)


def generate_toolpath(part, params: CamParams) -> Toolpath:
    tp = Toolpath()
    st: list[float] = [0.0, 0.0, params.safe_z]
    region, island_ids = _pocket_region(part)
    assign = resolve_tools(params)
    groups: dict[int, tuple[Tool, set[str]]] = {}
    for role in ("drill", "pocket", "cut"):
        tool = assign[role]
        if tool.number not in groups:
            groups[tool.number] = (tool, set())
        groups[tool.number][1].add(role)
    for number in sorted(groups):
        tool, roles = groups[number]
        sec = ToolSection(tool)
        sub = params
        if tool.diameter != params.tool_diameter or tool.flutes != params.flutes:
            sub = replace(params, tool_diameter=tool.diameter, flutes=tool.flutes)
        _emit_group(sec.moves, tp.warnings, st, part, region, island_ids, sub, roles)
        if sec.moves:
            tp.sections.append(sec)
            tp.moves.extend(sec.moves)
    return tp


def _sanitize_comment(text: str) -> str:
    return "".join(ch if ch not in "()\r\n" else " " for ch in text)


def _circumcircle(a: Point, b: Point, c: Point) -> tuple[float, float, float] | None:
    ax, ay = a
    bx, by = b
    cx, cy = c
    d = 2.0 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-12:
        return None
    a2 = ax * ax + ay * ay
    b2 = bx * bx + by * by
    c2 = cx * cx + cy * cy
    ux = (a2 * (by - cy) + b2 * (cy - ay) + c2 * (ay - by)) / d
    uy = (a2 * (cx - bx) + b2 * (ax - cx) + c2 * (bx - ax)) / d
    return ux, uy, hypot(ax - ux, ay - uy)


def _lsq_circle(pts: list[Point]) -> tuple[float, float, float] | None:
    """Least-squares circle fit (Kasa) through pts."""
    n = len(pts)
    sx = sy = sxx = syy = sxy = sxz = syz = sz = 0.0
    for x, y in pts:
        z = x * x + y * y
        sx += x
        sy += y
        sxx += x * x
        syy += y * y
        sxy += x * y
        sxz += x * z
        syz += y * z
        sz += z
    # solve [sxx sxy sx; sxy syy sy; sx sy n] * [a b c]^T = [sxz syz sz]^T
    m = [[sxx, sxy, sx, -sxz], [sxy, syy, sy, -syz], [sx, sy, float(n), -sz]]
    for col in range(3):
        piv = max(range(col, 3), key=lambda r: abs(m[r][col]))
        if abs(m[piv][col]) < 1e-12:
            return None
        m[col], m[piv] = m[piv], m[col]
        pv = m[col][col]
        m[col] = [v / pv for v in m[col]]
        for r in range(3):
            if r != col and abs(m[r][col]) > 0.0:
                f = m[r][col]
                m[r] = [v - f * w for v, w in zip(m[r], m[col])]
    a, b, c = m[0][3], m[1][3], m[2][3]
    cx, cy = -a / 2.0, -b / 2.0
    r2 = cx * cx + cy * cy - c
    if r2 <= 0:
        return None
    return cx, cy, r2**0.5


def _fit_arcs(moves: list[Move], tol: float) -> list[Move]:
    """Replace runs of straight cutting moves lying on a circle by G2/G3 arcs."""
    out: list[Move] = []
    n = len(moves)
    i = 0
    while i < n:
        mv = moves[i]
        if (
            i == 0
            or mv.travel
            or mv.arc is not None
            or mv.f is None
            or hypot(mv.x - moves[i - 1].x, mv.y - moves[i - 1].y) <= 1e-9
        ):
            out.append(mv)
            i += 1
            continue
        f0, z0 = mv.f, mv.z
        pts: list[Point] = [(moves[i - 1].x, moves[i - 1].y)]
        k = i
        while k < n:
            m = moves[k]
            if m.travel or m.arc is not None or m.f != f0 or abs(m.z - z0) > 1e-9:
                break
            if hypot(m.x - pts[-1][0], m.y - pts[-1][1]) <= 1e-9:
                break
            pts.append((m.x, m.y))
            k += 1
        if len(pts) < 3:
            out.extend(moves[i:k])
            i = k
            continue
        a = 0
        while a < len(pts) - 1:
            best: tuple[int, float, float, bool] | None = None
            if a + 3 < len(pts):
                circ = _circumcircle(pts[a], pts[a + 1], pts[a + 2])
                if circ is not None and circ[2] <= 5000.0:
                    cx, cy, r = circ
                    cr = (pts[a + 1][0] - pts[a][0]) * (pts[a + 2][1] - pts[a + 1][1]) - (
                        pts[a + 1][1] - pts[a][1]
                    ) * (pts[a + 2][0] - pts[a + 1][0])
                    if abs(cr) > 1e-9:
                        ccw = cr > 0
                        ang_prev = atan2(pts[a][1] - cy, pts[a][0] - cx)
                        total = 0.0
                        b = a
                        while b + 1 < len(pts):
                            p = pts[b + 1]
                            if abs(hypot(p[0] - cx, p[1] - cy) - r) > tol:
                                break
                            ang = atan2(p[1] - cy, p[0] - cx)
                            dlt = ang - ang_prev
                            while dlt > pi:
                                dlt -= 2 * pi
                            while dlt < -pi:
                                dlt += 2 * pi
                            if ccw:
                                if dlt <= 1e-7:
                                    break
                                step = dlt
                            else:
                                if dlt >= -1e-7:
                                    break
                                step = -dlt
                            if total + step > 2 * pi - 0.05:
                                break
                            total += step
                            ang_prev = ang
                            b += 1
                        if b >= a + 3:
                            refit = _lsq_circle(pts[a : b + 1])
                            if refit is not None and all(
                                abs(hypot(q[0] - refit[0], q[1] - refit[1]) - refit[2]) <= tol
                                for q in pts[a : b + 1]
                            ):
                                cx, cy = refit[0], refit[1]
                                sweep = 0.0
                                prev_a = atan2(pts[a][1] - cy, pts[a][0] - cx)
                                for q in pts[a + 1 : b + 1]:
                                    ang = atan2(q[1] - cy, q[0] - cx)
                                    dlt = ang - prev_a
                                    while dlt > pi:
                                        dlt -= 2 * pi
                                    while dlt < -pi:
                                        dlt += 2 * pi
                                    sweep += dlt
                                    prev_a = ang
                                if 1e-6 < abs(sweep) < 2 * pi - 0.05:
                                    best = (b, cx, cy, sweep < 0)
            if best is None:
                out.append(Move(False, pts[a + 1][0], pts[a + 1][1], z0, f0))
                a += 1
            else:
                b, cx, cy, cw = best
                out.append(
                    Move(
                        False,
                        pts[b][0],
                        pts[b][1],
                        z0,
                        f0,
                        (cx - pts[a][0], cy - pts[a][1]),
                        cw,
                    )
                )
                a = b
        i = k
    return out


def to_gcode(
    tp: Toolpath,
    params: CamParams,
    title: str = "",
    post: str = "grbl",
    program_number: int = 1000,
    use_m6: bool = False,
) -> str:
    from .post import to_gcode as _post_gcode

    return _post_gcode(
        tp,
        params,
        title=title,
        post=post,
        program_number=program_number,
        use_m6=use_m6,
    )
