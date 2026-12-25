"""Leopard 2A6-style main battle tank. +y is the vehicle's left."""
import math
from milkit import window, Model, Frame, human, track_run, t

m = Model()
# hull: shallow glacis, upright rear plate
m.side("hull","green2",[(-3.75,0.5),(3.0,0.5),(3.75,1.0),(-3.85,1.0)],2.4)
m.side("hull","green",[(-3.85,1.0),(3.8,1.0),(3.92,1.14),(2.0,1.62),(-3.85,1.68)],3.6)
for s in (1,-1):
    track_run(m, s, s*1.53, [(-2.5+i*0.82,0.53,0.4) for i in range(7)],
              [(-3.38,0.84,0.34),(3.38,0.8,0.33)], 0.6)
    for x in (-2.1,-0.45,1.2,2.6): m.cyl("wheels","rubber",0.085,0.35,(x,s*1.53,1.03),"y")
    m.box("fenders","green",(7.5,0.66,0.05),(-0.05,s*1.57,1.36))
    # heavy front skirt blocks, then thin skirts with a scalloped lower edge
    for i in range(3):
        x = 2.95-i*0.74
        m.box("heavy_skirts","green" if i%2 else "green2",(0.72,0.14,0.62),(x,s*1.92,1.08),bev=0.04)
        m.box("fittings","steel",(0.24,0.03,0.05),(x,s*2.0,1.24))
    for i in range(6):
        x = 0.72-i*0.74
        m.side("skirts","green" if i%2 else "green2",
               [(x-0.36,0.92),(x-0.22,0.78),(x+0.22,0.78),(x+0.36,0.92),(x+0.36,1.38),(x-0.36,1.38)],0.05,s*1.89)
        for dx in (-0.26,0.26): m.cyl("fittings","steel",0.026,0.04,(x+dx,s*1.93,1.3),"y",8)
    m.box("flaps","rubber",(0.3,0.6,0.05),(3.78,s*1.55,1.27),(0,30,0))
    m.box("flaps","rubber",(0.05,0.6,0.5),(-3.92,s*1.55,0.98))
    # headlight clusters with guards, tow hooks, mirrors
    m.box("lights","green2",(0.2,0.38,0.18),(3.55,s*1.42,1.42),bev=0.03)
    for dy in (-0.09,0.09): m.cyl("lights","lamp",0.065,0.03,(3.66,s*1.42+dy,1.43),"x",16)
    m.tube("fittings","steel",[(3.72,s*1.19,1.25),(3.72,s*1.19,1.58),(3.5,s*1.2,1.6),(3.5,s*1.65,1.6),(3.72,s*1.66,1.55),(3.72,s*1.66,1.35)],0.018)
    for x in (3.83,-3.9): m.box("fittings","steel",(0.14,0.11,0.18),(x,s*0.8,0.88),bev=0.025)
    m.tube("mirrors","steel",[(3.2,s*1.75,1.4),(3.25,s*1.88,1.9)],0.016)
    m.box("mirrors","black",(0.05,0.16,0.24),(3.25,s*1.9,1.98),bev=0.02)
    # tow cable and pioneer tools along the sponson
    m.tube("cables","steel",[(1.9,s*1.62,1.66),(0.4,s*1.74,1.72),(-1.8,s*1.74,1.72),(-3.3,s*1.55,1.74),(-3.7,s*1.0,1.74)],0.025)
    # tail lights and rear exhaust louvres
    m.cyl("lights","red",0.06,0.03,(-3.87,s*1.6,1.5),"x",12)
    m.box("exhaust","black",(0.06,0.9,0.46),(-3.86,s*1.05,1.3),bev=0.015)
    for i in range(7): m.box("exhaust","steel",(0.05,0.86,0.025),(-3.9,s*1.05,1.12+i*0.06),(0,30,0))
# spare track links on the glacis
for y in (-0.75,-0.55,-0.35,0.35,0.55,0.75):
    m.box("spares","track",(0.34,0.17,0.07),(3.05,y,1.38),(0,14,0),0.012)
# driver: hatch and periscopes, front right
m.cyl("deck","green2",0.32,0.07,(2.2,-0.62,1.63),segs=32)
for dy in (-0.2,0,0.2): m.box("glass","glass",(0.06,0.14,0.07),(2.52,-0.62+dy,1.6))
# engine deck: two round cooling fans and louvres
for s in (1,-1):
    y = s*0.85
    m.cyl("deck","green2",0.58,0.06,(-2.95,y,1.7),segs=48)
    m.cyl("deck","black",0.5,0.03,(-2.95,y,1.74),segs=48)
    for k in range(12):
        m.box("deck","steel",(0.98,0.025,0.02),(-2.95,y,1.76),(0,0,k*15))
    m.cyl("deck","green",0.14,0.06,(-2.95,y,1.78))
    for i in range(9): m.box("deck","green2",(0.05,0.8,0.04),(-2.2+i*0.09,s*0.75,1.7),(0,28,0))

# turret: flat-sided main body, bustle and arrowhead add-on armour
def mirrored(pts, s):
    return [(x, s*y) for x, y in pts][::s]
m.cyl("turret_ring","steel",1.2,0.14,(-0.2,0,1.72),segs=48)
m.loft("turret","green",[(1.78,[(-1.6,-1.4),(0.75,-1.4),(0.75,1.4),(-1.6,1.4)]),
                         (2.55,[(-1.6,-1.35),(0.6,-1.35),(0.6,1.35),(-1.6,1.35)])])
m.box("turret","green2",(1.0,2.75,0.62),(-2.08,0,2.2),bev=0.05)
for s in (1,-1):
    m.loft("wedge_armour","green",[
        (1.82,mirrored([(0.62,0.34),(1.55,0.34),(0.62,1.55)],s)),
        (2.2,mirrored([(0.55,0.34),(2.1,0.34),(0.55,1.72)],s)),
        (2.55,mirrored([(0.55,0.34),(1.35,0.34),(0.55,1.45)],s))])
    for i in range(3):  # side armour panels and lifting eyes
        x = 0.2-i*0.7
        m.box("turret_panels","green2",(0.66,0.06,0.55),(x,s*1.4,2.14),bev=0.02)
        for dx in (-0.25,0.25): m.cyl("fittings","steel",0.025,0.04,(x+dx,s*1.44,2.33),"y",8)
    for x in (0.4,-2.35): m.tube("fittings","steel",[(x-0.08,s*1.05,2.56),(x-0.08,s*1.05,2.64),(x+0.08,s*1.05,2.64),(x+0.08,s*1.05,2.56)],0.02)
    # eight smoke dischargers a side
    m.box("smoke","green2",(0.85,0.1,0.14),(-1.35,s*1.46,2.2),bev=0.02)
    for i in range(4):
        for j in range(2):
            m.cyl("smoke","steel",0.055,0.3,(-1.05-i*0.2,s*(1.55+j*0.1),2.3+j*0.13),"z",16,(-s*50,0,0))
    # bustle stowage rack
    for z in (1.95,2.25,2.5):
        m.tube("basket","steel",[(-2.55,s*1.42,z),(-3.05,s*1.35,z),(-3.05,0,z)],0.022)
    for y in (0.25,0.7,1.15): m.cyl("basket","steel",0.022,0.55,(-3.05,s*y,2.22))
    for y in (0.4,1.0): m.box("basket","green2",(0.38,0.52,0.38),(-2.8,s*y,2.17),bev=0.07)
    m.cyl("antennas","steel",0.06,0.16,(-2.3,s*1.15,2.6))
    m.tube("antennas","steel",[(-2.3,s*1.15,2.66),(-2.37,s*1.17,3.55),(-2.6,s*1.2,4.45)],0.012)
# mantlet and 120 mm L55 gun
g = Frame(m,(0.9,0,2.17),1.5)
g.box("mantlet","green2",(0.8,0.62,0.54),(0.3,0,0),bev=0.1)
g.barrel("gun","green",0.2,0.6,1.35)
g.barrel("gun","green",0.125,1.3,3.1)
g.barrel("gun","green",0.19,3.1,3.9)      # fume extractor
g.barrel("gun","green",0.11,3.9,6.3)
for x in (1.35,2.2,3.1,3.9,4.7,5.5): g.barrel("gun","steel",0.14 if x<3.2 else 0.122,x-0.025,x+0.025)
g.barrel("gun","steel",0.128,6.22,6.36)
g.barrel("gun","black",0.065,6.36,6.39)
g.box("gun","steel",(0.14,0.09,0.08),(6.23,0,0.15),bev=0.015)   # muzzle reference sensor
g.cyl("gun","black",0.045,0.2,(0.75,0.22,0.08))                  # coaxial MG port
# gunner's sight (right front), commander's panoramic sight
m.box("sights","green2",(0.6,0.5,0.24),(0.2,-0.68,2.66),bev=0.04)
m.box("glass","glass",(0.02,0.34,0.13),(0.51,-0.68,2.67))
m.cyl("sights","green2",0.17,0.22,(-0.3,-0.35,2.66))
m.box("sights","green",(0.32,0.3,0.34),(-0.3,-0.35,2.93),bev=0.07)
m.box("glass","glass",(0.02,0.2,0.18),(-0.13,-0.35,2.95))
# commander's cupola (right) and loader's hatch (left) with MG
for cx,cy,r in ((-0.95,-0.65,0.4),(-0.9,0.65,0.34)):
    m.cyl("hatches","green2",r,0.14,(cx,cy,2.62),segs=32)
    m.cyl("hatches","green",r-0.1,0.07,(cx,cy,2.72),segs=32)
    for k in range(8):
        a = k*math.pi/4
        m.box("hatches","green",(0.09,0.15,0.09),(cx+r*math.cos(a),cy+r*math.sin(a),2.72),(0,0,k*45),0.012)
        m.box("glass","glass",(0.02,0.1,0.045),(cx+(r+0.05)*math.cos(a),cy+(r+0.05)*math.sin(a),2.725),(0,0,k*45))
mg = Frame(m,(-0.55,0.65,3.0),5)
m.cyl("mg","steel",0.035,0.3,(-0.55,0.65,2.85))
mg.box("mg","steel",(0.5,0.1,0.12),(0,0,0),bev=0.015)
mg.barrel("mg","steel",0.03,0.25,0.85,segs=12)
mg.box("mg","black",(0.3,0.06,0.09),(-0.38,0,-0.02),bev=0.015)
mg.box("mg","green2",(0.2,0.13,0.17),(-0.02,0.13,-0.05),bev=0.02)
# crosswind sensor on the bustle
m.cyl("sensors","steel",0.025,0.45,(-1.85,0,2.73))
m.cyl("sensors","black",0.055,0.12,(-1.85,0,3.0))
for dy in (-0.22,0,0.22): window(m,2.52,-0.62+dy,1.64,0,0.15,0.1)
human(m, 2.0, -3.1)
m.build("leopard2")
