# Karachi Roads, Transport Network & Urban Mobility — Source Assessment v0.1

**Project:** The Last District: Karachi  
**Review date:** 2026-12-07  
**Status:** Multiple strong reference datasets identified; one World Bank transport dataset has an explicit commercial-compatible license. No data has yet been downloaded or imported.

## Executive finding

This review identified a significant improvement over relying on OSM alone:

**World Bank / ESA EO4SD-Urban Karachi Transport Network (2017)** is a city-scale transport network dataset with a published **Creative Commons Attribution 4.0 (CC BY 4.0)** license. Its metadata says the network was identified from OpenStreetMap and updated by interpretation of very-high-resolution satellite imagery. The World Bank catalog exposes both a Feature Service and downloadable ZIP products.

This is our strongest currently identified transport-network candidate for an independently classified historical baseline. It is not current enough to serve as the only road source in 2026, and its detailed schema, positional accuracy, completeness and service accessibility still need inspection.

A second promising source is **Koh-e-Atlas Karachi**, an open research atlas with more than 55 GIS shapefiles, including primary/secondary roads, pedestrian bridges, waterways and surveyed bus routes. However, its stated license is **CC BY-NC 4.0**, which does not permit commercial use under that license. It is useful for research/discovery and identifying feature classes, but not approved for integration into a commercial game unless the rights holder grants separate written permission.

Historical Karachi Master Plan maps provide road hierarchy and railway context but are restricted to research/study use absent prior permission. They are not approved for commercial game use.

## Candidate A — World Bank / ESA EO4SD-Urban Karachi Transport Network

**Catalog:** https://datacatalog.worldbank.org/search/dataset/0040792/karachi-pakistan-transport-network-esa-eo4sd-urban  
**Feature Service:** https://geowb.worldbank.org/hosting/rest/services/Hosted/updated_584141/FeatureServer  
**Metadata last updated:** 2023-01-19  
**Transport network vintage:** 2017  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)  
**Contact:** data@worldbank.org

### What the catalog confirms

- City/metropolitan coverage for Karachi, Pakistan.
- Network and node information with typology.
- The transport network was identified from OpenStreetMap and updated by interpretation of very-high-resolution satellite imagery.
- The classification detail depends mainly on the input data sources.
- A vector Feature Service is listed.
- Downloadable ZIP products are listed for the 2017 transport network and transport nodes.
- Catalog access classification is Public.
- License is explicitly CC BY 4.0.

### Suitability

Potentially useful for:
- Historical road hierarchy and network geometry baseline
- Transport nodes and junction classification
- Comparing OSM-only road geometry with satellite-interpreted network features
- Finding gaps or differences in the 2017 road representation

### Limitations and checks

- 2017 vintage; not a current 2026 road inventory.
- The catalog says the level of detail depends on input sources.
- Feature Service could not be opened by the current web inspection client. This is a tooling/access limitation, not evidence that the service is offline.
- Downloadable archives and their metadata have not yet been inspected.
- Need to confirm the spatial reference, field definitions, geometry validity, coverage boundary, positional accuracy, and any third-party attribution requirements embedded in the source metadata.
- Because the dataset uses OSM as an input, inspect its documentation for any additional upstream attribution or data-source notices even though the World Bank catalog lists CC BY 4.0 for this published dataset.

**Provisional decision:** Approved for further inspection as a commercial-use candidate under CC BY 4.0, subject to confirming dataset-specific notices and retaining attribution. Do not treat it as current or authoritative road truth.

Suggested attribution to verify against package metadata:
“Karachi Transport Network (2017), ESA EO4SD-Urban / World Bank Data Catalog, CC BY 4.0.”
Do not finalize credits until the actual archive metadata is checked.

## Candidate B — Koh-e-Atlas Karachi (DAR Lab)

**Project page:** https://darlab-pakistan.github.io/koh-e-atlas/  
**Dataset DOI:** https://doi.org/10.5281/zenodo.13910955  
**Publisher:** Zenodo  
**Cited dataset author:** Zaineb Makati  
**Dataset year:** 2024  
**License:** Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)

### What it contains

The project describes more than 55 shapefiles, including:
- Primary and secondary road data
- Pedestrian bridge locations
- Karachi waterways and mapped nullahs
- Bus route lines collected through field research and bus-stop surveys
- Town/cantonment boundaries
- Mangrove-loss mapping for Machar Colony
- Urban built-up change examples for selected neighbourhoods

The project page documents the methodology and identifies the source of each thematic map. For example, its pedestrian-bridge map uses research by journalist Sajjad Mehdi and merges primary/secondary road data from OSM. Bus routes were tracked during field research and stops were recorded using Kobo Toolbox.

### Critical commercial-use restriction

The project page states CC BY-NC 4.0. The official Creative Commons legal code defines NonCommercial as use not primarily intended for or directed toward commercial advantage or monetary compensation.

A commercial PC game is not covered by the NonCommercial permission. Do not copy, adapt, digitize from, or bundle these shapefiles in the commercial game under the stated license.

Possible safe uses:
- Read the methodology and feature inventory for research.
- Use the page to identify missing map themes and possible independent sources.
- Contact the author/rightsholder to request a separate commercial license or written permission for specific layers.
- Keep any downloaded NC-only data out of the production GIS and shipped build unless separate permission is granted.

**Decision:** Research reference only; not approved for commercial integration under current license.

## Candidate C — Karachi Master Plan 2020 road hierarchy map

**Report:** https://urckarachi.org/wp-content/uploads/2020/07/KMP-2020-Draft-Final-Report.pdf  
**Transport sector report:** https://urckarachi.org/transport-sector-report-master-plan-2020/

The report includes a functional classification of roads map with categories such as:
- Expressway
- Principal arterial
- Minor arterial
- Collector
- Railway
- Other road

It can help us understand the planning vocabulary and broad hierarchy used in the city. However, the report is a historical planning document and its map is not a current vector road network.

The current Sindh Master Plan Authority website explicitly states that its master-plan and land-use plan maps are the department's property and may be used only for research and study, with further printing, publishing, distribution or other use requiring prior permission.

SMPA: https://smpa.gos.pk/

**Decision:** Use the publicly accessible report as a research reference only; do not trace or reproduce restricted map content for commercial production without permission. Check the specific rights of the URC-hosted report and original map before reuse.

## Candidate D — Greater Karachi Regional Plan 2047

The February 2025 inception-report search result lists data requests for:
- Roads hierarchy map
- Roads jurisdiction map
- Road network map
- Critical/problematic traffic areas and junctions
- Pedestrian bridges and underpass locations
- Public transport modes, demands and capacity
- Freight volumes and routes
- Traffic accident data

This is valuable because it confirms that these are distinct planning layers, and that road jurisdiction and hierarchy matter as much as centerlines.

The report is currently located through a third-party Scribd listing in this review, so its full provenance and authoritative release location need confirmation. No GIS data download or license was verified.

**Decision:** Planning data lead only. Seek the official inception/final report and ask the Greater Karachi Regional Plan 2047 project office whether any non-sensitive GIS layers can be shared with explicit commercial reuse terms.

## Candidate E — Government Yellow Line BRT project

Official project website: https://kmp.gos.pk/

The site describes a 21 km corridor from Dawood Chowrangi to Numaish and identifies the main route segments:
- Korangi Industrial Road (8000 Road), Dawood Chowrangi to Jam Sadiq Bridge
- Korangi Road, KPT Interchange to FTC Interchange
- Shahrah-e-Faisal, FTC Interchange to Shahrah-e-Quaideen
- Shahrah-e-Quaideen to the Kashmir Road integration point

This is useful for understanding a named transport corridor and its connectivity. It is not a complete road dataset, and the website's route description is not itself a grant to copy engineering drawings or proprietary GIS.

**Decision:** Official contextual reference only; use published route facts to validate transport-network context, not as source geometry.

## Recommended road-network layer model

Keep separate layers for:

| Proposed layer | Geometry | Purpose |
|---|---|---|
| roads_expressways | Line | Expressways and controlled-access highways |
| roads_arterials | Line | Principal and minor arterial roads |
| roads_collectors | Line | Collector roads |
| roads_local | Line | Local streets and neighbourhood access |
| roads_service | Line | Service roads and frontage roads |
| roads_tracks | Line | Unpaved tracks and paths, only where verified |
| road_junctions | Point | Major interchanges, intersections and roundabouts |
| road_bridges | Line / point | Road bridges and crossings |
| road_underpasses | Line / point | Underpasses and grade-separated links |
| rail_lines | Line | Main railway and urban rail alignments |
| rail_stations | Point | Passenger/freight stations, with current/historical status |
| transit_routes | Line | Bus/BRT routes, with source date and operational status |
| transit_stops | Point | Stops/stations, with verification date |
| road_uncertainty | Line / point | Conflicting, incomplete or unverified features |

## Validation and gameplay rules

- A road's map classification does not determine its current lane count, surface condition, directionality or speed limit.
- Do not infer a bridge, underpass or flyover from a crossing alone.
- Preserve source vintage and operational status for transit routes; proposed, under-construction and operational corridors must remain distinct.
- Avoid assuming a 2017 road network is complete in 2026.
- Local street coverage can vary widely; compare independent sources and inspect representative neighbourhoods.
- Keep traffic simulation attributes (lane count, turn restrictions, speed, signals, parking, access) in a gameplay network derived from validated source geometry, not silently mixed into the source layer.
- Do not import pedestrian bridge or bus-route shapefiles from CC BY-NC data into the commercial game without separate permission.

## Next steps

1. Inspect the World Bank transport-network ZIP and nodes ZIP metadata, including source notice and schema.
2. Test the World Bank Feature Service metadata and a small sample without bulk harvesting.
3. Compare World Bank 2017 network against a dated OSM extract once the study extent and ODbL compliance plan are approved.
4. Ask the Greater Karachi Regional Plan 2047 project office about shareable road hierarchy, jurisdiction, road network and bridge layers.
5. Seek separate written commercial permission from the Koh-e-Atlas rights holder only if those particular research layers would materially improve the project.
6. Record all source files and derived datasets in the GIS data manifest.
7. Select a pilot area only after the road network has been checked against local references and the approved administrative/study extent.

## Sources

- World Bank Karachi Transport Network catalog: https://datacatalog.worldbank.org/search/dataset/0040792/karachi-pakistan-transport-network-esa-eo4sd-urban
- World Bank Feature Service: https://geowb.worldbank.org/hosting/rest/services/Hosted/updated_584141/FeatureServer
- Koh-e-Atlas Karachi / DAR Lab: https://darlab-pakistan.github.io/koh-e-atlas/
- CC BY-NC 4.0 legal code: https://creativecommons.org/licenses/by-nc/4.0/legalcode
- Karachi Master Plan 2020 report: https://urckarachi.org/wp-content/uploads/2020/07/KMP-2020-Draft-Final-Report.pdf
- Sindh Master Plan Authority: https://smpa.gos.pk/
- Greater Karachi Regional Plan 2047 inception-report listing: https://www.scribd.com/document/896413471/Inception-Report-Greater-Karachi-Regional-Plan-2047
- Karachi Mobility Project / Yellow Line: https://kmp.gos.pk/


## Additional candidate: World Bank Pakistan Road Improvement Dataset (2000–2020)

Catalog: https://datacatalog.worldbank.org/search/dataset/0067214/pakistan-road-improvement-dataset-2000-2020

The World Bank catalog (metadata updated 2026-11-09) describes approximately 20,900 km of major roads, including motorways, OSM trunk roads, and additional National Highway Authority roads. It is distributed as GeoJSON line files in WGS84 for annual and grouped time periods; catalog classification is Public and license is CC BY 4.0. The dataset records historical road existence and condition/improvement through 2020, not current 2026 conditions.

Important limitations: observations were manually coded from historical high-resolution imagery at points approximately 5 km apart, with nearest-point assignment and interpolation for missing observations. It is not a comprehensive city-street network and cannot substitute for detailed Karachi street geometry. Potential role: broad historical validation of major roads after downloading and inspecting the GeoJSON schema and Karachi intersection/coverage. No file has been downloaded or imported.

Microsoft building footprints remain a separate candidate only. Official README confirms EPSG:4326, CDLA Permissive 2.0, country-level Pakistan contributions, and limitations in dense urban areas; Karachi/Orangi tile coverage is not yet verified because the published index could not be retrieved in this environment.


## 2026-12-08 source and acquisition follow-up

### Geofabrik / OpenStreetMap Pakistan extract

Official extract page: https://download.geofabrik.de/asia/pakistan/

At inspection, Geofabrik offered a current Pakistan PBF (~151 MB), Shapefile ZIP (~358 MB) and GeoPackage ZIP (~361 MB), with daily-updated extract timestamps. The page explicitly attributes the data to OpenStreetMap contributors and links ODbL 1.0. The PBF is the preferred raw archival candidate because it retains richer OSM tagging; filtered derivatives should be generated separately for roads, buildings, waterways, land use, amenities and transport nodes.

A city-sized or corridor-sized custom extract via HOT Export Tool (https://export.hotosm.org/) may reduce transfer and processing costs. HOT supports Shapefile, KML, SQLite and MBTiles exports from OSM. Either route inherits OSM's ODbL obligations. Keep the OSM-derived source database and derivatives clearly segregated; do not assume that a commercial game asset automatically avoids share-alike obligations. Obtain legal review of the proposed transformation/distribution model before production integration.

### Pakistan Road Improvement Dataset

The official World Bank page now exposes resource links and confirms the five-year panel is 26.2 MB, 10-year panel 13.1 MB, 2-year panel 65.6 MB, annual panel 137.7 MB, and four-year panel 32.8 MB. The dataset is public CC BY 4.0, WGS84 GeoJSON, temporal coverage 2000–2020. Its methodology samples conditions at points approximately 5 km apart and interpolates; it is for major-road investment research, not street geometry. It may be useful for historic major-road existence/condition cross-checks only. The blob host download was not accessible through the browser tool, so no file bytes/schema were inspected.

### Administrative boundaries

The Commissioner Office Karachi page confirms the seven-district, 31-subdivision administrative inventory but publishes no vector download. The P&D GIS page says its boundary layer comes from OCHA and Keamari is split from OSM, and warns the map is incomplete. A third-party ArcGIS district polygon layer exists (EPSG:3857; DISTRICT and PROVINCE attributes; data edit date 2024-09-09), but has unclear provenance and license. Treat it only as a comparison candidate. No boundary geometry has been downloaded or selected as canonical.

**Current acquisition status:** no road, boundary, or building geometry has been imported. Next practical route is to retrieve a Karachi-only OSM extract through HOT Export or a trusted OSM extract service, inspect metadata and feature coverage, and keep it as a quarantined candidate pending ODbL/legal review. Official district polygon acquisition remains an outstanding request.


## 2026-12-08 — Karachi-area OSM extraction route and completeness warning

### City-scale extraction services
- HOT Export Tool: https://export.hotosm.org/v3/ — user-defined area, selectable OSM features, GeoPackage, Shapefile, GeoJSON, KML, FlatGeobuf and other formats. Current workflow requires an OpenStreetMap account to create an export. ODbL 1.0.
- BBBike Extract: https://extract.bbbike.org/?lang=en — custom polygon/bounding-box extracts, PBF, GeoJSON, GeoPackage, Shapefile and other formats. Service documentation says it sends a download link by email; a custom extract is not an immediately available static file. ODbL 1.0.
- BBBike city extracts: https://data.bbbike.org/osm/ — pre-generated city/region extracts, but Karachi was not verified as a ready-made city entry in this inspection.

**Acquisition status:** no Karachi road extract has been downloaded. The HOT export workflow requires account sign-in; BBBike custom extraction requires submitting an area and email and then retrieving its generated export. Do not invent or submit an email address. A future user-authorized export can use a custom polygon or a carefully bounded Karachi-wide rectangle; use GeoPackage or PBF to preserve OSM tags and avoid Shapefile field-name limitations.

### Coverage quality warning
The OSM Pakistan community's own WikiProject page explicitly reports that many roads are missing on Karachi's outskirts and that many roads are missing in Karachi generally. Therefore OSM is a useful current baseline and gap-finding layer, not a complete street inventory. QA must be district- and neighborhood-specific, with special attention to peripheral settlements, service lanes, alleys, footpaths, bridges, underpasses and nullah crossings.

Sources:
- HOT Export Tool: https://www.hotosm.org/en/tools-resources/tech-product-suite/hot-export-tool/
- BBBike extraction help: https://extract.bbbike.org/extract.html
- OSM Pakistan mapping status: https://wiki.openstreetmap.org/wiki/WikiProject_Pakistan
- Geofabrik Pakistan extract: https://download.geofabrik.de/asia/pakistan/
