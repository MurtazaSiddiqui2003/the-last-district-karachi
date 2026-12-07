# Karachi Hydrography, Coastline & Drainage — Source Assessment v0.1

**Project:** The Last District: Karachi  
**Review date:** 2026-12-07  
**Status:** Named feature inventory established; canonical geometry and reuse rights not yet approved.

## Executive finding

Karachi's physical geography cannot be represented as a simple southern coastline plus two rivers. Official and technical planning sources identify a connected system of seasonal rivers, storm-water nullahs, tributary drains, coastal creeks, mangrove areas, wetlands and harbour/coastal features.

Three useful reference sources have been identified:

1. **Karachi Climate Action Plan (K-CAP), 2025 annexures** — includes a map titled “Open Water Bodies and Drainage Channels, Karachi” and labels several rivers/nullahs.
2. **Sindh Coastal Development Authority (SCDA) GIS page** — describes a GIS lab, a completed base-map effort, physical features, mangrove mapping, road-network mapping and creek maps. The page is currently returning scheduled maintenance when opened, so the underlying datasets and access terms remain unverified.
3. **PDMA Sindh Provincial Monsoon Contingency Plan 2022 and K-IV Augmentation ESIA 2024** — document Karachi's seasonal rivers and drainage network, including a reported 58 storm-water drains and more than 600 smaller drains feeding the nullahs.

These sources establish a robust feature inventory and help prevent omissions. They are not substitutes for current, licensed GIS line/polygon datasets.

## Feature inventory for the Karachi base map

### Major seasonal rivers

- **Malir River** — eastern Karachi, flowing generally southward toward the coast.
- **Lyari River** — western/central urban catchment, flowing generally southwest toward the sea.

PDMA's 2022 plan describes both as seasonal rivers and identifies the Malir, Wateen Wari and Lyari systems as major flood/drainage corridors in its planning context.

Source: https://pdma.gos.pk/Documents/Contingency_Plans/Contingency%20Plan%202022.pdf

### Named nullahs / drainage corridors

The K-CAP annexure map labels:
- Orangi Nullah
- Gujjar Nullah
- Chakhoor Nullah
- Lyari River
- Malir River
- Karachi Zoo Nullah
- City Railway Station Nullah
- Soldier Bazar Nullah
- Nehra-e-Khayyam
- Korangi Nullah 1
- Korangi Nullah 2

Source: https://urbanunit.gov.pk/Download/publications/Files/24/2025/Annexures_KCAP_LAUNCH.pdf

The K-IV Augmentation ESIA states that natural storm-water drains connect to the Lyari and Malir seasonal rivers, reporting 58 storm-water drains and over 600 smaller drains. This is a project-document estimate, not a verified GIS feature count or a complete inventory.

Source: https://kwssip.pk/wp-content/uploads/2024/07/ESIA-K-IV-Augmentation-April24.pdf

### Coastal / estuarine features

The coastal layer should distinguish:
- Open Arabian Sea coastline
- Karachi Harbour / port waterfront
- Manora and harbour islands
- Sandspit / Hawkes Bay coastal edge
- Korangi Creek and connected tidal channels
- Indus Delta / Port Qasim creek and mangrove environments
- Wetlands, mudflats and mangrove polygons where mapped

The World Bank project document's Karachi geographical overview describes the city's southern coastline, beaches, China Creek, Korangi Creek, islands including Manora and nearby islands, and mangrove creeks toward the southeast. This is contextual geography, not a current shoreline dataset.

Source: https://documents1.worldbank.org/curated/en/376071484725445516/pdf/SFG2871-REVISED-EA-P161624-PUBLIC-Disclosed-2-8-2018.pdf

The Sindh Forest Department describes mangroves in the Indus Delta and notes the ecological and coastal-protection role of the ecosystem. Its public page is useful for context and agency identification, but it does not provide a verified Karachi mangrove polygon package with reuse terms in this review.

Source: https://sindhforests.gov.pk/page-mangroves

## Potential primary GIS authority: SCDA

The Sindh Coastal Development Authority's GIS page describes:
- A dedicated GIS lab and web-based geodatabase
- Acquisition and processing of physical-feature and mangrove data
- Development of a base map
- A detailed road-network map
- A geographical representation of creeks along the Sindh coast

Source: https://scda.sindh.gov.pk/gis

The live page currently resolves to a Government of Sindh scheduled-maintenance screen. Its indexed content remains a useful lead, but no downloadable file, service endpoint, metadata or license was verified.

**Next enquiry candidate:** Ask SCDA whether it can provide generalized coastline, creek, mangrove and physical-feature layers covering Karachi, along with CRS, vintage, accuracy and explicit commercial-game adaptation/redistribution terms. Do not request sensitive or restricted infrastructure details.

## Candidate open-data route: OpenStreetMap

Geofabrik provides a frequently updated Pakistan extract in PBF, Shapefile and GeoPackage formats. OSM may contain coastline, waterways, river/stream lines, water polygons, drains and other mapped features, but completeness and tagging vary.

Extract: https://download.geofabrik.de/asia/pakistan/  
OSM copyright and license: https://www.openstreetmap.org/copyright

**Validation requirement:** Do not assume all nullahs, culverts, seasonal channels or tidal creeks are mapped. Compare candidate OSM features with the official/planning reference inventory above and record missing, uncertain or conflicting features. ODbL obligations must be handled before distributing OSM-derived databases or game content.

## Geometry model for the GIS workspace

Keep hydrography in separate feature classes rather than a single undifferentiated “water” layer:

| Proposed layer | Geometry | Examples / purpose |
|---|---|---|
| hydro_rivers | Line + optional polygon | Malir River, Lyari River; retain centerline and channel extent separately |
| hydro_nullahs | Line | Named storm-water nullahs and tributary drains |
| hydro_minor_drains | Line | Smaller mapped drains; lower confidence until verified |
| hydro_coastline | Line | Generalized shoreline, with source date and tide/shoreline caveat |
| hydro_tidal_channels | Line / polygon | Korangi Creek and other tidal channels |
| hydro_waterbodies | Polygon | Lakes, ponds, reservoirs, open water |
| coastal_wetlands | Polygon | Wetlands and mudflats |
| coastal_mangroves | Polygon | Mangrove cover, with imagery date and classification provenance |
| hydro_crossings | Point | Bridges, culverts and channel crossings, where verified |
| hydro_uncertainty | Line / polygon | Conflicting, incomplete or unverified geometry |

## Data quality and realism rules

- A nullah may be dry, polluted, culverted, channelized or obstructed; a line on the map does not imply an open, flowing river.
- Seasonal water presence must not be inferred from a permanent water polygon.
- Coastline geometry is time- and tide-dependent; record source date, scale and shoreline definition.
- Mangrove extent must carry observation year and method. Do not portray historical coverage as current.
- Drainage routes, flood corridors and watercourses are not interchangeable with sewer networks.
- Do not derive precise flood depth or flood simulation from a planning map or a 30 m DEM.
- Do not invent missing channels by hand and label them as surveyed geography. Use a clearly marked inferred/fictional gameplay layer if a design decision requires it.

## Current decision

- Use the K-CAP map and PDMA/K-IV reports as named-feature and network-structure references.
- Contact SCDA as a potential government source for coastal GIS, creeks, mangroves and base-map material.
- Use OSM as a candidate geometry source only after a coverage check and ODbL compliance design.
- Keep all planning maps as reference material unless their map/data reuse terms are explicitly established.
- No hydrography or coastline geometry has yet been downloaded, traced, processed or approved for the production GIS.

## Open tasks

- [ ] Obtain SCDA GIS data catalogue, service endpoint or formal response
- [ ] Confirm reuse rights for K-CAP map/data and any underlying GIS
- [ ] Acquire a dated OSM extract after study boundary is approved
- [ ] Run Karachi-specific OSM feature coverage checks
- [ ] Identify a legally reusable coastline / tidal shoreline source
- [ ] Identify dated mangrove / wetland vector or raster sources
- [ ] Validate named rivers/nullahs against multiple independent sources
- [ ] Populate per-dataset manifest and checksums


## Additional coastal dataset discovery — 2026-12-08

### GeoDROP: Karachi shoreline change 1972–2020

The GeoDROP Pakistan geospatial catalogue lists a Karachi-specific vector dataset titled **Karachi Shoreline Change 1972–2020**, attributed to Ahsanullah, Khan S.H., Ahmed R. and Luqman M. The catalogue describes it as a 50-year shoreline-change study using multi-temporal satellite remote sensing and GIS, documenting erosion and accretion along Karachi's coast.

- Catalogue: https://geoscapeanalyticslab.github.io/GeoDROP/
- Dataset DOI / Figshare landing URL: https://doi.org/10.6084/m9.figshare.17151238
- Paper: https://doi.org/10.1080/19475705.2021.2009044
- Catalogue identifies coverage as Karachi and temporal span as 1972–2020.

**Use case:** a historical comparison layer to understand where the shoreline has shifted, not a current coastline to copy into the game. It can help identify places where a single coastline snapshot is misleading and where modern shoreline validation is especially important.

**Unresolved:** the Figshare landing page could not be opened in the current research environment. File formats, geometry, coordinate reference system, exact observation dates, positional accuracy, and data license are not verified. Do not download, transform, reproduce or incorporate the data until the repository record and license are inspected.

### Karachi Harbour bathymetry / topography lead

GeoDROP also lists **Makran 1945 Tsunami — Bathymetric/Topographic DEM of Karachi Harbour**, described as a harbour bathymetry/topography dataset produced for tsunami research, with the catalogue identifying 2018 data.

- Catalogue: https://geoscapeanalyticslab.github.io/GeoDROP/
- USGS ScienceBase / DOI landing URL: https://doi.org/10.5066/P9NHQW8M

This may be relevant to harbour/coastal terrain context, but it is not a general city DEM and must not be treated as a current land-surface model. Dataset files, spatial coverage, vertical datum, resolution, license, and restrictions remain unverified. In addition, retain the project's existing Pakistan remote-sensing regulatory hold until the applicable authority clarifies use of remote-sensing-derived data for a commercial game.

### SCDA base-map vintage clarification

SCDA's official GIS page states that its GIS section completed development of a base map in May 2011 and describes acquisition/processing of physical features and mangrove data, development of land-use/land-cover maps, a detailed road-network map and a creek map.

Source: https://scda.sindh.gov.pk/gis

This makes SCDA a particularly relevant potential custodian for coastal and physical-feature layers, but also means we must explicitly ask which layers have been updated since 2011. The email already sent to SCDA requests generalized coastal GIS data and commercial reuse terms. If SCDA replies, ask for per-layer vintage, source imagery date, CRS, scale/accuracy and whether any base-map component is still based on 2011 mapping.
