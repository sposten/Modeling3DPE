"""Mesh doctor: list the usual mesh problems in any file Blender can open. Changes nothing.

    blender --background --factory-startup --python code/mesh_doctor.py -- model.glb
    blender --background --factory-startup --python code/mesh_doctor.py -- --selftest
Reads .blend, .glb, .gltf, .obj, .fbx and .stl. Every finding is a question, not a verdict:
an open edge buried inside another part is fine, one on the outside is a hole.
"""
import math
import sys

import bmesh
import bpy


def load(path):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    ext = path.lower().rsplit(".", 1)[-1]
    if ext == "blend":
        bpy.ops.wm.open_mainfile(filepath=path)
    elif ext in ("glb", "gltf"):
        bpy.ops.import_scene.gltf(filepath=path)
    elif ext == "fbx":
        bpy.ops.wm.fbx_import(filepath=path)
    elif ext == "obj":
        bpy.ops.wm.obj_import(filepath=path)
    elif ext == "stl":
        bpy.ops.wm.stl_import(filepath=path)
    else:
        sys.exit("Unknown file type: " + path)


def examine(ob, weld=False):
    me = ob.data
    bm = bmesh.new()
    bm.from_mesh(me)
    split = len(bm.verts)
    if weld:                       # glTF splits vertices at UV seams and hard edges: that's normal
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    tri = sum(len(f.verts) - 2 for f in bm.faces)
    found = bmesh.ops.find_doubles(bm, verts=bm.verts, dist=1e-6)["targetmap"]
    r = {
        "vertices": len(bm.verts),
        "faces": len(bm.faces),
        "triangles": tri,
        "n-gons": sum(len(f.verts) > 4 for f in bm.faces),
        "open (boundary) edges": sum(e.is_boundary for e in bm.edges),
        "edges with 3+ faces": sum(len(e.link_faces) > 2 for e in bm.edges),
        "flipped neighbors": sum(len(e.link_faces) == 2 and not e.is_contiguous for e in bm.edges),
        "zero-area faces": sum(f.calc_area() < 1e-12 for f in bm.faces),
        "stacked vertices": len(found),
        "loose vertices or edges": sum(not v.link_faces for v in bm.verts),
        "UV maps": len(me.uv_layers),
        "scale": tuple(round(s, 4) for s in ob.scale),
        "size (m)": tuple(round(d, 4) for d in ob.dimensions),
    }
    closed = not r["open (boundary) edges"] and not r["edges with 3+ faces"] and not r["flipped neighbors"]
    if weld:
        r["vertices in the file"] = split
    if closed and len(bm.faces):
        r["volume sign"] = "ok" if bm.calc_volume(signed=True) > 0 else "INSIDE OUT"
    if any(abs(s - 1) > 1e-4 for s in ob.scale):
        r["note"] = "unapplied scale" + (" (NEGATIVE)" if min(ob.scale) < 0 else "")
    bm.free()
    return r


def selftest():
    """Break three cubes on purpose and make sure each problem is reported."""
    def cube(name):
        bpy.ops.mesh.primitive_cube_add(size=1)
        bpy.context.object.name = name
        return bpy.context.object
    good = examine(cube("good"))
    assert good["triangles"] == 12 and good["volume sign"] == "ok", good
    o = cube("hole")
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.faces.ensure_lookup_table()
    bm.faces.remove(bm.faces[0])
    bm.to_mesh(o.data)
    assert examine(o)["open (boundary) edges"] == 4
    o = cube("inside_out")
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(o.data)
    assert examine(o)["volume sign"] == "INSIDE OUT"
    o = cube("one_flipped")
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.faces.ensure_lookup_table()
    bmesh.ops.reverse_faces(bm, faces=[bm.faces[0]])
    bm.to_mesh(o.data)
    assert examine(o)["flipped neighbors"] == 4
    o = cube("extruded_in_place")
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.faces.ensure_lookup_table()
    bmesh.ops.extrude_face_region(bm, geom=[bm.faces[0]])     # extrude, then "cancel" the move
    bm.to_mesh(o.data)
    r = examine(o)
    assert r["stacked vertices"] == 4 and r["zero-area faces"] == 4, r
    print("SELFTEST PASSED: 5 cubes, every planted problem was found")


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    if args == ["--selftest"]:
        selftest()
    else:
        load(args[0])
        gltf = args[0].lower().endswith((".glb", ".gltf"))
        for ob in sorted((o for o in bpy.context.scene.objects if o.type == 'MESH'), key=lambda o: o.name):
            print(f"\n{ob.name}")
            for k, v in examine(ob, weld=gltf).items():
                print(f"  {k:26} {v}")
