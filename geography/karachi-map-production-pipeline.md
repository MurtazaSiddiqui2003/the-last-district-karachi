# Karachi Map Production Pipeline

**Project:** The Last District: Karachi  
**Developer:** Eizora Interactive  
**Status:** Production plan — geography-first  
**Last updated:** 2026-12-08

## Purpose

Define a practical, solo-founder-friendly workflow for building the game's Karachi world from verifiable geographic data into a playable 3D environment. The workflow is designed to progress without requiring the developer's laptop to be available for every research and planning task.

The objective is not to copy every real-world detail immediately. It is to establish a trustworthy geographic foundation, then increase detail in controlled production layers.

## Non-negotiable principles

1. **Geographic truth before visual polish.** Do not make an attractive map by inventing streets, boundaries, or landmarks.
2. **Keep source geometry separate from game geometry.** Preserve original datasets and record every transformation.
3. **Record provenance and rights.** Every imported source needs a source URL, date/version, license or permission status, coverage, coordinate reference system, and known limitations.
4. **Do not mistake missing data for empty geography.** Incomplete coverage must be visibly marked as unknown.
5. **Separate administrative boundaries from playable-world boundaries.** A game-design boundary is not an official municipal or civil boundary.
6. **Build in playable increments.** Prioritize a convincing first neighbourhood over a superficially complete but empty city.
7. **Free-first workflow.** Avoid paid services, assets, APIs, and subscriptions unless their cost and necessity are discussed first.

## Geographic layers

Maintain these as separate datasets/layers:

- Districts and subdivisions — authoritative geometry where obtainable; otherwise clearly labelled reference-only.
- Civil and municipal jurisdictions — separate features, never merged by assumption.
- Roads — source centerlines, classified roads, verified connections, and game-ready road splines as distinct outputs.
- Rail and public transport — only where source coverage and current status can be verified.
- Water and drainage — coastline, rivers, nullahs, canals, and other relevant features with source provenance.
- Land use and built-up areas — contextual layers, not substitutes for parcel or building truth.
- Building footprints — source geometry with vintage and completeness caveats.
- Terrain and elevation — subject to the project's existing data-acquisition and compliance review.
- Named places and landmarks — verified names, locations, and permitted use.
- Playable-area design — a separate design layer defining what is included in each production milestone.

## Existing foundation

The project has inspected a World Bank / ESA Karachi transport dataset with a 2017 vintage:

- 29,622 road line features and 22,558 point features.
- Coordinate reference system: EPSG:32642 (WGS 84 / UTM zone 42N).
- Approximate geographic extent: 66.965297°E–67.252455°E, 24.749226°N–24.930582°N.
- The dataset is a limited urban footprint, not complete Karachi coverage.
- Road attributes such as maximum speed, one-way status, bridge, and tunnel are null in the inspected records.
- Topological crossing candidates require interpretation; geometric crossings must not automatically be treated as at-grade junctions.
- Treat this as a historical comparison/reference dataset, not a current authoritative routing graph.
- Preserve CC BY 4.0 attribution and dataset provenance.

Related inspection and audit documents:
- `research/world-bank-transport-2017-first-inspection.md`
- `research/world-bank-transport-2017-topology-audit.md`
- `research/world-bank-transport-2017-crossing-audit.md`

## Orangi Town: first neighbourhood track

Orangi is the intended first playable neighbourhood, but the project must distinguish three geometries:

1. **ORG-CIVIL** — civil subdivision boundary.
2. **ORG-TMC** — TMC Orangi municipal jurisdiction.
3. **ORG-PLAY** — first playable-area boundary, selected for production and gameplay.

The published area figure or a list of Union Committees is not sufficient to reconstruct a polygon. Do not infer boundaries from screenshots, area totals, legacy maps, or road coverage.

The Orangi GIS request remains a draft and must not be sent without explicit approval. Any received geometry must be checked for source authority, effective date, CRS, topology, accuracy, metadata, and commercial video-game reuse rights before production use.

Related documents:
- `research/orangi-town-boundary-assessment.md`
- `research/orangi-town-gis-data-request-draft.md`
- `geography/orangi-boundary-intake-and-acceptance-protocol.md`

## Production phases

### Phase 0 — Source control and evidence register

- Keep original downloads immutable under `raw-data/`.
- Maintain the source register.
- Record checksums, acquisition dates, licenses, coverage, CRS, and transformations.
- Never silently replace an older source with a newer one.

**Exit condition:** every source used in a production layer has a traceable record and known limitations.

### Phase 1 — Karachi geographic base

- Assemble verified district/subdivision references.
- Acquire and inspect suitable road, water, rail, and built-up datasets.
- Reproject working copies into a documented local metric CRS when appropriate.
- Create a citywide overview and coverage masks.
- Explicitly mark areas where reliable data is missing.

**Exit condition:** a reviewable geographic base with source coverage and uncertainty visible.

### Phase 2 — Road network reconstruction

- Preserve original road features.
- Normalize road classes only where the source definitions support it.
- Inspect short/duplicate/overlapping segments.
- Audit endpoint connections and crossing candidates.
- Confirm bridge/tunnel/grade separation using reliable evidence before connecting crossings.
- Build a separate cleaned network and record every repair.
- Generate game-ready road centerlines/splines only after QA.

**Exit condition:** a documented road graph suitable for a first playable-area prototype, not merely a visually connected line map.

### Phase 3 — Orangi first playable area

- Resolve or explicitly document the limitations of ORG-CIVIL and ORG-TMC.
- Select ORG-PLAY as a design decision, with a clear rationale.
- Validate local street geometry and connectivity against current evidence.
- Identify landmarks, community spaces, commercial streets, and important routes.
- Mark uncertain streets and buildings for later field/reference verification.

**Exit condition:** a bounded, reviewable first neighbourhood with a trustworthy street foundation.

### Phase 4 — 3D blockout

- Import road centerlines and block outlines into the chosen engine.
- Establish scale, elevation, road widths, sidewalks, intersections, and navigation.
- Use simple placeholder buildings to validate density, sightlines, and traversal.
- Test a small area before expanding.

**Exit condition:** a walkable/drivable greybox that feels geographically coherent.

### Phase 5 — Art and gameplay layers

- Replace placeholders with modular Karachi-inspired building kits.
- Add distinct landmark and story buildings.
- Add interiors selectively: hero interiors first, reusable modular interiors second, generic inaccessible buildings last.
- Add traffic, pedestrians, lighting, weather, audio, and interactions.
- Optimize each content class against measured performance.

**Exit condition:** a convincing vertical slice with a clear performance budget.

## Deliverables and file organization

Recommended future structure:

- `raw-data/` — immutable source archives and source notes.
- `geography/source/` — untouched or minimally normalized source layers.
- `geography/working/` — cleaned, projected, and QA'd working layers.
- `geography/game-ready/` — approved exports for engine import.
- `geography/qa/` — coverage maps, topology reports, and issue registers.
- `research/` — source assessments, licensing, and evidence notes.
- `tools/` — repeatable inspection, conversion, and QA scripts.
- `world-building/` — playable-area design, landmarks, and environmental briefs.

Do not commit large derived GIS files blindly. Keep a manifest and decide which outputs belong in Git, Git LFS, or external storage after considering repository size.

## Hardware-aware workflow

Research, source assessment, GIS scripting, documentation, and small-area tests can progress before the developer has access to the target laptop. Heavy 3D work and performance validation must eventually be tested on the actual machine.

Until hardware specifications are known:
- Do not lock engine scalability settings or target frame rate.
- Do not promise that a full city can run on the current laptop.
- Prefer small test areas and low-cost/free tools.
- Keep source data independent of the engine so the project can change engines if necessary.

## Immediate next production task

Continue source acquisition and coverage assessment for the Karachi base, while keeping Orangi boundary resolution as a separate tracked task. The next engine milestone should be a small, measurable street-and-block greybox—not a full-city art pass.
