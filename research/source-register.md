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
