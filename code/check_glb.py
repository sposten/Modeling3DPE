"""Check an exported .glb against a prop's budget. Plain Python 3, no packages, no Blender.

    python3 code/check_glb.py code/out/tern7_lod0.glb --max-tris 2500 --height 0.32
"""
import argparse
import json
import struct
import sys


def read_glb(path):
    data = open(path, "rb").read()
    magic, version, length = struct.unpack("<4sII", data[:12])
    assert magic == b"glTF" and version == 2 and length == len(data), "not a valid GLB 2.0 file"
    size, kind = struct.unpack("<I4s", data[12:20])
    assert kind == b"JSON"
    return json.loads(data[20:20 + size]), data[20 + size + 8:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("glb")
    ap.add_argument("--max-tris", type=int, default=2500)
    ap.add_argument("--max-materials", type=int, default=1)
    ap.add_argument("--height", type=float, help="expected height in meters")
    a = ap.parse_args()
    g, blob = read_glb(a.glb)
    acc = g["accessors"]
    prims = [p for m in g["meshes"] for p in m["primitives"]]
    tris = sum(acc[p["indices"]]["count"] // 3 for p in prims)
    verts = sum(acc[p["attributes"]["POSITION"]]["count"] for p in prims)
    lo = [min(acc[p["attributes"]["POSITION"]]["min"][i] for p in prims) for i in range(3)]
    hi = [max(acc[p["attributes"]["POSITION"]]["max"][i] for p in prims) for i in range(3)]
    uv_ok = True
    for p in prims:
        t = acc[p["attributes"]["TEXCOORD_0"]]
        view = g["bufferViews"][t["bufferView"]]
        start = view.get("byteOffset", 0) + t.get("byteOffset", 0)
        uv = struct.unpack_from(f"<{t['count'] * 2}f", blob, start)
        uv_ok &= min(uv) >= 0 and max(uv) <= 1
    height = hi[1] - lo[1]                       # glTF is Y-up
    checks = [
        (f"triangles {tris} <= {a.max_tris}", tris <= a.max_tris),
        (f"materials {len(g.get('materials', []))} <= {a.max_materials}", len(g.get("materials", [])) <= a.max_materials),
        ("has normals and tangents", all({"NORMAL", "TANGENT"} <= p["attributes"].keys() for p in prims)),
        ("UVs inside 0-1", uv_ok),
        ("base sits at height 0", abs(lo[1]) < 0.001),
        ("no leftover node scale or rotation", not any({"scale", "rotation"} & n.keys() for n in g["nodes"])),
    ]
    if a.height:
        checks.append((f"height {height:.3f} m is within 5% of {a.height}", abs(height - a.height) < 0.05 * a.height))
    print(f"{a.glb.split('/')[-1]}: {tris} triangles, {verts} vertices after splits, "
          f"{len(g.get('images', []))} textures, {len(blob) / 1024:.0f} KB of data")
    for label, ok in checks:
        print("  [ok]  " if ok else "  [FAIL]", label)
    sys.exit(0 if all(ok for _, ok in checks) else 1)


if __name__ == "__main__":
    main()
