from __future__ import annotations

import json
import os
from dataclasses import asdict, fields
from pathlib import Path

from .cam import CamParams

BUILTIN_PRESETS: list[tuple[str, CamParams]] = [
    ("Carbon fibre 3 mm · ⌀3", CamParams()),
    (
        "Carbon fibre 2 mm · ⌀2",
        CamParams(
            tool_diameter=2.0,
            cut_depth=2.0,
            step_down=0.7,
            feed_rate=500.0,
            plunge_rate=200.0,
            spindle_rpm=14000,
            tab_count=4,
            tab_width=5.0,
            tab_thickness=0.6,
            pocket_depth=1.0,
            material="carbon",
        ),
    ),
    (
        "Aluminium 3 mm · ⌀3",
        CamParams(
            tool_diameter=3.0,
            cut_depth=3.0,
            step_down=0.5,
            feed_rate=400.0,
            plunge_rate=120.0,
            spindle_rpm=14000,
            tab_count=4,
            tab_width=6.0,
            tab_thickness=0.8,
            pocket_depth=1.5,
            drill_peck=0.5,
            material="aluminium",
        ),
    ),
    (
        "Acrylic 5 mm · ⌀3",
        CamParams(
            tool_diameter=3.0,
            cut_depth=5.0,
            step_down=1.5,
            feed_rate=600.0,
            plunge_rate=200.0,
            spindle_rpm=12000,
            tab_count=4,
            tab_width=8.0,
            tab_thickness=1.0,
            pocket_depth=3.0,
            material="acrylic",
        ),
    ),
]


def _presets_file() -> Path:
    env = os.environ.get("FARISCAM_CONFIG_DIR")
    base = Path(env) if env else Path.home() / "Library" / "Application Support" / "FarisCAM"
    return base / "presets.json"


def load_custom_presets() -> dict[str, CamParams]:
    path = _presets_file()
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    valid = {f.name for f in fields(CamParams)}
    out: dict[str, CamParams] = {}
    if not isinstance(data, dict):
        return out
    for name, raw in data.items():
        if not isinstance(raw, dict):
            continue
        try:
            out[str(name)] = CamParams(**{k: v for k, v in raw.items() if k in valid})
        except TypeError:
            continue
    return out


def save_custom_presets(presets: dict[str, CamParams]) -> None:
    path = _presets_file()
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {name: asdict(params) for name, params in presets.items()}
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def all_presets() -> tuple[dict[str, CamParams], dict[str, CamParams]]:
    return dict(BUILTIN_PRESETS), load_custom_presets()
