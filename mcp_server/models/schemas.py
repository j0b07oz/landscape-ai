from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


class Point(BaseModel):
    x: float
    y: float


class ZoneDimensions(BaseModel):
    area_sqft: float | None = None
    width_ft: float | None = None
    length_ft: float | None = None


class Zone(BaseModel):
    id: str
    zone_type: Literal[
        "lawn",
        "planting_bed",
        "hardscape_patio",
        "hardscape_path",
        "water_feature",
        "structure",
        "tree",
        "accent",
        "retaining_wall",
        "fence",
        "lighting",
    ]
    shape_points: list[Point] = Field(default_factory=list)
    material: str | None = None
    plant_list: list[str] = Field(default_factory=list)
    label: str | None = None
    dimensions: ZoneDimensions = Field(default_factory=ZoneDimensions)
    properties: dict[str, Any] = Field(default_factory=dict)


class LayoutModel(BaseModel):
    lot_boundary: list[Point] = Field(default_factory=list)
    style_preset: str | None = None
    zones: list[Zone] = Field(default_factory=list)
    color_scheme: dict[str, str] = Field(default_factory=dict)


class SiteAnalysisPrompt(BaseModel):
    image_path: str
    image_base64: str
    image_width_px: int
    image_height_px: int
    suggested_prompt: str


class UploadSitePhotoInput(BaseModel):
    image_path: str


class SiteContext(BaseModel):
    zip_code: str | None = None
    hardiness_zone: str | None = None
    soil_type: str | None = None
    sun_exposure: str | None = None
    orientation: Literal["north", "south", "east", "west"] | None = None
    irrigation: str | None = None
    dimensions: dict[str, float] = Field(default_factory=dict)
    analysis: dict[str, Any] = Field(default_factory=dict)


class SunZone(BaseModel):
    zone_name: str
    sun_hours: float
    shade_level: Literal["full_sun", "part_sun", "part_shade", "shade"]
    polygon: list[Point] = Field(default_factory=list)


class SunMap(BaseModel):
    orientation: str | None = None
    zones: list[SunZone] = Field(default_factory=list)
    svg_path: str | None = None


class AnalyzePhotoInput(BaseModel):
    analysis_json: dict[str, Any]


class SetSiteConditionsInput(BaseModel):
    zip_code: str | None = None
    soil_type: str | None = None
    sun_exposure: str | None = None
    orientation: Literal["north", "south", "east", "west"] | None = None
    irrigation: str | None = None
    dimensions: dict[str, float] = Field(default_factory=dict)


class PlantRecord(BaseModel):
    id: str
    common_name: str
    scientific_name: str
    zones: list[str]
    sun: Literal["full", "part", "shade"]
    water: Literal["low", "medium", "high"]
    mature_height_ft: float
    mature_spread_ft: float
    growth_rate: Literal["slow", "moderate", "fast"]
    bloom_season: Literal["spring", "summer", "fall", "winter", "none"]
    bloom_color: str
    foliage_type: Literal["evergreen", "deciduous", "semi-evergreen"]
    deer_resistant: bool
    native_regions: list[str]
    spacing_inches: int
    landscape_use: list[str]
    maintenance: Literal["low", "medium", "high"]
    description: str


class PlantSearchResult(BaseModel):
    query: str | None = None
    total_matches: int
    results: list[PlantRecord] = Field(default_factory=list)


class SearchPlantsInput(BaseModel):
    query: str | None = None
    zone: str | None = None
    sun: str | None = None
    water: str | None = None
    height_range: list[float] | None = None
    bloom_season: str | None = None
    deer_resistant: bool | None = None
    maintenance: str | None = None
    landscape_use: str | None = None
    limit: int = 25


class PlantRecommendationItem(BaseModel):
    plant_id: str
    common_name: str
    scientific_name: str
    quantity: int
    spacing_inches: int
    rationale: str


class PlantRecommendation(BaseModel):
    zone_type: str
    style: str | None = None
    conditions: dict[str, Any] = Field(default_factory=dict)
    palette: list[PlantRecommendationItem] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)


class RecommendPlantsInput(BaseModel):
    zone_type: str
    style: str | None = None
    conditions: dict[str, Any] = Field(default_factory=dict)
    area_sqft: float = 120.0
    max_species: int = 5


class GetPlantInfoInput(BaseModel):
    plant_id_or_name: str


class MaterialLineItem(BaseModel):
    name: str
    category: Literal[
        "nursery",
        "landscape_supply",
        "hardware_store",
    ]
    unit: str
    quantity: float
    low_cost: float
    mid_cost: float
    high_cost: float
    notes: str | None = None


class MaterialsEstimate(BaseModel):
    line_items: list[MaterialLineItem] = Field(default_factory=list)
    total_low: float = 0
    total_mid: float = 0
    total_high: float = 0
    assumptions: list[str] = Field(default_factory=list)


class RenderResult(BaseModel):
    mode: Literal["plan", "overlay", "presentation"]
    resolution: str
    output_path: str


class GenerateRenderInput(BaseModel):
    mode: Literal["plan", "overlay", "presentation"]
    resolution: str = "1920x1080"


class ExportResult(BaseModel):
    format: Literal["pdf", "png", "svg"]
    output_path: str


class ExportDesignInput(BaseModel):
    format: Literal["pdf", "png", "svg"] = "pdf"


class CreateLayoutInput(BaseModel):
    lot_boundary: list[Point] = Field(default_factory=list)
    style_preset: str | None = None
    initial_zones: list[Zone] = Field(default_factory=list)


class ModifyZoneInput(BaseModel):
    zone_id: str
    action: Literal[
        "resize",
        "move",
        "reshape",
        "change_material",
        "update_plants",
        "set_label",
        "delete",
    ]
    params: dict[str, Any] = Field(default_factory=dict)


class AddElementInput(BaseModel):
    element_type: str
    position: Point
    size: dict[str, float] = Field(default_factory=dict)
    properties: dict[str, Any] = Field(default_factory=dict)
