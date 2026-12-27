"""Export every built-in example part to examples/<id>.dxf."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from fariscam.examples import EXAMPLE_IDS, example_part, write_dxf  # noqa: E402


def main() -> None:
    out = ROOT / "examples"
    out.mkdir(exist_ok=True)
    for eid in EXAMPLE_IDS:
        if eid == "quad_plate":
            continue
        path = out / f"{eid}.dxf"
        write_dxf(example_part(eid), str(path))
        print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
