"""Shared helpers for the Veloz Cross / Tri Ton previz scene (Blender 5.x, EEVEE)."""
import bpy, math, random
from mathutils import Vector, noise

# ---------------------------------------------------------------- layout (metres)
H = 7.0          # deck height at the junction and on the canal bridge
RW = 6.0         # half width of the main roads
R_C = 70.0       # centreline radius of each U curve
BX = 40.0        # half length of the straight bottom of the U
ARM_TOP = 116.0  # y where the U arms meet the canal-side local road
LANE = 1.85      # car offset to the RIGHT of the yellow centre line
R_TURN = 20.0    # radius of the right turn from the U onto the bridge
SPAN0, SPAN1 = 106.0, 168.0   # bridge span over local road + canal
CANAL0, CANAL1 = 130.0, 160.0

S_ARC = BX
S_ARM = BX + math.pi * R_C / 2
S_END = S_ARM + (ARM_TOP - R_C)


def smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def z_u(s):
    """Road height on the U at distance s from the junction centre."""
    return 0.5 + (H - 0.5) * (1 - smooth((s - S_ARC) / (S_END - 6 - S_ARC)))


def z_stem(y):
    """Road height on the straight bridge road heading north."""
    return 0.6 + (H - 0.6) * (1 - smooth((y - 175.0) / 170.0))


def u_center(s, side=1):
    if s <= S_ARC:
        x, y = s, 0.0
    elif s <= S_ARM:
        a = (s - S_ARC) / R_C
        x = BX + R_C * math.sin(a)
        y = R_C - R_C * math.cos(a)
    else:
        x, y = BX + R_C, R_C + (s - S_ARM)
    return Vector((side * x, y, z_u(s)))


def car_path(step=0.25, y_end=420.0):
    """Centre line of the car's lane: east arm (south) -> U curve -> right turn -> bridge (north)."""
    pts = []
    r = R_C - LANE
    y = 104.0
    while y > R_C:                                   # A: arm, heading south
        pts.append(Vector((BX + r, y, z_u(S_ARM + (y - R_C)))))
        y -= step
    n = int((math.pi / 2 * r) / step)
    for i in range(n):                               # B: U curve, turning right
        a = -(math.pi / 2) * i / n
        alpha = math.pi / 2 + a
        pts.append(Vector((BX + r * math.cos(a), R_C + r * math.sin(a), z_u(S_ARC + R_C * alpha))))
    x = BX
    x_turn = LANE + R_TURN
    while x > x_turn:                                # C: bottom of the U, heading west
        pts.append(Vector((x, LANE, z_u(x))))
        x -= step
    n = int((math.pi / 2 * R_TURN) / step)
    for i in range(n):                               # D: right turn onto the bridge road
        a = -math.pi / 2 - (math.pi / 2) * i / n
        pts.append(Vector((x_turn + R_TURN * math.cos(a), x_turn + R_TURN * math.sin(a), H)))
    y = x_turn
    while y < y_end:                                 # E: bridge road, heading north
        pts.append(Vector((LANE, y, z_stem(y))))
        y += step
    return pts


def frames(pts):
    n = len(pts)
    T = []
    for i in range(n):
        a = pts[max(i - 1, 0)]
        b = pts[min(i + 1, n - 1)]
        t = Vector((b.x - a.x, b.y - a.y, 0.0))
        t.normalize()
        T.append(t)
    Nl = [Vector((-t.y, t.x, 0.0)) for t in T]
    S = [0.0]
    for i in range(1, n):
        S.append(S[-1] + math.hypot(pts[i].x - pts[i - 1].x, pts[i].y - pts[i - 1].y))
    return T, Nl, S


# ---------------------------------------------------------------- scene helpers
def get_coll(name):
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(c)
    return c


def clear_coll(name):
    c = bpy.data.collections.get(name)
    if c:
        for o in list(c.objects):
            bpy.data.objects.remove(o, do_unlink=True)
    for me in list(bpy.data.meshes):
        if me.users == 0:
            bpy.data.meshes.remove(me)
    return get_coll(name)


def new_obj(name, verts, faces, mats=(), face_mats=None, uvs=None, smooth_shade=False,
            coll=None, sharp_angle=None, point_attr=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    for m in mats:
        me.materials.append(m)
    if face_mats:
        me.polygons.foreach_set('material_index', face_mats)
    if uvs:
        uvl = me.uv_layers.new(name='UVMap')
        flat = []
        for l in me.loops:
            flat.extend(uvs[l.vertex_index])
        uvl.data.foreach_set('uv', flat)
    if point_attr:
        for an, vals in point_attr.items():
            at = me.attributes.new(an, 'FLOAT', 'POINT')
            at.data.foreach_set('value', vals)
    if smooth_shade:
        me.shade_smooth()
        if sharp_angle is not None:
            me.set_sharp_from_angle(angle=math.radians(sharp_angle))
    me.update()
    ob = bpy.data.objects.new(name, me)
    (coll or bpy.context.scene.collection).objects.link(ob)
    return ob


class MeshBuf:
    """Accumulate many primitives into one mesh object."""

    def __init__(self):
        self.v, self.f, self.m = [], [], []

    def add(self, verts, faces, mat=0):
        o = len(self.v)
        self.v.extend(verts)
        self.f.extend([tuple(i + o for i in f) for f in faces])
        self.m.extend([mat] * len(faces))

    def box(self, c, size, mat=0, rot=0.0):
        cx, cy, cz = c
        sx, sy, sz = size[0] / 2, size[1] / 2, size[2] / 2
        cr, sr = math.cos(rot), math.sin(rot)
        vs = []
        for dz in (-sz, sz):
            for dx, dy in ((-sx, -sy), (sx, -sy), (sx, sy), (-sx, sy)):
                vs.append((cx + dx * cr - dy * sr, cy + dx * sr + dy * cr, cz + dz))
        fs = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        self.add(vs, fs, mat)

    def cyl(self, base, r0, r1, h, mat=0, seg=8, axis='z'):
        bx, by, bz = base
        vs = []
        for k, (r, t) in enumerate(((r0, 0.0), (r1, h))):
            for i in range(seg):
                a = 2 * math.pi * i / seg
                if axis == 'z':
                    vs.append((bx + r * math.cos(a), by + r * math.sin(a), bz + t))
                elif axis == 'y':
                    vs.append((bx + r * math.cos(a), by + t, bz + r * math.sin(a)))
                else:
                    vs.append((bx + t, by + r * math.cos(a), bz + r * math.sin(a)))
        fs = [(i, (i + 1) % seg, seg + (i + 1) % seg, seg + i) for i in range(seg)]
        fs.append(tuple(range(seg - 1, -1, -1)))
        fs.append(tuple(range(seg, 2 * seg)))
        self.add(vs, fs, mat)

    def blob(self, c, r, mat=0, seed=0, squash=1.0, rough=0.25, rings=5, seg=8):
        """Lumpy sphere (tree canopy / cloud puff)."""
        cx, cy, cz = c
        vs = [(cx, cy, cz - r * squash)]
        for j in range(1, rings):
            phi = math.pi * j / rings
            for i in range(seg):
                th = 2 * math.pi * i / seg
                d = Vector((math.sin(phi) * math.cos(th), math.sin(phi) * math.sin(th), -math.cos(phi)))
                k = 1 + rough * noise.noise(d * 1.7 + Vector((seed * 3.1, seed * 1.3, seed * 0.7)))
                vs.append((cx + d.x * r * k, cy + d.y * r * k, cz + d.z * r * k * squash))
        vs.append((cx, cy, cz + r * squash))
        fs = []
        for i in range(seg):
            fs.append((0, 1 + (i + 1) % seg, 1 + i))
        for j in range(rings - 2):
            a = 1 + j * seg
            b = a + seg
            for i in range(seg):
                fs.append((a + i, a + (i + 1) % seg, b + (i + 1) % seg, b + i))
        top = len(vs) - 1
        a = 1 + (rings - 2) * seg
        for i in range(seg):
            fs.append((a + i, a + (i + 1) % seg, top))
        self.add(vs, fs, mat)

    def build(self, name, mats, coll=None, smooth_shade=False, sharp_angle=None):
        return new_obj(name, self.v, self.f, mats, self.m, coll=coll,
                       smooth_shade=smooth_shade, sharp_angle=sharp_angle)


# ---------------------------------------------------------------- material helpers
HAZE = (0.46, 0.63, 0.90)


def sock(node, ident, out=False):
    for s in (node.outputs if out else node.inputs):
        if s.identifier == ident or s.name == ident:
            return s
    raise KeyError(ident)


def setv(nt, s, v):
    if isinstance(v, bpy.types.NodeSocket):
        nt.links.new(v, s)
    elif isinstance(v, (int, float)):
        s.default_value = v
    else:
        s.default_value = tuple(v) + (1.0,) if len(v) == 3 and len(s.default_value) == 4 else tuple(v)


def M(nt, op, a, b=None, c=None, clamp=False):
    n = nt.nodes.new('ShaderNodeMath')
    n.operation = op
    n.use_clamp = clamp
    for i, v in enumerate((a, b, c)):
        if v is not None:
            setv(nt, n.inputs[i], v)
    return n.outputs[0]


def mixc(nt, fac, a, b):
    n = nt.nodes.new('ShaderNodeMix')
    n.data_type = 'RGBA'
    setv(nt, sock(n, 'Factor_Float'), fac)
    setv(nt, sock(n, 'A_Color'), a)
    setv(nt, sock(n, 'B_Color'), b)
    return sock(n, 'Result_Color', out=True)


def new_mat(name):
    m = bpy.data.materials.get(name)
    if m:
        bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    return m, nt, bsdf, out


def simple_mat(name, color, rough=0.6, metal=0.0, emit=None, emit_strength=0.0, coat=0.0,
               alpha=1.0, haze=0.0):
    m, nt, bsdf, out = new_mat(name)
    bsdf.inputs['Base Color'].default_value = (*color, 1.0)
    bsdf.inputs['Roughness'].default_value = rough
    bsdf.inputs['Metallic'].default_value = metal
    bsdf.inputs['Coat Weight'].default_value = coat
    bsdf.inputs['Coat Roughness'].default_value = 0.05
    if emit:
        bsdf.inputs['Emission Color'].default_value = (*emit, 1.0)
        bsdf.inputs['Emission Strength'].default_value = emit_strength
    if alpha < 1.0:
        bsdf.inputs['Alpha'].default_value = alpha
        m.surface_render_method = 'BLENDED'
        m.use_transparency_overlap = True
    if haze > 0:
        add_haze(nt, bsdf, out)
    return m


def add_haze(nt, bsdf, out, dist=9000.0, start=400.0, max_fac=0.88, strength=0.40):
    """Cheap aerial perspective: fade the surface to the horizon colour with camera distance."""
    cam = nt.nodes.new('ShaderNodeCameraData')
    f = M(nt, 'SUBTRACT', cam.outputs['View Distance'], start)
    f = M(nt, 'DIVIDE', f, dist, clamp=True)
    f = M(nt, "POWER", f, 0.9)
    f = M(nt, 'MULTIPLY', f, max_fac)
    em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = (*HAZE, 1.0)
    em.inputs['Strength'].default_value = strength
    mx = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(f, mx.inputs[0])
    nt.links.new(bsdf.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs['Surface'])
    return mx
