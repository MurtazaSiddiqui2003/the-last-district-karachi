# Pakistan OSM Snapshot Acquisition Manifest — 2026-12-08

**Project:** The Last District: Karachi  
**Prepared:** 2026-12-09  
**Status:** Source snapshot identified; binary not downloaded or committed in this environment.

## 1. Selected snapshot

Use a dated Geofabrik file rather than the moving `latest` alias so the acquisition can be reproduced.

- Provider: Geofabrik Download Server
- Region: Pakistan
- File: `pakistan-261208.osm.pbf`
- Source URL: https://download.geofabrik.de/asia/pakistan/pakistan-261208.osm.pbf
- Companion checksum: https://download.geofabrik.de/asia/pakistan/pakistan-261208.osm.pbf.md5
- Observed listing date: 2026-12-08 snapshot
- Observed size: approximately 151 MB
- Source listing observed: 2026-12-09
- Listing page: https://download.geofabrik.de/asia/pakistan/index.html

Geofabrik's listing showed the dated 2026-12-08 PBF and matching MD5 file. Its current `pakistan-latest.osm.pbf` alias was being updated during inspection, so the dated file is preferred for a stable baseline.

## 2. Acquisition status and limitation

The source and dated filename were verified against Geofabrik's public index. The binary download could not be completed in the research environment because outbound network resolution/download was unavailable. Therefore:

- The PBF is **not** present in this repository.
- No checksum has been verified locally.
- No Karachi clip or extracted GIS layer has been produced from this snapshot.
- Do not describe the dataset as downloaded or processed.

When the binary is acquired, fetch the PBF and its companion MD5 from the URLs above, verify the provider checksum, then calculate and record SHA-256 locally. Preserve the untouched source snapshot in an archive location outside the game runtime.

## 3. Licence and attribution

Geofabrik states that the OpenStreetMap-derived data on its download server are licensed under ODbL 1.0, require acknowledgement of OpenStreetMap as the data source, and that derivative databases must retain the same licence.

- Geofabrik data/licence information: https://www.geofabrik.de/en/data/download.html
- ODbL 1.0: https://opendatacommons.org/licenses/odbl/1-0/
- OSM attribution guidance: https://www.openstreetmap.org/copyright

Before publishing or distributing any derived road database, assess whether the database is an ODbL derivative and what share-alike obligations apply. Do not assume that embedding a derived database in a commercial game automatically avoids those obligations. Seek legal advice for the intended packaging and distribution model.

## 4. Planned extraction workflow

The following is a planned command-line workflow, not a claim that it has already run.

### 4.1 Verify source

```bash
md5sum -c pakistan-261208.osm.pbf.md5
sha256sum pakistan-261208.osm.pbf
```

The MD5 file may contain a filename or path that differs from the local path; adjust the verification command to match its contents and record the exact verified result.

### 4.2 Inspect the PBF header and metadata

```bash
osmium fileinfo -e pakistan-261208.osm.pbf
```

Record the replication timestamp, bounding box, object counts and tool version in the acquisition log.

### 4.3 Extract candidate transport features

Keep the original PBF unchanged. Use a separate working copy and extract all relevant transport-related ways and relations, including roads, paths, railways, waterways, bridges and tunnels. Example initial tag filter:

```bash
osmium tags-filter pakistan-261208.osm.pbf \
  w/highway w/railway w/waterway w/bridge w/tunnel \
  r/route=bus r/route=tram r/route=train \
  -o pakistan-transport-candidates.osm.pbf
```

This is only a candidate filter. Relation completeness and associated stops/stations need separate extraction and validation; do not assume the command alone creates a fully routable network.

### 4.4 Boundary extraction

Do not invent a Karachi city polygon or clip rectangle. First inspect administrative boundary relations and their tags in the source. Record relation IDs, names, admin levels, source date and geometry validity. Compare candidate Karachi Division / district relations with the project's documented administrative reference audit. Where OSM boundary geometry is missing, disputed or incomplete, preserve the uncertainty and seek an authoritative boundary source before clipping.

### 4.5 Export

After the boundary is accepted, clip the relevant feature classes and export to a projected CRS suitable for Karachi metric measurements. Retain source OSM IDs, all relevant tags, provenance and evidence status. Keep the untouched source, clipped working database and game-ready derivative as separate artifacts.

## 5. Required QA before use

- Verify checksum and retain SHA-256.
- Check PBF replication timestamp and coverage.
- Validate administrative relation geometry and topology.
- Confirm that clipping did not truncate ways at the edge without recording that condition.
- Preserve one-way, access, surface, bridge, tunnel, layer, railway and route attributes where present.
- Distinguish geometric crossings from true junctions and grade-separated crossings.
- Count features by geometry type and transport class.
- Report missing/unknown values instead of inferring them.
- Compare against the 2017 World Bank/ESA transport baseline, treating changes as review candidates.
- Preserve OSM attribution and licence/provenance with every derivative.

## 6. Source observations

Geofabrik's Pakistan index page observed on 2026-12-09 listed the 2026-12-08 dated PBF at approximately 151 MB, along with its MD5 companion. Geofabrik describes PBF as pure, unfiltered OSM data for the region, without edit history and without contributor personal metadata.

The Pakistan extract is country-wide. It is not a Karachi-specific download, and the repository should contain only the source snapshot if storage/licensing strategy allows; game runtime should contain only carefully scoped, validated derivatives.

**Next gate:** acquire and checksum the dated PBF, then identify and validate the Karachi administrative relation(s) before clipping.
