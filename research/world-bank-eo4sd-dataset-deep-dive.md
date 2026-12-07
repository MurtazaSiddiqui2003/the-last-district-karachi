# World Bank EO4SD-Urban Karachi Dataset Deep Dive

**Assessment date:** 2026-12-08  
**Project:** The Last District: Karachi  
**Status:** Candidate datasets identified; archives not yet inspected or imported.

## Purpose

Record the World Bank / ESA EO4SD-Urban Karachi transport and land-use datasets as potentially useful historical reference layers. These are not current authoritative basemaps and must not be treated as ground truth for the 2026 game world.

## 1. Transport network and nodes (2017)

**Catalog:** https://datacatalog.worldbank.org/search/dataset/0040792/karachi-pakistan-transport-network-esa-eo4sd-urban

The World Bank catalog describes spatially explicit transport-network and node information for Karachi. Its source methodology combines OpenStreetMap identification with interpretation of very-high-resolution satellite imagery. The catalog says the classification detail depends on input sources.

Catalog-listed resources:
- Transport network 2017 ZIP: https://datacatalogfiles.worldbank.org/ddh-published/0040792/1/DR0050924/eo4sd_karachi_transport_2017_.zip
- Transport network nodes 2017 ZIP: https://datacatalogfiles.worldbank.org/ddh-published/0040792/1/DR0050923/eo4sd_karachi_node_2017.zip
- Feature service: https://geowb.worldbank.org/hosting/rest/services/Hosted/updated_584141/FeatureServer
- Operations report: linked from the catalog page.

**Catalog licensing/access:** Public; Creative Commons Attribution 4.0 (CC BY 4.0). Contact listed: data@worldbank.org.

**Known limitations / unresolved checks:**
- Data vintage is 2017; it cannot represent current road construction, closures, realignments or new infrastructure without validation.
- The catalog says source identification relied on OSM and VHR imagery interpretation; inspect archive metadata for exact lineage, classification definitions and any upstream attribution obligations.
- Inspect ZIP contents, metadata sidecars, geometry types, coordinate reference system, field schema, feature counts, spatial extent, positional accuracy and topology before use.
- Confirm the Feature Service's current availability and service metadata; a failed browser opening is not proof the service is offline.
- Do not merge into the canonical road network until inspected and compared with independent/current sources.

**Provisional assessment:** Strong candidate for a historical road hierarchy / network comparison layer, subject to archive inspection and attribution review. Not a current authoritative road source.

## 2. Land Use / Land Cover (2005 and 2017)

**Catalog:** https://datacatalog.worldbank.org/search/dataset/0041102/karachi-pakistan-land-use-land-cover-esa-eo4sd-urban

The World Bank catalog describes spatial land-use / land-cover information for 2005 and 2017. It reports Level-3 detail in core urban areas covered by very-high-resolution imagery and Level-1 information in peri-urban areas covered by lower-resolution imagery.

Catalog-listed resources include:
- 2005 peri-urban ZIP: https://datacatalogfiles.worldbank.org/ddh-published/0041102/1/DR0051283/eo4sd_karachi_lulchr_2005.zip
- 2017 peri-urban ZIP: https://datacatalogfiles.worldbank.org/ddh-published/0041102/1/DR0051284/eo4sd_karachi_lulchr_2017.zip
- 2017 core-urban ZIP: https://datacatalogfiles.worldbank.org/ddh-published/0041102/1/DR0051286/eo4sd_karachi_lulcvhr_2017.zip
- 2005 core-urban ZIP: https://datacatalogfiles.worldbank.org/ddh-published/0041102/1/DR0051285/eo4sd_karachi_lulcvhr_2005.zip
- Multiple feature-service resources are listed on the catalog page.

**Catalog licensing/access:** Public; Creative Commons Attribution 4.0 (CC BY 4.0). Contact listed: data@worldbank.org.

**Known limitations / unresolved checks:**
- The newest listed mapping epoch is 2017; it is historical, not a current land-use register.
- Classification granularity differs between core urban and peri-urban coverage. Do not compare class detail as if uniform.
- Inspect archive metadata, class legend, geometry types, CRS, feature counts, coverage gaps, positional accuracy and source lineage.
- The source imagery and interpretation methodology should be understood before using classes to guide building density or neighborhood appearance.
- Land-use labels are contextual reference only; do not infer resident characteristics, legality, crime or social status from them.

**Provisional assessment:** Useful for broad historical urban morphology and land-use change context, after schema and coverage inspection. Not a substitute for current field validation or licensed current planning data.

## 3. Microsoft Global ML Building Footprints — coverage verification pending

**Project repository:** https://github.com/microsoft/GlobalMLBuildingFootprints  
**License stated by Microsoft:** CDLA Permissive 2.0.

Microsoft describes global building-footprint polygons derived from imagery. The repository's release history records a Pakistan contribution of approximately 14 million footprint edits on 2023-10-02, derived from Maxar and Vexcel imagery dated 2018–2023. This country-level total does **not** prove coverage or quality in Karachi, Orangi Town or any particular neighborhood.

Current repository documentation also describes the global dataset index and country/quadkey partitioning. The dataset index must be inspected to verify Pakistan tiles intersecting the Karachi study extent before any download or use. Local completeness, positional accuracy, building omissions, false positives and imagery dates remain unknown.

**Next checks:**
1. Inspect the current official dataset-links.csv index.
2. Identify Pakistan tiles intersecting the Karachi study extent.
3. Verify whether Karachi and Orangi are actually represented and identify each tile's release vintage.
4. Only then download a minimal sample for visual and GIS quality inspection.
5. Keep footprints as a separate candidate layer until comparison with local evidence and other licensed sources.

**Provisional assessment:** Promising licensed building-footprint candidate, but Karachi coverage is not yet verified. No acquisition or import approved at this stage.

## 4. Acquisition and production gates

Before any of these candidates enter the canonical GIS project:
- Preserve source files unchanged in a raw-data area and record retrieval date, exact URL, file size and SHA-256 checksum.
- Retain the catalog page, license text, metadata and attribution statement with the dataset.
- Inspect archive contents and metadata before processing.
- Record native CRS; do not reproject until the project CRS decision is documented.
- Keep source geometry separate from cleaned derivatives and game-world edits.
- Compare historical layers with current authoritative sources and field knowledge.
- Do not use consumer map tiles or screenshots as tracing sources.
- Do not use restricted or non-commercial datasets in the commercial game without written permission.
- Remote-sensing regulatory questions identified elsewhere in this repository remain separate compliance gates; this assessment does not authorize imagery acquisition.

## 5. Immediate next actions

1. Obtain and inspect the World Bank transport ZIPs and metadata; verify CRS, schema, coverage and OSM lineage.
2. Obtain and inspect the World Bank LULC ZIPs and metadata; verify the differing core/peri-urban classifications and extent.
3. Inspect Microsoft's official tile index and confirm Karachi/Orangi coverage before sampling.
4. Continue pursuing official current district/subdivision boundaries and written reuse terms through the already-sent SMPA and SCDA requests and the PBS/BOR research leads.
5. Keep the Checkpoint A hold: no detailed neighborhood blockout until the study extent, district-boundary source, license, CRS and acquisition workflow are established.

## Source links

- World Bank transport catalog: https://datacatalog.worldbank.org/search/dataset/0040792/karachi-pakistan-transport-network-esa-eo4sd-urban
- World Bank LULC catalog: https://datacatalog.worldbank.org/search/dataset/0041102/karachi-pakistan-land-use-land-cover-esa-eo4sd-urban
- Microsoft Global ML Building Footprints: https://github.com/microsoft/GlobalMLBuildingFootprints
- CDLA Permissive 2.0: https://cdla.dev/permissive-2-0/

## 6. Link verification and acquisition attempt (2026-12-08)

The World Bank catalog pages were reopened and the resource links were followed to verify their exact target URLs. The catalog currently lists the transport ZIP as 1.4 MB and the nodes ZIP as 362.6 KB; the land-use ZIPs are listed as 8.7 MB (2005 peri-urban), 7.4 MB (2017 peri-urban), and 3.9 MB each for 2005 and 2017 core-urban. Catalog metadata was last updated 2023-01-19, while the resource records show 2020-01-14 update dates. The catalog explicitly marks both datasets Public and CC BY 4.0.

**Important correction:** The resource links previously transcribed in this document had incorrect resource identifiers for several ZIPs. They have now been corrected to match the actual links on the catalog pages. The nodes resource is `DR0050923/eo4sd_karachi_node_2017.zip`; the peri-urban LULC resources are `DR0051283/eo4sd_karachi_lulchr_2005.zip` and `DR0051284/eo4sd_karachi_lulchr_2017.zip`; the 2005 core-urban resource is `DR0051285/eo4sd_karachi_lulcvhr_2005.zip`.

The archive URLs and Microsoft Azure CSV index were attempted through the available download/runtime access in this session, but the downloads failed before any bytes were retrieved. Therefore **no archive has been inspected, no CRS/schema/geometry claims are made, and no GIS data has been imported**. This is an access limitation, not evidence that the datasets or services are offline. The World Bank Feature Service and operations-report links also could not be opened by the available browser fetch. Retry through an ordinary browser or a GIS client when direct download access is available; preserve checksums and metadata on successful acquisition.

Microsoft's current repository README states that the global building-footprint index was updated 2026-11-12, covers 30,108 tiles across 225 regions, and that the data is distributed under CDLA Permissive 2.0. The README also says the Pakistan 2023-10-02 update added approximately 14 million footprints from imagery dated 2018–2023. This remains country-wide information only; Karachi and Orangi coverage must be verified against the actual index before any tile is selected.
