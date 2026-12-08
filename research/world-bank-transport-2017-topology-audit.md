# World Bank / ESA Karachi Transport Network — Endpoint Topology Audit

**Inspection date:** 2026-12-08  
**Source vintage:** 2017  
**Input:** repository archives `raw-data/world-bank-transport-2017/transport-network.zip` and `transport-nodes.zip`  
**Coordinate reference system:** EPSG:32642 — WGS 84 / UTM zone 42N

## Purpose

This audit tests whether the supplied road-line endpoints correspond to the supplied node layer and evaluates the connectedness of a simple endpoint graph. It is a structural QA step, not proof that the source is a complete, turn-restricted, production-ready routing network.

## Results

- Road features: **29,622 LineStrings**.
- Road-line endpoints: **59,244**.
- Supplied node features: **22,558 Points**.
- Every one of the 59,244 road endpoints has a nearest supplied node at **exactly 0 metres** in the source CRS.
- All 22,558 supplied node coordinates are unique.
- At a conservative **0.5 m endpoint-clustering tolerance**, the 59,244 endpoints form **22,537 graph vertices**. This is 21 fewer than the node feature count, because clustering can merge distinct but very close coordinates; it does not mean 21 source nodes are missing.
- The resulting undirected endpoint graph has **29,622 edges** and **484 connected components**.
- The largest component contains **12,886 vertices (57.18%)**. The next-largest contains 1,976 vertices.
- At 0.5 m, **6,084 vertices have one incident road endpoint** (degree one in this simple graph).
- Tolerance sensitivity:
  - 0.5 m: 22,537 vertices; 484 components; largest component 12,886 vertices (57.18%).
  - 1 m: 22,534 vertices; 484 components; largest component 12,884 vertices (57.18%).
  - 2 m: 22,517 vertices; 484 components; largest component 12,873 vertices (57.17%).
  - 5 m: 22,283 vertices; 469 components; largest component 12,813 vertices (57.50%).

## Interpretation

The strongest positive result is the exact endpoint-to-node coordinate match: the node layer is not an unrelated point overlay; its coordinates coincide with all road endpoints in this extract.

The graph's 484 connected components should **not** automatically be called data errors. The source may intentionally contain disconnected local street fragments, separate access roads, divided carriageways, or clipped/isolated network areas. A graph built only from line endpoints also cannot detect every at-grade crossing where lines cross without sharing a vertex, nor can it establish legal vehicle connectivity, turn restrictions, bridge separation, or travel direction.

The node count and endpoint-cluster count differ because a tolerance-based clustering operation can merge nearby coordinates. The tolerance sensitivity shows that the overall component count is stable from 0.5 m to 2 m, then falls at 5 m. For future processing, retain original geometry and IDs; keep any snapped graph as a separate derivative with its tolerance documented.

## Important limitations

1. **2017 vintage:** this is not a current 2026 street inventory.
2. **Bounded coverage:** the source footprint is not the full Karachi metropolitan/division boundary. Its edge is not a city boundary.
3. **No confirmed semantics:** do not infer the meaning of `FREQUENCY`, `NODE`, or `CT_L2` without source documentation.
4. **No routing validation:** `ONEWAY`, `MAXSPEED`, `BRIDGE`, and `TUNNEL` are null throughout the road table, as recorded in the first inspection.
5. **No intersection-grade test yet:** line crossings, grade separation, junction geometry, and road-name continuity need separate checks.
6. **No production adoption decision:** preserve the raw archives and CC BY 4.0 attribution; do not silently mix this historical network with OSM or other datasets.

## Recommended next processing step

Create a separate GeoPackage derivative containing:
- the untouched source road and node layers;
- an endpoint-cluster layer at a documented tolerance;
- a connected-component identifier for each road segment;
- a QA layer for line crossings that do not share endpoints;
- a short manifest recording source archive hashes, CRS, tolerance, software versions, and attribution.

Only after that should we evaluate the dataset as a base for the first playable neighbourhood. The Orangi-first game-world scope still requires separate boundary and street-completeness validation.

## Related records

- [First transport geometry inspection](world-bank-transport-2017-first-inspection.md)
- [Source register](source-register.md)
- [Transport inspection script](../tools/inspect_transport_dataset.py)
