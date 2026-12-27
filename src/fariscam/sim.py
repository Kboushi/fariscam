from __future__ import annotations

import re
from bisect import bisect_right
from dataclasses import dataclass, field
from math import acos, atan2, ceil, cos, hypot, pi, sin, sqrt

Point = tuple[float, float]

_RAPID_RATE = 4000.0  # assumed G0 speed (mm/min) for time estimates
_WORD = re.compile(r"([A-Z])\s*([-+]?(?:\d+\.?\d*|\.\d+))")
_PAREN = re.compile(r"\([^)]*\)")


@dataclass
class SimStep:
    line_no: int
    kind: str  # "rapid" | "cut" | "dwell"
    x0: float
    y0: float
    z0: float
    x1: float
    y1: float
    z1: float
    feed: float  # mm/min actually used for the estimate
    duration: float  # seconds
    xy: list[Point]  # XY polyline of the move (arcs discretized)
    len_xy: float = 0.0


@dataclass
class GProgram:
    steps: list[SimStep] = field(default_factory=list)
    warnings: list[tuple[int, str]] = field(default_factory=list)
    warning_keys: list[tuple[str, dict]] = field(default_factory=list)
    cumulative: list[float] = field(default_factory=list)
    total_time: float = 0.0
    cut_length: float = 0.0
    rapid_length: float = 0.0
    source: str = ""


@dataclass
class Issue:
    line_no: int
    severity: str  # "error" | "warning" | "hint"
    message: str
    key: str = ""
    kwargs: dict = field(default_factory=dict)


def _arc_points(
    x0: float, y0: float, x1: float, y1: float, i: float, j: float, r: float | None, cw: bool
) -> list[Point] | None:
    if r is not None and i == 0 and j == 0:
        dx, dy = x1 - x0, y1 - y0
        d = hypot(dx, dy)
        if d < 1e-12 or abs(r) < d / 2.0 - 1e-9:
            return None
        h = sqrt(max(r * r - (d / 2.0) ** 2, 0.0))
        mx, my = (x0 + x1) / 2.0, (y0 + y1) / 2.0
        ux, uy = -dy / d, dx / d
        c1 = (mx + ux * h, my + uy * h)
        c2 = (mx - ux * h, my - uy * h)

        def sweep_for(c: Point) -> float:
            a0 = atan2(y0 - c[1], x0 - c[0])
            a1 = atan2(y1 - c[1], x1 - c[0])
            return (a0 - a1) % (2 * pi) if cw else (a1 - a0) % (2 * pi)

        s1 = sweep_for(c1)
        if r > 0:
            cx, cy = c1 if s1 <= pi + 1e-9 else c2
        else:
            cx, cy = c1 if s1 >= pi - 1e-9 else c2
    else:
        cx, cy = x0 + i, y0 + j
    radius = hypot(x0 - cx, y0 - cy)
    if radius < 1e-12:
        return None
    a0 = atan2(y0 - cy, x0 - cx)
    a1 = atan2(y1 - cy, x1 - cx)
    if hypot(x1 - x0, y1 - y0) < 1e-9:
        sweep = 2 * pi  # full circle
    else:
        sweep = (a0 - a1) % (2 * pi) if cw else (a1 - a0) % (2 * pi)
    tol = 0.05
    ang_step = 2 * acos(max(-1.0, min(1.0, 1 - tol / max(radius, 1e-6))))
    ang_step = min(max(ang_step, pi / 90), pi / 9)
    n = max(2, min(720, ceil(sweep / ang_step)))
    pts: list[Point] = [(x0, y0)]
    sign = -1.0 if cw else 1.0
    for k in range(1, n):
        a = a0 + sign * sweep * k / n
        pts.append((cx + radius * cos(a), cy + radius * sin(a)))
    pts.append((x1, y1))
    return pts


def parse_gcode(text: str, source: str = "") -> GProgram:
    prog = GProgram(source=source)
    x = y = z = 0.0
    motion = 0
    absolute = True
    scale = 1.0
    feed: float | None = None
    spindle_on = False
    warned_plane = warned_feed = warned_spindle = False

    def warn(line_no: int, msg: str, key: str = "", **kwargs) -> None:
        prog.warnings.append((line_no, msg))
        prog.warning_keys.append((key, kwargs))

    for line_no, raw in enumerate(text.splitlines(), 1):
        line = _PAREN.sub(" ", raw)
        if ";" in line:
            line = line.split(";", 1)[0]
        line = line.strip().upper()
        if not line or line == "%":
            continue
        words = [(m.group(1), float(m.group(2))) for m in _WORD.finditer(line)]
        if not words:
            continue
        gcodes = [int(v) for l, v in words if l == "G"]
        mcodes = [int(v) for l, v in words if l == "M"]
        vals = {l: v for l, v in words if l not in ("G", "M", "N")}

        stop = False
        for m in mcodes:
            if m in (3, 4):
                spindle_on = True
            elif m == 5:
                spindle_on = False
            elif m in (2, 30):
                stop = True
            elif m not in (0, 1, 6, 7, 8, 9):
                warn(line_no, f"M{m} ignored", "warn.mcode_ignored", code=m)
        dwell = 0.0
        for g in gcodes:
            if g in (0, 1, 2, 3):
                motion = g
            elif g == 4:
                dwell = vals.get("P", 0.0)
            elif g in (17, 18, 19):
                if g != 17 and not warned_plane:
                    warn(line_no, "G18/G19 planes unsupported; treated as G17", "warn.plane")
                    warned_plane = True
            elif g == 20:
                scale = 25.4
            elif g == 21:
                scale = 1.0
            elif g == 90:
                absolute = True
            elif g == 91:
                absolute = False
            elif g in (40, 49, 54, 55, 56, 57, 58, 59, 61, 80, 94):
                pass
            elif g == 93:
                warn(line_no, "G93 inverse-time feed unsupported; using F rate", "warn.g93")
            else:
                warn(line_no, f"G{g} ignored", "warn.gcode_ignored", code=g)
        if "F" in vals:
            feed = vals["F"] * scale

        if dwell > 0:
            prog.steps.append(
                SimStep(line_no, "dwell", x, y, z, x, y, z, 0.0, dwell, [(x, y)], 0.0)
            )
        if stop or not any(k in vals for k in ("X", "Y", "Z")):
            if stop:
                break
            continue

        def target(axis: str, cur: float) -> float:
            if axis not in vals:
                return cur
            v = vals[axis] * scale
            return v if absolute else cur + v

        tx, ty, tz = target("X", x), target("Y", y), target("Z", z)

        if motion in (2, 3):
            i_off = vals.get("I", 0.0) * scale
            j_off = vals.get("J", 0.0) * scale
            r_val = vals.get("R")
            arc = _arc_points(
                x, y, tx, ty, i_off, j_off, r_val * scale if r_val is not None else None, motion == 2
            )
            if arc is None:
                warn(line_no, "invalid arc; treated as straight line", "warn.invalid_arc")
                motion_xy = [(x, y), (tx, ty)]
            else:
                motion_xy = arc
        else:
            motion_xy = [(x, y), (tx, ty)]

        len_xy = sum(hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(motion_xy, motion_xy[1:]))
        dz = tz - z
        length = hypot(len_xy, dz)
        if length < 1e-9:
            x, y, z = tx, ty, tz
            if stop:
                break
            continue

        if motion == 0:
            feed_used = _RAPID_RATE
            duration = length / feed_used * 60.0
            prog.steps.append(
                SimStep(line_no, "rapid", x, y, z, tx, ty, tz, feed_used, duration, motion_xy, len_xy)
            )
            prog.rapid_length += len_xy
        else:
            if feed is None:
                if not warned_feed:
                    warn(line_no, "feed rate never set; assuming F100", "warn.no_feed")
                    warned_feed = True
                feed_used = 100.0
            else:
                feed_used = feed
            if len_xy > 0.5 and not spindle_on and not warned_spindle:
                warn(line_no, "cutting before spindle start (M3)", "warn.no_spindle")
                warned_spindle = True
            duration = length / feed_used * 60.0
            prog.steps.append(
                SimStep(line_no, "cut", x, y, z, tx, ty, tz, feed_used, duration, motion_xy, len_xy)
            )
            prog.cut_length += len_xy

        x, y, z = tx, ty, tz
        if stop:
            break

    total = 0.0
    for st in prog.steps:
        total += st.duration
        prog.cumulative.append(total)
    prog.total_time = total
    return prog


def locate(prog: GProgram, t: float) -> tuple[int, float]:
    if not prog.steps:
        return 0, 0.0
    i = bisect_right(prog.cumulative, t)
    if i >= len(prog.steps):
        i = len(prog.steps) - 1
    prev = prog.cumulative[i - 1] if i > 0 else 0.0
    st = prog.steps[i]
    frac = 0.0 if st.duration <= 0 else min(1.0, max(0.0, (t - prev) / st.duration))
    return i, frac


def point_on_step(step: SimStep, frac: float) -> tuple[float, float, float]:
    z = step.z0 + (step.z1 - step.z0) * frac
    pts = step.xy
    total = step.len_xy
    if total <= 1e-12 or len(pts) < 2:
        return (step.x0, step.y0, z)
    target = total * frac
    acc = 0.0
    for a, b in zip(pts, pts[1:]):
        seg = hypot(b[0] - a[0], b[1] - a[1])
        if seg > 0 and acc + seg >= target:
            tt = (target - acc) / seg
            return (a[0] + (b[0] - a[0]) * tt, a[1] + (b[1] - a[1]) * tt, z)
        acc += seg
    return (step.x1, step.y1, z)


def build_material(part):
    from shapely.geometry import Polygon
    from shapely.ops import unary_union

    solids = []
    voids = []
    for loop in part.loops:
        if loop.kind in ("outer", "island"):
            poly = Polygon(loop.points)
            solids.append(poly if poly.is_valid else poly.buffer(0))
        elif loop.kind == "hole":
            poly = Polygon(loop.points)
            voids.append(poly if poly.is_valid else poly.buffer(0))
    if not solids:
        return None
    mat = unary_union(solids)
    if voids:
        mat = mat.difference(unary_union(voids))
    return mat


def check_program(
    prog: GProgram,
    part=None,
    cut_depth: float = 3.0,
    limit_xy: float = 300.0,
    z_min: float = -50.0,
    z_max: float = 100.0,
    travel: tuple[float, float, float] | None = None,
) -> list[Issue]:
    from shapely.geometry import LineString

    if travel is not None:
        limit_x, limit_y, limit_z = (float(v) for v in travel)
        z_lo, z_hi = -limit_z, limit_z
    else:
        limit_x = limit_y = limit_xy
        z_lo, z_hi = z_min, z_max
    issues: list[Issue] = []
    material = build_material(part) if part is not None and part.loops else None
    air_count = 0
    air_first = 0
    for st in prog.steps:
        for fx, fy, fz in ((st.x0, st.y0, st.z0), (st.x1, st.y1, st.z1)):
            if abs(fx) > limit_x or abs(fy) > limit_y or fz < z_lo or fz > z_hi:
                issues.append(Issue(st.line_no, "error", "exceeds soft limits", "issue.limits"))
                break
        if st.kind == "rapid":
            if st.len_xy > 0.5 and min(st.z0, st.z1) < 0:
                if material is not None:
                    if LineString(st.xy).intersects(material):
                        issues.append(
                            Issue(
                                st.line_no,
                                "error",
                                "rapid move below material top crosses the workpiece",
                                "issue.rapid_material",
                            )
                        )
                else:
                    issues.append(Issue(st.line_no, "error", "rapid XY move below Z0", "issue.rapid_z0"))
        elif st.kind == "cut":
            if min(st.z0, st.z1) < -cut_depth - 1e-6:
                issues.append(
                    Issue(
                        st.line_no,
                        "warning",
                        f"cuts below plate bottom (Z < -{cut_depth:g})",
                        "issue.below_bottom",
                        {"depth": f"{cut_depth:g}"},
                    )
                )
            if st.len_xy > 0.5 and st.z0 >= 0 and st.z1 >= 0:
                air_count += 1
                if not air_first:
                    air_first = st.line_no
    if air_count:
        issues.append(
            Issue(
                air_first,
                "hint",
                f"{air_count} cutting move(s) above the plate top (Z >= 0) cut air",
                "issue.air",
                {"n": air_count},
            )
        )
    for idx, (ln, msg) in enumerate(prog.warnings):
        key, kwargs = prog.warning_keys[idx] if idx < len(prog.warning_keys) else ("", {})
        issues.append(Issue(ln, "warning", msg, key, kwargs))
    issues.sort(key=lambda i: ({"error": 0, "warning": 1, "hint": 2}[i.severity], i.line_no))
    return issues
