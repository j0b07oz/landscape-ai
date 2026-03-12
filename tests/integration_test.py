from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from mcp_server.tools.estimate_tools import estimate_materials, generate_shopping_list
from mcp_server.tools.image_tools import export_design, generate_render, upload_site_photo
from mcp_server.tools.layout_tools import add_element, create_layout, modify_zone
from mcp_server.tools.plant_tools import recommend_plants
from mcp_server.tools.site_tools import analyze_photo, set_site_conditions


def _create_test_image(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (1600, 1000), (173, 201, 160))
    draw = ImageDraw.Draw(img)
    draw.rectangle((220, 560, 1380, 940), fill=(110, 163, 94))
    draw.rectangle((580, 120, 1040, 520), fill=(203, 192, 178))
    draw.rectangle((0, 900, 1600, 1000), fill=(136, 130, 120))
    draw.ellipse((180, 360, 360, 540), fill=(86, 130, 72))
    img.save(path, format="PNG")
    return path


def _assert_file(path: str | Path) -> None:
    target = Path(path)
    if not target.exists():
        raise AssertionError(f"Missing output file: {target}")
    if target.stat().st_size <= 0:
        raise AssertionError(f"Output file is empty: {target}")


def _start_server() -> subprocess.Popen[str]:
    proc = subprocess.Popen(
        [sys.executable, "-m", "mcp_server.server"],
        cwd=str(ROOT),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    time.sleep(1.5)
    if proc.poll() is not None:
        out, err = proc.communicate(timeout=3)
        raise RuntimeError(f"Server failed to start.\nSTDOUT:\n{out}\nSTDERR:\n{err}")
    return proc


def _stop_server(proc: subprocess.Popen[str]) -> None:
    proc.terminate()
    try:
        proc.wait(timeout=3)
    except subprocess.TimeoutExpired:
        proc.kill()


def main() -> None:
    server_proc = _start_server()
    try:
        photo_path = _create_test_image(ROOT / "outputs" / "integration_site.png")
        upload_result = upload_site_photo(str(photo_path.resolve()))
        if not upload_result.image_base64:
            raise AssertionError("Image payload was not generated")

        site_context = analyze_photo(
            {
                "lot_shape": "rectangular",
                "existing_structures": ["house", "garage", "driveway"],
                "trees_vegetation": ["one mature oak", "small shrub bed"],
                "hardscape": ["concrete driveway", "small stoop"],
                "fencing": "rear privacy fence",
                "sun_exposure": "part",
                "slope": "gentle toward rear left",
                "approx_dimensions": {"width_ft": 90, "depth_ft": 70},
                "orientation": "south",
                "constraints": ["keep driveway clear", "preserve existing oak"],
            }
        )
        if site_context.orientation != "south":
            raise AssertionError("Site analysis did not persist orientation")

        site_context = set_site_conditions(
            zip_code="39211",
            soil_type="loam",
            sun_exposure="part",
            orientation="south",
            irrigation="drip",
            dimensions={"width_ft": 90, "depth_ft": 70},
        )
        if site_context.hardiness_zone is None:
            raise AssertionError("Hardiness zone inference failed")

        layout = create_layout(style_preset="southern_traditional")
        if not layout.zones:
            raise AssertionError("Style preset did not generate starter zones")

        new_beds = []
        for idx, spec in enumerate(
            [
                {"x": 8, "y": 10, "w": 18, "l": 10, "label": "Entry Bed"},
                {"x": 60, "y": 12, "w": 20, "l": 10, "label": "Driveway Bed"},
                {"x": 14, "y": 48, "w": 30, "l": 14, "label": "Back Border"},
            ],
            start=1,
        ):
            zone = add_element(
                element_type="planting_bed",
                position={"x": spec["x"], "y": spec["y"]},
                size={"width_ft": spec["w"], "length_ft": spec["l"]},
                properties={"mulch_type": "pine_straw", "label": spec["label"]},
            )
            new_beds.append(zone)

        patio = add_element(
            element_type="hardscape_patio",
            position={"x": 52, "y": 44},
            size={"width_ft": 24, "length_ft": 16},
            properties={"material": "flagstone", "label": "Rear Patio"},
        )
        if patio.zone_type != "hardscape_patio":
            raise AssertionError("Patio was not created correctly")

        for zone in new_beds:
            rec = recommend_plants(
                zone_type=f"{zone.label or zone.id} planting bed",
                style="southern_traditional",
                conditions={"zone": site_context.hardiness_zone, "sun": "part", "water": "medium"},
                area_sqft=zone.dimensions.area_sqft or 120,
                max_species=4,
            )
            plant_names = [item.common_name for item in rec.palette[:3]]
            modify_zone(zone.id, "update_plants", {"plant_list": plant_names})

        estimate = estimate_materials()
        if not estimate.line_items:
            raise AssertionError("Materials estimate returned no line items")
        shopping_md = generate_shopping_list("markdown")
        if "Total Cost Range" not in shopping_md:
            raise AssertionError("Shopping list did not include total cost range")

        plan = generate_render("plan", "1600x900")
        overlay = generate_render("overlay", "1600x900")
        presentation = generate_render("presentation", "1800x900")
        export_pdf = export_design("pdf")
        export_svg = export_design("svg")
        export_png = export_design("png")

        for output in [
            plan.output_path,
            overlay.output_path,
            presentation.output_path,
            export_pdf.output_path,
            export_svg.output_path,
            export_png.output_path,
        ]:
            _assert_file(output)

        summary = {
            "hardiness_zone": site_context.hardiness_zone,
            "new_zone_ids": [zone.id for zone in new_beds],
            "patio_zone_id": patio.id,
            "outputs": {
                "plan": plan.output_path,
                "overlay": overlay.output_path,
                "presentation": presentation.output_path,
                "pdf": export_pdf.output_path,
                "svg": export_svg.output_path,
                "png": export_png.output_path,
            },
            "line_items": len(estimate.line_items),
        }
        print(json.dumps(summary, indent=2))
        print("Integration test completed successfully.")
    finally:
        _stop_server(server_proc)


if __name__ == "__main__":
    main()
