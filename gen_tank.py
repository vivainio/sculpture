import math
L=[]
def w(s): L.append(s)
MAT=dict(olive='mat("olive",color=(0.29,0.34,0.19),roughness=0.75)',
 olive2='mat("olive_dark",color=(0.22,0.26,0.15),roughness=0.8)',
 rubber='mat("rubber",color=(0.06,0.06,0.06),roughness=0.95)',
 track='mat("track_steel",color=(0.17,0.15,0.13),metallic=0.6,roughness=0.65)',
 steel='mat("gunmetal",color=(0.18,0.2,0.22),metallic=0.8,roughness=0.4)',
 glass='mat("optic",color=(0.1,0.35,0.5),metallic=0.3,roughness=0.1)',
 lamp='mat("lamp",color=(0.95,0.9,0.7),emissive=(0.6,0.55,0.35))')
groups={}
def part(group,mat,expr,pre=None):
    n=f"_p{len(L)}"
    w(f"{n} = {expr} | {MAT[mat]}")
    groups.setdefault(group,[]).append(n)
def f(v): return f"{v:.3f}"
def t(*v): return "("+",".join(f(a) for a in v)+")"
def box(g,m,size,at,rot=(0,0,0),bev=0):
    e=f"box({size[0]},{size[1]},{size[2]})"
    if bev: e+=f" | bevel(all,{bev})"
    part(g,m,e+f" | rot{t(*rot)} | move{t(*at)}")
def cyl(g,m,r,h,at,axis="z",segs=24,rot=(0,0,0)):
    part(g,m,f"cyl({r},{h},segs={segs},axis={axis}) | rot{t(*rot)} | move{t(*at)}")
def tube(g,m,pts,r):
    part(g,m,"tube([%s],r=%s)"%(",".join(t(*p) for p in pts),r))
def loft(g,m,sections):
    s=",".join("(%s,[%s])"%(f(z),",".join(t(*p) for p in pts)) for z,pts in sections)
    part(g,m,f"loft([{s}])")
def plan(xr,xf,hw,cut=0.0):
    return [(xr,-hw),(xf-cut,-hw),(xf,-hw+cut),(xf,hw-cut),(xf-cut,hw),(xr,hw)]

# hull: lower tub and sloped upper glacis
loft("hull","olive2",[(0.45,plan(-3.0,2.75,1.25)),(1.05,plan(-3.45,3.55,1.3))])
loft("hull","olive",[(1.05,plan(-3.5,3.6,1.45,0.3)),(1.38,plan(-3.5,3.15,1.95,0.3)),(1.62,plan(-3.35,2.1,1.8,0.2))])

# running gear
wheels=[(x,0.55,0.42) for x in (-2.4,-1.6,-0.8,0,0.8,1.6,2.4)]
spk=(-3.25,0.85,0.34); idl=(3.25,0.82,0.34)
def convex(pts):
    pts=sorted(set(pts))
    def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    def half(ps):
        h=[]
        for p in ps:
            while len(h)>1 and cr(h[-2],h[-1],p)<=0: h.pop()
            h.append(p)
        return h[:-1]
    return half(pts)+half(pts[::-1])
loop=convex([(x+(r+0.07)*math.cos(a*math.pi/36),z+(r+0.07)*math.sin(a*math.pi/36)) for x,z,r in wheels+[spk,idl] for a in range(72)])
segs=list(zip(loop,loop[1:]+loop[:1]))
total=sum(math.dist(a,b) for a,b in segs)
N=int(total/0.17); step=total/N
def point(s):
    for a,b in segs:
        d=math.dist(a,b)
        if s<=d:
            k=s/d
            return (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,math.atan2(b[1]-a[1],b[0]-a[0]))
        s-=d
    return (*loop[0],0)
for side in (1,-1):
    y=side*1.72; S="left" if side>0 else "right"
    for i in range(N):
        x,z,a=point(i*step); ang=-math.degrees(a)
        nx,nz=math.sin(a),-math.cos(a)   # outward for CCW loop
        box(f"track_{S}","track",(0.14,0.6,0.07),(x,y,z),(0,ang,0))
        box(f"track_{S}","rubber",(0.07,0.5,0.04),(x+nx*0.05,y,z+nz*0.05),(0,ang,0))
        box(f"track_{S}","track",(0.07,0.06,0.1),(x-nx*0.07,y,z-nz*0.07),(0,ang,0))
    for x,z,r in wheels:
        for o in (-0.15,0.15):
            cyl(f"wheels_{S}","rubber",r,0.14,(x,y+o,z),"y",32)
            cyl(f"wheels_{S}","olive",r-0.09,0.17,(x,y+o,z),"y",32)
        cyl(f"wheels_{S}","steel",0.1,0.55,(x,y,z),"y")
        for k in range(8):
            a=k*math.pi/4
            cyl(f"wheels_{S}","steel",0.025,0.05,(x+0.2*math.cos(a),y+side*0.25,z+0.2*math.sin(a)),"y",8)
        box(f"wheels_{S}","steel",(0.55,0.12,0.1),(x+0.2,side*1.34,z+0.08),(0,20,0))
    for x,z,r in (spk,idl):
        for o in (-0.2,0.2):
            cyl(f"wheels_{S}","steel",r-0.03,0.08,(x,y+o,z),"y",32)
            for k in range(14):
                a=k*2*math.pi/14
                box(f"wheels_{S}","steel",(0.09,0.07,0.07),(x+(r-0.01)*math.cos(a),y+o,z+(r-0.01)*math.sin(a)),(0,-math.degrees(a),0))
        cyl(f"wheels_{S}","olive",0.17,0.55,(x,y,z),"y")
    for x in (-1.8,0,1.8):
        cyl(f"wheels_{S}","rubber",0.09,0.35,(x,y,1.05),"y")
    # fenders and side skirts
    box("fenders","olive",(6.8,0.72,0.05),(0,y,1.36))
    for i in range(8):
        x=-2.8+i*0.8
        box("skirts","olive" if i%2 else "olive2",(0.77,0.06,0.55),(x,side*2.08,1.08),bev=0.02)
        for bx in (-0.28,0.28):
            cyl("skirts","steel",0.028,0.04,(x+bx,side*2.12,1.28),"y",8)
    box("skirts","rubber",(0.3,0.66,0.4),(3.68,y,1.12),(0,-20,0))
    box("skirts","rubber",(0.05,0.66,0.5),(-3.72,y,0.98))
    # stowage bins
    for x in (-2.7,-1.8,-0.9):
        box("stowage","olive2",(0.8,0.32,0.18),(x,side*1.86,1.48),bev=0.03)
        box("stowage","steel",(0.06,0.04,0.1),(x,side*2.03,1.5))
    # headlights, tow hooks
    cyl("details","olive2",0.11,0.16,(3.2,side*1.5,1.48),"x")
    cyl("details","lamp",0.08,0.03,(3.29,side*1.5,1.48),"x")
    tube("details","steel",[(3.36,side*1.38,1.45),(3.36,side*1.38,1.66),(3.15,side*1.5,1.68),(3.15,side*1.62,1.45)],0.018)
    for x in (3.55,-3.52):
        box("details","steel",(0.14,0.1,0.18),(x,side*0.85,0.95),bev=0.02)
    tube("details","steel",[(2.3,side*1.5,1.66),(1.2,side*1.66,1.66),(-1.0,side*1.68,1.66),(-2.6,side*1.6,1.66),(-3.3,side*1.3,1.66)],0.025)

# glacis armour blocks: follow the upper slope from (x=3.15,z=1.38) to (2.1,1.62)
slope=math.degrees(math.atan2(0.24,1.05))
for i,x in enumerate((2.95,2.62,2.29)):
    z=1.38+(3.15-x)/1.05*0.24+0.05
    for j in range(-4,5):
        box("era","olive" if (i+j)%2 else "olive2",(0.3,0.3,0.09),(x,j*0.33,z),(0,slope,0),0.02)
# driver hatch and periscopes
cyl("details","olive2",0.3,0.06,(1.75,0,1.65))
for y in (-0.2,0,0.2):
    box("optics","glass",(0.05,0.13,0.07),(2.05,y,1.69))
# engine deck grilles and exhaust
for side in (1,-1):
    box("deck","steel",(1.3,0.9,0.03),(-2.55,side*0.6,1.63))
    for i in range(10):
        box("deck","olive2",(0.05,0.85,0.05),(-3.1+i*0.123,side*0.6,1.66),(0,30,0))
    cyl("deck","steel",0.13,0.3,(-3.55,side*0.9,1.25),"x")
    cyl("deck","rubber",0.09,0.32,(-3.57,side*0.9,1.25),"x")
    cyl("fuel","olive2",0.28,0.95,(-3.75,side*0.62,1.62),"y")
    for o in (-0.3,0.3):
        cyl("fuel","steel",0.29,0.05,(-3.75,side*0.62+o,1.62),"y")

# turret
cyl("turret_ring","steel",1.25,0.12,(-0.25,0,1.66),segs=48)
def tp(k):
    return [(-2.15*k,-1.15*k),(-1.4,-1.5*k),(0.45,-1.45*k),(1.55*k,-0.45),(1.55*k,0.45),(0.45,1.45*k),(-1.4,1.5*k),(-2.15*k,1.15*k)]
loft("turret","olive",[(1.70,tp(0.92)),(2.05,tp(1.0)),(2.50,tp(0.80))])
for side in (1,-1):
    yaw=-side*math.degrees(math.atan2(1.0,1.1))
    for i in range(4):
        k=(i+0.5)/4
        x=0.5+1.0*k; y=side*(1.43-0.95*k)
        for z,dx in ((1.92,0.0),(2.17,-0.08)):
            box("era","olive2" if i%2 else "olive",(0.33,0.14,0.22),(x+dx+0.04,y+side*0.03,z),(0,0,yaw),0.02)
    for i in range(5):
        box("era","olive",(0.33,0.1,0.34),(-1.25+i*0.37,side*1.45,2.06),(side*18,0,0),0.02)
    # smoke dischargers
    for i in range(4):
        for j in range(2):
            x=-0.55-i*0.17-j*0.05; y=side*(1.45+j*0.07); z=2.34+j*0.13
            cyl("smoke","steel",0.055,0.3,(x,y,z),"z",12,(-side*50,0,0))
    # turret bustle basket
    for z in (1.85,2.05,2.3):
        tube("basket","steel",[(-1.95,side*1.25,z),(-2.65,side*1.15,z),(-2.65,0,z)],0.022)
    for y in (0.3,0.75,1.15):
        cyl("basket","steel",0.022,0.47,(-2.65,side*y,2.07))
    cyl("basket","olive2",0.16,0.8,(-2.42,side*0.6,2.0),"y")
    # antennas
    cyl("details","steel",0.06,0.14,(-1.55,side*0.95,2.56))
    tube("details","steel",[(-1.55,side*0.95,2.6),(-1.62,side*0.97,3.4),(-1.8,side*1.0,4.2)],0.012)
# mantlet and main gun
box("gun","olive2",(0.6,0.85,0.55),(1.6,0,2.08),bev=0.12)
def gun(m,r,x0,x1,z=2.1,s=32): cyl("gun",m,r,x1-x0,((x0+x1)/2,0,z),"x",s)
gun("olive",0.2,1.7,2.45); gun("steel",0.12,2.4,5.9); gun("olive",0.145,2.6,3.6)
gun("olive",0.21,3.7,4.45); gun("steel",0.215,3.72,3.8); gun("steel",0.215,4.35,4.43)
gun("olive",0.14,4.5,5.5)
for x in (2.62,3.1,3.58,4.52,5.0,5.48): gun("steel",0.152,x-0.025,x+0.025)
gun("steel",0.15,5.82,6.0); gun("rubber",0.085,5.96,6.02)
box("gun","steel",(0.1,0.08,0.09),(5.88,0,2.27))
cyl("gun","rubber",0.04,0.25,(1.9,0.3,2.14),"x")
# commander cupola
cx,cy=-0.7,0.65
cyl("cupola","olive2",0.42,0.2,(cx,cy,2.56),segs=32)
cyl("cupola","olive",0.3,0.08,(cx,cy,2.69),segs=32)
for k in range(8):
    a=k*math.pi/4; deg=math.degrees(a)
    box("cupola","olive",(0.09,0.17,0.11),(cx+0.4*math.cos(a),cy+0.4*math.sin(a),2.66),(0,0,deg),0.015)
    box("optics","glass",(0.02,0.12,0.05),(cx+0.45*math.cos(a),cy+0.45*math.sin(a),2.67),(0,0,deg))
# remote machine gun
cyl("mg","steel",0.05,0.3,(cx+0.3,cy,2.82))
box("mg","steel",(0.5,0.14,0.16),(cx+0.35,cy,3.0),bev=0.02)
cyl("mg","steel",0.028,0.9,(cx+1.0,cy,3.02),"x",12)
cyl("mg","rubber",0.045,0.18,(cx+1.4,cy,3.02),"x",12)
box("mg","olive2",(0.22,0.16,0.18),(cx+0.3,cy+0.17,2.96),bev=0.02)
# loader hatch, sights, sensor mast
cyl("details","olive2",0.32,0.07,(-0.65,-0.65,2.53))
tube("details","steel",[(-0.8,-0.75,2.57),(-0.8,-0.75,2.63),(-0.5,-0.75,2.63),(-0.5,-0.75,2.57)],0.015)
box("sights","olive2",(0.45,0.4,0.28),(0.35,0.62,2.62),bev=0.05)
box("optics","glass",(0.02,0.28,0.15),(0.585,0.62,2.63))
cyl("sights","olive",0.17,0.2,(0.35,-0.65,2.58))
cyl("sights","olive2",0.15,0.2,(0.35,-0.65,2.77))
box("optics","glass",(0.02,0.13,0.1),(0.5,-0.65,2.78))
cyl("sights","steel",0.025,0.5,(-1.75,0,2.74))
box("sights","steel",(0.14,0.14,0.08),(-1.75,0,3.02),bev=0.02)

from milkit import Model, human
scale=Model("_h"); human(scale,1.4,-3.1); L+=scale.lines; groups.update(scale.groups)

for g,names in groups.items():
    w(f"{g} = union([{','.join(names)}])")
open("tank.sculta","w").write('units("m")\n'+"\n".join(L)+"\n")
print(len(L)-len(groups),"parts",N,"links per side")
