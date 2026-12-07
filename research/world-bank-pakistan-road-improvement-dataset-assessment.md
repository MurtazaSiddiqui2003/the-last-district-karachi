# World Bank Pakistan Road Improvement Dataset — Karachi Reference Assessment

**Review date:** 2026-12-08  
**Status:** Licensed historical cross-check candidate; not a street-network source.

## Dataset identity

- Catalog: https://datacatalog.worldbank.org/search/dataset/0067214/pakistan-road-improvement-dataset-2000-2020
- Publisher: World Bank Group, Development Impact Department (DECDI).
- Temporal coverage: 2000–2020.
- Stated license: Creative Commons Attribution 4.0 (CC BY 4.0).
- Geographic coverage: major roads across Pakistan.
- Catalog metadata updated: 2026-11-09.
- Catalog contact: data@worldbank.org.

The catalog describes approximately 20,900 km of mapped road lines, including motorways and trunk roads in OpenStreetMap plus other National Highway Authority roads. The data records annual road existence and condition/improvement categories, including paved/unpaved, unusable, improved or expanded. The catalog says research assistants coded road conditions from historical high-resolution satellite imagery at points approximately 5 km apart along each road, with some missing years interpolated.

## Available formats

The catalog lists GeoJSON line files in WGS84, including:
- Annual panel (approximately 137.7 MB).
- 2-year grouped panel (approximately 65.6 MB).
- 4-year grouped panel (approximately 32.8 MB).
- 5-year grouped panel (approximately 26.2 MB).
- 10-year grouped panel (approximately 13.1 MB).
- Documentation PDF (approximately 594.7 KB).

## Suitability for The Last District: Karachi

This dataset may help identify and cross-check major corridors and historical road investment/change. It is **not** a complete Karachi street network: its coverage is major roads across Pakistan, not every local street, lane, alley, service road or access path.

The temporal attributes are historical through 2020. The approximate 5 km observation spacing and nearest-point assignment mean segment-level condition labels should not be treated as precise engineering surveys or current surface-condition truth.

Potential uses:
- Cross-check major motorway, national-highway and trunk-road alignments.
- Identify corridors with historically documented paving, improvement or expansion.
- Compare broad road presence and historical changes against the 2017 Karachi EO4SD network and newer OSM.
- Add historical context to road hierarchy research.

Do not use it to:
- Generate a complete playable street graph.
- Infer present-day road surface condition.
- Infer lane counts or exact carriageway geometry from the condition panel.
- Replace local road validation or current official road inventories.

## Licensing and handling

The World Bank catalog states CC BY 4.0. Preserve dataset title, publisher, version/date, catalog URL, license URL and required attribution in the project data manifest. Inspect the downloaded documentation and file-level notices before production use; the catalog license statement is not a substitute for reviewing resource-specific notices.

## Acquisition status

The catalog page and metadata were reviewed. The GeoJSON archives and documentation have **not** been downloaded or inspected in this session. No geometry has been imported into the repository or GIS project.

## Decision

**Keep as a secondary historical reference.** Prioritize the Karachi-specific 2017 EO4SD network for local road geometry and current OSM/official sources for newer street coverage. Use this national dataset only for major-corridor comparison and historical road-change context.

## References

- World Bank dataset catalog: https://datacatalog.worldbank.org/search/dataset/0067214/pakistan-road-improvement-dataset-2000-2020
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
