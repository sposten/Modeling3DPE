"""Render the guide's pictures of the Tern-7 from the .blend that build_radio.py saves.

    blender --background --factory-startup code/out/tern7.blend --python code/render_figures.py -- --out figures
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = Path(A[A.index("--out") + 1] if "--out" in A else "figures").resolve()
ONLY = A[A.index("--only") + 1].split(",") if "--only" in A else None
sc = bpy.context.scene
for o in sc.objects:
    o.hide_render = True


def mat(name, color, rough=0.6, emit=0.0):
    m = bpy.data.materials.new(name)
    p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value = (*color, 1)
    p.inputs['Roughness'].default_value = rough
    p.inputs['Emission Color'].default_value = (*color, 1)
    p.inputs['Emission Strength'].default_value = emit
    return m


CLAY = mat("clay", (0.50, 0.53, 0.60))
INK = mat("ink", (0.01, 0.03, 0.12))
FLOOR = mat("floor", (0.80, 0.80, 0.80), 0.9)
temp = []


def add(ob):
    sc.collection.objects.link(ob)
    temp.append(ob)
    return ob


def clone(src, dx=0.0, material=None, rot=0.0, wire=0.0):
    """Linked-free copy for the shot, optionally clay and with its edges drawn as thin struts."""
    M = Matrix.Translation((dx, 0, 0)) @ Matrix.Rotation(math.radians(rot), 4, 'Z')
    o = src.copy()
    o.data = src.data.copy()
    o.hide_render = False
    o.matrix_world = M @ src.matrix_world
    if material:
        o.data.materials.clear()
        o.data.materials.append(material)
        for p in o.data.polygons:
            p.material_index = 0
    add(o)
    if wire:
        w = o.copy()
        w.data = o.data.copy()
        w.data.materials.clear()
        w.data.materials.append(INK)
        md = w.modifiers.new("Wire", 'WIREFRAME')
        md.thickness, md.use_even_offset, md.offset = wire * 0.001, False, 0.0
        add(w)
    return o


def sweep():
    """A photographer's cyclorama: floor that curves up into a wall, so there is no horizon line."""
    prof = [(-3.0, 0.0), (0.7, 0.0)]
    prof += [(0.7 + 1.0 * math.sin(math.radians(a)), 1.0 - 1.0 * math.cos(math.radians(a))) for a in range(6, 91, 6)]
    prof += [(1.7, 4.0)]
    vs = [(x, y, z) for y, z in prof for x in (-5, 5)]
    fs = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(prof) - 1)]
    me = bpy.data.meshes.new("sweep")
    me.from_pydata(vs, [], fs)
    me.shade_smooth()
    me.materials.append(FLOOR)
    add(bpy.data.objects.new("sweep", me))


def area(name, loc, target, size, power):
    li = bpy.data.lights.new(name, 'AREA')
    li.energy, li.size = power, size
    o = bpy.data.objects.new(name, li)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    add(o)


def shoot(name, cam_loc, target, lens, res, samples=96, studio=False):
    if ONLY and name not in ONLY:
        clear()
        return
    sweep()
    cd = bpy.data.cameras.new("cam")
    cd.lens = lens
    cam = bpy.data.objects.new("cam", cd)
    cam.location = cam_loc
    cam.rotation_euler = (Vector(target) - Vector(cam_loc)).to_track_quat('-Z', 'Y').to_euler()
    add(cam)
    sc.camera = cam
    tx = Vector(target)
    area("key", tx + Vector((-0.55, -0.75, 0.75)), target, 0.45, 14 if studio else 7)
    area("fill", tx + Vector((0.9, -0.6, 0.25)), target, 0.9, 3.5 if studio else 2.5)
    area("rim", tx + Vector((0.45, 0.8, 0.65)), target, 0.35, 14 if studio else 4)
    w = sc.world or bpy.data.worlds.new("w")
    sc.world = w
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
    bg.inputs[0].default_value = (0.8, 0.86, 1.0, 1)
    bg.inputs[1].default_value = 0.25 if studio else 0.3
    sc.render.engine = 'CYCLES'
    sc.cycles.device, sc.cycles.samples, sc.cycles.use_denoising = 'CPU', samples, True
    sc.view_settings.view_transform = 'AgX' if studio else 'Standard'
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGB'
    sc.render.filepath = str(OUT / f"{name}.png")
    bpy.ops.render.render(write_still=True)
    clear()


def clear():
    for o in temp:
        bpy.data.objects.remove(o, do_unlink=True)
    temp.clear()


PARTS = ('body', 'bumpers', 'tune', 'volume', 'buttons', 'handle', 'flanges', 'antenna')
D = bpy.data.objects

for o in list(bpy.data.collections['blockout'].objects):
    clone(o, -0.30, CLAY, 18)
for p in PARTS:
    clone(D[f"high_{p}"], 0.0, CLAY, 18)
    clone(D[f"poly_{p}"], 0.30, CLAY, 18, wire=0.7)
shoot("stages", (0, -1.55, 0.42), (0.01, 0, 0.145), 58, (1500, 620))

for p in PARTS:
    clone(D[f"poly_{p}"], 0, CLAY, 24, wire=0.45)
shoot("wire_low", (0, -0.95, 0.30), (0.02, 0, 0.158), 72, (1200, 900))

clone(D["SM_Tern7_LOD0"], 0, None, 24)
shoot("final", (0, -1.0, 0.27), (0.028, 0, 0.158), 85, (1200, 1080), 200, studio=True)

clone(D["SM_Tern7_LOD0"], 0, None, 205)
shoot("final_back", (0, -1.0, 0.36), (-0.02, 0, 0.158), 85, (1000, 900), 128, studio=True)

for i in range(3):
    clone(D[f"SM_Tern7_LOD{i}"], (i - 1) * 0.30, CLAY, 18, wire=0.7)
shoot("lods", (0, -1.55, 0.42), (0.01, 0, 0.145), 58, (1500, 620))
