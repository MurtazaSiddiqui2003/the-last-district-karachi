# Karachi Transportation & Road Network — Research Framework v0.1

**Project:** The Last District: Karachi  
**Prepared:** 2026-12-09  
**Status:** Research framework; no new road or transit GIS extract downloaded or committed in this milestone.

## 1. Objective

Build a traceable transportation reference for the game's wider Karachi research area, then derive a smaller, verified road-and-mobility network for each playable area. The network must distinguish mapped geometry, officially documented route information, planned infrastructure, and in-game design decisions.

This is not yet a production navigation graph. No road should be treated as a drivable connection merely because two line features touch or cross.

## 2. Existing historical baseline

The repository already contains the World Bank / ESA EO4SD Karachi transport dataset (2017):

- `raw-data/world-bank-transport-2017/transport-network.zip`
- `raw-data/world-bank-transport-2017/transport-nodes.zip`
- Road layer: `EO4SD_KARACHI_TRANSPORT_2017.shp`
- Node layer: `EO4SD_KARACHI_NODE_2017.shp`

Previously inspected inventory:

- 29,622 LineString road features and 22,558 point nodes.
- CRS: EPSG:32642.
- Geographic extent: approximately 66.9653–67.2525° E and 24.7492–24.9306° N.
- Feature-length total: approximately 3,735.24 km.
- Class totals: local 2,736.191 km; secondary 600.561 km; primary 279.677 km; motorway 118.811 km.
- Speed, one-way, bridge and tunnel attributes were null in the inspected data.
- Endpoint connectivity checks exposed many disconnected components; geometric crossings are not proof of junctions.

**Interpretation:** this is a useful historical urban-footprint comparison dataset, not a current, complete Karachi road network. Do not extend its coverage by guessing.

## 3. Current road-network acquisition candidate: OpenStreetMap via Geofabrik

Geofabrik publishes a regularly refreshed Pakistan OSM extract in PBF, Shapefile and GeoPackage formats. The public extract page identifies the data as OpenStreetMap contributor data, processed by Geofabrik, under ODbL 1.0.

- Download page: https://download.geofabrik.de/asia/pakistan/
- OSM export/licence explanation: https://www.openstreetmap.org/export
- ODbL 1.0: https://opendatacommons.org/licenses/odbl/1-0/

The public Pakistan extract is large (the page observed during this research lists approximately 151 MB for PBF and over 350 MB for packaged vector formats). For this project, the preferred approach is to acquire the PBF once, retain its dated source snapshot and checksum, then clip/process only the Karachi area of interest locally. Do not put a full-country extract into the game runtime.

### Required provenance when acquired

Record:
- Exact filename, source URL, download timestamp and source data timestamp.
- File size and SHA-256 checksum.
- OSM/Geofabrik attribution and ODbL 1.0 licence copy.
- Processing software/version, filters, clip boundary and output CRS.
- Any edits, conflation or manual corrections.
- Whether the resulting database is a derivative database subject to ODbL share-alike obligations; obtain appropriate legal review before deciding how to distribute a derivative dataset.

**Licence warning:** ODbL is not equivalent to public domain or unrestricted proprietary use. Attribution and share-alike obligations may apply to derivative databases. Keep source data, derived databases and original game assets clearly separated pending a licensing decision.

## 4. Official transport references discovered

### 4.1 Sindh Mass Transit Authority (SMTA) — Karachi route map

Official route map page: https://smta.gos.pk/route-map

The page publishes a Karachi route map covering BRT Green and Orange lines, People's Bus Service, Pink Bus and EV-Bus routes. It also presents a route index and marks individual routes active or inactive.

Examples visible in the route directory include:
- People's Bus Route 04: North Karachi–Keamari (listed active).
- Route 08: Yousuf Goth–Tower (listed active).
- Route 11: Mera Naka–Ziauddin Hospital (listed active).
- Route 12: Memon Goth–Saddar Lucky Star (listed active).
- Route 13: Hawksbay–Tower (listed active).
- EV routes linking Malir Cantt, Bahria Town and DHA City with central Karachi.

The SMTA page explicitly says the map data is courtesy of Think Transportation, published with permission, and that SMTA does not accept responsibility for authentication of the third-party service data shown. Treat it as a useful official publication/reference for route discovery, but preserve that qualification and independently verify route geometry/status before production use.

### 4.2 Karachi Mobility Project — Yellow Line BRT

A September 2026 SMTA/Karachi Mobility Project document is available here:
https://kmp.gos.pk/wp-content/uploads/2026/09/Updated-First-Addendum-CLRP-YBRT-Package-1-4-Approved-12th-September-2026-updated.pdf

The document identifies the Yellow Line BRT corridor and references Package 1 and Package 4, including Jam Sadiq Bridge. It is a project/social-impact document, not a GIS road-centreline dataset. Use it to understand project corridor context and distinguish proposed/under-construction infrastructure from operational roads.

### 4.3 Sindh Planning & Development Board GIS map

https://pnd.gos.pk/gis-map

The ADP FY 2026–27 GIS map is marked by its publisher as under development and containing incomplete data. It may help discover development schemes and their executing agencies, but should not be treated as a complete or authoritative road inventory.

## 5. Network layers and classification schema

Maintain separate layers rather than flattening everything into one road class.

| Layer | What belongs in it | Key evidence/attributes |
|---|---|---|
| Road centreline | Motorways, highways, arterials, collectors, local streets, service roads, access tracks | OSM highway tag, name/ref, surface, lanes, access, oneway, maxspeed, source/date |
| Junctions & grade separation | At-grade junction candidates, interchanges, flyovers, bridges, underpasses, tunnels | bridge, tunnel, layer, covered, junction, structure name; field verification |
| Rail | Main railway, freight/industrial sidings, passenger rail, stations | railway tag, usage, service, station status, source/date |
| Public transport | BRT corridors/stations, bus routes/stops, EV routes, terminals | operator, route ID, stop sequence, operational status, source/date |
| Port/industrial access | Port access corridors, truck routes, industrial estate roads | road class, access restrictions, authoritative source |
| Water crossings | Bridges, causeways, ferry links where relevant | structure type, crossing, clearance/weight restrictions if reliably sourced |
| Planned projects | Proposed, approved, under-construction and completed schemes | status, announcement/document date, agency, evidence link |

Do not infer road ownership, legal access, lane count, traffic direction, speed limit, or operational status from appearance alone.

## 6. Evidence status vocabulary

Every feature or project record should carry one of these evidence states:

- **Mapped:** present in a named GIS source; not yet independently verified.
- **Documented:** named in an official publication or project document.
- **Cross-checked:** supported by two independent sources or a source plus imagery/field review.
- **Field-verified:** checked on the ground or by a reliable current local observation.
- **Planned:** proposed or approved but not confirmed operational.
- **Under construction:** construction evidence exists; not open to normal traffic unless separately confirmed.
- **Uncertain:** conflicting, incomplete or stale evidence.
- **Rejected:** known erroneous or unsuitable feature; preserve reason and source.

Keep source date and evidence date separate. A current page can display a stale map; a recent project document can describe infrastructure that is not yet open.

## 7. Topology and game-use rules

1. Preserve the source geometry unchanged in an archive layer.
2. Build a separate normalized network with explicit provenance for every edit.
3. Do not connect line endpoints solely because they are within a convenient snapping tolerance.
4. Do not create a junction at a geometric crossing unless grade and connectivity evidence supports it.
5. Preserve one-way/access restrictions as attributes; do not assume all mapped roads are vehicle-drivable.
6. Separate pedestrian paths, alleys, stairs, tracks and service roads from motor-vehicle routing.
7. Model bridge/underpass levels explicitly where evidence permits.
8. Keep real-world network data separate from gameplay changes such as blocked roads, fictional shortcuts, missions, destructible barriers and traffic-control logic.

## 8. Karachi-wide coverage versus first playable slice

The research geography must be wider than the initial playable area. However, the first production-ready network should be limited to the Orangi Town slice and its immediate connections once the project's ORG-CIVIL, ORG-TMC and ORG-PLAY boundaries are explicitly selected.

For the wider research map, include connections that explain Karachi's regional structure: M-9 / Super Highway approaches, Northern Bypass, Hub River Road, Lyari Expressway, Shahrah-e-Faisal, National Highway / N-5 approaches, Malir Link Road and port/industrial access corridors. These are candidate corridor names for verification and classification, not a claim that every alignment, designation or access condition has already been validated.

## 9. Acquisition and processing plan

1. Freeze the current 2017 World Bank/ESA files and their metadata as historical baseline.
2. Download a dated public Geofabrik Pakistan OSM PBF snapshot; record checksum and licence.
3. Extract only relevant OSM feature classes and tags; retain original OSM identifiers and tags.
4. Clip to a clearly documented Karachi research boundary, not an invented rectangle presented as the city boundary.
5. Produce separate road, rail, waterway, bridge/structure, public transport and place layers.
6. Compare current mapped roads against the 2017 baseline; classify additions, deletions and geometry changes as candidates, not automatic truth.
7. Cross-check key corridors, flyovers, interchanges, rail lines and transit routes against official publications.
8. Produce a small Orangi-focused test extract after the playable-area boundary is approved.
9. Run topology QA, attribute completeness checks and visual inspection before any Blender/game-engine conversion.

## 10. Open questions

- Which exact Karachi research boundary will be used for the city-scale extract?
- Which administrative boundary source will be used for district/subdivision/TMC overlays, and what are its reuse terms?
- Can SMTA provide machine-readable route geometry or a data package with explicit reuse permission?
- Which road segments are public, restricted, toll, port-only, military/cantonment or otherwise access-controlled?
- What current source can validate railway operational status and freight sidings?
- Which road/bridge construction projects are actually open to traffic as of the game's 2026 setting?
- What is the project's intended OSM derivative-database distribution strategy under ODbL?

## 11. Sources

1. Geofabrik, Pakistan OSM extract and historical snapshots: https://download.geofabrik.de/asia/pakistan/
2. OpenStreetMap export and licence information: https://www.openstreetmap.org/export
3. Open Data Commons Open Database License 1.0: https://opendatacommons.org/licenses/odbl/1-0/
4. Sindh Mass Transit Authority, Karachi route map and route directory: https://smta.gos.pk/route-map
5. SMTA / Karachi Mobility Project, Yellow Line BRT C&LRP Addendum, September 2026: https://kmp.gos.pk/wp-content/uploads/2026/09/Updated-First-Addendum-CLRP-YBRT-Package-1-4-Approved-12th-September-2026-updated.pdf
6. Sindh Planning & Development Board, ADP GIS map (publisher marks it incomplete/under development): https://pnd.gos.pk/gis-map

**Milestone status:** Research framework v0.1 drafted. No current OSM extract has been downloaded, clipped, transformed or committed as part of this document.
