from __future__ import annotations

from typing import Any

from fastmcp import FastMCP

from mcp_server.design_state import get_state
from mcp_server.tools import estimate_tools, image_tools, layout_tools, plant_tools, site_tools
from mcp_server.tools.blender_bridge import export_to_blender as blender_export_to_blender


def build_server() -> FastMCP:
    mcp = FastMCP("landscape-ai")

    @mcp.tool(name="upload_site_photo")
    def upload_site_photo(image_path: str) -> dict[str, Any]:
        """Load a site photo and return image payload + suggested vision analysis prompt."""
        return image_tools.upload_site_photo(image_path).model_dump()

    @mcp.tool(name="generate_render")
    def generate_render(mode: str, resolution: str = "1920x1080") -> dict[str, Any]:
        """Generate plan, overlay, or presentation render from current design state."""
        return image_tools.generate_render(mode, resolution).model_dump()

    @mcp.tool(name="export_design")
    def export_design(format: str = "pdf") -> dict[str, Any]:
        """Export the design package as PDF, PNG, or SVG."""
        return image_tools.export_design(format).model_dump()

    @mcp.tool(name="search_plants")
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
    ) -> dict[str, Any]:
        """Search the local plant database with fuzzy name matching and filter criteria."""
        return plant_tools.search_plants(
            query=query,
            zone=zone,
            sun=sun,
            water=water,
            height_range=height_range,
            bloom_season=bloom_season,
            deer_resistant=deer_resistant,
            maintenance=maintenance,
            landscape_use=landscape_use,
            limit=limit,
        ).model_dump()

    @mcp.tool(name="recommend_plants")
    def recommend_plants(
        zone_type: str,
        style: str | None = None,
        conditions: dict[str, Any] | None = None,
        area_sqft: float = 120.0,
        max_species: int = 5,
    ) -> dict[str, Any]:
        """Recommend a zone-specific plant palette with spacing and quantities."""
        return plant_tools.recommend_plants(
            zone_type=zone_type,
            style=style,
            conditions=conditions,
            area_sqft=area_sqft,
            max_species=max_species,
        ).model_dump()

    @mcp.tool(name="get_plant_info")
    def get_plant_info(plant_id_or_name: str) -> dict[str, Any]:
        """Return a full plant profile by ID or plant name."""
        return plant_tools.get_plant_info(plant_id_or_name).model_dump()

    @mcp.tool(name="create_layout")
    def create_layout(
        lot_boundary: list[dict[str, float]] | None = None,
        style_preset: str | None = None,
        initial_zones: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        """Initialize a layout from a lot boundary, style preset, and optional starter zones.

        Ask the user for their preferred style (modern_minimalist,
        southern_traditional, woodland_naturalistic, etc.) and pass it as
        style_preset.  If lot dimensions were set via set_site_conditions the
        lot_boundary can be omitted and will default to a rectangle matching
        those dimensions.
        """
        return layout_tools.create_layout(
            lot_boundary=lot_boundary,
            style_preset=style_preset,
            initial_zones=initial_zones,
        ).model_dump()

    @mcp.tool(name="modify_zone")
    def modify_zone(zone_id: str, action: str, params: dict[str, Any]) -> dict[str, Any]:
        """Modify an existing zone (resize, move, reshape, change_material, update_plants, set_label, delete)."""
        result = layout_tools.modify_zone(zone_id=zone_id, action=action, params=params)
        if isinstance(result, dict):
            return result
        return result.model_dump()

    @mcp.tool(name="add_element")
    def add_element(
        element_type: str,
        position: dict[str, float],
        size: dict[str, float] | None = None,
        properties: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Add a new design element (path, patio, tree, lighting, etc.)."""
        return layout_tools.add_element(
            element_type=element_type,
            position=position,
            size=size,
            properties=properties,
        ).model_dump()

    @mcp.tool(name="get_layout_svg")
    def get_layout_svg() -> str:
        """Render and return the current layout as inline SVG."""
        return layout_tools.get_layout_svg()

    @mcp.tool(name="apply_style")
    def apply_style(style_name: str) -> dict[str, Any]:
        """Apply a saved style preset to the current design."""
        return layout_tools.apply_style(style_name).model_dump()

    @mcp.tool(name="analyze_photo")
    def analyze_photo(analysis_json: dict[str, Any]) -> dict[str, Any]:
        """Store structured site analysis extracted from a user photo."""
        return site_tools.analyze_photo(analysis_json).model_dump()

    @mcp.tool(name="set_site_conditions")
    def set_site_conditions(
        zip_code: str | None = None,
        soil_type: str | None = None,
        sun_exposure: str | None = None,
        orientation: str | None = None,
        irrigation: str | None = None,
        dimensions: dict[str, float] | None = None,
    ) -> dict[str, Any]:
        """Set manual site conditions and infer hardiness zone from zip code.

        IMPORTANT: Always ask the user for approximate lot dimensions
        (width_ft × depth_ft) so that layouts and plant quantities are
        correctly scaled.  Pass them as dimensions={"width_ft": ..., "depth_ft": ...}.
        Also ask for style preference and orientation (which direction the
        front of the house faces: north, south, east, or west).
        """
        return site_tools.set_site_conditions(
            zip_code=zip_code,
            soil_type=soil_type,
            sun_exposure=sun_exposure,
            orientation=orientation,
            irrigation=irrigation,
            dimensions=dimensions,
        ).model_dump()

    @mcp.tool(name="get_sun_map")
    def get_sun_map() -> dict[str, Any]:
        """Generate a sun/shade map based on orientation and lot dimensions."""
        return site_tools.get_sun_map().model_dump()

    @mcp.tool(name="estimate_materials")
    def estimate_materials() -> dict[str, Any]:
        """Estimate quantities and cost ranges for plantings, mulch, hardscape, and accessories."""
        return estimate_tools.estimate_materials().model_dump()

    @mcp.tool(name="generate_shopping_list")
    def generate_shopping_list(format: str = "markdown") -> str:
        """Generate grouped shopping list by supplier category as markdown or JSON."""
        return estimate_tools.generate_shopping_list(format)

    @mcp.tool(name="export_to_blender")
    def export_to_blender() -> dict[str, Any]:
        """Optional bridge: emit BlenderMCP-compatible command sequence from current layout."""
        return blender_export_to_blender()

    @mcp.tool(name="reset_design_state")
    def reset_design_state() -> dict[str, str]:
        """Reset session design state."""
        get_state().reset()
        return {"status": "ok", "message": "Design state reset."}

    return mcp


def main() -> None:
    server = build_server()
    server.run()


if __name__ == "__main__":
    main()

