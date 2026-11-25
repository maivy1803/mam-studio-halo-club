"""Step 3: canal-side trees, sugar palms (thot not), tree lines, farmhouses with blue roofs."""
import bpy, math, random, importlib, sys, os
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else r"E:\MikeVee\Freelancer\Toyota\Toyota Veloz Cross\previz\scripts"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import lib
importlib.reload(lib)
from lib import *

PROPS = clear_coll("PROPS")
random.seed(7)

m_leaf = simple_mat("Leaf", (0.060, 0.19, 0.035), rough=0.9, haze=1)
m_leaf2 = simple_mat("LeafLight", (0.11, 0.27, 0.05), rough=0.9, haze=1)
m_palm = simple_mat("PalmLeaf", (0.045, 0.15, 0.04), rough=0.85, haze=1)
m_trunk = simple_mat("Trunk", (0.17, 0.12, 0.08), rough=0.9, haze=1)
m_wall = simple_mat("HouseWall", (0.78, 0.72, 0.60), rough=0.8, haze=1)
m_roof = simple_mat("RoofBlue", (0.07, 0.30, 0.72), rough=0.35, metal=0.5, haze=1)
m_roof2 = simple_mat("RoofRed", (0.55, 0.16, 0.10), rough=0.6, haze=1)


def on_road(x, y, pad=6.0):
    if abs(x) < RW + pad and y > -45:
        return True                                   # bridge road
    if -45 - pad < y < ARM_TOP + 8 and abs(x) < BX + R_C + RW + pad + 4:
        r = math.hypot(abs(x) - BX, y - R_C)
        if abs(x) > BX and y < R_C and abs(r - R_C) < RW + pad + 5:
            return True                               # U curves
        if y <= RW + pad and abs(x) <= BX + 4:
            return True                               # U bottom + apron
        if y >= R_C and abs(abs(x) - (BX + R_C)) < RW + pad + 5:
            return True                               # arms
    if abs(y - ARM_TOP) < 5.5:
        return True                                   # local road
    return False


trees = MeshBuf()


def tree(x, y, s=1.0, z=0.0):
    th = random.uniform(2.5, 5.0) * s
    trees.cyl((x, y, z - 0.3), 0.28 * s, 0.18 * s, th + 0.6, 2, seg=5)
    n = random.randint(2, 3)
    for k in range(n):
        r = random.uniform(2.6, 4.6) * s
        trees.blob((x + random.uniform(-1.6, 1.6) * s, y + random.uniform(-1.6, 1.6) * s,
                    z + th + r * 0.55 + random.uniform(-0.5, 1.0)), r, mat=random.choice((0, 0, 1)),
                   seed=random.random() * 50, squash=random.uniform(0.75, 1.0), rough=0.35)


def palm(x, y):
    h = random.uniform(9.0, 14.0)
    trees.cyl((x, y, -0.3), 0.26, 0.20, h + 0.3, 2, seg=5)
    trees.blob((x, y, h + 0.6), random.uniform(2.3, 3.0), mat=3, seed=random.random() * 50,
               squash=0.8, rough=0.55, rings=5, seg=9)


# dense tree belts on both canal banks (thin them near the bridge so the deck reads clearly)
x = -1700.0
while x < 1700.0:
    x += random.uniform(5.0, 10.0)
    for y0, y1 in ((121.5, 128.5), (162.0, 178.0)):
        if random.random() < 0.85:
            y = random.uniform(y0, y1)
            if abs(x) > RW + 5 and not (y < 129 and abs(abs(x) - (BX + R_C)) < 9) and not (y > 160 and abs(x) < 60):
                tree(x, y, random.uniform(0.8, 1.35))
# extra clumps where the arms meet the canal road
for sx in (-1, 1):
    for k in range(10):
        tree(sx * (BX + R_C + random.uniform(10, 34)), random.uniform(98, 110), random.uniform(0.9, 1.3))
        tree(sx * (BX + R_C - random.uniform(10, 26)), random.uniform(100, 110), random.uniform(0.8, 1.1))

# distant tree lines along field boundaries
for (ya, xa, xb) in ((640, -1900, -200), (700, 250, 1700), (1180, -1500, 1500), (-420, -1600, -300),
                     (-520, 400, 1800), (1500, -2200, 2200)):
    x = xa
    while x < xb:
        x += random.uniform(7, 22)
        if not on_road(x, ya):
            tree(x, ya + random.uniform(-5, 5), random.uniform(0.8, 1.5))

# sugar palms scattered on the dikes, singly and in small groups
placed = 0
while placed < 95:
    x = random.uniform(-1500, 1500)
    y = random.uniform(-600, 1700)
    if on_road(x, y, 14.0) or (CANAL0 - 12 < y < CANAL1 + 20):
        continue
    for k in range(random.choice((1, 1, 2, 3))):
        palm(x + random.uniform(-6, 6), y + random.uniform(-6, 6))
    placed += 1

trees.build("Trees", [m_leaf, m_leaf2, m_trunk, m_palm], coll=PROPS, smooth_shade=True, sharp_angle=50)

# farmhouses along the canal road and the north bank
houses = MeshBuf()


def house(x, y, w, d, rot, roof_mat):
    hgt = random.uniform(2.8, 3.6)
    houses.box((x, y, hgt / 2), (w, d, hgt), 0, rot=rot)
    cr, sr = math.cos(rot), math.sin(rot)
    rh = random.uniform(1.2, 1.9)
    ov = 0.5
    loc = [(-w / 2 - ov, -d / 2 - ov, hgt), (w / 2 + ov, -d / 2 - ov, hgt), (w / 2 + ov, d / 2 + ov, hgt),
           (-w / 2 - ov, d / 2 + ov, hgt), (-w / 2 - ov, 0, hgt + rh), (w / 2 + ov, 0, hgt + rh)]
    vs = [(x + a * cr - b * sr, y + a * sr + b * cr, c) for a, b, c in loc]
    houses.add(vs, [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], roof_mat)


for k in range(26):
    x = random.uniform(-900, 900)
    if abs(x) < 26 or abs(abs(x) - (BX + R_C)) < 22:
        continue
    if random.random() < 0.55:
        house(x, random.uniform(181, 196), random.uniform(7, 12), random.uniform(5, 8),
              random.uniform(-0.1, 0.1), 1 if random.random() < 0.7 else 2)
    else:
        house(x, ARM_TOP - random.uniform(10, 13), random.uniform(7, 11), random.uniform(5, 7),
              random.uniform(-0.1, 0.1), 1 if random.random() < 0.7 else 2)
houses.build("Houses", [m_wall, m_roof, m_roof2], coll=PROPS)
print("props done; tree faces:", len(trees.f))
