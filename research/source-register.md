# Geospatial Source Register

This register records candidate sources for Master Geographic Map v0.1. A listed source is not automatically approved for final production use; verify the dataset's date, license, coverage and geometry before importing it.

| Theme | Candidate source | Initial use | Limitations / checks |
|---|---|---|---|
| Karachi administrative structure | Commissioner Office Karachi — Area & Maps | District/subdivision inventory and published area context | Confirm page's data date and obtain actual boundary files separately |
| Sindh district boundaries | Sindh Planning & Development Board GIS Map | Cross-check district map and identify boundary provenance | Page states data is incomplete; Keamari uses OSM-derived split |
| Census/admin units | Pakistan Bureau of Statistics GIS | 2023 administrative units and census geography cross-check | Confirm downloadable layer metadata and licensing |
| Roads / POIs | OpenStreetMap | Initial routable street network and tagged places | ODbL; attribution and share-alike obligations may apply; validate completeness |
| Elevation | Copernicus DEM GLO-30 | Broad terrain and elevation context | DSM at 30 m; not street/building-grade terrain; preserve required attribution |
| Sindh district polygons | ArcGIS FeatureServer candidate | Inspect district-level polygon schema and attributes | Publisher/provenance and license need confirmation before production use |

## Candidate source links

- Commissioner Karachi Area & Maps: https://commissionerkarachi.gos.pk/area-maps
- Sindh Planning & Development Board GIS Map: https://pnd.gos.pk/gis-map
- Pakistan Bureau of Statistics GIS: https://www.pbs.gov.pk/gis/
- OpenStreetMap Export / licensing: https://www.openstreetmap.org/export
- Copernicus DEM collection: https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
- Sindh district boundary FeatureServer: https://services5.arcgis.com/sjP4Ugu5s0dZWLjd/ArcGIS/rest/services/Pakistan_Administrative_district_boundary_Sindh/FeatureServer

## Initial observations

- Commissioner Karachi's page describes Karachi Division as seven districts and 31 subdivisions, and publishes a division area figure of 3,527 km². Treat these as a dated published reference, not a substitute for polygon calculations.
- The Sindh P&D GIS page explicitly says its map is under development and incomplete. It identifies OCHA as a boundary source and notes Keamari is split from OpenStreetMap.
- PBS provides a GIS portal listing 2023 administrative units and census-related geography.
- OpenStreetMap data is licensed under ODbL. Record the exact extract date and attribution whenever an extract is used.
- Copernicus GLO-30 is available to the general public under its stated license. Include the required Copernicus source notice in distributed products if derived from it.

## Import log

No external geospatial datasets have been downloaded or committed yet.


## Verified source review — 2026-12-07

### Commissioner Office Karachi

The official Commissioner Office Karachi Area & Maps page currently describes Karachi Division as **3,527 km², seven districts, and 31 subdivisions**. It lists the district/subdivision inventory and gives the geographic context as a southern coastal plain with rocky outcrops, hills, and coastal marshlands.

Source: https://commissionerkarachi.gos.pk/area-maps

This is the strongest official administrative overview identified so far. The published area figure is not a substitute for calculating area from validated boundary geometry. The page's map image and any downloadable geometry still need separate assessment.

### Pakistan Bureau of Statistics — GIS

PBS explains that administrative boundaries can change between censuses, and that its 2023 census mapping used digitized rural/urban block boundaries. Its GIS section lists administrative-unit and census-area resources, including 2023 administrative units and district lists.

Source: https://www.pbs.gov.pk/gis/

This is valuable for census geography and historical boundary cross-checking. Census boundaries must not automatically be treated as current municipal or game-world boundaries.

### OpenStreetMap / Geofabrik

Geofabrik provides a frequently updated Pakistan OSM extract in PBF and GIS-friendly formats. At review time, the Pakistan extract page advertised a current `pakistan-latest.osm.pbf` of approximately 151 MB. The extract is country-wide, so we should clip it to the approved Karachi study extent before detailed processing.

Source: https://download.geofabrik.de/asia/pakistan/

OpenStreetMap data is licensed under ODbL. Attribution is required; distribution of a derivative database may trigger share-alike obligations. Review the OSM Foundation guidance before distributing derived datasets or a game build containing database-derived content: https://www.openstreetmap.org/copyright

### Sindh Planning & Development Board GIS

The Sindh P&D GIS page explicitly warns that the map is under development and contains incomplete data. It says its boundary layer uses OCHA and that Keamari is split from OpenStreetMap.

Source: https://pnd.gos.pk/gis-map

Use this as a comparison and provenance lead only, not as the sole authoritative district-boundary source.

### Sindh district boundary ArcGIS service

A district polygon FeatureServer is discoverable and exposes a polygon layer with `DISTRICT` and `PROVINCE` attributes. Its metadata shows a last data edit of 2024-09-09, but the service page does not establish a sufficiently clear authoritative publisher/license for production use.

Source: https://services5.arcgis.com/sjP4Ugu5s0dZWLjd/ArcGIS/rest/services/Pakistan_Administrative_district_boundary_Sindh/FeatureServer

Status: comparison candidate only; provenance, license, geometry date, and alignment with current notifications remain unverified.

### Copernicus DEM

Copernicus DEM GLO-30 is a global digital surface model at approximately 30 m resolution. It can support broad terrain context but cannot resolve street-level or building-level elevation. Copernicus provides a required source notice for public communication/distribution of the data and derivatives; preserve the exact notice in project credits if the dataset is adopted.

Source: https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM

## Current research decision

1. Use Commissioner Office Karachi for the initial seven-district / 31-subdivision administrative index.
2. Use PBS 2023 resources as a census-geography cross-check, not as an automatic current-boundary authority.
3. Evaluate OSM via Geofabrik for roads and tagged places after the study extent is agreed and ODbL implications are documented.
4. Keep the Sindh P&D map and third-party ArcGIS district polygons as comparison layers only until their geometry provenance and licensing are resolved.
5. Use Copernicus GLO-30 only for regional terrain context.

## Data acquisition status

No raw GIS datasets have been downloaded, transformed, or committed in this review. This entry records source discovery and evaluation only.


### Karachi district-boundary assessment — 2026-12-07

A focused review of district-boundary acquisition has been recorded in [Karachi District Boundary Assessment — v0.1](../research/district-boundary-assessment.md).

New findings:
- The Commissioner Office Area & Maps page confirms the published seven-district / 31-subdivision inventory and provides district/subdivision reference figures. It does not, in the reviewed page, provide an identified downloadable vector boundary file.
- PBS's GIS documentation explicitly says administrative boundaries can change between censuses and that census boundaries are frozen for census operations. This confirms why census geography must be treated as a dated statistical reference, not automatically as the current legal boundary.
- The PBS 2017 Sindh census report includes a Karachi Division map showing district boundaries, highways, railways, main roads, rivers/creeks/drains, water bodies and localities. Its source credit names Survey of Pakistan, Provincial Board of Revenue and PBS. It is a historical map reference, not vector geometry.
- The Board of Revenue Sindh geodatabase page is a promising lead for Karachi cadastral/deh GIS, but the page was inaccessible during this review and no public district polygon download was confirmed.
- An OCHA/WFP 2022 admin-boundary package is listed with shapefile and geodatabase downloads, but the catalog page says "No License Provided." It is not approved for use until underlying metadata and terms are checked.
- The Sindh P&D map explicitly says it is incomplete and identifies OCHA boundaries with Keamari split from OSM. It remains comparison-only.

Decision: no boundary dataset is approved as canonical yet. The next defensible step is obtaining a current official vector layer and its metadata/license from the relevant government GIS authority, then validating it against PBS and independent comparison layers.

Sources:
- Commissioner Office Karachi: https://commissionerkarachi.gos.pk/area-maps
- PBS GIS: https://www.pbs.gov.pk/gis/
- PBS 2017 Sindh report map: https://www.pbs.gov.pk/wp-content/uploads/2020/07/pcr_sindh.pdf#page=116
- PBS data request route: https://www.pbs.gov.pk/data-information-request-form/
- Board of Revenue GIS lead: https://bor.sindh.gov.pk/geodatabase
- OCHA/WFP catalog: https://ckan.rimes.int/dataset/pakistan-subnational-administrative-boundaries


## Karachi hydrography and coastal source review — 2026-12-07

A dedicated assessment now records the named river/nullah inventory, coastal feature classes, SCDA GIS lead, and candidate OSM workflow:

[Karachi Hydrography, Coastline & Drainage — Source Assessment v0.1](hydrography-coastline-assessment.md)

New reference findings:
- The 2025 Karachi Climate Action Plan annexure includes an “Open Water Bodies and Drainage Channels” map and labels Orangi Nullah, Gujjar Nullah, Chakhoor Nullah, Lyari River, Malir River, Karachi Zoo Nullah, City Railway Station Nullah, Soldier Bazar Nullah, Nehra-e-Khayyam and Korangi Nullah 1 & 2.
- The K-IV Augmentation ESIA reports 58 storm-water drains and more than 600 smaller drains feeding Karachi's nullah/rivers. Treat this as a report estimate, not a verified GIS count.
- PDMA Sindh's 2022 contingency plan describes Malir and Lyari as seasonal rivers and highlights their role in Karachi's drainage/flood context.
- SCDA's indexed GIS page describes a GIS lab, base-map work, road-network mapping, physical features, mangroves and coastal creeks. The portal currently returns scheduled maintenance; no data files or reuse terms were verified.
- Geofabrik's Pakistan OSM extract remains a candidate for mapped waterways/coastline/roads, subject to local completeness checks and ODbL compliance.

Sources:
- Karachi Climate Action Plan annexures: https://urbanunit.gov.pk/Download/publications/Files/24/2025/Annexures_KCAP_LAUNCH.pdf
- K-IV Augmentation ESIA: https://kwssip.pk/wp-content/uploads/2024/07/ESIA-K-IV-Augmentation-April24.pdf
- PDMA Sindh Provincial Monsoon Contingency Plan 2022: https://pdma.gos.pk/Documents/Contingency_Plans/Contingency%20Plan%202022.pdf
- SCDA GIS: https://scda.sindh.gov.pk/gis
- Geofabrik Pakistan: https://download.geofabrik.de/asia/pakistan/


## Karachi roads and transport network review — 2026-12-07

A focused assessment has been added at [Karachi Roads, Transport Network & Urban Mobility — Source Assessment v0.1](roads-transport-assessment.md).

Important additions:
- The World Bank / ESA EO4SD-Urban Karachi Transport Network is a 2017 city-scale network with a public Feature Service and downloadable network/node ZIPs. The World Bank catalog explicitly lists CC BY 4.0. Its source description says OSM data was updated by interpretation of very-high-resolution satellite imagery. This is a promising commercial-use candidate, but its schema, accuracy and upstream notices still need inspection.
- Koh-e-Atlas Karachi documents 55+ shapefiles, including roads, pedestrian bridges, waterways and field-mapped bus routes. Its stated CC BY-NC 4.0 license does not authorize commercial game integration. Research/methodology reference only unless separate permission is granted.
- Karachi Master Plan 2020 includes functional road classes (expressway, principal/minor arterial, collector, railway, other road). SMPA's current website restricts its master-plan maps to research/study unless prior permission is obtained; no tracing/reproduction for the game.
- Greater Karachi Regional Plan 2047 planning material identifies distinct GIS needs: road hierarchy, road jurisdiction, road network, problematic junctions, pedestrian bridges/underpasses, transit and freight. No shareable GIS package or reuse license was verified.
- Government Yellow Line BRT project provides an official route description and named corridor segments, useful as contextual validation rather than source geometry.

No road network has yet been downloaded, imported or approved for production.


## Karachi built environment and urban morphology review — 2026-12-07

A dedicated source assessment has been added at [Karachi Built Environment & Urban Morphology — Source Assessment v0.1](built-environment-assessment.md).

Important findings:
- World Bank / ESA EO4SD-Urban provides Karachi land-use/land-cover products for 2005 and 2017, with Level-3 detail in core urban areas and Level-1 detail in peri-urban areas. The World Bank catalog marks it Public and CC BY 4.0. This is the strongest land-use candidate identified so far, subject to metadata/schema inspection.
- Microsoft's Global ML Building Footprints project states a CDLA Permissive 2.0 license and records a Pakistan update of roughly 14 million footprints in October 2023. Karachi/Orangi coverage, source vintage and local completeness still need verification.
- European Commission GHSL offers built-up surface, volume, height and settlement morphology products. The 2018 built-up height product is 100 m, suitable for broad area-level massing, not individual buildings.
- World Bank / ESA EO4SD-Urban also publishes a dated probable informal-settlement dataset for 2005/2010/2017 under CC BY 4.0. Treat it only as historical research context; never as a current label for residents, a crime proxy or a gameplay identity.
- Koh-e-Atlas Karachi contains valuable local research and selected neighbourhood datasets, but its stated CC BY-NC 4.0 license excludes commercial game integration without separate permission.
- OSM remains a useful supplementary source for buildings, parks, land use and amenities, subject to ODbL compliance and neighbourhood-level completeness checks.

No built-environment geometry has been downloaded, imported or approved for production. The assessment records source discovery and validation requirements only.

Sources:
- World Bank / ESA EO4SD-Urban LULC: https://datacatalog.worldbank.org/search/dataset/0041102/karachi-pakistan-land-use-land-cover-esa-eo4sd-urban
- Microsoft Global ML Building Footprints: https://github.com/microsoft/GlobalMLBuildingFootprints
- European Commission GHSL: https://human-settlement.emergency.copernicus.eu/datasets.php
- World Bank / ESA EO4SD-Urban informal settlements: https://datacatalog.worldbank.org/search/dataset/0039832/karachi-pakistan-informal-settlements-esa-eo4sd-urban
- Koh-e-Atlas Karachi: https://darlab-pakistan.github.io/koh-e-atlas/
- OpenStreetMap copyright: https://www.openstreetmap.org/copyright


### Building-footprint release currency clarification — 2026-12-07

The Microsoft Global ML Building Footprints repository was checked again. Its latest visible release note (2026-11-12) describes additions for Germany, Switzerland and France; the latest explicitly identified Pakistan contribution remains the 2023-10-02 update (approximately 14 million Pakistan footprints). The global tile count/current refresh date is not evidence of a new Karachi capture. Karachi and Orangi Town tile coverage must be confirmed from the project's coverage GeoJSON and country/quadkey index before acquisition.

Source: https://github.com/microsoft/GlobalMLBuildingFootprints

The GHSL direct-download page currently identifies GHS-BUILT-H R2023A, epoch 2018, at 100 m in Mollweide coordinates. This is a broad area-level height indicator, not building-level geometry.

Source: https://human-settlement.emergency.copernicus.eu/download.php?ds=builtH


### Built-environment dataset access check — 2026-12-07

- Reopened the World Bank / ESA EO4SD-Urban Karachi LULC catalog. It lists separate 2005/2017 core-urban and peri-urban ZIP resources plus vector Feature Service resources. The catalog explicitly marks the dataset Public and CC BY 4.0. Actual archive contents, metadata sidecars, class schema, CRS and geometry remain uninspected; no import approved.
- Rechecked Microsoft's official Global ML Building Footprints repository. It publishes a coverage GeoJSON and country/quadkey CSV index under CDLA Permissive 2.0. The latest visible 2026-11-12 release notes do not identify new Pakistan coverage; the latest explicitly named Pakistan contribution remains 2023-10-02. The coverage and index endpoints could not be opened in the current inspection environment, so Karachi/Orangi coverage remains unverified.
- No files were downloaded or processed. Detailed access-check notes: [built-environment assessment](built-environment-assessment.md).


### Government planning GIS and land-use access leads — 2026-12-07

- Sindh Master Plan Authority's current portal lists Proposed Land Use Plan 2020 and historical Karachi land-use maps, but explicitly restricts its master-plan maps to research/study; further publication, distribution or other use requires prior permission. A Directorate of Press Information release dated 29 July 2026 reports inauguration of advanced GIS technology at SMPA. This is a lead to request a separately licensed generalized GIS export, not evidence that downloadable commercial-use data is available.
- CLICK / Local Government Department describes a Karachi-wide door-to-door GIS/MIS property survey across 25 TMCs, including residential, commercial and industrial property. Property-level ownership, tax, lease, CNIC-linked or household data are excluded from our project. If approached, request only generalized, non-identifying land-use/open-space layers and explicit commercial reuse terms.
- RSU Sindh publishes a school GIS portal with Karachi district selectors. It may later support education-facility POI validation, but data currency, coordinate precision, download access and reuse terms remain unknown.
- Sindh P&D's development GIS remains explicitly incomplete and uses OCHA boundaries with Keamari split from OSM.

Sources:
- SMPA: https://smpa.gos.pk/ and https://smpa.gos.pk/land-use-plans-map/
- SMPA GIS inauguration release: https://smpa.gos.pk/sindh-minister-nasir-hussain-shah-inaugurates-advanced-gis-technology-at-sindh-master-plan-authority/
- CLICK Karachi Property Survey: https://www.click.gos.pk/public/kps
- RSU Sindh GIS: https://rsusindh.gov.pk/programs/onlineGIS.php
- Sindh P&D GIS: https://pnd.gos.pk/gis-map


### Official GIS data-access contacts — 2026-12-07

- **Sindh Master Plan Authority (primary planning contact):** official contact page lists contact@smpa.gos.pk, 021-99231159 / +92-315-3745326, 9th Floor, Civic Centre, University Road, Block 14, Gulshan-e-Iqbal, Karachi; office hours 9:00am–5:00pm. A draft request for generalized, non-personal GIS layers and explicit commercial video-game reuse permission is recorded in [SMPA GIS Data Access Request Draft](smpa-gis-data-request-draft.md). Not sent.
- **CLICK / Local Government Department:** official property-survey page confirms GIS/MIS coverage across Karachi's 25 TMCs, including property use, boundaries, ownership and building condition/location. The privacy statement says collected data is held for government urban-planning/public-welfare purposes. This is not a public reuse license. Exclude individual ownership, household, tax, CNIC-linked and private parcel data from our project; only request generalized non-identifying layers with written commercial permission.
- **Sindh Coastal Development Authority (secondary coastal-data contact):** official GIS page describes a GIS lab/geodatabase, physical-feature and mangrove data, land-use/land-cover mapping, base-map work, road network and creek mapping. Published contact: info-scda@sindh.gov.pk, 021-35681318. Confirm Karachi coverage and reuse rights before requesting or using data.

Sources:
- SMPA contact: https://smpa.gos.pk/contact-us/
- CLICK property survey: https://www.click.gos.pk/public/kps
- SCDA GIS: https://scda.sindh.gov.pk/gis


### 2026-12-08 follow-up: boundary and road data access

- Commissioner Office Karachi, Area & Maps: https://commissionerkarachi.gos.pk/area-maps — current official seven-district / 31-subdivision inventory; reference only, no downloadable vector polygons identified.
- Sindh P&D GIS: https://pnd.gos.pk/gis-map — explicitly incomplete; page says boundaries are sourced from OCHA and Keamari is split from OSM. Comparison/context only.
- Third-party Sindh district polygon FeatureServer: https://services5.arcgis.com/sjP4Ugu5s0dZWLjd/ArcGIS/rest/services/Pakistan_Administrative_district_boundary_Sindh/FeatureServer/0 — polygon layer, DISTRICT/PROVINCE attributes, EPSG:3857, data edit date 2024-09-09; provenance/license unclear, not canonical.
- Geofabrik Pakistan OSM extract: https://download.geofabrik.de/asia/pakistan/ — daily PBF (~151 MB at inspection), free Shapefile and GeoPackage extracts (~358/361 MB). ODbL 1.0. Current practical candidate for road/building/waterway/POI extraction, but not yet downloaded or imported; maintain OSM-derived database separately and resolve Produced Work/database share-alike obligations before production.
- HOT Export Tool: https://export.hotosm.org/ — can create area-specific extracts from OSM in formats including Shapefile, KML, SQLite and MBTiles; useful to avoid downloading full Pakistan extract. Output inherits OSM data licensing obligations.
- World Bank Pakistan Road Improvement Dataset (2000–2020): https://datacatalog.worldbank.org/search/dataset/0067214/pakistan-road-improvement-dataset-2000-2020 — public CC BY 4.0; major roads only, historical, GeoJSON WGS84; not a complete urban street map.


## Karachi-specific OSM district snapshot (inspected 2026-12-08)
- Public seven-feature GeoJSON snapshot: https://github.com/huzaifaasim017/understandkarachi/blob/main/public/data/karachi-districts.geojson
- Provenance/readme: https://github.com/huzaifaasim017/understandkarachi/blob/main/public/data/README.md
- Source: OpenStreetMap contributors; ODbL 1.0; snapshot date 2026-08-13.
- Contains seven Polygon features and documented source relation IDs: West 16347667, Central 16349281, East 16350242, Korangi 16350632, South 16350836, Keamari 16351022, Malir 16351916.
- Inspected structure: seven closed exterior rings, one ring per district; WGS84 longitude/latitude GeoJSON; 1,573 coordinate positions across all rings (including closing coordinates).
- Author explicitly warns the polygons are for administrative orientation only and may include broad maritime/peripheral extents. Candidate for comparison/visual QA only; not official cadastral/legal boundary and not canonical.
- OSM project page warns that roads are missing in Karachi outskirts; completeness must be checked locally.
- The same project's karachi-network.geojson is a hand-simplified schematic, not a routable road extract; do not use as street geometry.


## Karachi-area OSM extraction services and QA (checked 2026-12-08)
- HOT Export Tool v3: https://export.hotosm.org/v3/ — current OSM data, custom polygon/area, selectable features, GeoPackage/GeoJSON/Shapefile/FlatGeobuf and other formats; OSM account required to create an export; ODbL 1.0.
- BBBike custom extract: https://extract.bbbike.org/?lang=en — custom area, PBF/GeoJSON/GeoPackage/Shapefile and more; generated export link sent by email; ODbL 1.0.
- BBBike city/region extracts: https://data.bbbike.org/osm/ — check for a ready-made Karachi city extract before custom export.
- OSM Pakistan WikiProject: https://wiki.openstreetmap.org/wiki/WikiProject_Pakistan — explicitly reports many missing roads in Karachi and on its outskirts. OSM cannot be assumed complete, particularly in peripheral areas.
- No Karachi OSM extract acquired yet. HOT requires account sign-in; BBBike custom extraction requires submitting a custom area and email. Do not invent or submit an email address. Candidate extraction formats: GeoPackage for GIS inspection, or PBF to preserve full OSM tags and object structure.


### Commissioner Office live administrative cross-check — 2026-12-08

The current Commissioner Office pages reconfirm the seven-district structure and identify the West subdivisions as Mango Pir, Mominabad and Orangi, and Keamari subdivisions as Baldia, Harbor, Maripur and SITE. This is a strong administrative naming/structure reference, but it does not provide the exact shared West–Keamari boundary geometry or a downloadable vector layer. Keep it as the reference inventory; do not treat it as polygon data.

Sources:
- https://commissionerkarachi.gos.pk/area-maps
- https://commissionerkarachi.gos.pk/index.php/administration-structure
- https://commissionerkarachi.gos.pk/census

The Karachi-specific OSM seven-district snapshot remains comparison-only. Its relation labels are not a substitute for official subdivision names, and the West–Keamari geometry still requires direct spatial QA and official confirmation.


### Additional Karachi district polygon lead — 2026-12-08

- ArcGIS-hosted service: https://services3.arcgis.com/iuNbZYJOrAYBrPyC/ArcGIS/rest/services/Karachi_Map_WFL1/FeatureServer
- Layer 2, `Karachi_districts`, is polygon geometry with seven district categories (Central, East, Kaemari, Korangi, Malir, South, West), `District` and `Town` attributes, and service spatial reference WKID 102100 / Web Mercator (3857).
- Layer data/schema last-edit timestamp reported as 2025-05-02 23:49:46; timezone not established.
- Layer Description and Copyright Text are blank. Publisher, original source, boundary effective date, accuracy and reuse license remain unverified.
- The service also contains unrelated household-level layers; these were not queried or extracted and are excluded from this project.
- **Status: comparison lead only; do not export, adopt, or redistribute until provenance and explicit reuse rights are established.**


### Additional official map references — 2026-12-08

- **KWSSIP / KW&SC / NESPAK drawing set:** https://www.kwssip.gos.pk/wp-content/uploads/2024/02/Pkg-2A-Vol-3-Drawings.pdf — includes October 2023 Karachi district and town map sheets at 1:450,000. Useful for broad district/town/cantonment relationships and map cross-checking; not GIS vector geometry. No general commercial reuse license established; do not trace or reproduce.
- **Karachi Development Authority Town Map index:** https://www.kda.gos.pk/contents/?id=94 — official legacy town-map references, including Orangi, Baldia, SITE, Kemari and other former towns. Administrative vintage differs from current district/subdivision/TMC systems; map reuse rights not established.
- **Sindh Building Control Authority jurisdiction maps:** https://sbca.gos.pk/Head-Quarter — official town/district map index with town map references. Same legacy-town and rights caveats apply.
- **Administrative-vintage rule:** legacy town maps are historical/local reference layers, not substitutes for current Commissioner district/subdivision polygons or today's TMC boundaries.


### Government GIS vintage and coverage checks — 2026-12-08

- **PDMA Sindh Hazard & Risk Atlases:** https://pdma.gos.pk/hazard-risk-atlases/ — current portal exposes district atlas downloads and explicitly says Karachi West district information also includes Keamari. This is a warning that some official atlas products use an older or grouped reporting geography. Do not use as current seven-district geometry without verifying atlas date and administrative definition.
- **RSU Sindh School GIS:** https://rsusindh.gov.pk/programs/onlineGIS.php — visible Karachi selector lists Central, East, Korangi, Malir, South and West, but not Keamari separately. Treat as a portal coverage/data-vintage limitation, not evidence that Keamari is not a current district. Possible later POI reference for school facilities only after checking source date, coordinate precision, privacy and reuse terms.
- **Sindh P&D GIS:** https://pnd.gos.pk/gis-map — still explicitly incomplete; its page says boundaries are OCHA-derived and Keamari is split from OSM. Comparison only.

**Administrative-vintage rule:** the Commissioner Office's current seven-district / 31-subdivision inventory, PDMA atlas reporting geography and RSU school GIS selector are not interchangeable. Keep each as a separate dated reference and do not merge them into canonical boundaries without authoritative polygon/notification evidence.


### World Bank / ESA EO4SD-Urban Karachi transport network — 2026-12-08

- Catalog: https://datacatalog.worldbank.org/search/dataset/0040792/karachi-pakistan-transport-network-esa-eo4sd-urban
- Named 2017 Karachi transport network and nodes products plus a Feature Service and operations report are listed. Catalog classifies the data Public and states CC BY 4.0; metadata last updated 2023-01-19.
- Catalog description says the transport network was initially identified from OSM and updated through interpretation of very-high-resolution satellite imagery. Useful as a historical/independent comparison network, not automatically a current or complete street inventory.
- Network and node ZIPs have not yet been downloaded or inspected; CRS, schema, feature counts, coverage and positional accuracy remain unknown.
- Report graphics and map illustrations are separate from the dataset license; do not reproduce report figures. A World Bank publication map note warns that further permission is required for reuse of the map illustration.
- Detailed inspection protocol: [World Bank / ESA Karachi Transport Network Access & Suitability Review](world-bank-transport-network-access-assessment.md).
- **Decision:** advance to archive inspection; do not yet use as canonical roads or assume local/access street completeness.


### Karachi shoreline and harbour geospatial leads — 2026-12-08

- GeoDROP catalogue lists **Karachi Shoreline Change 1972–2020**, a vector shoreline-change dataset attributed to Ahsanullah et al., with a Figshare DOI landing page: https://doi.org/10.6084/m9.figshare.17151238. Historical comparison only; file schema, CRS, positional accuracy and license remain unverified.
- Associated paper: https://doi.org/10.1080/19475705.2021.2009044. It studies multi-decadal shoreline morphology and erosion/accretion. Use for context, not as a substitute for current shoreline geometry.
- GeoDROP also lists **Makran 1945 Tsunami — Bathymetric/Topographic DEM of Karachi Harbour**, with USGS DOI https://doi.org/10.5066/P9NHQW8M and catalogue-described 2018 data. This is a harbour-specific bathymetry/topography lead, not a general city DEM; vertical datum, resolution, license and regulatory suitability remain unverified.
- SCDA's official GIS page says its base map was completed in May 2011 and describes physical-feature/mangrove data, land-use/land-cover mapping, a detailed road-network map and creek mapping. Ask for per-layer update dates; do not assume 2011 base-map currency.
- Detailed notes and caveats: [Hydrography, Coastline & Drainage Assessment](hydrography-coastline-assessment.md).



### World Bank Pakistan Road Improvement Dataset — 2026-12-08

- Catalog: https://datacatalog.worldbank.org/search/dataset/0067214/pakistan-road-improvement-dataset-2000-2020
- Public CC BY 4.0 dataset covering major roads across Pakistan, approximately 20,900 km, with historical road condition/improvement information for 2000–2020.
- Catalog describes GeoJSON line files in WGS84 and notes that condition coding was based on satellite imagery at approximately 5 km intervals, with some temporal interpolation.
- Useful only as a historical cross-check for major corridors and road investment/change; not a complete Karachi street network and not a current surface-condition inventory.
- No files downloaded or inspected. Detailed suitability notes: [World Bank Pakistan Road Improvement Dataset Assessment](world-bank-pakistan-road-improvement-dataset-assessment.md).


### WFP Pakistan road-network layers — 2026-12-08

- WFP publishes separate OSM-derived Pakistan-wide layers for **main roads** (`geonode:pak_trs_roads_osm`) and **streets/pathways** (`geonode:pak_trs_streets_osm`). Each catalog says it excludes the other class and describes near-real-time updates from OSM.
- Both list WFS zipped Shapefile/KML/WMS resources and EPSG:4326 coverage. Potentially useful as complementary major-road and local-street baselines, including for Orangi Town, subject to completeness QA.
- Catalog access constraints quote ODbL attribution/share-alike, but the separate license field is empty and the catalog marks `isopen=false`. Obtain WFP clarification before commercial use; do not assume a definitive commercial grant from the metadata alone.
- No layer geometry downloaded or inspected. Detailed review: [WFP Pakistan Road Network Assessment](wfp-pakistan-road-network-assessment.md).


### Additional WFP ArcGIS road-service lead — 2026-12-08

- WFP Geospatial Atlas Pakistan major-roads service: https://atlas.geospatial.wfp.org/server/rest/services/Hosted/glc_PAK_trs_roads_major_b_service/FeatureServer/0
- Layer `glc_PAK_trs_roads_major_b` is polyline geometry in Web Mercator (WKID 102100 / EPSG:3857). Its schema includes road names/classes, one-way, surface, bridge/tunnel, lane count, road width and speed-limit fields.
- The same schema includes data-sensitivity and sharing-policy fields, plus operational attributes such as physical status, passability, vehicle restrictions and information reliability. Copyright Text is blank and no commercial license is established by the service metadata.
- **Hold:** do not query/export feature records or use this layer until WFP confirms intended audience, sharing policy, permitted commercial use and whether a generalized non-sensitive extract can be supplied. If authorized, exclude sensitive operational/logistics fields unless separately approved.
- The WFP GeoNode WFS/WMS capabilities endpoints could not be retrieved in the current inspection environment. The World Bank/ESA Feature Service REST metadata endpoint also could not be retrieved. Catalog-level existence and licensing are documented, but no geometry has been downloaded or inspected.
- Detailed findings and handling rules: [WFP Pakistan Road Network Assessment](wfp-pakistan-road-network-assessment.md).


### World Bank / ESA Karachi transport geometry acquired and inspected — 2026-12-08

- Both catalog ZIP archives are now present in the repository under `raw-data/world-bank-transport-2017/`: `transport-network.zip` and `transport-nodes.zip`.
- Archives were extracted and read successfully. Road layer: 29,622 LineString features; node layer: 22,558 Point features. Both use EPSG:32642 (WGS 84 / UTM zone 42N).
- Initial geometry QA found zero null, empty or invalid geometries, zero duplicate IDs and zero exact duplicate geometries in either layer.
- Road classes: Locals 27,620; Secondary 1,495; Primary 389; Motorways 118. The dataset footprint is approximately 66.965297°E–67.252455°E and 24.749226°N–24.930582°N. This is a bounded urban extract, not full Karachi metropolitan/division coverage.
- `MAXSPEED`, `ONEWAY`, `BRIDGE`, and `TUNNEL` fields are null throughout. Semantics of `CT_L2`, `FREQUENCY`, and `NODE` remain unverified. Full topology audit is still pending.
- First inspection report: [World Bank Transport 2017 — First Inspection](world-bank-transport-2017-first-inspection.md).
- A first actual-geometry SVG/PNG preview was generated in the working session for review; it has not yet been committed to the repository.
- Preserve the source archives unchanged. Treat all edits and game-world adaptation as separate derivatives. Do not represent the 2017 extract as a current 2026 road inventory.


### World Bank / ESA Karachi transport endpoint topology audit — 2026-12-08

- All 59,244 endpoints from the 29,622 road LineStrings have a nearest supplied node at exactly 0 m; the node layer is geometrically aligned with the road endpoints.
- The 22,558 node features have unique coordinates. At 0.5 m clustering, the endpoint graph has 22,537 vertices, 29,622 edges and 484 connected components; the largest contains 12,886 vertices (57.18%).
- Component count remains 484 at 1 m and 2 m, then falls to 469 at 5 m. Preserve original geometry; snapping/clustering must be a separate documented derivative.
- These are endpoint-graph results only. They do not prove routing correctness, identify all intersections, or establish that disconnected components are errors. Bridge/tunnel/one-way/speed attributes remain unavailable in the source table.
- Detailed results and caveats: [World Bank Transport 2017 — Endpoint Topology Audit](world-bank-transport-2017-topology-audit.md).


### World Bank / ESA EO4SD Karachi transport geometry QA — 2026-12-08

The 2017 road and node archives were downloaded and inspected without modifying the raw ZIPs. Follow-up endpoint and crossing audits are recorded in:
- [First geometry inspection](world-bank-transport-2017-first-inspection.md)
- [Endpoint topology audit](world-bank-transport-2017-topology-audit.md)
- [Geometric crossing audit](world-bank-transport-2017-crossing-audit.md)

The crossing audit found 3,830 endpoint–interior and 1,192 interior–interior point-intersection events among intersecting road-feature pairs. These are review candidates, not confirmed at-grade junctions. The source's bridge/tunnel fields are null, so automatic connection or splitting is not justified.

Reusable tools:
- [Dataset inspection](../tools/inspect_transport_dataset.py)
- [Endpoint topology audit](../tools/audit_transport_topology.py)
- [Geometric crossing detector](../tools/audit_transport_crossings.py)

Status: useful licensed historical base for visual and geometric QA; not yet approved as the production gameplay road graph. Preserve the CC BY 4.0 attribution and validate coverage/currentness separately.


### Orangi Town boundary provenance — 2026-12-08

A dedicated scope assessment now distinguishes the Commissioner-listed Orangi Town civil subdivision, TMC Orangi's UC-defined municipal jurisdiction, and historic Orangi Township/town-map extents. These are not assumed to be interchangeable.

The Commissioner Office lists Orangi Town as a Karachi West subdivision with a published area of 9 km², but the reviewed page does not provide a downloadable polygon. The 2021 local-government delimitation copy defines TMC Orangi through specified Union Committees; this is a different boundary concept and its current legal status needs confirmation. SBCA, KDA and URC town maps are visual cross-checks only until their dates, source basis and reuse terms are verified.

Assessment: [Orangi Town — Geographic Scope & Boundary Provenance v0.1](orangi-town-boundary-assessment.md)

Decision: no Orangi boundary geometry is approved as canonical yet. Request current georeferenced civil-subdivision and TMC jurisdiction polygons, their effective dates/CRS/legal notifications, and commercial reuse terms before clipping the 2017 road data or freezing the first playable-area boundary.

Sources:
- Commissioner Office Karachi: https://commissionerkarachi.gos.pk/area-maps
- 2021 local-government delimitation Gazette copy: https://urdu.arynews.tv/wp-content/uploads/2022/01/Delimitation-Gazette-December-31-2021-.pdf
- TMC Orangi: https://tmcorangi.gos.pk/
- SBCA town maps: https://sbca.gos.pk/Head-Quarter
- KDA town maps: https://www.kda.gos.pk/contents/?id=94
- PDMA Karachi West District Management Plan: https://pdma.gos.pk/Documents/District_Management_Plans/DMP%20Karachi%20West.pdf
- URC town maps: https://urckarachi.org/tmc-district-west-maps/


### Orangi Town GIS data request prepared — 2026-12-08

A draft request has been prepared, but **not sent**, for separate current georeferenced polygons for the Orangi Town civil subdivision and TMC Orangi jurisdiction. It asks for the governing notification, effective date, CRS, metadata, positional accuracy, maintaining authority and explicit commercial video-game adaptation/display/redistribution terms. It explicitly excludes personal, household, ownership, CNIC-linked and tax records.

Draft: [Orangi Town GIS Boundary Data Request](orangi-town-gis-data-request-draft.md)

No request has been sent and no boundary data has been received. Project owner approval is required before sending.
