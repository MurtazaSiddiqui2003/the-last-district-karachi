# World Bank / ESA Karachi Transport Network — Geometric Crossing Audit

**Inspection date:** 2026-12-08  
**Source vintage:** 2017  
**Layer:** `EO4SD_KARACHI_TRANSPORT_2017`  
**CRS:** EPSG:32642 — WGS 84 / UTM zone 42N  
**Input:** the two source ZIP archives stored under `raw-data/world-bank-transport-2017/`

## Purpose

The endpoint audit showed that the supplied node layer aligns with the road-line endpoints, while the endpoint-only graph contains multiple connected components. This follow-up checks where road geometries intersect away from shared endpoints. Such locations may indicate missing junction vertices, but they may also be grade-separated crossings or digitizing artifacts.

## Results

A spatial-index query found **65,576 intersecting road-feature pairs**. Their geometric intersection events were classified as follows:

| Event type | Pair-level events |
|---|---:|
| Endpoint–endpoint | 60,706 |
| Endpoint–interior | 3,830 |
| Interior–interior | 1,192 |

At three-decimal-place coordinate grouping, the endpoint–interior events correspond to **3,796 candidate locations**. The 1,192 interior–interior events correspond to 1,192 candidate locations at that precision.

These are counts of geometric events, not counts of confirmed road junctions. Several feature pairs may meet at the same physical location.

## Interpretation

The **3,796 endpoint–interior candidate locations** deserve priority in manual or rule-assisted review: one line terminates on the interior of another line. Depending on source digitizing conventions and real-world structure, this could be a T-junction, an access connection, a ramp, or a grade-separated crossing.

The **1,192 interior–interior candidate locations** are geometric crossings where neither line terminates at the intersection. They may represent at-grade crossings that lack an explicit shared vertex, or bridges/underpasses where the roads must remain disconnected.

The source road table has null values for `BRIDGE` and `TUNNEL`, so these fields cannot resolve grade separation. Do not automatically split every crossing or connect every candidate in the gameplay road graph.

## Processing and reproducibility

The detector is available at [`tools/audit_transport_crossings.py`](../tools/audit_transport_crossings.py). It uses the GeoPandas spatial index to find intersecting feature pairs, computes exact Shapely intersections, classifies point events by whether each point lies at a line endpoint, and writes a JSON summary with representative candidate coordinates.

Run it against the extracted source shapefile:

```bash
python tools/audit_transport_crossings.py \
  --roads EO4SD_KARACHI_TRANSPORT_2017.shp \
  --output transport-crossings.json
```

The raw source files are read-only. The output is a separate QA derivative.

## Limitations and next decision

- A geometric intersection is not proof of physical, legal, or drivable connectivity.
- No bridge, tunnel, level, direction, or turn-restriction attributes are available to settle the ambiguous cases.
- Feature-pair event counts can exceed unique physical locations.
- The dataset is from 2017 and covers only its supplied urban footprint, not all of Karachi.
- The audit does not yet test road-name continuity, lane structure, carriageway pairing, or routing behavior.

**Next step:** create a review layer for the candidate locations, prioritize those inside the intended first playable area, and resolve them using better source attributes or independent authoritative evidence before building a navigable game graph.
