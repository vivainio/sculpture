"""Merge GLB files into one, with a single mesh per material."""
import json, struct

def _read(path):
    data = open(path, "rb").read()
    n = struct.unpack_from("<I", data, 12)[0]
    return json.loads(data[20:20+n]), data[28+n:]

def _accessor(doc, blob, i):
    a = doc["accessors"][i]
    view = doc["bufferViews"][a["bufferView"]]
    width = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a["type"]]
    fmt = {5121: "B", 5123: "H", 5125: "I", 5126: "f"}[a["componentType"]]
    size = struct.calcsize(fmt) * width
    start = view.get("byteOffset", 0) + a.get("byteOffset", 0)
    stride = view.get("byteStride", size)
    return [struct.unpack_from(f"<{width}{fmt}", blob, start + k*stride) for k in range(a["count"])]

def _rotate(q, v):
    """Rotate vector v by the unit quaternion q = (x, y, z, w)."""
    x, y, z, w = q
    tx, ty, tz = 2*(y*v[2] - z*v[1]), 2*(z*v[0] - x*v[2]), 2*(x*v[1] - y*v[0])
    return (v[0] + w*tx + y*tz - z*ty, v[1] + w*ty + z*tx - x*tz, v[2] + w*tz + x*ty - y*tx)

def merge(inputs, out):
    """inputs: [(path, (dx, dy, dz)), ...] with offsets in glTF coordinates (Y up)."""
    materials, buckets, extensions = [], {}, set()
    for path, offset in inputs:
        doc, blob = _read(path)
        extensions.update(doc.get("extensionsUsed", []))
        for node in doc["nodes"]:
            if "mesh" not in node:
                continue
            if any(k in node for k in ("matrix", "children")):
                raise ValueError(f"{path}: unsupported node transform")
            move = [node.get("translation", (0, 0, 0))[k] + offset[k] for k in range(3)]
            turn, scale = node.get("rotation", (0, 0, 0, 1)), node.get("scale", (1, 1, 1))
            flip = scale[0]*scale[1]*scale[2] < 0     # mirrored: reverse triangle winding
            for prim in doc["meshes"][node["mesh"]]["primitives"]:
                mat = doc["materials"][prim["material"]] if "material" in prim else {}
                key = json.dumps(mat, sort_keys=True)
                if key not in buckets:
                    buckets[key] = dict(material=len(materials), pos=[], nor=[], idx=[])
                    materials.append(mat)
                b = buckets[key]
                attrs = prim["attributes"]
                pos = _accessor(doc, blob, attrs["POSITION"])
                nor = _accessor(doc, blob, attrs["NORMAL"])
                base = len(b["pos"])
                for p in pos:
                    r = _rotate(turn, [p[k]*scale[k] for k in range(3)])
                    b["pos"].append(tuple(r[k] + move[k] for k in range(3)))
                for n in nor:
                    r = _rotate(turn, [n[k]/scale[k] for k in range(3)])
                    length = sum(c*c for c in r) ** 0.5 or 1
                    b["nor"].append(tuple(c/length for c in r))
                order = [i[0] for i in _accessor(doc, blob, prim["indices"])] if "indices" in prim else range(len(pos))
                order = list(order)
                if flip:
                    order = [order[i + k] for i in range(0, len(order), 3) for k in (0, 2, 1)]
                b["idx"] += [base + i for i in order]

    blob, views, accessors, prims = bytearray(), [], [], []
    def add(values, fmt, kind, component, target, bounds=False):
        views.append(dict(buffer=0, byteOffset=len(blob), target=target))
        flat = [c for v in values for c in v]
        blob.extend(struct.pack(f"<{len(flat)}{fmt}", *flat))
        views[-1]["byteLength"] = len(blob) - views[-1]["byteOffset"]
        a = dict(bufferView=len(views)-1, componentType=component, count=len(values), type=kind)
        if bounds:
            a["min"] = [min(v[k] for v in values) for k in range(3)]
            a["max"] = [max(v[k] for v in values) for k in range(3)]
        accessors.append(a)
        return len(accessors) - 1
    for b in buckets.values():
        prims.append(dict(material=b["material"], attributes=dict(
            POSITION=add(b["pos"], "f", "VEC3", 5126, 34962, True),
            NORMAL=add(b["nor"], "f", "VEC3", 5126, 34962)),
            indices=add([(i,) for i in b["idx"]], "I", "SCALAR", 5125, 34963)))
    doc = dict(asset=dict(version="2.0"), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(mesh=0)],
               meshes=[dict(primitives=prims)], materials=materials, buffers=[dict(byteLength=len(blob))],
               bufferViews=views, accessors=accessors)
    if extensions:
        doc["extensionsUsed"] = sorted(extensions)
    head = json.dumps(doc, separators=(",", ":")).encode()
    head += b" " * (-len(head) % 4)
    blob += b"\0" * (-len(blob) % 4)
    with open(out, "wb") as f:
        f.write(struct.pack("<4sII", b"glTF", 2, 28 + len(head) + len(blob)))
        f.write(struct.pack("<I4s", len(head), b"JSON") + head)
        f.write(struct.pack("<I4s", len(blob), b"BIN\0") + blob)
