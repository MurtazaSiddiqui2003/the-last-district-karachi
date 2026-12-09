# Karachi Physical Geography & Terrain Framework — v0.1

**Project:** The Last District: Karachi  
**Review date:** 2026-12-09  
**Status:** Research framework established; no terrain, coastline or hydrography geometry approved for production.

## Executive finding

Karachi's world terrain should not be modelled as one flat coastal plain. The available geomorphology literature describes a compound landscape shaped by folded sedimentary bedrock, differential erosion, alluvial valleys, aeolian cover, former fluvial terraces, seasonal streams and a mixed coastline of beaches, cliffs and depositional/erosional sections.

The 2012 University of Karachi-authored geomorphology paper is particularly useful for broad landform interpretation. NASA's 2010 Earth Observatory image and the Karachi Climate Action Plan (K-CAP) annexures provide complementary visual and named-feature references for the river mouths, harbour, mangroves and drainage corridors. These sources establish a terrain vocabulary and broad relationships; they do not provide current, production-ready elevation or vector datasets.

## 1. Regional landform structure

The 2012 paper, *Geomorphology of Karachi with a Brief Note on Its Vegetation*, describes:
- NE–SW-trending plunging folds across the Karachi region.
- Four named anticline structures: Cape Monze, Pir Mangho, Drigh Road and Landhi–Korangi.
- Three intervening synclinal troughs: Laljee, Lyari and Malir.
- Alluvial-filled basins associated with three ephemeral stream systems.
- Aeolian sandy/silty cover and gravelly mounds interpreted as remnants of former fluvial terraces.
- Ridge-and-valley topography, with faulting locally offsetting or truncating ridges.
- A mixed coastline, including cliffed sections and areas showing regression, degradation or progradation.

The paper's study area is the Karachi embayment / southwestern part of the region. It is a 2012 regional geomorphology study and its outcrop map is modified after a 1960 source. Use it for landform concepts and broad geological context, not as a current, precise citywide geology or elevation layer.

Source: Hamid et al. (2012), International Journal of Biology and Biotechnology 9(1–2), pp. 123–137:
https://ijbbku.com/assets/custom/journals/2012/1-2/GEOMORPHOLOGY%20OF%20KARACHI%20WITH%20A%20BRIEF%20NOTE%20ON%20ITS%20VEGETATION.pdf

## 2. Terrain zones for world-building research

These are **research/design zones**, not official administrative boundaries or surveyed terrain polygons.

| Proposed terrain zone | Broad character to investigate | Game-world implications |
|---|---|---|
| Western rocky coast and uplands | Cape Monze / Hub-side rocky headlands, ridges, valleys and cliffed coast | Stronger relief, exposed rock, winding roads, viewpoints, sparse scrub |
| Northern and northwestern ridge/valley belt | Fold-controlled ridges, intervening valleys and seasonal drainage | Road corridors follow gaps and valley floors; settlements vary with slope and access |
| Central urban basins and river corridors | Alluvial lowlands, urban drainage channels and the Lyari corridor | Dense urban fabric interrupted by broad transport/drainage corridors and bridges |
| Eastern and southeastern river plains | Malir alluvial corridor, broad lowlands and peri-urban transitions | River crossings, agricultural/peri-urban edges, industrial/logistics routes |
| Southern harbour and barrier-coast system | Harbour water, Manora/Sandspit barrier features, beaches, channels and islands | Port infrastructure, ferry/boat routes, beach edges, tidal water and mangrove pockets |
| Southeastern creek and deltaic margin | Korangi Creek, Port Qasim approaches, tidal channels, mudflats and mangroves | Tidal flats, industrial waterfronts, creeks, wetlands and changing shoreline |

Do not use these proposed zones as a replacement for the seven-district administrative layer. They describe physical geography and landscape character, which cross administrative boundaries.

## 3. River, delta and coastal relationships

NASA's Earth Observatory description of an EO-1 ALI image acquired 8 January 2010 records the broad spatial relationship of the two principal rivers:
- Lyari River passes north of Karachi Port and its delta drains toward the sea through the Baba Channel.
- Malir River flows southward east of the port and has a broad vegetated corridor visible in the satellite image.
- Chinna Creek lies immediately east of Karachi Port.
- Mangroves, river deltas, port infrastructure and urban development meet along the southwestern coastal edge.

This is a dated 2010 image and description. It is valuable for understanding the spatial arrangement, not for current shoreline or vegetation extent.

Source: NASA Earth Observatory, “Karachi, Pakistan”:
https://science.nasa.gov/earth/earth-observatory/karachi-pakistan-42538/

The K-CAP 2025 annexure includes a map titled “Open Water Bodies and Drainage Channels, Karachi”. It labels Orangi Nullah, Gujjar Nullah, Chakhoor Nullah, Lyari River, Malir River, Karachi Zoo Nullah, City Railway Station Nullah, Soldier Bazar Nullah, Nehra-e-Khayyam and Korangi Nullah 1 & 2. The map's own caption credits a 2019 study by Naz, Arif, Faisal, Amanat and Tariq. Treat it as a named-feature and planning-reference map, not as a current surveyed drainage dataset.

Source: Karachi Climate Action Plan annexures, pp. 22–23:
https://urbanunit.gov.pk/Download/publications/Files/24/2025/Annexures_KCAP_LAUNCH.pdf

## 4. Coastal morphology and shoreline change

A 2021 shoreline-change study examines Karachi's coast from 1972 to 2020 and reports substantial local change around Karachi Port, Clifton Beach, Bundal Island and Port Qasim. It describes the Karachi coastal study area from the Hab River near Cape Monze in the west to Gharo Creek in the east, with different coastal forms including sandy beaches and rocky cliff sections.

The study reports both erosion and accretion. It must not be reduced to a single citywide erosion rate or treated as a current shoreline trace. Its historical shoreline series is a reason to preserve observation dates and shoreline definitions in the GIS.

Paper:
https://doi.org/10.1080/19475705.2021.2009044

Potential historical vector dataset listed by GeoDROP:
https://doi.org/10.6084/m9.figshare.17151238

**Hold:** the vector package's file schema, CRS, positional accuracy and license remain unverified. Do not incorporate it into production until those are checked.

## 5. Mangroves and coastal wetlands

The K-CAP annexures include a mangrove change-detection figure covering 2010–2023 and attribute it to Landsat 5, 7 and 8 imagery at 30 m resolution. The annexure's prose and its figure/table do not agree on the 2010 area: prose reports 12.1 km², while the figure table reports 12.51 km². Preserve this discrepancy rather than selecting one figure without checking the underlying study.

The figure reports:
- 2013: 12.65 km²
- 2015: 13.27 km²
- 2020: 13.16 km²
- 2023: 11.74 km²

These are reported study results, not a verified current mangrove polygon layer. The 30 m imagery resolution is also not suitable for precise individual-tree placement.

K-CAP main report identifies coastal risk and a 2030 target to increase mangrove cover within the Karachi municipal area by at least 500 hectares. This is a planning target, not proof that the target has been achieved.

Sources:
- K-CAP annexures: https://urbanunit.gov.pk/Download/publications/Files/24/2025/Annexures_KCAP_LAUNCH.pdf
- K-CAP main report: https://www.undp.org/sites/g/files/zskgke326/files/2025-07/karachi_climate_action_plan_kcap_02072025.pdf

## 6. Terrain and hydrography layers required

Keep the following datasets separate in the GIS workspace:

| Layer ID | Geometry | Required attributes |
|---|---|---|
| terrain_dem | Raster | source, acquisition/epoch, resolution, vertical datum, license |
| terrain_slope | Raster | derived-from DEM ID, method, units |
| terrain_ridges | Line / polygon | source, confidence, landform class |
| terrain_valleys | Line / polygon | source, confidence, landform class |
| geology_units | Polygon | source map date, unit name, scale, confidence |
| hydro_rivers | Line / polygon | name, seasonal/perennial status, source date |
| hydro_nullahs | Line | name, open/culverted/unknown status, confidence |
| hydro_coastline | Line | observation date, tide/shoreline definition, source |
| coastal_creeks | Line / polygon | tidal status, source date, confidence |
| coastal_mangroves | Polygon | observation year, imagery resolution, classification method |
| coastal_mudflats_wetlands | Polygon | observation date, class definition, confidence |
| terrain_uncertainty | Raster / polygon | reason, source conflict, confidence |

Do not use one DEM as if it were a building-level surface model. Do not infer flood depths from regional elevation alone. Keep bathymetry, land elevation, river channel depth and tidal water level distinct.

## 7. Game-world authenticity rules

1. Terrain should shape road alignments. Do not lay every major road on a flat grid.
2. Keep river corridors, nullahs, tidal creeks and sewer networks as different systems.
3. A seasonal stream may be dry outside the monsoon; a drainage corridor may be channelized, obstructed or culverted.
4. Coastal appearance varies: sandy beach, rocky headland, cliff, harbour edge, tidal creek, mudflat and mangrove are not interchangeable.
5. Mangrove cover must be tied to a dated source; do not paint a continuous green belt along the entire coast.
6. The harbour and port are not simply open beach frontages; barrier islands, channels, port basins and mangrove pockets shape the water geometry.
7. Preserve uncertainty where a map is old, generalized, schematic or derived from coarse imagery.
8. The research map may show full regional geography even where the playable world will later be simplified or fictionalized.

## 8. Current data acquisition and licensing status

No new DEM, geology, shoreline or mangrove geometry has been downloaded or approved by this assessment.

Existing project holds remain:
- Copernicus DEM GLO-30: broad terrain candidate only; retain the project's existing Pakistan remote-sensing regulatory clarification hold before acquisition/use.
- SCDA GIS: promising government custodian for physical features, creeks and mangrove layers; base-map work is described as completed in May 2011, so request per-layer update dates.
- OSM: candidate supplementary geometry; local completeness and ODbL obligations must be addressed.
- Karachi shoreline-change vector: metadata and license not yet verified.
- K-CAP map figures: planning/reference use only unless underlying data reuse rights are established.

## 9. Next research actions

1. Obtain written SCDA response identifying available coastline, creek, mangrove and physical-feature datasets, with per-layer vintage, CRS, scale/accuracy and commercial adaptation rights.
2. Identify a legally reusable regional elevation source and obtain the required Pakistan regulatory clarification before using remote-sensing-derived data.
3. Inspect the shoreline-change Figshare record for actual files, CRS, accuracy and license.
4. Find a current, dated mangrove/wetland source with a clear license and classification method.
5. Establish a terrain-zone interpretation layer with confidence labels before generating any world terrain.
6. Keep a separate game-design terrain layer for any deliberate simplification, while retaining the evidence-based research layer.

**Decision:** adopt the six terrain zones above as a working research framework only. No boundary, elevation, geology, coastline or mangrove geometry is approved as canonical production data.
