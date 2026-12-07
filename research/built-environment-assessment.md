# Karachi Built Environment & Urban Morphology — Source Assessment v0.1

**Review date:** 2026-12-07  
**Map milestone:** Master Geographic Map v0.1 — Karachi  
**Status:** Research assessment only; no geometry imported or approved for production.

## 1. Purpose

The built environment layer must help us represent Karachi as a lived-in city rather than a generic collection of buildings. It should eventually distinguish:

- dense low-rise residential fabric and incremental/informal growth patterns;
- planned residential blocks, apartment corridors and mixed-use streets;
- commercial streets, markets and town centres;
- industrial estates, port-related and logistics areas;
- parks, grounds, cemeteries, institutional campuses and other open spaces;
- large transport, utility and civic footprints;
- building footprint, approximate height/storey range and block density where evidence supports it.

These categories are for geographic and visual analysis. They are not a licence to stereotype real neighbourhoods or label real residents, households or properties.

## 2. Strongest candidate: World Bank / ESA EO4SD-Urban Karachi Land Use / Land Cover

**Catalog:** https://datacatalog.worldbank.org/search/dataset/0041102/karachi-pakistan-land-use-land-cover-esa-eo4sd-urban

The World Bank catalog describes a spatial land-use/land-cover product for Karachi for **2005 and 2017**. It provides Level-3 classification in core urban areas covered by very-high-resolution imagery and Level-1 classification in peri-urban areas covered by lower-resolution imagery. The catalog marks it Public and explicitly lists **CC BY 4.0**. It offers downloadable ZIP resources and a vector Feature Service.

Why it matters:
- city-scale land-use context rather than only road geometry;
- two historical epochs allow broad urban expansion/change comparison;
- the core/peri-urban difference is explicit and should be preserved in any analysis;
- CC BY 4.0 is generally compatible with commercial use subject to attribution and other license terms.

Cautions before import:
- 2017 is historical, not a current land-use inventory;
- inspect the class schema, source imagery dates, positional accuracy, CRS, feature geometry and metadata;
- verify whether core and peri-urban layers have different class definitions and scale;
- do not assume the Feature Service or ZIPs are complete until opened and checked;
- preserve the original files and license notice, and document every transformation.

**Initial decision:** highest-priority candidate for broad urban morphology and land-use context, pending metadata and geometry inspection.

## 3. Building footprints: Microsoft Global ML Building Footprints

**Project and license:** https://github.com/microsoft/GlobalMLBuildingFootprints  
**License:** CDLA Permissive 2.0, as stated by the project.

Microsoft describes a global collection of machine-detected building footprint polygons. Its published history records a Pakistan update of approximately **14 million footprints in October 2023**. The dataset's underlying imagery spans multiple dates and providers; the global project describes imagery from 2014–2024, but that does not mean every Karachi building is from 2024. Some footprints include height estimates; height coverage is incomplete and must not be inferred where values are absent.

Why it matters:
- potentially useful as a first-pass building footprint layer;
- the stated CDLA Permissive 2.0 license is a promising commercial-use route;
- can support block density, building-size distributions and preliminary massing.

Critical checks:
1. Verify that the current Pakistan partition actually covers Karachi and the Orangi Town study area.
2. Identify the exact tile/partition, release date, source vintage and checksum used.
3. Inspect footprint completeness and false positives in representative dense, planned, industrial and peri-urban areas.
4. Check positional alignment against permitted reference data.
5. Treat missing height as unknown, not one storey or zero height.
6. Keep the original dataset separate from corrected/game-ready geometry.

Published project evaluation reports regional metrics, not a Karachi-specific accuracy guarantee. Do not present global or South Asia averages as local validation. The repository's latest visible release notes as of 2026-12-07 report a 2026-11-12 refresh affecting Germany, Switzerland and France; the latest explicitly identified Pakistan contribution remains the 2023-10-02 update (about 14 million footprints across Pakistan). The current global tile-coverage count is not proof that Karachi has a tile in the latest partition. The country/quadkey index and coverage GeoJSON must be queried to establish actual Karachi and Orangi coverage before acquisition.

**Initial decision:** high-priority footprint candidate, but do not assume coverage or completeness until a Karachi sample is checked.

## 4. Broad built-up form and height: European Commission GHSL

**Portal:** https://human-settlement.emergency.copernicus.eu/datasets.php  
**Download wizard:** https://human-settlement.emergency.copernicus.eu/downloadWizard.php  
**Reuse statement:** GHSL data are open and free to reuse with proper acknowledgment; product-specific technical specifications and citation instructions must be retained.

Relevant products include:
- GHS-BUILT-S: built-up surface over time, including non-residential component;
- GHS-BUILT-V: built-up volume;
- GHS-BUILT-H: building-height estimates;
- GHS-SMOD: settlement classification;
- GHS-BUILT-C: morphological and functional characteristics;
- GHS-OBAT: building attributes at footprint level, including age/function/morphological information for its stated epoch.

The direct download interface lists GHS-BUILT-H R2023A at **100 m** for the 2018 epoch. That is useful for broad height/massing patterns, not individual building heights. Other GHSL products have different resolutions, epochs and coordinate systems; check the selected product's specification rather than generalizing one resolution to the whole family.

**Initial decision:** strong regional/contextual layer for urban growth, built-up intensity and broad height patterns. Not a replacement for local building footprints or building-by-building height evidence.

## 5. Informal-settlement mapping: World Bank / ESA EO4SD-Urban

**Catalog:** https://datacatalog.worldbank.org/search/dataset/0039832/karachi-pakistan-informal-settlements-esa-eo4sd-urban

The catalog describes probable informal-settlement locations for 2005, 2010 and 2017, with 2017 areas interpreted from very-high-resolution imagery. The catalog lists the dataset as Public and CC BY 4.0.

Use restrictions for our project:
- treat this as a dated research classification, not a current or legally authoritative settlement register;
- do not use it to label individual people, households or buildings;
- do not turn a planning category into a crime, poverty or danger mechanic;
- do not use the word “slum” as a blanket in-game identity for a real community;
- use only, if appropriate, to understand broad historical settlement morphology and infrastructure patterns, with contextual review.

**Initial decision:** contextual research only; not a direct game-world label or gameplay layer.

## 6. Research-only reference: Koh-e-Atlas Karachi

**Project:** https://darlab-pakistan.github.io/koh-e-atlas/  
**DOI:** https://doi.org/10.5281/zenodo.13910955  
**Stated license:** CC BY-NC 4.0.

The project documents 55+ shapefiles and Karachi-focused work including selected neighbourhood building/green-cover data, Surjani Town built-up mapping for 2004/2014/2024, roads, pedestrian bridges, waterways and field-mapped bus routes.

The NonCommercial condition means this material is **not approved for integration into a commercial game** without separate permission from the rights holder. It can inform research questions and help us understand what local studies have measured, but do not copy, trace or merge its geometries into production assets.

## 7. OpenStreetMap buildings and land-use tags

**Pakistan extract:** https://download.geofabrik.de/asia/pakistan/  
**Copyright and license:** https://www.openstreetmap.org/copyright

OSM can provide volunteered building footprints, land-use polygons, amenities, parks, schools, markets, industrial areas and other tagged places. Coverage and tagging quality vary significantly by neighbourhood and feature type.

ODbL obligations require a deliberate compliance plan. Keep OSM-derived data segregated, preserve extract date and attribution, and obtain legal review of whether any processed/merged database distributed with the game triggers share-alike requirements. Do not assume that simply rendering the data in a game removes database obligations.

**Initial decision:** useful supplementary candidate after the ODbL workflow is agreed; never treat missing OSM buildings as proof that a place is empty.

## 8. Imagery and local verification hold

Satellite imagery and derived datasets require careful source, license and regulatory review. Earlier project research identified a Pakistan regulatory question concerning remote-sensing imagery/data. That question remains unresolved.

Therefore:
- do not scrape consumer map tiles or trace from screenshots;
- do not download/process new satellite imagery for Karachi until the local regulatory question and source terms are clarified;
- use the documented open datasets above only within their own published licenses and any applicable local requirements;
- use field observations, authorized government data and properly licensed reference materials where available.

## 9. Proposed layer architecture

Keep the following as separate layers rather than collapsing them into a single “urban” polygon:

| Layer | Purpose | Candidate evidence |
|---|---|---|
| Land-use / land-cover classes | Residential, commercial, industrial, open space, water, etc. | EO4SD-Urban 2005/2017; approved official planning data |
| Building footprints | Individual building plan geometry | Microsoft ML footprints; OSM under ODbL |
| Built-up intensity | Density and expansion at grid scale | GHSL built-up surface / volume |
| Broad height / massing | Area-level vertical character | GHSL height; verified footprint height attributes |
| Parks and open spaces | Grounds, parks, fields, green/open areas | EO4SD-Urban, OSM, authorized municipal data |
| Civic / institutional anchors | Schools, hospitals, government, religious/cultural institutions | Verified POIs from permitted sources |
| Industrial / port / logistics | Large employment and freight zones | EO4SD-Urban and authorized planning data |
| Morphology interpretation | Human-reviewed typology for game art direction | Derived from validated sources and documented field research |
| Confidence / uncertainty | Coverage gaps, stale data, conflicting classes | Explicit QA layer |

## 10. Validation plan

Before accepting any source into the canonical map:

1. Record publisher, URL, release date, retrieval date, license, attribution and source-vintage caveats.
2. Preserve a read-only raw copy and checksum.
3. Inspect metadata, CRS, geometry type, schema, class definitions and spatial extent.
4. Confirm Karachi and the target neighbourhood are actually covered.
5. Sample contrasting urban forms: Orangi Town, planned residential blocks, dense commercial corridors, industrial areas, coastal/creek edges and peri-urban expansion zones.
6. Compare independent sources without assuming one is ground truth.
7. Record omissions, positional uncertainty, classification confidence and known temporal mismatch.
8. Keep source geometry, corrected research geometry and game-world art direction as separate datasets.

No individual building, household, landowner or resident should be inferred from generalized city datasets.

## 11. Current decision and next actions

**Priority order:**
1. Inspect World Bank / ESA EO4SD-Urban LULC metadata and sample geometry.
2. Verify Microsoft Pakistan building-footprint coverage and test a Karachi/Orangi sample.
3. Select relevant GHSL layers and record product-specific resolution/epoch.
4. Review OSM building/land-use coverage and complete the ODbL compliance decision.
5. Seek current authorized municipal/planning land-use and open-space GIS, with written commercial reuse terms.

**Not yet done:** no dataset has been downloaded, clipped, imported, traced, merged or committed. This document records research and candidate evaluation only.


## 12. Release currency check — 2026-12-07

The Microsoft Global ML Building Footprints repository was rechecked against its current release notes. The latest visible release note is dated 2026-11-12 and describes new footprints/heights for Germany, Switzerland and France. The latest explicitly described Pakistan contribution remains the 2023-10-02 update, which added/updated approximately 14 million Pakistan footprints from 2018–2023 imagery. The current tile count and refresh date must not be misrepresented as a new Pakistan/ Karachi capture.

The project README exposes a coverage GeoJSON and country/quadkey download index. Before any import, query the actual tile coverage intersecting Karachi and the Orangi Town test area, then preserve the exact partition URL, release date and checksum. Do not infer local coverage from the Pakistan-wide headline count.

Sources:
- Microsoft Global ML Building Footprints repository and release notes: https://github.com/microsoft/GlobalMLBuildingFootprints
- Coverage GeoJSON is linked from the repository README.


## 13. Dataset access check — 2026-12-07

### World Bank / ESA EO4SD-Urban Karachi LULC

The World Bank catalog page was opened and its resource inventory reconfirmed. It lists:
- 2005 peri-urban ZIP (8.7 MB);
- 2017 peri-urban ZIP (7.4 MB);
- 2005 core-urban ZIP (3.9 MB);
- 2017 core-urban ZIP (3.9 MB);
- multiple vector Feature Service resources;
- a Karachi operations report.

The catalog explicitly identifies the product as Public and licensed CC BY 4.0. The catalog page does not itself expose the contents of the ZIPs or the complete feature schema. No ZIP, feature service, or metadata sidecar has yet been downloaded or inspected in GIS.

**Decision remains:** high-priority candidate for broad land-use/morphology context, not approved for production import until raw metadata, class definitions, CRS, spatial extent, imagery vintage and geometry are inspected.

Catalog: https://datacatalog.worldbank.org/search/dataset/0041102/karachi-pakistan-land-use-land-cover-esa-eo4sd-urban

### Microsoft building-footprint coverage endpoint check

The official repository README confirms:
- the project publishes a coverage GeoJSON and a country/quadkey download index;
- the dataset is licensed CDLA Permissive 2.0;
- the latest visible release note on 2026-12-07 is dated 2026-11-12 and its new contributions are for Germany, Switzerland and France;
- the latest explicitly identified Pakistan contribution remains the 2023-10-02 update.

The official coverage GeoJSON and current CSV index links were identified, but the web inspection environment could not open either endpoint. Therefore **Karachi/Orangi tile intersection remains unverified**. Do not acquire or claim local coverage until the coverage polygon/index is successfully inspected using an approved data-access method.

Repository: https://github.com/microsoft/GlobalMLBuildingFootprints
Coverage GeoJSON: https://minedbuildings.z5.web.core.windows.net/global-buildings/buildings-coverage.geojson
Current index: https://bfppub.blob.core.windows.net/$web/2026-11-12/dataset-links.csv

### Acquisition status

No dataset was downloaded, clipped, transformed, imported or committed in this access check. The next step is a controlled metadata/sample inspection, preserving the original archive, license text, release identifier and checksum before any processing.


## 14. Government planning GIS and land-use permissions — 2026-12-07

### Sindh Master Plan Authority (SMPA)

Official portal: https://smpa.gos.pk/
Land-use plans page: https://smpa.gos.pk/land-use-plans-map/

The current SMPA site lists the Proposed Land Use Plan 2020 and historical Karachi land-use plans (2000, 1987, 1974 and 1980–1985). Its explicit notice says the master plans and land-use maps are the sole property of the Master Plan Department and may be used only for research and study; further printing, publishing, distribution or other use requires prior departmental permission.

A Directorate of Press Information release dated 29 July 2026 reports that SMPA inaugurated advanced GIS technology. This is a new access lead, not proof that public downloadable GIS layers or commercial reuse rights exist. It is worth asking SMPA whether generalized, non-personal land-use polygons or a licensed export can be provided for a commercial game, with written terms.

**Decision:** historical maps may inform research only under the stated restriction. No tracing, digitizing or in-game reproduction. Seek a separately licensed generalized dataset or written permission before any use.

Sources:
- https://smpa.gos.pk/
- https://smpa.gos.pk/land-use-plans-map/
- https://smpa.gos.pk/sindh-minister-nasir-hussain-shah-inaugurates-advanced-gis-technology-at-sindh-master-plan-authority/

### CLICK / Karachi Property Survey

Official project page: https://www.click.gos.pk/public/kps

The Local Government Department's CLICK project describes a door-to-door GIS/MIS survey across Karachi's 25 Town Municipal Corporations, covering residential, commercial and industrial properties. A related project tender describes city-scale mapping of open plots, ownership, lease/status, land use and site evidence for government administration.

This suggests a potentially current urban-data programme, but the detailed ownership/property survey is sensitive and not needed for our game map. Do not request or use personal, parcel-owner, CNIC-linked, tax, lease or property-register records. If contacting the project, request only generalized, non-identifying land-use categories, public-space layers, generalized built-up areas, metadata and explicit commercial reuse permission.

**Decision:** contact lead only for generalized non-personal layers; no property-level data acquisition.

Sources:
- https://www.click.gos.pk/public/kps
- https://click.gos.pk/public/files/tender/1760086697.pdf

### RSU Sindh school GIS

Official portal: https://rsusindh.gov.pk/programs/onlineGIS.php

The portal exposes district-level GIS selections and appears to provide school-sector geographic mapping. It may later help validate public education-facility points, but current data downloadability, coordinate precision, update date and reuse terms have not been established.

**Decision:** future POI validation lead only; no extraction or production use until terms and metadata are checked.

### Current official-source landscape

The P&D Board's development map still states it is incomplete and uses OCHA boundaries with Keamari split from OSM. SMPA's new GIS system is promising but its published plan maps remain restricted. CLICK's property survey is not a suitable source for personal or parcel-level data. These are not substitutes for a properly licensed, current generalized land-use dataset.


## 15. Official data-access route and privacy boundaries — 2026-12-07

### SMPA contact route

SMPA's official contact page publishes contact@smpa.gos.pk, 021-99231159 / +92-315-3745326, and its head-office address at 9th Floor, Civic Centre, University Road, Block 14, Gulshan-e-Iqbal, Karachi. The site states office hours of 9:00am–5:00pm.

A project-specific request draft has been prepared at [SMPA GIS Data Access Request Draft](smpa-gis-data-request-draft.md). It asks for generalized, non-personal planning layers and written permission expressly covering adaptation and incorporation into an internationally distributed commercial video game. It has **not** been sent.

### CLICK project data boundary

CLICK's official Karachi Property Survey page says its GIS/MIS survey covers residential, commercial and industrial properties across all 25 TMCs and includes property use, boundaries, ownership and building condition/location. Its privacy statement says collected data is kept secure and used for urban planning, public welfare and management. This is not an open-data license and does not establish permission for third-party commercial reuse.

Our project must not request or ingest owner names, household records, CNIC-linked records, individual property tax details, private parcel ownership, or private addresses. Any approach to CLICK should be limited to generalized, non-identifying city-level land-use/open-space data and explicit written reuse terms.

### SCDA coastal GIS lead

The Sindh Coastal Development Authority's official GIS page describes a GIS lab, geodatabase, base-map work, physical features, mangroves, land-use/land-cover analysis, road network and creek mapping. It publishes info-scda@sindh.gov.pk and 021-35681318. The described jurisdiction is coastal development territory, so any Karachi relevance and dataset coverage must be confirmed rather than assumed.

**Decision:** SMPA is the primary planning-data contact; SCDA is a secondary coastal/hydrography contact. No request has been sent and no data has been received.

Sources:
- SMPA contact: https://smpa.gos.pk/contact-us/
- CLICK property survey and privacy statement: https://www.click.gos.pk/public/kps
- SCDA GIS: https://scda.sindh.gov.pk/gis
