from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from mcp_server.tools.layout_tools import add_element, create_layout, get_layout_svg


def main() -> None:
    layout = create_layout(
        style_preset="southern_traditional",
        initial_zones=[
            {
                "zone_type": "planting_bed",
                "shape_points": [
                    {"x": 8, "y": 12},
                    {"x": 28, "y": 12},
                    {"x": 28, "y": 22},
                    {"x": 8, "y": 22},
                ],
                "material": "pine_straw",
                "plant_list": ["Dwarf Yaupon Holly", "Loropetalum"],
                "label": "Front Accent Bed",
            }
        ],
    )
    patio = add_element(
        element_type="hardscape_patio",
        position={"x": 45, "y": 35},
        size={"width_ft": 20, "length_ft": 15},
        properties={"material": "flagstone", "label": "Entertainment Patio"},
    )
    svg = get_layout_svg()
    output = Path("outputs/layout_engine_preview.svg")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(svg, encoding="utf-8")
    print(json.dumps(layout.model_dump(), indent=2))
    print(f"Added patio: {patio.id}")
    print(f"SVG output: {output.resolve()}")


if __name__ == "__main__":
    main()
