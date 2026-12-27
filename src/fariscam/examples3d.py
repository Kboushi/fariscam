"""Built-in 3D example models for the 3D workspace."""

from __future__ import annotations

from collections.abc import Callable

from .solid import Feature, Model3D, Sketch, demo_model, revolve_profile


def _lift(profile: list[tuple[float, float]], dz: float) -> list[tuple[float, float]]:
    return [(r, z + dz) for r, z in profile]


def demo_plate(cell: float = 0.5) -> Model3D:
    return demo_model(cell=cell)


def steps(cell: float = 0.5) -> Model3D:
    m = Model3D("steps", cell=cell)
    m.add(Feature(kind="extrude", sketch=Sketch.rect(64.0, 44.0), z0=0.0, height=5.0, name="Tier 1"))
    m.add(Feature(kind="extrude", sketch=Sketch.rect(44.0, 28.0), z0=5.0, height=5.0, name="Tier 2"))
    m.add(Feature(kind="extrude", sketch=Sketch.rect(24.0, 14.0), z0=10.0, height=5.0, name="Tier 3"))
    m.add(Feature(kind="pocket", sketch=Sketch.circle(3.0), through=True, name="Hole"))
    return m


def flange(cell: float = 0.5) -> Model3D:
    m = Model3D("flange", cell=cell)
    m.add(Feature(kind="extrude", sketch=Sketch.circle(32.0), z0=0.0, height=6.0, name="Flange"))
    m.add(Feature(kind="extrude", sketch=Sketch.circle(15.0), z0=6.0, height=10.0, name="Hub"))
    m.add(Feature(kind="pocket", sketch=Sketch.circle(7.0), through=True, name="Bore"))
    m.add(Feature(kind="pocket", sketch=Sketch.circle(2.8, 24.0, 0.0), through=True, name="Bolt hole"))
    m.add(
        Feature(
            kind="pattern",
            child=Feature(kind="pocket", sketch=Sketch.circle(2.8, 24.0, 0.0), through=True),
            count=6,
            circular=True,
            center=(0.0, 0.0),
            name="Bolt holes",
        )
    )
    return m


def tower(cell: float = 0.5) -> Model3D:
    m = Model3D("tower", cell=cell)
    m.add(Feature(kind="revolve", profile=revolve_profile("cylinder", 21.0, 3.0), center=(0.0, 0.0), name="Plinth"))
    m.add(Feature(kind="revolve", profile=_lift(revolve_profile("taper", 16.0, 6.0), 3.0), center=(0.0, 0.0), name="Shaft"))
    m.add(Feature(kind="revolve", profile=_lift(revolve_profile("dome", 8.5, 6.0), 9.0), center=(0.0, 0.0), name="Dome"))
    return m


def hex_nut(cell: float = 0.5) -> Model3D:
    m = Model3D("hex_nut", cell=cell)
    m.add(Feature(kind="extrude", sketch=Sketch.polygon(6, 25.0), z0=0.0, height=11.0, name="Hex"))
    m.add(Feature(kind="pocket", sketch=Sketch.circle(10.5), through=True, name="Bore"))
    m.add(Feature(kind="chamfer", size=1.6, name="Chamfer"))
    return m


def bracket(cell: float = 0.5) -> Model3D:
    m = Model3D("bracket", cell=cell)
    m.add(Feature(kind="extrude", sketch=Sketch.rect(72.0, 44.0), z0=0.0, height=5.0, name="Base"))
    m.add(Feature(kind="extrude", sketch=Sketch.rect(72.0, 10.0, 0.0, 17.0), z0=0.0, height=15.0, name="Wall"))
    m.add(Feature(kind="pocket", sketch=Sketch.rect(44.0, 20.0, 0.0, -9.0), depth=2.5, name="Pocket"))
    m.add(Feature(kind="pocket", sketch=Sketch.circle(3.2, -26.0, -11.0), through=True, name="Hole"))
    m.add(
        Feature(
            kind="pattern",
            child=Feature(kind="pocket", sketch=Sketch.circle(3.2, -26.0, -11.0), through=True),
            count=1,
            dx=52.0,
            name="Holes",
        )
    )
    m.add(Feature(kind="fillet", size=1.2, name="Fillet"))
    return m


def bowl(cell: float = 0.5) -> Model3D:
    m = Model3D("bowl", cell=cell)
    m.add(Feature(kind="extrude", sketch=Sketch.circle(26.0), z0=0.0, height=16.0, name="Blank"))
    m.add(Feature(kind="shell", thickness=2.0, name="Shell"))
    return m


def spool(cell: float = 0.5) -> Model3D:
    m = Model3D("spool", cell=cell)
    m.add(Feature(kind="revolve", profile=revolve_profile("cylinder", 22.0, 5.0), center=(0.0, 0.0), name="Flange A"))
    m.add(Feature(kind="revolve", profile=_lift(revolve_profile("cylinder", 13.0, 10.0), 5.0), center=(0.0, 0.0), name="Core"))
    m.add(Feature(kind="revolve", profile=_lift(revolve_profile("cylinder", 22.0, 5.0), 15.0), center=(0.0, 0.0), name="Flange B"))
    m.add(Feature(kind="pocket", sketch=Sketch.circle(5.0), through=True, name="Bore"))
    m.add(Feature(kind="chamfer", size=0.8, name="Chamfer"))
    return m


def heatsink(cell: float = 0.5) -> Model3D:
    m = Model3D("heatsink", cell=cell)
    m.add(Feature(kind="extrude", sketch=Sketch.rect(60.0, 40.0), z0=0.0, height=4.0, name="Base"))
    m.add(
        Feature(
            kind="pattern",
            child=Feature(kind="extrude", sketch=Sketch.rect(4.0, 26.0, -25.0, 0.0), z0=4.0, height=10.0),
            count=5,
            dx=10.0,
            name="Fins",
        )
    )
    m.add(
        Feature(
            kind="pattern",
            child=Feature(kind="pocket", sketch=Sketch.circle(2.4, 26.0, 16.0), through=True),
            count=1,
            dx=-52.0,
            name="Mount holes",
        )
    )
    return m


def link_plate(cell: float = 0.5) -> Model3D:
    m = Model3D("link_plate", cell=cell)
    m.add(Feature(kind="extrude", sketch=Sketch.circle(30.0), z0=0.0, height=6.0, name="Blank"))
    m.add(Feature(kind="intersect", sketch=Sketch.rect(60.0, 40.0), name="Trim"))
    m.add(Feature(kind="pocket", sketch=Sketch.slot(32.0, 12.0), through=True, name="Slot"))
    m.add(
        Feature(
            kind="pattern",
            child=Feature(kind="pocket", sketch=Sketch.circle(4.0, 21.0, 0.0), through=True),
            count=1,
            dx=-42.0,
            name="End holes",
        )
    )
    m.add(Feature(kind="fillet", size=1.5, name="Fillet"))
    return m


def knob(cell: float = 0.5) -> Model3D:
    m = Model3D("knob", cell=cell)
    m.add(Feature(kind="extrude", sketch=Sketch.polygon(8, 16.0), z0=0.0, height=8.0, name="Grip"))
    m.add(Feature(kind="revolve", profile=_lift(revolve_profile("cylinder", 10.0, 5.0), 8.0), center=(0.0, 0.0), name="Boss"))
    m.add(Feature(kind="revolve", profile=_lift(revolve_profile("dome", 10.0, 4.0), 13.0), center=(0.0, 0.0), name="Cap"))
    m.add(Feature(kind="pocket", sketch=Sketch.circle(3.0), through=True, name="Bore"))
    return m


def cover(cell: float = 0.5) -> Model3D:
    m = Model3D("cover", cell=cell)
    m.add(Feature(kind="extrude", sketch=Sketch.circle(22.0), z0=0.0, height=16.0, name="Cup"))
    m.add(Feature(kind="shell", thickness=2.5, name="Shell"))
    m.add(Feature(kind="extrude", sketch=Sketch.circle(26.0), z0=0.0, height=4.0, name="Flange"))
    m.add(
        Feature(
            kind="pattern",
            child=Feature(kind="pocket", sketch=Sketch.circle(1.8, 24.0, 0.0), through=True),
            count=6,
            circular=True,
            center=(0.0, 0.0),
            name="Bolt circle",
        )
    )
    return m


EXAMPLE3D_IDS = (
    "demo_plate", "steps", "flange", "tower", "hex_nut", "bracket", "bowl",
    "spool", "heatsink", "link_plate", "knob", "cover",
)

_BUILDERS: dict[str, Callable[[float], Model3D]] = {
    "demo_plate": demo_plate,
    "steps": steps,
    "flange": flange,
    "tower": tower,
    "hex_nut": hex_nut,
    "bracket": bracket,
    "bowl": bowl,
    "spool": spool,
    "heatsink": heatsink,
    "link_plate": link_plate,
    "knob": knob,
    "cover": cover,
}


def example3d_model(example_id: str, cell: float = 0.5) -> Model3D:
    if example_id not in _BUILDERS:
        raise KeyError(example_id)
    return _BUILDERS[example_id](cell)


def example3d_id(model_name: str) -> str | None:
    return model_name if model_name in _BUILDERS else None
