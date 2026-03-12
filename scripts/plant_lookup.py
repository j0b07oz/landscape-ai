from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from mcp_server.tools.plant_tools import get_plant_info, recommend_plants, search_plants


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Query the local landscape plant database.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    search = sub.add_parser("search")
    search.add_argument("--query", default=None)
    search.add_argument("--zone", default=None)
    search.add_argument("--sun", default=None)
    search.add_argument("--water", default=None)
    search.add_argument("--limit", type=int, default=10)

    rec = sub.add_parser("recommend")
    rec.add_argument("--zone-type", required=True)
    rec.add_argument("--style", default="southern_traditional")
    rec.add_argument("--zone", default="8a")
    rec.add_argument("--sun", default="part")
    rec.add_argument("--water", default="medium")
    rec.add_argument("--area", type=float, default=120.0)

    info = sub.add_parser("info")
    info.add_argument("plant_id_or_name")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.cmd == "search":
        result = search_plants(
            query=args.query,
            zone=args.zone,
            sun=args.sun,
            water=args.water,
            limit=args.limit,
        )
        print(json.dumps(result.model_dump(), indent=2))
        return
    if args.cmd == "recommend":
        result = recommend_plants(
            zone_type=args.zone_type,
            style=args.style,
            conditions={"zone": args.zone, "sun": args.sun, "water": args.water},
            area_sqft=args.area,
        )
        print(json.dumps(result.model_dump(), indent=2))
        return
    if args.cmd == "info":
        result = get_plant_info(args.plant_id_or_name)
        print(json.dumps(result.model_dump(), indent=2))


if __name__ == "__main__":
    main()
