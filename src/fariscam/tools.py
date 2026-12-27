from __future__ import annotations

from dataclasses import dataclass

KINDS = ("flat", "ball", "drill")


@dataclass(frozen=True)
class Holder:
    """Collet chuck / spindle nose profile: (diameter mm, length mm) segments from the gauge line up."""

    id: str
    segments: tuple[tuple[float, float], ...]


HOLDERS: dict[str, Holder] = {
    "er11": Holder("er11", ((16.0, 18.0), (30.0, 50.0))),
    "er16": Holder("er16", ((22.0, 22.0), (36.0, 50.0))),
    "er20": Holder("er20", ((28.0, 25.0), (42.0, 55.0))),
    "er25": Holder("er25", ((35.0, 30.0), (50.0, 60.0))),
    "none": Holder("none", ()),
}
DEFAULT_HOLDER = "er11"
HOLDER_MARGIN = 1.0  # mm added to the reported required overhang / flute length


@dataclass
class Tool:
    number: int = 2
    name: str = ""
    diameter: float = 3.0
    flutes: int = 2
    kind: str = "flat"
    flute_length: float = 12.0
    stickout: float = 15.0
    shank_diameter: float = 0.0  # 0 = same as the cutter diameter
    holder: str = DEFAULT_HOLDER


@dataclass(frozen=True)
class AssemblySegment:
    """Non-cutting part of the tool assembly above the tool tip (mm)."""

    radius: float
    bottom: float
    top: float
    part: str  # "shank" | "holder"


def normalize_holder(holder_id) -> str:
    return holder_id if holder_id in HOLDERS else DEFAULT_HOLDER


def normalize_tools(tools) -> list[Tool]:
    out: list[Tool] = []
    seen: set[int] = set()
    for raw in tools or []:
        if isinstance(raw, dict):
            try:
                tool = Tool(
                    number=int(raw.get("number", 0)),
                    name=str(raw.get("name", "")),
                    diameter=float(raw.get("diameter", 3.0)),
                    flutes=int(raw.get("flutes", 2)),
                    kind=str(raw.get("kind", "flat")),
                    flute_length=float(raw.get("flute_length", 12.0)),
                    stickout=float(raw.get("stickout", 15.0)),
                    shank_diameter=float(raw.get("shank_diameter", 0.0)),
                    holder=str(raw.get("holder", DEFAULT_HOLDER)),
                )
            except (TypeError, ValueError):
                continue
        elif isinstance(raw, Tool):
            tool = raw
        else:
            continue
        if tool.number < 2 or tool.number in seen:
            continue
        if tool.kind not in KINDS:
            tool.kind = "flat"
        tool.flutes = max(1, tool.flutes)
        tool.diameter = max(0.05, tool.diameter)
        tool.flute_length = max(0.0, tool.flute_length)
        tool.stickout = max(0.0, tool.stickout)
        tool.shank_diameter = max(0.0, tool.shank_diameter)
        tool.holder = normalize_holder(tool.holder)
        seen.add(tool.number)
        out.append(tool)
    return sorted(out, key=lambda t: t.number)


def primary_tool(params) -> Tool:
    """The tool edited directly in the main CAM panel (always T1)."""
    return Tool(
        number=1,
        name="",
        diameter=float(params.tool_diameter),
        flutes=max(1, int(params.flutes)),
        kind="flat",
        flute_length=max(0.0, float(getattr(params, "flute_length", 12.0))),
        stickout=max(0.0, float(getattr(params, "stickout", 15.0))),
        shank_diameter=max(0.0, float(getattr(params, "shank_diameter", 0.0))),
        holder=normalize_holder(getattr(params, "holder", DEFAULT_HOLDER)),
    )


def tool_assembly(tool: Tool) -> list[AssemblySegment]:
    """Shank + holder segments above the tool tip, bottom-up (empty when stick-out is 0)."""
    segs: list[AssemblySegment] = []
    stickout = max(0.0, float(tool.stickout))
    if stickout <= 1e-9:
        return segs
    tool_r = max(float(tool.diameter), 0.05) / 2.0
    flute = max(0.0, float(tool.flute_length))
    gauge = max(stickout, flute)
    if tool.shank_diameter > 0 and tool.shank_diameter / 2.0 > tool_r + 1e-6:
        segs.append(AssemblySegment(tool.shank_diameter / 2.0, flute, gauge, "shank"))
    z = gauge
    for dia, length in HOLDERS[normalize_holder(tool.holder)].segments:
        segs.append(AssemblySegment(dia / 2.0, z, z + length, "holder"))
        z += length
    return segs


def resolve_tools(params) -> dict[str, Tool]:
    """Map operation role to the tool it uses; 0 means the primary T1 tool."""
    table = normalize_tools(params.tools)
    by_no = {t.number: t for t in table}
    primary = primary_tool(params)
    out: dict[str, Tool] = {}
    for role in ("cut", "pocket", "drill"):
        num = int(getattr(params, f"tool_{role}", 0) or 0)
        out[role] = by_no.get(num, primary) if num >= 2 else primary
    return out
