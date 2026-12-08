"""The Last District: Karachi — Orangi street blockout generator.

Run in Blender 3.6+:
  1. Open Blender > Scripting workspace.
  2. Open this file and press Run Script.
  3. A non-photorealistic, dimensioned greybox scene is created.
  4. Press F12 to render, or save the .blend file.

IMPORTANT: This is a scale/proportion prototype, NOT a surveyed Orangi street.
Replace its layout with verified GIS/street references before calling it geographically accurate.
All dimensions are metres. Z=0 is ground level.
"""
import bpy
import math
from mathutils import Vector

# Clear scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.materials,):
    pass

def material(name, color, roughness=0.85):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
    return mat

asphalt = material("Road | asphalt grey", (0.105, 0.115, 0.12))
concrete = material("Sidewalk | concrete", (0.42, 0.43, 0.41))
building_a = material("Plaster | warm sand", (0.62, 0.52, 0.39))
building_b = material("Plaster | faded cream", (0.72, 0.67, 0.56))
building_c = material("Plaster | muted blue", (0.34, 0.43, 0.48))
dark = material("Shop shutters | charcoal", (0.12, 0.14, 0.15))
glass = material("Shop glass | blue grey", (0.16, 0.29, 0.32), 0.35)
paint = material("Road markings | worn white", (0.78, 0.77, 0.69))
green = material("Tree foliage | dusty green", (0.20, 0.31, 0.20))
trunk = material("Tree trunk", (0.25, 0.17, 0.11))
metal = material("Street furniture | dark metal", (0.10, 0.12, 0.13))

def cube(name, location, scale, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat:
        obj.data.materials.append(mat)
    if bevel:
        mod = obj.modifiers.new("Soft worn edges", "BEVEL")
        mod.width = bevel
        mod.segments = 2
    return obj

def cylinder(name, location, radius, depth, mat, vertices=12):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=location)
    obj = bpy.context.object
    obj.name = name
    if mat:
        obj.data.materials.append(mat)
    return obj

# Street section: 12m carriageway, 2.2m sidewalks, irregular low-rise frontage.
ROAD_LENGTH = 92.0
ROAD_WIDTH = 12.0
SIDEWALK = 2.2

cube("Carriageway | 92m x 12m", (0, 0, -0.12), (ROAD_WIDTH, ROAD_LENGTH, 0.24), asphalt)
for side in (-1, 1):
    x = side * (ROAD_WIDTH / 2 + SIDEWALK / 2)
    cube("Sidewalk", (x, 0, 0.08), (SIDEWALK, ROAD_LENGTH, 0.42), concrete)
    cube("Kerb", (side * (ROAD_WIDTH / 2 + 0.10), 0, 0.28), (0.20, ROAD_LENGTH, 0.35), paint)

# Dashed centre line, intentionally simple blockout markings.
for y in range(-42, 44, 9):
    cube("Worn centre line", (0, y, 0.015), (0.13, 4.0, 0.025), paint)

# Low-rise mixed-use buildings on both sides, with varied frontage widths/heights.
frontages = [
    (-37, 9, 10, 2, building_a), (-23, 11, 12, 3, building_b),
    (-8, 10, 9, 2, building_c), (7, 13, 13, 3, building_a),
    (23, 9, 10, 2, building_b), (37, 11, 14, 3, building_c),
]
for side in (-1, 1):
    for idx, (y, width, height, floors, facade) in enumerate(frontages):
        depth = 8.0 + (idx % 2) * 2.0
        x = side * (ROAD_WIDTH / 2 + SIDEWALK + depth / 2 + 0.8)
        cube(f"Building mass | side {side} | {idx+1}",
             (x, y, height / 2), (depth, width, height), facade, 0.08)
        # Ground-floor shopfront/shutter facing the road.
        # Keep facade details on the building's road-facing plane, not on the sidewalk.
        face_x = side * (ROAD_WIDTH / 2 + SIDEWALK + 0.85)
        cube("Shop shutter / opening", (face_x, y, 1.55),
             (0.10, width * 0.58, 2.55), dark, 0.025)
        cube("Shop signboard placeholder", (face_x, y, 3.05),
             (0.18, width * 0.72, 0.65), paint, 0.025)
        # Repeated upper-floor windows, facing street.
        for floor in range(1, floors):
            z = 3.2 + floor * 2.7
            for offset in (-width * 0.25, width * 0.25):
                cube("Upper window", (face_x, y + offset, z),
                     (0.12, 1.25, 1.25), glass, 0.025)
        # Simple rooftop parapet
        cube("Roof parapet", (x, y, height + 0.35),
             (depth, width, 0.7), facade, 0.04)

# Boundary walls and occasional gates in the rear of the block.
for side in (-1, 1):
    x = side * 19.0
    cube("Rear boundary wall", (x, 0, 1.5), (0.35, ROAD_LENGTH, 3.0), concrete)

# Streetlights on alternating sides.
for i, y in enumerate(range(-35, 40, 18)):
    side = -1 if i % 2 == 0 else 1
    x = side * 8.0
    cylinder("Streetlight pole", (x, y, 4.0), 0.09, 7.8, metal)
    cube("Streetlight arm", (x - side * 0.65, y, 7.65), (1.4, 0.12, 0.12), metal)
    cube("Streetlight head", (x - side * 1.25, y, 7.55), (0.55, 0.35, 0.18), paint)

# Sparse roadside trees to break up the hard frontage.
for side, y in [(-1, -29), (1, -11), (-1, 13), (1, 31)]:
    x = side * 8.0
    cylinder("Tree trunk", (x, y, 1.3), 0.22, 2.6, trunk)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.35, location=(x, y, 3.0))
    canopy = bpy.context.object
    canopy.name = "Tree canopy | blockout"
    canopy.scale = (1.0, 0.9, 1.1)
    canopy.data.materials.append(green)

# A simple junction opening at the near end for future street-network continuation.
cube("Cross street | asphalt", (0, -49, -0.12), (32, 8, 0.24), asphalt)

# Camera and lighting.
bpy.ops.object.camera_add(location=(34, -48, 34))
camera = bpy.context.object
camera.name = "Blockout overview camera"
target = Vector((0, 0, 2))
camera.rotation_euler = (target - camera.location).to_track_quat('-Z', 'Y').to_euler()
camera.data.lens = 42
bpy.context.scene.camera = camera

bpy.ops.object.light_add(type='AREA', location=(0, -8, 42))
light = bpy.context.object
light.name = "Large softbox"
light.data.energy = 4200
light.data.shape = 'DISK'
light.data.size = 32

scene = bpy.context.scene
try:
    scene.render.engine = 'BLENDER_EEVEE_NEXT'
except TypeError:
    scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = 1400
scene.render.resolution_y = 1000
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = "//orangi_blockout_preview.png"
scene.world.color = (0.12, 0.12, 0.12)

# Select nothing; keep the generated scene easy to inspect.
bpy.ops.object.select_all(action='DESELECT')
print("The Last District: Karachi — Orangi street blockout generated.")
print("Dimensions: 92m street length; 12m carriageway; 2.2m sidewalks.")
print("Reminder: illustrative blockout only; replace with verified local geometry.")
