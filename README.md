# LandscapeAI

LandscapeAI is a Claude-compatible landscaping design stack with:
- A Claude `SKILL.md` for domain workflow and guardrails.
- A Python FastMCP server exposing tools for site analysis, plant lookup, layout generation, rendering, and estimation.
- Local JSON seed databases for plants, hardiness zones, styles, and materials.

## Project Structure

```text
landscape-ai/
├── SKILL.md
├── README.md
├── pyproject.toml
├── scripts/
│   ├── analyze_site.py
│   ├── plant_lookup.py
│   ├── layout_engine.py
│   ├── render_output.py
│   ├── estimate_materials.py
│   └── generate_seed_data.py
├── data/
│   ├── usda_plants.json
│   ├── hardiness_zones.json
│   ├── materials_catalog.json
│   └── style_templates.json
├── mcp_server/
│   ├── server.py
│   ├── design_state.py
│   ├── models/
│   │   └── schemas.py
│   ├── tools/
│   │   ├── image_tools.py
│   │   ├── plant_tools.py
│   │   ├── layout_tools.py
│   │   ├── site_tools.py
│   │   ├── estimate_tools.py
│   │   └── blender_bridge.py
│   └── resources/
│       ├── design_state.py
│       └── templates.py
└── tests/
    └── integration_test.py
```

## Prerequisites

- Python 3.11+
- `pip` or any PEP 517-compatible installer

## Install

```bash
python -m pip install -e .
```

If needed, regenerate seed data:

```bash
python scripts/generate_seed_data.py
```

## Run MCP Server

```bash
python -m mcp_server.server
```

Or use installed script:

```bash
landscape-ai-server
```

## Tool Groups

- `site_tools`: `analyze_photo`, `set_site_conditions`, `get_sun_map`
- `image_tools`: `upload_site_photo`, `generate_render`, `export_design`
- `plant_tools`: `search_plants`, `recommend_plants`, `get_plant_info`
- `layout_tools`: `create_layout`, `modify_zone`, `add_element`, `get_layout_svg`, `apply_style`
- `estimate_tools`: `estimate_materials`, `generate_shopping_list`
- Optional bridge: `export_to_blender`

## Claude Desktop Setup

Add an MCP entry pointing to this server in your Claude Desktop MCP config. Example command:

```json
{
  "mcpServers": {
    "landscape-ai": {
      "command": "python",
      "args": ["-m", "mcp_server.server"],
      "cwd": "C:/Users/jnthn/OneDrive/Documents/New project/landscape-ai"
    }
  }
}
```

Restart Claude Desktop and verify the `landscape-ai` tools appear.

## Claude Code Setup

From this directory, start Claude Code and register/use the local MCP server with:

```bash
python -m mcp_server.server
```

Then use `SKILL.md` in the project root as the guidance layer for tool orchestration.

## Run Integration Test

```bash
python tests/integration_test.py
```

The test will:
1. Start the MCP server process.
2. Upload a generated test image.
3. Create a `southern_traditional` layout.
4. Add 3 planting zones and a patio.
5. Run plant recommendations per zone.
6. Generate materials estimate and shopping list.
7. Generate plan, overlay, presentation, and PDF/SVG/PNG exports.
8. Validate outputs exist and are non-empty.

## Notes

- Render outputs are stored under `outputs/`.
- Blender bridge is optional and requires a separate BlenderMCP endpoint.
- Plant and zone datasets are local JSON for deterministic offline operation.

