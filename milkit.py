"""Shared helpers: emit Sculta-Pipe scripts and build them. Z-up, X forward, metres."""
import math, subprocess
from glbtool import merge

MAT = dict(
    green='mat("nato_green",color=(0.37,0.43,0.27),roughness=0.75)',
    green2='mat("nato_green_dark",color=(0.29,0.34,0.21),roughness=0.8)',
    black='mat("black_paint",color=(0.09,0.09,0.08),roughness=0.8)',
    rubber='mat("rubber",color=(0.07,0.07,0.07),roughness=0.95)',
    track='mat("track_steel",color=(0.22,0.19,0.16),metallic=0.6,roughness=0.65)',
    steel='mat("gunmetal",color=(0.25,0.27,0.29),metallic=0.8,roughness=0.4)',
    chrome='mat("chrome",color=(0.72,0.74,0.76),metallic=1,roughness=0.25)',
    glass='mat("glass",color=(0.35,0.72,0.9),metallic=0.3,roughness=0.08,emissive=(0.04,0.14,0.2))',
    lamp='mat("lamp",color=(0.95,0.9,0.7),emissive=(0.6,0.55,0.35))',
    figure='mat("scale_figure",color=(0.85,0.42,0.12),roughness=0.7)',
    figure_dark='mat("scale_figure_dark",color=(0.2,0.2,0.22),roughness=0.8)',
    skin='mat("skin",color=(0.72,0.52,0.4),roughness=0.6)',
    haze='mat("haze_grey",color=(0.52,0.55,0.58),roughness=0.65)',
    haze2='mat("haze_grey_dark",color=(0.40,0.43,0.46),roughness=0.7)',
    deck='mat("deck",color=(0.18,0.19,0.2),roughness=0.95)',
    hullred='mat("antifouling",color=(0.45,0.09,0.07),roughness=0.8)',
    white='mat("white",color=(0.82,0.83,0.8),roughness=0.6)',
    subblack='mat("sub_black",color=(0.1,0.11,0.13),roughness=0.55)',
    safety='mat("safety_yellow",color=(0.9,0.68,0.08),roughness=0.6)',
    haze_light='mat("haze_grey_light",color=(0.66,0.69,0.72),roughness=0.6)',
    red='mat("tail_light",color=(0.6,0.05,0.03),emissive=(0.25,0,0))',
)

def t(*v):
    return "(" + ",".join(f"{a:.3f}" for a in v) + ")"

class Model:
    def __init__(self, prefix="_p"):
        self.lines, self.groups, self.prefix = [], {}, prefix
        self.offset = 0      # added to y of every part, for line-ups

    def part(self, g, m, expr):
        n = f"{self.prefix}{len(self.lines)}"
        if self.offset:
            expr += f" | move(0,{self.offset:.3f},0)"
        self.lines.append(f"{n} = {expr} | {MAT[m]}")
        self.groups.setdefault(g, []).append(n)

    def box(self, g, m, size, at, rot=(0, 0, 0), bev=0):
        e = f"box({size[0]},{size[1]},{size[2]})"
        if bev:
            e += f" | bevel(all,{bev})"
        self.part(g, m, e + f" | rot{t(*rot)} | move{t(*at)}")

    def cyl(self, g, m, r, h, at, axis="z", segs=24, rot=(0, 0, 0)):
        self.part(g, m, f"cyl({r},{h},segs={segs},axis={axis}) | rot{t(*rot)} | move{t(*at)}")

    def tube(self, g, m, pts, r):
        self.part(g, m, "tube([%s],r=%s)" % (",".join(t(*p) for p in pts), r))

    def loft(self, g, m, sections):
        s = ",".join("(%.3f,[%s])" % (z, ",".join(t(*p) for p in pts)) for z, pts in sections)
        self.part(g, m, f"loft([{s}])")

    def side(self, g, m, profile, width, y=0):
        """Extrude a side-view (x,z) outline across the vehicle width."""
        pts = ",".join(t(x, z) for x, z in profile)
        self.part(g, m, f"extrude2d([{pts}],{-width/2:.3f},{width/2:.3f}) | rot(90,0,0) | move{t(0, y, 0)}")

    def build(self, name, flat=False):
        """flat=True skips the boolean unions (slow and fragile for thousands of overlapping
        details) and merges the meshes by material afterwards."""
        out = ['units("m")'] + self.lines
        if flat:  # names starting with "_" are left out of the export
            out = ['units("m")'] + [l.lstrip("_") for l in self.lines]
        for g, n in ({} if flat else self.groups).items():  # union() takes at most 512 meshes
            for i in range(0, len(n), 500):
                out.append(f"{g}{i//500 or ''} = union([{','.join(n[i:i+500])}])")
        open(f"{name}.sculta", "w").write("\n".join(out) + "\n")
        print(f"{name}: {len(self.lines)} parts")
        for cmd in (["eval", "--scene", "--out", f"{name}.glb", "--render", f"{name}.png"],
                    ["render", "--scene", "--view", "iso", "--size", "1600", "--out", f"{name}_iso.png"]):
            r = subprocess.run(["npx", "-y", "sculta-3d@0.4.7", *cmd, f"{name}.sculta"], capture_output=True, text=True)
            log = r.stdout + r.stderr
            bad = [l for l in log.splitlines() if l.startswith("ERR") or "WT=" in l and "WT=ok" not in l]
            print(cmd[0], r.returncode, "\n".join(bad[:8]))
            if r.returncode:
                print(log[-2000:])
                raise SystemExit(f"{name}: sculta {cmd[0]} failed")
        if flat:
            merge([(f"{name}.glb", (0, 0, 0))], f"{name}.glb")

def human(m, x, y, heading=-90, clothing="figure", arms=True):
    """A 1.80 m standing figure for scale, feet on the ground, facing `heading` degrees."""
    h = math.radians(heading)
    def p(fwd, left, z):
        return (x + fwd*math.cos(h) - left*math.sin(h), y + fwd*math.sin(h) + left*math.cos(h), z)
    def ring(z, depth, width, fwd=0, left=0, n=16):
        return (z, [p(fwd + depth*math.cos(a), left + width*math.sin(a), 0)[:2]
                    for a in (2*math.pi*i/n for i in range(n))])
    def limb(mat, stations):  # (z, radius, fwd, left)
        m.loft("scale_figure", mat, [ring(z, r, r, f, l) for z, r, f, l in stations])
    for s in (1, -1):
        m.box("scale_figure", "figure_dark", (0.29, 0.12, 0.11), p(0.045, s*0.11, 0.055), (0, 0, heading), 0.03)
        limb(clothing, [(0.09, 0.052, 0, s*0.11), (0.38, 0.068, 0, s*0.108), (0.52, 0.058, 0.01, s*0.105),
                        (0.75, 0.085, 0, s*0.1), (0.96, 0.092, 0, s*0.09)])
        if not arms: continue
        limb(clothing, [(0.87, 0.036, 0.02, s*0.29), (1.14, 0.046, 0, s*0.27), (1.45, 0.062, 0, s*0.23)])
        limb("skin", [(0.75, 0.028, 0.025, s*0.295), (0.81, 0.043, 0.025, s*0.295), (0.87, 0.03, 0.02, s*0.29)])
    m.loft("scale_figure", clothing, [ring(0.92, 0.11, 0.17), ring(1.06, 0.095, 0.15), ring(1.34, 0.13, 0.2),
                                       ring(1.46, 0.105, 0.22), ring(1.53, 0.055, 0.09)])
    m.loft("scale_figure", "figure_dark", [ring(0.97, 0.115, 0.172), ring(1.04, 0.106, 0.162)])
    m.loft("scale_figure", "skin", [ring(1.51, 0.05, 0.05), ring(1.57, 0.048, 0.048), ring(1.59, 0.075, 0.068, 0.012),
                                     ring(1.66, 0.098, 0.084, 0.008), ring(1.73, 0.092, 0.08), ring(1.76, 0.05, 0.045)])
    m.loft("scale_figure", "figure_dark", [ring(1.69, 0.128, 0.115), ring(1.75, 0.112, 0.102), ring(1.8, 0.05, 0.045)])

def window(m, x, y, z, yaw=0, w=0.36, h=0.18):
    """Armoured window or vision block facing `yaw` degrees, mounted on a wall at (x, y, z)."""
    a = math.radians(yaw)
    fx, fy = math.cos(a), math.sin(a)
    m.box("windows", "black", (0.07, w+0.1, h+0.1), (x+fx*0.02, y+fy*0.02, z), (0, 0, yaw), 0.02)
    m.box("windows", "glass", (0.04, w, h), (x+fx*0.065, y+fy*0.065, z), (0, 0, yaw))
    m.box("windows", "green2", (0.14, w+0.14, 0.04), (x+fx*0.05, y+fy*0.05, z+h/2+0.08), (0, 0, yaw))

class Frame:
    """Parts of an elevating/traversing assembly, given in coordinates local to its pivot."""
    def __init__(self, model, pivot, elev=0, yaw=0):
        self.m, self.p, self.e, self.yaw = model, pivot, elev, yaw

    def pos(self, x, y, z):
        e, w = math.radians(self.e), math.radians(self.yaw)
        x, z = x*math.cos(e) - z*math.sin(e), x*math.sin(e) + z*math.cos(e)
        x, y = x*math.cos(w) - y*math.sin(w), x*math.sin(w) + y*math.cos(w)
        return (self.p[0] + x, self.p[1] + y, self.p[2] + z)

    def box(self, g, m, size, at, bev=0):
        self.m.box(g, m, size, self.pos(*at), (0, -self.e, self.yaw), bev)

    def cyl(self, g, m, r, h, at, axis="x", segs=24):
        self.m.cyl(g, m, r, h, self.pos(*at), axis, segs, (0, -self.e, self.yaw))

    def barrel(self, g, m, r, x0, x1, y=0, z=0, segs=32):
        self.cyl(g, m, r, x1 - x0, ((x0 + x1)/2, y, z), "x", segs)

    def tube(self, g, m, pts, r):
        self.m.tube(g, m, [self.pos(*p) for p in pts], r)

def track_run(m, side, y, wheels, ends, width=0.55):
    """Road wheels, sprocket, idler and individual links. wheels/ends: (x,z,radius)."""
    def convex(pts):
        pts = sorted(set(pts))
        def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
        def half(ps):
            h = []
            for p in ps:
                while len(h) > 1 and cr(h[-2], h[-1], p) <= 0: h.pop()
                h.append(p)
            return h[:-1]
        return half(pts) + half(pts[::-1])
    loop = convex([(x+(r+0.07)*math.cos(a*math.pi/36), z+(r+0.07)*math.sin(a*math.pi/36))
                   for x, z, r in wheels+ends for a in range(72)])
    segs = list(zip(loop, loop[1:]+loop[:1]))
    total = sum(math.dist(a, b) for a, b in segs)
    n = int(total/0.17)
    for i in range(n):
        s = i*total/n
        for a, b in segs:
            d = math.dist(a, b)
            if s <= d: break
            s -= d
        x, z = a[0]+(b[0]-a[0])*s/d, a[1]+(b[1]-a[1])*s/d
        ang = math.atan2(b[1]-a[1], b[0]-a[0])
        nx, nz, rot = math.sin(ang), -math.cos(ang), (0, -math.degrees(ang), 0)
        m.box("tracks", "track", (0.14, width, 0.07), (x, y, z), rot)
        m.box("tracks", "rubber", (0.07, width-0.1, 0.04), (x+nx*0.05, y, z+nz*0.05), rot)
        m.box("tracks", "track", (0.07, 0.06, 0.1), (x-nx*0.07, y, z-nz*0.07), rot)
    for x, z, r in wheels:
        for o in (-0.14, 0.14):
            m.cyl("wheels", "rubber", r, 0.13, (x, y+o, z), "y", 32)
            m.cyl("wheels", "green", r-0.08, 0.16, (x, y+o, z), "y", 32)
        m.cyl("wheels", "steel", 0.1, 0.52, (x, y, z), "y")
        for k in range(8):
            a = k*math.pi/4
            m.cyl("wheels", "steel", 0.025, 0.05, (x+0.19*math.cos(a), y+side*0.24, z+0.19*math.sin(a)), "y", 8)
        m.box("suspension", "steel", (0.55, 0.12, 0.1), (x+0.2, y-side*0.36, z+0.08), (0, 20, 0))
    for x, z, r in ends:
        for o in (-0.18, 0.18):
            m.cyl("wheels", "steel", r-0.03, 0.08, (x, y+o, z), "y", 32)
            for k in range(14):
                a = k*2*math.pi/14
                m.box("wheels", "steel", (0.09, 0.07, 0.07), (x+(r-0.01)*math.cos(a), y+o, z+(r-0.01)*math.sin(a)), (0, -math.degrees(a), 0))
        m.cyl("wheels", "green", 0.17, 0.52, (x, y, z), "y")

def truck_wheel(m, x, y, z, r=0.62, width=0.42):
    side = 1 if y > 0 else -1
    m.cyl("tyres", "rubber", r-0.04, width, (x, y, z), "y", 40)
    for k in range(28):  # tread blocks
        a = k*2*math.pi/28
        for o in (-1, 1):
            m.box("tyres", "rubber", (0.09, width*0.46, 0.05), (x+(r-0.025)*math.cos(a), y+o*width*0.24, z+(r-0.025)*math.sin(a)),
                  (0, -math.degrees(a)+90, o*12))
    m.cyl("rims", "green", r*0.55, 0.06, (x, y+side*(width/2), z), "y", 32)
    m.cyl("rims", "green2", r*0.3, 0.12, (x, y+side*(width/2+0.04), z), "y", 24)
    m.cyl("rims", "steel", r*0.12, 0.2, (x, y+side*(width/2+0.08), z), "y", 16)
    for k in range(10):
        a = k*math.pi/5
        m.cyl("rims", "steel", 0.028, 0.08, (x+r*0.43*math.cos(a), y+side*(width/2+0.05), z+r*0.43*math.sin(a)), "y", 8)
