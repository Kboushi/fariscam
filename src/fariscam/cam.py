from __future__ import annotations

from dataclasses import dataclass, field
from math import ceil, hypot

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


@dataclass
class Move:
    travel: bool  # True: G0 rapid, False: G1 feed
    x: float
    y: float
    z: float
    f: float | None = None


@dataclass
class Toolpath:
    moves: list[Move] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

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


def _emit_cut(
    moves: list[Move],
    pts: list[Point],
    closed: bool,
    z: float,
    plunge_f: float,
    tabs: list[tuple[float, float]] | None,
    tab_z: float | None,
    cur_xy: Point,
    cur_z: float,
) -> tuple[Point, float]:
    n = len(pts)
    if not closed:
        for p in pts[1:]:
            moves.append(Move(False, p[0], p[1], cur_z))
            cur_xy = p
        return cur_xy, cur_z

    seg_count = n
    cum = [0.0]
    for i in range(seg_count):
        a, b = pts[i], pts[(i + 1) % n]
        cum.append(cum[-1] + hypot(b[0] - a[0], b[1] - a[1]))
    bounds = sorted(v for iv in (tabs or []) for v in iv)

    def z_at(sv: float) -> float:
        if tabs and tab_z is not None:
            for s0, s1 in tabs:
                if s0 <= sv <= s1:
                    return max(z, tab_z)
        return z

    for i in range(seg_count):
        a, b = pts[i], pts[(i + 1) % n]
        s0, s1 = cum[i], cum[i + 1]
        seg_len = s1 - s0
        if seg_len <= 1e-12:
            continue
        cuts = [s0] + [bv for bv in bounds if s0 < bv < s1] + [s1]
        for j in range(len(cuts) - 1):
            sa, sb = cuts[j], cuts[j + 1]
            zn = z_at((sa + sb) / 2.0)
            t = (sb - s0) / seg_len
            px = a[0] + (b[0] - a[0]) * t
            py = a[1] + (b[1] - a[1]) * t
            if abs(zn - cur_z) > 1e-9:
                moves.append(Move(False, px, py, cur_z))
                moves.append(Move(False, px, py, zn, plunge_f))
                cur_z = zn
            else:
                moves.append(Move(False, px, py, cur_z))
            cur_xy = (px, py)
    return cur_xy, cur_z


def generate_toolpath(part, params: CamParams) -> Toolpath:
    r = params.tool_diameter / 2.0
    step = max(params.step_down, 1e-6)
    depths = [-min(params.cut_depth, i * step) for i in range(1, ceil(params.cut_depth / step - 1e-9) + 1)]

    tp = Toolpath()
    feats: list[tuple[str, list[Point], bool]] = []
    for loop in part.loops:
        if loop.kind == "open":
            feats.append(("open", list(loop.points), False))
            continue
        pts = _offset_loop(loop.kind, loop.points, r)
        if len(pts) < 3:
            tp.warnings.append(f"{loop.kind} loop skipped: too small for ⌀{params.tool_diameter:g} mm tool")
            continue
        feats.append((loop.kind, pts, True))

    ordered = _order_features(feats)
    moves = tp.moves
    cur_xy: Point = (0.0, 0.0)
    cur_z = params.safe_z
    tab_z = -(params.cut_depth - params.tab_thickness) if params.tab_thickness > 0 else None

    for kind, pts, closed in ordered:
        if closed:
            idx = min(range(len(pts)), key=lambda i: hypot(pts[i][0] - cur_xy[0], pts[i][1] - cur_xy[1]))
            pts = pts[idx:] + pts[:idx]
        elif hypot(pts[-1][0] - cur_xy[0], pts[-1][1] - cur_xy[1]) < hypot(
            pts[0][0] - cur_xy[0], pts[0][1] - cur_xy[1]
        ):
            pts = pts[::-1]

        tabs = None
        if closed and kind == "outer" and tab_z is not None and params.tab_count > 0 and params.tab_width > 0:
            tabs = _tab_intervals(pts, params.tab_count, params.tab_width)

        for z in depths:
            x0, y0 = pts[0]
            if cur_z < params.safe_z - 1e-9:
                moves.append(Move(True, cur_xy[0], cur_xy[1], params.safe_z))
                cur_z = params.safe_z
            moves.append(Move(True, x0, y0, cur_z))
            cur_xy = (x0, y0)
            moves.append(Move(False, x0, y0, z, params.plunge_rate))
            cur_z = z
            pass_tabs = tabs if (tabs and tab_z is not None and z <= tab_z + 1e-9) else None
            cur_xy, cur_z = _emit_cut(
                moves, pts, closed, z, params.plunge_rate, pass_tabs, tab_z, cur_xy, cur_z
            )
        moves.append(Move(True, cur_xy[0], cur_xy[1], params.safe_z))
        cur_z = params.safe_z

    return tp


def _sanitize_comment(text: str) -> str:
    return "".join(ch if ch not in "()\r\n" else " " for ch in text)


def to_gcode(tp: Toolpath, params: CamParams, title: str = "") -> str:
    lines = ["%", "( FarisCAM )"]
    if title:
        lines.append(f"( {_sanitize_comment(title)} )")
    lines += [
        f"( tool dia {params.tool_diameter:g} mm, depth {params.cut_depth:g} mm,"
        f" stepdown {params.step_down:g} mm )",
        f"( feed {params.feed_rate:g} mm/min, plunge {params.plunge_rate:g} mm/min,"
        f" tabs {params.tab_count} x {params.tab_width:g} x {params.tab_thickness:g} mm )",
        "G21",
        "G90",
        "G17",
        "G94",
        f"M3 S{params.spindle_rpm}",
        f"G0 Z{params.safe_z + 0.0:.3f}",
    ]
    cx = cy = cz = None
    cf = None
    for mv in tp.moves:
        x = round(mv.x, 3) + 0.0
        y = round(mv.y, 3) + 0.0
        z = round(mv.z, 3) + 0.0
        words: list[str] = []
        if cx is None or abs(x - cx) > 1e-9:
            words.append(f"X{x:.3f}")
        if cy is None or abs(y - cy) > 1e-9:
            words.append(f"Y{y:.3f}")
        if cz is None or abs(z - cz) > 1e-9:
            words.append(f"Z{z:.3f}")
        if mv.travel:
            if words:
                lines.append("G0 " + " ".join(words))
        else:
            if mv.f is not None and (cf is None or abs(mv.f - cf) > 1e-9):
                words.append(f"F{mv.f:g}")
                cf = mv.f
            if words:
                lines.append("G1 " + " ".join(words))
        cx, cy, cz = x, y, z
    if cz is None or abs(cz - (round(params.safe_z, 3) + 0.0)) > 1e-9:
        lines.append(f"G0 Z{params.safe_z + 0.0:.3f}")
    lines += ["M5", "M30", "%"]
    return "\n".join(lines) + "\n"
