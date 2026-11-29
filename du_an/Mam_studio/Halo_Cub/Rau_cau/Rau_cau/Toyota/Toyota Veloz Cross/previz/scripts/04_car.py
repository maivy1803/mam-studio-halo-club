"""Step 4: proxy model of a pearl-white Toyota Veloz Cross (4475 x 1750 x 1700 mm, wheelbase 2750).
Car frame: +X forward, +Y left, Z up, origin on the ground at the middle of the wheelbase."""
import bpy, bmesh, math, importlib, sys, os
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else r"E:\MikeVee\Freelancer\Toyota\Toyota Veloz Cross\previz\scripts"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import lib
importlib.reload(lib)
from lib import *

CAR = clear_coll("CAR")
for o in list(bpy.data.objects):
    if o.name.startswith(("CarRoot", "Steer_", "SteerCol", "Aim_Car", "Aim_Wheel", "Aim_Int")):
        bpy.data.objects.remove(o, do_unlink=True)

XF, XR = 2.235, -2.24
AXF, AXR = 1.375, -1.375
TRACK = 0.7575
WR_ = 0.32          # wheel radius (205/50R17)
RA = 0.40           # wheel arch radius


# ---------------------------------------------------------------- materials
def paint_material():
    m, nt, bsdf, out = new_mat("PearlWhite")
    bsdf.inputs['Base Color'].default_value = (0.90, 0.90, 0.88, 1)
    bsdf.inputs['Roughness'].default_value = 0.22
    bsdf.inputs['Coat Weight'].default_value = 1.0
    bsdf.inputs['Coat Roughness'].default_value = 0.04
    # the inside of the shell doubles as the cabin lining (light-grey headliner, dark lower trim)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Object'], sep.inputs[0])
    hi = M(nt, 'GREATER_THAN', sep.outputs[2], 1.46)
    lin = nt.nodes.new('ShaderNodeBsdfDiffuse')
    nt.links.new(mixc(nt, hi, (0.035, 0.035, 0.038), (0.50, 0.50, 0.49)), lin.inputs['Color'])
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    mx = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(geo.outputs['Backfacing'], mx.inputs[0])
    nt.links.new(bsdf.outputs[0], mx.inputs[1])
    nt.links.new(lin.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs['Surface'])
    return m


m_paint = paint_material()
m_black = simple_mat("TrimBlack", (0.012, 0.012, 0.014), rough=0.35)
m_clad = simple_mat("Cladding", (0.02, 0.02, 0.022), rough=0.65)
m_glass = simple_mat("Glass", (0.02, 0.03, 0.035), rough=0.03, alpha=0.30)
m_glass.use_transparent_shadow = True
m_chrome = simple_mat("Chrome", (0.85, 0.85, 0.86), rough=0.12, metal=1.0)
m_silver = simple_mat("Silver", (0.55, 0.56, 0.58), rough=0.35, metal=0.8)
m_led = simple_mat("LED", (1, 1, 1), rough=0.2, emit=(0.95, 0.97, 1.0), emit_strength=6.0)
m_tail = simple_mat("TailLamp", (0.5, 0.0, 0.0), rough=0.2, emit=(1.0, 0.02, 0.01), emit_strength=3.0)
m_tire = simple_mat("Tire", (0.012, 0.012, 0.013), rough=0.8)
m_rimdark = simple_mat("RimDark", (0.015, 0.015, 0.017), rough=0.4, metal=0.6)
m_plast = simple_mat("IntBlack", (0.018, 0.018, 0.020), rough=0.6)
m_grey = simple_mat("IntLightGrey", (0.50, 0.50, 0.49), rough=0.6)
m_leather = simple_mat("Leather", (0.022, 0.022, 0.024), rough=0.45)
m_fabric = simple_mat("Fabric", (0.085, 0.085, 0.09), rough=0.95)
m_piano = simple_mat("PianoBlack", (0.004, 0.004, 0.005), rough=0.08)
m_screen = simple_mat("Screen", (0.01, 0.02, 0.05), rough=0.1, emit=(0.10, 0.32, 0.85), emit_strength=2.2)
m_icon = simple_mat("ScreenIcon", (1, 1, 1), rough=0.2, emit=(0.9, 0.95, 1.0), emit_strength=3.0)
m_man = simple_mat("Mannequin", (0.10, 0.10, 0.105), rough=0.9)       # v7: dark, so the stand-in driver reads as a figure, not a ghost
m_plate = simple_mat("Plate", (0.9, 0.9, 0.88), rough=0.5)


# ---------------------------------------------------------------- helpers
def tab(t, x):
    if x <= t[0][0]:
        return t[0][1]
    for (x0, v0), (x1, v1) in zip(t, t[1:]):
        if x <= x1:
            return v0 + (v1 - v0) * (x - x0) / (x1 - x0)
    return t[-1][1]


BOX_F = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]


def obox(buf, c, ex, ey, ez, mat):
    c = Vector(c); ex = Vector(ex); ey = Vector(ey); ez = Vector(ez)
    vs = []
    for sz in (-1, 1):
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            vs.append(tuple(c + ex * sx + ey * sy + ez * sz))
    buf.add(vs, BOX_F, mat)


def tilt_box(buf, c, size, pitch, mat):
    """Box rotated about the Y axis; positive pitch leans the top backwards (-X)."""
    cp, sp = math.cos(pitch), math.sin(pitch)
    obox(buf, c, (size[0] / 2 * cp, 0, size[0] / 2 * sp), (0, size[1] / 2, 0),
         (-size[2] / 2 * sp, 0, size[2] / 2 * cp), mat)


def beam(buf, a, b, thick, mat):
    a = Vector(a); b = Vector(b)
    ax = (b - a)
    side = ax.cross(Vector((0, 0, 1)))
    if side.length < 1e-6:
        side = Vector((0, 1, 0))
    side.normalize()
    up = side.cross(ax).normalized()
    obox(buf, (a + b) / 2, ax / 2, side * thick / 2, up * thick / 2, mat)


# ---------------------------------------------------------------- body loft
ZC = [(-2.24, 1.00), (-2.15, 1.13), (-1.95, 1.60), (-1.2, 1.64), (-0.2, 1.645), (0.25, 1.60), (0.95, 1.17),
      (1.10, 1.11), (1.80, 1.06), (2.10, 1.01), (2.235, 0.94)]
ZB = [(-2.24, 0.98), (-2.15, 1.10), (-1.9, 1.12), (1.10, 1.08), (1.80, 1.03), (2.10, 0.98), (2.235, 0.91)]
ZR = [(-2.24, 0.98), (-2.15, 1.10), (-1.95, 1.53), (-1.2, 1.57), (-0.2, 1.575), (0.25, 1.53), (1.0, 1.085),
      (1.10, 1.08), (1.80, 1.03), (2.10, 0.98), (2.235, 0.91)]
WRF = [(-2.24, 0.72), (-2.15, 0.78), (-1.95, 0.66), (0.25, 0.64), (1.0, 0.79), (1.10, 0.80), (1.8, 0.79),
       (2.10, 0.75), (2.235, 0.68)]
WMAX = [(-2.24, 0.78), (-2.12, 0.85), (-1.9, 0.875), (1.6, 0.875), (2.0, 0.86), (2.15, 0.82), (2.235, 0.74)]
ZF = [(-2.24, 0.34), (-1.95, 0.24), (1.95, 0.24), (2.235, 0.32)]


def ring(x):
    zf = tab(ZF, x); wm = tab(WMAX, x); zb = tab(ZB, x); zr = tab(ZR, x); zc = tab(ZC, x); wr = tab(WRF, x)
    win = min(0.60, wm - 0.12)
    za = None
    for xa in (AXF, AXR):
        dx = abs(x - xa)
        if dx < RA:
            za = WR_ + math.sqrt(RA * RA - dx * dx)
    if za is not None:
        p2, p3, p4 = (win, za), (wm, za), (wm + 0.012, za + 0.07)
    else:
        p2, p3, p4 = (wm - 0.03, zf), (wm, zf + 0.09), (wm, zf + 0.21)
    zmid = min(0.84, zb - 0.08)
    p6 = (wm - 0.03, zb)
    p8 = (wr, zr)
    p7 = (p6[0] + (p8[0] - p6[0]) * 0.86, p6[1] + (p8[1] - p6[1]) * 0.86)
    p10 = (wr * 0.55, zr + 0.75 * (zc - zr))
    p9 = (p8[0] + (p10[0] - p8[0]) * 0.16, p8[1] + (p10[1] - p8[1]) * 0.16)
    return [(0.0, zf), (win, zf), p2, p3, p4, (wm, zmid), p6, p7, p8, p9, p10, (0.0, zc)]


xs = set()
x = XF
while x > XR:
    xs.add(round(x, 3)); x -= 0.07
for b in (XF, XR, 1.10, 1.0, 0.80, 0.25, -0.08, -0.20, -1.0, -1.12, -1.72, -1.95, -2.15):
    xs.add(b)
for xa in (AXF, AXR):
    for d in (RA + 0.004, RA - 0.004, RA - 0.05, RA - 0.12, RA - 0.22, 0.0):
        xs.add(round(xa + d, 3)); xs.add(round(xa - d, 3))
xs = sorted(xs, reverse=True)
clean = [xs[0]]
for x in xs[1:]:
    near_arch = any(abs(abs(x - xa) - RA) < 0.01 for xa in (AXF, AXR))
    if clean[-1] - x > 0.02 or near_arch:
        clean.append(x)
xs = clean

P, B, C, G = 0, 1, 2, 'glass'          # paint, black, cladding


def strip_mat(k, xm):
    if k <= 2:
        return B
    if k == 3:
        return C
    if k in (4, 5):
        return P
    green = -1.95 < xm <= 1.0
    if k == 6:
        if xm > 1.0:
            return P
        if xm > 0.80:
            return B
        if xm > -1.72:
            return B if (-0.20 < xm < -0.08 or -1.12 < xm < -1.0) else G
        return P
    if k == 7:
        return B if green else P
    if k == 8:
        return B if 0.25 < xm <= 1.10 else P
    if xm > 1.10:
        return P
    if xm > 1.0:
        return B
    if xm > 0.25:
        return G
    if xm > -1.95:
        return P
    if xm > -2.15:
        return G
    return P


body, glass = MeshBuf(), MeshBuf()
rings = [ring(x) for x in xs]
for i in range(len(xs) - 1):
    xa, xb = xs[i], xs[i + 1]
    ra, rb = rings[i], rings[i + 1]
    xm = (xa + xb) / 2
    for k in range(11):
        mat = strip_mat(k, xm)
        for sgn in (1, -1):
            a = (xa, sgn * ra[k][0], ra[k][1]); b = (xa, sgn * ra[k + 1][0], ra[k + 1][1])
            c = (xb, sgn * rb[k + 1][0], rb[k + 1][1]); d = (xb, sgn * rb[k][0], rb[k][1])
            quad = [a, d, c, b] if sgn == 1 else [a, b, c, d]
            if mat == G:
                glass.add(quad, [(0, 1, 2, 3)], 0)
            else:
                body.add(quad, [(0, 1, 2, 3)], mat)
for xi, flip in ((0, False), (len(xs) - 1, True)):          # front and rear end caps
    r = rings[xi]
    loop = [(xs[xi], y, z) for y, z in r] + [(xs[xi], -y, z) for y, z in reversed(r[1:-1])]
    if flip:
        loop.reverse()
    body.add(loop, [tuple(range(len(loop)))], P)

body_ob = body.build("Car_Body", [m_paint, m_black, m_clad], coll=CAR, smooth_shade=True, sharp_angle=32)
glass_ob = glass.build("Car_Glass", [m_glass], coll=CAR, smooth_shade=True, sharp_angle=40)
for ob in (body_ob, glass_ob):
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bm.to_mesh(ob.data); bm.free()
    ob.data.shade_smooth(); ob.data.set_sharp_from_angle(angle=math.radians(32))

# ---------------------------------------------------------------- exterior details
det = MeshBuf()
D_PAINT, D_BLACK, D_CHROME, D_SILVER, D_LED, D_TAIL, D_PLATE, D_CLAD = range(8)
# trapezoid grille + chrome bar + emblem
gx = XF + 0.012
det.add([(gx, 0.50, 0.855), (gx, -0.50, 0.855), (gx, -0.64, 0.42), (gx, 0.64, 0.42)], [(0, 3, 2, 1)], D_BLACK)
for k in range(6):                                         # honeycomb hint: horizontal slats
    z = 0.47 + k * 0.07
    w = 0.62 - (z - 0.42) / 0.435 * 0.13
    det.box((gx + 0.006, 0, z), (0.01, 2 * w - 0.06, 0.012), D_CLAD)
det.box((gx + 0.01, 0, 0.875), (0.02, 1.06, 0.022), D_CHROME)
det.cyl((gx + 0.004, 0, 0.70), 0.075, 0.075, 0.014, D_CHROME, seg=16, axis='x')
det.cyl((gx + 0.016, 0, 0.70), 0.05, 0.05, 0.006, D_BLACK, seg=16, axis='x')
det.box((gx + 0.004, 0, 0.345), (0.03, 1.10, 0.075), D_SILVER)                  # front skid plate
det.box((gx + 0.004, 0, 0.535), (0.012, 0.34, 0.11), D_PLATE)                   # number plate
for s in (1, -1):
    det.box((XF - 0.035, s * 0.665, 0.905), (0.10, 0.30, 0.045), D_LED, rot=s * -0.42)      # slim LED headlamps
    det.box((XF - 0.11, s * 0.775, 0.905), (0.16, 0.05, 0.04), D_LED, rot=s * -1.05)
    det.box((XF - 0.03, s * 0.705, 0.56), (0.05, 0.075, 0.30), D_BLACK, rot=s * -0.35)      # fog-lamp blades
    det.box((XF - 0.02, s * 0.665, 0.56), (0.03, 0.018, 0.30), D_CHROME, rot=s * -0.35)
    det.box((0.80, s * 0.945, 1.115), (0.11, 0.19, 0.115), D_PAINT)                          # door mirrors
    det.box((0.80, s * 0.855, 1.085), (0.06, 0.07, 0.03), D_BLACK)
    det.box((-0.75, s * 0.565, 1.655), (2.05, 0.035, 0.035), D_SILVER)                       # roof rails
    for hx in (0.28, -0.72):                                                                 # door handles
        det.box((hx, s * 0.874, 1.045), (0.16, 0.02, 0.03), D_CHROME)
    for sx in (0.42, -0.60, -1.52):                                                          # door shut lines
        det.box((sx, s * 0.877, 0.72), (0.012, 0.006, 0.62), D_BLACK)
    det.box((XR + 0.05, s * 0.775, 0.955), (0.16, 0.05, 0.075), D_TAIL, rot=s * 0.5)         # tail lamp corners
rx = XR - 0.012
det.box((rx, 0, 0.955), (0.022, 1.50, 0.06), D_TAIL)                             # full-width LED light bar
det.cyl((rx - 0.012, 0, 0.955), 0.062, 0.062, 0.014, D_CHROME, seg=16, axis='x')
det.box((rx, 0, 0.70), (0.012, 0.34, 0.11), D_PLATE)
det.box((rx + 0.004, 0, 0.47), (0.02, 1.50, 0.17), D_CLAD)                        # black lower bumper
det.box((rx, 0, 0.375), (0.03, 1.05, 0.07), D_SILVER)                             # rear skid plate
det.box((-2.02, 0, 1.60), (0.20, 1.24, 0.03), D_PAINT)                            # roof spoiler
det.box((-1.55, 0, 1.675), (0.16, 0.035, 0.06), D_PAINT)                          # shark-fin antenna
det.build("Car_Details", [m_paint, m_black, m_chrome, m_silver, m_led, m_tail, m_plate, m_clad], coll=CAR)

# ---------------------------------------------------------------- interior
it = MeshBuf()
I_BLK, I_GREY, I_LEA, I_FAB, I_SIL, I_SCR, I_PIANO, I_MAN, I_ICON = range(9)
it.box((0.84, 0, 1.02), (0.52, 1.52, 0.10), I_BLK)                    # dashboard top (black)
it.box((0.615, 0, 0.885), (0.10, 1.50, 0.17), I_GREY)                 # light-grey band (two-tone dash)
it.box((0.565, 0, 0.80), (0.012, 1.46, 0.012), I_SIL)                 # silver accent line
it.box((0.70, 0, 0.60), (0.22, 1.50, 0.40), I_BLK)                    # lower dash
it.box((0.74, 0.37, 1.085), (0.24, 0.36, 0.06), I_BLK)                # instrument hood
it.box((0.635, 0.37, 1.02), (0.008, 0.25, 0.085), I_SCR)              # 7-inch TFT cluster
it.box((0.598, 0, 1.135), (0.018, 0.255, 0.16), I_PIANO)              # 9-inch floating screen: bezel
it.box((0.587, 0, 1.135), (0.004, 0.228, 0.134), I_SCR)
for k, (yy, zz) in enumerate(((0.07, 1.165), (0.0, 1.165), (-0.07, 1.165), (0.07, 1.105), (0.0, 1.105), (-0.07, 1.105))):
    it.box((0.584, yy, zz), (0.003, 0.045, 0.035), I_ICON)
for yy in (0.62, -0.62, 0.20, -0.20):                                 # air vents
    it.box((0.565, yy, 0.965), (0.012, 0.16, 0.05), I_PIANO)
it.box((0.20, 0, 0.47), (0.92, 0.24, 0.36), I_BLK)                    # centre console
it.box((0.36, 0, 0.653), (0.26, 0.15, 0.008), I_PIANO)                # gear gate
it.box((0.36, 0, 0.659), (0.28, 0.17, 0.004), I_SIL)
it.cyl((0.36, 0, 0.65), 0.012, 0.012, 0.09, I_SIL, seg=8)             # gear lever
it.box((0.36, 0, 0.77), (0.055, 0.045, 0.075), I_LEA)
it.box((0.36, 0, 0.812), (0.045, 0.036, 0.008), I_SIL)
it.box((0.16, 0.045, 0.66), (0.05, 0.03, 0.012), I_SIL)               # electronic parking brake switch
it.box((-0.13, 0, 0.70), (0.34, 0.20, 0.10), I_LEA)                   # armrest
for s in (1, -1):
    y = s * 0.37
    it.box((-0.02, y, 0.36), (0.46, 0.44, 0.22), I_BLK)               # front seats
    it.box((-0.02, y, 0.53), (0.50, 0.50, 0.13), I_LEA)
    it.box((0.0, y, 0.598), (0.40, 0.30, 0.01), I_FAB)
    tilt_box(it, (-0.335, y, 0.88), (0.12, 0.50, 0.64), math.radians(17), I_LEA)
    tilt_box(it, (-0.262, y, 0.90), (0.012, 0.30, 0.50), math.radians(17), I_FAB)
    tilt_box(it, (-0.46, y, 1.285), (0.10, 0.26, 0.18), math.radians(10), I_LEA)
    it.box((0.20, s * 0.835, 0.90), (1.10, 0.03, 0.16), I_GREY)        # door card band
    it.box((0.20, s * 0.82, 0.80), (0.5, 0.05, 0.05), I_LEA)           # door armrest
# ---------------------------------------------------------------- rear cabin (v6: the rear-seat interior shot S4)
# 2nd row split 60:40 (left 60 = outer + centre place, right 40 = curb-side place), 3rd row split 50:50. Black
# leather with dark perforated-fabric inserts and light-grey stitching (official trim: black / light grey), a
# headrest on every place, the 2nd-row centre armrest folded down with two cup holders, two-tone rear door cards.


def seat_place(xc, yc, w, d, ztop, back_c, back_h, tilt_deg, head=True, bolster=True, head_h=0.17):
    t = math.radians(tilt_deg)
    n = Vector((math.cos(t), 0.0, math.sin(t)))         # backrest front normal
    u = Vector((-math.sin(t), 0.0, math.cos(t)))        # backrest up
    it.box((xc, yc, ztop - 0.19), (d - 0.04, w - 0.06, 0.24), I_BLK)              # seat frame
    it.box((xc, yc, ztop - 0.065), (d, w - 0.015, 0.13), I_LEA)                    # cushion
    it.box((xc + 0.02, yc, ztop + 0.003), (d - 0.12, w * 0.54, 0.012), I_FAB)      # fabric insert
    for s in (1, -1):                                                              # stitching
        it.box((xc + 0.02, yc + s * w * 0.28, ztop + 0.006), (d - 0.12, 0.007, 0.008), I_GREY)
        if bolster:
            it.box((xc - 0.01, yc + s * (w / 2 - 0.065), ztop + 0.022), (d - 0.06, 0.11, 0.045), I_LEA)
    c = Vector(back_c)
    tilt_box(it, (c.x, yc, c.z), (0.13, w - 0.015, back_h), t, I_LEA)            # backrest
    ins = c + n * 0.069 + u * 0.02
    tilt_box(it, (ins.x, yc, ins.z), (0.012, w * 0.54, back_h * 0.70), t, I_FAB)
    for s in (1, -1):
        st = c + n * 0.072 + u * 0.02
        tilt_box(it, (st.x, yc + s * w * 0.28, st.z), (0.008, 0.007, back_h * 0.70), t, I_GREY)
        if bolster:
            bo = c + n * 0.08 + u * 0.03
            tilt_box(it, (bo.x, yc + s * (w / 2 - 0.065), bo.z), (0.05, 0.11, back_h * 0.78), t, I_LEA)
    if head:
        top = c + u * (back_h / 2)
        hc = top + u * (0.05 + head_h / 2)
        for s in (1, -1):                                                          # chrome posts
            it.cyl((top.x, yc + s * 0.075, top.z - 0.02), 0.006, 0.006, 0.07, I_SIL, seg=6)
        tilt_box(it, (hc.x, yc, hc.z), (0.10, min(0.26, w - 0.05), head_h), t * 0.6, I_LEA)


# 2nd row: cushion top 0.60, backrest leaning back 20 degrees from the rear of the cushion
R2_X, R2_TOP, R2_BACK, R2_H, R2_T = -1.05, 0.60, (-1.395, 0, 0.86), 0.62, 20.0
seat_place(R2_X, 0.415, 0.55, 0.50, R2_TOP, R2_BACK, R2_H, R2_T)                  # left (60 part)
seat_place(R2_X, 0.0, 0.28, 0.50, R2_TOP - 0.01, R2_BACK, R2_H, R2_T, bolster=False, head_h=0.13)
seat_place(R2_X, -0.415, 0.55, 0.50, R2_TOP, R2_BACK, R2_H, R2_T)                 # right (40 part)
it.box((-1.16, 0.0, 0.705), (0.44, 0.24, 0.12), I_LEA)                            # centre armrest, folded down
for yy in (0.055, -0.055):                                                         # two cup holders
    it.box((-1.0, yy, 0.768), (0.085, 0.085, 0.006), I_PIANO)
    it.box((-1.0, yy, 0.770), (0.095, 0.095, 0.003), I_SIL)
# 3rd row: higher cushion, more upright backrest under the sloping rear window
seat_place(-1.80, 0.30, 0.58, 0.42, 0.62, (-1.99, 0, 0.84), 0.48, 12.0, head_h=0.13)
seat_place(-1.80, -0.30, 0.58, 0.42, 0.62, (-1.99, 0, 0.84), 0.48, 12.0, head_h=0.13)
for s in (1, -1):
    it.box((-0.66, s * 0.840, 0.93), (0.86, 0.03, 0.18), I_GREY)                  # rear door card: light-grey band
    it.box((-0.66, s * 0.848, 0.60), (0.88, 0.02, 0.42), I_BLK)                   # black lower part
    it.box((-0.70, s * 0.815, 0.76), (0.42, 0.06, 0.05), I_LEA)                   # armrest
    it.box((-0.40, s * 0.822, 0.87), (0.10, 0.012, 0.025), I_SIL)                 # chrome door handle
    it.box((-1.52, s * 0.840, 0.95), (0.78, 0.03, 0.15), I_GREY)                  # 3rd-row side trim
# steering column
beam(it, (0.44, 0.37, 0.965), (0.72, 0.37, 0.84), 0.06, I_BLK)
# simple driver stand-in (left-hand drive)
tilt_box(it, (-0.235, 0.37, 0.88), (0.20, 0.40, 0.52), math.radians(17), I_MAN)
it.blob((-0.30, 0.37, 1.285), 0.105, mat=I_MAN, seed=3, rough=0.05, rings=6, seg=10)
it.box((0.05, 0.37, 0.62), (0.46, 0.34, 0.12), I_MAN)
# arms with both hands on the wheel at ten-to-two (v7: the cockpit shot S4B sees the driver from behind)
for s in (1, -1):
    sh = (-0.30, 0.37 + s * 0.19, 1.09)                   # shoulder
    el = (0.05, 0.37 + s * 0.235, 0.96)                   # elbow, slightly bent and lowered
    hd = (0.40, 0.37 + s * 0.17, 1.06)                    # hand on the rim (10 and 2 o'clock)
    beam(it, sh, el, 0.085, I_MAN)
    beam(it, el, hd, 0.07, I_MAN)
    it.box(hd, (0.07, 0.05, 0.09), I_MAN)
int_ob = it.build("Car_Interior", [m_plast, m_grey, m_leather, m_fabric, m_silver, m_screen, m_piano, m_man, m_icon], coll=CAR)

# steering wheel: its own object so it can turn (wheel plane = local XY, axis = local Z towards the driver)
sw = MeshBuf()
R_, r_ = 0.185, 0.017
NS, NT = 32, 6
vs = []
for i in range(NS):
    a = 2 * math.pi * i / NS
    for j in range(NT):
        t = 2 * math.pi * j / NT
        rr = R_ + r_ * math.cos(t)
        vs.append((rr * math.cos(a), rr * math.sin(a), r_ * math.sin(t)))
fs = []
for i in range(NS):
    for j in range(NT):
        a0 = i * NT + j; a1 = i * NT + (j + 1) % NT
        b0 = ((i + 1) % NS) * NT + j; b1 = ((i + 1) % NS) * NT + (j + 1) % NT
        fs.append((a0, b0, b1, a1))
sw.add(vs, fs, 0)
sw.box((-0.105, 0.0, 0.0), (0.15, 0.04, 0.022), 0)        # 3 spokes
sw.box((0.105, 0.0, 0.0), (0.15, 0.04, 0.022), 0)
sw.box((0.0, -0.105, 0.0), (0.04, 0.15, 0.022), 0)
sw.box((0.0, 0.0, 0.004), (0.135, 0.105, 0.04), 0)        # hub / airbag pad
sw.cyl((0.0, 0.0, 0.024), 0.024, 0.024, 0.004, 1, seg=14)
for sx in (-1, 1):                                        # audio / display buttons
    sw.box((sx * 0.092, 0.0, 0.013), (0.05, 0.03, 0.006), 2)
    sw.box((sx * 0.092, 0.0, 0.017), (0.012, 0.012, 0.004), 1)
sw_ob = sw.build("Car_SteeringWheel", [m_leather, m_silver, m_piano], coll=CAR, smooth_shade=True, sharp_angle=40)


# ---------------------------------------------------------------- wheels
def wheel_mesh(name, side):
    w = MeshBuf()
    prof = [(-0.1025, 0.215), (-0.1025, 0.295), (-0.078, 0.32), (0.078, 0.32), (0.1025, 0.295), (0.1025, 0.215)]
    seg = 28
    vs = []
    for (yy, rr) in prof:
        for i in range(seg):
            a = 2 * math.pi * i / seg
            vs.append((rr * math.cos(a), yy, rr * math.sin(a)))
    fs = []
    for k in range(len(prof) - 1):
        for i in range(seg):
            a0 = k * seg + i; a1 = k * seg + (i + 1) % seg
            fs.append((a0, a1, a1 + seg, a0 + seg))
    w.add(vs, fs, 0)
    w.cyl((0, 0.062, 0), 0.216, 0.216, 0.006, 1, seg=seg, axis='y')        # dark barrel face
    w.cyl((0, -0.09, 0), 0.216, 0.216, 0.006, 1, seg=seg, axis='y')
    lip = [(rr * math.cos(2 * math.pi * i / seg), 0.094, rr * math.sin(2 * math.pi * i / seg)) for rr in (0.216, 0.196) for i in range(seg)]
    w.add(lip, [(i, (i + 1) % seg, seg + (i + 1) % seg, seg + i) for i in range(seg)], 2)   # machined lip
    for k in range(5):                                                      # 5 twin spokes, two-tone
        for off in (-0.15, 0.15):
            a = 2 * math.pi * k / 5 + off
            c = (0.125 * math.cos(a), 0.088, 0.125 * math.sin(a))
            d = Vector((math.cos(a), 0, math.sin(a)))
            n = Vector((-math.sin(a), 0, math.cos(a)))
            obox(w, c, d * 0.085, n * 0.016, Vector((0, 0.012, 0)), 2)
    w.cyl((0, 0.07, 0), 0.05, 0.045, 0.035, 2, seg=12, axis='y')           # hub cap
    if side < 0:
        w.v = [(x, -y, z) for x, y, z in w.v]
        w.f = [tuple(reversed(f)) for f in w.f]
    return w.build(name, [m_tire, m_rimdark, m_silver], coll=CAR, smooth_shade=True, sharp_angle=35)


# ---------------------------------------------------------------- hierarchy
root = bpy.data.objects.new("CarRoot", None)
root.empty_display_type = 'ARROWS'; root.empty_display_size = 1.0
CAR.objects.link(root)
for ob in (body_ob, glass_ob, bpy.data.objects["Car_Details"], int_ob):
    ob.parent = root

col = bpy.data.objects.new("SteerCol", None)
col.empty_display_size = 0.1
CAR.objects.link(col)
col.parent = root
col.location = (0.40, 0.37, 0.98)
t = math.radians(25)
mat3 = Matrix(((0, math.sin(t), -math.cos(t)), (-1, 0, 0), (0, math.cos(t), math.sin(t))))   # columns X,Y,Z
col.rotation_euler = mat3.to_euler()
sw_ob.parent = col

for nm, ax, s in (("FL", AXF, 1), ("FR", AXF, -1), ("RL", AXR, 1), ("RR", AXR, -1)):
    wob = wheel_mesh("Car_Wheel_" + nm, s)
    if ax > 0:
        st = bpy.data.objects.new("Steer_" + nm, None)
        st.empty_display_size = 0.1
        CAR.objects.link(st)
        st.parent = root
        st.location = (ax, s * TRACK, WR_)
        wob.parent = st
    else:
        wob.parent = root
        wob.location = (ax, s * TRACK, WR_)

for nm, loc in (("Aim_Car", (0.5, 0.0, 0.85)), ("Aim_Wheel", (1.55, 0.55, 0.62)), ("Aim_Int", (0.85, 0.13, 0.97)),
                ("Aim_Tail", (XR - 0.02, 0.0, 0.90))):
    e = bpy.data.objects.new(nm, None)
    e.empty_display_size = 0.15
    CAR.objects.link(e)
    e.parent = root
    e.location = loc

# park the car on the east arm for a first look
p0 = car_path(0.5)[40]
root.location = p0
root.rotation_euler = (0, 0, -math.pi / 2)
print("car done:", len(body.f), "body faces,", len(xs), "stations")


# ---------------------------------------------------------------- rear lettering (real text for the tail close-up)
for cu in list(bpy.data.curves):
    if cu.users == 0:
        bpy.data.curves.remove(cu)


m_badge = simple_mat("BadgeDarkChrome", (0.10, 0.10, 0.11), rough=0.28, metal=1.0)


def badge(name, body, size, loc, spacing=1.0):
    cu = bpy.data.curves.new(name, 'FONT')
    cu.body = body
    cu.size = size
    cu.extrude = 0.002
    cu.align_x = 'CENTER'
    cu.align_y = 'CENTER'
    cu.space_character = spacing
    cu.materials.append(m_badge)
    ob = bpy.data.objects.new(name, cu)
    CAR.objects.link(ob)
    ob.parent = root
    ob.location = loc
    # text reads left-to-right for a viewer standing behind the car: local X -> car -Y, local Y -> up, normal -> -X
    ob.rotation_euler = Matrix(((0, 0, -1), (-1, 0, 0), (0, 1, 0))).to_euler()
    return ob


badge("Car_Badge_VELOZ", "VELOZ", 0.075, (XR - 0.005, 0.0, 0.852), spacing=1.9)
badge("Car_Badge_CROSS", "CROSS", 0.042, (XR - 0.005, -0.50, 0.66), spacing=1.3)


# ---------------------------------------------------------------- side profile details (for the rolling side shot)
# pressed character lines, chrome window-belt moulding, roof-rail feet
side = MeshBuf()
S_PAINT, S_CHROME, S_SILVER = 0, 1, 2


def ridge_line(pts_xz, up=0.020, dn=0.008, proud=0.010, mat=S_PAINT):
    """Asymmetric pressed crease: a lit upper facet and a short shadowed lower facet, on both flanks."""
    n = len(pts_xz)
    for sgn in (1, -1):
        vs = []
        for x, z in pts_xz:
            wm = tab(WMAX, x)
            vs += [(x, sgn * (wm - 0.003), z + up), (x, sgn * (wm + proud), z), (x, sgn * (wm - 0.003), z - dn)]
        fs = []
        for i in range(n - 1):
            a, b = 3 * i, 3 * (i + 1)
            if sgn == 1:
                fs += [(a, a + 1, b + 1, b), (a + 1, a + 2, b + 2, b + 1)]
            else:
                fs += [(a, b, b + 1, a + 1), (a + 1, b + 1, b + 2, a + 2)]
        side.add(vs, fs, mat)


def frange(a, b, step):
    out, x = [], a
    while x > b:
        out.append(x)
        x -= step
    out.append(b)
    return out


# lower "kick-up" crease: from the front door rising over the rear wheel arch towards the tail lamp
ridge_line([(x, 0.56 + (0.92 - x) * 0.125) for x in frange(0.92, -2.05, 0.08)])
# shoulder crease under the windows, headlamp to tail lamp
ridge_line([(x, tab(ZB, x) - 0.075) for x in frange(1.85, -2.08, 0.08)], up=0.012, dn=0.006, proud=0.007)

# chrome moulding along the bottom of the side windows, front door to the rear quarter
for sgn in (1, -1):
    xs_b = frange(0.82, -1.95, 0.06)
    vs = []
    for x in xs_b:
        wm, zb = tab(WMAX, x), tab(ZB, x)
        vs += [(x, sgn * (wm - 0.031), zb + 0.014), (x, sgn * (wm - 0.019), zb + 0.012),
               (x, sgn * (wm - 0.018), zb - 0.011)]
    fs = []
    for i in range(len(xs_b) - 1):
        a, b = 3 * i, 3 * (i + 1)
        if sgn == 1:
            fs += [(a, a + 1, b + 1, b), (a + 1, a + 2, b + 2, b + 1)]
        else:
            fs += [(a, b, b + 1, a + 1), (a + 1, b + 1, b + 2, a + 2)]
    side.add(vs, fs, S_CHROME)

# roof-rail feet (the rails themselves are in Car_Details)
for sgn in (1, -1):
    for fx in (0.22, -0.75, -1.72):
        roof = tab(ZC, fx)
        h = 1.6375 - roof + 0.012
        side.box((fx, sgn * 0.565, roof - 0.006 + h / 2), (0.09, 0.045, h), S_SILVER)

side_ob = side.build("Car_SideDetails", [m_paint, m_chrome, m_silver], coll=CAR)
side_ob.parent = root
print("side details:", len(side.f), "faces")
