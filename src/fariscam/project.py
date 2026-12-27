from __future__ import annotations

import json
from dataclasses import asdict, fields
from pathlib import Path

from .cam import CamParams
from .cam3d import MODES3D, TOOL_KINDS3D, Cam3DParams
from .examples import example_id
from .post import PostOptions
from .sim import Fixture
from .solid import Model3D

PROJECT_VERSION = 1
MAX_RECENT = 8


def project_to_dict(
    source: str,
    params: CamParams,
    fixtures: list[Fixture],
    post: PostOptions,
    model: Model3D | None = None,
    cam3d: Cam3DParams | None = None,
    workspace: str | None = None,
) -> dict:
    if source.startswith("Model:"):
        src = {"kind": "model3d"}
    elif source.startswith("Demo:"):
        eid = example_id(source)
        src = {"kind": "example", "id": eid} if eid else {"kind": "demo"}
    elif source.lower().endswith(".dxf"):
        src = {"kind": "dxf", "path": str(Path(source).resolve())}
    else:
        src = {"kind": "demo"}
    data = {
        "app": "FarisCAM",
        "version": PROJECT_VERSION,
        "source": src,
        "params": asdict(params),
        "fixtures": [asdict(f) for f in fixtures],
        "post": asdict(post),
    }
    if model is not None:
        data["model"] = model.to_dict()
    if cam3d is not None:
        data["cam3d"] = asdict(cam3d)
    if workspace in ("2d", "3d"):
        data["workspace"] = workspace
    return data


def project_to_json(
    source: str,
    params: CamParams,
    fixtures: list[Fixture],
    post: PostOptions,
    model: Model3D | None = None,
    cam3d: Cam3DParams | None = None,
    workspace: str | None = None,
) -> str:
    data = project_to_dict(source, params, fixtures, post, model=model, cam3d=cam3d, workspace=workspace)
    return json.dumps(data, indent=2, ensure_ascii=False)


def save_project(
    path: str | Path,
    source: str,
    params: CamParams,
    fixtures: list[Fixture],
    post: PostOptions,
    model: Model3D | None = None,
    cam3d: Cam3DParams | None = None,
    workspace: str | None = None,
) -> None:
    text = project_to_json(source, params, fixtures, post, model=model, cam3d=cam3d, workspace=workspace)
    Path(path).write_text(text, encoding="utf-8")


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


def project_model(data: dict) -> Model3D | None:
    raw = data.get("model")
    if not isinstance(raw, dict):
        return None
    try:
        model = Model3D.from_dict(raw)
    except (KeyError, TypeError, ValueError):
        return None
    return model if model.features else None


def project_cam3d(data: dict) -> Cam3DParams:
    raw = data.get("cam3d") if isinstance(data.get("cam3d"), dict) else {}
    valid = {f.name for f in fields(Cam3DParams)}
    kwargs = {k: v for k, v in raw.items() if k in valid}
    try:
        p3 = Cam3DParams(**kwargs)
    except (TypeError, ValueError):
        return Cam3DParams()
    if p3.mode not in MODES3D:
        p3.mode = "finish_parallel"
    if p3.tool_kind not in TOOL_KINDS3D:
        p3.tool_kind = "flat"
    if p3.direction not in ("x", "y"):
        p3.direction = "x"
    return p3


def project_workspace(data: dict) -> str:
    return "3d" if data.get("workspace") == "3d" else "2d"


def push_recent(items: list[str], path: str, limit: int = MAX_RECENT) -> list[str]:
    norm = str(Path(path).resolve())
    out = [norm] + [p for p in items if str(Path(p).resolve()) != norm]
    return out[:limit]
