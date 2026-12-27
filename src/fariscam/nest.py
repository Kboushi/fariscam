from __future__ import annotations

from dataclasses import dataclass, field

from .geometry import Loop, Part


@dataclass
class NestParams:
    sheet_w: float = 300.0
    sheet_h: float = 200.0
    margin: float = 5.0
    gap: float = 5.0
    copies: int = 1
    allow_rotate: bool = True


@dataclass
class Placement:
    part: Part
    x: float
    y: float
    w: float
    h: float
    rotated: bool


@dataclass
class NestResult:
    params: NestParams
    placements: list[Placement] = field(default_factory=list)
    unplaced: int = 0
    utilization: float = 0.0

    def part(self) -> Part:
        loops: list[Loop] = []
        for pl in self.placements:
            loops.extend(pl.part.loops)
        n = len(self.placements)
        src = (
            f"Nested: {n} part{'s' if n != 1 else ''} on {self.params.sheet_w:g} × "
            f"{self.params.sheet_h:g} mm · utilization {self.utilization * 100:.1f}%"
        )
        return Part(loops, source=src)


def _poly_area(points: list[tuple[float, float]]) -> float:
    from shapely.geometry import Polygon

    poly = Polygon(points)
    if not poly.is_valid:
        poly = poly.buffer(0)
    return poly.area


def unit_area(part: Part) -> float:
    total = 0.0
    for loop in part.loops:
        if loop.kind in ("outer", "island"):
            total += _poly_area(loop.points)
        elif loop.kind == "hole":
            total -= _poly_area(loop.points)
    return total


def split_part(part: Part) -> list[Part]:
    from shapely.geometry import Point, Polygon

    outers = [l for l in part.loops if l.kind == "outer"]
    if not outers:
        return [Part([Loop(list(l.points), l.closed, l.kind, l.layer) for l in part.loops], part.source)]
    if len(outers) == 1:
        return [Part([Loop(list(l.points), l.closed, l.kind, l.layer) for l in part.loops], part.source)]
    polys = []
    for loop in outers:
        poly = Polygon(loop.points)
        polys.append(poly if poly.is_valid else poly.buffer(0))
    units = [Part([Loop(list(o.points), o.closed, "outer", o.layer)], part.source) for o in outers]
    order = sorted(range(len(outers)), key=lambda i: polys[i].area)
    for loop in part.loops:
        if loop.kind == "outer":
            continue
        pt = Point(loop.points[0][0], loop.points[0][1])
        owner = next((i for i in order if polys[i].contains(pt)), None)
        if owner is None:
            owner = min(range(len(outers)), key=lambda i: polys[i].distance(pt))
        units[owner].loops.append(Loop(list(loop.points), loop.closed, loop.kind, loop.layer))
    return units


def _transform(
    unit: Part,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    rotate: bool,
    px: float,
    py: float,
) -> Part:
    loops: list[Loop] = []
    if not rotate:
        dx, dy = px - x0, py - y0
        for loop in unit.loops:
            loops.append(Loop([(x + dx, y + dy) for x, y in loop.points], loop.closed, loop.kind, loop.layer))
    else:
        # 90° CCW: (x, y) -> (-y, x), bbox min becomes (-y1, x0)
        dx, dy = px + y1, py - x0
        for loop in unit.loops:
            loops.append(Loop([(-y + dx, x + dy) for x, y in loop.points], loop.closed, loop.kind, loop.layer))
    return Part(loops, unit.source)


def nest(units: list[Part], params: NestParams) -> NestResult:
    sw, sh = params.sheet_w, params.sheet_h
    margin, gap = params.margin, params.gap
    res = NestResult(params)
    items = []
    total_area = 0.0
    for unit in units:
        x0, y0, x1, y1 = unit.bbox()
        items.append(
            {"u": unit, "x0": x0, "y0": y0, "x1": x1, "y1": y1, "w": x1 - x0, "h": y1 - y0}
        )
        total_area += unit_area(unit)
    items.sort(key=lambda it: max(it["w"], it["h"]), reverse=True)

    shelves: list[dict] = []  # {"y": bottom, "h": height, "x": next free x}
    next_y = margin
    for it in items:
        options = [(False, it["w"], it["h"])]
        if params.allow_rotate and abs(it["w"] - it["h"]) > 1e-6:
            options.append((True, it["h"], it["w"]))
        placed = False
        for rot, w, h in options:
            for shelf in shelves:
                if h <= shelf["h"] + 1e-9 and shelf["x"] + w <= sw - margin + 1e-9:
                    res.placements.append(
                        Placement(
                            _transform(
                                it["u"], it["x0"], it["y0"], it["x1"], it["y1"], rot, shelf["x"], shelf["y"]
                            ),
                            shelf["x"],
                            shelf["y"],
                            w,
                            h,
                            rot,
                        )
                    )
                    shelf["x"] += w + gap
                    placed = True
                    break
            if placed:
                break
        if placed:
            continue
        for rot, w, h in sorted(options, key=lambda o: o[2]):
            if w <= sw - 2 * margin + 1e-9 and next_y + h <= sh - margin + 1e-9:
                shelf = {"y": next_y, "h": h, "x": margin}
                shelves.append(shelf)
                res.placements.append(
                    Placement(
                        _transform(
                            it["u"], it["x0"], it["y0"], it["x1"], it["y1"], rot, shelf["x"], shelf["y"]
                        ),
                        shelf["x"],
                        shelf["y"],
                        w,
                        h,
                        rot,
                    )
                )
                shelf["x"] += w + gap
                next_y += h + gap
                placed = True
                break
        if not placed:
            res.unplaced += 1

    res.utilization = total_area / (sw * sh) if sw > 0 and sh > 0 else 0.0
    return res
