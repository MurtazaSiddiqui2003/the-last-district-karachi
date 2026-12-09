# Karachi Seven-District Administrative Reference Audit — 2026-12-09

**Project:** The Last District: Karachi  
**Milestone:** Master Geographic Map v0.1  
**Status:** Official administrative reference cross-check completed; digital boundary geometry still unresolved.

## Executive finding

The current Commissioner Office Karachi pages provide a consistent, official administrative index for Karachi Division: **seven districts, 31 subdivisions, and a published division area of 3,527 km²**. The Area & Maps page and Census page agree on the seven district names and the district-level 2023 population figures listed below.

This strengthens the administrative reference layer, but it does **not** close the geometry gap. The pages provide an administrative inventory and a map image, not a downloadable, clearly licensed district-boundary vector dataset. No district polygon is approved for canonical GIS use by this audit.

## Current official administrative index

Source: Commissioner Office Karachi, Area & Maps, inspected 2026-12-09: https://www.commissionerkarachi.gos.pk/area-maps

| District | Listed subdivisions | Area (km²) | 2023 population shown |
|---|---:|---:|---:|
| Karachi Central | 5 | 69 | 3,822,325 |
| Karachi East | 4 | 139 | 3,950,031 |
| Karachi South | 5 | 122 | 2,329,764 |
| Karachi West | 3 | 370 | 2,679,380 |
| Keamari | 4 | 559 | 2,068,451 |
| Korangi | 4 | 108 | 3,128,971 |
| Malir | 6 | 2,160 | 2,403,959 |
| **Karachi Division** | **31** | **3,527** | **20,382,881** |

The district population values sum to 20,382,881, matching the Karachi Division total in the Pakistan Bureau of Statistics (PBS) Sindh Provincial Census Report 2023, Table 3.2. The Commissioner Office Census page also publishes the same district figures: https://www.commissionerkarachi.gos.pk/census

### Subdivision names as currently listed

- **Karachi Central:** Gulberg, Liaquatabad, Nazimabad, New Karachi, New Nazimabad.
- **Karachi East:** Ferozabad, Gulshan-e-Iqbal, Gulzar-e-Hijri, Jamshed Quarters.
- **Karachi South:** Arambagh, Civil Lines, Garden, Lyari, Saddar.
- **Karachi West:** Mango Pir, Mominabad, Orangi Town.
- **Keamari:** Baldia, Harbor, Maripur, SITE.
- **Korangi:** Korangi, Landhi, Model Colony, Shah Faisal.
- **Malir:** Airport, Bin Qasim, Gadap, Ibrahim Hyderi, Murad Memon, Shah Mureed.

The names and assignments above reproduce the Commissioner Office's published inventory. They should not be treated as proof that subdivision polygons, local-government/TMC jurisdictions, cantonment boundaries, or census enumeration areas are coterminous.

## Census cross-check

PBS's 2023 Sindh Provincial Census Report records Karachi Division at **3,527 km²** and **20,382,881 people** in Table 3.2. It also publishes a district-density comparison that includes the seven Karachi districts. The report is an official statistical reference, not a substitute for current legal boundary notifications or vector geometry.

Source: https://www.pbs.gov.pk/wp-content/uploads/2020/07/Provincial-Census-Report-2023-Sindh.pdf

## Geographic interpretation for the game

The official Area & Maps page describes Karachi as a coastal plain with scattered rocky outcrops, hills and coastal marshlands, on the Arabian Sea northwest of the Indus River Delta. This supports keeping the research map broader than the dense built-up city core.

For the game-world research model, keep separate layers for:
1. Karachi Division study extent.
2. Current district and subdivision administrative reference.
3. Cantonments and other separately administered areas.
4. TMC/local-government jurisdictions.
5. Physical geography: coastline, harbour, creeks, nullahs, wetlands, hills and terrain.
6. Game-design/playable boundaries.

Do not collapse these into one boundary.

## Known limitations and decisions

- The official pages are strong sources for the published administrative inventory and attributes, but they do not supply downloadable district polygon files.
- The Area & Maps page's district areas add to 3,527 km². Treat these as published administrative attributes, not as a substitute for independently measured polygon areas.
- Older sources sometimes report Karachi West and Keamari together or use older administrative vintages. Do not carry an older combined West area into the current seven-district table.
- Subdivision naming and spelling varies across sources (for example, Keamari/Kemari, Harbor/Harbour, Arambagh/Aram Bagh, Jamshed Quarters/Jamshed Town). Preserve source wording in the source register and use a separate normalized display-name field only after documenting the rule.
- Census geography is tied to a census reference date. It does not automatically prove a 2026 legal boundary.
- The Commissioner Office map image must not be traced and represented as survey-grade GIS geometry.

**Decision:** adopt this page as the current administrative-name and published-area reference for Master Geographic Map v0.1, with the 2023 PBS report as a statistical cross-check. Do not approve any district polygon or start detailed boundary-dependent production from this audit alone.

## Next research actions

1. Obtain the latest official Karachi Division district/subdivision polygons from the responsible Sindh authority or Survey of Pakistan, with notification/effective date, CRS, accuracy and reuse terms.
2. Request the PBS 2023 administrative/census boundary layer and metadata as a separately dated statistical reference.
3. Compare candidate district geometries against the seven-district inventory and 3,527 km² published division area, while treating area differences as diagnostic rather than proof.
4. Maintain separate layers for current district boundaries, subdivision boundaries, TMC jurisdictions, cantonments and historical administrative vintages.
5. Only after source provenance, geometry and licensing are established should one dataset be approved as the canonical administrative layer.

## Source register

- Commissioner Office Karachi — Area & Maps: https://www.commissionerkarachi.gos.pk/area-maps
- Commissioner Office Karachi — Census: https://www.commissionerkarachi.gos.pk/census
- Pakistan Bureau of Statistics — 7th Population and Housing Census 2023, Sindh Provincial Census Report: https://www.pbs.gov.pk/wp-content/uploads/2020/07/Provincial-Census-Report-2023-Sindh.pdf

**Research status:** administrative reference strengthened; official district polygon acquisition remains open.
