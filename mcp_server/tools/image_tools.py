from __future__ import annotations

import base64
import io
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

from mcp_server.design_state import get_state
from mcp_server.models.schemas import ExportResult, Point, RenderResult, SiteAnalysisPrompt, Zone
from mcp_server.tools import estimate_tools
from mcp_server.tools.layout_tools import render_layout_svg

try:
    import cairosvg
except Exception:  # pragma: no cover
    cairosvg = None


def _parse_resolution(resolution: str) -> tuple[int, int]:
    if "x" not in resolution.lower():
        return (1920, 1080)
    width_s, height_s = resolution.lower().split("x", maxsplit=1)
    try:
        return (int(width_s), int(height_s))
    except ValueError:
        return (1920, 1080)


def _load_font(size: int) -> ImageFont.ImageFont:
    try:
        return ImageFont.truetype("arial.ttf", size)
    except Exception:
        return ImageFont.load_default()


def _layout_bounds() -> tuple[float, float, float, float]:
    state = get_state()
    points = state.layout.lot_boundary
    if not points:
        return (0.0, 0.0, 100.0, 60.0)
    xs = [point.x for point in points]
    ys = [point.y for point in points]
    return (min(xs), min(ys), max(xs), max(ys))


def _map_to_image(point: Point, image_size: tuple[int, int], bounds: tuple[float, float, float, float]) -> tuple[int, int]:
    min_x, min_y, max_x, max_y = bounds
    width = max(1.0, max_x - min_x)
    height = max(1.0, max_y - min_y)
    x_ratio = (point.x - min_x) / width
    y_ratio = (point.y - min_y) / height
    return (int(x_ratio * image_size[0]), int(y_ratio * image_size[1]))


def _zone_color(zone: Zone) -> tuple[int, int, int, int]:
    colors = {
        "planting_bed": (46, 125, 50, 120),
        "hardscape_patio": (130, 124, 110, 140),
        "hardscape_path": (155, 147, 132, 130),
        "lawn": (113, 179, 94, 90),
        "water_feature": (80, 140, 204, 140),
        "tree": (35, 102, 67, 110),
        "accent": (190, 102, 61, 130),
        "structure": (114, 99, 84, 140),
    }
    return colors.get(zone.zone_type, (140, 140, 140, 110))


def upload_site_photo(image_path: str) -> SiteAnalysisPrompt:
    state = get_state()
    path = Path(image_path).expanduser().resolve()
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {path}")

    raw = path.read_bytes()
    img = Image.open(io.BytesIO(raw))
    encoded = base64.b64encode(raw).decode("utf-8")
    state.site_photo = str(path)

    prompt = (
        "Analyze this landscape site photo and return JSON with keys: "
        "lot_shape, existing_structures, trees_vegetation, hardscape, fencing, "
        "sun_exposure, slope, approx_dimensions (width_ft/depth_ft), orientation, "
        "and constraints."
    )
    return SiteAnalysisPrompt(
        image_path=str(path),
        image_base64=encoded,
        image_width_px=img.width,
        image_height_px=img.height,
        suggested_prompt=prompt,
    )


def _generate_plan_png(resolution: str) -> Path:
    state = get_state()
    width, height = _parse_resolution(resolution)
    svg_path = state.output_dir / "current_layout.svg"
    png_path = state.output_dir / "plan_render.png"
    render_layout_svg(str(svg_path))

    if cairosvg is None:
        raise RuntimeError(
            "cairosvg is required to render plan mode output. "
            "Install it with: pip install landscape-ai[render]"
        )
    cairosvg.svg2png(
        url=str(svg_path),
        write_to=str(png_path),
        output_width=width,
        output_height=height,
    )
    return png_path


def _draw_zone_overlay(base_img: Image.Image) -> Image.Image:
    state = get_state()
    overlay = Image.new("RGBA", base_img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay, "RGBA")
    bounds = _layout_bounds()
    # Scale font to image size so labels don't dominate small renders.
    base_font_size = max(11, min(20, base_img.size[0] // 100))

    for zone in state.layout.zones:
        if not zone.shape_points:
            continue
        points = [_map_to_image(point, base_img.size, bounds) for point in zone.shape_points]
        color = _zone_color(zone)
        draw.polygon(points, fill=color, outline=(30, 30, 30, 180))

        if zone.zone_type == "tree":
            spread = float(zone.properties.get("mature_spread_ft", 18))
            radius_px = int((spread / max(1.0, bounds[2] - bounds[0])) * base_img.size[0] / 2.0)
            center_x = sum(point[0] for point in points) // len(points)
            center_y = sum(point[1] for point in points) // len(points)
            draw.ellipse(
                [
                    (center_x - radius_px, center_y - radius_px),
                    (center_x + radius_px, center_y + radius_px),
                ],
                outline=(20, 80, 40, 220),
                width=3,
            )

        label = zone.label or zone.zone_type.replace("_", " ").title()
        cx = sum(point[0] for point in points) // len(points)
        cy = sum(point[1] for point in points) // len(points)
        # Scale label font to approximate zone pixel area to prevent overlap.
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]
        zone_pixel_span = max(1, (max(xs) - min(xs)), (max(ys) - min(ys)))
        font_size = max(9, min(base_font_size, int(zone_pixel_span * 0.12)))
        font = _load_font(font_size)
        # Draw text with a subtle white outline for readability.
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            draw.text((cx + dx, cy + dy), label, fill=(255, 255, 255, 180), font=font, anchor="mm")
        draw.text((cx, cy), label, fill=(10, 10, 10, 240), font=font, anchor="mm")

    return Image.alpha_composite(base_img.convert("RGBA"), overlay)


def _generate_overlay_png(resolution: str) -> Path:
    state = get_state()
    if not state.site_photo:
        raise ValueError("No site photo loaded. Call upload_site_photo first.")

    width, height = _parse_resolution(resolution)
    photo = Image.open(state.site_photo).convert("RGB").resize((width, height))
    composite = _draw_zone_overlay(photo)
    output = state.output_dir / "overlay_render.png"
    composite.save(output, format="PNG")
    return output


def _generate_presentation_png(resolution: str) -> Path:
    state = get_state()
    width, height = _parse_resolution(resolution)
    plan_path = _generate_plan_png(resolution)
    overlay_path = _generate_overlay_png(resolution)

    plan = Image.open(plan_path).convert("RGB")
    overlay = Image.open(overlay_path).convert("RGB")
    panel_width = max(340, int(width * 0.25))
    canvas = Image.new("RGB", (plan.width + overlay.width + panel_width, max(height, plan.height)), "white")
    canvas.paste(plan, (0, 0))
    canvas.paste(overlay, (plan.width, 0))

    draw = ImageDraw.Draw(canvas)
    title_font = _load_font(26)
    body_font = _load_font(15)
    sidebar_x = plan.width + overlay.width + 20
    draw.text((sidebar_x, 30), "Materials Summary", fill="#1a1a1a", font=title_font)

    estimate = state.materials_estimate or estimate_tools.estimate_materials()
    y = 80
    for item in estimate.line_items[:18]:
        line = f"- {item.name}: {item.quantity:.0f} {item.unit}"
        draw.text((sidebar_x, y), line, fill="#333333", font=body_font)
        y += 24
        if y > canvas.height - 100:
            break

    draw.text(
        (sidebar_x, canvas.height - 70),
        f"Total: ${estimate.total_low:.0f}-${estimate.total_high:.0f}",
        fill="#1a1a1a",
        font=title_font,
    )

    output = state.output_dir / "presentation_render.png"
    canvas.save(output, format="PNG")
    return output


def generate_render(mode: str, resolution: str = "1920x1080") -> RenderResult:
    normalized_mode = mode.lower()
    if normalized_mode == "plan":
        path = _generate_plan_png(resolution)
    elif normalized_mode == "overlay":
        path = _generate_overlay_png(resolution)
    elif normalized_mode == "presentation":
        path = _generate_presentation_png(resolution)
    else:
        raise ValueError("mode must be one of: plan, overlay, presentation")
    return RenderResult(mode=normalized_mode, resolution=resolution, output_path=str(path))


def export_design(format: str = "pdf") -> ExportResult:
    state = get_state()
    normalized = format.lower()

    if normalized == "svg":
        output = state.output_dir / "design_export.svg"
        render_layout_svg(str(output))
        return ExportResult(format="svg", output_path=str(output))

    if normalized == "png":
        render = generate_render(mode="plan", resolution="1920x1080")
        return ExportResult(format="png", output_path=render.output_path)

    if normalized == "pdf":
        plan_path = Path(generate_render("plan", "1600x1000").output_path)
        overlay_path = Path(generate_render("overlay", "1600x1000").output_path)
        summary_img = _generate_summary_page()
        pdf_path = state.output_dir / "design_export.pdf"
        images = [
            Image.open(plan_path).convert("RGB"),
            Image.open(overlay_path).convert("RGB"),
            summary_img.convert("RGB"),
        ]
        images[0].save(pdf_path, save_all=True, append_images=images[1:])
        return ExportResult(format="pdf", output_path=str(pdf_path))

    raise ValueError("format must be one of: pdf, png, svg")


def _generate_summary_page() -> Image.Image:
    state = get_state()
    page = Image.new("RGB", (1654, 2339), "white")
    draw = ImageDraw.Draw(page)
    title_font = _load_font(36)
    sub_font = _load_font(22)
    body_font = _load_font(16)

    estimate = state.materials_estimate or estimate_tools.estimate_materials()

    draw.text((80, 80), "Landscape Design Summary", fill="#111111", font=title_font)
    draw.text((80, 150), "Plant List", fill="#222222", font=sub_font)
    y = 190

    plants = sorted({plant for zone in state.layout.zones for plant in zone.plant_list})
    if not plants:
        draw.text((100, y), "- No plants assigned yet", fill="#333333", font=body_font)
        y += 30
    else:
        for plant in plants[:60]:
            draw.text((100, y), f"- {plant}", fill="#333333", font=body_font)
            y += 28

    y += 30
    draw.text((80, y), "Materials", fill="#222222", font=sub_font)
    y += 40
    for item in estimate.line_items[:70]:
        text = (
            f"- {item.name}: {item.quantity:.2f} {item.unit} "
            f"(${item.low_cost:.0f}-${item.high_cost:.0f})"
        )
        draw.text((100, y), text, fill="#333333", font=body_font)
        y += 26
        if y > 2200:
            break

    draw.text(
        (80, 2260),
        f"Total Estimated Cost: ${estimate.total_low:.0f} - ${estimate.total_high:.0f}",
        fill="#111111",
        font=sub_font,
    )
    return page

