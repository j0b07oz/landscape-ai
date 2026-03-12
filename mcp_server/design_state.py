from __future__ import annotations

from pathlib import Path
from threading import Lock
from typing import Any

from mcp_server.models.schemas import LayoutModel, MaterialsEstimate


class DesignState:
    def __init__(self) -> None:
        self._lock = Lock()
        self.reset()

    def reset(self) -> None:
        with self._lock:
            self.site_photo: str | None = None
            self.site_analysis: dict[str, Any] = {}
            self.hardiness_zone: str | None = None
            self.zip_code: str | None = None
            self.soil_type: str | None = None
            self.sun_exposure: str | None = None
            self.orientation: str | None = None
            self.irrigation: str | None = None
            self.dimensions: dict[str, float] = {}
            self.layout: LayoutModel = LayoutModel()
            self.plant_selections: dict[str, list[str]] = {}
            self.materials_estimate: MaterialsEstimate | None = None
            self.output_dir: Path = Path(__file__).resolve().parents[1] / "outputs"
            self.output_dir.mkdir(parents=True, exist_ok=True)

    def snapshot(self) -> dict[str, Any]:
        with self._lock:
            return {
                "site_photo": self.site_photo,
                "site_analysis": self.site_analysis.copy(),
                "hardiness_zone": self.hardiness_zone,
                "zip_code": self.zip_code,
                "soil_type": self.soil_type,
                "sun_exposure": self.sun_exposure,
                "orientation": self.orientation,
                "irrigation": self.irrigation,
                "dimensions": self.dimensions.copy(),
                "layout": self.layout.model_dump(),
                "plant_selections": self.plant_selections.copy(),
                "materials_estimate": (
                    self.materials_estimate.model_dump()
                    if self.materials_estimate
                    else None
                ),
            }


STATE = DesignState()


def get_state() -> DesignState:
    return STATE

