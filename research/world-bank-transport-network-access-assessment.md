# World Bank / ESA EO4SD-Urban Karachi Transport Network — Access & Suitability Review

**Review date:** 2026-12-08  
**Status:** High-priority licensed candidate for road-network comparison; archive/schema inspection still required.

## Dataset identity

- Catalog: https://datacatalog.worldbank.org/search/dataset/0040792/karachi-pakistan-transport-network-esa-eo4sd-urban
- Publisher/catalogue: World Bank Group, ESA EO4SD-Urban Karachi product.
- Product date: 2017 transport network.
- Catalog metadata last updated: 2023-01-19.
- Geographic granularity: city/metropolitan.
- Access classification: Public.
- Stated dataset license: Creative Commons Attribution 4.0 (CC BY 4.0).
- Catalog contact: data@worldbank.org.

The catalog describes spatial transport-network and node information, including typology, initially identified from OpenStreetMap and updated through interpretation of very-high-resolution satellite imagery.

## Available resources listed by the catalog

- Karachi transport network Feature Service.
- Karachi transport network 2017 map ZIP (catalog size approximately 1.4 MB).
- Karachi transport nodes 2017 map ZIP (catalog size approximately 362.6 KB).
- EO4SD-Urban Karachi Operations Report (PDF, approximately 7.7 MB).

Catalog resource page:
https://datacatalog.worldbank.org/search/dataset/0040792/karachi-pakistan-transport-network-esa-eo4sd-urban

Direct resource links previously listed in project research:
- Network ZIP: https://datacatalogfiles.worldbank.org/ddh-published/0040792/1/DR0050924/eo4sd_karachi_transport_2017_.zip
- Nodes ZIP: https://datacatalogfiles.worldbank.org/ddh-published/0040792/1/DR0050923/eo4sd_karachi_node_2017.zip

These archive contents have **not** yet been downloaded or inspected. Do not assume field names, geometry types, CRS, completeness or positional accuracy until the metadata and files are checked.

## Potential value to the game map

This is a promising independent road-network reference because it was not simply a raw OSM export: the catalog says OSM and other ancillary data were updated through VHR imagery interpretation. It may provide a useful 2017 snapshot of major road corridors, road nodes and road typology for comparison against current OSM and official planning references.

The project should test it for:
- Coverage of the agreed Karachi study boundary, including Orangi Town and peripheral districts.
- Road class definitions and whether local/access streets are included consistently.
- Connectivity at junctions, bridges, underpasses and divided carriageways.
- Geometry validity, dangling segments, duplicate segments and topology.
- CRS, positional accuracy and source-image vintage.
- Whether nodes represent intersections, network endpoints or another classification.
- Temporal changes since 2017, which will be substantial in some areas.

A 2017 road network is not a current road inventory and must not be presented as one. Use it as a historical/independent reference layer and selectively compare it with newer OSM and official sources.

## Licensing and copyright caution

The World Bank catalog explicitly marks the dataset Public and CC BY 4.0. If the actual data resources and metadata carry the same license, CC BY 4.0 generally permits commercial reuse and adaptation with appropriate attribution and notices. Preserve the catalog citation, license URL, dataset title, version/date and any supplied attribution statement.

However, distinguish the data from associated report pages and map illustrations. A World Bank publication search result includes a map note stating “Further permission required for reuse”; the EO4SD operations report also contains GAF AG copyright language restricting reuse of report templates/pages. Do not copy report figures, screenshots, map artwork or report text into the game. The CC BY 4.0 dataset license does not automatically relicense separately copyrighted report graphics or third-party content.

If any resource-specific metadata, embedded notices or source terms conflict with the catalog summary, pause and seek clarification from data@worldbank.org before production use.

## Acquisition and inspection procedure

1. Download only the two named Karachi transport network/node data archives from the World Bank catalog or their direct catalog-listed resources.
2. Keep the original ZIP files untouched in the raw-source area; record retrieval date and SHA-256 checksums.
3. Inspect archive contents and all metadata sidecars before loading.
4. Record geometry type, CRS, feature counts, fields, date, source lineage, license notices and coverage.
5. Load a working copy into QGIS/GeoPackage; preserve original data separately.
6. Clip only a derivative to the approved Karachi study extent; never overwrite the raw source.
7. Compare the network to current OSM and official road hierarchy references, recording omissions and conflicts.
8. Do not let this dataset define the canonical road network without local validation.

## Decision

**Advance to archive inspection.** This is a stronger candidate for transport-network cross-checking than undocumented third-party ArcGIS layers because the World Bank catalog supplies a named dataset, product date and CC BY 4.0 license. It is not yet approved as the current or complete Karachi street network, and no data has been imported into the project.

## References

- World Bank dataset catalog: https://datacatalog.worldbank.org/search/dataset/0040792/karachi-pakistan-transport-network-esa-eo4sd-urban
- World Bank EO4SD-Urban Karachi Operations Report (catalog resource).
- World Bank publication map reuse caution: https://documents1.worldbank.org/curated/en/455711581495504073/pdf/The-Hidden-Wealth-of-Cities-Creating-Financing-and-Managing-Public-Spaces.pdf#page=150


## Direct catalog resources and access test — 2026-12-08

The World Bank catalog exposes the following direct resources:

- Feature Service: https://geowb.worldbank.org/hosting/rest/services/Hosted/updated_584141/FeatureServer
- Network ZIP: https://datacatalogfiles.worldbank.org/ddh-published/0040792/1/DR0050924/eo4sd_karachi_transport_2017_.zip
- Nodes ZIP: https://datacatalogfiles.worldbank.org/ddh-published/0040792/1/DR0050923/eo4sd_karachi_node_2017.zip

The catalog page was opened and its resource links followed. The Feature Service endpoint and ZIP binary resources returned access errors in the current research environment. This is an access-path limitation, not evidence that the resources are unavailable to ordinary users. No archive was acquired or inspected.

The catalog confirms both ZIP resources were last updated 2020-01-14, and the network ZIP is approximately 1.4 MB while the nodes ZIP is approximately 362.6 KB. The catalog's overall metadata was last updated 2023-01-19. The source remains a 2017 historical product; do not describe it as current.

**Next technical attempt:** access the Feature Service through a normal browser or QGIS using the exact service URL, or download the catalog-listed ZIPs manually. Record file checksums and inspect the archive sidecars before any import.
