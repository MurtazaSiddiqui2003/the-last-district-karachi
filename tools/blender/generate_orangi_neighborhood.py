"""The Last District: Karachi — connected neighbourhood greybox.

Run in Blender 3.6+ via the Scripting workspace.
Creates a PROVISIONAL, non-geographic street-network prototype:
- one local spine;
- two connecting cross streets;
- one narrow pedestrian lane;
- a small pocket-space placeholder;
- simple low-rise building masses and street furniture.

This is NOT a surveyed reconstruction of Orangi Town.
All dimensions and placements are gameplay blockout assumptions in metres.
"""
import bpy
from mathutils import Vector

# ---------------------------------------------------------------------------
# Scene setup and materials
# ---------------------------------------------------------------------------
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

def make_material(name, color):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.88
    return mat

ROAD = make_material("Road | charcoal asphalt", (0.105, 0.115, 0.12))
WALK = make_material("Footpath | concrete", (0.43, 0.43, 0.40))
KERB = make_material("Kerb | worn pale concrete", (0.68, 0.66, 0.59))
SAND = make_material("Facade | warm sand", (0.62, 0.51, 0.38))
CREAM = make_material("Facade | faded cream", (0.72, 0.67, 0.56))
BLUE = make_material("Facade | faded blue", (0.35, 0.45, 0.49))
DARK = make_material("Shop shutter | dark metal", (0.12, 0.14, 0.15))
GLASS = make_material("Window | muted blue glass", (0.18, 0.30, 0.33))
WHITE = make_material("Marking | worn white", (0.78, 0.76, 0.68))
GREEN = make_material("Tree | dusty green", (0.22, 0.32, 0.21))
METAL = make_material("Street furniture | metal", (0.12, 0.14, 0.15))
PLAZA = make_material("Pocket space | compacted earth", (0.48, 0.42, 0.32))

def cube(name, loc, dims, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat:
        obj.data.materials.append(mat)
    if bevel:
        mod = obj.modifiers.new("Small edge bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 2
    return obj

def road_x(name, x1, x2, y, width):
    length = x2 - x1
    cube(name, ((x1 + x2) / 2, y, -0.12), (length, width, 0.24), ROAD)
    for side in (-1, 1):
        sy = y + side * (width / 2 + 1.1)
        cube(name + " | footpath", ((x1 + x2) / 2, sy, 0.08),
             (length, 2.2, 0.40), WALK)
        cube(name + " | kerb", ((x1 + x2) / 2, y + side * width / 2, 0.22),
             (length, 0.18, 0.28), KERB)

def road_y(name, x, y1, y2, width):
    length = y2 - y1
    cube(name, (x, (y1 + y2) / 2, -0.12), (width, length, 0.24), ROAD)
    for side in (-1, 1):
        sx = x + side * (width / 2 + 1.1)
        cube(name + " | footpath", (sx, (y1 + y2) / 2, 0.08),
             (2.2, length, 0.40), WALK)
        cube(name + " | kerb", (x + side * width / 2, (y1 + y2) / 2, 0.22),
             (0.18, length, 0.28), KERB)

# ---------------------------------------------------------------------------
# Connected street network — intentionally simple gameplay topology
# ---------------------------------------------------------------------------
# Main local spine, two north-south connectors, and one cross connection.
road_x("LOCAL SPINE | 12m", -70, 70, 0, 12)
road_y("WEST CONNECTOR | 8m", -25, -55, 55, 8)
road_y("EAST CONNECTOR | 8m", 30, -55, 55, 8)
road_x("NORTH CROSS STREET | 8m", -25, 30, 34, 8)

# Pedestrian lane links the spine to the north cross street and pocket space.
road_y("PEDESTRIAN LANE | 4m", 2, 6, 44, 4)

# Main-spine centre dashes.
for x in range(-62, 66, 12):
    cube("Worn centre dash", (x, 0, 0.015), (5.0, 0.13, 0.025), WHITE)

# ---------------------------------------------------------------------------
# Building masses. Coordinates are intentionally hand-authored and provisional.
# Each frontage faces a street; this is not a cadastral parcel layout.
# ---------------------------------------------------------------------------
facades = [SAND, CREAM, BLUE, SAND, CREAM, BLUE]
def frontage_x(label, x, y, width, depth, height, facade):
    # Long face runs along X; building sits north/south of the main spine.
    cube(label + " | building mass", (x, y, height / 2),
         (width, depth, height), facade, 0.06)
    face_y = y - (1 if y > 0 else -1) * (depth / 2 + 0.07)
    cube(label + " | shop shutter", (x, face_y, 1.35),
         (width * 0.52, 0.12, 2.25), DARK, 0.02)
    cube(label + " | signboard placeholder", (x, face_y, 2.75),
         (width * 0.70, 0.16, 0.55), KERB, 0.02)
    for offset in (-width * 0.25, width * 0.25):
        cube(label + " | upper window", (x + offset, face_y, 4.4),
             (1.2, 0.14, 1.2), GLASS, 0.02)
    cube(label + " | roof parapet", (x, y, height + 0.28),
         (width, depth, 0.56), facade, 0.03)

# Main spine frontage rows. Gaps near connectors preserve junction visibility.
main_frontages = [
    (-57, -14, 10, 8, 8.0), (-42, -14, 11, 9, 10.0),
    (-8, -14, 10, 8, 7.5), (9, -14, 12, 9, 10.5),
    (48, -14, 11, 8, 8.5), (62, -14, 9, 8, 7.5),
    (-57, 14, 10, 8, 8.5), (-42, 14, 11, 9, 10.0),
    (-8, 14, 10, 8, 7.5), (9, 14, 12, 9, 10.5),
    (48, 14, 11, 8, 8.5), (62, 14, 9, 8, 7.5),
]
for i, (x, y, width, depth, height) in enumerate(main_frontages):
    frontage_x("Spine frontage %02d" % (i + 1), x, y, width, depth,
               height, facades[i % len(facades)])

# Simpler residential masses along the connector streets.
def frontage_y(label, x, y, width, depth, height, facade):
    # Long face runs along Y; front is oriented toward the street.
    cube(label + " | building mass", (x, y, height / 2),
         (depth, width, height), facade, 0.06)
    face_x = x - (1 if x > 0 else -1) * (depth / 2 + 0.07)
    cube(label + " | entrance placeholder", (face_x, y, 1.25),
         (0.14, 1.6, 2.2), DARK, 0.02)
    for offset in (-width * 0.25, width * 0.25):
        cube(label + " | upper window", (face_x, y + offset, 4.2),
             (0.14, 1.15, 1.15), GLASS, 0.02)
    cube(label + " | roof parapet", (x, y, height + 0.28),
         (depth, width, 0.56), facade, 0.03)

for i, x in enumerate((-35.5, -14.5, 40.5, 55.5)):
    for j, y in enumerate((-43, -25, 17, 51)):
        # Keep the upper cross-street junctions and plaza approach open.
        if y == 17 and x in (-16, 39):
            continue
        frontage_y("Connector frontage %02d" % (i * 4 + j + 1),
                   x, y, 9, 7, 7.5 + ((i + j) % 3), facades[(i + j) % len(facades)])

# Small pocket-space placeholder beside the pedestrian lane.
cube("Neighbourhood pocket space", (13, 49, -0.03), (20, 14, 0.12), PLAZA)
for x, y in [(7, 47), (18, 47), (7, 53)]:
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.18, depth=2.4,
                                        location=(x, y, 1.2))
    bpy.context.object.name = "Pocket space | tree trunk"
    bpy.context.object.data.materials.append(METAL)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.0,
                                          location=(x, y, 2.7))
    canopy = bpy.context.object
    canopy.name = "Pocket space | tree canopy"
    canopy.scale = (1.15, 1.0, 1.2)
    canopy.data.materials.append(GREEN)

# A few streetlights on the main spine, away from junction centres.
for i, x in enumerate((-61, -45, -7, 13, 47, 63)):
    side = -1 if i % 2 == 0 else 1
    y = side * 8.0
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.08, depth=6.8,
                                        location=(x, y, 3.4))
    bpy.context.object.name = "Streetlight pole"
    bpy.context.object.data.materials.append(METAL)
    cube("Streetlight arm", (x, y - side * 0.55, 6.65),
         (0.12, 1.1, 0.12), METAL)
    cube("Streetlight head", (x, y - side * 1.1, 6.55),
         (0.35, 0.5, 0.16), WHITE)

# ---------------------------------------------------------------------------
# Camera, lighting, and render settings
# ---------------------------------------------------------------------------
bpy.ops.object.camera_add(location=(105, -125, 105))
camera = bpy.context.object
camera.name = "Neighbourhood overview camera"
target = Vector((0, 5, 0))
camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()
camera.data.lens = 48
bpy.context.scene.camera = camera

bpy.ops.object.light_add(type="AREA", location=(0, -5, 95))
light = bpy.context.object
light.name = "Large softbox"
light.data.energy = 9000
light.data.shape = "DISK"
light.data.size = 80

scene = bpy.context.scene
try:
    scene.render.engine = "BLENDER_EEVEE_NEXT"
except TypeError:
    scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 1600
scene.render.resolution_y = 1200
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = "//orangi_neighborhood_blockout_preview.png"
scene.world.color = (0.12, 0.12, 0.12)

bpy.ops.object.select_all(action="DESELECT")
print("The Last District: Karachi — connected neighbourhood greybox created.")
print("Prototype extents: approx. 140m east-west x 110m north-south.")
print("Reminder: conceptual topology only; not surveyed Orangi geography.")
