# Orangi Modular Environment Kit — v0.1

**Status:** Design specification  
**Purpose:** Define a small reusable environment kit before detailed modelling begins.  
**Geographic status:** Karachi-inspired production modules, not measured reconstructions of specific Orangi buildings.  
**Engine status:** Engine-independent; final mesh, collision, material, and LOD implementation remains pending.

## 1. Design principles

1. Build a small number of flexible modules before making unique buildings.
2. Keep structural pieces separate from replaceable visual details.
3. Support irregular frontage combinations; avoid a repeated, perfectly uniform street wall.
4. Keep signs blank until their language, spelling, and placement are reviewed.
5. Do not imply that a fictional shop, household, or business is real.
6. Keep dimensions provisional until checked against reliable street references and human/vehicle scale.

## 2. First module family

| ID | Module | Initial design role | Notes |
|---|---|---|---|
| ORG-FR-001 | Shop shutter bay | Ground-floor retail/workshop opening | Separate shutter, frame, and wall pieces |
| ORG-FR-002 | Residential entrance | Door and recessed entry | Allow gates and boundary walls as variants |
| ORG-FR-003 | Window bay | Upper-floor window opening | Separate frame, sill, grille, and wall |
| ORG-FR-004 | Balcony bay | Small projecting balcony | Optional railing and shade |
| ORG-RF-001 | Parapet segment | Roof-edge boundary | Straight, corner, and end pieces |
| ORG-RF-002 | Rooftop room | Small roof-level enclosure | Modular walls, door, and roof |
| ORG-UT-001 | Water tank | Rooftop utility prop | Separate tank and support/base |
| ORG-UT-002 | Utility pole | Street utility prop | Keep wires as separate optional assets |
| ORG-ST-001 | Boundary wall | Residential edge | Straight, corner, gate-opening variants |
| ORG-ST-002 | Metal gate | Vehicle/pedestrian entrance | Separate frame and moving leaf |
| ORG-SG-001 | Blank signboard | Replaceable shop signage | No generated real-world shop names |
| ORG-SH-001 | Shade/awning | Ground-floor frontage detail | Straight and corner variants |

## 3. Assembly rules

- A shop frontage should be assembled from a wall segment plus one or more shutter/door/window openings; do not model every shop as a unique monolithic mesh.
- Residential frontage should have a different rhythm from commercial frontage: more boundary wall, gates, and fewer open shop bays.
- Upper floors can reuse window and balcony modules, but vary spacing, depth, and combinations.
- Rooftops should be composed from parapets, rooftop rooms, tanks, and occasional utility details. Do not place every prop on every roof.
- Street props must be independently placeable so they can be removed for collision, performance, or gameplay tests.

## 4. Asset construction requirements

When modelling becomes available, each reusable module should have:

- a consistent origin/pivot convention;
- real-world units and a documented provisional bounding size;
- a simple collision representation where needed;
- material slots kept to a practical minimum;
- no hidden internal faces where modules join;
- naming that follows the IDs in this document;
- a simple low-detail variant or instancing plan for repeated street use.

Do not finalize polygon budgets, texture resolution, or LOD distances until the target engine, hardware, camera distance, and performance budget are known.

## 5. First assembly test

The first kit test should create only three small frontage compositions:

1. **Commercial:** two shop bays, one residential entrance, and an upper-floor window/balcony combination.
2. **Residential:** boundary wall, gate, recessed entrance, and varied upper-floor windows.
3. **Mixed-use corner:** one shop bay wrapping a corner, a side entrance, and a restrained rooftop silhouette.

Review each from street level and overhead. Check whether the modules create believable variation without relying on decorative clutter.

## 6. Deferred decisions

The following remain open until references and engine constraints are available:

- exact dimensions and proportions;
- final mesh topology and polygon budgets;
- material and texture workflow;
- collision and navigation setup;
- LOD/HLOD strategy;
- lighting and weather response;
- final signage language and text;
- which modules are unique to Orangi versus shared across Karachi.

## 7. Acceptance criteria

The first modular kit is ready for a production prototype when:

- all modules have documented dimensions and pivots;
- straight, corner, and end conditions assemble without visible gaps;
- commercial and residential compositions are visibly distinguishable;
- collision does not block intended doors or sidewalks;
- blank signage can be replaced without editing the wall mesh;
- the kit has been reviewed in the target engine at street level.

**Important:** This document is a build specification, not evidence that the modules have already been modelled or tested.
