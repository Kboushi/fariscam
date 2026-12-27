from __future__ import annotations

import json
from dataclasses import asdict, fields
from pathlib import Path

from .cam import CamParams
from .examples import example_id
from .post import PostOptions
from .sim import Fixture

PROJECT_VERSION = 1
MAX_RECENT = 8


def project_to_dict(
    source: str,
    params: CamParams,
    fixtures: list[Fixture],
    post: PostOptions,
) -> dict:
    if source.startswith("Demo:"):
        eid = example_id(source)
        src = {"kind": "example", "id": eid} if eid else {"kind": "demo"}
    elif source.lower().endswith(".dxf"):
        src = {"kind": "dxf", "path": str(Path(source).resolve())}
    else:
        src = {"kind": "demo"}
    return {
        "app": "FarisCAM",
        "version": PROJECT_VERSION,
        "source": src,
        "params": asdict(params),
        "fixtures": [asdict(f) for f in fixtures],
        "post": asdict(post),
    }


def project_to_json(source: str, params: CamParams, fixtures: list[Fixture], post: PostOptions) -> str:
    return json.dumps(project_to_dict(source, params, fixtures, post), indent=2, ensure_ascii=False)


def save_project(
    path: str | Path,
    source: str,
    params: CamParams,
    fixtures: list[Fixture],
    post: PostOptions,
) -> None:
    Path(path).write_text(project_to_json(source, params, fixtures, post), encoding="utf-8")


def load_project(path: str | Path) -> dict:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValueError(str(exc)) from exc
    if not isinstance(data, dict) or data.get("app") != "FarisCAM":
        raise ValueError("not a FarisCAM project file")
    return data


def project_params(data: dict) -> CamParams:
    raw = data.get("params") if isinstance(data.get("params"), dict) else {}
    valid = {f.name for f in fields(CamParams)}
    kwargs = {k: v for k, v in raw.items() if k in valid}
    try:
        return CamParams(**kwargs)
    except (TypeError, ValueError):
        return CamParams()


def project_fixtures(data: dict) -> list[Fixture]:
    out: list[Fixture] = []
    raw = data.get("fixtures")
    if not isinstance(raw, list):
        return out
    for item in raw:
        if not isinstance(item, dict):
            continue
        try:
            out.append(
                Fixture(
                    float(item["x0"]),
                    float(item["y0"]),
                    float(item["x1"]),
                    float(item["y1"]),
                    float(item.get("height", 10.0)),
                )
            )
        except (KeyError, TypeError, ValueError):
            continue
    return out


def project_post(data: dict) -> PostOptions:
    raw = data.get("post") if isinstance(data.get("post"), dict) else {}
    name = str(raw.get("name", "grbl"))
    if name not in ("grbl", "linuxcnc", "fanuc"):
        name = "grbl"
    try:
        number = int(raw.get("program_number", 1000))
    except (TypeError, ValueError):
        number = 1000
    return PostOptions(name=name, program_number=number, use_m6=bool(raw.get("use_m6", False)))


def push_recent(items: list[str], path: str, limit: int = MAX_RECENT) -> list[str]:
    norm = str(Path(path).resolve())
    out = [norm] + [p for p in items if str(Path(p).resolve()) != norm]
    return out[:limit]
