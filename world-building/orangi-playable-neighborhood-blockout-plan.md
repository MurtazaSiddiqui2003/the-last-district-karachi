# Orangi Playable-Neighbourhood Blockout Plan

**Status:** Proposed greybox layout for a first connected-neighbourhood prototype  
**Geographic status:** Not a surveyed or geographically faithful Orangi map  
**Purpose:** Test street connectivity, scale, navigation, and the relationship between streets and building frontage before committing to detailed art.

## 1. Design rule

Build a small connected piece of city, not a collection of disconnected showcase streets.

The first prototype should let a player:
- enter from one edge;
- follow a primary local street;
- turn into at least two secondary streets;
- discover a narrow lane or pedestrian cut-through;
- reach a small neighbourhood open space or commercial corner;
- return to the starting point by a different route.

This is a gameplay and production test. The eventual road layout must be rebuilt or adjusted against accepted geographic references. Do not present this conceptual topology as an actual Orangi street plan.

## 2. Proposed greybox topology

Use a deliberately simple connected network for the first test:

- **One local spine:** the most legible route through the prototype.
- **Two cross-street connections:** create alternate routes and visible junctions.
- **One short side street:** tests a quieter residential frontage.
- **One narrow lane:** tests pedestrian-scale navigation and building spacing.
- **One small pocket space:** a placeholder for a corner gathering area, not a claim about a real park or square.
- **Perimeter connections:** leave at least two edges open so the test area can later connect to additional neighbourhood tiles.

Avoid a perfect rectangular grid as a final design assumption. Karachi neighbourhoods contain varied street patterns; the final network should follow evidence and selected real-world references.

## 3. Provisional street typologies

All widths below are **prototype starting values**, not measurements of a real Orangi street.

| Type | Initial greybox width | Intended test |
|---|---:|---|
| Local spine | 12 m carriageway | Two-way vehicle movement, roadside activity |
| Secondary street | 8 m carriageway | Slower local traffic and frontage |
| Narrow lane | 4–5 m clear width | Pedestrian movement and restricted vehicle access |
| Sidewalk | 1.5–2.2 m | Pedestrian clearance; vary by street type |

Widths must be reviewed in-engine with a human-scale reference and a vehicle-width reference. Do not force sidewalks onto every lane if the selected real-world reference does not support them.

## 4. Building-frontage variation

The first neighbourhood should not look like repeated identical boxes. Use a mix of:
- ground-floor shops and small workshops on selected active frontages;
- residential entrances and boundary walls on quieter streets;
- varied two- and three-storey masses;
- occasional balconies, rooftop rooms, parapets, water tanks, and utility details;
- gaps for lanes, gates, and service access where supported by references.

Keep signage as blank placeholders until language, wording, and placement can be reviewed. Do not invent real shop names or portray fictional businesses as actual local businesses.

## 5. Navigation and scale checks

Before adding detailed art, test:

- Can a player walk the full loop without getting trapped?
- Can a standard car traverse the intended vehicle streets?
- Are turns wide enough for the target vehicle class?
- Can two vehicles pass where the street is intended to support two-way traffic?
- Do building corners block sightlines in a way that feels intentional?
- Are pedestrian routes continuous and readable?
- Can future mission destinations be approached from more than one direction?
- Are there clear transition points for later neighbourhood expansion?

Use temporary human and vehicle proxies. Do not tune the street around a single camera angle.

## 6. Suggested blockout landmarks

These are functional placeholders, not fixed story locations:

1. A small commercial corner.
2. A residential frontage with a gated entrance.
3. A workshop or service frontage.
4. A narrow pedestrian lane.
5. A neighbourhood pocket space.
6. A road edge that visibly continues beyond the prototype.

The protagonist's family home and safehouse should be placed only after the playable-area layout and story access requirements are reviewed. Their exact building layout remains undecided.

## 7. Production sequence

1. Verify the existing single-street Blender generator runs and inspect its first render.
2. Correct its scale and frontage placement based on that inspection.
3. Create reusable road and junction modules.
4. Assemble the connected greybox topology described above.
5. Add simple human-height and vehicle-width references.
6. Walk and drive the layout in the eventual game engine.
7. Replace provisional geometry with geography and street references as they are accepted.
8. Only then begin detailed façade work and selected interiors.

## 8. Acceptance gate

The connected-neighbourhood prototype is ready for a first gameplay test when:
- all intended streets connect without accidental gaps;
- at least two routes link the entry and exit edges;
- the narrow lane has a clear pedestrian use case;
- vehicle routes have been checked with representative vehicle dimensions;
- building masses do not unintentionally block roads or entrances;
- all provisional measurements and unverified geography are clearly labelled.

**Do not call this the Orangi map.** It is a connected street-network prototype intended to help us discover what the first playable neighbourhood needs to support.
