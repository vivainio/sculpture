"""Air defence systems: outward appearance only. +y is each vehicle's left."""
import math
from milkit import window, Model, Frame, human, track_run, truck_wheel

def truck(m, front, y, axles, rear):
    """Forward-control military truck. front: bumper x; axles: wheel x positions; rear: frame end x."""
    for s in (1,-1):
        m.box("chassis","black",(front-rear-0.2,0.16,0.3),((front+rear)/2,y+s*0.55,1.05))
        for x in axles: truck_wheel(m,x,y+s*1.05,0.62)
        m.box("windows","black",(0.06,1.0,0.66),(front-0.19,y+s*0.57,2.5),(0,-8,0),0.02)
        m.box("glass","glass",(0.05,0.9,0.56),(front-0.16,y+s*0.57,2.5),(0,-8,0))
        for dx,w in ((0.75,0.55),(1.5,0.5)):
            m.box("windows","black",(w+0.1,0.05,0.62),(front-dx,y+s*1.25,2.45),bev=0.015)
            m.box("glass","glass",(w,0.05,0.52),(front-dx,y+s*1.265,2.45))
        m.box("doors","steel",(0.18,0.05,0.05),(front-1.0,y+s*1.27,1.95))
        m.box("lights","lamp",(0.04,0.22,0.12),(front+0.22,y+s*0.9,1.12))
        m.tube("mirrors","steel",[(front-0.3,y+s*1.25,2.6),(front+0.05,y+s*1.5,2.6),(front+0.05,y+s*1.5,2.0),(front-0.3,y+s*1.25,1.95)],0.022)
        m.box("mirrors","black",(0.07,0.2,0.42),(front+0.06,y+s*1.52,2.3),bev=0.03)
    for x in axles: m.cyl("chassis","steel",0.11,2.0,(x,y,0.62),"y")
    x=rear+0.1
    while x < front-0.3:
        m.box("chassis","black",(0.14,1.1,0.18),(x,y,1.05)); x+=1.1
    m.side("cab","green",[(front-2.0,1.2),(front,1.2),(front,2.15),(front-0.2,3.0),(front-2.0,3.0)],2.5,y)
    for i in range(9): m.box("grille","black",(0.04,0.1,0.5),(front+0.02,y-0.48+i*0.12,1.65))
    m.box("bumper","green2",(0.35,2.5,0.3),(front+0.05,y,1.1),bev=0.05)
    m.cyl("cab_roof","green2",0.36,0.08,(front-1.1,y+0.4,3.04),segs=32)
    m.cyl("exhaust","steel",0.12,1.6,(front-2.25,y-0.9,2.1))

def jack(m, x, y, side, top=1.1):
    m.tube("jacks","green2",[(x,y+side*0.6,top),(x,y+side*1.6,top)],0.09)
    m.cyl("jacks","steel",0.07,top,(x,y+side*1.6,top/2))
    m.cyl("jacks","green2",0.24,0.08,(x,y+side*1.6,0.04),segs=24)

def rams(m, a, b, r=0.09):
    mid=tuple(a[i]+(b[i]-a[i])*0.55 for i in range(3))
    m.tube("hydraulics","steel",[a,mid],r); m.tube("hydraulics","chrome",[mid,b],r*0.62)

def gepard():
    m=Model()
    m.side("hull","green2",[(-3.4,0.5),(2.8,0.5),(3.45,0.95),(-3.5,0.95)],2.2)
    m.side("hull","green",[(-3.5,0.95),(3.5,0.95),(3.55,1.08),(2.0,1.55),(-3.5,1.55)],3.25)
    for s in (1,-1):
        track_run(m,s,s*1.38,[(-2.25+i*0.75,0.5,0.37) for i in range(7)],[(-3.05,0.8,0.31),(3.05,0.76,0.3)],0.52)
        m.box("fenders","green",(6.9,0.6,0.05),(0,s*1.42,1.27))
        for i in range(7): m.box("skirts","green" if i%2 else "green2",(0.86,0.05,0.34),(-2.7+i*0.9,s*1.72,1.12),bev=0.015)
        for x in (-2.6,-1.6,-0.6): m.box("stowage","green2",(0.8,0.3,0.18),(x,s*1.5,1.4),bev=0.03)
        m.cyl("lights","green2",0.11,0.16,(3.1,s*1.3,1.35),"x"); m.cyl("lights","lamp",0.08,0.03,(3.2,s*1.3,1.35),"x")
    for s in (1,-1):
        for i in range(10): m.box("deck","green2",(0.05,0.9,0.04),(-3.3+i*0.1,s*0.6,1.58),(0,28,0))
    m.cyl("deck","green2",0.3,0.07,(2.1,0.6,1.58))
    m.cyl("turret_ring","steel",1.15,0.12,(0,0,1.6),segs=48)
    m.side("turret","green",[(-1.6,1.65),(1.25,1.65),(1.45,2.1),(0.9,2.75),(-1.45,2.75)],2.1)
    for s in (1,-1):
        g=Frame(m,(0.1,s*1.38,2.2),18)
        g.box("gun_housing","green2",(1.9,0.5,0.55),(0.1,0,0),bev=0.12)
        g.cyl("gun_trunnion","steel",0.2,0.4,(0,-s*0.3,0),"y")
        g.barrel("guns","steel",0.085,0.9,1.9); g.barrel("guns","green",0.055,1.8,4.3)
        for x in (2.2,2.7,3.2,3.7): g.barrel("guns","steel",0.07,x-0.04,x+0.04)
        g.barrel("guns","black",0.075,4.25,4.55)
        g.box("guns","steel",(0.22,0.16,0.16),(4.55,0,0),bev=0.03)
        m.box("ammo_bins","green2",(1.1,0.28,0.6),(-0.7,s*1.18,2.15),bev=0.05)
        for i in range(4): m.cyl("smoke","steel",0.055,0.3,(1.05-i*0.19,s*1.18,2.62),"z",12,(-s*45,0,0))
        m.cyl("antennas","steel",0.05,0.14,(-1.3,s*0.85,2.8))
        m.tube("antennas","steel",[(-1.3,s*0.85,2.85),(-1.4,s*0.87,3.9),(-1.65,s*0.9,4.6)],0.012)
        m.cyl("hatches","green2",0.34,0.1,(0.1,s*0.55,2.8),segs=32)
        m.box("sights","green2",(0.3,0.3,0.32),(0.6,s*0.55,2.95),bev=0.06)
        m.box("glass","glass",(0.02,0.2,0.16),(0.76,s*0.55,2.98))
    # tracking radar on the turret face
    m.box("tracker","green2",(0.45,0.7,0.6),(1.55,0,2.25),bev=0.1)
    m.cyl("tracker","green",0.48,0.22,(1.85,0,2.25),"x",40)
    m.cyl("tracker","black",0.4,0.04,(1.97,0,2.25),"x",40)
    m.cyl("tracker","steel",0.08,0.1,(2.02,0,2.25),"x")
    # search radar on its folding arm
    m.tube("search_radar","steel",[(-1.3,0,2.75),(-1.75,0,3.25),(-1.65,0,3.75)],0.09)
    m.box("search_radar","green",(0.22,2.0,0.55),(-1.6,0,3.95),bev=0.1)
    for i in range(13): m.box("search_radar","black",(0.03,0.04,0.48),(-1.48,-0.84+i*0.14,3.95))
    for z in (3.75,4.15): m.tube("search_radar","steel",[(-1.45,-0.95,z),(-1.45,0.95,z)],0.02)
    for y in (0.35,0.6,0.85): window(m,2.3,y,1.6,0,0.18,0.1)
    for s in (1,-1):
        window(m,0.2,s*1.06,2.3,s*90,0.3,0.18); window(m,1.38,s*0.75,2.3,0,0.3,0.16)
    human(m,2.0,-2.8); m.build("gepard")

def stinger():
    m=Model()
    human(m,0,0,0,"green2",arms=False)          # the operator, facing +x
    g=Frame(m,(0.05,-0.19,1.6),22)
    g.barrel("launcher","green",0.07,-0.75,0.75)
    for x in (-0.74,-0.55,0.2,0.55,0.74): g.barrel("launcher","black",0.082,x-0.025,x+0.025)
    g.barrel("launcher","black",0.058,0.75,0.79)
    g.box("launcher","green2",(0.36,0.05,0.1),(0.18,0,-0.11),bev=0.015)
    g.box("launcher","black",(0.06,0.04,0.17),(0.14,0,-0.22),bev=0.012)
    g.cyl("launcher","green2",0.042,0.16,(0.32,0,-0.2),"z")      # battery coolant unit
    g.box("sights","black",(0.05,0.03,0.1),(0.35,0.07,0.11))
    g.box("sights","black",(0.05,0.03,0.08),(-0.02,0.07,0.1))
    for y in (-0.12,0.0,0.12):                                   # folding antenna grid
        g.tube("antenna","steel",[(0.48,y-0.1,-0.28),(0.48,y-0.1,-0.04)],0.007)
    for z in (-0.28,-0.16,-0.04): g.tube("antenna","steel",[(0.48,-0.22,z),(0.48,0.02,z)],0.007)
    for pts in ([(0,-0.22,1.43),(0.02,-0.34,1.17),g.pos(0.14,0,-0.2)],
                [(0,0.22,1.43),(0.27,0.24,1.25),g.pos(0.33,0.02,-0.16)]):
        m.tube("arms","green2",pts,0.05)
        m.box("arms","skin",(0.08,0.07,0.08),pts[-1],bev=0.025)
    m.box("kit","green2",(0.2,0.32,0.4),(-0.2,0,1.25),bev=0.06)
    # transport case and a second, plain figure for scale
    m.box("case","green",(1.75,0.4,0.28),(0.2,-0.9,0.14),bev=0.04)
    for x in (-0.4,0.2,0.8): m.box("case","steel",(0.08,0.43,0.3),(x,-0.9,0.14),bev=0.01)
    human(m,-0.9,0.55,-30); m.build("stinger")

def nasams():
    m=Model()
    truck(m,3.6,0,(2.4,-1.5,-2.9),-3.7)
    m.box("bed","green2",(4.4,2.4,0.14),(-1.55,0,1.37),bev=0.03)
    for x in (0.4,-3.5):
        for s in (1,-1): jack(m,x,0,s,1.15)
    L=Frame(m,(-3.1,0,1.95),32)
    for y in (-0.72,0,0.72):
        for z in (0.25,0.95):
            L.box("canisters","green",(3.9,0.62,0.62),(1.95,y,z),bev=0.05)
            for x in (0.04,1.0,1.95,2.9,3.86): L.box("canisters","green2",(0.1,0.68,0.68),(x,y,z),bev=0.02)
            L.barrel("canisters","black",0.23,3.9,3.94,y=y,z=z,segs=8)
    for s in (1,-1):
        L.box("cradle","steel",(3.6,0.12,0.16),(1.9,s*0.95,-0.16),bev=0.03)
        rams(m,(-0.9,s*0.95,1.45),L.pos(2.5,s*0.95,-0.2))
        m.box("cradle","green2",(0.4,0.16,0.6),(-3.1,s*0.95,1.7),bev=0.05)
    # towed radar beside the launcher
    y=4.2
    m.box("radar_trailer","green2",(3.0,1.7,0.55),(-0.5,y,0.95),bev=0.08)
    for s in (1,-1):
        truck_wheel(m,-0.7,y+s*1.05,0.5,0.5,0.32)
        jack(m,-1.8,y,s,0.9); jack(m,0.8,y,s,0.9)
    m.tube("radar_trailer","steel",[(1.0,y-0.5,0.8),(2.1,y,0.75),(1.0,y+0.5,0.8)],0.06)
    m.cyl("radar","steel",0.45,0.5,(-0.6,y,1.45),segs=32)
    R=Frame(m,(-0.6,y,2.25),0)
    m.box("radar","green2",(0.5,1.2,0.5),(-0.75,y,1.95),bev=0.08)
    m.box("radar","green",(0.28,1.85,1.35),(-0.6,y,2.55),(0,-20,0),0.1)
    for i in range(11): m.box("radar","black",(0.03,0.05,1.15),(-0.45,y-0.75+i*0.15,2.55),(0,-20,0))
    human(m,2.0,-2.6); m.build("nasams")

def iris_t():
    m=Model()
    truck(m,4.1,0,(2.9,1.4,-1.7,-3.1),-4.2)
    m.box("bed","green2",(5.6,2.45,0.16),(-1.45,0,1.38),bev=0.03)
    for x in (0.2,-4.0):
        for s in (1,-1): jack(m,x,0,s,1.2)
    m.box("electronics","green",(1.9,2.3,1.5),(0.35,0,2.22),bev=0.08)
    for s in (1,-1):
        for x in (-0.1,0.8): m.box("electronics","green2",(0.75,0.05,1.2),(x,s*1.17,2.22),bev=0.02)
    L=Frame(m,(-3.6,0,1.85),90)       # eight canisters stood upright
    for y in (-0.78,-0.26,0.26,0.78):
        for x in (-3.6,-3.04):
            m.box("canisters","green",(0.5,0.48,4.0),(x,y,3.65),bev=0.06)
            for z in (1.75,2.7,3.65,4.6,5.55): m.box("canisters","green2",(0.55,0.52,0.09),(x,y,z),bev=0.02)
            m.cyl("canisters","black",0.18,0.04,(x,y,5.67),segs=24)
    for s in (1,-1):
        m.box("frame","steel",(1.3,0.12,0.2),(-3.32,s*1.12,1.6),bev=0.03)
        m.tube("frame","steel",[(-3.9,s*1.12,1.6),(-3.9,s*1.12,4.4),(-2.8,s*1.12,4.4),(-2.8,s*1.12,1.6)],0.06)
        rams(m,(-1.6,s*1.0,1.5),(-2.8,s*1.12,3.6))
    m.cyl("antennas","steel",0.05,0.2,(0.3,0.9,3.05)); m.tube("antennas","steel",[(0.3,0.9,3.1),(0.3,0.92,4.6)],0.02)
    human(m,2.0,-2.6); m.build("iris_t")

def patriot():
    m=Model()
    # tractor and semi-trailer launcher
    truck(m,6.4,0,(5.2,3.8),2.2)
    m.cyl("fifth_wheel","steel",0.55,0.18,(2.9,0,1.3),segs=32)
    for s in (1,-1):
        m.box("trailer","green2",(7.0,0.2,0.35),(-0.4,s*0.8,1.45),bev=0.04)
        for x in (-2.6,-3.95): truck_wheel(m,x,s*1.1,0.6,0.6,0.42)
        for x in (-0.6,1.4): jack(m,x,0,s,1.25)
    for x in (3.0,1.6,0.2,-1.2,-2.6,-3.8): m.box("trailer","green2",(0.18,1.6,0.25),(x,0,1.45))
    m.box("generator","green",(1.5,1.9,1.0),(1.75,0,2.15),bev=0.08)
    for i in range(9): m.box("generator","black",(0.08,0.04,0.7),(1.2+i*0.14,-0.97,2.15))
    m.cyl("turntable","steel",0.9,0.2,(-2.0,0,1.75),segs=48)
    m.box("turntable","green2",(2.2,2.0,0.35),(-2.0,0,2.0),bev=0.08)
    L=Frame(m,(-3.6,0,2.55),38)
    for y in (-0.55,0.55):
        for z in (0.35,1.4):
            L.box("canisters","green",(5.2,1.02,0.98),(2.3,y,z),bev=0.04)
            for x in (-0.25,0.7,1.7,2.7,3.7,4.85): L.box("canisters","green2",(0.12,1.08,1.04),(x,y,z),bev=0.02)
            L.box("canisters","black",(0.04,0.8,0.76),(4.93,y,z),bev=0.01)
    for s in (1,-1):
        L.box("cradle","steel",(4.6,0.16,0.22),(2.2,s*0.85,-0.28),bev=0.04)
        rams(m,(-0.9,s*0.85,2.1),L.pos(2.9,s*0.85,-0.35),0.12)
    # phased-array radar on its own trailer
    y=5.5
    m.box("radar_shelter","green",(4.2,2.4,1.5),(-1.0,y,2.1),bev=0.1)
    m.box("radar_shelter","green2",(5.0,2.3,0.3),(-0.9,y,1.25),bev=0.04)
    for s in (1,-1):
        for x in (-2.4,-1.1): truck_wheel(m,x,y+s*1.1,0.6,0.6,0.42)
        jack(m,-3.2,y,s,1.2); jack(m,0.9,y,s,1.2)
    m.tube("radar_shelter","steel",[(1.6,y-0.7,1.25),(3.0,y,1.2),(1.6,y+0.7,1.25)],0.1)
    A=Frame(m,(1.3,y,1.9),68)         # antenna face, leaning back
    A.box("antenna","green2",(2.9,2.5,0.4),(1.45,0,0),bev=0.1)
    A.cyl("antenna","green",1.0,0.1,(1.75,0,-0.24),"z",48)
    A.cyl("antenna","black",0.88,0.04,(1.75,0,-0.31),"z",48)
    for yy,x in ((-0.85,0.45),(0.85,0.45),(0,0.35),(-0.9,2.65),(0.9,2.65)):
        A.cyl("antenna","black",0.17,0.06,(x,yy,-0.23),"z",24)
    for s in (1,-1): rams(m,(-0.4,y+s*0.9,2.85),A.pos(1.9,s*0.9,0.2))
    human(m,3.0,-2.8); m.build("patriot")

for fn in (stinger,gepard,nasams,iris_t,patriot): fn()
