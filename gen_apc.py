"""NATO armoured personnel carriers: outward appearance only. +y is each vehicle's left."""
import math
from milkit import window, Model, Frame, human, track_run, truck_wheel

def periscopes(m, cx, cy, z, r=0.36, n=7, g="hatches"):
    m.cyl(g,"green2",r,0.14,(cx,cy,z+0.07),segs=32)
    m.cyl(g,"green",r-0.09,0.07,(cx,cy,z+0.17),segs=32)
    for k in range(n):
        a=k*2*math.pi/n; d=math.degrees(a)
        m.box(g,"green",(0.09,0.15,0.1),(cx+r*math.cos(a),cy+r*math.sin(a),z+0.18),(0,0,d),0.012)
        m.box("glass","glass",(0.02,0.1,0.05),(cx+(r+0.05)*math.cos(a),cy+(r+0.05)*math.sin(a),z+0.185),(0,0,d))

def antenna(m, x, y, z):
    m.cyl("antennas","steel",0.055,0.15,(x,y,z+0.07))
    m.tube("antennas","steel",[(x,y,z+0.14),(x-0.08,y,z+1.1),(x-0.32,y,z+2.0)],0.012)

def lights(m, x, y, z):
    for s in (1,-1):
        m.box("lights","green2",(0.14,0.3,0.18),(x,s*y,z),bev=0.03)
        m.cyl("lights","lamp",0.065,0.03,(x+0.08,s*y,z),"x",16)
        m.tube("fittings","steel",[(x,s*(y-0.22),z-0.12),(x+0.14,s*(y-0.22),z+0.16),(x+0.14,s*(y+0.22),z+0.16),(x,s*(y+0.22),z-0.12)],0.016)

def smoke(m, x, y, z, n=4):
    for s in (1,-1):
        for i in range(n):
            m.cyl("smoke","steel",0.055,0.28,(x-i*0.17,s*y,z),"z",12,(-s*45,0,0))

def ramp(m, x, w, z0, z1):
    """Rear ramp with door, hinges, handles and tail lights."""
    h=z1-z0
    m.box("ramp","green2",(0.1,w,h),(x,0,(z0+z1)/2),bev=0.03)
    m.box("ramp","green",(0.05,w*0.42,h*0.75),(x-0.07,w*0.17,z0+h*0.45),bev=0.02)
    m.box("ramp","steel",(0.04,0.05,0.22),(x-0.11,w*0.02,z0+h*0.45))
    for s in (1,-1):
        m.cyl("ramp","steel",0.07,0.3,(x,s*w*0.35,z0),"y")
        m.cyl("lights","red",0.06,0.04,(x-0.02,s*(w/2+0.14),z1-0.1),"x",12)
        m.box("fittings","steel",(0.12,0.1,0.16),(x-0.04,s*(w/2+0.05),z0+0.1),bev=0.02)

def rws(m, x, y, z):
    """Remote weapon station with heavy machine gun and sight."""
    m.cyl("weapon","steel",0.3,0.12,(x,y,z+0.06),segs=32)
    for s in (1,-1): m.box("weapon","green2",(0.2,0.07,0.5),(x,y+s*0.17,z+0.34),bev=0.02)
    g=Frame(m,(x,y,z+0.52),3)
    g.box("weapon","steel",(0.7,0.2,0.22),(0.05,0,0),bev=0.03)
    g.barrel("weapon","steel",0.035,0.35,1.5,segs=12); g.barrel("weapon","black",0.05,1.4,1.6,segs=12)
    g.box("weapon","green2",(0.34,0.2,0.28),(-0.02,0.26,-0.02),bev=0.03)
    g.box("weapon","green",(0.3,0.22,0.22),(0.05,-0.28,0.04),bev=0.04)
    g.box("glass","glass",(0.02,0.13,0.11),(0.21,-0.28,0.05))

def m113():
    m=Model()
    m.side("hull","green2",[(-2.4,0.45),(2.0,0.45),(2.4,0.9),(-2.4,0.9)],1.7)
    m.side("hull","green",[(-2.45,0.9),(2.45,0.9),(2.45,1.35),(1.55,2.05),(-2.45,2.05)],2.65)
    for s in (1,-1):
        track_run(m,s,s*1.08,[(-1.6+i*0.72,0.45,0.31) for i in range(5)],[(-2.15,0.62,0.24),(2.15,0.66,0.26)],0.4)
        m.box("fenders","green2",(4.9,0.46,0.06),(0,s*1.12,1.0))
        m.box("fenders","rubber",(4.3,0.04,0.3),(-0.1,s*1.36,0.85))
        for x in (-1.6,-0.5,0.6): m.box("stowage","green2",(0.8,0.08,0.4),(x,s*1.36,1.65),bev=0.03)
        antenna(m,-2.15,s*1.05,2.05)
    m.box("trim_vane","green2",(0.09,2.5,0.75),(2.3,0,1.5),(0,-52,0),0.025)
    lights(m,2.45,0.95,1.2)
    for i in range(8): m.box("engine","black",(0.05,0.6,0.04),(0.95+i*0.08,-0.75,2.07))
    m.cyl("engine","steel",0.1,0.8,(1.3,-1.2,2.12),"x")
    periscopes(m,0.3,0,2.05,0.45,8)
    g=Frame(m,(0.55,0,2.55),4)
    g.box("weapon","steel",(0.7,0.16,0.18),(0,0,0),bev=0.02); g.barrel("weapon","steel",0.035,0.3,1.3,segs=12)
    g.box("weapon","green2",(0.3,0.22,0.22),(-0.05,0.2,-0.06),bev=0.03)
    for s in (1,-1): m.box("shields","green",(0.06,0.5,0.5),(0.75,s*0.36,2.55),(0,-10,-s*30),0.015)
    m.cyl("hatches","green2",0.3,0.1,(1.35,0.75,2.1),segs=32)
    m.box("hatches","green",(1.5,1.3,0.08),(-1.3,0,2.08),bev=0.03)
    smoke(m,1.55,1.3,2.1)
    ramp(m,-2.5,1.7,0.6,1.95)
    for s in (1,-1):
        for x in (-1.6,-0.5,0.6): window(m,x,s*1.41,1.68,s*90,0.42,0.2)
    for y,yaw in ((0.75,0),(0.45,45),(1.05,-45)):
        window(m,1.35+0.34*math.cos(math.radians(yaw)),0.75+0.34*math.sin(math.radians(yaw)),2.18,yaw,0.18,0.11)
    human(m,1.0,-2.4); m.build("m113")

def wheeled_hull(m, profile_low, profile_top, wl, wt):
    m.side("hull","green2",profile_low,wl)
    m.side("hull","green",profile_top,wt)

def axles(m, xs, y, r, w):
    for x in xs:
        m.cyl("drivetrain","steel",0.1,2*y,(x,0,r),"y")
        for s in (1,-1):
            truck_wheel(m,x,s*y,r,r,w)
            m.box("drivetrain","black",(0.14,0.3,0.45),(x,s*(y-0.45),r+0.25),bev=0.03)

def fenders(m, xs, y, z, width, r):
    for x in xs:
        for s in (1,-1):
            m.box("fenders","green2",(r*1.1,width,0.07),(x,s*y,z))
            for d in (-1,1): m.box("fenders","green2",(r*0.55,width,0.07),(x+d*r*0.75,s*y,z-r*0.18),(0,d*40,0))

def stryker():
    m=Model()
    wheeled_hull(m,[(-3.4,0.75),(2.5,0.6),(3.4,1.3),(-3.45,1.3)],
                 [(-3.45,1.3),(3.45,1.3),(3.5,1.45),(1.5,2.3),(-3.4,2.3)],1.5,2.7)
    xs=(-2.55,-1.2,0.55,1.9); axles(m,xs,1.2,0.58,0.42); fenders(m,xs,1.3,1.3,0.45,0.58)
    for s in (1,-1):
        for i in range(8):                       # bolt-on side armour
            x=-3.0+i*0.62
            m.box("armour","green" if i%2 else "green2",(0.58,0.08,0.62),(x,s*1.39,1.86),bev=0.02)
            for dx in (-0.21,0.21):
                for dz in (-0.23,0.23): m.cyl("armour","steel",0.022,0.04,(x+dx,s*1.44,1.86+dz),"y",8)
        antenna(m,-3.1,s*1.1,2.3)
        m.tube("basket","steel",[(-0.2,s*1.3,2.45),(-3.3,s*1.3,2.45),(-3.3,0,2.45)],0.022)
        for x in (-0.2,-1.2,-2.2,-3.3): m.cyl("basket","steel",0.022,0.18,(x,s*1.3,2.37))
        for x,L in ((-1.0,0.7),(-2.0,0.9)): m.cyl("kit","green2",0.16,L,(x,s*1.12,2.47),"x")
        m.tube("mirrors","steel",[(2.3,s*1.3,1.95),(2.5,s*1.55,2.35)],0.018)
        m.box("mirrors","black",(0.06,0.18,0.26),(2.5,s*1.57,2.45),bev=0.02)
    lights(m,3.45,0.95,1.38)
    for i in range(10): m.box("engine","black",(0.05,0.8,0.035),(1.7+i*0.09,-0.65,2.22-i*0.09*0.42),(0,23,0))
    m.cyl("hatches","green2",0.34,0.08,(1.5,0.7,2.32),segs=32)
    for dy in (-0.22,0,0.22): m.box("glass","glass",(0.06,0.15,0.09),(1.88,0.7+dy,2.24))
    periscopes(m,0.3,-0.45,2.3)
    rws(m,0.6,0.45,2.3)
    for y in (-0.6,0.6): m.box("hatches","green2",(1.3,0.8,0.08),(-2.0,y,2.33),bev=0.03)
    smoke(m,1.25,1.25,2.45)
    ramp(m,-3.5,1.8,0.95,2.2)
    for s in (1,-1):
        for x in (-2.38,-1.14,0.1,1.34): window(m,x,s*1.44,2.0,s*90,0.3,0.16)
    for y in (-0.55,0.15,0.7): window(m,2.05,y,2.14,0,0.34,0.14)
    human(m,1.2,-2.6); m.build("stryker")

def boxer():
    m=Model()
    wheeled_hull(m,[(-3.7,0.8),(3.0,0.65),(3.9,1.3),(-3.75,1.3)],
                 [(-3.75,1.3),(3.9,1.3),(3.95,1.55),(2.0,2.2),(1.4,2.25),(-3.75,2.25)],1.6,2.9)
    m.side("module","green",[(-3.75,2.25),(1.2,2.25),(0.7,2.85),(-3.75,2.85)],2.9)   # swappable mission module
    m.box("module","black",(4.95,2.92,0.04),(-1.27,0,2.27))
    xs=(-2.7,-1.25,0.75,2.2); axles(m,xs,1.25,0.64,0.46); fenders(m,xs,1.36,1.42,0.5,0.64)
    for s in (1,-1):
        for i in range(5):
            x=-3.2+i*0.9
            m.box("armour","green2",(0.84,0.07,0.8),(x,s*1.49,2.35),bev=0.025)
            for dx in (-0.32,0.32):
                for dz in (-0.3,0.3): m.cyl("armour","steel",0.025,0.04,(x+dx,s*1.53,2.35+dz),"y",8)
        for x in (1.3,2.0): m.box("stowage","green2",(0.6,0.12,0.35),(x,s*1.5,1.62),bev=0.04)
        antenna(m,-3.45,s*1.2,2.85)
        m.tube("mirrors","steel",[(2.7,s*1.4,1.9),(2.95,s*1.68,2.25)],0.018)
        m.box("mirrors","black",(0.06,0.18,0.3),(2.95,s*1.7,2.35),bev=0.02)
    lights(m,3.9,1.05,1.45)
    for i in range(10): m.box("engine","black",(0.05,0.9,0.035),(2.2+i*0.11,-0.65,2.14-i*0.11*0.33),(0,18,0))
    m.cyl("exhaust","black",0.14,0.9,(1.2,-1.5,2.0),"x")
    periscopes(m,1.6,0.7,2.2,0.34,6)
    periscopes(m,0.0,-0.6,2.85)
    rws(m,-0.2,0.55,2.85)
    for y in (-0.6,0.6): m.box("hatches","green2",(1.3,0.8,0.08),(-2.2,y,2.88),bev=0.03)
    smoke(m,0.6,1.35,3.0)
    ramp(m,-3.8,2.0,0.95,2.65)
    for s in (1,-1):
        for x in (-2.3,-1.4,-0.5,0.4): window(m,x,s*1.53,2.5,s*90,0.36,0.18)
    for y in (-0.8,0.1,0.8): window(m,0.95,y,2.55,0,0.4,0.18)
    for y in (0.45,0.7,0.95): window(m,2.05,y,2.24,0,0.18,0.1)
    human(m,1.5,-2.8); m.build("boxer")

def patria():
    m=Model()
    wheeled_hull(m,[(-3.5,0.75),(2.6,0.65),(3.45,1.2),(-3.55,1.2)],
                 [(-3.55,1.2),(3.5,1.2),(3.55,1.4),(2.6,2.45),(-3.55,2.45)],1.55,2.75)
    xs=(-2.4,-0.95,1.85); axles(m,xs,1.22,0.62,0.44); fenders(m,xs,1.3,1.36,0.48,0.62)
    for s in (1,-1):
        m.box("windows","black",(0.07,0.9,0.55),(3.08,s*0.6,1.98),(0,-42,0),0.02)   # crew windscreens
        m.box("glass","glass",(0.06,0.78,0.43),(3.12,s*0.6,2.0),(0,-42,0))
        m.box("windows","black",(0.6,0.05,0.45),(2.0,s*1.39,2.0),bev=0.015)
        m.box("glass","glass",(0.48,0.05,0.34),(2.0,s*1.405,2.0))
        for x in (-2.6,-1.55,-0.5,0.55):
            m.box("panels","green2",(0.95,0.06,0.75),(x,s*1.4,1.9),bev=0.02)
            m.box("glass","glass",(0.26,0.03,0.14),(x,s*1.44,2.05))
        for x in (-0.1,0.55): m.box("stowage","green2",(0.55,0.22,0.35),(x,s*1.42,1.02),bev=0.04)
        antenna(m,-3.2,s*1.1,2.45)
        m.tube("mirrors","steel",[(2.7,s*1.35,2.1),(3.0,s*1.62,2.4)],0.018)
        m.box("mirrors","black",(0.06,0.18,0.3),(3.0,s*1.64,2.5),bev=0.02)
    lights(m,3.5,1.0,1.33)
    for i in range(9): m.box("grille","black",(0.04,0.09,0.3),(3.55,-0.4+i*0.1,1.32))
    m.cyl("exhaust","black",0.13,1.1,(-0.1,-1.48,1.55),"x")
    for y in (0.65,-0.65): m.cyl("hatches","green2",0.34,0.08,(1.7,y,2.47),segs=32)
    periscopes(m,0.4,-0.5,2.45)
    rws(m,0.5,0.45,2.45)
    for y in (-0.6,0.6): m.box("hatches","green2",(1.5,0.8,0.08),(-2.1,y,2.48),bev=0.03)
    smoke(m,1.3,1.25,2.6,3)
    ramp(m,-3.6,1.9,0.95,2.3)
    for s in (1,-1):
        for x in (-2.6,-1.55,-0.5,0.55): window(m,x,s*1.43,2.05,s*90,0.38,0.2)
    human(m,1.0,-2.6); m.build("patria_6x6")

for fn in (m113,stryker,boxer,patria): fn()
