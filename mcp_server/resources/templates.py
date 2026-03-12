from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def _templates_path() -> Path:
    return Path(__file__).resolve().parents[2] / "data" / "style_templates.json"


def load_style_templates() -> dict[str, Any]:
    path = _templates_path()
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def get_style_template(style_name: str) -> dict[str, Any] | None:
    templates = load_style_templates()
    return templates.get(style_name)

