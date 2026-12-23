"""M142 HIMARS-style wheeled rocket artillery."""
import math
from milkit import Model, human, Frame, truck_wheel, t

m = Model()
# chassis
for s in (1,-1):
    m.box("chassis","black",(7.0,0.16,0.28),(-0.2,s*0.55,1.05))
for x in (-3.5,-2.6,-1.6,-0.4,0.8,2.0,3.1): m.box("chassis","black",(0.14,1.1,0.18),(x,0,1.05))
for x in (2.55,-1.45,-2.85):
    m.cyl("chassis","steel",0.11,1.9,(x,0,0.62),"y")
    m.box("chassis","black",(0.45,0.5,0.4),(x,0,0.64),bev=0.12)
    for s in (1,-1):
        truck_wheel(m,x,s*1.02,0.62)
        for k in range(4): m.box("chassis","steel",(0.8-k*0.14,0.09,0.035),(x,s*0.58,0.82+k*0.04))
        m.cyl("chassis","chrome",0.04,0.55,(x+0.25,s*0.7,0.9),"z",12,(0,20,0))
m.tube("chassis","steel",[(2.55,0,0.64),(0.5,0,0.85),(-1.45,0,0.64),(-2.85,0,0.64)],0.07)
# armoured cab
m.side("cab","green",[(1.55,1.2),(3.85,1.2),(3.9,2.05),(3.45,2.95),(1.55,2.95)],2.4)
for s in (1,-1):
    m.box("windows","black",(0.07,0.95,0.6),(3.69,s*0.53,2.48),(0,-26.6,0),0.02)
    m.box("glass","glass",(0.07,0.82,0.47),(3.72,s*0.53,2.49),(0,-26.6,0))
    for x,w in ((3.0,0.55),(2.2,0.5)):
        m.box("windows","black",(w+0.1,0.05,0.55),(x,s*1.21,2.45),bev=0.015)
        m.box("glass","glass",(w,0.05,0.45),(x,s*1.225,2.45))
    for x in (2.6,1.75):
        m.box("doors","black",(0.02,0.02,1.55),(x,s*1.205,2.05))
    m.box("doors","steel",(0.18,0.05,0.05),(2.72,s*1.23,2.0))
    for z in (0.75,1.0): m.box("steps","steel",(0.55,0.25,0.04),(2.55,s*1.15,z)) if z>1.5 else None
    m.box("fenders","green2",(1.5,0.5,0.08),(2.55,s*1.05,1.35))
    m.box("fenders","green2",(0.35,0.5,0.08),(3.43,s*1.05,1.24),(0,40,0))
    m.box("fenders","green2",(2.85,0.5,0.08),(-2.15,s*1.05,1.35))
    m.box("fenders","rubber",(0.05,0.46,0.6),(-3.65,s*1.02,0.95))
    m.tube("mirrors","steel",[(3.6,s*1.2,2.35),(3.85,s*1.48,2.45),(3.85,s*1.48,2.0),(3.65,s*1.2,1.9)],0.022)
    m.box("mirrors","black",(0.08,0.2,0.4),(3.86,s*1.5,2.22),bev=0.03)
    m.box("lights","black",(0.08,0.42,0.22),(4.02,s*0.85,1.15),bev=0.02)
    for dy in (-0.09,0.09): m.cyl("lights","lamp",0.065,0.04,(4.07,s*0.85+dy,1.15),"x",16)
    m.cyl("lights","red",0.07,0.04,(-3.78,s*0.9,1.05),"x",12)
    for i in range(3): m.box("smoke","steel",(0.09,0.09,0.09),(3.3-i*0.14,s*1.15,3.04),bev=0.02)
# grille and bumper
m.box("bumper","green2",(0.35,2.45,0.3),(3.95,0,1.05),bev=0.05)
for i in range(9): m.box("grille","black",(0.04,0.09,0.55),(3.89,-0.4+i*0.1,1.62))
for y in (-0.7,0.7): m.tube("bumper","steel",[(4.1,y-0.1,1.0),(4.24,y-0.1,1.0),(4.24,y+0.1,1.0),(4.1,y+0.1,1.0)],0.028)
# roof hatch, antennas, exhaust, spare wheel, fuel tank
m.cyl("roof","green2",0.38,0.09,(2.3,0.45,2.99),segs=32)
m.box("roof","green2",(0.7,0.8,0.14),(2.2,-0.55,3.02),bev=0.04)
for s in (1,-1):
    m.cyl("antennas","steel",0.05,0.14,(1.7,s*1.0,3.02))
    m.tube("antennas","steel",[(1.7,s*1.0,3.08),(1.6,s*1.02,4.0),(1.35,s*1.05,4.85)],0.012)
m.cyl("exhaust","steel",0.12,1.7,(1.35,-0.9,2.2))
for i in range(9): m.cyl("exhaust","black",0.135,0.04,(1.35,-0.9,1.65+i*0.13))
m.cyl("tank","green2",0.32,1.1,(0.55,0.95,0.95),"x",32)
for x in (0.2,0.9): m.cyl("tank","steel",0.335,0.06,(x,0.95,0.95),"x",32)
m.box("stowage","green2",(1.2,0.55,0.55),(0.5,-0.95,1.0),bev=0.05)
for x in (0.2,0.8): m.box("stowage","steel",(0.1,0.04,0.07),(x,-1.24,1.15))
# turntable and launcher, raised and traversed
for y in (-0.55,0.55): m.box("turntable","black",(2.8,0.2,0.18),(-2.1,y,1.27))
m.box("turntable","green2",(2.9,2.0,0.22),(-2.1,0,1.45),bev=0.04)
m.cyl("turntable","steel",0.8,0.22,(-2.1,0,1.66),segs=48)
for k in range(16): m.cyl("turntable","black",0.035,0.05,(-2.1+0.72*math.cos(k*math.pi/8),0.72*math.sin(k*math.pi/8),1.79),segs=8)
yaw, elev = 28, 30
base = Frame(m,(-2.1,0,1.9),0,yaw)
base.box("cradle","green2",(1.9,1.7,0.35),(-0.2,0,0),bev=0.06)
pivot = base.pos(-1.2,0,0.3)
L = Frame(m,pivot,elev,yaw)
for s in (1,-1):
    base.box("cradle","green",(0.5,0.14,0.5),(-1.1,s*0.85,0.2),bev=0.05)
    base.cyl("cradle","steel",0.13,0.24,(-1.2,s*0.9,0.3),"y")
    a, b = base.pos(0.6,s*0.55,0.1), L.pos(1.9,s*0.55,-0.02)
    mid = tuple(a[i]+(b[i]-a[i])*0.55 for i in range(3))
    m.tube("hydraulics","steel",[a,mid],0.09); m.tube("hydraulics","chrome",[mid,b],0.055)
    # armoured pod side walls with ribs
    L.box("pod","green",(4.1,0.09,1.05),(1.75,s*0.99,0.55),bev=0.025)
    for i in range(7): L.box("pod","green2",(0.1,0.06,1.0),(0.0+i*0.6,s*1.05,0.55))
    for z in (0.1,1.0): L.box("pod","green2",(4.0,0.06,0.08),(1.75,s*1.06,z))
for z in (0.04,1.08):
    L.box("pod","green",(4.1,1.95,0.07),(1.75,0,z))
for x in (0.3,1.4,2.5,3.5): L.box("pod","green2",(0.14,2.05,0.09),(x,0,1.14))
# six 227 mm tubes in a 3 x 2 pack
for i,y in enumerate((-0.62,0,0.62)):
    for z in (0.32,0.8):
        L.barrel("rockets","green2",0.23,-0.33,3.83,y=y,z=z)
        for x,mat in ((3.84,"steel"),(-0.34,"steel")): L.barrel("rockets",mat,0.25,x-0.04,x+0.04,y=y,z=z)
        L.barrel("rockets","black",0.19,3.87,3.91,y=y,z=z)
        L.barrel("rockets","black",0.17,-0.41,-0.37,y=y,z=z)
for x in (-0.3,3.8):
    for y in (-0.93,-0.31,0.31,0.93): L.box("pod","steel",(0.09,0.07,1.05),(x,y,0.56))
human(m, 2.4, -2.4)
m.build("himars")
