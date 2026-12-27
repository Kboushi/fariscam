from __future__ import annotations

from dataclasses import dataclass, field
from math import cos, hypot, radians, sin


@dataclass
class Loop:
    points: list[tuple[float, float]]
    closed: bool
    kind: str = "open"  # outer | hole | island | open
    layer: str = "0"


def layer_role(name: str) -> str:
    up = name.upper()
    if up.startswith("POCKET"):
        return "pocket"
    if up.startswith("DRILL"):
        return "drill"
    if up.startswith(("DEFPOINTS", "CONSTRUCTION")):
        return "ignore"
    return "cut"


def loop_role(loop: Loop) -> str:
    role = layer_role(loop.layer)
    return "cut" if role == "ignore" else role


@dataclass
class LayerInfo:
    name: str
    role: str = "cut"
    closed: int = 0
    open: int = 0
    self_intersections: int = 0


@dataclass
class ImportReport:
    units_code: int = 4
    unit_scale: float = 1.0
    layers: list[LayerInfo] = field(default_factory=list)
    blocks_expanded: int = 0
    repaired: int = 0
    auto_closed: int = 0
    ignored: dict[str, int] = field(
        default_factory=lambda: {"text": 0, "hatch": 0, "3d": 0, "other": 0}
    )
    warnings: list[str] = field(default_factory=list)


@dataclass
class Part:
    loops: list[Loop] = field(default_factory=list)
    source: str = ""
    report: ImportReport | None = None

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
_TEXT_TYPES = {
    "TEXT", "MTEXT", "ATTRIB", "ATTDEF", "DIMENSION", "ARC_DIMENSION",
    "LARGE_RADIAL_DIMENSION", "LEADER", "MLEADER", "TOLERANCE",
}
_HATCH_TYPES = {"HATCH"}
_3D_TYPES = {
    "3DFACE", "3DSOLID", "BODY", "REGION", "MESH", "SURFACE", "EXTRUDEDSURFACE",
    "LOFTEDSURFACE", "SWEPTSURFACE", "REVOLVEDSURFACE", "PLANESURFACE",
    "POLYFACE", "POLYMESH",
}


def _ignored_category(kind: str) -> str:
    if kind in _TEXT_TYPES:
        return "text"
    if kind in _HATCH_TYPES:
        return "hatch"
    if kind in _3D_TYPES:
        return "3d"
    return "other"


def _entity_layer(entity, inherited: str | None) -> str:
    layer = str(entity.dxf.get("layer", "0"))
    if layer == "0" and inherited:
        return inherited
    return layer


def _iter_entities(container, inherited: str | None, report: ImportReport, depth: int = 0):
    """Yield (entity, layer) leaves, expanding INSERT blocks (incl. MINSERT arrays)."""
    for entity in container:
        if entity.dxftype() == "INSERT":
            if depth > 16:
                report.warnings.append("block nesting too deep; skipped")
                continue
            layer = _entity_layer(entity, inherited)
            cells = list(entity.multi_insert()) if entity.mcount > 1 else [entity]
            for cell in cells:
                report.blocks_expanded += 1
                try:
                    children = list(cell.virtual_entities())
                except Exception as exc:
                    report.warnings.append(f"block could not be expanded: {exc}")
                    continue
                yield from _iter_entities(children, layer, report, depth + 1)
            continue
        yield entity, _entity_layer(entity, inherited)


def load_dxf(
    filename: str,
    chord_tol: float = 0.05,
    close_gap: float = 0.05,
    auto_close: bool = True,
    layers: set[str] | None = None,
    report: ImportReport | None = None,
) -> Part:
    import ezdxf
    from ezdxf import path as ezpath
    from shapely.geometry import Polygon

    doc = ezdxf.readfile(filename)
    rep = report if report is not None else ImportReport()
    rep.units_code = int(doc.header.get("$INSUNITS", 0) or 0)
    rep.unit_scale = _UNIT_TO_MM.get(rep.units_code, 1.0)
    k = rep.unit_scale
    stats: dict[str, LayerInfo] = {}

    def info_for(name: str) -> LayerInfo:
        if name not in stats:
            stats[name] = LayerInfo(name=name, role=layer_role(name))
        return stats[name]

    loops: list[Loop] = []
    for entity, layer in _iter_entities(doc.modelspace(), None, rep):
        info = info_for(layer)
        kind = entity.dxftype()
        if kind in _TEXT_TYPES or kind in _HATCH_TYPES or kind in _3D_TYPES:
            rep.ignored[_ignored_category(kind)] += 1
            continue
        try:
            p = ezpath.make_path(entity)
        except (TypeError, ValueError):
            rep.ignored["other"] += 1
            continue
        paths = list(p.sub_paths()) if p.has_sub_paths else [p]
        for sp in paths:
            pts = [(v.x * k, v.y * k) for v in sp.flattening(chord_tol)]
            if len(pts) < 2:
                continue
            closed = sp.is_closed
            if closed and len(pts) > 1 and _near(pts[0], pts[-1]):
                pts.pop()
            if not closed and auto_close and len(pts) >= 4:
                gap = hypot(pts[0][0] - pts[-1][0], pts[0][1] - pts[-1][1])
                if gap <= close_gap:
                    pts.pop()
                    closed = True
                    rep.auto_closed += 1
            if closed and len(pts) >= 3:
                poly = Polygon(pts)
                if not poly.is_valid:
                    info.self_intersections += 1
                    rep.repaired += 1
                    fixed = poly.buffer(0)
                    if fixed.geom_type == "MultiPolygon":
                        fixed = max(fixed.geoms, key=lambda g: g.area)
                    if fixed.geom_type == "Polygon" and not fixed.is_empty:
                        pts = [(x, y) for x, y in fixed.exterior.coords[:-1]]
                    else:
                        rep.warnings.append(f"dropped invalid contour on layer {layer}")
                        continue
            loops.append(Loop(pts, closed, layer=layer))
            if closed:
                info.closed += 1
            else:
                info.open += 1

    selected = None if layers is None else {str(name) for name in layers}
    kept = []
    for loop in loops:
        if selected is None:
            if layer_role(loop.layer) == "ignore":
                continue
        elif loop.layer not in selected:
            continue
        kept.append(loop)
    _classify(kept)
    rep.layers = list(stats.values())
    return Part(kept, source=filename, report=rep)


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
