from __future__ import annotations

import os
from typing import Any

from mcp_server.design_state import get_state


def export_to_blender() -> dict[str, Any]:
    state = get_state()
    endpoint = os.getenv("BLENDER_MCP_ENDPOINT")
    if not endpoint:
        return {
            "available": False,
            "message": (
                "BlenderMCP endpoint not configured. Set BLENDER_MCP_ENDPOINT and rerun, "
                "or continue with 2D plan/overlay outputs."
            ),
            "commands": [],
        }

    commands: list[dict[str, str]] = [
        {
            "description": "Create a ground plane",
            "code": "import bpy\nbpy.ops.mesh.primitive_plane_add(size=100, location=(0,0,0))",
        }
    ]

    for zone in state.layout.zones:
        coords = [(point.x, point.y) for point in zone.shape_points]
        if zone.zone_type in {"hardscape_patio", "hardscape_path"}:
            commands.append(
                {
                    "description": f"Add hardscape mesh for {zone.id}",
                    "code": (
                        "import bpy\n"
                        f"# Zone {zone.id}\n"
                        f"coords = {coords}\n"
                        "mesh = bpy.data.meshes.new('hardscape_mesh')\n"
                        "obj = bpy.data.objects.new('hardscape_obj', mesh)\n"
                        "bpy.context.collection.objects.link(obj)\n"
                    ),
                }
            )
        elif zone.zone_type == "tree":
            center = zone.properties.get("position") or (
                sum(point.x for point in zone.shape_points) / max(1, len(zone.shape_points)),
                sum(point.y for point in zone.shape_points) / max(1, len(zone.shape_points)),
            )
            commands.append(
                {
                    "description": f"Add tree canopy placeholder for {zone.id}",
                    "code": (
                        "import bpy\n"
                        f"bpy.ops.mesh.primitive_uv_sphere_add(radius=2.5, location=({center[0]}, {center[1]}, 2.5))"
                    ),
                }
            )

    commands.append(
        {
            "description": "Add basic lighting",
            "code": (
                "import bpy\n"
                "bpy.ops.object.light_add(type='SUN', location=(10, -10, 20))\n"
                "bpy.context.object.data.energy = 3.0"
            ),
        }
    )

    return {
        "available": True,
        "message": "Generated BlenderMCP-compatible command sequence.",
        "endpoint": endpoint,
        "commands": commands,
    }

