from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


BASE_PLANTS = [
    # ── Shrubs ──────────────────────────────────────────────────────────────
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
    ("Oakleaf Hydrangea", "Hydrangea quercifolia", "shrub", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 7, 8, "deciduous", True, ["native", "specimen"]),
    ("Endless Summer Hydrangea", "Hydrangea macrophylla", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"], "part", "medium", 4, 4, "deciduous", False, ["foundation", "specimen"]),
    ("Japanese Holly", "Ilex crenata", "shrub", ["5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 4, 4, "evergreen", True, ["foundation", "hedge"]),
    ("Forsythia", "Forsythia x intermedia", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 8, 10, "deciduous", True, ["screen", "border"]),
    ("Butterfly Bush", "Buddleja davidii", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 8, 6, "deciduous", True, ["pollinator", "specimen"]),
    ("Spirea", "Spiraea japonica", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "medium", 4, 4, "deciduous", True, ["foundation", "border"]),
    ("Viburnum", "Viburnum dentatum", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"], "part", "medium", 8, 8, "deciduous", True, ["screen", "native"]),
    ("Winterberry Holly", "Ilex verticillata", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 8, 8, "deciduous", True, ["native", "wildlife"]),
    ("Weigela", "Weigela florida", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "medium", 6, 6, "deciduous", False, ["border", "pollinator"]),
    ("Pieris", "Pieris japonica", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 8, 6, "evergreen", True, ["foundation", "accent"]),
    ("Mountain Laurel", "Kalmia latifolia", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 8, 6, "evergreen", True, ["native", "specimen"]),
    ("Lilac", "Syringa vulgaris", "shrub", ["5a", "5b", "6a", "6b", "7a"], "full", "medium", 10, 8, "deciduous", True, ["fragrant", "screen"]),
    ("Rose of Sharon", "Hibiscus syriacus", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 10, 6, "deciduous", True, ["screen", "specimen"]),
    ("Privet", "Ligustrum japonicum", "shrub", ["7a", "7b", "8a", "8b", "9a"], "full", "low", 12, 8, "evergreen", True, ["hedge", "screen"]),
    ("Clethra", "Clethra alnifolia", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 6, 5, "deciduous", True, ["native", "fragrant"]),
    ("Itea", "Itea virginica", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 5, 5, "deciduous", True, ["native", "rain_garden"]),
    ("Ninebark", "Physocarpus opulifolius", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 8, 8, "deciduous", True, ["native", "screen"]),
    ("Sweetspire", "Itea virginica 'Henry Garnet'", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"], "part", "medium", 4, 5, "deciduous", True, ["native", "border"]),
    ("Witch Hazel", "Hamamelis virginiana", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 15, 12, "deciduous", True, ["native", "specimen"]),
    ("Smoke Bush", "Cotinus coggygria", "shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 12, 12, "deciduous", True, ["specimen", "accent"]),
    ("Glossy Abelia", "Abelia x grandiflora 'Kaleidoscope'", "shrub", ["6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 4, "semi-evergreen", True, ["foundation", "border"]),
    ("Tea Olive", "Osmanthus fragrans", "shrub", ["7b", "8a", "8b", "9a"], "part", "medium", 15, 8, "evergreen", True, ["fragrant", "screen"]),
    ("Fatsia", "Fatsia japonica", "shrub", ["7b", "8a", "8b", "9a"], "shade", "medium", 6, 6, "evergreen", True, ["shade_garden", "accent"]),
    ("Aucuba", "Aucuba japonica", "shrub", ["6b", "7a", "7b", "8a", "8b", "9a"], "shade", "medium", 6, 5, "evergreen", True, ["shade_garden", "foundation"]),
    # ── Perennials (shade) ──────────────────────────────────────────────────
    ("Hosta", "Hosta spp.", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "shade", "medium", 2, 3, "deciduous", False, ["shade_garden", "groundcover"]),
    ("Japanese Painted Fern", "Athyrium niponicum", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "shade", "medium", 2, 2, "deciduous", True, ["shade_garden", "groundcover"]),
    ("Astilbe", "Astilbe chinensis", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "high", 2.5, 2, "deciduous", True, ["shade_garden", "border"]),
    ("Caladium", "Caladium bicolor", "perennial_shade", ["8a", "8b", "9a", "9b"], "part", "medium", 1.5, 1.5, "deciduous", False, ["accent", "shade_garden"]),
    ("Heuchera", "Heuchera americana", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "low", 1.5, 1.5, "semi-evergreen", True, ["shade_garden", "border"]),
    ("Bleeding Heart", "Dicentra spectabilis", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "shade", "medium", 2.5, 2, "deciduous", True, ["shade_garden", "accent"]),
    ("Brunnera", "Brunnera macrophylla", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "shade", "low", 1.5, 2, "deciduous", True, ["shade_garden", "groundcover"]),
    ("Solomon's Seal", "Polygonatum multiflorum", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "shade", "low", 2, 1.5, "deciduous", True, ["shade_garden", "native"]),
    ("Toad Lily", "Tricyrtis hirta", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "shade", "medium", 2, 1.5, "deciduous", True, ["shade_garden", "accent"]),
    ("Ligularia", "Ligularia dentata", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "shade", "high", 3, 3, "deciduous", True, ["shade_garden", "rain_garden"]),
    ("Japanese Forest Grass", "Hakonechloa macra", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "shade", "medium", 1.5, 2, "deciduous", True, ["shade_garden", "accent"]),
    ("Hellebore", "Helleborus orientalis", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "shade", "low", 1.5, 1.5, "evergreen", True, ["shade_garden", "border"]),
    ("Columbine", "Aquilegia canadensis", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "low", 2, 1.5, "deciduous", True, ["native", "pollinator"]),
    ("Foxglove", "Digitalis purpurea", "perennial_shade", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 4, 2, "deciduous", True, ["shade_garden", "accent"]),
    # ── Perennials (sun) ────────────────────────────────────────────────────
    ("Lantana", "Lantana camara", "perennial_sun", ["7b", "8a", "8b", "9a", "9b"], "full", "low", 3, 4, "deciduous", True, ["pollinator", "border"]),
    ("Salvia", "Salvia greggii", "perennial_sun", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 3, "semi-evergreen", True, ["pollinator", "border"]),
    ("Coneflower", "Echinacea purpurea", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 2, "deciduous", True, ["native", "pollinator"]),
    ("Black-eyed Susan", "Rudbeckia fulgida", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 2.5, 2, "deciduous", True, ["native", "border"]),
    ("Daylily", "Hemerocallis spp.", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 2.5, 2, "deciduous", True, ["border", "mass"]),
    ("Muhly Grass", "Muhlenbergia capillaris", "perennial_sun", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 3, "deciduous", True, ["native", "accent"]),
    ("Lavender", "Lavandula angustifolia", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 2, 2, "evergreen", True, ["fragrant", "border"]),
    ("Russian Sage", "Perovskia atriplicifolia", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 4, 3, "deciduous", True, ["xeric", "border"]),
    ("Catmint", "Nepeta racemosa", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 1.5, 2, "deciduous", True, ["border", "pollinator"]),
    ("Blanket Flower", "Gaillardia pulchella", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 2, 2, "deciduous", True, ["native", "pollinator"]),
    ("Bee Balm", "Monarda didyma", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "medium", 3, 2, "deciduous", True, ["native", "pollinator"]),
    ("Shasta Daisy", "Leucanthemum x superbum", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"], "full", "medium", 2.5, 2, "deciduous", True, ["border", "mass"]),
    ("Coreopsis", "Coreopsis verticillata", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 2, 2, "deciduous", True, ["native", "border"]),
    ("Sedum", "Sedum spectabile", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 1.5, 2, "deciduous", True, ["xeric", "border"]),
    ("Penstemon", "Penstemon digitalis", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 3, 1.5, "deciduous", True, ["native", "pollinator"]),
    ("Liatris", "Liatris spicata", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 1.5, "deciduous", True, ["native", "pollinator"]),
    ("Yarrow", "Achillea millefolium", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"], "full", "low", 2, 2, "deciduous", True, ["native", "xeric"]),
    ("Butterfly Weed", "Asclepias tuberosa", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 2, 1.5, "deciduous", True, ["native", "pollinator"]),
    ("Joe Pye Weed", "Eutrochium purpureum", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "medium", 6, 3, "deciduous", True, ["native", "rain_garden"]),
    ("Goldenrod", "Solidago rugosa", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"], "full", "low", 3, 2, "deciduous", True, ["native", "pollinator"]),
    ("Aster", "Symphyotrichum novae-angliae", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 4, 3, "deciduous", True, ["native", "pollinator"]),
    ("Peony", "Paeonia lactiflora", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b"], "full", "medium", 3, 3, "deciduous", True, ["specimen", "fragrant"]),
    ("Garden Phlox", "Phlox paniculata", "perennial_sun", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "medium", 3.5, 2, "deciduous", False, ["border", "mass"]),
    ("Agapanthus", "Agapanthus africanus", "perennial_sun", ["7b", "8a", "8b", "9a", "9b"], "full", "medium", 2, 2, "evergreen", True, ["accent", "border"]),
    ("Mexican Feather Grass", "Nassella tenuissima", "perennial_sun", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 2, 2, "deciduous", True, ["accent", "xeric"]),
    # ── Ornamental grasses ──────────────────────────────────────────────────
    ("Fountain Grass", "Pennisetum alopecuroides", "grass", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 3, "deciduous", True, ["accent", "border"]),
    ("Switchgrass", "Panicum virgatum", "grass", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 5, 3, "deciduous", True, ["native", "screen"]),
    ("Little Bluestem", "Schizachyrium scoparium", "grass", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 2, "deciduous", True, ["native", "accent"]),
    ("Maiden Grass", "Miscanthus sinensis", "grass", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 6, 4, "deciduous", True, ["screen", "accent"]),
    ("Blue Fescue", "Festuca glauca", "grass", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 1, 1, "evergreen", True, ["border", "accent"]),
    ("Karl Foerster Grass", "Calamagrostis x acutiflora", "grass", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"], "full", "low", 5, 2, "deciduous", True, ["accent", "screen"]),
    ("Prairie Dropseed", "Sporobolus heterolepis", "grass", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 2, 2, "deciduous", True, ["native", "border"]),
    ("Big Bluestem", "Andropogon gerardii", "grass", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 6, 3, "deciduous", True, ["native", "screen"]),
    ("Sedge", "Carex pensylvanica", "grass", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "low", 1, 1.5, "semi-evergreen", True, ["native", "groundcover"]),
    ("Zebra Grass", "Miscanthus sinensis 'Zebrinus'", "grass", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 7, 5, "deciduous", True, ["specimen", "screen"]),
    # ── Trees ───────────────────────────────────────────────────────────────
    ("Crepe Myrtle", "Lagerstroemia indica", "tree", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 20, 15, "deciduous", True, ["tree", "specimen"]),
    ("Live Oak", "Quercus virginiana", "tree", ["7b", "8a", "8b", "9a"], "full", "medium", 60, 70, "evergreen", True, ["tree", "shade"]),
    ("Bald Cypress", "Taxodium distichum", "tree", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "high", 60, 30, "deciduous", True, ["tree", "native"]),
    ("Southern Magnolia", "Magnolia grandiflora", "tree", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 50, 30, "evergreen", True, ["tree", "specimen"]),
    ("Red Maple", "Acer rubrum", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 45, 35, "deciduous", False, ["tree", "shade"]),
    ("Flowering Dogwood", "Cornus florida", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 25, 25, "deciduous", True, ["tree", "understory"]),
    ("River Birch", "Betula nigra", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "high", 45, 35, "deciduous", True, ["tree", "native"]),
    ("Eastern Redbud", "Cercis canadensis", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 25, 25, "deciduous", True, ["tree", "native"]),
    ("Japanese Maple", "Acer palmatum", "tree", ["5b", "6a", "6b", "7a", "7b", "8a", "8b"], "part", "medium", 20, 20, "deciduous", True, ["specimen", "tree"]),
    ("Sweetgum", "Liquidambar styraciflua", "tree", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 60, 40, "deciduous", False, ["tree", "shade"]),
    ("Tulip Poplar", "Liriodendron tulipifera", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 70, 40, "deciduous", False, ["tree", "native"]),
    ("White Oak", "Quercus alba", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 60, 60, "deciduous", True, ["tree", "shade"]),
    ("Willow Oak", "Quercus phellos", "tree", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 50, 40, "deciduous", True, ["tree", "shade"]),
    ("Sycamore", "Platanus occidentalis", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 70, 50, "deciduous", True, ["tree", "shade"]),
    ("Sweetbay Magnolia", "Magnolia virginiana", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 30, 20, "semi-evergreen", True, ["tree", "native"]),
    ("American Holly", "Ilex opaca", "tree", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 30, 20, "evergreen", True, ["tree", "screen"]),
    ("Kousa Dogwood", "Cornus kousa", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 25, 25, "deciduous", True, ["tree", "specimen"]),
    ("Serviceberry", "Amelanchier canadensis", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"], "part", "medium", 20, 15, "deciduous", True, ["tree", "native"]),
    ("Fringe Tree", "Chionanthus virginicus", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 20, 20, "deciduous", True, ["tree", "native"]),
    ("Chinese Pistache", "Pistacia chinensis", "tree", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 35, 35, "deciduous", True, ["tree", "shade"]),
    ("Ginkgo", "Ginkgo biloba", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"], "full", "low", 50, 30, "deciduous", True, ["tree", "specimen"]),
    ("Dawn Redwood", "Metasequoia glyptostroboides", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "medium", 70, 25, "deciduous", True, ["tree", "specimen"]),
    ("Loblolly Pine", "Pinus taeda", "tree", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 60, 30, "evergreen", True, ["tree", "screen"]),
    ("Eastern Red Cedar", "Juniperus virginiana", "tree", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 40, 15, "evergreen", True, ["tree", "screen"]),
    ("Vitex", "Vitex agnus-castus", "tree", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 15, 15, "deciduous", True, ["tree", "pollinator"]),
    ("Desert Willow", "Chilopsis linearis", "tree", ["7a", "7b", "8a", "8b", "9a", "9b"], "full", "low", 25, 20, "deciduous", True, ["tree", "xeric"]),
    # ── Groundcovers ────────────────────────────────────────────────────────
    ("Asiatic Jasmine", "Trachelospermum asiaticum", "groundcover", ["7a", "7b", "8a", "8b", "9a"], "part", "medium", 1, 3, "evergreen", True, ["groundcover", "slope"]),
    ("Liriope", "Liriope muscari", "groundcover", ["6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 1.5, 1.5, "evergreen", True, ["groundcover", "edging"]),
    ("Mondo Grass", "Ophiopogon japonicus", "groundcover", ["6b", "7a", "7b", "8a", "8b", "9a"], "shade", "medium", 1, 1, "evergreen", True, ["groundcover", "edging"]),
    ("Creeping Phlox", "Phlox subulata", "groundcover", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 0.5, 2, "semi-evergreen", True, ["groundcover", "slope"]),
    ("Creeping Jenny", "Lysimachia nummularia", "groundcover", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 0.25, 3, "deciduous", True, ["groundcover", "rain_garden"]),
    ("Ajuga", "Ajuga reptans", "groundcover", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"], "part", "low", 0.5, 2, "semi-evergreen", True, ["groundcover", "shade_garden"]),
    ("Vinca", "Vinca minor", "groundcover", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "low", 0.5, 3, "evergreen", True, ["groundcover", "slope"]),
    ("Pachysandra", "Pachysandra terminalis", "groundcover", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "shade", "low", 0.75, 2, "evergreen", True, ["groundcover", "shade_garden"]),
    ("Sedum Ground Cover", "Sedum spurium", "groundcover", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 0.5, 2, "semi-evergreen", True, ["groundcover", "xeric"]),
    ("Sweet Woodruff", "Galium odoratum", "groundcover", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "shade", "medium", 0.75, 2, "deciduous", True, ["groundcover", "shade_garden"]),
    ("Thyme Ground Cover", "Thymus serpyllum", "groundcover", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 0.25, 1.5, "evergreen", True, ["groundcover", "edging"]),
    # ── Native shrubs ───────────────────────────────────────────────────────
    ("American Beautyberry", "Callicarpa americana", "native_shrub", ["6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 6, 6, "deciduous", True, ["native", "wildlife"]),
    ("Virginia Sweetspire", "Itea virginica", "native_shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 5, 5, "deciduous", True, ["native", "rain_garden"]),
    ("Spicebush", "Lindera benzoin", "native_shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 9, 8, "deciduous", True, ["native", "understory"]),
    ("Elderberry", "Sambucus canadensis", "native_shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 10, 8, "deciduous", True, ["native", "wildlife"]),
    ("Buttonbush", "Cephalanthus occidentalis", "native_shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "high", 8, 6, "deciduous", True, ["native", "rain_garden"]),
    ("Chokeberry", "Aronia melanocarpa", "native_shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "low", 5, 4, "deciduous", True, ["native", "wildlife"]),
    ("Bayberry", "Myrica pensylvanica", "native_shrub", ["5a", "5b", "6a", "6b", "7a", "7b"], "full", "low", 6, 6, "semi-evergreen", True, ["native", "screen"]),
    ("Inkberry Holly", "Ilex glabra", "native_shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 6, 6, "evergreen", True, ["native", "foundation"]),
    ("Summersweet", "Clethra alnifolia", "native_shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "part", "medium", 6, 5, "deciduous", True, ["native", "fragrant"]),
    ("Pawpaw", "Asimina triloba", "native_shrub", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b"], "part", "medium", 20, 15, "deciduous", True, ["native", "edible"]),
    # ── Vines ───────────────────────────────────────────────────────────────
    ("Crossvine", "Bignonia capreolata", "vine", ["6b", "7a", "7b", "8a", "8b", "9a"], "part", "medium", 20, 8, "semi-evergreen", True, ["native", "vine"]),
    ("Confederate Jasmine", "Trachelospermum jasminoides", "vine", ["7b", "8a", "8b", "9a"], "part", "medium", 15, 8, "evergreen", True, ["vine", "fragrant"]),
    ("Coral Honeysuckle", "Lonicera sempervirens", "vine", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 20, 8, "semi-evergreen", True, ["native", "vine"]),
    ("Clematis", "Clematis terniflora", "vine", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 15, 6, "deciduous", True, ["vine", "fragrant"]),
    ("Trumpet Vine", "Campsis radicans", "vine", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 30, 10, "deciduous", True, ["native", "vine"]),
    ("Carolina Jessamine", "Gelsemium sempervirens", "vine", ["7a", "7b", "8a", "8b", "9a"], "full", "low", 20, 6, "evergreen", True, ["native", "vine"]),
    ("Virginia Creeper", "Parthenocissus quinquefolia", "vine", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "part", "low", 30, 10, "deciduous", True, ["native", "vine"]),
    ("Wisteria", "Wisteria frutescens", "vine", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 25, 8, "deciduous", True, ["native", "vine"]),
    # ── Xeric / Drought-tolerant ────────────────────────────────────────────
    ("Agave", "Agave americana", "xeric", ["8a", "8b", "9a", "9b"], "full", "low", 5, 8, "evergreen", True, ["accent", "xeric"]),
    ("Yucca", "Yucca filamentosa", "xeric", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 4, "evergreen", True, ["xeric", "accent"]),
    ("Texas Sage", "Leucophyllum frutescens", "xeric", ["7b", "8a", "8b", "9a", "9b"], "full", "low", 6, 6, "evergreen", True, ["xeric", "screen"]),
    ("Red Yucca", "Hesperaloe parviflora", "xeric", ["6b", "7a", "7b", "8a", "8b", "9a", "9b"], "full", "low", 3, 3, "evergreen", True, ["xeric", "accent"]),
    ("Prickly Pear", "Opuntia humifusa", "xeric", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 2, 3, "evergreen", True, ["xeric", "native"]),
    ("Sotol", "Dasylirion wheeleri", "xeric", ["7b", "8a", "8b", "9a", "9b"], "full", "low", 4, 4, "evergreen", True, ["xeric", "accent"]),
    ("Desert Marigold", "Baileya multiradiata", "xeric", ["7b", "8a", "8b", "9a", "9b"], "full", "low", 1.5, 1.5, "deciduous", True, ["xeric", "border"]),
    ("Autumn Sage", "Salvia greggii", "xeric", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 3, 3, "semi-evergreen", True, ["xeric", "pollinator"]),
    ("Rosemary", "Salvia rosmarinus", "xeric", ["7a", "7b", "8a", "8b", "9a"], "full", "low", 4, 4, "evergreen", True, ["xeric", "edible"]),
    ("Ice Plant", "Delosperma cooperi", "xeric", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "low", 0.5, 2, "evergreen", True, ["xeric", "groundcover"]),
    # ── Edible ──────────────────────────────────────────────────────────────
    ("Blueberry", "Vaccinium corymbosum", "edible", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "medium", 6, 5, "deciduous", True, ["edible", "native"]),
    ("Fig", "Ficus carica", "edible", ["7a", "7b", "8a", "8b", "9a"], "full", "medium", 15, 15, "deciduous", True, ["edible", "tree"]),
    ("Pomegranate", "Punica granatum", "edible", ["7a", "7b", "8a", "8b", "9a"], "full", "low", 12, 10, "deciduous", True, ["edible", "xeric"]),
    ("Meyer Lemon", "Citrus x meyeri", "edible", ["8b", "9a", "9b"], "full", "medium", 10, 8, "evergreen", True, ["edible", "container"]),
    ("Satsuma Mandarin", "Citrus unshiu", "edible", ["8a", "8b", "9a", "9b"], "full", "medium", 12, 10, "evergreen", True, ["edible", "tree"]),
    ("Muscadine Grape", "Vitis rotundifolia", "edible", ["6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 15, 10, "deciduous", True, ["edible", "vine"]),
    ("Blackberry", "Rubus fruticosus", "edible", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 5, 4, "deciduous", True, ["edible", "border"]),
    ("Raspberry", "Rubus idaeus", "edible", ["5a", "5b", "6a", "6b", "7a", "7b", "8a"], "full", "medium", 5, 3, "deciduous", True, ["edible", "border"]),
    ("Peach", "Prunus persica", "edible", ["5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 15, 15, "deciduous", True, ["edible", "tree"]),
    ("Olive", "Olea europaea", "edible", ["8a", "8b", "9a", "9b"], "full", "low", 25, 20, "evergreen", True, ["edible", "xeric"]),
    ("Persimmon", "Diospyros virginiana", "edible", ["5a", "5b", "6a", "6b", "7a", "7b", "8a", "8b", "9a"], "full", "medium", 35, 25, "deciduous", True, ["edible", "native"]),
    ("Kumquat", "Citrus japonica", "edible", ["8b", "9a", "9b"], "full", "medium", 8, 6, "evergreen", True, ["edible", "container"]),
]


BLOOM = {
    "shrub": ("spring", "white", 36, "medium"),
    "perennial_shade": ("summer", "lavender", 18, "low"),
    "perennial_sun": ("summer", "mixed", 18, "low"),
    "grass": ("fall", "tan", 24, "low"),
    "tree": ("spring", "white", 240, "low"),
    "groundcover": ("spring", "mixed", 12, "low"),
    "native_shrub": ("spring", "white", 60, "low"),
    "vine": ("spring", "mixed", 96, "medium"),
    "xeric": ("summer", "mixed", 30, "low"),
    "edible": ("spring", "white", 72, "medium"),
}


REGIONS = {
    "5": ["Northeast", "Midwest", "Pacific Northwest"],
    "6": ["Northeast", "Midwest", "Southeast", "Pacific Northwest"],
    "7": ["Southeast", "South", "Midwest", "Mid-Atlantic"],
    "8": ["Southeast", "South", "Southwest", "Pacific Northwest"],
    "9": ["South", "Southwest", "California", "Gulf Coast"],
}


def variant_names(common: str, category: str) -> list[tuple[str, str]]:
    if category == "tree":
        return [
            (common, "Species"),
            (f"{common} 'Heritage'", "Heritage"),
            (f"{common} 'Columnar'", "Columnar"),
        ]
    if category == "grass":
        return [
            (common, "Species"),
            (f"{common} Compact", "Compact"),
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

