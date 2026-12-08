# World Bank / ESA EO4SD Karachi Transport Network — First Inspection

**Inspected:** 2026-12-08  
**Vintage:** 2017  
**Source:** [World Bank Data Catalog](https://datacatalog.worldbank.org/search/dataset/0040792/karachi-pakistan-transport-network-esa-eo4sd-urban)  
**Catalog license:** CC BY 4.0

## Files and geometry

- `transport-network.zip`: 1,429,494 bytes; contains SHP, SHX, DBF and PRJ.
- `transport-nodes.zip`: 371,279 bytes; contains SHP, SHX, DBF and PRJ.
- Roads: **29,622 LineString** features.
- Nodes: **22,558 Point** features.
- Both layers: **EPSG:32642 — WGS 84 / UTM zone 42N**.
- Null, empty and invalid geometries: zero in both layers.
- Duplicate IDs and exact duplicate geometries: zero in both layers.

## Coverage

Road bounds transformed to WGS 84:

- West: 66.965297° E
- South: 24.749226° N
- East: 67.252455° E
- North: 24.930582° N

**Critical:** this is a bounded urban extract, not a complete Karachi metropolitan/division-wide road network. Its edge is not a city boundary; absence of roads outside the footprint is not evidence that streets do not exist.

## Road classes

| TYPE | Segments | Approx. geometry length |
|---|---:|---:|
| Locals | 27,620 | 2,736.19 km |
| Secondary | 1,495 | 600.56 km |
| Primary | 389 | 279.68 km |
| Motorways | 118 | 118.81 km |
| **Total** | **29,622** | **3,735.24 km** |

`CT_L1` values align consistently with broad classes in this extract: Locals 40, Secondary 30, Primary 20, Motorways 10. `CT_L2` values are 40, 20 and 10; detailed semantics remain unverified.

The `MAXSPEED`, `ONEWAY`, `BRIDGE`, and `TUNNEL` fields are null for all road records. The supplied `LENGTH` field closely matches projected geometry length. 748 segments are 10 metres or shorter and should be reviewed before simplification or routing.

## Node fields

Observed `FREQUENCY` counts: 1 → 2,281; 2 → 3,866; 3 → 12,620; 4 → 3,765; 5 → 25; 6 → 1. The meanings of `FREQUENCY` and `NODE` have not been confirmed; do not interpret them as verified graph degree/connectivity.

## Initial QA

- Both layers read successfully; geometries are valid and non-empty.
- Road and node extents broadly align.
- 18 node points fall outside the road layer's convex hull test. This is only a preliminary diagnostic, not proof of erroneous or disconnected nodes.
- Full topology, endpoint-to-node matching, intersections and connected components have not yet been audited.

## Next checks

1. Confirm `CT_L1`, `CT_L2`, `FREQUENCY`, and `NODE` definitions from source documentation.
2. Validate exact coverage against the intended study boundary.
3. Audit network topology and endpoint/node matching.
4. Compare with appropriately licensed current sources; 2017 geometry must not be represented as a 2026 road inventory.
5. Preserve raw archives unchanged; store every cleaning, reprojection, simplification and game-world edit as a separate derivative with lineage.

## Attribution

World Bank / ESA EO4SD-Urban, *Karachi Pakistan Transport Network (2017)*. The catalog lists CC BY 4.0. Retain attribution and applicable license notices with derivatives; verify exact attribution wording before release.
