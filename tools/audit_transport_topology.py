#!/usr/bin/env python3
"""Audit endpoint topology in the World Bank / ESA Karachi transport dataset.

Usage:
  python tools/audit_transport_topology.py \
    --roads path/to/EO4SD_KARACHI_TRANSPORT_2017.shp \
    --nodes path/to/EO4SD_KARACHI_NODE_2017.shp \
    --output topology-audit.json

Requires geopandas, numpy, scipy. Input files are read-only; output is a
separate JSON derivative. All distances are in the projected source CRS units.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

import geopandas as gpd
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def extract_endpoints(roads: gpd.GeoDataFrame):
    endpoints = []
    segment_ids = []
    for idx, geom in zip(roads.index, roads.geometry):
        if geom is None or geom.is_empty:
            continue
        parts = [geom] if geom.geom_type == "LineString" else (
            list(geom.geoms) if geom.geom_type == "MultiLineString" else []
        )
        for part in parts:
            coords = list(part.coords)
            endpoints.extend([coords[0][:2], coords[-1][:2]])
            segment_ids.append(str(idx))
    return np.asarray(endpoints, dtype=float), segment_ids


def cluster_and_graph(points: np.ndarray, tolerance: float):
    pairs = cKDTree(points).query_pairs(tolerance, output_type="ndarray")
    parent = np.arange(len(points))
    size = np.ones(len(points), dtype=np.int64)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in pairs:
        ra, rb = find(int(a)), find(int(b))
        if ra != rb:
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]

    roots = np.fromiter((find(i) for i in range(len(points))), dtype=np.int64)
    _, inverse = np.unique(roots, return_inverse=True)
    u, v = inverse[0::2], inverse[1::2]
    vertex_count = int(inverse.max() + 1) if len(inverse) else 0
    degrees = Counter(inverse.tolist())

    adjacency = coo_matrix(
        (np.ones(2 * len(u)), (np.r_[u, v], np.r_[v, u])),
        shape=(vertex_count, vertex_count),
    ).tocsr()
    component_count, labels = connected_components(adjacency, directed=False)
    component_sizes = np.bincount(labels) if vertex_count else np.array([], dtype=int)

    return {
        "tolerance": tolerance,
        "cluster_count": vertex_count,
        "nearby_endpoint_pairs": int(len(pairs)),
        "degree_one_vertices": int(sum(degree == 1 for degree in degrees.values())),
        "component_count": int(component_count),
        "largest_component_vertices": int(component_sizes.max()) if len(component_sizes) else 0,
        "largest_component_share_pct": round(
            float(component_sizes.max() / vertex_count * 100), 2
        ) if vertex_count else 0,
        "singleton_components": int(np.sum(component_sizes == 1)),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--roads", required=True, type=Path)
    parser.add_argument("--nodes", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--tolerances", nargs="+", type=float, default=[0.5, 1, 2, 5])
    args = parser.parse_args()

    roads = gpd.read_file(args.roads)
    nodes = gpd.read_file(args.nodes)
    if roads.crs is None or nodes.crs is None or roads.crs != nodes.crs:
        raise SystemExit("Road and node layers must have matching, defined CRS.")
    if not roads.crs.is_projected:
        raise SystemExit("Use a projected CRS with metre units for distance tolerances.")

    endpoints, segment_ids = extract_endpoints(roads)
    node_xy = np.column_stack([nodes.geometry.x, nodes.geometry.y])
    nearest_distances, _ = cKDTree(node_xy).query(endpoints, k=1)
    unique_node_coords = np.unique(node_xy, axis=0)

    result = {
        "source_vintage": 2017,
        "crs": roads.crs.to_string(),
        "road_features": int(len(roads)),
        "node_features": int(len(nodes)),
        "road_endpoint_count": int(len(endpoints)),
        "unique_node_coordinates": int(len(unique_node_coords)),
        "nearest_node_distance_m": {
            "min": float(nearest_distances.min()),
            "median": float(np.median(nearest_distances)),
            "max": float(nearest_distances.max()),
            "endpoints_at_exact_node_coordinate": int(np.sum(nearest_distances == 0)),
        },
        "graphs": [cluster_and_graph(endpoints, tolerance) for tolerance in args.tolerances],
        "caveat": (
            "Endpoint graph only; does not validate all line crossings, grade separation, "
            "turn restrictions, travel direction, or real-world routing."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
