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
