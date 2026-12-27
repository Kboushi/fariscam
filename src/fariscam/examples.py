from __future__ import annotations

from collections.abc import Callable
from math import cos, pi, radians, sin, sqrt

from .geometry import Loop, Part, _classify, circle, rounded_rect

_ID_LABEL = {
    "quad_plate": "90 × 70 mm quad plate",
    "honeycomb": "honeycomb lightening panel",
    "gear": "spur gear",
    "robot_arm": "robot arm link",
    "truss": "hex truss bracket",
    "wrench": "open-end wrench",
}


def _rotate(points: list[tuple[float, float]], cx: float, cy: float, deg: float) -> list[tuple[float, float]]:
    a = radians(deg)
    ca, sa = cos(a), sin(a)
    return [
        (cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca)
        for x, y in points
    ]


def _poly_loop(geom, closed: bool = True) -> Loop:
    from shapely.geometry import Polygon

    if isinstance(geom, Polygon):
        geom = geom.buffer(0)
        pts = [(x, y) for x, y in geom.exterior.coords[:-1]]
    else:
        pts = [(x, y) for x, y in geom.coords]
    return Loop(pts, closed)


def _rounded_polygon(points: list[tuple[float, float]], r: float) -> list[tuple[float, float]]:
    from shapely.geometry import Polygon

    poly = Polygon(points).buffer(0)
    rounded = poly.buffer(-r, join_style="round").buffer(r, join_style="round")
    return [(x, y) for x, y in rounded.exterior.coords[:-1]]


def quad_plate() -> Part:
    loops = [
        Loop(rounded_rect(0, 0, 90, 70, 11), True),
        Loop(circle(0, 0, 10), True),
    ]
    for sx in (-15, 15):
        for sy in (-15, 15):
            loops.append(Loop(circle(sx, sy, 1.7), True))
    for sx in (-31, 31):
        loops.append(Loop(rounded_rect(sx, 0, 20, 10, 5), True))
    _classify(loops)
    return Part(loops, source="Demo: quad_plate")


def honeycomb() -> Part:
    w, h = 160.0, 100.0
    loops = [Loop(rounded_rect(0, 0, w, h, 12), True)]
    r = 7.0
    dx = sqrt(3.0) * r
    dy = 1.5 * r
    corners = [(-65, -41), (-65, 41), (65, -41), (65, 41)]
    hexagon = [(r * cos(radians(30 + 60 * k)), r * sin(radians(30 + 60 * k))) for k in range(6)]
    row = 0
    y = -(h / 2 - 12)
    while y <= h / 2 - 12 + 1e-6:
        offset = dx / 2 if row % 2 else 0.0
        x = -(w / 2 - 13) + offset
        while x <= w / 2 - 13 + 1e-6:
            cx, cy = x, y
            # keep hexes clear of the rounded corners and corner mounting holes
            hx, hy = w / 2 - 12, h / 2 - 12
            px, py = abs(cx) - hx, abs(cy) - hy
            in_corner = px <= 0 or py <= 0 or sqrt(max(px, 0) ** 2 + max(py, 0) ** 2) <= 12 - r - 2
            near_hole = any(sqrt((cx - bx) ** 2 + (cy - by) ** 2) < r + 2.6 + 2.0 for bx, by in corners)
            if in_corner and not near_hole:
                loops.append(Loop([(cx + u, cy + v) for u, v in hexagon], True))
            x += dx
        y += dy
        row += 1
    for bx, by in corners:
        loops.append(Loop(circle(bx, by, 2.6, 24), True))
    _classify(loops)
    return Part(loops, source="Demo: honeycomb")


def gear() -> Part:
    teeth = 14
    r_out, r_root = 46.0, 38.0
    pts: list[tuple[float, float]] = []
    for i in range(teeth):
        a0 = 2 * pi * i / teeth
        for frac, rad in ((0.0, r_root), (0.14, r_out), (0.36, r_out), (0.5, r_root)):
            a = a0 + 2 * pi * frac / teeth
            pts.append((rad * cos(a), rad * sin(a)))
    loops = [Loop(pts, True), Loop(circle(0, 0, 8.0), True)]
    for k in range(5):
        a = radians(90 + 72 * k)
        loops.append(Loop(circle(26 * cos(a), 26 * sin(a), 6.5), True))
    _classify(loops)
    return Part(loops, source="Demo: gear")


def robot_arm() -> Part:
    loops = [Loop(rounded_rect(0, 0, 180, 44, 22), True)]
    for sx in (-56, 56):
        loops.append(Loop(circle(sx, 0, 13), True))
        for k in range(6):
            a = radians(30 + 60 * k)
            loops.append(Loop(circle(sx + 19 * cos(a), 19 * sin(a), 2.4, 24), True))
    loops.append(Loop(_rotate(rounded_rect(-20, 0, 20, 9, 4.5), -20, 0, 28), True))
    loops.append(Loop(_rotate(rounded_rect(20, 0, 20, 9, 4.5), 20, 0, -28), True))
    _classify(loops)
    return Part(loops, source="Demo: robot_arm")


def truss() -> Part:
    R = 85.0
    loops = [Loop([(R * cos(radians(90 + 60 * k)), R * sin(radians(90 + 60 * k))) for k in range(6)], True)]
    loops.append(Loop(circle(0, 0, 16), True))
    for k in range(6):
        a = radians(90 + 60 * k)
        ux, uy = cos(a), sin(a)
        vx, vy = -uy, ux
        cx, cy = 48 * ux, 48 * uy
        tri = [
            (cx + 17 * ux, cy + 17 * uy),
            (cx - 13 * ux + 15 * vx, cy - 13 * uy + 15 * vy),
            (cx - 13 * ux - 15 * vx, cy - 13 * uy - 15 * vy),
        ]
        loops.append(Loop(_rounded_polygon(tri, 2.5), True))
    for k in range(6):
        a = radians(60 * k)
        loops.append(Loop(circle(65 * cos(a), 65 * sin(a), 2.6, 24), True))
    _classify(loops)
    return Part(loops, source="Demo: truss")


def wrench() -> Part:
    from shapely.geometry import Point, Polygon, box
    from shapely.ops import unary_union

    handle = Polygon(rounded_rect(0, 0, 136, 22, 11))
    heads = unary_union([Point(-72, 0).buffer(23), Point(72, 0).buffer(23)])
    body = unary_union([handle, heads])
    jaws = unary_union(
        [
            box(-110, -7.5, -62, 7.5),
            box(62, -7.5, 110, 7.5),
        ]
    )
    body = body.difference(jaws)
    loops = [_poly_loop(body)]
    loops.append(Loop(rounded_rect(0, 0, 46, 8, 4), True))
    _classify(loops)
    return Part(loops, source="Demo: wrench")


EXAMPLE_IDS = ("quad_plate", "honeycomb", "gear", "robot_arm", "truss", "wrench")

_BUILDERS: dict[str, Callable[[], Part]] = {
    "quad_plate": quad_plate,
    "honeycomb": honeycomb,
    "gear": gear,
    "robot_arm": robot_arm,
    "truss": truss,
    "wrench": wrench,
}


def example_part(example_id: str) -> Part:
    if example_id not in _BUILDERS:
        raise KeyError(example_id)
    return _BUILDERS[example_id]()


def example_id(part_source: str) -> str | None:
    if part_source.startswith("Demo: "):
        candidate = part_source[6:].strip()
        if candidate in _BUILDERS:
            return candidate
    return None


def write_dxf(part: Part, filename: str) -> None:
    import ezdxf

    doc = ezdxf.new("R2010")
    doc.header["$INSUNITS"] = 4
    msp = doc.modelspace()
    for loop in part.loops:
        pts = list(loop.points)
        if loop.closed and pts:
            pts.append(pts[0])
        if len(pts) >= 2:
            msp.add_lwpolyline(pts, close=loop.closed)
    doc.saveas(filename)
