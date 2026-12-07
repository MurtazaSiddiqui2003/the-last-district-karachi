# Karachi OSM District Relation History Review — v0.1

**Project:** The Last District: Karachi  
**Review date:** 2026-12-08  
**Status:** Source relations identified; historical version review not completed.

## Purpose

Trace the provenance and evolution of the seven OSM relations used by the Karachi-specific district GeoJSON snapshot. This is a provenance exercise, not approval to use OSM-derived geometry in the commercial game.

## Snapshot provenance already established

The public understandkarachi data README says its karachi-districts.geojson was built from seven OpenStreetMap relations using an Overpass query, then stitched into local polygons. The README records a last-reviewed date of 2026-08-13, identifies OSM contributors as the source, and states ODbL licensing. It also warns that the shapes are for orientation and may include broad maritime or peripheral administrative extents.

Source: https://github.com/huzaifaasim017/understandkarachi/blob/main/public/data/README.md

## Seven source relations

| District label used in snapshot | OSM relation | History URL |
|---|---:|---|
| West / Orangi District | 16347667 | https://www.openstreetmap.org/relation/16347667/history |
| Central / Nazimabad District | 16349281 | https://www.openstreetmap.org/relation/16349281/history |
| East / Gulshan District | 16350242 | https://www.openstreetmap.org/relation/16350242/history |
| Korangi | 16350632 | https://www.openstreetmap.org/relation/16350632/history |
| South / Karachi District | 16350836 | https://www.openstreetmap.org/relation/16350836/history |
| Keamari | 16351022 | https://www.openstreetmap.org/relation/16351022/history |
| Malir | 16351916 | https://www.openstreetmap.org/relation/16351916/history |

## What this review was able to verify

- The snapshot README explicitly names all seven relation IDs and the Overpass extraction method.
- The README states that relation members were stitched into local polygons and that the snapshot builder aborts if an inner ring requires manual assignment.
- The README records that the source relations contained no inner rings at the time of extraction.
- The OSM relation history pages were identified, but could not be retrieved in this review environment. Therefore, relation creation dates, editor changes, boundary-tag history, and contributor notes have **not** been independently verified.
- Exact ArcGIS service item ownership and source attribution also remain unresolved. The layer metadata still has blank Description and Copyright Text fields; no licence or original publisher attribution has been established.

## Required next checks

For each relation, when the OSM history endpoint is accessible:

1. Record relation creation timestamp and initial tags.
2. Record all versions and timestamps, especially changes to boundary, admin_level, name, official_name, wikidata, type, and source.
3. Identify member-way additions/removals and role changes that alter the boundary.
4. Compare the latest relation version with the 2026-08-13 snapshot date.
5. Check whether the relation represents a current district, an older administrative unit, or a community-mapped approximation.
6. Preserve contributor attribution as required; do not infer legal authority from contributor count or recent edits.

Potential public endpoints:
- OSM relation history browser: https://www.openstreetmap.org/relation/{relation_id}/history
- OSM API relation history: https://api.openstreetmap.org/api/0.6/relation/{relation_id}/history
- OSM copyright/licensing: https://www.openstreetmap.org/copyright

Do not automate bulk extraction or reproduce OSM database content into the project until ODbL obligations and commercial distribution implications have been reviewed.

## Decision

The OSM snapshot remains a **comparison-only candidate**. This review does not validate the relation histories, geometry accuracy, current legal boundary status, or commercial reuse compliance. No geometry was downloaded or imported by this review.
