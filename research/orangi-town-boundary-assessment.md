# Orangi Town — Geographic Scope & Boundary Provenance Assessment v0.1

**Review date:** 2026-12-08  
**Project:** The Last District: Karachi  
**Purpose:** Establish which geographic entity is meant by “Orangi” before clipping roads, defining the first playable area, or creating game-world boundaries.

## Executive finding

“Orangi” is not a single interchangeable polygon across all public sources. The sources reviewed use at least three different administrative/geographic concepts:

1. **Orangi Town civil subdivision** in the Commissioner Office Karachi's current administrative inventory.
2. **Town Municipal Corporation (TMC) Orangi** and its jurisdiction, described in local-government delimitation material and the TMC portal.
3. **Historic Orangi Township / older town-planning maps**, which may depict a different planning or municipal extent.

These must not be merged or treated as equivalent. No authoritative, downloadable current vector boundary for the intended first playable area has yet been verified.

## Source findings

### 1. Commissioner Office Karachi — current civil-administration inventory

The official Area & Maps page lists Karachi West's subdivisions as Mango Pir, Mominabad, and Orangi Town. It gives Orangi Town a published area of **9 km²** and District West 370 km².

Source: https://commissionerkarachi.gos.pk/area-maps

**What this supports:** Orangi Town is a named civil subdivision within Karachi West, with a published area figure.

**What it does not provide:** A downloadable polygon, boundary coordinates, survey scale, geometry date, or reuse license for a vector layer. The 9 km² figure cannot be used to draw a polygon by guesswork.

### 2. Sindh Local Government delimitation — TMC jurisdiction

The 31 December 2021 delimitation Gazette extract describes TMC Orangi's jurisdiction through Union Committee numbers: UC 12, 13, 16–20, 24, and 26–28. It separately describes TMC Mominabad and TMC Manghopir.

Source copy: https://urdu.arynews.tv/wp-content/uploads/2022/01/Delimitation-Gazette-December-31-2021-.pdf

**What this supports:** TMC Orangi is a municipal jurisdiction defined through a specific set of UCs in that delimitation vintage.

**Limitations:** The cited copy is a reproduced Gazette PDF, not a GIS dataset. The legal schedule and any subsequent amendments must be obtained from the competent authority before treating it as the current definitive boundary.

### 3. TMC Orangi portal

The municipal portal identifies TMC Orangi and describes it as a municipality in Karachi. It also distinguishes the Orangi municipal area from the former Orangi borough.

Source: https://tmcorangi.gos.pk/

**What this supports:** A current municipal institution/portal exists for TMC Orangi.

**Limitations:** The reviewed portal does not expose a verified downloadable boundary polygon or boundary metadata.

### 4. SBCA and KDA town maps

SBCA and KDA publish Orangi Town map images among their town/jurisdiction map collections:

- https://sbca.gos.pk/Head-Quarter
- https://www.kda.gos.pk/contents/?id=94

These are useful visual cross-checks and may reflect a legacy town framework. Their map dates, coordinate reference systems, boundary authority, and alignment with current TMC/civil-subdivision definitions must be established before digitizing or using them as canonical geometry.

### 5. PDMA Karachi West District Management Plan

The 2022 Karachi West District Management Plan lists talukas/subdivisions including Mominabad and Orangi, and lists localities/UC names across the district.

Source: https://pdma.gos.pk/Documents/District_Management_Plans/DMP%20Karachi%20West.pdf

This is useful for locality-name and administrative-context cross-checking. It is not a substitute for current legal boundary geometry.

### 6. Urban Resource Centre town maps

URC publishes town-level map collections, including maps for Karachi West and Orangi. These are valuable independent orientation references, but the public page describes simplified map products and indicates that higher-resolution copies are supplied on request.

Sources:
- https://urckarachi.org/tmc-district-west-maps/
- https://urckarachi.org/karachi-town-municipal-maps/

Use as visual comparison only until the map's source date, legal basis, scale, and permission for commercial derivative use are confirmed.

## Project decision

**Boundary status: NOT APPROVED for canonical game geography.**

For now, keep these concepts separate in project records:

| Project layer | Meaning | Status |
|---|---|---|
| Orangi Town civil subdivision | Commissioner-listed civil subdivision (published area 9 km²) | Reference only; no vector verified |
| TMC Orangi jurisdiction | UC-defined municipal jurisdiction in 2021 delimitation vintage | Legal schedule needs current validation; no vector verified |
| Historic Orangi Township / town maps | Planning and legacy municipal orientation | Historical comparison only |
| Orangi first playable neighbourhood | Game-design scope to be selected within verified geography | Not yet delimited |

Do not use the 9 km² area figure to scale or sketch a polygon. Do not assume the TMC UC schedule equals the civil subdivision. Do not treat an old town map as a current administrative boundary.

## Next acquisition actions

1. Request from the Commissioner Office / Deputy Commissioner Karachi West a current georeferenced polygon and metadata for Orangi Town civil subdivision, including CRS, effective date, source notification, and commercial derivative-use terms.
2. Request from the Local Government Department / TMC Orangi the current TMC jurisdiction polygon and the latest UC delimitation schedule, including any amendments after the 2021 Gazette.
3. Request the georeferenced source files behind the SBCA/KDA Orangi maps, including map date, scale, datum/CRS, and reuse permission.
4. Compare any received geometry against the 2017 transport footprint, current road evidence, locality names, and the project’s intended playable-area scope.
5. Only after review, freeze a project study boundary. Keep administrative boundaries and the smaller game-playable boundary as distinct layers.

## Attribution and reuse

The official pages and map images are discovery/reference sources, not an assumed open license for commercial game use. Obtain explicit terms for any supplied vector or scanned map. Preserve source metadata and attribution in all approved derivatives.

## Related project records

- [World Bank / ESA 2017 transport first inspection](world-bank-transport-2017-first-inspection.md)
- [World Bank / ESA 2017 endpoint topology audit](world-bank-transport-2017-topology-audit.md)
- [World Bank / ESA 2017 geometric crossing audit](world-bank-transport-2017-crossing-audit.md)
- [District boundary validation protocol](district-boundary-validation-protocol.md)
- [Source register](source-register.md)
