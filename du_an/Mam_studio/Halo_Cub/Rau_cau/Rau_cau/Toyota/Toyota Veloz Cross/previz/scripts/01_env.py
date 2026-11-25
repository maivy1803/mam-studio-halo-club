"""Step 1: reset the scene, sky + sun, rice fields, canal, Bay Nui mountains, clouds."""
import bpy, math, random, importlib, sys, os
from mathutils import Vector, noise

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else r"E:\MikeVee\Freelancer\Toyota\Toyota Veloz Cross\previz\scripts"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import lib
importlib.reload(lib)
from lib import *

scene = bpy.context.scene

# ---------------------------------------------------------------- reset
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
for c in list(bpy.data.collections):
    bpy.data.collections.remove(c)
for blk in (bpy.data.meshes, bpy.data.materials, bpy.data.lights, bpy.data.cameras, bpy.data.curves):
    for b in list(blk):
        if b.users == 0:
            blk.remove(b)

ENV = get_coll("ENV")

# ---------------------------------------------------------------- world + sun
SUN_EL = math.radians(27)
to_sun_xy = Vector((-0.93, -0.37, 0)).normalized()      # sun in the west-south-west
to_sun = Vector((to_sun_xy.x * math.cos(SUN_EL), to_sun_xy.y * math.cos(SUN_EL), math.sin(SUN_EL)))

world = bpy.data.worlds.get("TriTonSky") or bpy.data.worlds.new("TriTonSky")
world.use_nodes = True
wnt = world.node_tree
wnt.nodes.clear()
sky = wnt.nodes.new('ShaderNodeTexSky')
sky.sky_type = 'MULTIPLE_SCATTERING'
sky.sun_disc = False
sky.sun_elevation = SUN_EL
sky.sun_rotation = math.atan2(to_sun.x, to_sun.y)
sky.altitude = 0.0
sky.air_density = 1.0
sky.aerosol_density = 1.6
sky.ozone_density = 1.0
bg = wnt.nodes.new('ShaderNodeBackground')
bg.inputs['Strength'].default_value = 0.14
wout = wnt.nodes.new('ShaderNodeOutputWorld')
wnt.links.new(sky.outputs[0], bg.inputs['Color'])
wnt.links.new(bg.outputs[0], wout.inputs['Surface'])
scene.world = world

sun_data = bpy.data.lights.new("Sun", 'SUN')
sun_data.energy = 3.4
sun_data.color = (1.0, 0.90, 0.76)
sun_data.angle = math.radians(1.2)
sun = bpy.data.objects.new("Sun", sun_data)
ENV.objects.link(sun)
sun.rotation_mode = 'QUATERNION'
sun.rotation_quaternion = to_sun.to_track_quat('Z', 'Y')
sun.location = (0, -60, 200)

# ---------------------------------------------------------------- rice field material
def rice_material():
    m, nt, bsdf, out = new_mat("RiceField")
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Object'], sep.inputs[0])
    x, y = sep.outputs[0], sep.outputs[1]
    PX, PY = 46.0, 130.0
    fx = M(nt, 'DIVIDE', M(nt, 'ADD', x, 17.0), PX)
    fy = M(nt, 'DIVIDE', M(nt, 'ADD', y, 9.0), PY)
    ix, iy = M(nt, 'FLOOR', fx), M(nt, 'FLOOR', fy)
    comb = nt.nodes.new('ShaderNodeCombineXYZ')
    nt.links.new(ix, comb.inputs[0]); nt.links.new(iy, comb.inputs[1])
    wn = nt.nodes.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions = '2D'
    nt.links.new(comb.outputs[0], wn.inputs['Vector'])
    rnd = wn.outputs['Value']
    wn2 = nt.nodes.new('ShaderNodeTexWhiteNoise'); wn2.noise_dimensions = '3D'
    nt.links.new(comb.outputs[0], wn2.inputs['Vector'])
    rnd2 = wn2.outputs['Value']
    # large-scale ripeness: lush green in the west -> golden harvest in the east
    big = nt.nodes.new('ShaderNodeTexNoise'); big.inputs['Scale'].default_value = 0.0022
    big.inputs['Detail'].default_value = 2.0
    nt.links.new(tc.outputs['Object'], big.inputs['Vector'])
    ripe = M(nt, 'ADD', M(nt, 'DIVIDE', x, 520.0), 0.42)
    ripe = M(nt, 'ADD', ripe, M(nt, 'MULTIPLY', M(nt, 'SUBTRACT', big.outputs['Fac'] if 'Fac' in big.outputs else big.outputs[0], 0.5), 1.1))
    ripe = M(nt, 'ADD', ripe, M(nt, 'MULTIPLY', M(nt, "SUBTRACT", rnd, 0.5), 0.34))
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(M(nt, 'MULTIPLY', ripe, 1.0, clamp=True), ramp.inputs[0])
    cr = ramp.color_ramp
    cr.elements[0].position = 0.0; cr.elements[0].color = (0.060, 0.27, 0.015, 1)
    cr.elements[1].position = 1.0; cr.elements[1].color = (0.74, 0.46, 0.055, 1)
    e = cr.elements.new(0.30); e.color = (0.11, 0.36, 0.022, 1)
    e = cr.elements.new(0.52); e.color = (0.30, 0.44, 0.035, 1)
    e = cr.elements.new(0.72); e.color = (0.62, 0.48, 0.050, 1)
    col = ramp.outputs[0]
    # per-plot brightness variation
    col = mixc(nt, M(nt, 'MULTIPLY', rnd2, 0.30), col, (0.02, 0.07, 0.01))
    # distance fade for fine detail (avoid shimmer in drone shots)
    cam = nt.nodes.new('ShaderNodeCameraData')
    near = M(nt, 'SUBTRACT', 1.0, M(nt, 'DIVIDE', cam.outputs['View Distance'], 220.0, clamp=True))
    # furrows: rows running along Y inside each plot
    wave = M(nt, 'SINE', M(nt, 'MULTIPLY', x, 2 * math.pi / 0.9))
    fine = nt.nodes.new('ShaderNodeTexNoise'); fine.inputs['Scale'].default_value = 1.6
    fine.inputs['Detail'].default_value = 3.0
    nt.links.new(tc.outputs['Object'], fine.inputs['Vector'])
    det = M(nt, 'ADD', M(nt, 'MULTIPLY', wave, 0.10), M(nt, 'MULTIPLY', M(nt, 'SUBTRACT', fine.outputs[0], 0.5), 0.5))
    det = M(nt, 'MULTIPLY', det, near)
    hsv = nt.nodes.new('ShaderNodeHueSaturation')
    nt.links.new(col, hsv.inputs['Color'])
    nt.links.new(M(nt, 'ADD', 1.0, det), hsv.inputs['Value'])
    col = hsv.outputs[0]
    # dikes between plots
    dx = M(nt, 'FRACT', fx); dy = M(nt, 'FRACT', fy)
    dike = M(nt, 'MAXIMUM', M(nt, "LESS_THAN", dx, 0.022), M(nt, "LESS_THAN", dy, 0.008))
    col = mixc(nt, dike, col, (0.10, 0.16, 0.045))
    nt.links.new(col, bsdf.inputs['Base Color'])
    bsdf.inputs['Roughness'].default_value = 0.9
    bsdf.inputs['Specular IOR Level'].default_value = 0.2
    add_haze(nt, bsdf, out, dist=9000.0, start=400.0, max_fac=0.88)
    return m

m_rice = rice_material()
m_water = simple_mat("CanalWater", (0.05, 0.10, 0.09), rough=0.06)
m_bank = simple_mat("Bank", (0.16, 0.22, 0.07), rough=0.9)

# ---------------------------------------------------------------- ground + canal
BIG = 9000.0
def ground(name, y0, y1, bank_y, bank_dir):
    v = [(-BIG, y0, 0), (BIG, y0, 0), (BIG, y1, 0), (-BIG, y1, 0)]
    f = [(0, 1, 2, 3)]
    ob = new_obj(name, v, f, [m_rice], coll=ENV)
    # sloped bank into the canal
    yb = bank_y; yb2 = bank_y + bank_dir * 3.0
    bv = [(-BIG, yb, 0), (BIG, yb, 0), (BIG, yb2, -1.3), (-BIG, yb2, -1.3)]
    new_obj(name + "_bank", bv, [(0, 1, 2, 3)], [m_bank], coll=ENV)
    return ob

ground("Ground_S", -BIG, CANAL0, CANAL0, +1)
ground("Ground_N", CANAL1, BIG * 1.6, CANAL1, -1)
new_obj("Canal", [(-BIG, CANAL0, -0.9), (BIG, CANAL0, -0.9), (BIG, CANAL1, -0.9), (-BIG, CANAL1, -0.9)],
        [(0, 1, 2, 3)], [m_water], coll=ENV)

# ---------------------------------------------------------------- mountains (Bay Nui)
def mountain_material():
    m, nt, bsdf, out = new_mat("Mountain")
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    sepn = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(geo.outputs['Normal'], sepn.inputs[0])
    steep = M(nt, 'SUBTRACT', 1.0, sepn.outputs[2], clamp=True)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 0.012
    nz.inputs['Detail'].default_value = 6.0
    nt.links.new(geo.outputs['Position'], nz.inputs['Vector'])
    col = mixc(nt, nz.outputs[0], (0.045, 0.115, 0.045), (0.11, 0.20, 0.07))
    col = mixc(nt, M(nt, 'MULTIPLY', steep, 1.3, clamp=True), col, (0.20, 0.19, 0.15))
    nt.links.new(col, bsdf.inputs['Base Color'])
    bsdf.inputs['Roughness'].default_value = 0.95
    bsdf.inputs['Specular IOR Level'].default_value = 0.1
    add_haze(nt, bsdf, out, dist=9500.0, start=700.0, max_fac=0.80)
    return m

m_mtn = mountain_material()

def mountain(name, cx, cy, rx, ry, h, seed, res=80):
    verts, faces = [], []
    for j in range(res + 1):
        for i in range(res + 1):
            u = i / res * 2 - 1; v = j / res * 2 - 1
            r = math.sqrt(u * u + v * v)
            base = max(0.0, 1 - r ** 1.5)
            p = Vector((u * rx * 0.0016 + seed * 7.3, v * ry * 0.0016 + seed * 3.1, seed * 1.7))
            n1 = noise.ridged_multi_fractal(p, 1.0, 2.1, 5, 1.0, 2.0)
            n2 = noise.fractal(p * 3.0, 1.0, 2.0, 4)
            k = 0.45 + 0.22 * min(n1, 2.4) + 0.10 * n2
            z = h * (base ** 1.15) * max(k, 0.12)
            verts.append((cx + u * rx, cy + v * ry, z - 2.0))
    W = res + 1
    for j in range(res):
        for i in range(res):
            a = j * W + i
            faces.append((a, a + 1, a + W + 1, a + W))
    return new_obj(name, verts, faces, [m_mtn], smooth_shade=True, coll=ENV)

for spec in [
    ("Mtn_Cam",    -1050, 2700, 1700, 900, 760, 1),    # big ridge, left of the road axis
    ("Mtn_CoTo",     950, 2350, 1000, 650, 520, 2),
    ("Mtn_Dai",     2500, 3100, 1300, 750, 430, 3),
    ("Mtn_West",   -2900, 3000, 1100, 750, 450, 4),
    ("Mtn_Back",     300, 3900, 1700, 800, 620, 5),
    ("Hill_L",     -1700, 1850,  520, 380, 230, 6),
    ("Hill_R",      1900, 1700,  420, 320, 170, 7),
]:
    mountain(*spec)

# ---------------------------------------------------------------- a few fair-weather clouds
m_cloud = simple_mat("Cloud", (0.95, 0.95, 0.96), rough=1.0, emit=(1.0, 0.98, 0.95), emit_strength=0.22)
random.seed(11)
buf = MeshBuf()
for k in range(16):
    cx = random.uniform(-6000, 6000); cy = random.uniform(3500, 9000); cz = random.uniform(1300, 2100)
    for j in range(random.randint(4, 8)):
        r = random.uniform(160, 420)
        buf.blob((cx + random.uniform(-600, 600), cy + random.uniform(-250, 250), cz + r * 0.35), r,
                 seed=k * 10 + j, squash=0.55, rough=0.35, rings=7, seg=12)
buf.build("Clouds", [m_cloud], coll=ENV, smooth_shade=True)

# ---------------------------------------------------------------- render basics
r = scene.render
r.resolution_x = 1080; r.resolution_y = 1080; r.resolution_percentage = 100
r.fps = 24
scene.frame_start = 1; scene.frame_end = 624
ee = scene.eevee
ee.taa_render_samples = 16
ee.taa_samples = 8
ee.use_raytracing = False
ee.use_shadows = True
try:
    scene.view_settings.look = 'AgX - Medium High Contrast'
except Exception as ex:
    print("look not set:", ex)
print("env done:", len(bpy.data.objects), "objects")
