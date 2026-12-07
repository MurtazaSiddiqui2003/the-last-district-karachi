# Karachi District Boundary Assessment — v0.1

**Project:** The Last District: Karachi  
**Milestone:** Master Geographic Map v0.1  
**Review date:** 2026-12-07  
**Status:** Source assessment complete; authoritative digital polygon acquisition unresolved.

## Executive finding

The seven-district administrative structure is corroborated by the Commissioner Office Karachi. However, this review did **not** establish a publicly downloadable, clearly licensed, current official vector dataset for all seven Karachi district polygons.

We therefore have an administrative reference, several comparison datasets, and a credible route to request authoritative geometry — but we do not yet have approved district-boundary geometry to place in the canonical GIS workspace.

**Decision:** Do not trace the official map image, promote third-party polygons to authoritative status, or start detailed district/neighbourhood blockout yet.

## Seven-district reference inventory

The Commissioner Office Karachi's Area & Maps page lists Karachi Division as 3,527 km², divided into seven districts and 31 subdivisions:

1. Karachi Central
2. Karachi East
3. Karachi South
4. Karachi West
5. Keamari
6. Korangi
7. Malir

The same page provides a subdivision inventory and area/population figures. These figures are useful as reference attributes, but they are not a replacement for polygon geometry or a legal boundary notification.

Official reference: https://commissionerkarachi.gos.pk/area-maps

## Candidate source assessment

| Source | What it establishes | Suitability | Current decision |
|---|---|---|---|
| Commissioner Office Karachi — Area & Maps | Current published seven-district / 31-subdivision inventory; division area context; map image | Strong official administrative reference, but no vector download identified | Use as the administrative index; seek boundary data separately |
| Pakistan Bureau of Statistics — GIS | PBS explains administrative boundaries can change between censuses; describes GIS production and 2023 census mapping | Official census geography and administrative cross-check; not automatically a current legal boundary source | Use as an official cross-check and potential data-request route |
| PBS 2017 Provincial Census Report — Sindh | Karachi Division map showing seven districts, roads, railway, rivers/creeks/drains, water bodies and localities; map source credited to Survey of Pakistan, Provincial Board of Revenue and PBS | Useful historical cartographic reference; not current vector geometry | Historical comparison only |
| Board of Revenue Sindh geodatabase page | Search-indexed page describes a GIS-based survey of Karachi's 93 Dehs and high-resolution land-demarcation work | Potentially valuable primary cadastral source; public page was inaccessible during this review and downloadable district polygons were not confirmed | Follow up with the department; do not assume access or license |
| Sindh P&D GIS Map | Explicitly says map is incomplete; boundary source is OCHA and Keamari split is from OSM | Useful comparison and provenance clue | Comparison only |
| OCHA / WFP Pakistan admin boundaries (2022-09-09) | Downloadable admin level 0–3 shapefile and geodatabase are listed | Useful independent baseline; catalog page reports no license provided, and vintage predates later boundary changes | Do not adopt until direct metadata/license and Karachi alignment are checked |
| Third-party ArcGIS Sindh district FeatureServer | Polygon layer with DISTRICT and PROVINCE attributes; data last edited 2024-09-09; Web Mercator (3857) | Technically inspectable but publisher/provenance/license unclear | Comparison only; never label authoritative |

## Important technical and legal cautions

### PBS census geography is not automatically a legal boundary

PBS explicitly notes that administrative boundaries can change between censuses, and that boundaries are frozen for census operations. Census enumeration blocks are designed for statistical coverage and may use roads, streams, railways and other identifiable features. These are valuable references, but the census vintage and administrative purpose must be retained in metadata.

PBS GIS: https://www.pbs.gov.pk/gis/

### The 2017 Karachi map is a reference, not a GIS source

The PBS 2017 Sindh report contains a Karachi Division map with the seven districts and several physical/transport features. Its source credit names Survey of Pakistan, Provincial Board of Revenue and PBS. It is appropriate for historical visual cross-checking, not for tracing a supposedly current boundary without corroboration.

Report: https://www.pbs.gov.pk/wp-content/uploads/2020/07/pcr_sindh.pdf#page=116

### OCHA/WFP candidate requires license verification

A CKAN catalog entry lists the 2022-09-09 Pakistan admin-level 0–3 shapefile and geodatabase, but the catalog page displays “No License Provided.” The underlying HDX dataset metadata and file-level terms must be inspected before any use or redistribution. A dataset being downloadable does not itself grant permission to use it in a commercial game.

Catalog: https://ckan.rimes.int/dataset/pakistan-subnational-administrative-boundaries  
Underlying dataset: https://data.humdata.org/dataset/cod-ab-pak

### Sindh P&D map is explicitly incomplete

The P&D page says its map is under development and incomplete. It identifies OCHA boundaries and an OSM-derived Keamari split. It is therefore a comparison layer, not our final authority.

Source: https://pnd.gos.pk/gis-map

## Recommended acquisition path

1. **Primary request:** Seek the latest Karachi Division district/subdivision boundary vector data and relevant notification/reference date from the Government of Sindh Board of Revenue / Survey of Pakistan or the Commissioner Office.
2. **PBS cross-check:** Ask PBS GIS for the 2023 Karachi district and relevant administrative-unit boundary layer, its metadata, and its permitted-use terms.
3. **Independent comparison:** Once permission and metadata are known, inspect the OCHA/WFP 2022 layer and the third-party ArcGIS service as comparison candidates.
4. **Validation:** Compare all seven polygons, district names, topology, area totals, coast/creek edges and subdivision assignments. Keep disagreements in a dedicated uncertainty layer.
5. **Approval:** Only after source, date, CRS, geometry, and license are established should one dataset become the canonical administrative layer.

PBS provides a Data Information Request Form. It requires personal/contact details, so no request has been submitted on the user's behalf.

Request page: https://www.pbs.gov.pk/data-information-request-form/

Board of Revenue GIS lead: https://bor.sindh.gov.pk/geodatabase

## Metadata required with any supplied boundary file

- Issuing department and responsible office
- Dataset title and official reference/notification number
- Effective date and last revision date
- Administrative level represented
- CRS / EPSG code and datum
- Geometry format and scale/accuracy
- Attribute definitions and district/subdivision codes
- License, permitted uses, attribution, and redistribution conditions
- Known exclusions, disputed edges, and topology limitations

## Current milestone status

- [x] Seven-district inventory corroborated against the Commissioner Office page
- [x] PBS boundary-change caveat documented
- [x] Historical PBS map identified and its credited source recorded
- [x] Candidate datasets and limitations assessed
- [ ] Current official digital district polygons obtained
- [ ] License and reuse rights confirmed
- [ ] CRS and geometry validated
- [ ] Canonical district layer approved

**Checkpoint A remains open.** No production district geometry has been downloaded, traced, transformed, or committed as part of this assessment.


## PBS primary-source follow-up — 2026-12-07

A closer inspection of the live PBS Geography/GIS Section page materially improves the acquisition plan.

### What PBS explicitly confirms

The PBS page states that:
- PBS maintains GIS labs, including one in Karachi.
- Administrative boundaries change during intercensal periods; PBS updates the administrative-unit list before census operations and freezes the boundaries for the census period.
- PBS procured Mauza/urban-area maps from relevant Boards of Revenue and Local Government departments, updated them with those departments, and digitized rural/urban block boundaries for the 2023 digital census.
- PBS prepared administrative/census boundary layers at national, provincial, divisional, district, tehsil, QH/STC, PC/TC, Mauza, urban-area and block levels.
- The page links the 2023 administrative-unit table, district list, delimitation plan and census-area counts.

Source: https://www.pbs.gov.pk/gis/

### Dated district inventory cross-check

PBS's "List of Administrative Districts by Division & Province" is explicitly dated **01-03-2023** and lists the following Karachi districts:
- Karachi East
- Karachi West
- Karachi South
- Karachi Central
- Malir
- Korangi
- Keamari (marked as created after the 2017 census)

Source: https://www.pbs.gov.pk/wp-content/uploads/2020/07/List-of-Administrative-Districts-2023.pdf

This independently confirms the seven-district inventory for the stated 2023 reference date. It does not prove that the exact polygons remain unchanged in 2026; the effective date and current notifications still need confirmation.

### Data-request route and privacy boundary

PBS provides a Data Information Request Form. Its visible fields include full name, email, company/location, contact number, and CNIC. No request has been submitted. We will not enter personal information or submit a request on the user's behalf without explicit instruction.

Request page: https://www.pbs.gov.pk/data-information-request-form/

A prepared request draft is stored separately at [PBS GIS Data Request Draft](pbs-gis-data-request-draft.md). It asks for the latest district/subdivision vector boundaries and metadata, including effective date, CRS, licensing, and redistribution terms.

### Board of Revenue access status

The Board of Revenue GIS/geodatabase page describes a Karachi survey of 93 Dehs and high-resolution GIS mapping. On this review, the government portal returned a scheduled-maintenance page, so the dataset itself, access route, current coverage, and reuse terms could not be verified.

Reference: https://bor.sindh.gov.pk/geodatabase

Treat this as a primary-source lead, not as a dataset already obtained.

### Updated acquisition decision

PBS is now the first formal vector-data enquiry because its GIS Section explicitly confirms that it maintains the required administrative boundary layer types and operates a GIS lab in Karachi. Board of Revenue remains the parallel primary cadastral/deh data lead. OCHA and ArcGIS remain independent comparison sources pending metadata and license confirmation.


## Board of Revenue portal inspection — 2026-12-07

The Board of Revenue's Sindh Zameen portal is live and exposes a Maps section with separate routes for Deh Maps, General Maps and Archives.

Official portal: https://www.sindhzameen.gos.pk/default.aspx  
Maps index: https://www.sindhzameen.gos.pk/maps.aspx  
General maps index: https://sindhzameen.gos.pk/map/SindhMaps.aspx

### What is available from the public interface

- The General Maps index lists a province map, land-classification maps, riverine/Kacha-land maps and selected district base maps.
- The currently visible district base-map list does not include Karachi's seven districts. It therefore does not solve the district polygon acquisition gap.
- The portal provides Deh Maps as a separate service and a downloadable list of Dehs in Sindh.
- The portal explicitly warns that unauthorized use, reproduction or misrepresentation of its official public data is prohibited and subject to legal action. It also states that portal information is for public-information purposes and carries no legal validity; certified documents must be obtained through a Revenue Service Center.
- A Board of Revenue GIS page separately describes high-resolution satellite imagery and survey work for 93 Karachi Dehs, with mapping work reported for 72 of those Dehs in District West and Malir at the time of that page's account.

### Important distinction for our map

A Deh/cadastral map is not interchangeable with a Karachi district boundary polygon. It may be valuable later for understanding land divisions and settlement edges, but it is a separate administrative/cadastral layer with its own access and reuse restrictions.

**Decision:** Do not scrape Deh Maps, reuse property/cadastral records, or treat a Deh map as a district boundary. Ask the Board of Revenue for the appropriate non-sensitive generalized administrative boundary data and explicit written permission for the intended commercial-game use.

### Board of Revenue request route

A separate request draft is stored at [Board of Revenue GIS Data Request Draft](bor-gis-data-request-draft.md). It requests only generalized district/subdivision/Deh boundary data and metadata, and asks for explicit permission and attribution terms. It does not request ownership records, CNIC-linked records, parcel ownership, or private property information.


## Follow-up: current official reference vs. downloadable boundary candidate (2026-12-08)

The Commissioner Office Karachi's current Area & Maps page states Karachi Division comprises seven districts and 31 subdivisions and lists the subdivision inventory. This is the strongest official administrative-name/structure reference found in this pass, but the page does not publish a downloadable district polygon dataset. It is a reference for names and structure, not geometry.

The Sindh Planning & Development Board GIS page explicitly says its map is incomplete and that its boundary source is OCHA, with Keamari split from OpenStreetMap. This confirms that the government-facing planning map itself relies on mixed external boundary sources and should not be treated as authoritative legal survey geometry.

A third-party ArcGIS FeatureServer titled Pakistan Administrative District Boundary (Sindh) exposes polygon geometry, attributes DISTRICT and PROVINCE, spatial reference Web Mercator (3857), and a data edit date of 2024-09-09. It has no meaningful copyright text or source provenance in the layer metadata. It is a useful comparison candidate only; not approved as the canonical boundary and not yet downloaded or spatially validated. Its edit date is not proof that district boundaries were reviewed or corrected on that date.

**Decision:** no canonical district geometry selected. Continue requesting generalized official GIS polygons from SMPA / relevant Sindh authorities and use the Commissioner Office inventory for administrative naming cross-checks. Compare any eventual candidate against the seven-district structure, current subdivision inventory, and Keamari split. Preserve historical boundary versions separately.


## 2026-12-08 — Karachi-specific OSM district polygons discovered and inspected

A Karachi-focused public mapping project publishes a seven-feature GeoJSON snapshot:
- Data: https://github.com/huzaifaasim017/understandkarachi/blob/main/public/data/karachi-districts.geojson
- Provenance notes: https://github.com/huzaifaasim017/understandkarachi/blob/main/public/data/README.md
- Builder script: https://github.com/huzaifaasim017/understandkarachi/blob/main/scripts/build-districts.mjs

The project documents its source as OpenStreetMap contributors, ODbL 1.0, snapshot date 2026-08-13. It identifies the seven source relations:
- West / OSM name "Orangi District": 16347667
- Central / "Nazimabad District": 16349281
- East / "Gulshan District": 16350242
- Korangi: 16350632
- South / "Karachi District": 16350836
- Keamari: 16351022
- Malir: 16351916

Inspection of the published GeoJSON:
- FeatureCollection contains exactly seven Polygon features.
- All seven exterior rings are closed.
- Vertex counts per feature: West 170; Central 180; East 181; Korangi 124; South 116; Keamari 317; Malir 485 (counts include repeated closing coordinate).
- Each feature currently contains one ring; the source builder states it aborts if inner members are present and required manual assignment.
- Coordinate pairs are longitude/latitude and the file is GeoJSON; interpret as WGS84 longitude/latitude for this snapshot.
- The project itself warns that these are orientation boundaries, may include broad maritime/peripheral extents, and should not be compared directly with Census 2023 land-area figures.

**Assessment:** This is the strongest Karachi-specific openly inspectable seven-district polygon candidate found so far, and it is suitable for a controlled comparison/visual QA layer. It is NOT an authoritative cadastral boundary, legal survey, or confirmed current government boundary. OSM community mapping may contain errors or omissions; the OSM Pakistan project page specifically notes missing roads in Karachi outskirts, which reinforces that OSM completeness varies spatially.

**Do not promote to canonical production geometry yet.** Required next checks:
1. Compare all seven polygons against dated official PBS/SMPA/BOR records and the Commissioner Office's current district/subdivision inventory.
2. Inspect current OSM relation tags/history and compare with the 2026-08-13 snapshot.
3. Check inter-district gaps/overlaps, geometry validity, coastline/peripheral extent, and the West/Keamari boundary in particular.
4. Obtain written commercial-use/legal review for ODbL database extraction and derivative-data obligations.
5. Keep original OSM-derived data isolated from independently sourced official geometry and from game-world edits.

The same project also publishes `karachi-network.geojson`, but its provenance README explicitly describes it as a manually simplified schematic of corridors, anchors and drainage—not a road extract. It is unsuitable for routing, surveying, travel-time estimation, or street-level geometry. Do not treat it as a substitute for OSM/official transport data.


## Current Commissioner Office cross-check — 2026-12-08

A fresh review of the Commissioner's live administrative-structure and Area & Maps pages reconfirms the seven districts and provides a useful subdivision-level test inventory:

- Karachi West: Mango Pir, Mominabad, Orangi.
- Keamari: Baldia, Harbor, Maripur, SITE.

The Area & Maps page states seven districts and 31 subdivisions. The separate Administration Structure page independently lists the seven district names and current Deputy Commissioner offices. The Commissioner's Census page also separates Karachi West and Keamari in its district tables.

Official references:
- https://commissionerkarachi.gos.pk/area-maps
- https://commissionerkarachi.gos.pk/index.php/administration-structure
- https://commissionerkarachi.gos.pk/census

### What this establishes — and what it does not

This strengthens confidence in the current published administrative inventory and confirms that West and Keamari must be treated as distinct districts. It does **not** reveal the exact boundary line between them or supply downloadable polygons. The OSM snapshot's familiar display labels (for example, "Orangi District" for its West relation) must not be confused with the Commissioner's official subdivision names.

### Boundary QA priorities refined

1. Check that the OSM West polygon and Keamari polygon are mutually consistent at their shared boundary; inspect gaps, overlaps and coastal/peripheral geometry.
2. Test the official subdivision inventory against any future subdivision polygons or locality assignments. The OSM district relation alone cannot validate the internal subdivision boundaries.
3. Treat the Commissioner's page as an authoritative naming/administrative-structure reference, not as geometric evidence.
4. Obtain the effective date, notification reference and GIS geometry from an issuing authority before canonical approval.

**Updated finding:** the seven-district administrative structure is reconfirmed by the current Commissioner Office pages. The West–Keamari geometry remains unresolved. No candidate polygon has been promoted to canonical status, and no production GIS data has been acquired in this check.


## ArcGIS-hosted Karachi district layer — 2026-12-08

A second Karachi-specific polygon candidate was found in an ArcGIS FeatureServer:

- Service: https://services3.arcgis.com/iuNbZYJOrAYBrPyC/ArcGIS/rest/services/Karachi_Map_WFL1/FeatureServer
- Layer: `Karachi_districts` (layer 2)
- Layer directory: https://services3.arcgis.com/iuNbZYJOrAYBrPyC/ArcGIS/rest/services/Karachi_Map_WFL1/FeatureServer/layers

### What the service metadata establishes

- Geometry type: polygon.
- Seven district categories are configured: Central, East, Kaemari, Korangi, Malir, South, West.
- Attributes include `District`, `Town`, `Shape__Area`, and `Shape__Length`.
- Spatial reference reported by the service: WKID 102100 / Web Mercator (3857).
- Layer data/schema last-edit timestamp reported: 2025-05-02 23:49:46 (service time; timezone not established).
- The layer metadata has blank Description and Copyright Text fields. No clear source citation, issuing authority, effective boundary date, positional accuracy statement, or reuse license was exposed in the inspected layer metadata.

### Assessment and handling

This is a useful independent **comparison lead**, not an approved boundary source. Its seven district labels match the expected district count, but matching labels do not prove boundary accuracy or legal status. The spelling `Kaemari` is retained as the service's attribute value; canonical project naming continues to follow the Commissioner Office reference, `Keamari`.

The containing service also exposes unrelated household-level point/statistical layers. Those layers were not queried or extracted; they are outside this project's geographic requirements. Do not access, copy, or incorporate household-level records or coordinates.

**Decision:** quarantine the district polygon layer as an unverified comparison candidate. Before any geometry export, seek the ArcGIS item owner/publisher, original source and date, license/permission, and confirmation that the layer is intended for public reuse. If those cannot be established, do not use it in the commercial game, even as a derived source.

### Next validation steps

1. Identify the service owner and original source from ArcGIS item metadata.
2. Confirm whether the seven polygons are district-level boundaries or generalized teaching/project geometry.
3. Obtain an explicit reuse basis; blank copyright metadata is not a license.
4. Only then export the district layer and compare it with the OSM 2026-08-13 snapshot and official Commissioner/PBS inventories.
5. Validate topology, district areas, shared edges and the West–Keamari seam independently.

Source inspection: https://services3.arcgis.com/iuNbZYJOrAYBrPyC/ArcGIS/rest/services/Karachi_Map_WFL1/FeatureServer/layers


## Additional official cartographic cross-checks — 2026-12-08

### KWSSIP / KW&SC district and town map drawings

A Karachi Water & Sewerage Services Improvement Project (KWSSIP) Volume III drawing set, prepared for the project by NESPAK, contains separate sheets titled **DISTRICT MAP KARACHI** and **TOWN MAP KARACHI**.

- PDF: https://www.kwssip.gos.pk/wp-content/uploads/2024/02/Pkg-2A-Vol-3-Drawings.pdf
- District map drawing: No. 4321/11/DM/01; dated October 2023; stated scale 1:450,000.
- The district map labels Karachi West, Karachi Central, Karachi East, Karachi South, Keamari, Korangi and Malir, and distinguishes cantonment areas.
- The town map sheet (No. 4321/11/TM/01) depicts the older town framework, including Orangi, Baldia, SITE, Kemari, North Karachi, North Nazimabad, Gulberg, Liaquatabad, Gulshan-e-Iqbal, Malir, Lyari, Saddar, Jamshed, Shah Faisal, Korangi, Landhi, Bin Qasim and Gadap.

**Use:** a valuable dated cartographic cross-check for district relationships, coastal placement, town names and cantonment distinctions. It is not vector geometry, and its 1:450,000 scale is too small for street-level boundary tracing. The map's project boundary is not the Karachi administrative boundary.

**Rights:** the inspected drawing does not establish a general commercial reuse license. Do not extract, trace or reproduce its cartography in the game without written permission from the relevant rights holder(s). Use only as a research reference for now.

### Karachi Development Authority and Sindh Building Control Authority town-map indexes

- KDA Town Map page: https://www.kda.gos.pk/contents/?id=94
- SBCA Head Quarter jurisdiction maps: https://sbca.gos.pk/Head-Quarter

Both official indexes publish town-map references for areas including Orangi, Baldia, SITE and Kemari/Keamari, as well as many other legacy towns. They are useful for identifying historic town-map sheets and checking local place relationships.

**Important administrative-vintage warning:** these indexes use the earlier town framework and must not be treated as a current one-to-one representation of the Commissioner's 31 subdivisions or today's 25 Town Municipal Corporations. Preserve their vintage and administrative purpose in metadata. Map images are reference-only until reuse rights are confirmed.

### West–Keamari implication

The dated KWSSIP district map independently depicts Keamari as a distinct western/coastal district and Karachi West as a separate western urban district. This corroborates the broad separation but does not resolve the exact shared boundary line. The current Commissioner's subdivision inventory remains the administrative checklist; no map image should be used to infer a precise boundary without vector/notification evidence.


## Additional government GIS cross-checks — 2026-12-08

### PDMA Sindh District Atlas: explicit historical boundary-vintage warning

The current PDMA Sindh Hazard & Risk Atlases page exposes district-atlas downloads and states: **“District information of Karachi West also includes Keamari District.”**

Source: https://pdma.gos.pk/hazard-risk-atlases/

This is important evidence that at least one official disaster-management atlas uses an older Karachi West reporting geography that includes Keamari. It must not be interpreted as contradicting the Commissioner's current seven-district inventory; it demonstrates that government datasets can retain different administrative vintages or reporting groupings.

**Rule:** never merge a PDMA Karachi West atlas layer with current seven-district polygons without identifying its publication date, map extent and administrative definition. It may be useful for historical hazard context, but not current district boundaries.

### Reform Support Unit (RSU) Sindh school GIS

The School Education & Literacy Department's RSU GIS page lists Karachi Central, East, Korangi, Malir, South and West, but does not list Keamari as a separate Karachi district in the visible selector.

Source: https://rsusindh.gov.pk/programs/onlineGIS.php

This is another administrative-vintage/portal-coverage warning. The page may reflect an older school-data grouping, not the current district structure. Do not use its district selector as a current boundary authority. Later, the portal may be investigated as a possible school-facility POI reference, subject to source date, coordinate precision, privacy and reuse terms.

### Sindh P&D GIS

The live P&D GIS page continues to state that its data is incomplete and that its boundaries use OCHA, with Keamari split from OSM.

Source: https://pnd.gos.pk/gis-map

This corroborates the mixed-source nature of the current planning map; it is not an independent official survey boundary.

### Combined conclusion

Three government portals now demonstrate why the boundary project needs explicit administrative-vintage metadata:
- Commissioner Office: current published seven-district / 31-subdivision inventory, including separate West and Keamari.
- PDMA atlas: at least one district-information product groups Keamari with Karachi West.
- RSU school GIS: visible Karachi selector lists six districts and omits Keamari separately.

These products serve different institutional purposes and cannot be treated as interchangeable geography. Keep them as separate dated reference layers until the current official polygon and effective notification are obtained.
