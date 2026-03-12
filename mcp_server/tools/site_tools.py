from __future__ import annotations

from pathlib import Path
from typing import Any

import svgwrite

from mcp_server.design_state import get_state
from mcp_server.models.schemas import Point, SiteContext, SunMap, SunZone
from mcp_server.tools.plant_tools import lookup_zone_by_zip


def _build_context() -> SiteContext:
    state = get_state()
    return SiteContext(
        zip_code=state.zip_code,
        hardiness_zone=state.hardiness_zone,
        soil_type=state.soil_type,
        sun_exposure=state.sun_exposure,
        orientation=state.orientation,  # type: ignore[arg-type]
        irrigation=state.irrigation,
        dimensions=state.dimensions,
        analysis=state.site_analysis,
    )


def analyze_photo(analysis_json: dict[str, Any]) -> SiteContext:
    state = get_state()
    state.site_analysis = analysis_json

    extracted_dims = analysis_json.get("approx_dimensions", {})
    if isinstance(extracted_dims, dict):
        width = extracted_dims.get("width_ft")
        depth = extracted_dims.get("depth_ft")
        if width:
            state.dimensions["width_ft"] = float(width)
        if depth:
            state.dimensions["depth_ft"] = float(depth)

    if "sun_exposure" in analysis_json:
        state.sun_exposure = str(analysis_json["sun_exposure"])
    if "orientation" in analysis_json:
        state.orientation = str(analysis_json["orientation"]).lower()

    return _build_context()


def set_site_conditions(
    zip_code: str | None = None,
    soil_type: str | None = None,
    sun_exposure: str | None = None,
    orientation: str | None = None,
    irrigation: str | None = None,
    dimensions: dict[str, float] | None = None,
) -> SiteContext:
    state = get_state()
    if zip_code:
        state.zip_code = zip_code
        zone = lookup_zone_by_zip(zip_code)
        if zone:
            state.hardiness_zone = zone
    if soil_type:
        state.soil_type = soil_type
    if sun_exposure:
        state.sun_exposure = sun_exposure
    if orientation:
        state.orientation = orientation.lower()
    if irrigation:
        state.irrigation = irrigation
    if dimensions:
        for key, value in dimensions.items():
            state.dimensions[key] = float(value)

    return _build_context()


def _lot_bounds() -> tuple[float, float]:
    state = get_state()
    width = float(state.dimensions.get("width_ft", 80.0))
    depth = float(state.dimensions.get("depth_ft", 60.0))
    return width, depth


def get_sun_map() -> SunMap:
    state = get_state()
    orientation = state.orientation or "south"
    width, depth = _lot_bounds()

    # Simple orientation-based partitioning. Front/south zones get the most sun.
    top_sun = 8.0 if orientation in {"south", "west"} else 6.0
    bottom_sun = 4.0 if orientation in {"south", "west"} else 5.0
    east_sun = 6.5 if orientation in {"east", "south"} else 5.0
    west_sun = 5.5 if orientation in {"west", "south"} else 4.5

    zones = [
        SunZone(
            zone_name="front_band",
            sun_hours=top_sun,
            shade_level="full_sun" if top_sun >= 7 else "part_sun",
            polygon=[
                Point(x=0, y=0),
                Point(x=width, y=0),
                Point(x=width, y=depth * 0.3),
                Point(x=0, y=depth * 0.3),
            ],
        ),
        SunZone(
            zone_name="rear_band",
            sun_hours=bottom_sun,
            shade_level="part_shade" if bottom_sun < 5 else "part_sun",
            polygon=[
                Point(x=0, y=depth * 0.7),
                Point(x=width, y=depth * 0.7),
                Point(x=width, y=depth),
                Point(x=0, y=depth),
            ],
        ),
        SunZone(
            zone_name="east_side",
            sun_hours=east_sun,
            shade_level="part_sun" if east_sun >= 6 else "part_shade",
            polygon=[
                Point(x=0, y=depth * 0.3),
                Point(x=width * 0.5, y=depth * 0.3),
                Point(x=width * 0.5, y=depth * 0.7),
                Point(x=0, y=depth * 0.7),
            ],
        ),
        SunZone(
            zone_name="west_side",
            sun_hours=west_sun,
            shade_level="part_shade" if west_sun < 6 else "part_sun",
            polygon=[
                Point(x=width * 0.5, y=depth * 0.3),
                Point(x=width, y=depth * 0.3),
                Point(x=width, y=depth * 0.7),
                Point(x=width * 0.5, y=depth * 0.7),
            ],
        ),
    ]

    output_path = state.output_dir / "sun_map.svg"
    _write_sun_svg(output_path, zones, width, depth)
    sun_map = SunMap(orientation=orientation, zones=zones, svg_path=str(output_path))
    state.site_analysis["sun_map"] = sun_map.model_dump()
    return sun_map


def _write_sun_svg(path: Path, zones: list[SunZone], width_ft: float, depth_ft: float) -> None:
    colors = {
        "full_sun": "#f9d56e",
        "part_sun": "#f4e9a1",
        "part_shade": "#b7d3a8",
        "shade": "#8cae93",
    }
    px_per_ft = 10
    margin = 40
    width_px = int(width_ft * px_per_ft) + (margin * 2)
    depth_px = int(depth_ft * px_per_ft) + (margin * 2)
    drawing = svgwrite.Drawing(size=(width_px, depth_px))
    drawing.add(drawing.rect(insert=(0, 0), size=(width_px, depth_px), fill="#f7f6f2"))

    def map_point(point: Point) -> tuple[float, float]:
        return (margin + (point.x * px_per_ft), margin + (point.y * px_per_ft))

    for zone in zones:
        points = [map_point(point) for point in zone.polygon]
        fill = colors.get(zone.shade_level, "#cccccc")
        drawing.add(
            drawing.polygon(points=points, fill=fill, fill_opacity=0.65, stroke="#555", stroke_width=1)
        )
        center_x = sum(point[0] for point in points) / len(points)
        center_y = sum(point[1] for point in points) / len(points)
        drawing.add(
            drawing.text(
                f"{zone.zone_name} ({zone.sun_hours:.1f}h)",
                insert=(center_x, center_y),
                text_anchor="middle",
                font_size=11,
                fill="#111",
                font_family="Arial",
            )
        )

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(drawing.tostring(), encoding="utf-8")

