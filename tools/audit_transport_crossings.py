#!/usr/bin/env python3
"""Find geometric line-line intersections that are not shared line endpoints.

This is a QA candidate detector, not a routing-connectivity decision. A crossing
may be grade-separated (bridge/underpass), and the source has no confirmed
bridge/tunnel attributes. Inputs are never modified.

Usage:
  python tools/audit_transport_crossings.py --roads roads.shp --output crossings.json

Requires geopandas, shapely, numpy.
"""
from __future__ import annotations
import argparse
import json
from collections import Counter
from pathlib import Path
import geopandas as gpd
import numpy as np


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--roads", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--precision", type=int, default=3,
                        help="Decimal places for grouping candidate point coordinates")
    args = parser.parse_args()

    roads = gpd.read_file(args.roads)
    if roads.crs is None or not roads.crs.is_projected:
        raise SystemExit("A defined projected CRS is required.")
    geoms = roads.geometry.to_numpy()
    pairs = roads.sindex.query(geoms, predicate="intersects")
    pairs = pairs[:, pairs[0] < pairs[1]]

    counts = Counter()
    locations = Counter()
    examples = []
    for i, j in pairs.T:
        a, b = geoms[int(i)], geoms[int(j)]
        inter = a.intersection(b)
        parts = list(inter.geoms) if hasattr(inter, "geoms") else [inter]
        for part in parts:
            if part.geom_type == "Point":
                da, db = a.project(part), b.project(part)
                end_a = da <= 1e-6 or a.length - da <= 1e-6
                end_b = db <= 1e-6 or b.length - db <= 1e-6
                kind = ("endpoint_endpoint" if end_a and end_b else
                        "endpoint_interior" if end_a or end_b else
                        "interior_interior")
                counts[kind] += 1
                key = (round(part.x, args.precision),
                       round(part.y, args.precision), kind)
                locations[key] += 1
                if kind != "endpoint_endpoint" and len(examples) < 30:
                    examples.append({
                        "road_feature_index_a": int(i),
                        "road_feature_index_b": int(j),
                        "kind": kind,
                        "x": round(part.x, args.precision),
                        "y": round(part.y, args.precision),
                    })
            elif part.geom_type in ("LineString", "MultiLineString"):
                counts["linear_overlap"] += 1
            elif not part.is_empty:
                counts["other"] += 1

    candidate_locations = {}
    for kind in ("endpoint_interior", "interior_interior"):
        candidate_locations[kind] = sum(1 for key in locations if key[2] == kind)

    result = {
        "source_vintage": 2017,
        "crs": roads.crs.to_string(),
        "road_features": int(len(roads)),
        "intersecting_feature_pairs": int(pairs.shape[1]),
        "intersection_events_by_type": dict(counts),
        "unique_candidate_locations_by_type_rounded": candidate_locations,
        "candidate_location_precision_decimal_places": args.precision,
        "candidate_examples": examples,
        "interpretation": (
            "Endpoint-interior and interior-interior events are geometric QA "
            "candidates only. They are not proof of at-grade junctions or "
            "drivable connectivity; bridges, tunnels, ramps and digitizing "
            "conventions require independent evidence."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
