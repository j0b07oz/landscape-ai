from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from mcp_server.tools.estimate_tools import estimate_materials, generate_shopping_list
from mcp_server.tools.layout_tools import create_layout


def main() -> None:
    create_layout(style_preset="southern_traditional")
    estimate = estimate_materials()
    shopping = generate_shopping_list("markdown")
    print(json.dumps(estimate.model_dump(), indent=2))
    print("\n" + shopping)


if __name__ == "__main__":
    main()
