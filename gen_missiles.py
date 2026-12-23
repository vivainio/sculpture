"""NATO cruise missiles on display stands: outward appearance only."""
import math
from milkit import Model, human, t

MORE = dict(white='color=(0.78,0.79,0.78),roughness=0.45', grey='color=(0.46,0.49,0.51),roughness=0.55',
            grey2='color=(0.34,0.37,0.40),roughness=0.6', dgrey='color=(0.22,0.24,0.26),roughness=0.65',
            yellow='color=(0.85,0.65,0.08),roughness=0.5', brown='color=(0.35,0.2,0.1),roughness=0.6')
import milkit
milkit.MAT.update({k: f'mat("{k}",{v})' for k, v in MORE.items()})
AXIS = 1.3   # missile centreline height

class Missile:
    def __init__(self, m, y):
        self.m, self.y = m, y

    def ring_pts(self, w, h, dz, p, n=32):
        """Superellipse cross-section: p=2 round, higher is boxier."""
        f = lambda v: math.copysign(abs(v)**(2/p), v)
        return [(-(dz + h*f(math.sin(a))), w*f(math.cos(a))) for a in (2*math.pi*i/n for i in range(n))]

    def body(self, g, mat, stations, p=2, n=32, y=0):
        """stations: (x, half_width, half_height[, centre_offset_z]), nose or tail first."""
        secs = [(x, self.ring_pts(w, h, (o[0] if o else 0), p, n)) for x, w, h, *o in sorted(stations)]
        s = ",".join("(%.3f,[%s])" % (x, ",".join(t(*q) for q in pts)) for x, pts in secs)
        self.m.part(g, mat, f"loft([{s}]) | rot(0,90,0) | move{t(0, self.y+y, AXIS)}")

    def plate(self, g, mat, pts, thick, roll=0, at=(0, 0, 0)):
        """Flat surface drawn in (x, spanwise) then rolled about the missile axis."""
        p = ",".join(t(*q) for q in pts)
        self.m.part(g, mat, f"extrude2d([{p}],{-thick/2:.4f},{thick/2:.4f}) | rot({roll},0,0) | move{t(at[0], self.y+at[1], AXIS+at[2])}")

    def wings(self, mat, root_le, root_c, tip_le, tip_c, root_y, tip_y, z):
        for s in (1, -1):
            self.plate("wings", mat, [(root_le, s*root_y), (tip_le, s*tip_y), (tip_le-tip_c, s*tip_y), (root_le-root_c, s*root_y)][::s], 0.045, at=(0, 0, z))
            self.plate("hinges", "dgrey", [(root_le+0.05, s*(root_y-0.03)), (root_le+0.02, s*(root_y+0.14)), (root_le-root_c-0.02, s*(root_y+0.14)), (root_le-root_c-0.05, s*(root_y-0.03))][::s], 0.07, at=(0, 0, z))

    def fins(self, mat, rolls, x, chord, tip_chord, sweep, r0, r1, z=0):
        for a in rolls:
            self.plate("fins", mat, [(x, r0), (x-sweep, r1), (x-sweep-tip_chord, r1), (x-chord, r0)], 0.03, a, (0, 0, z))
            self.plate("fins", "dgrey", [(x-chord+0.09, r0), (x-sweep-tip_chord+0.07, r1-0.03), (x-sweep-tip_chord+0.05, r1-0.03), (x-chord+0.07, r0)], 0.036, a, (0, 0, z))

    def band(self, x, w, h, mat, p=2, length=0.035, dz=0):
        self.body("markings", mat, [(x-length/2, w+0.004, h+0.004, dz), (x+length/2, w+0.004, h+0.004, dz)], p)

    def screws(self, xs, w, count=16):
        for x in xs:
            for k in range(count):
                a = 2*math.pi*(k+0.5)/count
                self.m.cyl("fasteners", "steel", 0.011, 0.012, (x, self.y+w*math.cos(a), AXIS+w*math.sin(a)), "z", 6, (math.degrees(a)-90, 0, 0))

    def nozzle(self, x, r):
        self.m.cyl("nozzle", "steel", r, 0.16, (x-0.06, self.y, AXIS), "x", 32)
        self.m.cyl("nozzle", "black", r*0.75, 0.02, (x-0.145, self.y, AXIS), "x", 32)
        self.m.cyl("nozzle", "dgrey", r*0.3, 0.08, (x-0.16, self.y, AXIS), "x", 16)

    def stand(self, xs, bottom, half_w):
        lo, hi = min(xs), max(xs)
        for s in (1, -1):
            self.m.box("stand", "black", (hi-lo+0.7, 0.09, 0.09), ((lo+hi)/2, self.y+s*0.42, 0.14))
        for x in xs:
            top = AXIS - bottom
            self.m.box("stand", "yellow", (0.14, 1.05, 0.1), (x, self.y, 0.23))
            for s in (1, -1):
                self.m.tube("stand", "yellow", [(x, self.y+s*0.4, 0.25), (x, self.y+s*half_w*0.7, top-0.1)], 0.035)
                self.m.cyl("stand", "rubber", 0.1, 0.09, (x, self.y+s*0.5, 0.1), "y", 20)
                self.m.cyl("stand", "steel", 0.035, 0.12, (x, self.y+s*0.5, 0.1), "y", 12)
            self.m.box("stand", "yellow", (0.16, half_w*1.7, 0.08), (x, self.y, top-0.09))
            self.m.box("stand", "rubber", (0.18, half_w*1.5, 0.05), (x, self.y, top-0.025))

def tomahawk(m, y=0):
    k = Missile(m, y); r = 0.26
    k.body("airframe", "white", [(-2.6,0.17,0.17),(-2.15,r,r),(2.15,r,r),(2.45,0.225,0.225),(2.68,0.15,0.15),(2.8,0.03,0.03)])
    k.body("seeker", "grey", [(2.5,0.213,0.213),(2.68,0.153,0.153),(2.8,0.033,0.033),(2.82,0.005,0.005)])
    for x, c in ((2.15,"dgrey"),(1.35,"yellow"),(0.75,"dgrey"),(-0.55,"brown"),(-1.45,"dgrey"),(-2.14,"dgrey")): k.band(x, r, r, c)
    k.screws((2.08,0.82,-0.48,-1.38,-2.08), r+0.002, 24)
    k.wings("white", 0.42, 0.45, 0.3, 0.3, 0.24, 1.33, -0.07)
    k.fins("white", (45,135,225,315), -1.95, 0.5, 0.25, 0.22, 0.2, 0.66)
    k.body("intake", "grey", [(-1.75,0.04,0.03,-0.24),(-1.25,0.16,0.12,-0.36),(-0.75,0.17,0.13,-0.37)], p=4)
    k.body("intake", "black", [(-0.75,0.13,0.095,-0.37),(-0.735,0.13,0.095,-0.37)], p=4)
    k.nozzle(-2.6, 0.14)
    k.stand((-0.45, 1.6), r, 0.26)

def storm_shadow(m, y=0):
    k = Missile(m, y); w, h = 0.31, 0.23
    k.body("airframe", "grey", [(-2.5,0.2,0.15),(-1.9,w,h),(1.45,w,h),(2.15,0.25,0.17,-0.02),(2.6,0.06,0.03,-0.08)], p=3.5)
    k.body("seeker", "dgrey", [(2.12,0.254,0.174,-0.02),(2.6,0.064,0.034,-0.08),(2.63,0.03,0.012,-0.085)], p=3.5)
    for x in (1.45,0.55,-0.75,-1.9): k.band(x, w, h, "dgrey", 3.5)
    k.band(1.7, 0.285, 0.205, "yellow", 3.5, dz=-0.007)
    for x in (1.0,0.0,-1.3):
        k.m.box("panels", "grey2", (0.55,0.3,0.012), (x, y, AXIS+h+0.002), bev=0.004)
        for dx in (-0.23,0.23):
            for dy in (-0.11,0.11): k.m.cyl("fasteners","steel",0.012,0.012,(x+dx,y+dy,AXIS+h+0.01),segs=8)
    k.wings("grey2", 0.3, 0.55, -0.15, 0.3, 0.28, 1.5, h+0.035)
    for s in (1,-1):
        k.body("intake", "grey2", [(-1.75,0.03,0.05,0),(-1.2,0.1,0.13,0),(-0.55,0.11,0.14,0)], p=4, y=s*0.34)
        k.body("intake", "black", [(-0.55,0.08,0.11),(-0.535,0.08,0.11)], p=4, y=s*0.34)
    k.fins("grey2", (8,172,235,305), -1.9, 0.48, 0.24, 0.26, 0.22, 0.68)
    k.nozzle(-2.5, 0.13)
    k.stand((-0.2, 1.3), h, 0.3)

def jassm(m, y=0):
    k = Missile(m, y)
    def facet(x, w, h, top):  # chined, flat-bottomed stealth section
        return (x, [(h*0.9, -w*0.8), (h*0.9, w*0.8), (0, w), (-h, w*top), (-h, -w*top), (0, -w)])
    def shell(g, mat, secs):
        s = ",".join("(%.3f,[%s])" % (x, ",".join(t(*q) for q in pts)) for x, pts in secs)
        m.part(g, mat, f"loft([{s}]) | rot(0,90,0) | move{t(0, y, AXIS)}")
    shell("airframe", "dgrey", [facet(-2.13,0.2,0.1,0.5), facet(-1.5,0.3,0.2,0.45), facet(1.25,0.3,0.22,0.45), facet(1.85,0.2,0.15,0.4), facet(2.14,0.04,0.03,0.4)])
    for x in (1.25,0.4,-0.6,-1.5): shell("markings","black",[facet(x-0.012,0.306,0.224,0.45), facet(x+0.012,0.306,0.224,0.45)])
    m.box("seeker", "black", (0.22,0.16,0.03), (1.66, y, AXIS+0.175), (0,14,0), 0.008)
    m.box("seeker", "glass", (0.13,0.1,0.012), (1.66, y, AXIS+0.194), (0,14,0))
    for x in (0.85,-0.1,-1.05):
        m.box("panels","grey2",(0.6,0.22,0.01),(x,y,AXIS+0.222),bev=0.004)
        for dx in (-0.26,0.26):
            for dy in (-0.08,0.08): m.cyl("fasteners","steel",0.011,0.012,(x+dx,y+dy,AXIS+0.229),segs=8)
    k.wings("grey2", 0.35, 0.48, -0.55, 0.24, 0.27, 1.2, -0.1)
    k.fins("grey2", (90,), -1.5, 0.55, 0.28, 0.25, 0.17, 0.62)
    k.body("intake", "grey2", [(-1.3,0.05,0.02,-0.2),(-0.7,0.19,0.07,-0.23),(-0.35,0.19,0.07,-0.23)], p=5)
    k.body("intake", "black", [(-0.35,0.16,0.045,-0.23),(-0.335,0.16,0.045,-0.23)], p=5)
    k.nozzle(-2.13, 0.09)
    k.stand((0.1, 1.15), 0.21, 0.26)

def taurus(m, y=0):
    k = Missile(m, y); w, h = 0.33, 0.22
    k.body("airframe", "grey", [(-2.55,0.28,0.18),(-2.25,w,h),(1.9,w,h),(2.3,0.22,0.15),(2.55,0.08,0.05)], p=6, n=40)
    k.body("seeker", "black", [(2.53,0.09,0.058),(2.62,0.02,0.015)], p=3)
    for x in (1.9,0.9,-0.4,-1.5,-2.2): k.band(x, w, h, "dgrey", 6)
    k.band(1.65, w, h, "yellow", 6); k.band(-0.15, w, h, "brown", 6)
    for s in (1,-1):
        m.box("panels","grey2",(1.1,0.012,0.22),(0.25,y+s*(w+0.002),AXIS),bev=0.004)
        for i in range(8):
            for dz in (-0.085,0.085): m.cyl("fasteners","steel",0.011,0.014,(-0.22+i*0.135,y+s*(w+0.01),AXIS+dz),"y",8)
    k.wings("grey2", 0.45, 0.42, 0.2, 0.3, 0.28, 1.04, h+0.035)
    for x in (1.0,-0.9): m.box("lugs","steel",(0.14,0.05,0.07),(x,y,AXIS+h+0.03),bev=0.012)
    k.fins("grey2", (28,152,215,325), -1.95, 0.5, 0.3, 0.18, 0.28, 0.72)
    k.body("intake", "grey2", [(-1.9,0.06,0.02,-0.2),(-1.35,0.2,0.09,-0.26),(-0.95,0.2,0.09,-0.26)], p=5)
    k.body("intake", "black", [(-0.95,0.17,0.065,-0.26),(-0.935,0.17,0.065,-0.26)], p=5)
    k.nozzle(-2.55, 0.13)
    k.stand((-0.25, 1.45), h, 0.31)

def nsm(m, y=0):
    k = Missile(m, y); w, h = 0.17, 0.17
    k.body("airframe", "grey", [(-1.45,w,h),(1.2,w,h),(1.55,0.13,0.13),(1.85,0.055,0.055)], p=3, n=8)
    k.body("seeker", "glass", [(1.8,0.068,0.068),(1.97,0.012,0.012)], p=3, n=8)
    for x in (1.2,0.45,-0.7,-1.42): k.band(x, w, h, "dgrey", 3)
    k.screws((1.13,0.52,-0.63,-1.36), 0.172, 12)
    k.wings("grey2", 0.25, 0.34, -0.05, 0.18, 0.15, 0.68, 0.06)
    for s in (1,-1):
        k.body("intake", "grey2", [(-1.1,0.02,0.02,-0.13),(-0.65,0.065,0.055,-0.17),(-0.4,0.065,0.055,-0.17)], p=4, y=s*0.1)
        k.body("intake", "black", [(-0.4,0.048,0.038,-0.17),(-0.385,0.048,0.038,-0.17)], p=4, y=s*0.1)
    k.fins("grey2", (45,135,225,315), -1.1, 0.32, 0.18, 0.1, 0.13, 0.4)
    k.body("booster", "white", [(-2.0,0.15,0.15),(-1.95,0.17,0.17),(-1.47,0.17,0.17)])
    for x in (-1.85,-1.55): k.band(x, 0.17, 0.17, "brown")
    k.fins("dgrey", (0,90,180,270), -1.65, 0.32, 0.2, 0.08, 0.15, 0.34)
    k.nozzle(-2.0, 0.12)
    k.stand((-0.2, 0.95), h, 0.18)

ALL = dict(tomahawk=tomahawk, storm_shadow=storm_shadow, jassm=jassm, taurus=taurus, nsm=nsm)
for name, fn in ALL.items():
    m = Model(); fn(m); human(m, 1.9, -1.2); m.build(name)
lineup = Model()
for i, fn in enumerate(ALL.values()):
    fn(lineup, (i-2)*3.4)
human(lineup, 2.2, -2*3.4 - 1.5)
lineup.build("missile_lineup")
