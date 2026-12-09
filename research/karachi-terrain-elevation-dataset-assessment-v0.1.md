# Karachi Terrain & Elevation Dataset Assessment — v0.1

**Project:** The Last District: Karachi  
**Assessment date:** 2026-12-09  
**Status:** Candidate comparison completed; no DEM approved for canonical terrain production.

## Executive decision

Do not select or download a foreign satellite-derived DEM for Karachi until the Pakistan Space Activities Rules-2024 implications have been clarified with the competent authority. The rules define imagery broadly to include remotely sensed satellite image and/or data of any resolution, and contain provisions governing satellite remote-sensing imagery/data acquisition and dissemination. Whether and how those provisions apply to an already-published global elevation product accessed by an end user outside Pakistan is not conclusively resolved by the text reviewed here. This is a legal/regulatory question, not something this project should infer.

A potentially important local route has emerged: a SUPARCO presentation for Sindh's Multi Hazard Vulnerability Risk Assessment (MHVRA) reports a **SPOT stereo 5-metre DEM** as its DEM source, and describes GIS layers prepared for district profiles. The same presentation includes Karachi among the districts in its regional administrative coverage, but the reviewed pages do not establish that a 5 m DEM tile covering Karachi is available for public or project use. This is a high-priority data request, not an acquired dataset.

For now:
- **Preferred acquisition lead:** SUPARCO / PDMA Sindh MHVRA 5 m DEM, subject to confirming Karachi coverage, vertical accuracy, date, vertical datum, distribution permission and commercial-use rights.
- **Broad terrain comparison candidate:** Copernicus DEM GLO-30, subject to written regulatory clarification. It is a DSM, not a bare-earth terrain model.
- **Bare-earth comparison candidate:** FABDEM 30 m, subject to regulatory clarification and license review. It is derived from Copernicus DEM and attempts to remove building/forest height bias; it is not a high-resolution urban terrain survey.
- **Not suitable as the sole production terrain source:** any 30 m global DEM for street-level road crowns, drains, kerbs, building pads, small embankments or detailed gameplay collision.

## 1. Pakistan regulatory review — mandatory hold

The Pakistan Space Activities Rules-2024 were notified in the Gazette on 1 February 2024 and came into force immediately. The rules:
- Define "Imagery" as remotely sensed satellite image and/or data of any resolution depicting any part of Earth acquired using optical or non-optical sensors.
- Define remote sensing to include detecting/monitoring physical characteristics by measuring reflected and emitted radiation at a distance using satellites.
- In Rule 18, describe SUPARCO as the nodal agency for satellite imaging services and set out controls on acquisition and dissemination of satellite remote-sensing imagery/data in Pakistan.
- In Rule 20, state that PSARB authorization is mandatory for acquisition or distribution of remote-sensing data within and outside Pakistan.

Primary legal source: Government of Pakistan, Pakistan Space Activities Rules-2024, S.R.O. 60(I)/2024, Gazette of Pakistan, 2 February 2024, especially Rules 2, 3, 18–20:
https://psarb.gov.pk/public/assets/client/pdf/6943-23-Ex-II-National%20Command%20Authority.pdf

**Interpretation limit:** The text is broad, but this review does not determine whether downloading an already-published, globally distributed DEM from a foreign public portal is treated as regulated acquisition/distribution in the specific circumstances of this project. Nor does it determine whether derived terrain data may be stored, transformed, used for a game, or redistributed. Obtain written guidance from PSARB/SUPARCO or qualified Pakistani counsel before acquiring or using satellite-derived DEM data for this project.

The hold is not a claim that DEM use is prohibited. It is a decision not to assume exemption.

## 2. Candidate comparison

| Candidate | Nominal resolution / type | What it can contribute | Main limitations / status |
|---|---|---|---|
| SUPARCO MHVRA SPOT stereo DEM | 5 m DEM reported in project presentation | Potentially much better local terrain detail than global 30 m products | Karachi tile coverage, acquisition dates, vertical accuracy, datum, license and permitted use not confirmed; request first |
| Copernicus DEM GLO-30 | 30 m DSM | Regional relief, ridges, valleys, broad slope and elevation context | Surface model includes buildings/vegetation; acquired 2011–2015; regulatory hold; not street-scale |
| FABDEM | 30 m forest/building-removed derivative of Copernicus DEM | Better candidate for broad bare-earth terrain comparison than a DSM | Still 30 m; derived satellite product; regulatory hold; license and Pakistan-specific fitness to verify |
| SRTM | Common global products around 30 m | Historical broad elevation comparison | Radar-derived surface, vintage 2000; coarse for urban details; regulatory hold and product-specific license/access checks |
| ALOS World 3D (AW3D30) | 30 m DSM | Independent global surface-elevation comparison | DSM, not bare earth; product/license and regulatory review required |
| SUPARCO / PDMA MHVRA map plates | Published DEM map images and methods | Evidence that an institutional 5 m DEM workflow existed for Sindh hazard mapping | A map plate is not a GIS raster; cannot be georeferenced as survey-grade terrain without source data and control points |

### Copernicus DEM GLO-30

The Copernicus Data Space documentation describes Copernicus DEM as a Digital Surface Model representing the Earth's surface, including buildings, infrastructure and vegetation. GLO-30 is 1 arc-second / approximately 30 m; the product page reports absolute vertical accuracy below 4 m (90% linear error), relative vertical accuracy below 2 m on slopes up to 20% and below 4 m on steeper slopes, and absolute horizontal accuracy below 6 m (90% circular error). These are product-level specifications, not a Karachi-specific validation result.

The product was acquired mainly by TanDEM-X between 2011 and 2015. The public product page describes GLO-30/GLO-90 as globally available under a free license and specifies source notices for public communication and modified derivatives.

Sources:
- https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
- https://doi.org/10.5270/ESA-c5d3d65

### FABDEM

A 2025 Pakistan flood-susceptibility paper lists FABDEM as its 30 m elevation input, described as a forest-and-buildings-removed Copernicus DEM. This demonstrates use in a Pakistan-wide research workflow; it does not establish regulatory authorization for this project or prove local vertical accuracy in Karachi.

The paper's dataset record provides elevation and other derived conditioning layers at nominal 30 m resolution. Its intended uses are flood susceptibility and related spatial analysis, not road engineering or game-ready microterrain.

Sources:
- https://doi.org/10.1016/j.ijdrr.2025.105442
- https://zenodo.org/records/20200726
- FABDEM project/data documentation must be checked for current license and attribution before use.

### SUPARCO / PDMA MHVRA 5 m lead

The Sindh MHVRA / Disaster Management Information System presentation identifies:
- SPOT 6/7 imagery at 1.5 m resolution from 2019/2020.
- DEM source: SPOT stereo 5 metres.
- Geological map source: Geological Survey of Pakistan.
- Boundaries: Survey of Pakistan and Election Commission of Pakistan.
- Bathymetry: Pakistan Navy Hydrographic Department and GEBCO.

The presentation includes Karachi districts in its Sindh district coverage. It also shows DEM map plates for district profiles such as Thatta. The material reviewed here does **not** provide a downloadable Karachi DEM raster, a Karachi-specific coverage statement, vertical accuracy, vertical datum, metadata, or reuse terms.

Source:
https://pdma.gos.pk/Documents/Reports/MHVRA-DMIS.pdf

**Action:** request the Karachi coverage tiles and technical metadata from SUPARCO and PDMA Sindh, including written permission for use in a commercial video game and for derivative terrain meshes.

## 3. What resolution means for our game

A 30 m raster has one elevation sample per roughly 30 m cell. It can help establish broad landform shape, but it cannot faithfully represent:
- road camber, lane crowns, kerbs and sidewalks;
- narrow nullahs, culverts and small embankments;
- individual building plots, compounds and walls;
- small cuttings, retaining walls and road ramps;
- gameplay collision surfaces or foot-level movement.

A 5 m raster is a significant improvement for neighbourhood-scale terrain, but it still cannot be assumed to contain street-level detail or accurate building pads. Its fitness depends on the source sensor, stereo matching, ground control, vertical datum, post-processing and validation.

For production we should use a multi-scale approach:
1. Regional terrain base: validated DEM with broad elevation and slope.
2. Local terrain refinement: authorized higher-resolution DEM or survey/engineering data where available.
3. Road and drainage shaping: authoritative vector alignments and engineering cross-sections where available.
4. Game surface: hand-refined terrain, road meshes, drainage meshes and collision geometry.
5. Buildings and lots: independently modelled from verified references, not inferred from a coarse DEM.

## 4. Required metadata and acceptance checklist

Do not accept a DEM until we have:

- Dataset title, publisher/custodian and version.
- Exact Karachi coverage and tile identifiers.
- Acquisition date(s), processing date and source sensor.
- Horizontal CRS, geoid/vertical datum and elevation units.
- Pixel spacing / nominal resolution and resampling history.
- Vertical accuracy (RMSEz, LE90 or equivalent), horizontal accuracy and validation sample details.
- Surface type: DSM, DTM, bare-earth DEM, bathymetry or hybrid.
- Void, water-body, bridge and building treatment.
- License, attribution, redistribution and derivative-work terms.
- Written confirmation of any required Pakistani regulatory authorization.
- Checkpoints or independent validation against authoritative benchmarks.

## 5. Data acquisition requests

### Request A — SUPARCO / PDMA Sindh

Ask whether the Sindh MHVRA 5 m SPOT stereo DEM covers all seven current Karachi districts or the older Karachi district geography; request:
- Karachi DEM raster tiles and index.
- Acquisition and processing dates.
- Horizontal and vertical reference systems.
- Vertical accuracy report and ground-control method.
- NoData, water and void treatment.
- Whether it is DSM or DTM.
- Written terms permitting research, modification, commercial game use and redistribution of derived meshes.

### Request B — PSARB / SUPARCO regulatory clarification

Ask whether a Pakistan-based individual developing a commercial video game may download, retain, process and derive terrain meshes from already-published global satellite-derived DEM products (including Copernicus GLO-30 or FABDEM), and what authorization, registration, or restrictions apply. Ask separately about redistribution of source rasters versus distribution of derived game geometry.

### Request C — independent non-satellite sources

Request any available Survey of Pakistan topographic contours/spot heights, municipal engineering surveys, road design cross-sections, canal/drainage engineering drawings and other terrestrial survey data, with date, datum, accuracy and license. These may help validate terrain and fill local detail, but their availability is not confirmed.

## 6. Current decision and next milestone

**Decision:** no DEM is approved for production use. Keep Copernicus GLO-30, FABDEM, SRTM and AW3D30 as comparison candidates under regulatory hold. Prioritize obtaining the institutional SUPARCO 5 m DEM metadata and written permission.

**Next milestone:** Karachi Elevation Data Request Pack — formal, targeted requests to SUPARCO/PDMA and PSARB, plus a checklist for evaluating any returned DEM. After authorization and acquisition, run a Karachi-specific raster inspection and compare the terrain against known topographic landmarks and independent survey control.

No elevation data has been downloaded, transformed, or committed as a project asset in this assessment.
