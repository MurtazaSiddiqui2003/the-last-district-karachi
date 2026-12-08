# Orangi Boundary Intake & Acceptance Protocol — v0.1

**Project:** The Last District: Karachi  
**Status:** Working protocol; no boundary geometry accepted yet  
**Scope:** Orangi Town civil subdivision, TMC Orangi jurisdiction, and the separately defined first playable-area footprint.

## 1. Keep three geometries separate

| Geometry ID | Meaning | Authority / evidence required | Game use |
|---|---|---|---|
| ORG-CIVIL | Orangi Town civil subdivision | Current Commissioner / DC administrative record and supporting notification | Administrative reference |
| ORG-TMC | TMC Orangi municipal jurisdiction | Current Local Government / TMC record and UC delimitation notification | Municipal reference |
| ORG-PLAY | First playable-area boundary | Project design decision, constrained by verified streets and real geography | World-production boundary |

No geometry may silently substitute for another. ORG-PLAY is a game-design boundary, not a claim about legal jurisdiction.

## 2. Required delivery package

For every received boundary layer, preserve:

- Original file exactly as received.
- Sender/issuing office, receipt date and correspondence reference.
- Layer title, description and administrative definition.
- Effective date and legal notification / gazette reference.
- CRS authority code and datum; do not infer CRS from coordinate magnitudes alone.
- Scale, positional accuracy, digitization method and known limitations.
- Attribute dictionary and feature count.
- Written license/permission covering commercial game use, modification/generalization, in-game display and distribution in compiled game assets.
- Any attribution, disclaimer, approval or fee conditions.

Preferred formats: GeoPackage, GeoJSON or Shapefile with all sidecar files. A PDF/map image is useful for visual cross-checking but is not a replacement for georeferenced geometry.

## 3. Technical acceptance checks

Run each source independently before comparison:

1. Confirm file integrity and that all expected components are present.
2. Read CRS from embedded metadata; record it verbatim.
3. Reproject a working copy to a suitable local metric CRS for Karachi; retain original coordinates unchanged.
4. Check geometry type, feature count, null/empty geometries and validity.
5. Record multipart features, holes, overlaps, gaps and duplicate features.
6. Check whether polygons are clipped at coastlines, district edges or map-sheet edges.
7. Calculate area only after CRS and geometry validity are confirmed; compare with published area as a diagnostic, not as proof.
8. Compare civil subdivision and TMC layers without assuming they should coincide.
9. Compare with dated official maps and independent sources only as QA references; record disagreements instead of silently editing them.
10. Keep all repairs, snapping, simplification and clipping in a separate derivative with a reproducible log.

## 4. Spatial relationship checks

- Determine whether ORG-CIVIL lies within the currently recognized Karachi West district geometry supplied by an authoritative source.
- Determine how ORG-TMC intersects ORG-CIVIL and neighbouring TMC jurisdictions.
- Identify Union Committee boundaries and labels only where supported by the current legal schedule.
- Overlay the 2017 World Bank / ESA road network after CRS transformation; report roads inside, outside and crossing each candidate boundary.
- Do not interpret the 2017 dataset's coverage edge as an administrative boundary.
- Do not treat road presence/absence as proof that a locality belongs to or falls outside Orangi.

## 5. First playable-area design

Only after the administrative layers are understood:

- Choose a contiguous playable footprint based on real street connectivity, recognizable neighbourhood structure, terrain/drainage constraints and production scope.
- Record why the footprint was selected and which verified roads/localities anchor its edges.
- Label it ORG-PLAY, with version/date and an explicit statement that it is a fictionalized gameplay extent.
- Preserve the full administrative polygons outside the playable footprint as reference context; do not redraw them to fit the game map.

## 6. Acceptance status

Use exactly one status per layer:

- **UNVERIFIED** — source or geometry not yet received/inspected.
- **RECEIVED — METADATA INCOMPLETE** — file received but required provenance/CRS/rights are missing.
- **TECHNICALLY REVIEWED** — geometry checks completed, but authority or reuse rights may remain unresolved.
- **REFERENCE APPROVED** — provenance and technical quality sufficient for non-production reference.
- **PRODUCTION APPROVED** — authority, geometry, license/permission and derivative workflow all documented.

A layer cannot become PRODUCTION APPROVED on visual plausibility alone.

## 7. Current status (2026-12-08)

| Layer | Status | Blocker |
|---|---|---|
| ORG-CIVIL | UNVERIFIED | Official georeferenced polygon and current supporting record not received |
| ORG-TMC | UNVERIFIED | Current TMC/UC geometry, legal schedule and status not confirmed |
| ORG-PLAY | NOT DEFINED | Must follow boundary and street-network review |

The Orangi GIS request is drafted but has not been sent. No Orangi polygon has been created or approved.

## 8. Related project records

- [Orangi Town boundary provenance assessment](orangi-town-boundary-assessment.md)
- [Orangi Town GIS data request draft](orangi-town-gis-data-request-draft.md)
- [World Bank / ESA 2017 transport first inspection](world-bank-transport-2017-first-inspection.md)
- [World Bank / ESA 2017 transport topology audit](world-bank-transport-2017-topology-audit.md)
- [World Bank / ESA 2017 transport crossing audit](world-bank-transport-2017-crossing-audit.md)
