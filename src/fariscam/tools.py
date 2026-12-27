from __future__ import annotations

from dataclasses import dataclass

KINDS = ("flat", "ball", "drill")


@dataclass
class Tool:
    number: int = 2
    name: str = ""
    diameter: float = 3.0
    flutes: int = 2
    kind: str = "flat"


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
    )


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
