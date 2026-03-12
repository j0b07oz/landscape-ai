from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


BASE_PLANTS = [
    ("Dwarf Yaupon Holly", "Ilex vomitoria", "shrub", ["7a", "7b", "8a", "8b", "9a"], "full", "low", 5, 5, "evergreen", True, ["foundation", "hedge"]),
    ("Loropetalum", "Loropetalum chinense", "shrub", ["7b", "8a", "8b", "9a"], "full", "medium", 8, 8, "evergreen", False, ["foundation", "screen"]),
    ("Knockout Rose", "Rosa x", "shrub", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 4, 4, "deciduous", False, ["border", "foundation"]),
    ("Dwarf Gardenia", "Gardenia jasminoides", "shrub", ["7b", "8a", "8b", "9a"], "part", "medium", 3, 3, "evergreen", True, ["foundation", "accent"]),
    ("Boxwood", "Buxus sempervirens", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 4, 4, "evergreen", True, ["foundation", "hedge"]),
    ("Indian Hawthorn", "Rhaphiolepis indica", "shrub", ["7b", "8a", "8b", "9a"], "full", "medium", 4, 5, "evergreen", True, ["foundation", "border"]),
    ("Nandina", "Nandina domestica", "shrub", ["6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "low", 6, 4, "evergreen", True, ["foundation", "screen"]),
    ("Wax Myrtle", "Morella cerifera", "shrub", ["7a", "7b", "8a", "8b", "9a"], "full", "low", 12, 10, "evergreen", True, ["screen", "native"]),
    ("Abelia", "Abelia x grandiflora", "shrub", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 5, 5, "semi-evergreen", True, ["foundation", "border"]),
    ("Camellia", "Camellia japonica", "shrub", ["7a", "7b", "8a", "8b", "9a"], "part", "medium", 10, 8, "evergreen", True, ["specimen", "foundation"]),
    ("Azalea", "Rhododendron spp.", "shrub", ["6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 5, 5, "evergreen", False, ["foundation", "border"]),
    ("Distylium", "Distylium x", "shrub", ["7a", "7b", "8a", "8b", "9a"], "part", "low", 4, 4, "evergreen", True, ["foundation", "hedge"]),
    ("Hosta", "Hosta spp.", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "shade", "medium", 2, 3, "deciduous", False, ["shade_garden", "groundcover"]),
    ("Japanese Painted Fern", "Athyrium niponicum", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "shade", "medium", 2, 2, "deciduous", True, ["shade_garden", "groundcover"]),
    ("Astilbe", "Astilbe chinensis", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "high", 2.5, 2, "deciduous", True, ["shade_garden", "border"]),
    ("Caladium", "Caladium bicolor", "perennial_shade", ["8a", "8b", "9a", "9b"], "part", "medium", 1.5, 1.5, "deciduous", False, ["accent", "shade_garden"]),
    ("Oakleaf Hydrangea", "Hydrangea quercifolia", "shrub", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 7, 8, "deciduous", True, ["native", "specimen"]),
    ("Endless Summer Hydrangea", "Hydrangea macrophylla", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"], "part", "medium", 4, 4, "deciduous", False, ["foundation", "specimen"]),
    ("Lantana", "Lantana camara", "perennial_sun", ["7b", "8a", "8b", "9a", "9b"], "full", "low", 3, 4, "deciduous", True, ["pollinator", "border"]),
    ("Salvia", "Salvia greggii", "perennial_sun", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 3, "semi-evergreen", True, ["pollinator", "border"]),
    ("Coneflower", "Echinacea purpurea", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 2, "deciduous", True, ["native", "pollinator"]),
    ("Black-eyed Susan", "Rudbeckia fulgida", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 2.5, 2, "deciduous", True, ["native", "border"]),
    ("Daylily", "Hemerocallis spp.", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 2.5, 2, "deciduous", True, ["border", "mass"]),
    ("Muhly Grass", "Muhlenbergia capillaris", "perennial_sun", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 3, "deciduous", True, ["native", "accent"]),
    ("Crepe Myrtle", "Lagerstroemia indica", "tree", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 20, 15, "deciduous", True, ["tree", "specimen"]),
    ("Live Oak", "Quercus virginiana", "tree", ["7b", "8a", "8b", "9a"], "full", "medium", 60, 70, "evergreen", True, ["tree", "shade"]),
    ("Bald Cypress", "Taxodium distichum", "tree", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "high", 60, 30, "deciduous", True, ["tree", "native"]),
    ("Southern Magnolia", "Magnolia grandiflora", "tree", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 50, 30, "evergreen", True, ["tree", "specimen"]),
    ("Red Maple", "Acer rubrum", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 45, 35, "deciduous", False, ["tree", "shade"]),
    ("Flowering Dogwood", "Cornus florida", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 25, 25, "deciduous", True, ["tree", "understory"]),
    ("River Birch", "Betula nigra", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "high", 45, 35, "deciduous", True, ["tree", "native"]),
    ("Eastern Redbud", "Cercis canadensis", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 25, 25, "deciduous", True, ["tree", "native"]),
    ("Asiatic Jasmine", "Trachelospermum asiaticum", "groundcover", ["7a", "7b", "8a", "8b", "9a"], "part", "medium", 1, 3, "evergreen", True, ["groundcover", "slope"]),
    ("Liriope", "Liriope muscari", "groundcover", ["6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 1.5, 1.5, "evergreen", True, ["groundcover", "edging"]),
    ("Mondo Grass", "Ophiopogon japonicus", "groundcover", ["6b", "7a", "7b", "8a", "8b", "9a"], "shade", "medium", 1, 1, "evergreen", True, ["groundcover", "edging"]),
    ("Creeping Phlox", "Phlox subulata", "groundcover", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 0.5, 2, "semi-evergreen", True, ["groundcover", "slope"]),
    ("American Beautyberry", "Callicarpa americana", "native_shrub", ["6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 6, 6, "deciduous", True, ["native", "wildlife"]),
    ("Virginia Sweetspire", "Itea virginica", "native_shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 5, 5, "deciduous", True, ["native", "rain_garden"]),
    ("Spicebush", "Lindera benzoin", "native_shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 9, 8, "deciduous", True, ["native", "understory"]),
    ("Crossvine", "Bignonia capreolata", "vine", ["6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 20, 8, "semi-evergreen", True, ["native", "vine"]),
    ("Confederate Jasmine", "Trachelospermum jasminoides", "vine", ["7b", "8a", "8b", "9a"], "part", "medium", 15, 8, "evergreen", True, ["vine", "fragrant"]),
    ("Coral Honeysuckle", "Lonicera sempervirens", "vine", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 20, 8, "semi-evergreen", True, ["native", "vine"]),
    ("Agave", "Agave americana", "xeric", ["8a", "8b", "9a", "9b"], "full", "low", 5, 8, "evergreen", True, ["accent", "xeric"]),
    ("Yucca", "Yucca filamentosa", "xeric", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 4, "evergreen", True, ["xeric", "accent"]),
    ("Texas Sage", "Leucophyllum frutescens", "xeric", ["7b", "8a", "8b", "9a", "9b"], "full", "low", 6, 6, "evergreen", True, ["xeric", "screen"]),
    ("Blueberry", "Vaccinium corymbosum", "edible", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "medium", 6, 5, "deciduous", True, ["edible", "native"]),
    ("Fig", "Ficus carica", "edible", ["7a", "7b", "8a", "8b", "9a"], "full", "medium", 15, 15, "deciduous", True, ["edible", "tree"]),
    ("Pomegranate", "Punica granatum", "edible", ["7a", "7b", "8a", "8b", "9a"], "full", "low", 12, 10, "deciduous", True, ["edible", "xeric"]),
    ("Meyer Lemon", "Citrus x meyeri", "edible", ["8b", "9a", "9b"], "full", "medium", 10, 8, "evergreen", True, ["edible", "container"]),
    ("Satsuma Mandarin", "Citrus unshiu", "edible", ["8a", "8b", "9a", "9b"], "full", "medium", 12, 10, "evergreen", True, ["edible", "tree"]),
]


BLOOM = {
    "shrub": ("spring", "white", 36, "medium"),
    "perennial_shade": ("summer", "lavender", 18, "low"),
    "perennial_sun": ("summer", "mixed", 18, "low"),
    "tree": ("spring", "white", 240, "low"),
    "groundcover": ("spring", "mixed", 12, "low"),
    "native_shrub": ("spring", "white", 60, "low"),
    "vine": ("spring", "mixed", 96, "medium"),
    "xeric": ("summer", "mixed", 30, "low"),
    "edible": ("spring", "white", 72, "medium"),
}


REGIONS = {
    "5": ["Northeast", "Midwest"],
    "6": ["Northeast", "Midwest", "Southeast"],
    "7": ["Southeast", "South", "Midwest"],
    "8": ["Southeast", "South"],
    "9": ["South", "Southwest", "California"],
}


def variant_names(common: str, category: str) -> list[tuple[str, str]]:
    if category == "tree":
        return [
            (common, "Species"),
            (f"{common} 'Heritage'", "Heritage"),
            (f"{common} 'Columnar'", "Columnar"),
        ]
    if category in {"groundcover", "perennial_shade", "perennial_sun"}:
        return [
            (common, "Species"),
            (f"{common} Compact", "Compact"),
            (f"{common} 'Select'", "Select"),
        ]
    return [
        (common, "Species"),
        (f"Dwarf {common}", "Dwarf"),
        (f"{common} 'Select'", "Select"),
    ]


def variant_scientific(scientific: str, tag: str) -> str:
    if tag == "Species":
        return scientific
    if tag == "Compact":
        return f"{scientific} 'Compacta'"
    if tag == "Dwarf":
        return f"{scientific} 'Nana'"
    if tag == "Columnar":
        return f"{scientific} 'Fastigiata'"
    return f"{scientific} '{tag}'"


def variant_size(height: float, spread: float, tag: str) -> tuple[float, float]:
    if tag in {"Dwarf", "Compact"}:
        return (round(height * 0.65, 2), round(spread * 0.65, 2))
    if tag == "Columnar":
        return (height, round(max(2.0, spread * 0.45), 2))
    return (height, spread)


def native_regions(zones: list[str]) -> list[str]:
    regions = []
    for zone in zones:
        bucket = zone[0]
        for reg in REGIONS.get(bucket, []):
            if reg not in regions:
                regions.append(reg)
    return regions or ["South"]


def build_plants() -> list[dict]:
    plants: list[dict] = []
    idx = 1
    for common, scientific, category, zones, sun, water, height, spread, foliage, deer, uses in BASE_PLANTS:
        bloom_season, bloom_color, base_spacing, maintenance = BLOOM[category]
        for common_variant, tag in variant_names(common, category):
            v_height, v_spread = variant_size(height, spread, tag)
            spacing = max(8, int(base_spacing * (0.75 if tag in {"Dwarf", "Compact"} else 1.0)))
            plants.append(
                {
                    "id": f"plant-{idx:04d}",
                    "common_name": common_variant,
                    "scientific_name": variant_scientific(scientific, tag),
                    "zones": zones,
                    "sun": sun,
                    "water": water,
                    "mature_height_ft": v_height,
                    "mature_spread_ft": v_spread,
                    "growth_rate": "moderate" if tag != "Dwarf" else "slow",
                    "bloom_season": bloom_season,
                    "bloom_color": bloom_color,
                    "foliage_type": foliage,
                    "deer_resistant": deer,
                    "native_regions": native_regions(zones),
                    "spacing_inches": spacing,
                    "landscape_use": uses,
                    "maintenance": maintenance,
                    "description": (
                        f"{common_variant} is a {category.replace('_', ' ')} option for zones "
                        f"{zones[0]}-{zones[-1]} with {sun} sun preference."
                    ),
                }
            )
            idx += 1
    return plants


def build_zone_map() -> dict[str, str]:
    zone_map: dict[str, str] = {}
    for prefix in range(1000):
        if prefix < 60:
            zone = "6a"
        elif prefix < 140:
            zone = "6b"
        elif prefix < 220:
            zone = "7a"
        elif prefix < 300:
            zone = "7b"
        elif prefix < 430:
            zone = "8a"
        elif prefix < 560:
            zone = "8b"
        elif prefix < 710:
            zone = "8a"
        elif prefix < 780:
            zone = "6b"
        elif prefix < 880:
            zone = "7a"
        elif prefix < 950:
            zone = "8a"
        else:
            zone = "8b"
        zone_map[f"{prefix:03d}"] = zone

    zone_map.update(
        {
            "386": "8a",
            "387": "8a",
            "388": "8a",
            "389": "8a",
            "390": "8a",
            "391": "8a",
            "392": "8a",
            "393": "8a",
            "394": "8b",
            "395": "8b",
            "396": "8a",
            "397": "8a",
        }
    )
    return zone_map


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    plants = build_plants()
    zones = build_zone_map()
    (DATA_DIR / "usda_plants.json").write_text(json.dumps(plants, indent=2), encoding="utf-8")
    (DATA_DIR / "hardiness_zones.json").write_text(json.dumps(zones, indent=2), encoding="utf-8")
    print(f"Generated {len(plants)} plants")
    print(f"Generated {len(zones)} zip-prefix zones")


if __name__ == "__main__":
    main()

