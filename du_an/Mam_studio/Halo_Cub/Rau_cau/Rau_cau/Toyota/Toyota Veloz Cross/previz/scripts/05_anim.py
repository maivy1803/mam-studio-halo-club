"""Step 5 (v7): car motion per shot (always right of the yellow line), 8 cameras, render.

v3 brief: slow & cinematic camera moves, closer (medium close-up .. medium), low angle (car hip height or
lower), a side-profile rolling shot, and the car kept inside the centre 1:1 square of a 16:9 frame.
v4 brief: S3 becomes a low head-on lead-car shot (no longer a twin of S2), S5 becomes a low rear chase,
and the outro matches the client's reference poster: low medium 3/4 front, car in the lower half, warm
golden-hour light, clean bright sky for the graphics.
v5 brief: make S2-S6 more interesting and cinematic without changing what each shot is. S1 and S3B and all
car motion are unchanged. Chosen tools: slow arcs round the car, crane rises/drops, a clear lens change from
shot to shot (wide-normal, telephoto, push + zoom-out, normal), lamp posts as passing foreground parallax,
shallow focus, and a faint camera-car shake on the two car-mounted chase rigs (S3, S5).
v6 brief: S1 camera slower; S4 (rear long shot) dropped and replaced by a rear-seat interior shot. The rear
cabin of the proxy car is detailed in 04_car.py (60:40 second row, 50:50 third row, headrests, armrest, door
cards). Car motion is unchanged, so the car keeps driving in its lane during the interior shot.
v7 brief: add a cockpit-view shot (S4B, 3 s) right after S4; the film grows from 33 s to 36 s and S5/S6 move
3 s later, otherwise unchanged. S4B is the reverse angle of S4 and the car's drive simply continues north.

Master render: 1920 x 1080, 24 fps, 864 frames = 36 s. Cameras use a VERTICAL sensor fit, so the centre
1080 x 1080 square (x 420..1500) is exactly the 1:1 crop; everything that matters is framed inside it.

  S1  001-132  TOAN         slow descending flycam over the U interchange, car on the main central bridge
                            (v6: about 40 m of travel at a steady cruise, 24 -> 42 mm)
  S2  133-240  TRUNG        low arc round the front-left corner through the U bend: front 3/4 -> front quarter,
                            sinking from hip to bumper height, 40 -> 32 mm
  S3  241-300  TRUNG CAN    head-on lead-car tracking at grille height on an 85 mm telephoto: compressed
                            mountains behind the car, shallow focus, the car slowly gains on the lens
  S3B 301-396  TRUNG CAN    side-profile rolling shot at eye level with the flank, straight bridge road
  S4  397-504  CAN          rear-seat interior: from just behind the front seats, looking back, the camera eases
                            back and down between the front headrests towards the 60:40 second row; windows show
                            the bridge streaming past (wide 21 -> 19 mm, cabin fill light)
  S4B 505-576  CAN          cockpit view from the second row at eye height, easing forward between the front
                            headrests: dashboard, 9-inch floating screen, steering wheel, the road ahead and the
                            mountains through the windscreen (wide 18 -> 20 mm, dashboard fill light)
  S5  577-660  TRUNG        low rear chase at a steady 7.2 m, slow arc from just right of the axis to the
                            yellow-line side while sinking low; tail-lamp bar, VELOZ / CROSS, wheels, road
  S6  661-864  TRUNG        outro: low near-frontal start at golden hour, crane up + arc out into the poster frame,
                            then hold it for the last ~4 s
"""
import bpy, math, bisect, importlib, sys, os
from mathutils import Vector, noise

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else r"E:\MikeVee\Freelancer\Toyota\Toyota Veloz Cross\previz\scripts"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import lib
importlib.reload(lib)
from lib import *

scene = bpy.context.scene
FPS = 24
SHOTS = [("S1",  "S1 TOAN - flycam, xe tren cau chinh",           1, 132),
         ("S2",  "S2 TRUNG - vong cung goc thap 3/4 truoc, om cua", 133, 240),
         ("S3",  "S3 TRUNG CAN - truc dien dau xe, tele 85mm",  241, 300),
         ("S3B", "S3B TRUNG CAN - rolling shot ngang hong xe",   301, 396),
         ("S4",  "S4 CAN - noi that, hang ghe sau",              397, 504),
         ("S4B", "S4B CAN - noi that, buong lai",                505, 576),
         ("S5",  "S5 TRUNG - bam duoi xe, vong cung thap",       577, 660),
         ("S6",  "S6 TRUNG - outro, can cau len khung poster",   661, 864)]
NF = SHOTS[-1][3]
SH = {k: (a, b) for k, _, a, b in SHOTS}
CUT_LAST = [b for _, _, _, b in SHOTS[:-1]]
S6_SLOW_AT, SLOW_RAMP, SLOW_RATE = 93, 30, 0.35       # S6: frames after its start, ramp length, final rate

CAMS = clear_coll("CAMS")
for cd in list(bpy.data.cameras):
    if cd.users == 0:
        bpy.data.cameras.remove(cd)
for nm in ("TestCam",):
    o = bpy.data.objects.get(nm)
    if o:
        bpy.data.objects.remove(o, do_unlink=True)

root = bpy.data.objects["CarRoot"]
WHEELS = [bpy.data.objects[n] for n in ("Car_Wheel_FL", "Car_Wheel_FR", "Car_Wheel_RL", "Car_Wheel_RR")]
STEERS = [bpy.data.objects[n] for n in ("Steer_FL", "Steer_FR")]
swheel = bpy.data.objects["Car_SteeringWheel"]
clouds = bpy.data.objects.get("Clouds")
for o in [root, swheel, clouds] + WHEELS + STEERS:
    if o:
        o.animation_data_clear()
scene.animation_data_clear()

# ---------------------------------------------------------------- ramp path (S2-S3)
path = car_path(0.25)
T, Nl, S = frames(path)


def sample(s):
    s = max(0.0, min(s, S[-1] - 1e-4))
    i = min(bisect.bisect_right(S, s) - 1, len(S) - 2)
    t = (s - S[i]) / (S[i + 1] - S[i])
    return path[i].lerp(path[i + 1], t), i


def path_pose(s):
    p, _ = sample(s)
    a, _ = sample(s - 0.7)
    b, _ = sample(s + 0.7)
    d = b - a
    yaw = math.atan2(d.y, d.x)
    pitch = -math.atan2(d.z, math.hypot(d.x, d.y))
    _, i0 = sample(s - 1.0)
    _, i1 = sample(s + 1.0)
    y0 = math.atan2(T[i0].y, T[i0].x)
    y1 = math.atan2(T[i1].y, T[i1].x)
    dy = math.atan2(math.sin(y1 - y0), math.cos(y1 - y0))
    return p, yaw, pitch, math.atan(2.75 * dy / 2.0)


def stem_pose(y, north=True):
    """Straight main bridge road. Northbound lane is x = +LANE, southbound x = -LANE (right of the yellow line)."""
    x = LANE if north else -LANE
    z0, z1 = z_stem(y - 0.7), z_stem(y + 0.7)
    pitch = -math.atan2(z1 - z0, 1.4) if north else math.atan2(z1 - z0, 1.4)
    return Vector((x, y, z_stem(y))), (math.pi / 2 if north else -math.pi / 2), pitch, 0.0


# S6 time warp: real time, then ease into slow motion
warp6 = {}
tau = 0.0
a6, b6 = SH["S6"]
for f in range(a6, b6 + 1):
    k = f - a6
    rate = 1.0 if k <= S6_SLOW_AT else 1.0 - (1.0 - SLOW_RATE) * smooth((k - S6_SLOW_AT) / SLOW_RAMP)
    warp6[f] = tau
    tau += rate

V = {"S1": (12.5, 10.0), "S2": 12.0, "S3": 12.0, "S3B": 12.0, "S4": 13.0, "S5": 14.0, "S6": 13.0}   # m/s
S6_Y0 = 236.0


def car_state(f):
    """-> position, yaw, pitch, steer angle, distance rolled (for wheel spin)."""
    a, b = SH["S1"]
    if f <= b:                                         # southbound on the main bridge, easing off
        t = (f - a) / FPS
        T1 = (b - a) / FPS
        v0, v1 = V["S1"]
        d = v0 * t - 0.5 * (v0 - v1) / T1 * t * t
        p, yaw, pitch, st = stem_pose(106.0 - d, north=False)
        return p, yaw, pitch, st, d
    a, b = SH["S2"]
    if f <= b:                                         # S2: through the U curve
        s = 50.0 + V["S2"] * (f - a) / FPS
        p, yaw, pitch, st = path_pose(s)
        return p, yaw, pitch, st, s
    a, b = SH["S3"]
    if f <= b:                                         # S3: southbound on the main bridge, mountains behind
        d = V["S3"] * (f - a) / FPS
        return (*stem_pose(292.0 - d, north=False), d)
    a, b = SH["S3B"]
    if f <= b:
        d = V["S3B"] * (f - a) / FPS
        return (*stem_pose(232.0 + d), d)
    a, b = SH["S4"]
    if f <= b:
        d = V["S4"] * (f - a) / FPS
        return (*stem_pose(44.0 + d), d)
    a, b = SH["S4B"]
    if f <= b:                                         # S4B: the same drive goes on north over the canal span
        d = V["S4"] * (f - SH["S4"][0]) / FPS
        return (*stem_pose(44.0 + d), d)
    a, b = SH["S5"]
    if f <= b:
        d = V["S5"] * (f - a) / FPS
        return (*stem_pose(196.0 + d), d)
    d = V["S6"] * warp6[f] / FPS                       # S6: southbound, coming off the mountains towards the lens
    return (*stem_pose(S6_Y0 - d, north=False), d)


car_pos = {}
prev_yaw = None
for f in range(1, NF + 1):
    p, yaw, pitch, steer, dist = car_state(f)
    if prev_yaw is not None and (f - 1) not in CUT_LAST:
        while yaw - prev_yaw > math.pi:
            yaw -= 2 * math.pi
        while yaw - prev_yaw < -math.pi:
            yaw += 2 * math.pi
    prev_yaw = yaw
    root.location = p
    root.rotation_euler = (0.0, pitch, yaw)
    root.keyframe_insert("location", frame=f)
    root.keyframe_insert("rotation_euler", frame=f)
    car_pos[f] = (p.copy(), yaw)
    for w in WHEELS:
        w.rotation_euler = (0.0, dist / 0.32, 0.0)
        w.keyframe_insert("rotation_euler", index=1, frame=f)
    for e in STEERS:
        e.rotation_euler = (0.0, 0.0, steer)
        e.keyframe_insert("rotation_euler", index=2, frame=f)
    swheel.rotation_euler = (0.0, 0.0, steer * 14.0)
    swheel.keyframe_insert("rotation_euler", index=2, frame=f)


def fcurves_of(idblock):
    ad = idblock.animation_data
    if not ad or not ad.action:
        return []
    act = ad.action
    if hasattr(act, "fcurves"):
        return list(act.fcurves)
    out = []
    for layer in act.layers:
        for strip in layer.strips:
            for cb in strip.channelbags:
                out.extend(cb.fcurves)
    return out


def hold_at_cuts(idblock):
    for fc in fcurves_of(idblock):
        for kp in fc.keyframe_points:
            if int(round(kp.co.x)) in CUT_LAST:
                kp.interpolation = 'CONSTANT'


def linearize(idblock):
    """Keys baked on every frame: straight in-betweens. Auto-clamped Bezier handles bend next to the jumps at
    the cuts, so the car and a world-space camera (S1, S4) drifted apart inside the shutter and smeared the car
    on the frames next to a cut (v5 fix)."""
    for fc in fcurves_of(idblock):
        for kp in fc.keyframe_points:
            kp.interpolation = 'LINEAR'


# the car jumps to a new place at most cuts: hold the last key of each shot so motion blur never smears it
for o in [root, swheel] + WHEELS + STEERS:
    linearize(o)
    hold_at_cuts(o)


# ---------------------------------------------------------------- camera helpers
def make_cam(name, lens, parent=None, clip_start=0.2):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.sensor_fit = 'VERTICAL'          # the 1:1 centre square of the 16:9 frame keeps this exact view
    cd.sensor_height = 36.0
    cd.sensor_width = 36.0 * 16 / 9
    cd.clip_start = clip_start
    cd.clip_end = 30000.0
    ob = bpy.data.objects.new(name, cd)
    CAMS.objects.link(ob)
    if parent:
        ob.parent = parent
    return ob


def make_aim(name, loc, parent=None):
    e = bpy.data.objects.new(name, None)
    e.empty_display_size = 0.3
    CAMS.objects.link(e)
    if parent:
        e.parent = parent
    e.location = loc
    return e


def track(cam, target):
    c = cam.constraints.new('TRACK_TO')
    c.target = target
    c.track_axis = 'TRACK_NEGATIVE_Z'
    c.up_axis = 'UP_Y'


def ease(t):                                          # smootherstep: zero velocity and acceleration at both ends
    t = max(0.0, min(1.0, t))
    return t * t * t * (t * (6 * t - 15) + 10)


def bake(ob, f0, f1, fn, data_paths=("location",)):
    """fn(u) sets the object's (and/or its camera data's) properties for normalised time u in 0..1."""
    for f in range(f0, f1 + 1):
        fn((f - f0) / (f1 - f0), f)
        for dp in data_paths:
            if dp.startswith("data."):
                ob.data.keyframe_insert(dp[5:], frame=f)
            elif dp.startswith("dof."):
                ob.data.dof.keyframe_insert(dp[4:], frame=f)
            else:
                ob.keyframe_insert(dp, frame=f)


def lerp3(a, b, t):
    return Vector(a).lerp(Vector(b), t)


# ---------------------------------------------------------------- v5 shot parameters (car-local metres: +X forward, +Y left, Z up)
XF_CAR = 2.235
# S2: low arc round the front-left corner while the car rounds the U bend. The camera swings from the classic
# front 3/4 towards the front wheel and flank as fast as the car turns, so the background stays nearly still
# and the car turns itself past the lens; it sinks to bumper height and widens the lens while closing in.
S2_ANG = (34.0, 60.0)                                      # degrees from the nose towards the left flank
S2_R = (6.6, 5.3)                                          # metres from the car centre (over the opposite lane: closed-road rig)
S2_H = (0.88, 0.42)                                        # camera height above the road
S2_LENS = (40.0, 32.0)                                     # the car keeps its size while the perspective deepens
S2_AIM = ((0.55, -0.35, 0.95), (0.05, -0.30, 0.78))
S2_FSTOP = 4.0
# S3: telephoto head-on lead shot at grille height. The long lens stacks the lamp posts and makes the mountains
# loom behind the car; shallow focus on the grille; the camera car slides onto the axis while the car gains on it.
S3_LENS = 85.0
S3_CAM0, S3_CAM1 = (11.6, -0.45, 0.62), (8.3, 0.0, 0.60)
S3_AIM = (0.4, 0.0, 0.82)
S3_FSTOP = 2.8
S3_SHAKE = (0.006, 0.035)                                  # camera-car shake: camera, aim (metres) = about 2 px rms at 85 mm
# S1 (v6): slower. Same flight line as v4, but only its middle part (20% .. 75%) and at a steady cruise speed
# with gentle ramps, so the drone covers about 55% of the old distance with a much lower top speed.
S1_PATH = ((0.0, -132.0, 70.0), (-4.0, -70.0, 31.0))      # v4 flight line (camera)
S1_SPAN = (0.20, 0.75)
S1_LENS = (24.0, 42.0)
S1_RAMP = 0.30                                             # fraction of the shot spent speeding up, and slowing down
# S4 (v6, replaces the v4/v5 rear long shot): rear-seat interior. A camera rig in the cabin starts between the front
# seats at shoulder height looking back: the front headrests frame the 60:40 second row, then slide out of frame
# as the camera eases back through the gap towards the rear seats. Daylight through the side windows, the parapet,
# lamp posts and fields stream past outside. A soft cabin fill light is on in this shot only.
S4_CAM = ((-0.22, 0.0, 1.24), (-0.46, 0.0, 1.10))                  # just behind the front occupants' heads; eases back and down
S4_AIM = ((-1.45, 0.0, 0.95), (-1.50, 0.0, 0.88))
S4_LENS = (21.0, 19.0)                                     # wide interior lens (36 mm tall sensor), opening slightly
S4_FOCUS = (-1.25, 0.0, 0.85)                              # second-row backrests
S4_FSTOP = 2.8
S4_SHAKE = (0.003, 0.012)                                  # rigid in-car mount: only a faint road buzz
S4_FILL = 25.0                                             # cabin fill light (W), S4 only
# S4B (v7, new, 3 s): cockpit view from the second row, the reverse angle of S4. The camera above the centre seat
# eases forward between the front seats towards the dashboard; the road ahead shows through the windscreen.
S4B_CAM = ((-0.85, 0.0, 1.36), (-0.50, 0.0, 1.30))                 # second-row eye height, between the front headrests
S4B_AIM = ((0.80, 0.06, 1.00), (0.85, 0.06, 1.02))
S4B_LENS = (18.0, 20.0)
S4B_FOCUS = (0.60, 0.05, 1.10)                             # floating screen / steering wheel
S4B_FSTOP = 2.8
S4B_FILL = 12.0                                            # dashboard fill light (W), S4B only
# S5: low rear chase at a steady 7.2 m. A slow arc from just right of the axis to the yellow-line side while the
# camera sinks to below the lamp bar; faint camera-car shake; the lamp posts on the right pass close by.
S5_LENS = (40.0, 42.0)
S5_PHI = (-6.0, 10.0)                                      # degrees off the rear axis, + = left (yellow-line side)
S5_R = 7.2
S5_H = (0.95, 0.62)
S5_AIM = (-1.0, 0.0, 0.82)
S5_FSTOP = 4.0
S5_SHAKE = (0.008, 0.040)                                  # about 2 px rms at 40 mm
# S6: starts low and near-frontal by the left headlamp, then cranes up and arcs out to the poster frame, the aim
# rising to open the sky for the title. The end values are the approved v4 poster frame.
S6_ANG0, S6_R0, S6_H0, S6_LENS0 = 15.0, 5.3, 0.32, 30.0
S6_CAM1, S6_LENS1 = (7.6, 4.4, 1.30), 40.0                 # poster frame: front-left 3/4, below roof height
S6_AIM0, S6_AIM1 = (1.1, 0.05, 0.72), (0.17, -0.30, 1.98)  # end aim above the car: car sits in the lower half
S6_LAG = 0.15                                              # the crane rise and tilt-up start a little after the pull-back
S6_MTN_SCALE = 0.45                                        # outro only: mountains read as a low distant band (as in the poster)
S6_SETTLE = 0.52                                           # fraction of S6 spent easing into the end frame
GOLD_EL, GOLD_XY = 6.0, (0.94, -0.34)                      # sunrise, ESE, behind the camera: warm light on the front and left flank
GOLD_ENERGY, GOLD_COLOR, GOLD_BG, GOLD_EXPO = 3.2, (1.0, 0.72, 0.45), 0.20, 0.40
GOLD_WB = 8000.0                                           # outro white balance (Blender: above 6500 K = warmer image)

aim_wheel = bpy.data.objects["Aim_Wheel"]
aim_int = bpy.data.objects["Aim_Int"]
aim_tail = bpy.data.objects["Aim_Tail"]

# ---------------------------------------------------------------- S1  wide: slow descending flycam
a, b = SH["S1"]
c1 = make_cam("Cam_S1_Wide", 24)
aim1 = make_aim("Aim_S1", (0, 0, 0))
pe = car_pos[b][0]


def cruise(u, r):
    """Speed ramps up smoothly over r, holds constant, ramps down over r (top speed 1/(1-r) of the average)."""
    u = max(0.0, min(1.0, u))
    vmax = 1.0 / (1.0 - r)
    if u > 0.5:
        return 1.0 - cruise(1.0 - u, r)
    if u < r:
        return vmax * (u / 2.0 - r / (2.0 * math.pi) * math.sin(math.pi * u / r))
    return vmax * (r / 2.0 + (u - r))


def s1(u, f):
    k = cruise(u, S1_RAMP)
    e = S1_SPAN[0] + (S1_SPAN[1] - S1_SPAN[0]) * k          # position along the v4 flight line (~40 m of travel)
    c1.location = lerp3(*S1_PATH, e)
    aim1.location = lerp3((0.0, 66.0, 0.0), (pe.x, pe.y + 14.0, pe.z + 2.0), e)
    c1.data.lens = S1_LENS[0] + (S1_LENS[1] - S1_LENS[0]) * k


for f in range(a, b + 1):
    s1((f - a) / (b - a), f)
    c1.keyframe_insert("location", frame=f)
    aim1.keyframe_insert("location", frame=f)
    c1.data.keyframe_insert("lens", frame=f)
track(c1, aim1)

def mix(a, b, t):
    return a + (b - a) * t


def polar(ang_deg, r, h):
    """Car-local point at angle ang_deg from the nose (+ = towards the left flank), r metres out, h high."""
    a = math.radians(ang_deg)
    return Vector((r * math.cos(a), r * math.sin(a), h))


def shake(f, seed, amp):
    """Camera-car vibration: a slow sway plus a faint road buzz, the same on every run."""
    t = f / FPS
    slow = noise.noise_vector(Vector((t * 0.8, seed, 0.0)))
    fast = noise.noise_vector(Vector((t * 6.0, seed + 7.3, 1.7)))
    return (slow * 0.75 + fast * 0.25) * amp


def key_cam(cam, aim, f):
    cam.keyframe_insert("location", frame=f)
    cam.data.keyframe_insert("lens", frame=f)
    if aim is not None:
        aim.keyframe_insert("location", frame=f)


# ---------------------------------------------------------------- S2  low arc round the front-left corner through the U
a, b = SH["S2"]
c2 = make_cam("Cam_S2_Arc", S2_LENS[0], parent=root)
aim2 = make_aim("Aim_S2", S2_AIM[0], parent=root)
c2.data.dof.use_dof = True
c2.data.dof.focus_object = aim_wheel                       # front wheel and headlamp sharp, the tail softens
c2.data.dof.aperture_fstop = S2_FSTOP
for f in range(a, b + 1):
    e = ease((f - a) / (b - a))
    c2.location = polar(mix(*S2_ANG, e), mix(*S2_R, e), mix(*S2_H, e))
    aim2.location = lerp3(*S2_AIM, e)
    c2.data.lens = mix(*S2_LENS, e)
    key_cam(c2, aim2, f)
track(c2, aim2)

# ---------------------------------------------------------------- S3  telephoto head-on lead-car tracking at grille height
# The camera car drives ahead of the car in its lane, backing away at the car's speed, and lets the car gain on
# it slowly so the grille, Toyota emblem and LED headlamps grow towards the lens.
a, b = SH["S3"]
c3 = make_cam("Cam_S3_Tele", S3_LENS, parent=root)
aim3 = make_aim("Aim_S3", S3_AIM, parent=root)
focus3 = make_aim("Focus_S3", (XF_CAR, 0.0, 0.66), parent=root)
c3.data.dof.use_dof = True
c3.data.dof.focus_object = focus3
c3.data.dof.aperture_fstop = S3_FSTOP
for f in range(a, b + 1):
    e = ease((f - a) / (b - a))
    c3.location = lerp3(S3_CAM0, S3_CAM1, e) + shake(f, 3.0, S3_SHAKE[0])
    aim3.location = Vector(S3_AIM) + shake(f, 13.0, S3_SHAKE[1])
    key_cam(c3, aim3, f)
track(c3, aim3)

# ---------------------------------------------------------------- S3B  NEW: side-profile rolling shot
# Camera car runs alongside on the opposite carriageway (closed-road rig), level with the flank at eye height,
# matching the car's speed; a very slow push-in and drift along the body. The whole car stays in the square.
a, b = SH["S3B"]
c3b = make_cam("Cam_S3B_Side", 30, parent=root)
aim3b = make_aim("Aim_S3B", (0.0, 0.0, 0.80), parent=root)
c3b.data.dof.use_dof = True
c3b.data.dof.focus_object = aim3b
c3b.data.dof.aperture_fstop = 4.0


def s3b(u, f):
    e = ease(u)
    c3b.location = lerp3((-0.35, 5.75, 0.95), (0.30, 5.45, 0.92), e)
    aim3b.location = lerp3((0.0, 0.0, 0.80), (0.0, 0.0, 0.78), e)


for f in range(a, b + 1):
    s3b((f - a) / (b - a), f)
    c3b.keyframe_insert("location", frame=f)
    aim3b.keyframe_insert("location", frame=f)
track(c3b, aim3b)

# ---------------------------------------------------------------- S4  rear-seat interior (v6)
# In-car camera rig, locked to the car. It eases back from between the front seats towards the second row; the
# front headrests pass the edges of the frame as foreground parallax. The car drives on as before (northbound,
# right of the yellow line); the side windows show the road world streaming past.
a, b = SH["S4"]
c4 = make_cam("Cam_S4_RearSeats", S4_LENS[0], parent=root, clip_start=0.02)
aim4 = make_aim("Aim_S4", S4_AIM[0], parent=root)
focus4 = make_aim("Focus_S4", S4_FOCUS, parent=root)
c4.data.dof.use_dof = True
c4.data.dof.focus_object = focus4
c4.data.dof.aperture_fstop = S4_FSTOP
for f in range(a, b + 1):
    e = ease((f - a) / (b - a))
    c4.location = lerp3(*S4_CAM, e) + shake(f, 4.0, S4_SHAKE[0])
    aim4.location = lerp3(*S4_AIM, e) + shake(f, 14.0, S4_SHAKE[1])
    c4.data.lens = mix(*S4_LENS, e)
    key_cam(c4, aim4, f)
track(c4, aim4)

def cabin_fill(name, loc, target, energy, f0, f1):
    """Soft area light on the headliner (car-local), aimed at target, switched on only for frames f0..f1."""
    ld = bpy.data.lights.new(name, 'AREA')
    ld.shape = 'RECTANGLE'
    ld.size, ld.size_y = 0.9, 0.5
    ld.color = (1.0, 0.96, 0.90)
    ob = bpy.data.objects.new(name, ld)
    CAMS.objects.link(ob)
    ob.parent = root
    ob.location = loc
    ob.rotation_mode = 'QUATERNION'
    ob.rotation_quaternion = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y')
    for f, en in ((f0 - 1, 0.0), (f0, energy), (f1, energy), (f1 + 1, 0.0)):
        ld.energy = en
        ld.keyframe_insert("energy", frame=f)
    for fc in fcurves_of(ld):
        for kp in fc.keyframe_points:
            kp.interpolation = 'CONSTANT'
    return ob


# soft cabin fill from the headliner above the second row's front edge, aimed at its seats; on in S4 only
cabin_fill("Fill_S4_Cabin", (-0.55, 0.0, 1.56), (-1.35, 0.0, 0.80), S4_FILL, a, b)

# ---------------------------------------------------------------- S4B  cockpit view from the second row (v7)
# Reverse angle of S4: the in-car camera sits above the centre of the second row and looks forward; it eases
# forward between the front seats, whose headrests and the driver's shoulder slide to the edges, towards the
# two-tone dashboard, the 9-inch floating screen and the steering wheel, with the bridge road, the yellow centre
# line on the left of the car's lane and the mountains ahead through the windscreen.
a, b = SH["S4B"]
c4b = make_cam("Cam_S4B_Cockpit", S4B_LENS[0], parent=root, clip_start=0.02)
aim4b = make_aim("Aim_S4B", S4B_AIM[0], parent=root)
focus4b = make_aim("Focus_S4B", S4B_FOCUS, parent=root)
c4b.data.dof.use_dof = True
c4b.data.dof.focus_object = focus4b
c4b.data.dof.aperture_fstop = S4B_FSTOP
for f in range(a, b + 1):
    e = ease((f - a) / (b - a))
    c4b.location = lerp3(*S4B_CAM, e) + shake(f, 6.0, S4_SHAKE[0])
    aim4b.location = lerp3(*S4B_AIM, e) + shake(f, 16.0, S4_SHAKE[1])
    c4b.data.lens = mix(*S4B_LENS, e)
    key_cam(c4b, aim4b, f)
track(c4b, aim4b)
cabin_fill("Fill_S4B_Dash", (0.18, 0.0, 1.58), (0.70, 0.0, 0.95), S4B_FILL, a, b)

# ---------------------------------------------------------------- S5  low rear chase, slow arc at a steady distance
# Locked to the car 7.2 m from its centre. It arcs from just right of the axis to the yellow-line side and sinks
# below the tail-lamp bar, so the lamp bar, VELOZ / CROSS lettering, the wheels and the yellow centre line read.
a, b = SH["S5"]
c5 = make_cam("Cam_S5_Chase", S5_LENS[0], parent=root)
aim5 = make_aim("Aim_S5", S5_AIM, parent=root)
c5.data.dof.use_dof = True
c5.data.dof.focus_object = aim_tail
c5.data.dof.aperture_fstop = S5_FSTOP
for f in range(a, b + 1):
    e = ease((f - a) / (b - a))
    c5.location = polar(180.0 - mix(*S5_PHI, e), S5_R, mix(*S5_H, e)) + shake(f, 5.0, S5_SHAKE[0])
    aim5.location = Vector(S5_AIM) + shake(f, 15.0, S5_SHAKE[1])
    c5.data.lens = mix(*S5_LENS, e)
    key_cam(c5, aim5, f)
track(c5, aim5)

# ---------------------------------------------------------------- S6  outro: crane up + arc out into the poster frame
# Lead shot locked to the car. It opens low and near-frontal by the left headlamp, then pulls back, arcs out to
# the front-left 3/4 and cranes up while the aim tilts up to open the sky, settling into the poster framing of
# the client's reference (car centred in the lower half, road receding to the mountains, open sky above). It
# then holds while the action ramps into slow motion.
a, b = SH["S6"]
c6 = make_cam("Cam_S6_Outro", S6_LENS1, parent=root)
aim6 = make_aim("Aim_S6", S6_AIM1, parent=root)
ANG1 = math.degrees(math.atan2(S6_CAM1[1], S6_CAM1[0]))
R1 = math.hypot(S6_CAM1[0], S6_CAM1[1])
for f in range(a, b + 1):
    v = ((f - a) / (b - a)) / S6_SETTLE
    e = ease(v)
    eh = ease((v - S6_LAG) / (1.0 - S6_LAG))
    c6.location = polar(mix(S6_ANG0, ANG1, e), mix(S6_R0, R1, e), mix(S6_H0, S6_CAM1[2], eh))
    aim6.location = Vector((mix(S6_AIM0[0], S6_AIM1[0], e), mix(S6_AIM0[1], S6_AIM1[1], e),
                            mix(S6_AIM0[2], S6_AIM1[2], eh)))
    c6.data.lens = mix(S6_LENS0, S6_LENS1, e)
    key_cam(c6, aim6, f)
track(c6, aim6)

# all cameras and aim empties are baked on every frame too: linear in-betweens so they match the car inside the shutter
for o in CAMS.objects:
    linearize(o)
    if o.type == 'CAMERA':
        linearize(o.data)

# golden-hour light for the outro only: low warm sun, warmer and brighter sky; daylight everywhere else
world = scene.world
sky_n = next(n for n in world.node_tree.nodes if n.type == 'TEX_SKY')
bg_n = next(n for n in world.node_tree.nodes if n.type == 'BACKGROUND')
sun = bpy.data.objects["Sun"]
for idb in (world.node_tree, sun, sun.data):
    idb.animation_data_clear()


def key_light(f, el_deg, to_sun_xy, energy, color, bg_strength, exposure):
    el = math.radians(el_deg)
    xy = Vector((to_sun_xy[0], to_sun_xy[1], 0.0)).normalized()
    to_sun = Vector((xy.x * math.cos(el), xy.y * math.cos(el), math.sin(el)))
    sky_n.sun_elevation = el
    sky_n.sun_rotation = math.atan2(to_sun.x, to_sun.y)
    sun.rotation_mode = 'QUATERNION'
    sun.rotation_quaternion = to_sun.to_track_quat('Z', 'Y')
    sun.data.energy = energy
    sun.data.color = color
    bg_n.inputs['Strength'].default_value = bg_strength
    scene.view_settings.exposure = exposure
    sky_n.keyframe_insert("sun_elevation", frame=f)
    sky_n.keyframe_insert("sun_rotation", frame=f)
    bg_n.inputs['Strength'].keyframe_insert("default_value", frame=f)
    sun.keyframe_insert("rotation_quaternion", frame=f)
    sun.data.keyframe_insert("energy", frame=f)
    sun.data.keyframe_insert("color", frame=f)
    scene.keyframe_insert(data_path="view_settings.exposure", frame=f)


key_light(a - 1, 27.0, (-0.93, -0.37), 3.4, (1.0, 0.90, 0.76), 0.14, 0.0)        # daylight (same as 01_env)
key_light(a, GOLD_EL, GOLD_XY, GOLD_ENERGY, GOLD_COLOR, GOLD_BG, GOLD_EXPO)          # golden hour
for idb in (world.node_tree, sun, sun.data):
    hold_all = fcurves_of(idb)
    for fc in hold_all:
        for kp in fc.keyframe_points:
            kp.interpolation = 'CONSTANT'


# warm white balance for the outro only
vs = scene.view_settings
vs.use_white_balance = True
for f, temp in ((a - 1, 6500.0), (a, GOLD_WB)):
    vs.white_balance_temperature = temp
    scene.keyframe_insert(data_path="view_settings.white_balance_temperature", frame=f)

# outro only: lower the mountain range to a distant band like the client's poster (Nui Cam is ~8 km away in reality)
for o in bpy.data.objects:
    if o.name.startswith(("Mtn_", "Hill_")):
        o.animation_data_clear()
        for f, sz in ((a - 1, 1.0), (a, S6_MTN_SCALE)):
            o.scale = (1.0, 1.0, sz)
            o.keyframe_insert("scale", index=2, frame=f)
        for fc in fcurves_of(o):
            for kp in fc.keyframe_points:
                kp.interpolation = 'CONSTANT'

# clean sky for the end card: no clouds in the last shot
if clouds:
    for f, hide in ((a - 1, False), (a, True)):
        clouds.hide_render = hide
        clouds.hide_viewport = hide
        clouds.keyframe_insert("hide_render", frame=f)
        clouds.keyframe_insert("hide_viewport", frame=f)

# ---------------------------------------------------------------- camera cuts
for mk in list(scene.timeline_markers):
    scene.timeline_markers.remove(mk)
cams = [c1, c2, c3, c3b, c4, c4b, c5, c6]
for (_, name, f0, f1), cam in zip(SHOTS, cams):
    mk = scene.timeline_markers.new(name, frame=f0)
    mk.camera = cam
scene.camera = c1

# ---------------------------------------------------------------- render settings
r = scene.render
r.resolution_x, r.resolution_y = 1920, 1080
r.resolution_percentage = 100
r.fps = FPS
scene.frame_start, scene.frame_end = 1, NF
r.use_motion_blur = True
r.motion_blur_position = 'START'
scene.eevee.motion_blur_steps = 1
scene.eevee.use_raytracing = True
scene.eevee.taa_render_samples = 24
# stronger shutter in the rolling shot: streaked road and spinning wheels, car body stays sharp
try:
    # v5: also a longer shutter in the low rear chase (S5) for streaked road and lamp posts
    for f, v in ((SH["S3"][1], 0.35), (SH["S3B"][0], 0.55), (SH["S3B"][1], 0.55), (SH["S4"][0], 0.35),
                 (SH["S4B"][1], 0.35), (SH["S5"][0], 0.50), (SH["S5"][1], 0.50), (SH["S6"][0], 0.35)):
        r.motion_blur_shutter = v
        scene.keyframe_insert(data_path="render.motion_blur_shutter", frame=f)
    for fc in fcurves_of(scene):
        for kp in fc.keyframe_points:
            kp.interpolation = 'CONSTANT'
except Exception as ex:
    r.motion_blur_shutter = 0.35
    print("shutter not animatable:", ex)

r.use_stamp = False          # clean master; labels and the 1:1 guide are added on the review copy
OUT_DIR = os.path.join(os.path.dirname(HERE), "render")
os.makedirs(OUT_DIR, exist_ok=True)
r.image_settings.media_type = 'VIDEO'
r.image_settings.file_format = 'FFMPEG'
r.ffmpeg.format = 'MPEG4'
r.ffmpeg.codec = 'H264'
r.ffmpeg.constant_rate_factor = 'HIGH'
r.ffmpeg.ffmpeg_preset = 'GOOD'
r.ffmpeg.gopsize = 12
r.ffmpeg.audio_codec = 'NONE'
r.filepath = os.path.join(OUT_DIR, "veloz_tri_ton_previz_16x9_v7_")
scene.frame_set(1)
print("anim v7 done; shots:", [(k, a, b) for k, _, a, b in SHOTS], "NF", NF)
