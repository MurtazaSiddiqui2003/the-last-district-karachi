# WFP Pakistan Main Roads and Streets/Pathways — Assessment

**Review date:** 2026-12-08  
**Status:** High-priority road-network acquisition lead; license and current service availability need confirmation.

## Why this source matters

The World Food Programme (WFP) publishes two complementary Pakistan-wide OpenStreetMap-derived transport layers following UNSDI-T standards:

1. **Pakistan Road Network (main roads)** — major roads; explicitly excludes streets and pathways published separately.
2. **Pakistan streets and pathways** — streets and pathways; explicitly excludes main roads published separately.

The catalog descriptions state that the datasets are updated near-real-time from OSM servers. Together, they may provide a useful country-scale road-network baseline without relying on one undifferentiated export.

## Catalog records and access

### Main roads
- Catalog: https://data.amerigeoss.org/en/dataset/pakistan-road-network-main-roads
- WFP GeoNode layer identifier: `geonode:pak_trs_roads_osm`
- Listed resources: WFS zipped Shapefile, KML, PNG thumbnail, WMS and legend.
- Spatial reference: EPSG:4326.
- Catalog extent: approximately 60.978–75.418°E, 24.122–36.824°N.
- Dataset record publication date: 2018-05-08.
- Catalog says frequency of update is continual / near-real-time.
- Catalog access constraints quote ODbL/OSM attribution and share-alike terms.
- The catalog's separate `licence` field is empty and `isopen` is false; resolve this apparent metadata inconsistency with WFP before commercial adoption.

### Streets and pathways
- Catalog: https://data.amerigeoss.org/dataset/pakistan-streets-and-pathways
- WFP GeoNode layer identifier: `geonode:pak_trs_streets_osm`
- Listed resources: WFS zipped Shapefile, KML, PNG thumbnail, WMS and legend.
- Spatial reference: EPSG:4326.
- Catalog extent: approximately 61.544–75.318°E, 24.123–36.825°N.
- Dataset record publication date: 2018-05-08.
- Catalog says frequency of update is continual / near-real-time.
- Catalog access constraints quote ODbL/OSM attribution and share-alike terms.
- The catalog's separate `licence` field is empty and `isopen` is false; resolve this apparent metadata inconsistency with WFP before commercial adoption.

## Relevance to Karachi and Orangi

These two layers may be particularly useful because the main-roads dataset deliberately excludes streets/pathways, while the streets/pathways dataset excludes main roads. They should therefore be treated as complementary layers and checked for gaps, overlaps and connectivity before combining.

For Orangi Town, the streets/pathways layer may help identify the local street structure, but it is not proof of complete lane coverage. OSM-derived data can omit informal lanes, private access ways, recently changed streets and unmapped paths. Every local block will require visual and ground-truth validation where possible.

## License and provenance hold

The catalog text states that the source is OpenStreetMap and quotes ODbL obligations. However, the catalog metadata simultaneously shows no formal license value and marks the dataset as not open. We must not silently treat the access-constraints text as a definitive commercial grant from WFP.

Before production:
1. Confirm the current WFP GeoNode layer endpoints still serve data.
2. Obtain written clarification from WFP on the applicable license for these exported layers and whether its packaging/processing adds any terms beyond OSM ODbL.
3. Preserve OSM attribution and evaluate ODbL share-alike/database obligations with legal advice if necessary.
4. Compare the two layers against the current Geofabrik extract and local official road references.

## Technical inspection checklist

Once access and terms are confirmed:
- Retrieve the WFS layer metadata and inspect geometry type, schema, feature count, update timestamp and bounding box.
- Export only the Karachi study extent, not the entire Pakistan dataset, if the service supports a spatial filter.
- Keep main roads and streets/pathways as separate raw layers.
- Validate geometry, connectivity, duplicates, gaps and class tags.
- Inspect coverage specifically in Orangi Town, Mominabad, Baldia, SITE and the West–Keamari edge.
- Compare with the 2017 World Bank / ESA EO4SD Karachi transport network.
- Record retrieval timestamp and SHA-256 for every downloaded artifact.
- Do not infer lane count, surface condition, road width or present-day traffic from an OSM classification unless those attributes are explicitly present and independently validated.

## Decision

**Advance as a high-priority candidate for the road acquisition stage, but not yet production-approved.** The two-layer design is promising for both major corridors and local streets. The catalog's licensing inconsistency must be resolved, and the actual layer contents and current coverage must be inspected before use.

## Sources
- WFP / AmeriGEOSS Pakistan main roads catalog: https://data.amerigeoss.org/en/dataset/pakistan-road-network-main-roads
- WFP / AmeriGEOSS Pakistan streets and pathways catalog: https://data.amerigeoss.org/dataset/pakistan-streets-and-pathways
- WFP GeoNode documentation referenced by both catalogs: https://geonode.wfp.org/documents/6823/download
- OpenStreetMap copyright and ODbL: https://www.openstreetmap.org/copyright


## Additional WFP ArcGIS road-service lead — inspected 2026-12-08

A second WFP-hosted service was discovered in the WFP Geospatial Atlas:

- Service: https://atlas.geospatial.wfp.org/server/rest/services/Hosted/glc_PAK_trs_roads_major_b_service/FeatureServer
- Layer: `glc_PAK_trs_roads_major_b` (layer 0)
- Geometry: polyline; service/layer spatial reference WKID 102100 (Web Mercator / EPSG:3857).
- The layer schema includes OSM identifiers and road names, road class, one-way, surface, bridge/tunnel, lane count, road width, speed limits, and several operational/access attributes.
- It also exposes fields for data sensitivity (`datasens`), data-sharing policy (`datasharepolid`), information reliability, current physical status, vehicle passability and restrictions. This makes it inappropriate to treat as an ordinary public road basemap without explicit clearance.
- The service's Copyright Text is blank. The service metadata does not itself establish a license or permission for commercial game use.

**Handling decision:** do not query feature records, export geometry or use operational/access attributes at this stage. Request WFP confirmation of the layer's intended audience, applicable sharing policy, permitted public/commercial uses, and whether a generalized non-sensitive road geometry extract can be provided. If WFP approves a public extract, use only fields necessary for cartographic/game-road classification and exclude sensitive operational status, access restrictions, reliability and logistics attributes unless explicitly authorized.

This is a potentially richer road-classification source than the two OSM catalog layers, but its sensitivity and sharing-policy fields mean it stays on hold pending written authorization.

## Service access test — 2026-12-08

- The WFP GeoNode documentation URL and WFS/WMS capabilities endpoints could not be retrieved in the current inspection environment. The catalog records do list WFS zipped Shapefile and KML resources, but no live Karachi-filtered export was completed.
- The World Bank / ESA Karachi Feature Service REST metadata endpoint likewise could not be retrieved through the current web inspection route. The World Bank catalog still confirms that the 2017 network/node products and Feature Service exist and that the catalog license is CC BY 4.0; actual service schema and geometry remain uninspected.
- No WFP or World Bank geometry has been downloaded, queried or committed. The next data operation must be a controlled Karachi-only export after service access and reuse terms are resolved.
