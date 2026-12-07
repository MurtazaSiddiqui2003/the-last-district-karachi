# Open Geospatial Source Candidates — Karachi Base Map

**Project:** The Last District: Karachi  
**Review date:** 2026-12-07  
**Status:** Candidate assessment only; no source data downloaded or imported.

## Executive decision

Two useful base-map candidates have been identified:

1. **OpenStreetMap (OSM) via Geofabrik Pakistan extract** — suitable as a candidate source for roads, railways, waterways, place references and other mapped features. Commercial use is permitted under ODbL, but attribution and database share-alike obligations must be designed into the data pipeline and release process.
2. **Copernicus DEM GLO-30** — technically suitable for broad terrain context at 30 m sampling and its published licence allows reproduction, distribution and adaptation with required notices. However, Pakistan's 2024 National Command Authority Rules contain broad provisions regulating acquisition and dissemination of remote-sensing satellite imagery/data in Pakistan. Applicability to a globally distributed, already-published Copernicus DEM product needs competent local clarification before acquisition/use.

Neither dataset is approved as a production source yet.

## Candidate A — OpenStreetMap / Geofabrik

**Publisher/data community:** OpenStreetMap contributors  
**Extract provider:** Geofabrik  
**Pakistan extract:** https://download.geofabrik.de/asia/pakistan/  
**License:** Open Database License 1.0 (ODbL)  
**License and legal FAQ:** https://osmfoundation.org/wiki/Licence/Licence_and_Legal_FAQ  
**Attribution guidelines:** https://osmfoundation.org/wiki/Licence/Attribution_Guidelines  
**OSM copyright page:** https://www.openstreetmap.org/copyright

### What it can provide

Potential feature classes for Karachi:
- Road network and road classifications
- Railway lines and stations
- Waterways, drains and mapped water features
- Coastline and water polygons where mapped
- Bridges, tunnels and transport infrastructure
- Named places and selected points of interest
- Building footprints where mapped (coverage and completeness vary)

Geofabrik offers Pakistan extracts in PBF, Shapefile and GeoPackage formats. Extracts are refreshed regularly; the exact download date, file timestamp, checksum and OSM data timestamp must be recorded at acquisition.

### License interpretation for this project

OSMF's official FAQ says OSM data may be used for commercial purposes. It also explains:
- OSM data and derivative databases distributed onward must remain under ODbL.
- A Produced Work can be distributed under other terms, but recipients must be offered, on request, a copy of the OSM data and any derivative database used, or a means of creating those databases.
- Attribution is required for both data/database distribution and Produced Works.

A game may be a Produced Work, but the exact treatment of extracted geometry, processed road networks, game-world databases, and mixed-source layers depends on how we structure and distribute the data. Do not assume that every derived GIS layer is automatically separate or that all project source geometry can remain proprietary.

### Project controls

- Keep raw OSM extract and OSM-derived derivative databases in a clearly segregated data area.
- Record ODbL version, extract timestamp, source URL, checksum and processing lineage.
- Maintain a machine-readable inventory of OSM-derived layers.
- Provide visible/accessible game credits: “© OpenStreetMap contributors” with a link to the ODbL/copyright page, following OSMF attribution guidance.
- Prepare a process to fulfil valid requests for the relevant OSM data/derivative database or a reproducible means of creating it.
- Do not merge unrelated proprietary/reference datasets into an OSM-derived derivative database without reviewing ODbL collective-database and derivative-database guidance.
- Have the release packaging and legal notice reviewed before public distribution.

**Provisional status:** Viable candidate; license obligations understood at a high level; implementation design and legal review still required.

## Candidate B — Copernicus DEM GLO-30

**Publisher/programme:** Copernicus / European Union / ESA; WorldDEM provider credits DLR and Airbus  
**Product information:** https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM  
**Licence:** https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf  
**DOI:** https://doi.org/10.5270/ESA-c5d3d65

### Technical suitability

- Global land coverage
- 30 m horizontal sampling
- Digital Surface Model, not a bare-earth terrain model
- Useful for broad elevation, hills, ridgelines and regional terrain context
- Not suitable for building-scale elevation, road crowns, kerbs, small drains or detailed flood engineering

### Published license obligations

The official Copernicus Data Space page describes GLO-30 and GLO-90 as available worldwide with a free license. The GLO-30 license grants reproduction, distribution, communication to the public, adaptation, modification and combination rights, subject to its terms.

Required source notice when communicating/distributing the data:
“© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”

For modified data, the licence specifies a “produced using Copernicus WorldDEM-30…” notice. The applicable liability disclaimer must also be included in a licence/legal warning or notice covering distribution/communication.

### Pakistan regulatory caution — unresolved

The National Command Authority Rules, published in the Gazette of Pakistan on 2 February 2024, include provisions stating that satellite remote-sensing imagery/data acquisition and dissemination in Pakistan are subject to national authorization and oversight, and that foreign satellite data services related to Pakistan are regulated.

Official Gazette / PSARB-hosted rules:
https://psarb.gov.pk/assets/client/pdf/6943-23-Ex-II-National%20Command%20Authority.pdf

This assessment does not determine whether obtaining an already-published, global Copernicus DEM product through the official Copernicus Data Space portal for a game project constitutes a regulated acquisition/dissemination activity under Pakistani law. The wording is broad enough that we should not simply assume the EU product licence resolves local regulatory questions.

**Decision:** Do not download, ingest, redistribute, or build a production dependency on the Karachi-area Copernicus DEM until the relevant Pakistani authority or qualified local counsel clarifies applicability and any required authorization. This is a compliance hold, not a conclusion that the product is prohibited.

### Questions for clarification

1. Does downloading a globally published Copernicus DEM GLO-30 tile through the official Copernicus Data Space portal for internal game development constitute regulated acquisition under the 2024 Rules?
2. Does use of a pre-existing, openly licensed DEM differ from commissioning a new satellite image acquisition or operating a remote-sensing service?
3. Does distributing a modified elevation derivative inside a commercial PC game constitute regulated dissemination?
4. Are there specific resolution, geographic, security or end-use restrictions for Karachi?
5. Is written authorization, NOC, registration or a data-vetting process required?

## Recommended interim workflow

Until the DEM question is resolved:
- Continue with non-satellite source discovery and metadata design.
- Use OSM as a candidate only after the project has a documented ODbL compliance plan.
- Keep terrain as an unresolved layer; do not substitute unverified elevation data.
- Use public-domain/appropriately licensed cartographic references only for visual orientation, not as a replacement for surveyed terrain.
- Keep all downloaded source data out of the repository unless its license explicitly permits that storage and redistribution.

## Sources checked

- Geofabrik Pakistan extract page: https://download.geofabrik.de/asia/pakistan/
- OSM Foundation Licence FAQ: https://osmfoundation.org/wiki/Licence/Licence_and_Legal_FAQ
- OSM Foundation Attribution Guidelines: https://osmfoundation.org/wiki/Licence/Attribution_Guidelines
- Copernicus DEM collection page: https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
- Copernicus GLO-30 licence PDF: https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf
- National Command Authority Rules, Gazette of Pakistan, 2024: https://psarb.gov.pk/assets/client/pdf/6943-23-Ex-II-National%20Command%20Authority.pdf
