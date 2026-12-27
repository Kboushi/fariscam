from __future__ import annotations

from dataclasses import dataclass, field
from math import cos, radians, sin


@dataclass
class Loop:
    points: list[tuple[float, float]]
    closed: bool
    kind: str = "open"  # outer | hole | island | open
    layer: str = "0"


def loop_role(loop: Loop) -> str:
    up = loop.layer.upper()
    if up.startswith("POCKET"):
        return "pocket"
    if up.startswith("DRILL"):
        return "drill"
    return "cut"


@dataclass
class Part:
    loops: list[Loop] = field(default_factory=list)
    source: str = ""

    def bbox(self) -> tuple[float, float, float, float]:
        xs = [p[0] for loop in self.loops for p in loop.points]
        ys = [p[1] for loop in self.loops for p in loop.points]
        if not xs:
            return (0.0, 0.0, 0.0, 0.0)
        return (min(xs), min(ys), max(xs), max(ys))

    def counts(self) -> dict[str, int]:
        counts = {"outer": 0, "hole": 0, "island": 0, "open": 0}
        for loop in self.loops:
            counts[loop.kind] = counts.get(loop.kind, 0) + 1
        return counts


def _classify(loops: list[Loop]) -> None:
    from shapely.geometry import Polygon

    closed = [l for l in loops if l.closed and len(l.points) >= 3]
    polys = {}
    for loop in closed:
        poly = Polygon(loop.points)
        polys[id(loop)] = poly if poly.is_valid else poly.buffer(0)
    order = sorted(closed, key=lambda l: polys[id(l)].area, reverse=True)
    for i, loop in enumerate(order):
        probe = polys[id(loop)].representative_point()
        depth = sum(1 for outer in order[:i] if polys[id(outer)].contains(probe))
        if depth == 0:
            loop.kind = "outer"
        else:
            loop.kind = "hole" if depth % 2 else "island"
    for loop in loops:
        if loop not in closed:
            loop.kind = "open"


_UNIT_TO_MM = {1: 25.4, 2: 304.8, 4: 1.0, 5: 10.0, 6: 1000.0}


def load_dxf(filename: str, chord_tol: float = 0.05) -> Part:
    import ezdxf
    from ezdxf import path as ezpath

    doc = ezdxf.readfile(filename)
    k = _UNIT_TO_MM.get(doc.header.get("$INSUNITS", 4), 1.0)
    loops: list[Loop] = []
    for entity in doc.modelspace():
        try:
            p = ezpath.make_path(entity)
        except (TypeError, ValueError):
            continue
        paths = list(p.sub_paths()) if p.has_sub_paths else [p]
        for sp in paths:
            pts = [(v.x * k, v.y * k) for v in sp.flattening(chord_tol)]
            if len(pts) < 2:
                continue
            closed = sp.is_closed
            if closed and len(pts) > 1 and _near(pts[0], pts[-1]):
                pts.pop()
            layer = str(entity.dxf.get("layer", "0"))
            loops.append(Loop(pts, closed, layer=layer))
    _classify(loops)
    return Part(loops, source=filename)


def _near(a: tuple[float, float], b: tuple[float, float], tol: float = 1e-6) -> bool:
    return abs(a[0] - b[0]) <= tol and abs(a[1] - b[1]) <= tol


def circle(cx: float, cy: float, r: float, seg: int = 64) -> list[tuple[float, float]]:
    return [
        (cx + r * cos(2 * 3.141592653589793 * i / seg), cy + r * sin(2 * 3.141592653589793 * i / seg))
        for i in range(seg)
    ]


def rounded_rect(
    cx: float, cy: float, w: float, h: float, r: float, arc_seg: int = 12
) -> list[tuple[float, float]]:
    hx, hy = w / 2 - r, h / 2 - r
    corners = [
        ((cx + hx, cy - hy), -90),
        ((cx + hx, cy + hy), 0),
        ((cx - hx, cy + hy), 90),
        ((cx - hx, cy - hy), 180),
    ]
    pts: list[tuple[float, float]] = []
    for (ccx, ccy), start in corners:
        for i in range(arc_seg + 1):
            a = radians(start + 90 * i / arc_seg)
            pts.append((ccx + r * cos(a), ccy + r * sin(a)))
    return pts


def demo_part() -> Part:
    from .examples import quad_plate

    return quad_plate()
