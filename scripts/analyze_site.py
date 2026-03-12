from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from mcp_server.tools.image_tools import upload_site_photo
from mcp_server.tools.site_tools import analyze_photo, set_site_conditions


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Analyze a landscape site photo.")
    parser.add_argument("image_path", help="Path to the site photo.")
    parser.add_argument("--zip-code", dest="zip_code", default=None)
    parser.add_argument("--soil-type", dest="soil_type", default=None)
    parser.add_argument("--sun-exposure", dest="sun_exposure", default=None)
    parser.add_argument("--orientation", default=None, choices=["north", "south", "east", "west", None])
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    payload = upload_site_photo(args.image_path)
    print("Upload payload generated.")
    print(json.dumps(payload.model_dump(), indent=2)[:1000] + "...")

    # This would usually come from Claude vision output.
    sample_analysis = {
        "lot_shape": "rectangular",
        "existing_structures": ["house", "fence"],
        "trees_vegetation": ["1 mature shade tree"],
        "hardscape": ["driveway"],
        "fencing": "wood privacy fence",
        "sun_exposure": args.sun_exposure or "part",
        "slope": "gentle",
        "approx_dimensions": {"width_ft": 80, "depth_ft": 60},
        "orientation": args.orientation or "south",
    }
    context = analyze_photo(sample_analysis)
    if args.zip_code or args.soil_type or args.sun_exposure:
        context = set_site_conditions(
            zip_code=args.zip_code,
            soil_type=args.soil_type,
            sun_exposure=args.sun_exposure,
            orientation=args.orientation,
        )
    print(json.dumps(context.model_dump(), indent=2))


if __name__ == "__main__":
    main()
