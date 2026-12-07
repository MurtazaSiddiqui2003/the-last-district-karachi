# ArcGIS Karachi District Layer — Provenance Review

**Review date:** 2026-12-08  
**Status:** Unverified third-party comparison candidate; not approved for project data use.

## Candidate service

- FeatureServer: https://services3.arcgis.com/iuNbZYJOrAYBrPyC/ArcGIS/rest/services/Karachi_Map_WFL1/FeatureServer
- Layer directory: https://services3.arcgis.com/iuNbZYJOrAYBrPyC/ArcGIS/rest/services/Karachi_Map_WFL1/FeatureServer/layers
- District polygon layer: `Karachi_districts`, layer ID 2.

## What the published layer metadata confirms

The REST layer directory identifies layer 2 as a polygon feature layer with seven district categories: Central, East, Kaemari, Korangi, Malir, South and West. Its attributes include `District`, `Town`, `Shape__Area` and `Shape__Length`. The declared spatial reference is WKID 102100 / Web Mercator (3857). The layer's last-edit timestamp is 2025-05-02 23:49:46; the service metadata does not state the timezone.

The metadata response leaves the Description and Copyright Text fields blank. It does not identify the source authority, data custodian, survey or publication date, positional accuracy, boundary effective date, or reuse license.

## Provenance investigation outcome

The service root metadata endpoint using `?f=pjson` could not be retrieved in the research environment. Web searches for the exact service title and service identifier did not establish a reliable ArcGIS Online item page, owner identity, source project, or authoritative publisher. The ArcGIS REST services directory confirms that the service is hosted under an ArcGIS organization endpoint, but that alone does not identify the data author or establish rights.

The district layer is therefore **not cleared for download, redistribution, modification, or commercial incorporation**. A public REST endpoint is not evidence of an open license.

## Data-safety boundary

The same service directory lists household-level point layers and a household-statistics table. Those layers are outside this project's requirements and were not queried or extracted. Do not inspect, download, copy, or incorporate household-level records or statistics. The only layer considered in this review is polygon layer 2, and even that remains unapproved pending provenance and licensing.

## Project decision

Retain this service only as a documented lead for possible visual comparison after its source and terms are established. Do not treat it as canonical Karachi district geometry, do not trace or derive game geography from it, and do not use its geometry in a commercial build at this stage.

## Exact follow-up required

1. Identify the ArcGIS Online item ID and owner account for the service, using a reliable item page or confirmation from the publisher.
2. Obtain the original dataset citation, source agency, creation/update history, boundary reference date, and methodology.
3. Obtain written reuse terms that explicitly cover modification and incorporation into an internationally distributed commercial video game, including attribution and redistribution obligations.
4. Confirm that the polygon layer represents the current seven-district administrative arrangement and clarify the West–Keamari boundary.
5. Only after approval, acquire the polygon layer and run geometry validity, topology, coverage, and edge-comparison checks against independently sourced official records.

## References

- ArcGIS REST layer directory: https://services3.arcgis.com/iuNbZYJOrAYBrPyC/ArcGIS/rest/services/Karachi_Map_WFL1/FeatureServer/layers
- ArcGIS REST service directory: https://services3.arcgis.com/iuNbZYJOrAYBrPyC/ArcGIS/rest/services

## Conclusion

This candidate confirms that a seven-category Karachi district polygon layer exists in a public ArcGIS REST service. It does **not** establish that the polygons are official, current, accurate, or licensed for commercial use. The project must keep it out of the canonical geography until those questions are answered.
