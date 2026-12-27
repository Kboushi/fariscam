from __future__ import annotations

import re
from dataclasses import dataclass

from .cam import CamParams, Move, Toolpath, _fit_arcs, _sanitize_comment
from .tools import Tool, primary_tool

POSTS = ("grbl", "linuxcnc", "fanuc")


@dataclass
class PostOptions:
    name: str = "grbl"  # grbl | linuxcnc | fanuc
    program_number: int = 1000  # Fanuc Oxxxx
    use_m6: bool = False  # GRBL: Tn M6 instead of M0 manual pause


def _section_args(tp: Toolpath, params: CamParams) -> list[tuple[Tool, list[Move]]]:
    secs = [(s.tool, s.moves) for s in tp.sections if s.moves]
    if not secs and tp.moves:
        secs = [(primary_tool(params), tp.moves)]
    if params.arc_tolerance and params.arc_tolerance > 0:
        secs = [(tool, _fit_arcs(moves, params.arc_tolerance)) for tool, moves in secs]
    return secs


def _emit_moves(lines: list[str], moves: list[Move]) -> float | None:
    cx = cy = cz = None
    cf = None
    for mv in moves:
        x = round(mv.x, 3) + 0.0
        y = round(mv.y, 3) + 0.0
        z = round(mv.z, 3) + 0.0
        words: list[str] = []
        if mv.arc is not None and not mv.travel:
            i_off = round(mv.arc[0], 3) + 0.0
            j_off = round(mv.arc[1], 3) + 0.0
            words.append(f"X{x:.3f}")
            words.append(f"Y{y:.3f}")
            words.append(f"I{i_off:.3f}")
            words.append(f"J{j_off:.3f}")
            if mv.f is not None and (cf is None or abs(mv.f - cf) > 1e-9):
                words.append(f"F{mv.f:g}")
                cf = mv.f
            lines.append(("G2 " if mv.cw else "G3 ") + " ".join(words))
            cx, cy, cz = x, y, z
            continue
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
    return cz


def _tool_comment(tool: Tool) -> str:
    name = f" {_sanitize_comment(tool.name)}" if tool.name else ""
    return f"T{tool.number}{name} dia {tool.diameter:g} mm"


def _comments(params: CamParams, secs: list[tuple[Tool, list[Move]]], title: str) -> list[str]:
    lines = ["( FarisCAM )"]
    if title:
        lines.append(f"( {_sanitize_comment(title)} )")
    if len(secs) > 1:
        for tool, _ in secs:
            lines.append(f"( tool {_tool_comment(tool)}, {tool.flutes} flutes )")
    else:
        dia = secs[0][0].diameter if secs else params.tool_diameter
        lines.append(
            f"( tool dia {dia:g} mm, depth {params.cut_depth:g} mm,"
            f" stepdown {params.step_down:g} mm )"
        )
    lines.append(
        f"( feed {params.feed_rate:g} mm/min, plunge {params.plunge_rate:g} mm/min,"
        f" tabs {params.tab_count} x {params.tab_width:g} x {params.tab_thickness:g} mm )"
    )
    return lines


def _retract(lines: list[str], cz: float | None, safe: float) -> None:
    s = round(safe, 3) + 0.0
    if cz is None or abs(cz - s) > 1e-9:
        lines.append(f"G0 Z{s:.3f}")


def _fanuc(secs, params: CamParams, comments: list[str], program_number: int) -> list[str]:
    pn = max(1, min(9999, int(program_number)))
    lines = ["%", f"O{pn:04d} (FARISCAM)"] + comments[1:]
    lines.append("G21 G17 G40 G49 G80 G90 G94")
    safe = params.safe_z
    for tool, moves in secs:
        lines += ["G91 G28 Z0.", "G90", f"T{tool.number} M6", f"G43 H{tool.number}"]
        lines.append(f"S{params.spindle_rpm} M3")
        lines.append(f"G0 Z{safe + 0.0:.3f}")
        cz = _emit_moves(lines, moves)
        _retract(lines, cz, safe)
        lines.append("M5")
    if not secs:
        lines += [f"S{params.spindle_rpm} M3", f"G0 Z{safe + 0.0:.3f}", "M5"]
    lines += ["G91 G28 Z0.", "G90", "M30", "%"]
    return lines


def _linuxcnc(secs, params: CamParams, comments: list[str]) -> list[str]:
    lines = ["%"] + comments + ["G21", "G90", "G17", "G94", "G40 G49 G80", "G54"]
    safe = params.safe_z
    for tool, moves in secs:
        lines += [f"T{tool.number} M6", f"M3 S{params.spindle_rpm}", f"G0 Z{safe + 0.0:.3f}"]
        cz = _emit_moves(lines, moves)
        _retract(lines, cz, safe)
        lines.append("M5")
    if not secs:
        lines += [f"M3 S{params.spindle_rpm}", f"G0 Z{safe + 0.0:.3f}", "M5"]
    lines += ["M2", "%"]
    return lines


def _grbl(secs, params: CamParams, comments: list[str], use_m6: bool) -> list[str]:
    lines = ["%"] + comments + ["G21", "G90", "G17", "G94"]
    safe = params.safe_z
    for idx, (tool, moves) in enumerate(secs):
        if idx == 0:
            lines += [f"M3 S{params.spindle_rpm}", f"G0 Z{safe + 0.0:.3f}"]
        else:
            lines.append("M5")
            lines.append(f"( change tool: {_tool_comment(tool)} )")
            if use_m6:
                lines.append(f"T{tool.number} M6")
            else:
                lines.append("M0")
            lines += [f"M3 S{params.spindle_rpm}", f"G0 Z{safe + 0.0:.3f}"]
        cz = _emit_moves(lines, moves)
        _retract(lines, cz, safe)
    if not secs:
        lines += [f"M3 S{params.spindle_rpm}", f"G0 Z{safe + 0.0:.3f}"]
    lines += ["M5", "M30", "%"]
    return lines


def to_gcode(
    tp: Toolpath,
    params: CamParams,
    title: str = "",
    post: str = "grbl",
    program_number: int = 1000,
    use_m6: bool = False,
) -> str:
    if post not in POSTS:
        raise ValueError(f"unknown post-processor: {post}")
    secs = _section_args(tp, params)
    comments = _comments(params, secs, title)
    if post == "fanuc":
        lines = _fanuc(secs, params, comments, program_number)
    elif post == "linuxcnc":
        lines = _linuxcnc(secs, params, comments)
    else:
        lines = _grbl(secs, params, comments, use_m6)
    return "\n".join(lines) + "\n"


def lint_export(text: str, post: str = "grbl") -> list[str]:
    """Pre-export checks: GRBL lint warnings plus post-syntax invariants."""
    from .sim import parse_gcode

    problems: list[str] = []
    prog = parse_gcode(text, source="export.nc")
    skip: set[str] = set()
    if post != "grbl":
        skip = {
            "lint.toolchange",
            "lint.tlo",
            "lint.comp",
            "lint.canned",
            "warn.gcode_ignored",
            "warn.plane",
        }
    for (ln, msg), (key, _kw) in zip(prog.warnings, prog.warning_keys):
        if key in skip:
            continue
        if key.startswith(("lint.", "warn.")):
            problems.append(f"line {ln}: {msg}")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return problems + ["empty program"]
    if post == "fanuc":
        if lines[0] != "%" or lines[-1] != "%":
            problems.append("Fanuc program must start and end with %")
        if len(lines) < 2 or not re.match(r"^O\d{4}\b", lines[1]):
            problems.append("Fanuc program needs a 4-digit program number (O1234)")
        if not any("G40 G49 G80" in line for line in lines):
            problems.append("Fanuc program missing G40 G49 G80")
        if "G28" not in text:
            problems.append("Fanuc program missing G28 home")
        if "M30" not in lines:
            problems.append("Fanuc program missing M30")
    elif post == "linuxcnc":
        if lines[0] != "%" or lines[-1] != "%":
            problems.append("LinuxCNC program must start and end with %")
        if not any("G40 G49 G80" in line for line in lines):
            problems.append("LinuxCNC program missing G40 G49 G80")
        if not any(re.match(r"^T\d+ M6", line) for line in lines):
            problems.append("LinuxCNC program missing tool change (T1 M6)")
        if not any(line in ("M2", "M30") for line in lines):
            problems.append("LinuxCNC program missing M2/M30")
    elif post == "grbl":
        if lines[0] != "%" or lines[-1] != "%":
            problems.append("GRBL program should start and end with %")
        if "M30" not in lines:
            problems.append("GRBL program missing M30")
        if any(re.match(r"^O\d", line) for line in lines):
            problems.append("GRBL does not accept O program numbers")
    return problems
