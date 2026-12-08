# Orangi Frontage Composition Blueprints — v0.1

**Status:** Pre-modelling design specification  
**Scope:** Three reusable building-frontage compositions for the first neighbourhood greybox  
**Geographic status:** Karachi-inspired design studies, not measured or surveyed Orangi buildings  
**Engine status:** Engine-independent; no 3D meshes have yet been created or validated

## Purpose

Turn the modular environment kit into three concrete assembly recipes. These recipes are intended to prevent the first neighbourhood from becoming a row of identical boxes while keeping the asset set small and reusable.

All dimensions in this document are provisional modelling placeholders. They are not claims about actual Orangi building dimensions. Replace them after reference collection and in-engine scale checks.

## Shared assembly convention

- Use metres and apply transforms before export.
- Keep structural wall pieces separate from doors, shutters, windows, balconies, gates, signs, and awnings.
- Keep the ground-floor frontage and upper-floor modules independently replaceable.
- Keep signboards blank in the first pass.
- Use separate objects for gameplay-relevant doors and gates so they can later receive collision, interaction, and animation.
- Do not add rooftop props automatically to every building.
- Keep rear and side walls simple until the player can access those spaces.

## Composition A — Commercial frontage

**Role:** Active street edge with small retail or workshop units.

### Assembly recipe

1. One ground-floor wall/base segment.
2. Two ORG-FR-001 shop shutter bays.
3. One narrow ORG-FR-002 residential/service entrance at one end.
4. Two upper-floor ORG-FR-003 window bays, with unequal spacing.
5. One optional ORG-FR-004 balcony bay, offset from the centre.
6. One ORG-SH-001 shade/awning over only one shop bay.
7. One ORG-SG-001 blank signboard per shop bay.
8. A restrained parapet and optional rooftop tank.

### Visual rhythm

- Do not make both shutters identical in width or surrounding trim.
- Keep one bay visually quieter so the frontage does not read as a perfect symmetrical storefront.
- Allow signs and awnings to be removed without changing the wall mesh.
- Keep enough clear space in front of shutters for pedestrian circulation.

### Gameplay checks

- A player should be able to approach each shutter without the awning or signboard becoming collision obstacles.
- The separate entrance must remain readable and accessible.
- Keep shutters as static set dressing initially; only build openable versions if a gameplay requirement is approved.

## Composition B — Residential frontage

**Role:** Quieter street edge with a boundary wall and a distinct household entrance.

### Assembly recipe

1. A run of ORG-ST-001 boundary-wall segments.
2. One ORG-ST-002 metal gate, with separate frame and leaf.
3. One pedestrian entrance or recessed doorway.
4. Two or three upper-floor ORG-FR-003 window bays with varied spacing.
5. Optional ORG-FR-004 balcony bay.
6. A parapet assembled from ORG-RF-001 straight and end pieces.
7. Optional ORG-RF-002 rooftop room and one ORG-UT-001 water tank.

### Visual rhythm

- Make the ground floor more enclosed than the commercial composition.
- Avoid a continuous blank wall: vary gate position, recess depth, and wall segment lengths.
- Keep the upper floor visually related to, but not perfectly aligned with, the ground-floor openings.
- Do not imply this is the protagonist's family home; that building requires a separate brief and confirmed floor plan.

### Gameplay checks

- Gate leaf must have a clear hinge/pivot convention if it will open later.
- Ensure the entrance recess does not trap the player or block navigation.
- Keep the wall/gate collision separate from decorative trim.

## Composition C — Mixed-use corner

**Role:** A corner building that helps a player recognize a junction and gives the street a distinct landmark.

### Assembly recipe

1. Two perpendicular wall runs joined at a corner condition.
2. One ORG-FR-001 shop shutter bay on the primary-facing side.
3. One side-facing entrance using ORG-FR-002.
4. One upper-floor ORG-FR-003 window on each visible side.
5. One optional ORG-FR-004 balcony, placed on only one face.
6. Corner-compatible ORG-SH-001 awning pieces if needed.
7. A blank signboard that faces the primary approach.
8. A parapet corner and restrained rooftop silhouette.

### Visual rhythm

- Make the two street faces different; do not mirror the same façade around the corner.
- Keep the corner mass legible from both approach directions.
- Avoid props that obscure sightlines at the junction.
- Reserve a clean corner condition so this composition can be adapted to different street angles.

### Gameplay checks

- Check vehicle sightlines around the corner.
- Keep the pedestrian path clear around the building edge.
- Avoid placing a gate or doorway directly inside the vehicle turning envelope.

## Suggested first modelling order

1. Build one reusable wall panel and one corner panel.
2. Build one shutter bay and one residential entrance.
3. Build one window bay and one balcony bay.
4. Assemble Composition A and check the module joins.
5. Reuse the same kit to assemble Composition B.
6. Create the corner-specific pieces for Composition C.
7. Review all three from eye level and overhead before adding decorative props.

## Naming and hierarchy

Suggested object naming examples:

- ORG-FR-001_ShutterBay_A
- ORG-FR-002_ResidentialEntry_A
- ORG-FR-003_WindowBay_A
- ORG-FR-004_BalconyBay_A
- ORG-ST-001_BoundaryWall_Straight
- ORG-ST-002_MetalGate_Leaf
- ORG-RF-001_Parapet_Corner
- ORG-SG-001_BlankSignboard_A

Keep the composition root separate from its child modules so each building can be moved, duplicated, or replaced as a unit.

## Acceptance checklist

A composition is ready for the first in-engine environment test when:

- all module joins are clean from street-level and overhead views;
- commercial and residential ground-floor rhythms are clearly different;
- the corner composition reads from both street approaches;
- door, gate, and shutter objects can be isolated from static structure;
- no blank sign has been replaced with an unverified real business name;
- collision and pedestrian clearance have been reviewed;
- dimensions have been checked against human and vehicle proxies;
- the design has been tested in the selected engine.

## Explicitly not completed yet

This document does not mean that any of the three compositions have been modelled, rendered, imported, or tested. Blender execution remains blocked on the current PC by its graphics/OpenGL compatibility issue. These are build recipes to use when a compatible modelling environment is available.
