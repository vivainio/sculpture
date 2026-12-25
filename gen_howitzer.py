"""PzH 2000-style 155 mm self-propelled howitzer."""
import math
from milkit import window, Model, human, Frame, track_run

m = Model()
# hull: engine at the front, fighting compartment at the rear
m.side("hull", "green2", [(-3.7,0.5),(3.1,0.5),(3.8,1.0),(-3.85,1.0)], 2.5)
m.side("hull", "green", [(-3.9,1.0),(3.85,1.0),(3.95,1.18),(2.0,1.78),(-3.9,1.78)], 3.45)
for s in (1,-1):
    track_run(m, s, s*1.5, [(x,0.55,0.42) for x in (-2.55,-1.7,-0.85,0,0.85,1.7,2.55)],
              [(-3.45,0.82,0.33),(3.45,0.85,0.33)])
    for x in (-2.1,-0.4,1.3): m.cyl("wheels","rubber",0.09,0.35,(x,s*1.5,1.02),"y")
    for i in range(8):
        x = -3.15+i*0.9
        m.box("skirts","green" if i%2 else "green2",(0.87,0.06,0.5),(x,s*1.84,1.12),bev=0.02)
        for dx in (-0.3,0.3): m.cyl("skirts","steel",0.028,0.04,(x+dx,s*1.88,1.3),"y",8)
    m.box("skirts","rubber",(0.05,0.55,0.55),(3.9,s*1.5,0.9))
    m.box("skirts","rubber",(0.05,0.55,0.55),(-3.95,s*1.5,0.9))
    m.cyl("lights","green2",0.11,0.18,(3.6,s*1.45,1.4),"x")
    m.cyl("lights","lamp",0.08,0.03,(3.7,s*1.45,1.4),"x")
    m.tube("fittings","steel",[(3.82,s*1.3,1.25),(3.82,s*1.3,1.52),(3.55,s*1.45,1.6),(3.45,s*1.66,1.38)],0.018)
    for x in (3.85,-3.93):
        m.box("fittings","steel",(0.14,0.1,0.18),(x,s*0.8,0.85),bev=0.02)
    m.cyl("lights","red",0.06,0.03,(-3.92,s*1.5,1.6),"x",12)
# engine deck and driver
for i in range(14):
    m.box("deck","green2",(0.05,1.2,0.05),(2.15+i*0.09,-0.75,1.76-i*0.09*0.306),(0,17,0))
m.cyl("deck","green2",0.33,0.1,(1.75,0.8,1.82))
for dy in (-0.2,0,0.2): m.box("glass","glass",(0.06,0.14,0.08),(2.08,0.8+dy,1.82))
m.cyl("deck","steel",0.14,0.5,(2.4,1.75,1.5),"x")
# turret
m.side("turret","green",[(-3.85,1.8),(1.05,1.8),(1.15,2.35),(0.55,3.2),(-3.85,3.2)],3.3)
m.box("turret","steel",(3.0,3.0,0.1),(-1.4,0,1.8))
for i in range(6):
    for j in range(5):
        m.box("roof_armour","green2" if (i+j)%2 else "green",(0.55,0.55,0.06),(-3.3+i*0.65,-1.24+j*0.62,3.23),bev=0.015) if not (i in (3,4) and j in (0,4)) else None
for s in (1,-1):
    for i in range(5):
        x = -3.35+i*0.85
        m.box("side_panels","green2",(0.76,0.07,0.95),(x,s*1.68,2.5),bev=0.025)
        for dx in (-0.3,0.3):
            for dz in (-0.38,0.38): m.cyl("side_panels","steel",0.025,0.04,(x+dx,s*1.72,2.5+dz),"y",8)
    for i in range(4):
        for j in range(2):
            m.cyl("smoke","steel",0.06,0.34,(0.65-i*0.2,s*(1.72+j*0.09),2.9+j*0.14),"z",12,(-s*48,0,0))
    m.tube("fittings","steel",[(-3.6,s*1.58,3.28),(-3.6,s*1.58,3.45),(0.2,s*1.58,3.45),(0.2,s*1.58,3.28)],0.025)
    m.cyl("antennas","steel",0.06,0.16,(-3.65,s*1.35,3.33))
    m.tube("antennas","steel",[(-3.65,s*1.35,3.4),(-3.72,s*1.37,4.3),(-3.95,s*1.4,5.2)],0.013)
# rear ammunition door and ladder
m.box("rear","green2",(0.08,1.7,1.0),(-3.9,0,2.4),bev=0.03)
for y in (-0.6,0.6): m.cyl("rear","steel",0.035,0.9,(-3.96,y,2.4))
for z in (0.9,1.15,1.4,1.65): m.tube("rear","steel",[(-3.93,-0.3,z),(-4.1,-0.3,z),(-4.1,0.3,z),(-3.93,0.3,z)],0.02)
# commander cupola with machine gun
cx,cy = -0.6,0.8
m.cyl("cupola","green2",0.45,0.2,(cx,cy,3.33),segs=32)
m.cyl("cupola","green",0.32,0.08,(cx,cy,3.46),segs=32)
for k in range(8):
    a = k*math.pi/4
    m.box("cupola","green",(0.09,0.18,0.12),(cx+0.43*math.cos(a),cy+0.43*math.sin(a),3.45),(0,0,k*45),0.015)
    m.box("glass","glass",(0.02,0.13,0.06),(cx+0.485*math.cos(a),cy+0.485*math.sin(a),3.46),(0,0,k*45))
mg = Frame(m,(cx+0.4,cy,3.75),4)
m.cyl("mg","steel",0.04,0.3,(cx+0.4,cy,3.6))
mg.box("mg","steel",(0.5,0.13,0.15),(0,0,0),bev=0.02); mg.barrel("mg","steel",0.026,0.2,1.1,segs=12)
mg.box("mg","green2",(0.2,0.16,0.2),(-0.02,0.16,-0.04),bev=0.02)
# gunner sight
m.box("sights","green2",(0.4,0.45,0.35),(0.15,-0.8,3.4),bev=0.05); m.box("glass","glass",(0.02,0.3,0.18),(0.36,-0.8,3.42))
for s in (1,-1):
    for x in (-2.5,-0.8,0.2): window(m,x,s*1.72,2.75,s*90,0.34,0.17)
    window(m,0.9,s*1.15,2.75,0,0.42,0.2)
for dy in (-0.25,0.25): window(m,2.12,0.8+dy,1.78,0,0.2,0.1)
# 155 mm L52 gun, elevated
g = Frame(m,(0.7,0,2.5),14)
g.box("mantlet","green2",(1.0,1.15,0.85),(0.3,0,0),bev=0.15)
g.barrel("gun","green",0.27,0.6,1.7)
g.barrel("gun","green",0.17,1.6,4.2)
g.barrel("gun","green",0.225,4.2,5.2)     # fume extractor
g.barrel("gun","green",0.14,5.2,7.9)
for x in (1.75,2.4,3.05,3.7,4.22,5.18,5.9,6.7,7.5): g.barrel("gun","steel",0.185 if x<5 else 0.155,x-0.03,x+0.03)
g.barrel("gun","steel",0.17,7.85,8.05)
for x in (8.14,8.38): g.barrel("muzzle","steel",0.26,x-0.07,x+0.07)
for y in (-0.19,0.19): g.box("muzzle","steel",(0.45,0.06,0.16),(8.22,y,0))
g.barrel("muzzle","black",0.09,8.4,8.47)
for y in (-0.22,0.22): g.barrel("recoil","chrome",0.065,0.6,1.3,y=y,z=0.2)
human(m, 2.0, -3.0)
m.build("howitzer")
