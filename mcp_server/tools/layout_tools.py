from __future__ import annotations

import math
import uuid
from pathlib import Path
from typing import Any

import svgwrite

from mcp_server.design_state import get_state
from mcp_server.models.schemas import LayoutModel, Point, Zone
from mcp_server.resources.templates import get_style_template


DEFAULT_COLORS = {
    "lawn": "#86c06a",
    "planting_bed": "#4f8c4a",
    "hardscape_patio": "#8d8576",
    "hardscape_path": "#a69e90",
    "water_feature": "#5c93cc",
    "structure": "#7a6d5f",
    "tree": "#2f6f42",
    "accent": "#b8683d",
    "retaining_wall": "#8c7864",
    "fence": "#8e7259",
    "lighting": "#f0c35c",
}


def _new_zone_id(prefix: str) -> str:
    return f"{prefix}-{uuid.uuid4().hex[:8]}"


def _as_points(raw_points: list[dict[str, float]] | list[Point]) -> list[Point]:
    points: list[Point] = []
    for point in raw_points:
        if isinstance(point, Point):
            points.append(point)
        else:
            points.append(Point(x=float(point["x"]), y=float(point["y"])))
    return points


def _polygon_area(points: list[Point]) -> float:
    if len(points) < 3:
        return 0.0
    area = 0.0
    for idx in range(len(points)):
        x1, y1 = points[idx].x, points[idx].y
        x2, y2 = points[(idx + 1) % len(points)].x, points[(idx + 1) % len(points)].y
        area += (x1 * y2) - (x2 * y1)
    return abs(area) / 2.0


def _centroid(points: list[Point]) -> Point:
    if not points:
        return Point(x=0, y=0)
    x_sum = sum(point.x for point in points)
    y_sum = sum(point.y for point in points)
    return Point(x=x_sum / len(points), y=y_sum / len(points))


def _normalize_template_points(
    raw_points: list[dict[str, float]],
    lot_boundary: list[Point],
) -> list[Point]:
    if not raw_points:
        return []
    max_template = max(max(abs(p["x"]), abs(p["y"])) for p in raw_points)
    if max_template > 1.0:
        return _as_points(raw_points)
    min_x, min_y, max_x, max_y = _bounds(lot_boundary)
    width = max(max_x - min_x, 1.0)
    height = max(max_y - min_y, 1.0)
    return [
        Point(x=min_x + (point["x"] * width), y=min_y + (point["y"] * height))
        for point in raw_points
    ]


def _bounds(points: list[Point]) -> tuple[float, float, float, float]:
    if not points:
        return (0.0, 0.0, 100.0, 60.0)
    xs = [point.x for point in points]
    ys = [point.y for point in points]
    return (min(xs), min(ys), max(xs), max(ys))


def _default_lot_boundary() -> list[Point]:
    state = get_state()
    width = float(state.dimensions.get("width_ft", 80.0))
    depth = float(state.dimensions.get("depth_ft", 60.0))
    return [
        Point(x=0, y=0),
        Point(x=width, y=0),
        Point(x=width, y=depth),
        Point(x=0, y=depth),
    ]


def _zone_from_dict(zone_data: dict[str, Any]) -> Zone:
    zone = Zone(
        id=zone_data.get("id") or _new_zone_id(zone_data.get("zone_type", "zone")),
        zone_type=zone_data["zone_type"],
        shape_points=_as_points(zone_data.get("shape_points", [])),
        material=zone_data.get("material"),
        plant_list=zone_data.get("plant_list", []),
        label=zone_data.get("label"),
        properties=zone_data.get("properties", {}),
    )
    zone.dimensions.area_sqft = _polygon_area(zone.shape_points)
    return zone


def create_layout(
    lot_boundary: list[dict[str, float]] | list[Point] | None = None,
    style_preset: str | None = None,
    initial_zones: list[dict[str, Any]] | None = None,
) -> LayoutModel:
    state = get_state()
    boundary = _as_points(lot_boundary) if lot_boundary else _default_lot_boundary()
    zones: list[Zone] = []
    color_scheme = DEFAULT_COLORS.copy()

    if style_preset:
        template = get_style_template(style_preset)
        if not template:
            raise ValueError(f"Unknown style preset: {style_preset}")
        color_scheme.update(template.get("color_scheme", {}))
        for template_zone in template.get("zones", []):
            points = _normalize_template_points(template_zone["shape_points"], boundary)
            zone = Zone(
                id=template_zone.get("id") or _new_zone_id(template_zone["zone_type"]),
                zone_type=template_zone["zone_type"],
                shape_points=points,
                material=template_zone.get("material"),
                plant_list=template_zone.get("plant_list", []),
                label=template_zone.get("label"),
                properties=template_zone.get("properties", {}),
            )
            zone.dimensions.area_sqft = _polygon_area(zone.shape_points)
            zones.append(zone)

    for zone_data in initial_zones or []:
        zones.append(_zone_from_dict(zone_data))

    state.layout = LayoutModel(
        lot_boundary=boundary,
        style_preset=style_preset,
        zones=zones,
        color_scheme=color_scheme,
    )
    return state.layout


def modify_zone(zone_id: str, action: str, params: dict[str, Any]) -> Zone | dict[str, str]:
    state = get_state()
    zone = next((entry for entry in state.layout.zones if entry.id == zone_id), None)
    if zone is None:
        raise ValueError(f"Zone '{zone_id}' not found.")

    if action == "resize":
        scale = float(params.get("scale", 1.0))
        center = _centroid(zone.shape_points)
        resized: list[Point] = []
        for point in zone.shape_points:
            resized.append(
                Point(
                    x=center.x + ((point.x - center.x) * scale),
                    y=center.y + ((point.y - center.y) * scale),
                )
            )
        zone.shape_points = resized
    elif action == "move":
        dx = float(params.get("dx", 0))
        dy = float(params.get("dy", 0))
        zone.shape_points = [Point(x=point.x + dx, y=point.y + dy) for point in zone.shape_points]
    elif action == "reshape":
        zone.shape_points = _as_points(params.get("shape_points", []))
    elif action == "change_material":
        zone.material = params.get("material")
    elif action == "update_plants":
        zone.plant_list = params.get("plant_list", [])
    elif action == "set_label":
        zone.label = params.get("label")
    elif action == "delete":
        state.layout.zones = [entry for entry in state.layout.zones if entry.id != zone_id]
        return {"deleted": zone_id}
    else:
        raise ValueError(f"Unsupported action '{action}'.")

    zone.dimensions.area_sqft = _polygon_area(zone.shape_points)
    return zone


def add_element(
    element_type: str,
    position: dict[str, float],
    size: dict[str, float] | None = None,
    properties: dict[str, Any] | None = None,
) -> Zone:
    state = get_state()
    size = size or {"width_ft": 8, "length_ft": 8}
    properties = properties or {}
    x = float(position.get("x", 0))
    y = float(position.get("y", 0))
    width = float(size.get("width_ft", size.get("diameter_ft", 8)))
    length = float(size.get("length_ft", size.get("diameter_ft", 8)))

    if element_type == "tree":
        radius = float(size.get("diameter_ft", properties.get("mature_spread_ft", 20))) / 2.0
        points = [
            Point(x=x + (radius * math.cos(theta)), y=y + (radius * math.sin(theta)))
            for theta in [i * (math.pi / 8.0) for i in range(16)]
        ]
    else:
        points = [
            Point(x=x, y=y),
            Point(x=x + width, y=y),
            Point(x=x + width, y=y + length),
            Point(x=x, y=y + length),
        ]

    zone = Zone(
        id=_new_zone_id(element_type),
        zone_type=element_type,  # type: ignore[arg-type]
        shape_points=points,
        material=properties.get("material"),
        plant_list=properties.get("plant_list", []),
        label=properties.get("label", element_type.replace("_", " ").title()),
        properties=properties,
    )
    zone.dimensions.area_sqft = _polygon_area(zone.shape_points)
    state.layout.zones.append(zone)
    return zone


def apply_style(style_name: str) -> LayoutModel:
    state = get_state()
    boundary = state.layout.lot_boundary if state.layout.lot_boundary else _default_lot_boundary()
    return create_layout(lot_boundary=boundary, style_preset=style_name, initial_zones=[])


def render_layout_svg(output_path: str | None = None) -> str:
    state = get_state()
    layout = state.layout
    if not layout.lot_boundary:
        layout.lot_boundary = _default_lot_boundary()
    if not layout.color_scheme:
        layout.color_scheme = DEFAULT_COLORS.copy()

    min_x, min_y, max_x, max_y = _bounds(layout.lot_boundary)
    width_ft = max(1.0, max_x - min_x)
    height_ft = max(1.0, max_y - min_y)

    # Scale resolution based on lot size: larger lots get fewer px/ft to keep images reasonable.
    lot_area = width_ft * height_ft
    if lot_area > 10000:
        px_per_ft = 12
    elif lot_area > 4000:
        px_per_ft = 16
    else:
        px_per_ft = 20
    margin = 100
    legend_width = 280
    width_px = int(width_ft * px_per_ft) + (margin * 2) + legend_width
    height_px = int(height_ft * px_per_ft) + (margin * 2)

    drawing = svgwrite.Drawing(size=(width_px, height_px))
    drawing.add(drawing.rect(insert=(0, 0), size=(width_px, height_px), fill="#f8f7f3"))

    def map_point(point: Point) -> tuple[float, float]:
        return (
            margin + ((point.x - min_x) * px_per_ft),
            margin + ((point.y - min_y) * px_per_ft),
        )

    lot_points = [map_point(point) for point in layout.lot_boundary]
    drawing.add(
        drawing.polygon(
            points=lot_points,
            fill="#ffffff",
            stroke="#2d2a26",
            stroke_width=2,
        )
    )

    legend_types: set[str] = set()
    for zone in layout.zones:
        if not zone.shape_points:
            continue
        legend_types.add(zone.zone_type)
        fill = layout.color_scheme.get(zone.zone_type, DEFAULT_COLORS.get(zone.zone_type, "#999999"))
        points = [map_point(point) for point in zone.shape_points]
        drawing.add(
            drawing.polygon(
                points=points,
                fill=fill,
                fill_opacity=0.65,
                stroke="#2f2f2f",
                stroke_width=1.2,
            )
        )
        center = _centroid(zone.shape_points)
        cx, cy = map_point(center)
        label = zone.label or zone.zone_type.replace("_", " ").title()
        # Scale label font size to zone area so small zones get smaller text.
        zone_area_px = _polygon_area(zone.shape_points) * (px_per_ft ** 2)
        label_font = max(9, min(16, int(zone_area_px ** 0.25)))
        # Add a semi-transparent background pill behind the text for readability.
        text_width_est = len(label) * label_font * 0.55
        drawing.add(
            drawing.rect(
                insert=(cx - text_width_est / 2 - 4, cy - label_font + 1),
                size=(text_width_est + 8, label_font + 6),
                rx=3, ry=3,
                fill="white",
                fill_opacity=0.7,
            )
        )
        drawing.add(
            drawing.text(
                label,
                insert=(cx, cy),
                font_size=label_font,
                text_anchor="middle",
                fill="#1a1a1a",
                font_family="Arial",
            )
        )

    # North arrow — "N" at the tip (top), "S" at the base (bottom).
    nx = margin + int(width_ft * px_per_ft) - 30
    ny = margin + 40
    drawing.add(drawing.text("N", insert=(nx, ny - 32), text_anchor="middle", font_size=13, font_weight="bold", font_family="Arial", fill="#111"))
    drawing.add(drawing.polygon(points=[(nx, ny - 20), (nx - 6, ny - 8), (nx + 6, ny - 8)], fill="#111"))
    drawing.add(drawing.line(start=(nx, ny + 25), end=(nx, ny - 15), stroke="#111", stroke_width=2))
    drawing.add(drawing.text("S", insert=(nx, ny + 42), text_anchor="middle", font_size=11, font_family="Arial", fill="#555"))

    # Scale bar (10 ft).
    bar_len = px_per_ft * 10
    bar_x = margin
    bar_y = height_px - margin + 20
    drawing.add(drawing.line(start=(bar_x, bar_y), end=(bar_x + bar_len, bar_y), stroke="#111", stroke_width=3))
    drawing.add(drawing.line(start=(bar_x, bar_y - 6), end=(bar_x, bar_y + 6), stroke="#111", stroke_width=2))
    drawing.add(
        drawing.line(
            start=(bar_x + bar_len, bar_y - 6),
            end=(bar_x + bar_len, bar_y + 6),
            stroke="#111",
            stroke_width=2,
        )
    )
    drawing.add(drawing.text("10 ft", insert=(bar_x + (bar_len / 2), bar_y - 10), text_anchor="middle", font_size=11))

    legend_x = margin + int(width_ft * px_per_ft) + 40
    legend_y = margin + 20
    drawing.add(
        drawing.text(
            "Legend",
            insert=(legend_x, legend_y),
            font_size=18,
            font_weight="bold",
            fill="#111",
            font_family="Arial",
        )
    )
    row = 1
    for zone_type in sorted(legend_types):
        y = legend_y + (row * 26)
        fill = layout.color_scheme.get(zone_type, DEFAULT_COLORS.get(zone_type, "#999999"))
        drawing.add(drawing.rect(insert=(legend_x, y - 13), size=(16, 16), fill=fill, stroke="#222", rx=2, ry=2))
        drawing.add(
            drawing.text(
                zone_type.replace("_", " ").title(),
                insert=(legend_x + 24, y),
                font_size=13,
                fill="#222",
                font_family="Arial",
            )
        )
        row += 1

    # Show lot dimensions in footer.
    dim_text = f"{width_ft:.0f} ft × {height_ft:.0f} ft ({width_ft * height_ft:.0f} sq ft)"
    drawing.add(
        drawing.text(
            dim_text,
            insert=(margin + int(width_ft * px_per_ft) / 2, height_px - margin + 50),
            text_anchor="middle",
            font_size=12,
            fill="#555",
            font_family="Arial",
        )
    )

    svg_string = drawing.tostring()
    if output_path:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(svg_string, encoding="utf-8")
    return svg_string


def get_layout_svg() -> str:
    state = get_state()
    output_path = state.output_dir / "current_layout.svg"
    return render_layout_svg(str(output_path))

