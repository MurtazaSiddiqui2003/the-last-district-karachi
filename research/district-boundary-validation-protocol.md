# Karachi District Boundary Validation Protocol — v0.1

**Project:** The Last District: Karachi  
**Milestone:** Master Geographic Map v0.1  
**Created:** 2026-12-08  
**Status:** Protocol defined; no candidate geometry imported or approved.

## Purpose

Define a repeatable, evidence-led procedure for evaluating candidate Karachi district polygons without confusing a visually plausible map with an authoritative boundary. This protocol applies to official, census, OSM, ArcGIS-hosted and research datasets.

## Non-negotiable rules

1. **Rights before ingestion.** Do not download, export, copy, transform, trace, redistribute or incorporate a candidate dataset into the project until its source, terms and intended commercial-game use have been reviewed. Public visibility is not a licence.
2. **No household or personal data.** Exclude household points, household records, property ownership, CNIC-linked records, private parcel records and any other personal or sensitive datasets. If a multi-layer service contains such layers, inspect only the independently identified public boundary layer and do not query unrelated layers.
3. **No false authority.** A third-party polygon, census boundary or OSM relation is a comparison candidate unless its authority, effective date and legal status are established.
4. **No tracing from map images.** Cartographic PDFs and web maps may support visual cross-checks only where reuse rights permit; they are not a substitute for licensed vector geometry.
5. **Preserve source vintages.** Never silently merge or overwrite boundaries from different years or administrative definitions.
6. **Keep game edits separate.** Canonical source geometry, validated derivatives, and intentionally altered game-world geometry must be stored as separate layers with explicit lineage.

## Intake checklist — one record per candidate

Record before any geometry acquisition:

- Candidate ID and dataset title
- Publisher, responsible office and contact
- Source URL and discovery date
- Dataset publication/effective date and last-edit timestamp (including timezone if known)
- Administrative level and definition
- Coverage and exclusions
- Format, geometry type and feature count (only after authorized inspection)
- CRS/EPSG and datum
- Scale, positional accuracy and generalization
- Attribute definitions and district codes
- Licence / written permission, attribution and redistribution obligations
- Privacy/security classification
- Intended use decision: reject / research reference / comparison / approved for canonical use
- Reviewer, decision date and evidence

**Hard stop:** if publisher/provenance, rights, or permitted commercial use is unknown, mark HOLD — METADATA/RIGHTS UNRESOLVED. Do not acquire geometry merely to see whether it looks right.

## Administrative reference checklist

Use the current Commissioner Office Karachi inventory as the naming/structure cross-check, not as polygon geometry:

- Karachi Central
- Karachi East
- Karachi South
- Karachi West
- Keamari
- Korangi
- Malir

The published inventory identifies 31 subdivisions. In particular:
- Karachi West: Mango Pir, Mominabad, Orangi Town
- Keamari: Baldia, Harbor, Maripur, SITE

Reference: https://commissionerkarachi.gos.pk/area-maps

Keep historical census and planning vintages separate. PBS explains that administrative boundaries may change between censuses and are frozen for census operations. Some other official portals use grouped or older Karachi-West/Keamari reporting geography; those are not interchangeable with the current seven-district inventory.

## Spatial QA workflow — only after rights approval

### 1. Preserve originals

- Store each authorized original unchanged in a read-only raw/ area.
- Record checksum, retrieval timestamp, source URL, licence file/permission, and all sidecar files.
- Never overwrite raw source files.
- Preserve native CRS and original attribute names.

### 2. Normalize working copies

- Create a derivative in a documented working GeoPackage.
- Reproject only a copy; retain the source CRS and transformation details.
- Select a suitable local projected CRS only after confirming the authoritative local geodetic guidance. Do not assume Web Mercator is appropriate for area or distance calculations.
- Normalize district-name aliases in a separate field; never discard original names.

### 3. Structural checks

For each candidate:
- Confirm expected feature count and district identities.
- Check null/duplicate names and duplicate feature IDs.
- Validate polygon geometry and ring closure.
- Identify multipart features, holes, self-intersections and invalid rings.
- Check geometry extents, empty geometries and unexpected slivers.
- Record any repairs as a derivative operation; never silently repair raw data.

### 4. Topology checks

- Test for gaps and overlaps between district polygons.
- Check whether shared boundaries are coincident rather than merely close.
- Identify overlaps, gaps, detached islands, maritime extents and peripheral enclaves.
- Separate land area from water/maritime extent where the source supports that distinction.
- Do not assume that district polygons must form a perfectly exhaustive city land mask; record legitimate exclusions and cantonment/port treatment.

### 5. Attribute and area checks

- Compare district names and subdivision assignments against the current Commissioner Office inventory.
- Calculate area only in an appropriate projected CRS or with a documented geodesic method.
- Compare totals with published administrative figures only after confirming that both use the same definition (land vs. total area, water inclusion, vintage and boundary extent).
- Treat discrepancies as investigation flags, not proof that one source is wrong.

### 6. Priority West–Keamari review

This shared edge is a priority because the current official inventory treats Karachi West and Keamari as separate districts, while some historical/third-party sources group or split them differently.

Check:
- The full shared boundary for gaps, overlaps and accidental duplicate segments.
- Whether Orangi Town and Mominabad remain assigned to Karachi West in the relevant subdivision reference.
- Whether Baldia, Harbor, Maripur and SITE remain assigned to Keamari.
- Coastal/harbour and cantonment treatment at the western edge.
- Whether each candidate's effective date is compatible with the administrative inventory being tested.

Do not infer the exact line from subdivision names or a small-scale PDF.

### 7. Visual QA

- Compare candidates side by side at division scale, district scale and selected boundary junctions.
- Use official maps only as visual references where their terms allow.
- Record screenshots or map layouts with source labels, dates, CRS and scale.
- Do not digitize or trace restricted map imagery.

## Required outputs

A candidate is not eligible for canonical approval until the following exist:

1. Completed source/rights intake record.
2. Original dataset and checksum, acquired under approved terms.
3. Reproducible processing log.
4. Geometry validity report.
5. Inter-district topology report.
6. District area comparison table with measurement method.
7. West–Keamari boundary review.
8. Visual comparison layouts.
9. Written decision explaining selected source, limitations and unresolved uncertainty.

## Current candidate status

| Candidate | Current role | Gate |
|---|---|---|
| Commissioner Office Karachi Area & Maps | Current administrative names/subdivision inventory | Reference only; no downloadable polygon found |
| PBS GIS / Census 2023 | Official census/admin cross-check and potential request route | Request/terms/effective date unresolved |
| Karachi OSM seven-district snapshot (2026-08-13) | Karachi-specific comparison candidate | ODbL review and geometry QA pending |
| Karachi ArcGIS FeatureServer layer 2 | Seven-category polygon comparison lead | Publisher/provenance/licence/effective date unresolved |
| OCHA/WFP Pakistan admin boundaries (2022) | Historical independent comparison candidate | Licence metadata conflict/unresolved; vintage predates later changes |
| KWSSIP/KW&SC/NESPAK district map (Oct 2023) | Broad cartographic cross-check | Not vector geometry; reuse terms unresolved |

## Current decision

**No candidate is approved as canonical district geometry.** No production district polygon has been acquired, traced, transformed or committed by this protocol. Checkpoint A remains open.

## Source references

- Commissioner Office Karachi: https://commissionerkarachi.gos.pk/area-maps
- PBS GIS: https://www.pbs.gov.pk/gis/
- OSM Karachi snapshot provenance: https://github.com/huzaifaasim017/understandkarachi/blob/main/public/data/README.md
- Karachi ArcGIS service: https://services3.arcgis.com/iuNbZYJOrAYBrPyC/ArcGIS/rest/services/Karachi_Map_WFL1/FeatureServer
- OCHA/WFP Pakistan admin boundaries: https://data.humdata.org/dataset/cod-ab-pak
- KWSSIP drawing set: https://www.kwssip.gos.pk/wp-content/uploads/2024/02/Pkg-2A-Vol-3-Drawings.pdf
- Sindh P&D GIS vintage caveat: https://pnd.gos.pk/gis-map
