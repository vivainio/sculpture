"""NATO warships and a submarine: outward appearance only. Metres, bow towards +x, keel at z=0."""
import math
from milkit import Model, Frame, human, t

def plan(stations):
    """Deck outline from (x, half_beam), stern to bow."""
    return [(x, -w) for x, w in stations] + [(x, w) for x, w in stations[::-1]]

def hull(m, deck_st, draft, depth, paint="haze"):
    """Three waterline levels: keel, waterline, main deck."""
    xs, xb = deck_st[0][0], deck_st[-1][0]
    L = xb - xs
    keel  = [(x*0.9 - L*0.005, w*0.35) for x, w in deck_st]
    water = [(x*0.965, w*0.93) for x, w in deck_st]
    m.loft("hull", "hullred", [(0, plan(keel)), (draft, plan(water))])
    m.loft("waterline", "black", [(draft, plan(water)), (draft+0.5, plan(water))])
    m.loft("hull", paint, [(draft+0.5, plan(water)), (depth, plan(deck_st))])
    m.loft("decks", "deck", [(depth, plan(deck_st)), (depth+0.15, plan(deck_st))])

def block(m, g, mat, x0, x1, hw, z0, z1, inx=0.6, iny=0.8, y=0):
    """Deckhouse with inward-sloping faces."""
    def r(a, b, w): return [(a, y-w), (b, y-w), (b, y+w), (a, y+w)]
    m.loft(g, mat, [(z0, r(x0, x1, hw)), (z1, r(x0+inx, x1-inx, hw-iny))])

def beam_at(st, x):
    for (a, wa), (b, wb) in zip(st, st[1:]):
        if a <= x <= b: return wa + (wb-wa)*(x-a)/(b-a)
    return 0

def rails(m, st, z, x0, x1, step=4.0):
    for s in (1, -1):
        pts = [(x, s*(beam_at(st, x)-0.25)) for x in [x0+i*step for i in range(int((x1-x0)/step)+1)]]
        for h in (0.55, 1.05): m.tube("rails", "steel", [(x, y, z+h) for x, y in pts], 0.05)
        for x, y in pts: m.cyl("rails", "steel", 0.06, 1.1, (x, y, z+0.55), "z", 6)

def vls(m, x, y, z, nx, ny, pitch=1.1):
    m.box("vls", "haze2", (nx*pitch+0.6, ny*pitch+0.6, 0.35), (x, y, z+0.17))
    for i in range(nx):
        for j in range(ny):
            m.box("vls", "black", (pitch*0.75, pitch*0.75, 0.12), (x+(i-(nx-1)/2)*pitch, y+(j-(ny-1)/2)*pitch, z+0.39), bev=0.03)

def gun(m, x, z):
    m.cyl("gun", "haze2", 2.0, 0.5, (x, 0, z+0.25), segs=32)
    block(m, "gun", "haze", x-2.0, x+1.8, 1.6, z+0.5, z+2.6, 0.7, 0.6)
    f = Frame(m, (x+1.1, 0, z+1.6), 6)
    f.barrel("gun", "haze2", 0.28, 0, 2.0); f.barrel("gun", "steel", 0.14, 2.0, 6.5)
    f.barrel("gun", "black", 0.11, 6.5, 6.6)

def ciws(m, x, y, z):
    m.cyl("ciws", "haze2", 0.9, 1.0, (x, y, z+0.5), segs=24)
    m.cyl("ciws", "white", 0.75, 1.6, (x, y, z+2.0), segs=24)
    m.part("ciws", "white", f"sphere(0.75,segs=24) | move({x:.3f},{y:.3f},{z+2.8:.3f})")
    for dy in (-0.12, 0, 0.12): m.cyl("ciws", "black", 0.06, 1.8, (x+1.3, y+dy, z+1.7), "x", 8)

def boat(m, x, y, z, s):
    m.loft("boats", "black", [(z, plan([(x-3, 0.4), (x+2, 0.4), (x+3.2, 0.1)])[:]),
                              (z+0.8, plan([(x-3.3, 1.0), (x+2.3, 1.0), (x+3.8, 0.1)]))]) if y == 0 else None
    o = [(a, b+y) for a, b in plan([(x-3.3, 1.0), (x+2.3, 1.0), (x+3.8, 0.1)])]
    k = [(a, b+y) for a, b in plan([(x-3, 0.45), (x+2, 0.45), (x+3.2, 0.1)])]
    m.loft("boats", "black", [(z, k), (z+0.9, o)])
    m.box("boats", "haze2", (1.4, 0.9, 0.8), (x-0.8, y, z+1.2), bev=0.15)
    for dx in (-2, 1.8): m.tube("davits", "steel", [(x+dx, y-s*1.4, z-0.3), (x+dx, y-s*1.2, z+2.4), (x+dx, y, z+2.4)], 0.15)

def mast(m, x, z, h, spread=2.2):
    for dx, dy in ((-spread, -spread/2), (-spread, spread/2), (spread/2, 0)):
        m.tube("mast", "haze2", [(x+dx, dy, z), (x+dx*0.15, dy*0.15, z+h*0.75)], 0.28)
    m.cyl("mast", "haze2", 0.22, h*0.45, (x, 0, z+h*0.85))
    for k, w in ((0.45, spread*1.6), (0.62, spread*1.3), (0.82, spread)):
        m.box("mast", "haze", (1.2, w*2, 0.25), (x-0.3, 0, z+h*k), bev=0.05)
        for s in (1, -1): m.cyl("mast", "white", 0.3, 0.6, (x-0.3, s*w, z+h*k+0.4), segs=12)
    for s in (1, -1): m.tube("mast", "steel", [(x, s*0.3, z+h), (x-0.6, s*1.6, z+h*1.12)], 0.05)

def windows(m, x, hw, z, n=9):
    for i in range(n):
        m.box("windows", "glass", (0.15, hw*2/n*0.75, 0.8), (x, -hw+(i+0.5)*hw*2/n, z))

def helideck(m, x, z, r):
    ring = [(x+r*math.cos(k*math.pi/16), r*math.sin(k*math.pi/16), z) for k in range(33)]
    m.tube("markings", "white", ring, 0.09)
    m.box("markings", "white", (2*r+3, 0.2, 0.05), (x, 0, z))
    for y in (-r*0.45, r*0.45): m.box("markings", "white", (r, 0.3, 0.05), (x, y, z))
    m.box("markings", "white", (0.3, r*0.9, 0.05), (x, 0, z))

def crew(m, spots):
    for x, y, z in spots:            # figures on deck; human() stands on z=0, so shift it up
        start = len(m.lines)
        human(m, x, y)
        for i in range(start, len(m.lines)):
            m.lines[i] = m.lines[i].replace(" | mat(", f" | move(0,0,{z:.3f}) | mat(", 1)

def burke(m):
    st = [(-77, 7.5), (-60, 9.0), (-25, 10), (15, 10), (42, 7.6), (62, 3.8), (72, 1.5), (78, 0.25)]
    D = 12.5
    hull(m, st, 6.0, D); rails(m, st, D+0.15, -75, 73)
    gun(m, 53, D); vls(m, 40, 0, D+0.15, 4, 8, 1.2)
    block(m, "super", "haze", 6, 32, 8.2, D, D+9, 1.5, 1.4)
    for s in (1, -1):                       # flat SPY radar faces, fore and aft
        for x, tilt in ((31.15, -9.5), (6.85, 9.5)):
            m.cyl("radar", "haze2", 2.2, 0.3, (x, s*4.3, D+5.6), "x", 8, (0, tilt, 0))
    block(m, "super", "haze", 17, 28, 5.0, D+9, D+12.5, 0.8, 0.6); windows(m, 27.5, 4.3, D+11, 11)
    mast(m, 13, D+9, 19)
    for x in (-2, -20):                      # two funnels
        block(m, "funnels", "haze", x-6, x+6, 4.2, D, D+10, 1.6, 1.4)
        for dx in (-2, 2): m.cyl("funnels", "black", 1.1, 2.0, (x+dx, 0, D+10.6), segs=16)
    block(m, "super", "haze", -14, 6, 5.5, D, D+4, 0.5, 0.5)
    ciws(m, 34.5, 0, D); ciws(m, -30, 0, D+6.5)
    for s in (1, -1):
        boat(m, -3, s*8.2, D+1.2, s)
        for i in range(3): m.cyl("torpedo", "haze2", 0.3, 4.5, (-35, s*7.6+(i-1)*0.65, D+1.1), "x", 16)
    vls(m, -37, 0, D+0.15, 8, 8, 1.1)
    block(m, "hangar", "haze", -53, -27, 6.8, D, D+6.5, 0.6, 0.6)
    for y in (-3.1, 3.1): m.box("hangar", "haze2", (0.2, 5.2, 4.8), (-52.6, y, D+2.6))
    helideck(m, -65, D+0.2, 5.5)
    crew(m, [(64, 1.5, D+0.15), (-70, -5, D+0.15), (-58, 4, D+0.15)])

def type45(m):
    st = [(-76, 8.5), (-55, 10), (-10, 10.6), (25, 9.8), (50, 6.8), (66, 3.2), (76, 0.25)]
    D = 12.5
    hull(m, st, 5.5, D); rails(m, st, D+0.15, -74, 70)
    gun(m, 53, D); vls(m, 40, 0, D+0.15, 4, 6, 1.5)
    block(m, "super", "haze", 2, 31, 8.8, D, D+8.5, 2.2, 1.8)
    block(m, "super", "haze", 14, 27, 5.6, D+8.5, D+12, 1.2, 0.9); windows(m, 26.2, 4.6, D+10.4, 11)
    block(m, "mast", "haze", 8, 18, 4.0, D+8.5, D+25, 3.6, 2.9)      # enclosed main mast
    m.cyl("radar", "haze2", 1.2, 0.8, (13, 0, D+25.4), segs=24)
    m.part("radar", "white", f"sphere(3.1,segs=40) | move(13,0,{D+28.6:.3f})")
    block(m, "funnels", "haze", -12, 0, 4.6, D, D+13, 2.6, 2.0)
    for dx in (-8, -4): m.cyl("funnels", "black", 1.0, 1.6, (dx, 0, D+13.6), segs=16)
    block(m, "super", "haze", -28, -12, 6.8, D, D+6, 0.8, 0.8)
    mast(m, -22, D+6, 9, 1.6)
    m.box("radar", "haze2", (0.6, 8.0, 2.6), (-22, 0, D+16), (0, -12, 0), 0.15)   # long-range radar
    for s in (1, -1): boat(m, -5, s*8.6, D+1.2, s); ciws(m, -16, s*5.2, D+6)
    block(m, "hangar", "haze", -48, -28, 7.6, D, D+7, 0.8, 0.8)
    m.box("hangar", "haze2", (0.2, 8.5, 5.4), (-47.5, 0, D+2.9))
    helideck(m, -62, D+0.2, 6.0)
    crew(m, [(62, 1.2, D+0.15), (-72, -5, D+0.15)])

def visby(m):
    st = [(-36, 4.6), (-20, 5.2), (8, 5.2), (22, 3.8), (32, 1.6), (36.5, 0.2)]
    D = 5.6
    hull(m, st, 2.4, D, "haze2"); rails(m, st, D+0.1, -35, -22, 2.6)
    f = Frame(m, (20, 0, D+1.2), 3)                              # faceted stealth 57 mm mount
    block(m, "gun", "haze", 17.6, 22.4, 1.5, D, D+1.8, 1.1, 0.9)
    f.barrel("gun", "haze2", 0.11, 1.0, 4.0)
    block(m, "super", "haze", -18, 14, 4.9, D, D+3.6, 2.4, 1.3)
    block(m, "super", "haze2", -4, 9, 3.2, D+3.6, D+5.8, 1.6, 1.0); windows(m, 8.1, 2.3, D+4.8, 7)
    block(m, "mast", "haze", -2, 5, 1.8, D+5.8, D+12, 2.4, 1.2)
    m.cyl("mast", "white", 0.7, 1.0, (1.5, 0, D+12.5), segs=20)
    m.tube("mast", "steel", [(1.5, 0, D+13), (1.5, 0, D+15.5)], 0.07)
    for s in (1, -1):
        for x in (-12, -5, 6): m.box("doors", "haze2", (3.6, 0.12, 1.3), (x, s*(4.15), D+1.7), (s*20, 0, 0))
        m.box("exhaust", "black", (2.6, 0.25, 0.7), (-32, s*4.5, 3.9))
    m.box("stern", "black", (0.2, 5.0, 1.6), (-35.3, 0, 4.2))
    helideck(m, -27, D+0.15, 3.6)
    crew(m, [(27, 0.6, D+0.1), (-33, -2.5, D+0.1)])

def type212(m):
    R = 3.5
    def body(g, mat, stations, n=40):
        secs = []
        for x, r in stations:
            secs.append("(%.3f,[%s])" % (x, ",".join(t(-r*math.sin(a), r*math.cos(a)) for a in (2*math.pi*i/n for i in range(n)))))
        m.part(g, mat, f"loft([{','.join(secs)}]) | rot(0,90,0) | move(0,0,{R})")
    body("hull", "subblack", [(-28, 0.25), (-24, 1.1), (-18, 2.45), (-11, 3.2), (-5, R), (17, R), (22, 3.15), (25.5, 2.3), (27.3, 1.3), (28, 0.3)])
    for x in (-10, -2, 6, 14): body("seams", "black", [(x-0.06, R+0.02), (x+0.06, R+0.02)])
    for i in range(14):                                          # hull casing
        m.box("casing", "black", (0.08, 1.8, 0.05), (-12+i*2.1, 0, 2*R+0.02))
    def fin(g, mat, profile, th, y=0):
        m.side(g, mat, profile, th, y)
    fin("sail", "subblack", [(3, 6.6), (13, 6.6), (12.2, 11.8), (4.6, 11.8)], 2.2)
    for x, h in ((6, 3.4), (7.6, 4.6), (9.2, 2.6), (10.4, 1.8)):
        m.cyl("periscopes", "steel", 0.16, h, (x, 0, 11.8+h/2), segs=12)
        m.cyl("periscopes", "black", 0.3, 0.6, (x, 0, 11.8+h), segs=12)
    for s in (1, -1):
        m.box("planes", "subblack", (2.2, 3.4, 0.28), (9, s*2.4, 9.4), bev=0.1)       # sail planes
    for roll in (45, 135, 225, 315):                             # X-form rudders
        a = math.radians(roll)
        m.box("rudders", "subblack", (3.0, 0.3, 3.6), (-22, 3.0*math.cos(a), R+3.0*math.sin(a)), (roll-90, 0, 0), 0.1)
    m.cyl("propeller", "steel", 0.5, 1.2, (-28.4, 0, R), "x", 24)
    for k in range(7):
        a = 2*math.pi*k/7
        m.box("propeller", "chrome", (0.18, 0.75, 2.0), (-28.7, -1.25*math.sin(a), R+1.25*math.cos(a)), (k*360/7, 0, 28), 0.06)
    for s in (1, -1):
        for i in range(3): m.cyl("tubes", "black", 0.3, 0.2, (26.6, s*(0.7+i*0.45), R-0.6), "x", 16)
        for i in range(12): m.cyl("vents", "black", 0.14, 0.08, (-2+i*1.3, s*(R-0.02), R-0.8), "y", 10)
    for x in (-12, 14): m.box("cradle", "haze2", (1.6, 5.5, 0.9), (x, 0, 0.1), bev=0.15)
    crew(m, [(-4, -0.3, 2*R), (18, 0, 2*R-0.05)])

def queen_elizabeth(m):
    st = [(-135, 17), (-95, 19), (40, 19), (85, 14), (115, 7), (133, 1.2)]
    D = 29
    hull(m, st, 11, D-3)
    outline = [(-142,-22), (-60,-36), (20,-36), (60,-28), (138,-13), (142,4), (110,22), (60,34), (-90,34), (-142,26)]
    m.loft("flight_deck", "haze2", [(D-3, outline), (D, outline)])
    m.loft("flight_deck", "deck", [(D, outline), (D+0.3, outline)])
    m.side("ski_jump", "deck", [(96, D+0.2), (140, D+0.2), (140, D+6.5), (124, D+2.6), (110, D+0.9)], 17, 11)
    for x, L in ((32, 26), (-42, 30)):                            # twin islands, starboard
        y = -27
        block(m, "islands", "haze", x-L/2, x+L/2, 6.0, D, D+13, 2.0, 1.0, y)
        block(m, "islands", "haze", x-L/2+3, x+L/2-1, 5.6, D+13, D+17, 0.5, 0.4, y)
        for i in range(10): m.box("windows", "glass", (L/13, 0.2, 1.3), (x-L/2+4+i*(L-6)/10, y+5.45, D+15))
        for dx in (-4, 3): block(m, "funnels", "haze2", x+dx-2.4, x+dx+2.4, 2.8, D+17, D+23, 0.8, 0.6, y)
        for dx in (-4, 3): m.box("funnels", "black", (2.4, 3.0, 0.5), (x+dx, y, D+23.2))
        for dx in (-9, 9):
            m.cyl("masts", "haze2", 0.5, 14, (x+dx, y, D+24))
            for h in (27, 30): m.box("masts", "haze", (1.0, 5.0, 0.4), (x+dx, y, D+h))
        m.part("radar", "white", f"sphere(2.4,segs=28) | move({x+9:.1f},{y},{D+33})")
    m.box("radar", "haze2", (2.0, 9.0, 3.0), (23, -27, D+33), (0, -15, 0), 0.4)
    for x in (-95, 68):                                           # deck-edge aircraft lifts
        pass
    for x in (-10, -80):
        for dy in (0,):
            for a, b in ((x-11, x+11),):
                for yy in (-35.3, -20): m.box("lifts", "white", (22, 0.35, 0.12), ((a+b)/2, yy, D+0.36))
                for xx in (a, b): m.box("lifts", "white", (0.35, 15.3, 0.12), (xx, -27.6, D+0.36))
    for x in range(-135, 100, 12):                                # runway centreline
        m.box("markings", "white", (7, 0.5, 0.1), (x, 11, D+0.36))
    for y in (2, 20): m.box("markings", "white", (235, 0.35, 0.1), (-20, y, D+0.34))
    for x in (-112, -80, -46, -12, 24, 60):                       # vertical landing spots
        ring = [(x+6*math.cos(k*math.pi/12), 11+6*math.sin(k*math.pi/12), D+0.4) for k in range(25)]
        m.tube("markings", "white", ring, 0.2)
    def jet(x, y, yaw):
        f = Frame(m, (x, y, D+2.2), 0, yaw)
        def flat(g, mat, pts, z0, z1):
            w = [f.pos(a, b, 0)[:2] for a, b in pts]
            m.loft(g, mat, [(D+2.2+z0, w), (D+2.2+z1, w)])
        flat("jets", "haze2", [(-7.5,-1.8), (3, -1.8), (8.2, -0.25), (8.2, 0.25), (3, 1.8), (-7.5, 1.8)], -0.6, 0.6)
        for s in (1, -1):
            flat("jets", "haze", [(2.0, s*1.7), (-3.2, s*5.4), (-4.6, s*5.4), (-3.6, s*1.7)][::s], -0.1, 0.12)
            flat("jets", "haze", [(-4.8, s*1.6), (-7.4, s*3.6), (-8.4, s*3.6), (-7.4, s*1.6)][::s], -0.1, 0.1)
            f.box("jets", "haze", (2.4, 0.18, 2.0), (-5.6, s*1.7, 1.3), 0.05)
            f.box("jets", "black", (0.3, 0.3, 1.6), (-1.5, s*2.0, -1.4))
        f.box("jets", "black", (0.3, 0.3, 1.6), (4.6, 0, -1.4))
        f.box("jets", "glass", (3.4, 1.0, 0.8), (3.0, 0, 0.8), 0.35)
        f.barrel("jets", "black", 0.7, -8.6, -7.4, segs=20)
    for i in range(5): jet(-105+i*16, -12, 65)
    for i in range(3): jet(55+i*17, -15, 100)
    jet(75, 11, 0)
    for s, x0, x1 in ((1, -90, 55), (-1, -130, -100), (-1, 70, 100)):   # catwalk sponsons
        y = 34 if s > 0 else -30
        for x in range(x0, x1, 9): m.box("sponsons", "haze2", (3.0, 2.0, 1.4), (x, y if s > 0 else (-27 if x < 0 else -22), D-2.6), bev=0.3)
    for x, y in ((-133, 20), (118, -10), (-55, 33)): ciws(m, x, y, D+0.3)
    for i in range(7): m.box("openings", "black", (9, 0.3, 5), (-78+i*22, 19.0, 19))
    crew(m, [(-60, -5, D+0.3), (-57, -4, D+0.3), (40, -8, D+0.3), (10, 25, D+0.3), (-125, 0, D+0.3)])

SHIPS = dict(burke=(burke, 25), type45=(type45, 25), visby=(visby, 12), type212=(type212, 10),
             queen_elizabeth=(queen_elizabeth, 75))
for name, (fn, _) in SHIPS.items():
    m = Model(); fn(m); m.build(name)
fleet = Model(); edge = 0
for name in ("queen_elizabeth", "burke", "type45", "visby", "type212"):
    fn, beam = SHIPS[name]
    fleet.offset = edge + beam/2 if edge else 0
    edge = fleet.offset + beam/2 + 14
    fn(fleet)
fleet.build("fleet_lineup")
