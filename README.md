# The Last District: Karachi

**A project by Eizora Interactive**

An original, modern-day (2026), third-person open-world action / crime thriller set in a faithfully researched representation of Karachi, Pakistan.

## Current milestone

**Master Geographic Map v0.1 — Karachi**

Establish the city's real-world geographic foundation before designing missions, interiors, or gameplay spaces.

### Research principles
- Geographic fidelity before fictional adaptation.
- Every imported dataset must have a recorded source, retrieval date, license, coordinate reference system (CRS), and confidence level.
- Cross-check administrative boundaries; never treat a single web map as definitive.
- Keep source geography separate from game-world edits and gameplay compression.
- Do not invent roads, waterways, landmarks, or district boundaries.
- Respect intellectual property, data licenses, and attribution requirements.

## Repository layout

- `research/` — source register, reference notes, validation log.
- `geography/` — city extent, district boundaries, coastline, terrain, waterways.
- `roads/` — road hierarchy, major corridors, intersections, street network.
- `tools/` — scripts for data acquisition, validation, conversion, and exports.
- `documentation/` — world specifications, map decisions, production notes.

## Initial geographic scope

Karachi Division and its seven districts:
- Karachi Central
- Karachi East
- Karachi South
- Karachi West
- Keamari
- Korangi
- Malir

Administrative names and boundaries are research inputs and must be validated against dated authoritative records before being treated as final game data.

## Status

Repository initialized. Geographic research is underway. No production map geometry has been committed yet.

See:
- [Master Geographic Map v0.1](documentation/master-geographic-map-v0.1.md)
- [Geospatial source register](research/source-register.md)
