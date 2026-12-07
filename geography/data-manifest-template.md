# GIS Data Manifest Template

Use one manifest record per source dataset. Keep this record beside the untouched source file or in the project data catalogue. Never overwrite source metadata when creating processed derivatives.

## Dataset identity

- Dataset ID:
- Dataset title:
- Publisher / custodian:
- Responsible department / contact:
- Source URL:
- Retrieval date (YYYY-MM-DD):
- Publication / version date:
- Effective date of geography:
- Administrative reference / notification:
- Geographic coverage:
- Administrative level:
- Geometry type:
- File format:
- Feature count:
- Attribute schema / code list:

## Coordinate reference and quality

- Source CRS name:
- Source EPSG code (if known):
- Datum:
- Units:
- Scale / nominal resolution:
- Positional accuracy:
- Topology status:
- Known gaps / overlaps / slivers:
- Known exclusions or disputed boundaries:

## Rights and permitted use

- License name:
- License URL / document:
- Attribution text:
- Commercial use permitted? (yes / no / unclear):
- Modification permitted? (yes / no / unclear):
- Redistribution in a shipped game permitted? (yes / no / unclear):
- Derived-data terms:
- Required MOU / written approval:
- Fees / restrictions:
- Verification evidence (email, letter, license file, portal notice):

**Do not ingest into the production data store while commercial-use or redistribution terms are unclear.**

## Processing lineage

- Original filename:
- Original file checksum (SHA-256):
- Import date:
- Import tool and version:
- Processing steps:
- Output filename:
- Output CRS:
- Simplification / generalization parameters:
- Manual edits:
- Source-to-output lineage:
- Operator / reviewer:

## Project assessment

- Intended project layer:
- Intended use in game:
- Confidence (high / medium / low):
- Validation status (unreviewed / comparison only / approved):
- Compared against:
- Known discrepancies:
- Approval decision:
- Approval date:
- Reviewer notes:

## Separation rules

1. Keep raw source files immutable and in their original CRS.
2. Store processed GIS derivatives separately from raw inputs.
3. Store game-specific edits, fictionalization and simplification separately from both raw and clean GIS data.
4. Never replace a source boundary with an unlabelled hand-edited version.
5. Preserve license and attribution evidence with the dataset.
6. A public web map, screenshot or downloadable file is not automatically permission to scrape, adapt or redistribute its underlying data.
7. Do not store private ownership records, CNIC-linked data, household-level census data, or sensitive census-block coordinates in this project.
