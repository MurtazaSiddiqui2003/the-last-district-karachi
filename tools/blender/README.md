# Orangi Street Blockout — Blender Starter

This folder contains the first **visible 3D environment prototype** for *The Last District: Karachi*.

## What it creates

- A 92 m street segment with a 12 m carriageway and 2.2 m sidewalks
- Kerbs and simple worn road markings
- Mixed-use, low-rise placeholder buildings on both sides
- Ground-floor shutter/shopfront placeholders and upper-floor windows
- Rear boundary walls, a few trees, and streetlights
- A camera and lighting setup for a quick overview render

## Run it

1. Install/open Blender 3.6 or newer.
2. Switch to the **Scripting** workspace.
3. Open `generate_orangi_blockout.py`.
4. Press **Run Script**.
5. Press **F12** to render. The preview is written beside the current .blend file as `orangi_blockout_preview.png`.
6. Save the scene as `orangi_street_blockout_v001.blend`.

## Important accuracy note

This is a **greybox scale/proportion prototype**, not a surveyed reconstruction of a real Orangi street. The street width, block lengths, building dimensions, and placements are provisional design values chosen to create a useful first scene. They must be replaced or adjusted against verified street-level references and accepted geographic data before the scene is described as geographically faithful.

Do not use this sample as a legal boundary, navigation network, or final road layout. Keep real-world geography separate from fictional buildings and story locations.

## Next visual milestone

Once the scene is generated, inspect it from street level and overhead. Then replace the placeholder frontage with a small set of reusable Karachi-inspired modules: shop shutter, residential entrance, balcony, parapet, rooftop room, utility pole, wall/gate, and signage. Only after we have a verified location should we anchor the blockout to a real street.


---

## Connected neighbourhood greybox

A second, larger prototype generator is available:

- `generate_orangi_neighborhood.py`
- Creates a provisional connected street network with a local spine, two connectors, a north cross street, a narrow pedestrian lane, a pocket-space placeholder, and low-rise building masses.
- Intended for testing neighbourhood connectivity and scale, not for representing surveyed Orangi geography.

### Run the connected prototype

1. Open Blender 3.6 or newer.
2. Switch to the **Scripting** workspace.
3. Open `generate_orangi_neighborhood.py`.
4. Press **Run Script**.
5. Inspect the scene from overhead and at street level.
6. Press **F12** to render. The preview path is `orangi_neighborhood_blockout_preview.png` beside the current .blend file.
7. Save as `orangi_neighborhood_blockout_v001.blend`.

The connected prototype is a separate scene generator; it does not replace the original single-street script. Its road widths, street arrangement, building positions, and pocket space are provisional gameplay-design assumptions. They must not be labelled as actual Orangi street geometry.


---

## Hardware compatibility note — December 2026

A local test on the project's current development PC produced Blender's **Unsupported Graphics Card Configuration** message: the installed graphics stack does not expose the OpenGL 4.3 support required by Blender 5.3.

Trying Blender 3.6 is not a guaranteed workaround. Blender 3.6 has a lower OpenGL baseline (3.3), but it still depends on a working graphics driver that exposes a compatible OpenGL version. A version downgrade cannot repair a missing or incompatible driver by itself.

Until the exact GPU model and installed driver are identified, treat local Blender execution as **blocked / unverified**. Do not claim either generator has been run successfully on this machine. Keep the scripts and scene design work moving, but do not add heavy visual complexity based on uninspected renders.

The project can continue through geography research, modular-kit specifications, road-network planning, asset naming, and engine-independent documentation. Return to Blender execution after the hardware/driver compatibility is diagnosed or a compatible machine is available.
