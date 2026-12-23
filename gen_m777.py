"""M777-style 155 mm towed howitzer, emplaced."""
import math
from milkit import Model, human, Frame, truck_wheel

m = Model()
# saddle and cradle
m.box("carriage","green2",(1.5,1.1,0.4),(0,0,0.75),bev=0.1)
m.cyl("carriage","steel",0.55,0.14,(0,0,0.5),segs=40)
m.cyl("carriage","green",0.95,0.1,(0.1,0,0.08),segs=12)   # firing platform
m.cyl("carriage","steel",0.16,0.45,(0,0,0.3))
for s in (1,-1):
    m.side("carriage","green",[(-0.7,0.9),(0.6,0.9),(0.15,1.75),(-0.35,1.75)],0.1,s*0.45)
    m.cyl("carriage","steel",0.14,0.2,(-0.1,s*0.56,1.55),"y")
    truck_wheel(m,0.15,s*1.35,0.55,0.55,0.36)
    m.tube("carriage","green2",[(0.15,s*0.5,0.8),(0.15,s*1.12,0.55)],0.12)
    # rear trails with spades
    a,b = (-0.5,s*0.4,0.72),(-4.4,s*1.9,0.22)
    m.tube("trails","green",[a,b],0.14)
    m.tube("trails","green2",[(-0.5,s*0.4,0.98),(-2.45,s*1.15,0.66)],0.07)
    for k in (0.15,0.3,0.45,0.6,0.75,0.9):
        p = tuple(a[i]+(b[i]-a[i])*k for i in range(3))
        m.cyl("trails","steel",0.165,0.07,p,"x",24,(0,-math.degrees(math.atan2(a[2]-b[2],3.9))*-1,-s*21))
    m.box("spades","green2",(0.12,0.9,0.55),(-4.5,s*1.94,0.22),(0,-20,-s*21),0.02)
    for dy in (-0.3,0,0.3): m.box("spades","steel",(0.3,0.05,0.45),(-4.4,s*1.9+dy,0.2),(0,-20,-s*21))
    m.tube("spades","steel",[(-4.15,s*1.65,0.3),(-4.15,s*1.65,0.6),(-4.4,s*2.1,0.6),(-4.4,s*2.1,0.3)],0.025)
    # front stabilisers
    m.tube("stabilisers","green",[(0.55,s*0.45,0.7),(2.2,s*1.35,0.18)],0.1)
    m.cyl("stabilisers","steel",0.3,0.1,(2.3,s*1.4,0.06),segs=24)
    m.cyl("stabilisers","chrome",0.05,0.2,(2.25,s*1.37,0.16))
# barrel group
el = 32
g = Frame(m,(-0.1,0,1.55),el)
g.box("breech","steel",(0.75,0.5,0.5),(-1.15,0,0),bev=0.07)
g.barrel("breech","chrome",0.2,-1.58,-1.5)
g.box("breech","black",(0.1,0.34,0.06),(-1.62,0,0.05))
g.tube("breech","steel",[(-1.3,0.27,0),(-1.3,0.45,0),(-1.55,0.5,-0.15)],0.028)
g.box("cradle","green",(2.6,0.62,0.32),(0.3,0,-0.1),bev=0.06)
for y in (-0.22,0.22):
    g.barrel("recoil","green2",0.1,-0.8,1.7,y=y,z=0.22)
    g.barrel("recoil","chrome",0.055,1.7,2.5,y=y,z=0.22)
g.barrel("barrel","green",0.19,-0.9,1.3)
g.barrel("barrel","green",0.135,1.3,3.4)
g.barrel("barrel","green",0.11,3.4,4.95)
for x in (1.33,2.0,2.55,3.4,4.2): g.barrel("barrel","steel",0.15 if x<3.5 else 0.125,x-0.035,x+0.035)
g.box("barrel","steel",(0.14,0.62,0.16),(2.5,0,0.14),bev=0.03)
g.barrel("muzzle","steel",0.13,4.9,5.05)
for x in (5.14,5.34,5.54): g.barrel("muzzle","steel",0.21,x-0.05,x+0.05)
for y in (-0.16,0.16): g.box("muzzle","steel",(0.6,0.05,0.13),(5.3,y,0))
g.barrel("muzzle","black",0.075,5.57,5.61)
g.tube("muzzle","steel",[(4.8,0,-0.12),(4.8,0,-0.36),(5.0,0,-0.36),(5.0,0,-0.12)],0.035)  # towing eye
# equilibrators and elevation struts
for s in (1,-1):
    a,b = (-0.55,s*0.3,0.9), g.pos(1.0,s*0.3,-0.2)
    mid = tuple(a[i]+(b[i]-a[i])*0.55 for i in range(3))
    m.tube("hydraulics","steel",[a,mid],0.085); m.tube("hydraulics","chrome",[mid,b],0.05)
# handwheels, sights, hoses
for s in (1,-1):
    cx,cy,cz = -0.25,s*0.75,1.2
    ring = [(cx+0.2*math.cos(k*math.pi/8),cy,cz+0.2*math.sin(k*math.pi/8)) for k in range(17)]
    m.tube("controls","black",ring,0.022)
    for k in range(4): m.tube("controls","steel",[(cx,cy,cz),ring[k*4]],0.013)
    m.tube("controls","steel",[(cx,s*0.5,cz),(cx,cy,cz)],0.035)
    m.box("sights","green2",(0.3,0.2,0.32),(0.05,s*0.68,1.72),bev=0.04)
    m.box("glass","glass",(0.02,0.13,0.1),(0.21,s*0.68,1.76))
    m.tube("hoses","black",[(-0.7,s*0.3,0.9),(-1.1,s*0.6,0.45),(-1.9,s*0.9,0.55),(-2.6,s*1.2,0.62)],0.028)
# ready ammunition: projectiles and charge tubes beside the gun
for i in range(6):
    x,y = -2.4+i*0.24, -2.4
    m.cyl("ammo","green2",0.078,0.55,(x,y,0.36),segs=20)
    m.part("ammo","green",f"cone(0.078,0.015,0.25,segs=20) | move({x:.3f},{y},0.760)")
    m.cyl("ammo","lamp",0.081,0.035,(x,y,0.56),segs=20)
m.box("ammo","black",(1.6,0.5,0.08),(-1.8,-2.4,0.04))
for j in range(4): m.cyl("charges","green",0.09,0.8,(-1.9,2.2+j*0.2,0.1),"x",20)
for j in range(3): m.cyl("charges","green",0.09,0.8,(-1.9,2.3+j*0.2,0.26),"x",20)
human(m, 1.6, -2.6)
m.build("m777")
