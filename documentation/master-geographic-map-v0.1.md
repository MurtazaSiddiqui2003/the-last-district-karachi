# Master Geographic Map v0.1 — Karachi

**Project:** The Last District: Karachi  
**Studio:** Eizora Interactive  
**World era:** Modern day (2026)  
**Status:** Research specification; not a finalized map.

## Objective

Build a defensible, source-backed geographic foundation for a faithful Karachi game world. This milestone describes the data we need and the order in which we will validate it. It does not claim that map geometry has already been downloaded or processed.

## Geographic layers

1. **Study boundary** — explicit game research extent, distinct from Karachi Division's administrative boundary.
2. **Administrative boundaries** — Karachi Division, seven districts, and relevant subdivision boundaries where reliable.
3. **Coastline and water** — Arabian Sea shoreline, harbour edges, creeks, rivers, seasonal/nullah channels, wetlands and water bodies.
4. **Terrain** — broad elevation, slopes, rocky outcrops and coastal plain.
5. **Transport skeleton** — motorways/highways, arterial roads, collector roads, local streets, rail corridors, bridges, underpasses and major junctions.
6. **Reference places** — ports, airport, markets, civic centres, parks, industrial areas and other major landmarks.
7. **Validation layer** — conflicting features, uncertain alignments, missing data and field-reference needs.

## District inventory

Use the seven-district administrative structure as the initial research index:
- Karachi Central
- Karachi East
- Karachi South
- Karachi West
- Keamari
- Korangi
- Malir

Do not assume that district names, subdivision assignments or polygons in different datasets are identical. Record source date and discrepancies.

## Data model

Every source dataset must record:
- Dataset title and publisher
- Original URL / download endpoint
- Retrieval date
- Dataset version or publication date
- License and attribution text
- CRS / EPSG identifier
- Geometry type and spatial resolution/scale
- Known omissions and limitations
- Confidence: high / medium / low
- Processing steps and derived-file lineage

## CRS strategy

Keep source data in its native CRS during archival. For analysis and metric measurements, choose an appropriate projected CRS for Karachi only after checking authoritative local geodetic guidance. Store the chosen CRS and transformation parameters in the project metadata. Do not silently mix degrees and metres.

## Source hierarchy

1. Official government boundary and survey data, where accessible and current.
2. Dated government/UN geospatial datasets with clear metadata.
3. OpenStreetMap for road and point-of-interest coverage, subject to ODbL obligations and independent validation.
4. Copernicus DEM GLO-30 for broad terrain context.
5. Satellite imagery and ground-level references for visual validation, respecting each provider's terms.

## Validation rules

- Compare district polygons from at least two independent sources.
- Check topological validity, gaps, overlaps and geometry simplification.
- Check road continuity, bridge/tunnel tagging, road hierarchy and obvious missing links.
- Compare coastline and water features against current imagery and authoritative references.
- Never use a 30 m elevation raster to infer building, curb or street-level height.
- Maintain an uncertainty log rather than silently choosing between conflicting sources.

## Game-world transformation

The researched GIS base is the canonical reference. Any playable-world changes—scale compression, blocked roads, fictional connectors, altered access, or fictional buildings—must be stored as a separate game-design layer with explicit notes. Preserve the source geography unchanged.

## First production checkpoint

**Checkpoint A:** confirm the city study extent, administrative district source(s), data licensing, CRS, and initial road/terrain acquisition workflow.

No detailed neighbourhood blockout should begin until Checkpoint A is documented.
