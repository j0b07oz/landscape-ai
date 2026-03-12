from __future__ import annotations

import json
import math
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

from mcp_server.design_state import get_state
from mcp_server.models.schemas import (
    PlantRecord,
    PlantRecommendation,
    PlantRecommendationItem,
    PlantSearchResult,
)

ROOT_DIR = Path(__file__).resolve().parents[2]
PLANT_DB_PATH = ROOT_DIR / "data" / "usda_plants.json"
ZONE_MAP_PATH = ROOT_DIR / "data" / "hardiness_zones.json"


def _load_json(path: Path) -> Any:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def _plant_records() -> list[PlantRecord]:
    data = _load_json(PLANT_DB_PATH)
    return [PlantRecord(**entry) for entry in data]


def _zone_map() -> dict[str, str]:
    return _load_json(ZONE_MAP_PATH)


def lookup_zone_by_zip(zip_code: str | None) -> str | None:
    if not zip_code:
        return None
    digits = "".join(ch for ch in zip_code if ch.isdigit())
    if len(digits) < 3:
        return None
    prefix = digits[:3]
    zone = _zone_map().get(prefix)
    if zone:
        return zone
    # Fallback heuristic when an exact prefix is not available.
    bucket = int(prefix) // 100
    heuristics = {
        0: "6a",
        1: "6b",
        2: "7a",
        3: "7b",
        4: "8a",
        5: "8b",
        6: "8a",
        7: "6b",
        8: "7a",
        9: "8b",
    }
    return heuristics.get(bucket, "7a")


def _text_score(query: str, plant: PlantRecord) -> float:
    if not query:
        return 1.0
    q = query.lower().strip()
    common = plant.common_name.lower()
    scientific = plant.scientific_name.lower()
    if q in common or q in scientific:
        return 2.5
    score_common = SequenceMatcher(None, q, common).ratio()
    score_scientific = SequenceMatcher(None, q, scientific).ratio()
    return max(score_common, score_scientific)


def _matches_filter(
    plant: PlantRecord,
    zone: str | None = None,
    sun: str | None = None,
    water: str | None = None,
    height_range: list[float] | None = None,
    bloom_season: str | None = None,
    deer_resistant: bool | None = None,
    maintenance: str | None = None,
    landscape_use: str | None = None,
) -> bool:
    if zone and zone not in plant.zones:
        return False
    if sun and sun.lower() != plant.sun:
        return False
    if water and water.lower() != plant.water:
        return False
    if height_range and len(height_range) == 2:
        min_h, max_h = height_range
        if not (min_h <= plant.mature_height_ft <= max_h):
            return False
    if bloom_season and bloom_season.lower() != plant.bloom_season:
        return False
    if deer_resistant is not None and deer_resistant != plant.deer_resistant:
        return False
    if maintenance and maintenance.lower() != plant.maintenance:
        return False
    if landscape_use and landscape_use.lower() not in [
        entry.lower() for entry in plant.landscape_use
    ]:
        return False
    return True


def search_plants(
    query: str | None = None,
    zone: str | None = None,
    sun: str | None = None,
    water: str | None = None,
    height_range: list[float] | None = None,
    bloom_season: str | None = None,
    deer_resistant: bool | None = None,
    maintenance: str | None = None,
    landscape_use: str | None = None,
    limit: int = 25,
) -> PlantSearchResult:
    records = _plant_records()
    ranked: list[tuple[float, PlantRecord]] = []

    for plant in records:
        if not _matches_filter(
            plant,
            zone=zone,
            sun=sun,
            water=water,
            height_range=height_range,
            bloom_season=bloom_season,
            deer_resistant=deer_resistant,
            maintenance=maintenance,
            landscape_use=landscape_use,
        ):
            continue
        score = _text_score(query or "", plant)
        # Bias toward larger zone overlap and low maintenance when no strict query.
        if zone and zone in plant.zones:
            score += 0.2
        if maintenance is None and plant.maintenance == "low":
            score += 0.05
        ranked.append((score, plant))

    ranked.sort(key=lambda item: item[0], reverse=True)
    results = [plant for _, plant in ranked[: max(1, limit)]]

    return PlantSearchResult(query=query, total_matches=len(ranked), results=results)


def _zone_use_from_text(zone_type: str) -> str:
    zt = zone_type.lower()
    if "foundation" in zt:
        return "foundation"
    if "border" in zt:
        return "border"
    if "screen" in zt:
        return "screen"
    if "groundcover" in zt:
        return "groundcover"
    if "shade" in zt:
        return "shade_garden"
    return "specimen"


def recommend_plants(
    zone_type: str,
    style: str | None = None,
    conditions: dict[str, Any] | None = None,
    area_sqft: float = 120.0,
    max_species: int = 5,
) -> PlantRecommendation:
    conditions = conditions or {}
    state = get_state()
    zone = conditions.get("zone") or state.hardiness_zone
    sun = conditions.get("sun") or state.sun_exposure
    water = conditions.get("water")
    maintenance = conditions.get("maintenance")
    desired_use = _zone_use_from_text(zone_type)

    candidates = search_plants(
        query=style,
        zone=zone,
        sun=sun,
        water=water,
        maintenance=maintenance,
        landscape_use=desired_use,
        limit=200,
    ).results

    if not candidates:
        candidates = search_plants(
            query=style,
            zone=zone,
            sun=sun,
            water=water,
            limit=200,
        ).results

    selected = candidates[: max(1, max_species)]
    area_per_species = max(20.0, area_sqft / max(1, len(selected)))
    palette: list[PlantRecommendationItem] = []
    notes: list[str] = []

    for plant in selected:
        spacing_ft = max(1.0, plant.spacing_inches / 12.0)
        quantity = max(1, math.ceil(area_per_species / (spacing_ft * spacing_ft)))
        rationale = (
            f"Fits {zone or 'local'} conditions with {plant.sun} sun and "
            f"{plant.water} water preference."
        )
        palette.append(
            PlantRecommendationItem(
                plant_id=plant.id,
                common_name=plant.common_name,
                scientific_name=plant.scientific_name,
                quantity=quantity,
                spacing_inches=plant.spacing_inches,
                rationale=rationale,
            )
        )

    if style:
        notes.append(f"Palette tuned for style: {style}.")
    if zone:
        notes.append(f"Filtered for USDA zone {zone}.")
    if sun:
        notes.append(f"Matched to {sun} sun exposure.")

    state.plant_selections[zone_type] = [item.plant_id for item in palette]
    return PlantRecommendation(
        zone_type=zone_type,
        style=style,
        conditions=conditions,
        palette=palette,
        notes=notes,
    )


def get_plant_info(plant_id_or_name: str) -> PlantRecord:
    needle = plant_id_or_name.strip().lower()
    for plant in _plant_records():
        if needle == plant.id.lower():
            return plant
        if needle == plant.common_name.lower():
            return plant
        if needle == plant.scientific_name.lower():
            return plant
    # Fuzzy fallback.
    ranked = sorted(
        _plant_records(),
        key=lambda item: _text_score(needle, item),
        reverse=True,
    )
    if not ranked:
        raise ValueError(f"No plant found for '{plant_id_or_name}'.")
    return ranked[0]

