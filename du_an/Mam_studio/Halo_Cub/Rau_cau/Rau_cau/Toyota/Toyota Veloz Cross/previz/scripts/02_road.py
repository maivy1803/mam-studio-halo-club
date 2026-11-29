"""Step 2: the U-shaped interchange, the bridge road, markings, walls, lamps, arrows."""
import bpy, math, importlib, sys, os
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else r"E:\MikeVee\Freelancer\Toyota\Toyota Veloz Cross\previz\scripts"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import lib
importlib.reload(lib)
from lib import *

ROAD = clear_coll("ROAD")
DECK = 1.3          # bridge deck thickness
BAR_H, BAR_W = 0.85, 0.35


# ---------------------------------------------------------------- materials
def road_material():
    m, nt, bsdf, out = new_mat("Asphalt")
    uvn = nt.nodes.new('ShaderNodeUVMap')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(uvn.outputs[0], sep.inputs[0])
    u, v = sep.outputs[0], sep.outputs[1]
    au = M(nt, 'ABSOLUTE', u)
    attr = nt.nodes.new('ShaderNodeAttribute')
    attr.attribute_name = 'mk'
    mk = attr.outputs['Fac']
    yellow = M(nt, 'MULTIPLY', M(nt, 'LESS_THAN', au, 0.10), mk)
    dash = M(nt, 'LESS_THAN', M(nt, 'FRACT', M(nt, 'DIVIDE', v, 9.0)), 0.36)
    lane = M(nt, 'MULTIPLY', M(nt, 'LESS_THAN', M(nt, 'ABSOLUTE', M(nt, 'SUBTRACT', au, 3.6)), 0.07), dash)
    edge = M(nt, 'LESS_THAN', M(nt, 'ABSOLUTE', M(nt, 'SUBTRACT', au, 5.45)), 0.08)
    white = M(nt, 'MULTIPLY', M(nt, 'MAXIMUM', lane, edge), mk)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    nz = nt.nodes.new('ShaderNodeTexNoise')
    nz.inputs['Scale'].default_value = 0.6
    nz.inputs['Detail'].default_value = 4.0
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    col = mixc(nt, nz.outputs[0], (0.022, 0.023, 0.026), (0.050, 0.050, 0.054))
    col = mixc(nt, white, col, (0.82, 0.82, 0.78))
    col = mixc(nt, yellow, col, (0.90, 0.55, 0.02))
    nt.links.new(col, bsdf.inputs['Base Color'])
    paint = M(nt, 'MAXIMUM', white, yellow)
    nt.links.new(M(nt, 'SUBTRACT', 0.82, M(nt, 'MULTIPLY', paint, 0.3)), bsdf.inputs['Roughness'])
    add_haze(nt, bsdf, out)
    return m


m_road = road_material()
m_conc = simple_mat("Concrete", (0.60, 0.60, 0.57), rough=0.85, haze=1)
m_trim = simple_mat("BridgeTrim", (0.62, 0.20, 0.16), rough=0.7, haze=1)
m_brick = simple_mat("IslandBrick", (0.50, 0.16, 0.10), rough=0.8)
m_paint = simple_mat("RoadPaint", (0.85, 0.85, 0.80), rough=0.5)
m_lamp = simple_mat("LampPost", (0.80, 0.82, 0.84), rough=0.4, metal=0.6)


def ribbon(name, pts, wl, wr, mat, mk=None, zoff=0.0):
    T, Nl, S = frames(pts)
    verts, uvs, mkv = [], [], []
    for i, (p, n, s) in enumerate(zip(pts, Nl, S)):
        verts.append(p + n * wl + Vector((0, 0, zoff))); uvs.append((wl, s))
        verts.append(p - n * wr + Vector((0, 0, zoff))); uvs.append((-wr, s))
        f = 1.0 if mk is None else mk[i]
        mkv += [f, f]
    faces = [(2 * i + 1, 2 * i + 3, 2 * i + 2, 2 * i) for i in range(len(pts) - 1)]
    return new_obj(name, verts, faces, [mat], uvs=uvs, coll=ROAD, point_attr={'mk': mkv})


# ---------------------------------------------------------------- U road (east arm -> junction -> west arm)
STEP = 2.0
n_s = int(S_END / STEP)
s_desc = [S_END - i * STEP for i in range(n_s)] + [0.0]
east = [u_center(s, 1) for s in s_desc]
west = [u_center(s, -1) for s in reversed(s_desc[:-1])]
P_u = east + west
S_u = s_desc + list(reversed(s_desc[:-1]))                 # distance from the junction centre
mk_u = [0.0 if s < 30.0 else 1.0 for s in S_u]
ribbon("Road_U", P_u, RW, RW, m_road, mk=mk_u)
T_u, N_u, _ = frames(P_u)
left_edge = [p + n * RW for p, n in zip(P_u, N_u)]        # outer side of the U
right_edge = [p - n * RW for p, n in zip(P_u, N_u)]       # inner side of the U

# ---------------------------------------------------------------- bridge road (stem) heading north
ys = [6.0 + 2.0 * i for i in range(178)] + [362.0 + 20.0 * i for i in range(70)]
P_s = [Vector((0.0, y, z_stem(y))) for y in ys]
ribbon("Road_Bridge", P_s, RW, RW, m_road, mk=[0.0 if y < 28 else 1.0 for y in ys])

# junction corner fillets + parking apron (plain asphalt)
FIL_R = 16.0
arc = [Vector((RW + FIL_R + FIL_R * math.cos(a), RW + FIL_R + FIL_R * math.sin(a), H))
       for a in [-math.pi / 2 - (math.pi / 2) * i / 12 for i in range(13)]]
apron = [(40, -6), (36, -20), (28, -31), (17, -37), (-17, -37), (-28, -31), (-36, -20), (-40, -6)]
buf = MeshBuf()
for sx in (1, -1):
    vs = [(sx * RW, RW, H)] + [(sx * p.x, p.y, p.z) for p in arc]
    fs = [(0, i, i + 1) if sx == 1 else (0, i + 1, i) for i in range(1, len(vs) - 1)]
    buf.add(vs, fs, 0)
buf.add([(x, y, H) for x, y in apron], [tuple(range(len(apron)))], 0)
fill = buf.build("Road_Junction", [m_road], coll=ROAD)
at = fill.data.attributes.new('mk', 'FLOAT', 'POINT')
at.data.foreach_set('value', [0.0] * len(fill.data.vertices))

# ---------------------------------------------------------------- outlines (for walls, barriers, lamps)
i_e = [i for i, s in enumerate(S_u[:len(east)]) if s >= BX]              # east arm + curve down to x = 40
outer = ([left_edge[i] for i in i_e]
         + [Vector((x, y, H)) for x, y in apron[1:-1]]
         + [left_edge[i] for i in range(len(east), len(P_u)) if S_u[i] >= BX])
inner_e = ([right_edge[i] for i in range(len(east)) if S_u[i] >= RW + FIL_R]
           + arc[1:]
           + [Vector((RW, y, z_stem(y))) for y in ys if y > RW + FIL_R + 0.5])
inner_w = [Vector((-p.x, p.y, p.z)) for p in inner_e]


def is_span(p):
    return abs(p.x) < RW + 1 and SPAN0 < p.y < SPAN1


def near_local_road(p):
    return abs(p.x) > 80 and p.y > 107.0


def walls(name, pts, out_sign, slope):
    T, Nl, S = frames(pts)
    outs = [n * out_sign for n in Nl]
    # embankment / deck side
    v, f, fm = [], [], []
    for p, o in zip(pts, outs):
        v.append(p)
        if is_span(p):
            v.append(Vector((p.x, p.y, p.z - DECK)))
        else:
            v.append(p + o * (slope * max(p.z, 0.0)) + Vector((0, 0, -p.z - 0.3)))
    for i in range(len(pts) - 1):
        f.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
        fm.append(1 if is_span(pts[i]) else 0)
    new_obj(name + "_wall", v, f, [m_conc, m_trim], fm, coll=ROAD)
    # barrier on top of the edge
    v, f, fm = [], [], []
    keep = [i for i, p in enumerate(pts) if not near_local_road(p)]
    for k, i in enumerate(keep):
        p, o = pts[i], outs[i]
        a = p - o * BAR_W
        v += [a, a + Vector((0, 0, BAR_H)), p + Vector((0, 0, BAR_H)), p]
        if k > 0 and keep[k - 1] == i - 1:
            b = 4 * (k - 1)
            f += [(b, b + 1, b + 5, b + 4), (b + 1, b + 2, b + 6, b + 5), (b + 2, b + 3, b + 7, b + 6)]
            stem = abs(p.x) < RW + 1 and p.y > 30
            fm += [0, 0, 1 if stem else 0]
    new_obj(name + "_barrier", v, f, [m_conc, m_trim], fm, coll=ROAD)
    return outs, S


outs_o, S_o = walls("Outer", outer, +1, 0.6)
outs_e, S_e = walls("InnerE", inner_e, -1, 0.10)
outs_w, S_w = walls("InnerW", inner_w, +1, 0.10)

# ---------------------------------------------------------------- bridge span: soffit, abutments, piers
buf = MeshBuf()
buf.add([(-RW, SPAN0, H - DECK), (RW, SPAN0, H - DECK), (RW, SPAN1, H - DECK), (-RW, SPAN1, H - DECK)], [(0, 3, 2, 1)], 0)
hh = H - DECK
buf.box((0, SPAN0 - 0.7, hh / 2 - 0.15), (2 * RW + 1.6, 1.4, hh + 0.3), 0)
buf.box((0, SPAN1 + 0.7, hh / 2 - 0.15), (2 * RW + 1.6, 1.4, hh + 0.3), 0)
for py in (125.0, 164.0):
    for px in (-3.6, 3.6):
        buf.cyl((px, py, -1.2), 0.75, 0.75, hh + 1.2, 0, seg=12)
    buf.box((0, py, hh - 0.45), (2 * RW - 0.6, 1.6, 0.9), 0)
buf.build("Bridge_Structure", [m_conc], coll=ROAD)

# ---------------------------------------------------------------- canal-side local road
P_l = [Vector((x, ARM_TOP, 0.35)) for x in range(-1600, 1601, 40)]
ribbon("Road_Local", P_l, 3.5, 3.5, m_road)

# ---------------------------------------------------------------- triangular island + direction arrows
buf = MeshBuf()
tri = [(-14.0, -4.6), (14.0, -4.6), (0.0, 2.6)]
top = [(x, y, H + 0.22) for x, y in tri]
bot = [(x, y, H) for x, y in tri]
buf.add(top, [(0, 1, 2)], 0)
buf.add(bot + top, [(0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], 1)

STRAIGHT = [(0, -0.09), (2.6, -0.09), (2.6, -0.40), (4.1, 0), (2.6, 0.40), (2.6, 0.09), (0, 0.09)]
RIGHT = [(0, -0.09), (2.22, -0.09), (2.22, -0.75), (1.90, -0.75), (2.31, -1.50), (2.72, -0.75),
         (2.40, -0.75), (2.40, 0.09), (0, 0.09)]
path = car_path(0.5)
T_p, N_p, S_p = frames(path)


def arrow_at(s, shape):
    i = min(range(len(S_p)), key=lambda k: abs(S_p[k] - s))
    p, t, n = path[i], T_p[i], N_p[i]
    vs = [tuple(p + t * lx + n * ly + Vector((0, 0, 0.05))) for lx, ly in shape]
    buf.add(vs, [tuple(range(len(vs)))], 1)


L_A = 104.0 - R_C
L_B = math.pi / 2 * (R_C - LANE)
L_C = BX - (LANE + R_TURN)
L_D = math.pi / 2 * R_TURN
for s in (10.0, L_A + 35.0, L_A + 78.0):
    arrow_at(s, STRAIGHT)
arrow_at(L_A + L_B + 1.0, RIGHT)                       # turn right onto the bridge road
for s in (L_A + L_B + L_C + L_D + 22.0, L_A + L_B + L_C + L_D + 70.0, L_A + L_B + L_C + L_D + 150.0):
    arrow_at(s, STRAIGHT)
for yy in (150.0, 96.0, 58.0):                         # southbound lane of the main bridge road
    p = Vector((-LANE, yy, z_stem(yy) + 0.05))
    buf.add([tuple(p + Vector((ly, -lx, 0))) for lx, ly in STRAIGHT], [tuple(range(len(STRAIGHT)))], 1)
buf.build("Road_Island_Arrows", [m_brick, m_paint], coll=ROAD)

# ---------------------------------------------------------------- street lamps
buf = MeshBuf()


def lamp(p, o):
    base = p - o * 0.18
    buf.cyl((base.x, base.y, base.z), 0.10, 0.06, 9.0, 0, seg=6)
    ang = math.atan2(-o.y, -o.x)
    c = base - o * 1.0 + Vector((0, 0, 9.0))
    buf.box((c.x, c.y, c.z), (2.0, 0.09, 0.09), 0, rot=ang)
    hd = base - o * 2.1 + Vector((0, 0, 8.95))
    buf.box((hd.x, hd.y, hd.z), (0.7, 0.26, 0.10), 0, rot=ang)


def lamps_along(pts, outs, S, spacing, cond, phase=0.0):
    nxt = phase
    for p, o, s in zip(pts, outs, S):
        if s >= nxt:
            nxt += spacing
            if cond(p):
                lamp(p, o)


lamps_along(outer, outs_o, S_o, 30.0, lambda p: not near_local_road(p), 8.0)
lamps_along(inner_e, outs_e, S_e, 34.0, lambda p: abs(p.x) < RW + 1 and 30 < p.y < 350, 0.0)
lamps_along(inner_w, outs_w, S_w, 34.0, lambda p: abs(p.x) < RW + 1 and 30 < p.y < 350, 17.0)
buf.build("Lamps", [m_lamp], coll=ROAD)
print("road done:", len(ROAD.objects), "objects")
