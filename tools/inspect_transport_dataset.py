#!/usr/bin/env python3
"""Inspect a Karachi transport vector dataset without altering its source.

Usage:
  python tools/inspect_transport_dataset.py path/to/transport.zip
  python tools/inspect_transport_dataset.py path/to/transport.gpkg
  python tools/inspect_transport_dataset.py path/to/transport.geojson

Requires: geopandas
The script reads the source, reports its CRS/schema/coverage and writes a
separate inspection report. It does not reproject, simplify, edit, or overwrite
the input dataset.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import geopandas as gpd


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--layer", default=None, help="Optional GeoPackage layer")
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()

    source = args.source.expanduser().resolve()
    if not source.exists():
        raise SystemExit(f"Source file not found: {source}")

    read_path = f"zip://{source}" if source.suffix.lower() == ".zip" else str(source)
    frame = gpd.read_file(read_path, layer=args.layer)

    geom_types = sorted(str(value) for value in frame.geometry.geom_type.dropna().unique())
    valid = frame.geometry.is_valid
    empty = frame.geometry.is_empty
    bounds = None
    if not frame.empty and not frame.geometry.is_empty.all():
        minx, miny, maxx, maxy = frame.total_bounds.tolist()
        bounds = {"min_x": minx, "min_y": miny, "max_x": maxx, "max_y": maxy}

    report = {
        "source_file": source.name,
        "feature_count": int(len(frame)),
        "crs": str(frame.crs) if frame.crs else None,
        "geometry_types": geom_types,
        "attribute_fields": [str(column) for column in frame.columns if column != frame.geometry.name],
        "bounds_in_source_crs": bounds,
        "valid_geometry_count": int(valid.sum()),
        "invalid_geometry_count": int((~valid).sum()),
        "empty_geometry_count": int(empty.sum()),
        "null_geometry_count": int(frame.geometry.isna().sum()),
        "notes": [
            "Bounds are reported in the source CRS; no reprojection was performed.",
            "This is a technical inspection, not a positional-accuracy or licensing approval.",
            "Do not use operational sensitivity fields or household-level data in the game.",
        ],
    }

    output = args.out or source.with_name(source.stem + ".inspection.json")
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    print(f"\nInspection report written to: {output}")


if __name__ == "__main__":
    main()
