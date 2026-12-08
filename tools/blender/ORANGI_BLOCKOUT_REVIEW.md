# Orangi Street Blockout — Review Checklist

This checklist is for the first visual inspection of
`generate_orangi_blockout.py`.

## Current status

- [x] Procedural Blender blockout script committed.
- [x] Renderer compatibility block formatting fixed and verified in the repository.
- [ ] Script executed successfully in Blender.
- [ ] First preview render inspected.
- [ ] Scale and proportions reviewed against real-world references.
- [ ] Revised layout approved as a design prototype.

**Important:** The scene is an illustrative greybox, not a surveyed reconstruction of Orangi Town. Do not label it geographically accurate.

## First run

1. Open Blender 3.6 or newer.
2. Switch to the **Scripting** workspace.
3. Open `tools/blender/generate_orangi_blockout.py`.
4. Run the script.
5. Inspect the scene in the viewport before rendering.
6. Press **F12** to render.
7. Save the scene as `orangi_street_blockout_v001.blend`.
8. Keep the render as `orangi_blockout_preview.png`.

## What to inspect

### Street proportions
- Does the 12 m carriageway feel too wide, too narrow, or plausible for the intended street type?
- Do the 2.2 m sidewalks leave believable pedestrian space?
- Are kerbs and road markings visible without dominating the scene?
- Does the cross-street opening read clearly?

### Buildings and frontage
- Do the low-rise masses feel varied rather than like repeated boxes?
- Are shopfronts visibly facing the road?
- Do the signboards, shutters, windows, and parapets sit on the correct faces?
- Are there obvious gaps, overlaps, or floating objects?
- Do building heights create a believable street enclosure?

### Street life and readability
- Is there enough open sidewalk space for pedestrians, vendors, parked motorcycles, and other future props?
- Are streetlights and trees placed without blocking the main route?
- Can a future player character and vehicle fit through the street comfortably?

### Camera and render
- Can the full street layout be understood from the camera?
- Are building fronts visible enough to judge their proportions?
- Is the lighting clear enough to reveal intersections and object placement?

## First-pass acceptance criteria

The first blockout is ready for iteration when:

- The script runs without errors in the installed Blender version.
- The scene contains a continuous road, both sidewalks, building masses on both sides, and the cross-street opening.
- No major geometry is visibly floating, buried, or facing the wrong direction.
- The preview communicates the street's overall scale and layout.
- All dimensions remain explicitly marked as provisional until checked against reliable local references.

## Next iteration — do not add yet

After the first render is reviewed, decide whether to add:
- a more irregular frontage and alley openings;
- simple vendor stalls and utility poles;
- parked motorcycles and cars as scale references;
- balconies, water tanks, rooftop rooms, cables, and service details;
- a player-height reference mannequin and vehicle-width guide.

These are candidates, not assumptions about every Orangi street. Add details only when they suit the chosen reference street.

## Evidence to keep

For each revision, retain:
- the `.blend` scene;
- the preview render;
- Blender version;
- a short note describing what changed;
- unresolved scale or reference questions.

Suggested version names: `v001`, `v002`, `v003`.
