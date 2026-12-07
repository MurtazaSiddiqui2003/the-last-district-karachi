# PBS Spatial Insights & Geospatial Data Access Assessment

**Project:** The Last District: Karachi  
**Review date:** 2026-12-07  
**Status:** Portal identified; direct service endpoints and reusable geometry not verified.

## Executive finding

Pakistan Spatial Insights (PSI) is an official PBS digital-census mapping portal. Its public landing page describes Census 2023 map exploration and advertises selectable geography and reference layers, including districts, tehsils, waterways, roadways, motorways, railways, district layer and tehsil layer.

The portal is useful as a visual and thematic reference. This review did **not** establish a public downloadable vector endpoint, a documented API, or permission to extract and redistribute its underlying geometries. The web inspection tool could read the landing-page content but could not open the interactive application itself.

**Decision:** Treat PSI as a reference viewer only until PBS confirms the underlying layer access, dataset metadata, and reuse rights in writing or publishes an explicit open-data download with terms.

Portal: https://psi.pbos.gov.pk/

## Official PBS GIS capability

PBS's Geography/GIS page says its GIS section maintains administrative and census boundary layers at multiple levels, including district, tehsil, QH/STC, PC/TC, Mauza, urban area and blocks. It also describes GIS labs in eight cities, including Karachi.

Source: https://www.pbs.gov.pk/gis/

This establishes that PBS is a relevant custodian/contact for the administrative layers we need. It does not mean every internal layer is publicly downloadable or licensed for commercial redistribution.

## PSI advertised layers

The public landing page advertises:
- Geography selectors for Pakistan and provinces, including Sindh
- Districts and tehsils
- Waterways
- Roadways
- Motorways
- Railways
- District layer
- Tehsil layer

The page identifies Pakistan Bureau of Statistics as the publisher and Digital Census 2023 as the data source.

Source: https://psi.pbos.gov.pk/

## PBS data dissemination policy: important use restriction

PBS's Data Dissemination page states an open-by-default approach for aggregate statistics, publications, metadata and non-confidential datasets. It also describes a four-tier access classification.

The same page specifically identifies block maps/shapefiles/geographic coordinates, complete census microdata, block-level data, and sampling/area frames among specially classified PBS assets. It also states that Tier 1 and Tier 2 products / Public Use Files carry a standard open government licence permitting commercial and non-commercial reuse with attribution.

The page lists prices for several map products, including district maps showing tehsil/QH/PC and boundary, and says non-confidential standard maps already published in reports for general download remain free. It further says PBS-prepared/maintained/disseminated map products are to be disseminated through PBS Headquarters, with approval and an MOU if required.

Source: https://www.pbs.gov.pk/data-dissemination/

### Interpretation for this project

- Do not infer that PSI's visible layers are open-license downloads.
- Do not scrape the portal, reverse-engineer private services, or bulk-export geometries without authorization.
- Do not use census block boundaries or coordinates in the game.
- A generalized district or subdivision map may be obtainable through a formal request or map-product process, but commercial game use and redistribution must be explicitly addressed.
- Keep any public report map used for visual comparison separate from source geometry used to build the world.
- Preserve PBS attribution and any required notices if permission is granted.

This is a conservative project interpretation, not legal advice. If the policy page is revised or the department supplies a written license/MOU, update this assessment against that controlling document.

## Recommended PBS enquiry

Use the existing draft request as the starting point:
[../research/pbs-gis-data-request-draft.md](pbs-gis-data-request-draft.md)

The enquiry should ask PBS to clarify:
1. Whether generalized Karachi Division district and subdivision boundary vectors can be supplied.
2. Whether the vectors are separate from restricted census-block/area-frame data.
3. Dataset effective date, administrative notification references, CRS/datum, geometry accuracy and metadata.
4. Whether commercial adaptation for a PC video game is permitted.
5. Whether derived geometry can be distributed inside a shipped game build, or whether only a rendered/non-extractable derivative is allowed.
6. Required attribution, disclaimer, MOU, fee and approval conditions.
7. Whether the PSI district/tehsil, waterways, roadways and railways layers have public service endpoints or downloadable equivalents, and what their terms are.

No enquiry has been submitted. The PBS request form requests personal contact information, and submission requires the user's explicit approval.

## What remains unverified

- Interactive map functionality and selected layer behavior
- Underlying GIS service provider and service URLs
- Whether services are public, authenticated, or restricted
- Download/export capability
- Feature-level metadata, geometry vintage, CRS and positional accuracy
- License and redistribution rights for commercial game use

## Next technical step

If PBS provides a service URL or downloadable package with terms, inspect its metadata first, then test a small non-sensitive sample. Do not ingest or redistribute census block geometries. If no suitable official vector is released, build the base road/water/terrain context from separately licensed sources and keep administrative district outlines as a separately sourced reference layer.
