from __future__ import annotations

import argparse
from pathlib import Path
import sys

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from mcp_server.tools.image_tools import export_design, generate_render, upload_site_photo
from mcp_server.tools.layout_tools import create_layout


def ensure_demo_photo(path: Path) -> Path:
    if path.exists():
        return path
    img = Image.new("RGB", (1400, 900), (183, 210, 169))
    draw = ImageDraw.Draw(img)
    draw.rectangle((200, 500, 1200, 860), fill=(121, 170, 105))
    draw.rectangle((500, 120, 920, 460), fill=(208, 198, 181))
    draw.rectangle((0, 830, 1400, 900), fill=(145, 138, 126))
    img.save(path, format="PNG")
    return path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate landscape renders.")
    parser.add_argument("--mode", default="presentation", choices=["plan", "overlay", "presentation"])
    parser.add_argument("--resolution", default="1600x900")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    photo = ensure_demo_photo(Path("outputs/demo_site.png"))
    upload_site_photo(str(photo.resolve()))
    create_layout(style_preset="southern_traditional")
    render = generate_render(args.mode, args.resolution)
    pdf = export_design("pdf")
    print(f"Render output: {render.output_path}")
    print(f"PDF export: {pdf.output_path}")


if __name__ == "__main__":
    main()
