from __future__ import annotations

import json
import math
from collections import defaultdict
from pathlib import Path
from typing import Any

from mcp_server.design_state import get_state
from mcp_server.models.schemas import MaterialLineItem, MaterialsEstimate, Point, Zone

ROOT_DIR = Path(__file__).resolve().parents[2]
MATERIALS_PATH = ROOT_DIR / "data" / "materials_catalog.json"


def _load_catalog() -> dict[str, Any]:
    if not MATERIALS_PATH.exists():
        return {}
    return json.loads(MATERIALS_PATH.read_text(encoding="utf-8"))


def _polygon_area(points: list[Point]) -> float:
    if len(points) < 3:
        return 0.0
    area = 0.0
    for idx in range(len(points)):
        x1, y1 = points[idx].x, points[idx].y
        x2, y2 = points[(idx + 1) % len(points)].x, points[(idx + 1) % len(points)].y
        area += (x1 * y2) - (x2 * y1)
    return abs(area) / 2.0


def _polygon_perimeter(points: list[Point]) -> float:
    if len(points) < 2:
        return 0.0
    length = 0.0
    for idx in range(len(points)):
        p1 = points[idx]
        p2 = points[(idx + 1) % len(points)]
        length += ((p2.x - p1.x) ** 2 + (p2.y - p1.y) ** 2) ** 0.5
    return length


def _price_range(catalog: dict[str, Any], section: str, key: str, fallback: list[float]) -> list[float]:
    section_data = catalog.get(section, {})
    item = section_data.get(key)
    if not item:
        return fallback
    return item.get("price_range", fallback)


def _add_item(bucket: dict[tuple[str, str, str], MaterialLineItem], item: MaterialLineItem) -> None:
    key = (item.name, item.unit, item.category)
    existing = bucket.get(key)
    if existing:
        existing.quantity += item.quantity
        existing.low_cost += item.low_cost
        existing.mid_cost += item.mid_cost
        existing.high_cost += item.high_cost
        return
    bucket[key] = item


def _round_quantity(unit: str, quantity: float) -> float:
    if unit in {"cu_yd", "ton", "each", "linear_ft"}:
        return float(math.ceil(quantity))
    return round(quantity, 2)


def _plant_item_cost(catalog: dict[str, Any], plant_name: str, quantity: int) -> MaterialLineItem:
    prices = _price_range(catalog, "plants", "default", [8, 14, 22])
    return MaterialLineItem(
        name=f"Plant - {plant_name}",
        category="nursery",
        unit="each",
        quantity=quantity,
        low_cost=prices[0] * quantity,
        mid_cost=prices[1] * quantity,
        high_cost=prices[2] * quantity,
        notes="Estimated from spacing and bed area.",
    )


def _estimate_plant_count(zone: Zone, area_sqft: float) -> int:
    spacing_inches = int(zone.properties.get("spacing_inches", 24))
    spacing_ft = max(1.0, spacing_inches / 12.0)
    return max(1, math.ceil(area_sqft / (spacing_ft * spacing_ft)))


def estimate_materials() -> MaterialsEstimate:
    state = get_state()
    catalog = _load_catalog()
    merged_items: dict[tuple[str, str, str], MaterialLineItem] = {}
    assumptions: list[str] = [
        "Hardscape includes 10% waste for cuts and breakage.",
        "Mulch includes 5% settling factor and is rounded to whole cubic yards.",
        "Plants are estimated from spacing unless explicit counts are provided.",
    ]

    for zone in state.layout.zones:
        area_sqft = zone.dimensions.area_sqft or _polygon_area(zone.shape_points)
        if area_sqft <= 0:
            continue

        if zone.zone_type == "planting_bed":
            mulch_key = zone.properties.get("mulch_type", "hardwood_mulch")
            mulch_prices = _price_range(catalog, "mulch", mulch_key, [35, 45, 60])
            depth_ft = float(zone.properties.get("mulch_depth_in", 3.0)) / 12.0
            mulch_cy = (area_sqft * depth_ft / 27.0) * 1.05
            mulch_qty = _round_quantity("cu_yd", mulch_cy)
            _add_item(
                merged_items,
                MaterialLineItem(
                    name=mulch_key.replace("_", " ").title(),
                    category="landscape_supply",
                    unit="cu_yd",
                    quantity=mulch_qty,
                    low_cost=mulch_qty * mulch_prices[0],
                    mid_cost=mulch_qty * mulch_prices[1],
                    high_cost=mulch_qty * mulch_prices[2],
                    notes='Coverage assumes 3" depth.',
                ),
            )

            compost_prices = _price_range(catalog, "soil_amendments", "compost", [35, 50, 70])
            compost_cy = area_sqft * (1.0 / 12.0) / 27.0
            compost_qty = _round_quantity("cu_yd", compost_cy)
            _add_item(
                merged_items,
                MaterialLineItem(
                    name="Compost",
                    category="landscape_supply",
                    unit="cu_yd",
                    quantity=compost_qty,
                    low_cost=compost_qty * compost_prices[0],
                    mid_cost=compost_qty * compost_prices[1],
                    high_cost=compost_qty * compost_prices[2],
                    notes='Soil amendment at ~1" depth.',
                ),
            )

            plant_names = zone.plant_list or ["Mixed Perennials"]
            total_count = _estimate_plant_count(zone, area_sqft)
            each_count = max(1, math.ceil(total_count / len(plant_names)))
            for plant_name in plant_names:
                _add_item(merged_items, _plant_item_cost(catalog, plant_name, each_count))

            edging_prices = _price_range(catalog, "edging", "steel", [2.5, 4.0, 6.0])
            perimeter = _polygon_perimeter(zone.shape_points)
            edging_qty = _round_quantity("linear_ft", perimeter)
            _add_item(
                merged_items,
                MaterialLineItem(
                    name="Steel Edging",
                    category="hardware_store",
                    unit="linear_ft",
                    quantity=edging_qty,
                    low_cost=edging_qty * edging_prices[0],
                    mid_cost=edging_qty * edging_prices[1],
                    high_cost=edging_qty * edging_prices[2],
                ),
            )

        elif zone.zone_type in {"hardscape_patio", "hardscape_path"}:
            material_key = (zone.material or "concrete_pavers").lower().replace(" ", "_")
            hardscape_prices = _price_range(catalog, "hardscape", material_key, [5, 8, 12])
            hardscape_sqft = _round_quantity("sq_ft", area_sqft * 1.10)
            _add_item(
                merged_items,
                MaterialLineItem(
                    name=material_key.replace("_", " ").title(),
                    category="landscape_supply",
                    unit="sq_ft",
                    quantity=hardscape_sqft,
                    low_cost=hardscape_sqft * hardscape_prices[0],
                    mid_cost=hardscape_sqft * hardscape_prices[1],
                    high_cost=hardscape_sqft * hardscape_prices[2],
                    notes="Includes 10% waste factor.",
                ),
            )

            fabric_prices = _price_range(catalog, "accessories", "landscape_fabric", [0.2, 0.35, 0.6])
            _add_item(
                merged_items,
                MaterialLineItem(
                    name="Landscape Fabric",
                    category="hardware_store",
                    unit="sq_ft",
                    quantity=area_sqft,
                    low_cost=area_sqft * fabric_prices[0],
                    mid_cost=area_sqft * fabric_prices[1],
                    high_cost=area_sqft * fabric_prices[2],
                ),
            )

        elif zone.zone_type == "tree":
            tree_name = zone.properties.get("species", zone.label or "Ornamental Tree")
            _add_item(merged_items, _plant_item_cost(catalog, tree_name, 1))
            stake_prices = _price_range(catalog, "accessories", "stakes", [1.5, 2.5, 4.0])
            _add_item(
                merged_items,
                MaterialLineItem(
                    name="Tree Stakes",
                    category="hardware_store",
                    unit="each",
                    quantity=2,
                    low_cost=2 * stake_prices[0],
                    mid_cost=2 * stake_prices[1],
                    high_cost=2 * stake_prices[2],
                    notes="Two stakes per newly installed tree.",
                ),
            )

    if state.irrigation and state.irrigation.lower() != "none":
        bed_area = sum(
            (zone.dimensions.area_sqft or _polygon_area(zone.shape_points))
            for zone in state.layout.zones
            if zone.zone_type == "planting_bed"
        )
        drip_prices = _price_range(catalog, "irrigation", "drip_line", [0.45, 0.65, 1.0])
        drip_length = _round_quantity("linear_ft", bed_area * 0.7)
        _add_item(
            merged_items,
            MaterialLineItem(
                name="Drip Line",
                category="hardware_store",
                unit="linear_ft",
                quantity=drip_length,
                low_cost=drip_length * drip_prices[0],
                mid_cost=drip_length * drip_prices[1],
                high_cost=drip_length * drip_prices[2],
            ),
        )

    line_items = sorted(merged_items.values(), key=lambda item: (item.category, item.name))
    total_low = sum(item.low_cost for item in line_items)
    total_mid = sum(item.mid_cost for item in line_items)
    total_high = sum(item.high_cost for item in line_items)

    estimate = MaterialsEstimate(
        line_items=line_items,
        total_low=round(total_low, 2),
        total_mid=round(total_mid, 2),
        total_high=round(total_high, 2),
        assumptions=assumptions,
    )
    state.materials_estimate = estimate
    return estimate


def generate_shopping_list(format: str = "markdown") -> str:
    state = get_state()
    estimate = state.materials_estimate or estimate_materials()

    grouped: dict[str, list[MaterialLineItem]] = defaultdict(list)
    labels = {
        "nursery": "Nursery",
        "landscape_supply": "Landscape Supply",
        "hardware_store": "Hardware Store",
    }
    for item in estimate.line_items:
        grouped[item.category].append(item)

    if format.lower() == "json":
        payload = {
            "groups": {
                labels[key]: [line.model_dump() for line in items] for key, items in grouped.items()
            },
            "total_cost_range": [estimate.total_low, estimate.total_high],
        }
        return json.dumps(payload, indent=2)

    lines: list[str] = []
    for category in ["nursery", "landscape_supply", "hardware_store"]:
        entries = grouped.get(category, [])
        if not entries:
            continue
        lines.append(f"### {labels[category]}")
        lines.append("| Item | Qty | Unit | Low | Mid | High |")
        lines.append("|---|---:|---|---:|---:|---:|")
        for item in entries:
            lines.append(
                f"| {item.name} | {item.quantity:.2f} | {item.unit} | "
                f"${item.low_cost:.2f} | ${item.mid_cost:.2f} | ${item.high_cost:.2f} |"
            )
        lines.append("")

    lines.append(
        f"**Total Cost Range:** ${estimate.total_low:.2f} - ${estimate.total_high:.2f} "
        f"(midpoint ${estimate.total_mid:.2f})"
    )
    return "\n".join(lines)

