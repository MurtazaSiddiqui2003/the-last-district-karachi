# WFP Road Data Clarification Request — The Last District: Karachi

**Status:** Draft only — not sent  
**Suggested contact:** francesco.stompanato@wfp.org (listed in WFP GeoNode catalog metadata; verify current role/contact before sending)  
**Project:** The Last District: Karachi — commercial PC video game in development by Eizora Interactive

## Subject

Request for Karachi-only road GIS extract and commercial reuse clarification — The Last District: Karachi

## Draft email

Dear WFP Geospatial Team,

I am developing *The Last District: Karachi*, a PC video game set in a geographically grounded representation of Karachi. We are evaluating public geospatial datasets to build an accurate, non-sensitive road-network baseline for the game's environment.

I found the WFP Pakistan road datasets published through GeoNode:

- Pakistan Road Network (main roads): `geonode:pak_trs_roads_osm`
- Pakistan streets and pathways: `geonode:pak_trs_streets_osm`

I also found the WFP Geospatial Atlas Pakistan major-roads service:

- `glc_PAK_trs_roads_major_b`
- https://atlas.geospatial.wfp.org/server/rest/services/Hosted/glc_PAK_trs_roads_major_b_service/FeatureServer/0

Could you please clarify:

1. What license and reuse terms currently apply to each of these three layers?
2. Does the ODbL wording in the GeoNode catalog apply to the two GeoNode exports in full, and are there any additional WFP terms or restrictions?
3. Is use in a commercial video game, including modification, simplification, conversion to a 3D environment, and distribution to players internationally, permitted?
4. What attribution wording is required, and are there share-alike, source-database publication, or derivative-database obligations we must meet?
5. For the WFP Geospatial Atlas road layer, what do the data-sensitivity and data-sharing-policy fields mean for public reuse? Is there an approved, generalized, non-sensitive road geometry export suitable for a commercial cartographic/game-development purpose?
6. Is a Karachi-only extract available in GeoPackage, GeoJSON or Shapefile format, together with metadata describing the source date, update date, CRS, schema and positional accuracy?

For the game, we are interested only in generalized road geometry and ordinary cartographic attributes needed to represent the road network (for example, road class, mapped name, one-way status and, if explicitly cleared, basic surface/bridge/tunnel classification).

We do **not** need or request household, personal, property-ownership, security, humanitarian-site, access-control, operational passability, logistics, route-restriction, reliability or other sensitive information. We will not query or use such fields unless WFP explicitly confirms that a particular field is approved for this purpose.

We would be grateful for written confirmation of the applicable license and any conditions before we download or integrate the data.

Thank you for your time and for making geospatial resources available.

Kind regards,

The Last District: Karachi  
Eizora Interactive

## Scope and handling notes

- This request is not permission to use the data; written confirmation is required.
- Do not query/export the WFP ArcGIS feature records until the sharing policy and sensitivity classification are clarified.
- Do not combine the two GeoNode layers without checking overlap and duplicate features.
- If permission is granted, download only the Karachi study extent and only approved fields.
- Keep raw source data immutable; record retrieval date, source metadata, CRS and SHA-256.
- Have the final license implications reviewed before distributing any derived database or game content.
