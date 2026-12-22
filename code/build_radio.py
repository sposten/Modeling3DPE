"""Tern-7 field radio: reference dimensions to game-ready glTF, in one script.

Companion to The "Pro Enough" Guide to 3D Modeling (Part 5). Run it headless:

    blender --background --factory-startup --python code/build_radio.py -- --out code/out

It never opens a window or touches your own Blender files. Stages:
  1 blockout   2 high-poly   3 low-poly   4 UVs   5 bakes   6 LODs   7 glTF export
Written for Blender 5.3. Units: 1 Blender unit = 1 meter; sizes below are in millimeters.
The front of the radio faces -Y, up is +Z, and the origin sits under the middle of the base.
"""
import json
import math
import sys
from pathlib import Path

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector

MM = 0.001
ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = Path(ARGS[ARGS.index("--out") + 1] if "--out" in ARGS else "code/out").resolve()
TEX = 1024          # texture size in pixels
MARGIN = 8          # bake margin in pixels

# ---- the design, in millimeters ---------------------------------------------------------
W, H, D = 220, 130, 70          # body width, height, depth
Z0 = 3                          # body floats 3 mm up; the rubber corners touch the table
CORNER = 18                     # body corner radius seen from the front
SPEAKER = dict(x=-48, z=68, w=96, h=96, r=14, depth=5)
DISPLAY = dict(x=56, z=101, w=84, h=30, r=5, depth=3)
TUNE = dict(x=40, z=50, r=20, h=16)
VOLUME = dict(x=84, z=38, r=12, h=12)
BUTTONS = [(76, 66), (92, 66)]
BODY_BEVEL = 1.4                # must be under half of the shallowest recess (3 mm), see section 26


# ---- small helpers ----------------------------------------------------------------------
def rounded_rect(w, h, r, seg, cx=0.0, cz=0.0):
    """Counterclockwise outline (x, z) of a rounded rectangle, seg edges per corner."""
    pts = []
    for sx, sz, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(seg + 1):
            a = math.radians(a0 + 90 * i / seg)
            pts.append((cx + sx * (w / 2 - r) + r * math.cos(a),
                        cz + sz * (h / 2 - r) + r * math.sin(a)))
    return pts


def circle(r, n, cx=0.0, cz=0.0):
    return [(cx + r * math.cos(2 * math.pi * i / n), cz + r * math.sin(2 * math.pi * i / n))
            for i in range(n)]


def new_object(name, bm, mat=None):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    if mat:
        me.materials.append(mat)
    return ob


def prism(name, outline, y0, y1, mat=None):
    """Extrude an (x, z) outline from y0 to y1. All arguments in millimeters."""
    bm = bmesh.new()
    a = [bm.verts.new((x * MM, y0 * MM, z * MM)) for x, z in outline]
    b = [bm.verts.new((x * MM, y1 * MM, z * MM)) for x, z in outline]
    bm.faces.new(a)
    bm.faces.new(b[::-1])
    n = len(a)
    for i in range(n):
        bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    return new_object(name, bm, mat)


def add_bevel(ob, width, segments, angle=30):
    m = ob.modifiers.new("Bevel", 'BEVEL')
    m.width, m.segments = width * MM, segments
    m.limit_method, m.angle_limit = 'ANGLE', math.radians(angle)
    m.miter_outer = 'MITER_ARC' if segments > 1 else 'MITER_SHARP'
    return m


def weighted_normals(ob):
    m = ob.modifiers.new("WeightedNormal", 'WEIGHTED_NORMAL')
    m.keep_sharp, m.weight = True, 50
    return m


def drop_hidden(ob, buried):
    """Delete faces nobody can ever see. buried(co_mm) says whether a point is inside the body."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    gone = [f for f in bm.faces if all(buried(v.co / MM) for v in f.verts)]
    bmesh.ops.delete(bm, geom=gone, context='FACES')
    bm.to_mesh(ob.data)
    bm.free()
    return len(gone)


def add_cut(ob, cutter):
    m = ob.modifiers.new("Cut", 'BOOLEAN')
    m.operation, m.solver, m.object = 'DIFFERENCE', 'EXACT', cutter
    m.material_mode = 'TRANSFER'
    return m


def apply_all(ob):
    """Replace the object's mesh with the result of its modifier stack."""
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), depsgraph=dg)
    ob.modifiers.clear()
    ob.data = me
    return ob


def kill(*obs):
    for o in obs:
        bpy.data.objects.remove(o, do_unlink=True)


def tris(ob):
    ob.data.calc_loop_triangles()
    return len(ob.data.loop_triangles)


def join(name, obs):
    with bpy.context.temp_override(active_object=obs[0], object=obs[0], selected_objects=obs,
                                   selected_editable_objects=obs):
        bpy.ops.object.join()
    obs[0].name = obs[0].data.name = name
    return obs[0]


def smooth(ob, angle=50):
    ob.data.shade_smooth()
    ob.data.set_sharp_from_angle(angle=math.radians(angle))
    return ob


# ---- materials for the high-poly ----------------------------------------------------------
def material(name, color, rough, metal=0.0, emit=0.0, noise=0.0):
    m = bpy.data.materials.new(name)
    nt = m.node_tree
    p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value = (*color, 1)
    p.inputs['Metallic'].default_value = metal
    p.inputs['Roughness'].default_value = rough
    p.inputs['Emission Color'].default_value = (*color, 1)
    p.inputs['Emission Strength'].default_value = emit
    if noise:                                   # break up the roughness so it reads as real
        tex = nt.nodes.new('ShaderNodeTexNoise')
        tex.inputs['Scale'].default_value = 60
        tex.inputs['Detail'].default_value = 6
        geo = nt.nodes.new('ShaderNodeNewGeometry')
        rng = nt.nodes.new('ShaderNodeMapRange')
        rng.inputs['From Min'].default_value, rng.inputs['From Max'].default_value = 0.3, 0.7
        rng.inputs['To Min'].default_value = rough - noise
        rng.inputs['To Max'].default_value = rough + noise
        nt.links.new(geo.outputs['Position'], tex.inputs['Vector'])
        nt.links.new(tex.outputs[0], rng.inputs['Value'])
        nt.links.new(rng.outputs['Result'], p.inputs['Roughness'])
    return m


def make_materials():
    return dict(
        paint=material("Paint", (0.030, 0.115, 0.230), 0.45, noise=0.10),
        rubber=material("Rubber", (0.025, 0.025, 0.028), 0.80, noise=0.06),
        dark=material("Dark", (0.010, 0.010, 0.012), 0.90),
        metal=material("Metal", (0.78, 0.78, 0.76), 0.28, metal=1.0, noise=0.06),
        orange=material("Orange", (0.80, 0.18, 0.02), 0.45, noise=0.06),
        glass=material("Glass", (0.012, 0.016, 0.020), 0.08),
        glow=material("Glow", (1.0, 0.42, 0.08), 0.4, emit=1.0),
        white=material("White", (0.75, 0.75, 0.72), 0.5),
    )


# ---- parts shared by the high and low versions ----------------------------------------------
def body(name, M, seg, bevel_seg):
    ob = prism(name, rounded_rect(W, H, CORNER, seg, 0, Z0 + H / 2), -D / 2, D / 2, M['paint'])
    s, d = SPEAKER, DISPLAY
    c1 = prism("cut_speaker", rounded_rect(s['w'], s['h'], s['r'], seg, s['x'], s['z']),
               -D / 2 - 10, -D / 2 + s['depth'], M['rubber'])
    c2 = prism("cut_display", rounded_rect(d['w'], d['h'], d['r'], max(2, seg // 2), d['x'], d['z']),
               -D / 2 - 10, -D / 2 + d['depth'], M['glass'])
    add_cut(ob, c1)
    add_cut(ob, c2)
    rim = add_bevel(ob, BODY_BEVEL, bevel_seg)
    rim.loop_slide = False          # the boolean leaves one stray edge across the front; don't slide along it
    apply_all(ob)
    kill(c1, c2)
    return ob


def bumper(name, M, seg, bevel_seg):
    """One rubber corner as an L-shaped arc, then Mirror across X and across the body's middle."""
    out, inn = 3.0, 7.0                         # how far it stands out, and how far it wraps in
    cx, cz, arm = W / 2 - CORNER, H / 2 - CORNER, 16
    outer = [(cx - arm, H / 2 + out)] + [
        (cx + (CORNER + out) * math.cos(math.radians(a)), cz + (CORNER + out) * math.sin(math.radians(a)))
        for a in [90 - 90 * i / seg for i in range(seg + 1)]] + [(W / 2 + out, cz - arm)]
    inner = [(W / 2 - inn, cz - arm)] + [
        (cx + (CORNER - inn) * math.cos(math.radians(a)), cz + (CORNER - inn) * math.sin(math.radians(a)))
        for a in [90 * i / seg for i in range(seg + 1)]] + [(cx - arm, H / 2 - inn)]
    ob = prism(name, outer + inner, -D / 2 - 3, D / 2 + 3, M['rubber'])
    mir = ob.modifiers.new("Mirror", 'MIRROR')
    mir.use_axis = (True, False, True)
    add_bevel(ob, 1.5, bevel_seg)
    apply_all(ob)
    ob.data.transform(Matrix.Translation((0, 0, (Z0 + H / 2) * MM)))
    return ob


def knob(name, M, spec, n, bevel_seg, ridges=0):
    x, z, r, h = spec['x'], spec['z'], spec['r'], spec['h']
    if ridges:
        n = ridges * 4
        outline = []
        for i in range(n):
            rr = r if i % 4 in (0, 1) else r - 0.9
            a = 2 * math.pi * i / n
            outline.append((x + rr * math.cos(a), z + rr * math.sin(a)))
    else:
        outline = circle(r - 0.3, n, x, z)
    ob = prism(name, outline, -D / 2 - h, -D / 2 + 2, M['rubber'])
    add_bevel(ob, 0.3 if ridges else 1.2, bevel_seg, angle=60 if ridges else 30)
    return apply_all(ob)


def button(name, M, x, z, seg, bevel_seg):
    ob = prism(name, rounded_rect(13, 8, 2, seg, x, z), -D / 2 - 3, -D / 2 + 2, M['orange'])
    add_bevel(ob, 0.8, bevel_seg)
    return apply_all(ob)


def handle(name, M, ring, bend):
    """Sweep a rounded cross-section along a U-shaped path. Same result as a beveled curve."""
    path = [(-70, 131), (-70, 148)]
    path += [(-52 - 18 * math.cos(math.radians(a)), 148 + 18 * math.sin(math.radians(a)))
             for a in [90 * i / bend for i in range(1, bend + 1)]]
    path += [(-x, z) for x, z in path[::-1]]
    bm = bmesh.new()
    rings = []
    for i, (px, pz) in enumerate(path):
        p, q = path[max(i - 1, 0)], path[min(i + 1, len(path) - 1)]
        t = Vector((q[0] - p[0], 0, q[1] - p[1])).normalized()
        side = Vector((t.z, 0, -t.x))           # points away from, or toward, the body
        loop = []
        for k in range(ring):
            a = 2 * math.pi * (k + 0.5) / ring
            c, s = math.cos(a), math.sin(a)
            u = 7.5 * math.copysign(abs(c) ** 0.6, c)
            v = 3.8 * math.copysign(abs(s) ** 0.6, s)
            loop.append(bm.verts.new((Vector((px, 0, pz)) + side * v + Vector((0, u, 0))) * MM))
        rings.append(loop)
    seam = bm.edges.layers.int.new("seam_hint")
    for a, b in zip(rings, rings[1:]):
        for k in range(ring):
            bm.faces.new((a[k], a[(k + 1) % ring], b[(k + 1) % ring], b[k]))
        e = bm.edges.get((a[0], b[0]))
        e[seam] = 1
    return new_object(name, bm, M['rubber'])


def lathe(name, M, profile, n, at, tilt=0.0, mat='metal'):
    """Revolve (radius, height) pairs around Z, like the Screw modifier. Closed at both ends."""
    bm = bmesh.new()
    rings = [[bm.verts.new((r * math.cos(2 * math.pi * k / n) * MM,
                            r * math.sin(2 * math.pi * k / n) * MM, z * MM)) for k in range(n)]
             for r, z in profile]
    seam = bm.edges.layers.int.new("seam_hint")
    for a, b in zip(rings, rings[1:]):
        for k in range(n):
            bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
        bm.edges.get((a[0], b[0]))[seam] = 1
    for loop, rev in ((rings[0], True), (rings[-1], False)):
        f = bm.faces.new(loop[::-1] if rev else loop)
        for e in f.edges:
            e[seam] = 1
    ob = new_object(name, bm, M[mat])
    ob.data.transform(Matrix.Translation(Vector(at) * MM) @ Matrix.Rotation(math.radians(tilt), 4, 'Y'))
    return ob


ANTENNA_LOW = [(6.0, 0), (6.0, 11), (4.0, 13), (3.2, 13), (3.2, 80), (2.3, 81.5),
               (2.3, 138), (1.5, 139.5), (1.5, 186), (3.2, 188.5), (3.2, 192.5), (1.6, 195)]


def antenna(name, M, n, high=False):
    prof = ANTENNA_LOW
    ob = lathe(name, M, prof, n, (88, 20, Z0 + H - 2), tilt=12)
    if high:
        add_bevel(ob, 0.5, 2, angle=25)
        apply_all(ob)
    return ob


def flange(name, M, x, n, bevel_seg):
    ob = lathe(name, M, [(11, 0), (11, 6)], n, (x, 0, Z0 + H - 2))
    add_bevel(ob, 1.0, bevel_seg)
    return apply_all(ob)


# ---- stage 1: blockout --------------------------------------------------------------------
def build_blockout(M):
    obs = [prism("bl_body", [(-110, 3), (110, 3), (110, 133), (-110, 133)], -35, 35, M['paint'])]
    obs.append(prism("bl_speaker", circle(46, 24, -48, 68), -38, -34, M['rubber']))
    obs.append(prism("bl_display", [(14, 86), (98, 86), (98, 116), (14, 116)], -37, -34, M['glass']))
    obs.append(prism("bl_tune", circle(20, 16, 40, 50), -51, -34, M['rubber']))
    obs.append(prism("bl_vol", circle(12, 16, 84, 38), -47, -34, M['rubber']))
    for x0, x1, z0, z1 in ((-76, -64, 133, 166), (64, 76, 133, 166), (-76, 76, 160, 168)):
        obs.append(prism("bl_handle", [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], -7, 7, M['rubber']))
    obs.append(lathe("bl_ant", M, [(3, 0), (3, 195)], 8, (88, 20, 132), tilt=12))
    return obs


# ---- stage 2: high-poly ---------------------------------------------------------------------
def text_mesh(name, body_text, size, x, z, y, depth, mat):
    cu = bpy.data.curves.new(name, 'FONT')
    cu.body, cu.size, cu.extrude = body_text, size * MM, depth * MM
    cu.align_x, cu.align_y = 'CENTER', 'CENTER'
    ob = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(ob)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), depsgraph=dg)
    kill(ob)
    me.transform(Matrix.Translation(Vector((x, y, z)) * MM) @ Matrix.Rotation(math.pi / 2, 4, 'X'))
    me.materials.clear()
    me.materials.append(mat)
    out = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(out)
    return out


def build_high(M):
    parts = {}
    b = body("high_body", M, 16, 4)
    cutters = []
    for i in range(9):                                       # speaker slots
        z = SPEAKER['z'] + (i - 4) * 9
        cutters.append(prism(f"slot{i}", rounded_rect(78, 5, 2.49, 8, SPEAKER['x'], z), -36, -22, M['dark']))
    front, back = -D / 2, D / 2
    ring_out = prism("door_out", rounded_rect(120, 76, 8, 8, 0, 68), back - 2, back + 5, M['dark'])
    ring_in = prism("door_in", rounded_rect(114, 70, 5, 8, 0, 68), back - 5, back + 9, M['dark'])
    add_cut(ring_out, ring_in)
    apply_all(ring_out)
    kill(ring_in)
    cutters.append(ring_out)
    for i in range(6):                                       # grip lines on the battery door
        cutters.append(prism(f"grip{i}", rounded_rect(40, 3, 1.49, 8, 0, 46 + i * 6), back - 2, back + 5, M['paint']))
    cutter = join("cutters", cutters)
    add_cut(b, cutter)
    fine = add_bevel(b, 0.9, 3, angle=40)                    # about 2 texels wide: thinner would vanish
    fine.use_clamp_overlap = False                           # one tiny edge elsewhere would clamp them all
    apply_all(b)
    smooth(b, 35)                                            # smooth first, then weight the normals,
    weighted_normals(b)                                      # or the bake inherits shading gradients
    apply_all(b)
    kill(cutter)
    # Floating details: they only have to exist for the bake, so they are not welded in.
    floats = [text_mesh("label", "TERN 7", 9, -48, 124, front, 0.45, M['white'])]
    for x, z in ((-102, 46), (-102, 90), (6, 26), (6, 110)):
        s = prism("screw", circle(3.0, 32, x, z), front - 0.9, front + 0.5, M['metal'])
        slot = prism("screwslot", [(x - 4, z - .45), (x + 4, z - .45), (x + 4, z + .45), (x - 4, z + .45)],
                     front - 2, front - 0.3, M['dark'])
        add_bevel(s, 0.3, 2, angle=40)                       # round the rim, then cut the slot
        add_cut(s, slot)
        apply_all(s)
        kill(slot)
        floats.append(s)
    face = front + DISPLAY['depth']
    floats.append(text_mesh("freq", "104.5", 17, 62, 101, face, 0.05, M['glow']))
    floats.append(text_mesh("unit", "FM", 7, 26, 105, face, 0.05, M['glow']))
    for i in range(12):                                      # tuning scale
        hgt = 3.2 if i % 3 == 0 else 1.8
        x = 21 + i * 6.3
        floats.append(prism("tick", [(x - .35, 89), (x + .35, 89), (x + .35, 89 + hgt), (x - .35, 89 + hgt)],
                            face - 0.05, face + 0.2, M['glow']))
    for ob in floats:
        smooth(ob, 30)
    parts['body'] = join("high_body", [b] + floats)
    parts['bumpers'] = smooth(bumper("high_bumpers", M, 12, 4), 35)
    for key, spec, ridges in (('tune', TUNE, 32), ('volume', VOLUME, 20)):
        k = knob(f"high_{key}", M, spec, 0, 2, ridges)
        mark = prism("mark", rounded_rect(1.8, spec['r'] * 0.55, 0.85, 6, spec['x'], spec['z'] + spec['r'] * 0.55),
                     front - spec['h'] - 3, front - spec['h'] + 0.7, M['white'])
        add_cut(k, mark)
        apply_all(k)
        kill(mark)
        parts[key] = smooth(k, 35)
    parts['buttons'] = smooth(join("high_buttons", [button("b", M, x, z, 6, 3) for x, z in BUTTONS]), 35)
    parts['handle'] = smooth(handle("high_handle", M, 24, 16), 60)
    parts['flanges'] = smooth(join("high_flanges", [flange("f", M, x, 48, 3) for x in (-70, 70)]), 35)
    parts['antenna'] = smooth(antenna("high_antenna", M, 32, True), 35)
    for k, o in parts.items():
        o.name = f"high_{k}"
    return parts


# ---- stage 3: low-poly ------------------------------------------------------------------------
def build_low(M):
    parts = {
        'body': body("low_body", M, 4, 1),
        'bumpers': bumper("low_bumpers", M, 4, 1),
        'tune': knob("low_tune", M, TUNE, 24, 1),
        'volume': knob("low_volume", M, VOLUME, 16, 1),
        'buttons': join("low_buttons", [button("b", M, x, z, 1, 1) for x, z in BUTTONS]),
        'handle': handle("low_handle", M, 8, 4),
        'flanges': join("low_flanges", [flange("f", M, x, 14, 1) for x in (-70, 70)]),
        'antenna': antenna("low_antenna", M, 8),
    }
    for k, o in parts.items():
        o.name = f"low_{k}"
        smooth(o, 50)
        if k in ('tune', 'volume', 'buttons'):
            drop_hidden(o, lambda c: c.y > -D / 2 + 0.1)
        elif k in ('flanges', 'antenna'):
            drop_hidden(o, lambda c: c.z < Z0 + H - 0.1)
        weighted_normals(o)
        apply_all(o)
        o["quads_ngons"] = len(o.data.polygons)
        o.data.materials.clear()
        cage = o.copy()                                      # untriangulated copy, for the figures
        cage.data, cage.name = o.data.copy(), f"poly_{k}"
        bpy.context.scene.collection.objects.link(cage)
        cage.hide_render = True
        t = o.modifiers.new("Triangulate", 'TRIANGULATE')    # freeze triangles BEFORE baking
        t.keep_custom_normals = True
        apply_all(o)
    return parts


# ---- stage 4: seams and UVs --------------------------------------------------------------------
def mark_seams(ob, axis):
    """Cap faces vs side faces become separate islands; each closed side strip gets one cut."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    hint = bm.edges.layers.int.get("seam_hint")
    if hint:
        for e in bm.edges:
            e.seam = bool(e[hint])
    else:
        ax = Vector(axis)

        def cls(f):
            d = f.normal.dot(ax)
            return 1 if d > 0.69 else -1 if d < -0.69 else 0
        for e in bm.edges:
            if len(e.link_faces) == 2:
                e.seam = cls(e.link_faces[0]) != cls(e.link_faces[1])
        seen = set()
        for f0 in bm.faces:
            if cls(f0) or f0 in seen:
                continue
            stack, strip = [f0], []
            seen.add(f0)
            while stack:
                f = stack.pop()
                strip.append(f)
                for e in f.edges:
                    if not e.seam:
                        for g in e.link_faces:
                            if g not in seen and cls(g) == 0:
                                seen.add(g)
                                stack.append(g)
            along = [e for f in strip for e in f.edges if not e.seam
                     and abs((e.verts[1].co - e.verts[0].co).normalized().dot(ax)) > 0.99]
            if along:                                         # the lowest edge: least visible
                low = min(along, key=lambda e: (round(e.verts[0].co.z, 5), e.verts[0].co.x))
                p = low.verts[0].co
                for e in along:                               # include collinear pieces
                    q = e.verts[0].co
                    if abs(q.x - p.x) < 1e-5 and abs(q.z - p.z) < 1e-5:
                        e.seam = True
    if ob.name == "low_body":
        # A 680 mm strip would force the whole layout small. Cut it in the middle of each
        # corner, where the rubber bumpers hide the seams.
        c = Vector((W / 2 - CORNER, 0, H / 2 - CORNER))
        for e in bm.edges:
            p = (e.verts[0].co + e.verts[1].co) / 2 / MM
            q = Vector((abs(p.x), 0, abs(p.z - Z0 - H / 2)))
            v = q - c
            along = abs((e.verts[1].co - e.verts[0].co).normalized().y) > 0.99
            if along and v.length > CORNER - 3 and v.x > 0 and abs(v.x - v.z) < 0.5:
                e.seam = True
            elif along and abs(p.y) < D / 2 - 6 and v.length > CORNER - 3:
                e.seam = False
    bm.to_mesh(ob.data)
    bm.free()


def unwrap(parts):
    for o in parts.values():
        while o.data.uv_layers:
            o.data.uv_layers.remove(o.data.uv_layers[0])
        o.data.uv_layers.new(name="UVMap")
        mark_seams(o, (0, 0, 1) if o.name == "low_flanges" else (0, 1, 0))
    obs = list(parts.values())
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.unwrap(method='CONFORMAL', margin=0.0)
    bpy.ops.uv.select_all(action='SELECT')
    bpy.ops.uv.average_islands_scale()
    bpy.ops.uv.pack_islands(rotate=True, rotate_method='AXIS_ALIGNED', scale=True,
                            margin_method='FRACTION', margin=MARGIN / TEX, shape_method='CONCAVE')
    bpy.ops.object.mode_set(mode='OBJECT')


def uv_stats(parts):
    uv_area = world = 0.0
    for o in parts.values():
        me = o.data
        uv = me.uv_layers[0].data
        for p in me.polygons:
            pts = [uv[i].uv for i in p.loop_indices]
            uv_area += abs(sum(a.x * b.y - b.x * a.y for a, b in zip(pts, pts[1:] + pts[:1]))) / 2
            world += p.area
    density = math.sqrt(uv_area * TEX * TEX / world) / 100         # pixels per centimeter
    return dict(uv_coverage=round(uv_area, 3), surface_cm2=round(world * 1e4, 1),
                texel_density_px_per_cm=round(density, 1))


# ---- stage 5: bakes ----------------------------------------------------------------------------
def principled(mat):
    return next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')


def emit_channel(mats, channel):
    """Route one material channel into Emission so a plain Emit bake captures it, metals included."""
    undo = []
    for m in mats:
        nt = m.node_tree
        p = principled(m)
        out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
        em = nt.nodes.new('ShaderNodeEmission')
        src = p.inputs[channel]
        if src.is_linked:
            nt.links.new(src.links[0].from_socket, em.inputs['Color'])
        elif src.type == 'RGBA':
            em.inputs['Color'].default_value = src.default_value
        else:
            em.inputs['Color'].default_value = (src.default_value,) * 3 + (1,)
        if channel == 'Emission Color':
            em.inputs['Strength'].default_value = p.inputs['Emission Strength'].default_value
        nt.links.new(em.outputs[0], out.inputs['Surface'])
        undo.append((nt, em, p, out))

    def restore():
        for nt, em, p, out in undo:
            nt.links.new(p.outputs[0], out.inputs['Surface'])
            nt.nodes.remove(em)
    return restore


def bake_all(high, low, M):
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    target = bpy.data.materials.new("BakeTarget")
    node = target.node_tree.nodes.new('ShaderNodeTexImage')
    target.node_tree.nodes.active = node
    for o in low.values():
        o.data.materials.clear()
        o.data.materials.append(target)
        o.hide_render = True
    images = {}

    def run(name, kind, samples, colorspace):
        img = bpy.data.images.new(name, TEX, TEX, alpha=False)
        img.colorspace_settings.name = colorspace
        node.image = img
        node.select = True
        sc.cycles.samples = samples
        for i, (key, lo) in enumerate(low.items()):          # match by name: one pair at a time
            bpy.ops.object.select_all(action='DESELECT')
            lo.hide_render = False
            high[key].select_set(True)
            lo.select_set(True)
            bpy.context.view_layer.objects.active = lo
            bpy.ops.object.bake(type=kind, use_selected_to_active=True, use_cage=True,
                                cage_extrusion=(1.6 if key in ('body', 'bumpers', 'tune', 'volume') else 1.0) * MM,
                                margin=MARGIN, use_clear=(i == 0), normal_space='TANGENT')
            lo.hide_render = True
        images[name] = img

    run("normal", 'NORMAL', 16, 'Non-Color')
    run("ao", 'AO', 128, 'Non-Color')
    mats = list(M.values())
    for name, channel, space in (("basecolor", 'Base Color', 'sRGB'), ("roughness", 'Roughness', 'Non-Color'),
                                 ("metallic", 'Metallic', 'Non-Color'), ("emissive", 'Emission Color', 'sRGB')):
        restore = emit_channel(mats, channel)
        run(name, 'EMIT', 8, space)
        restore()

    def px(name):
        a = np.empty(TEX * TEX * 4, dtype=np.float32)
        images[name].pixels.foreach_get(a)
        return a.reshape(TEX, TEX, 4)
    orm = np.ones((TEX, TEX, 4), dtype=np.float32)            # glTF packing: R=AO, G=rough, B=metal
    orm[..., 0], orm[..., 1], orm[..., 2] = px("ao")[..., 0], px("roughness")[..., 0], px("metallic")[..., 0]
    img = bpy.data.images.new("orm", TEX, TEX, alpha=False)
    img.colorspace_settings.name = 'Non-Color'
    img.pixels.foreach_set(orm.ravel())
    img.update()
    images["orm"] = img
    for name in ("basecolor", "orm", "normal", "emissive"):
        im = images[name]
        im.filepath_raw = str(OUT / f"tern7_{name}.png")
        im.file_format = 'PNG'
        im.save()
    return images


def final_material(images):
    m = bpy.data.materials.new("MAT_Tern7")
    m.use_backface_culling = True                             # exports as single-sided
    nt = m.node_tree
    p = principled(m)

    def tex(name, y):
        n = nt.nodes.new('ShaderNodeTexImage')
        n.image = images[name]
        n.location = (-700, y)
        return n
    nt.links.new(tex("basecolor", 500).outputs['Color'], p.inputs['Base Color'])
    sep = nt.nodes.new('ShaderNodeSeparateColor')
    nt.links.new(tex("orm", 200).outputs['Color'], sep.inputs[0])
    nt.links.new(sep.outputs[1], p.inputs['Roughness'])
    nt.links.new(sep.outputs[2], p.inputs['Metallic'])
    nmap = nt.nodes.new('ShaderNodeNormalMap')
    nt.links.new(tex("normal", -100).outputs['Color'], nmap.inputs['Color'])
    nt.links.new(nmap.outputs[0], p.inputs['Normal'])
    nt.links.new(tex("emissive", -400).outputs['Color'], p.inputs['Emission Color'])
    p.inputs['Emission Strength'].default_value = 1.0
    # The glTF exporter reads occlusion from a node group with this exact name.
    grp = bpy.data.node_groups.new("glTF Material Output", 'ShaderNodeTree')
    grp.interface.new_socket("Occlusion", in_out='INPUT', socket_type='NodeSocketFloat')
    g = nt.nodes.new('ShaderNodeGroup')
    g.node_tree = grp
    nt.links.new(sep.outputs[0], g.inputs["Occlusion"])
    return m


# ---- stages 6 and 7: LODs and export ---------------------------------------------------------------
def make_lods(lod0, ratios):
    lods = [lod0]
    for i, ratio in enumerate(ratios, 1):
        o = bpy.data.objects.new(f"SM_Tern7_LOD{i}", lod0.data.copy())
        bpy.context.scene.collection.objects.link(o)
        d = o.modifiers.new("Decimate", 'DECIMATE')
        d.ratio, d.use_collapse_triangulate = ratio, True
        apply_all(o)
        o.data.name = o.name
        lods.append(o)
    return lods


def export(ob, path):
    bpy.ops.object.select_all(action='DESELECT')
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.export_scene.gltf(filepath=str(path), export_format='GLB', use_selection=True,
                              export_apply=True, export_yup=True, export_tangents=True,
                              export_image_format='AUTO')


def mesh_health(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    r = dict(verts=len(bm.verts), faces=len(bm.faces), triangles=tris(ob),
             non_manifold_edges=sum(not e.is_manifold for e in bm.edges),
             boundary_edges=sum(e.is_boundary for e in bm.edges),
             zero_area_faces=sum(f.calc_area() < 1e-12 for f in bm.faces),
             loose_verts=sum(not v.link_edges for v in bm.verts))
    bm.free()
    return r


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    sc = bpy.context.scene
    sc.unit_settings.system, sc.unit_settings.length_unit = 'METRIC', 'MILLIMETERS'
    report = {}
    M = make_materials()
    block = build_blockout(M)
    report['blockout_tris'] = sum(tris(o) for o in block)
    col = bpy.data.collections.new("blockout")
    sc.collection.children.link(col)
    for o in block:
        sc.collection.objects.unlink(o)
        col.objects.link(o)
        o.hide_render = True
    high = build_high(M)
    report['high_tris'] = {k: tris(o) for k, o in high.items()}
    report['high_total'] = sum(report['high_tris'].values())
    low = build_low(M)
    report['low_tris'] = {k: tris(o) for k, o in low.items()}
    report['low_total'] = sum(report['low_tris'].values())
    report['low_faces_before_triangulate'] = sum(o["quads_ngons"] for o in low.values())
    unwrap(low)
    report['uv'] = uv_stats(low)
    images = bake_all(high, low, M)
    mat = final_material(images)
    for o in low.values():
        o.hide_render = False
        o.data.materials.clear()
        o.data.materials.append(mat)
    lod0 = join("SM_Tern7_LOD0", list(low.values()))
    report['lod0_health'] = mesh_health(lod0)
    report['size_mm'] = [round(v * 1000, 1) for v in lod0.dimensions]
    lods = make_lods(lod0, (0.5, 0.2))
    report['lods'] = [tris(o) for o in lods]
    for i, o in enumerate(lods):
        p = OUT / f"tern7_lod{i}.glb"
        export(o, p)
        report[f'glb{i}_kb'] = round(p.stat().st_size / 1024)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "tern7.blend"), compress=True)
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    print("REPORT", json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
