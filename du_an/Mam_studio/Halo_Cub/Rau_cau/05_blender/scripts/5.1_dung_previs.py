# -*- coding: utf-8 -*-
"""
#5_blender > 5.1_blockout_previs — Halo_Cub / Tập 1 Rau_cau
Dựng previs nháp v001 theo storyboard v2 của #3 (bám 1.2 v5 + 1.3).

Chạy trong: 05_blender/5.1_previs_rau_cau_v001.blend
(bản sao của 03_moi_truong/storyboard/storyboard_rau_cau.blend, lưu ngày 2026-11-17)

Script chạy lại được: mỗi lần chạy xóa collection COL_5.1_PREVIS và marker cũ rồi dựng lại.
Không đụng vào hình học set 3.1, chỉ đổi cờ ẩn/hiện của vài collection.
"""
import bpy
import math

S = bpy.context.scene
F_START, F_END = 1, 395           # phần 3D theo 1.2 v5 (end card f396–431 thuộc #6)
RES = (1280, 720)                 # độ phân giải previs nháp, 16:9 (bản xuất cuối do 6.1 quyết)

# ---------------------------------------------------------------- dữ liệu khóa
# (shot, f_in, f_out, camera storyboard nguồn) — 1.2 v5
SHOTS = [
    ("S01", 1, 51, "CAM_SB_S01"),
    ("S02", 52, 86, "CAM_SB_S02"),
    ("S03", 87, 109, "CAM_SB_S03"),
    ("S04", 110, 169, "CAM_SB_S04"),
    ("S05", 170, 206, "CAM_SB_S05"),
    ("S06", 207, 230, "CAM_SB_S06"),
    ("S07", 231, 260, "CAM_SB_S07"),
    ("S08", 261, 286, "CAM_SB_S08"),
    ("S09", 287, 331, "CAM_SB_S09"),
    ("S10", 332, 395, "CAM_SB_S10"),
]
# nhịp hài — 1.2 v5
BEATS = [(1, "Setup"), (87, "Build"), (231, "Punch1"), (287, "Lặng"), (361, "Punch2")]
# thoại — 1.3 (mã, người nói, câu, f_in, f_out)
LINES = [
    ("L01", "Bò", "Duma…", 1, 15),
    ("L02", "Bò", "Biết làm rau câu luôn.", 16, 49),
    ("L03", "Vịt", "Khi dễ tao mạy.", 53, 80),
    ("L04", "Bò", "Làm nhiều dữ he.", 88, 106),
    ("L05", "Vịt", "Ừ.", 113, 124),
    ("L06", "Vịt", "Bác sĩ kêu tao…", 129, 143),
    ("L07", "Vịt", "…phải ăn rau nhiều vô.", 145, 168),
    ("L08", "Vịt(OS)", "Rau gì cũng được.", 184, 206),
    ("L09", "Vịt", "Phải ăn nhiều vô.", 209, 228),
    ("L10", "Bò", "Cái mày chọn rau câu?", 237, 260),
    ("L11", "Vịt", "Uhuh.", 268, 280),
    ("L12", "Bò", "Lát cho miếng nha.", 365, 383),
    ("L13", "Vịt(OS)", "Ok.", 384, 395),
]

# ---------------------------------------------------------------- tiện ích
def facing(deg):
    """Hướng mặt theo quy ước SB_PANELS của #3: 0 = nhìn về +X. Hình nộm có mặt trước là +Y cục bộ."""
    return math.radians(deg - 90.0)


def fcurves_of(id_):
    ad = id_.animation_data
    if not ad or not ad.action:
        return []
    act = ad.action
    if hasattr(act, "layers") and len(act.layers):          # Blender 4.4+ (action có layer/slot)
        out = []
        for layer in act.layers:
            for strip in layer.strips:
                cb = strip.channelbag(ad.action_slot)
                if cb:
                    out.extend(cb.fcurves)
        return out
    return list(act.fcurves)


def set_interp(id_, data_path, interp, index=None):
    for fc in fcurves_of(id_):
        if fc.data_path == data_path and (index is None or fc.array_index == index):
            for kp in fc.keyframe_points:
                kp.interpolation = interp


def key_loc(o, f, xyz=None, idx=-1):
    if xyz is not None:
        o.location = xyz
    o.keyframe_insert("location", index=idx, frame=f)


def key_rot(o, f, rx_deg=None, face_deg=None):
    if rx_deg is not None:
        o.rotation_euler[0] = math.radians(rx_deg)
    if face_deg is not None:
        o.rotation_euler[2] = facing(face_deg)
    o.keyframe_insert("rotation_euler", frame=f)


def key_vis(o, visible_ranges):
    """visible_ranges: list (f_in, f_out). Ngoài khoảng thì ẩn cả render lẫn viewport."""
    frames = {F_START}
    for a, b in visible_ranges:
        frames.update({a, b + 1})
    for f in sorted(frames):
        vis = any(a <= f <= b for a, b in visible_ranges)
        o.hide_render = not vis
        o.hide_viewport = not vis
        o.keyframe_insert("hide_render", frame=f)
        o.keyframe_insert("hide_viewport", frame=f)
    set_interp(o, "hide_render", "CONSTANT")
    set_interp(o, "hide_viewport", "CONSTANT")


def get_or_new_col(name, parent):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if c.name not in [ch.name for ch in parent.children]:
        parent.children.link(c)
    return c


def find_lc(lc, name):
    if lc.name == name:
        return lc
    for ch in lc.children:
        r = find_lc(ch, name)
        if r:
            return r
    return None


# ---------------------------------------------------------------- dọn bản cũ
old = bpy.data.collections.get("COL_5.1_PREVIS")
if old:
    for c in list(old.children_recursive) + [old]:
        for o in list(c.objects):
            bpy.data.objects.remove(o, do_unlink=True)
    for c in list(old.children_recursive):
        bpy.data.collections.remove(c)
    bpy.data.collections.remove(old)
S.timeline_markers.clear()

# ---------------------------------------------------------------- collection
root = get_or_new_col("COL_5.1_PREVIS", S.collection)
col_cam = get_or_new_col("COL_5.1_PV_CAM", root)
col_nv = get_or_new_col("COL_5.1_PV_NHANVAT", root)

# Hình nộm và camera storyboard của #3 giữ nguyên để đối chiếu, nhưng loại khỏi view layer
lc = find_lc(bpy.context.view_layer.layer_collection, "COL_STORYBOARD")
if lc:
    lc.exclude = True
# Dấu sàn chỗ đứng: thấy trong viewport, không ra render
bpy.data.collections["COL_MARK_DanDung"].hide_render = True
# Hai trạng thái rau câu: bật cả hai collection, ẩn/hiện bằng keyframe từng object
for cn in ("COL_RC_TrangThai_S01", "COL_RC_TrangThai_TuS02"):
    c = bpy.data.collections[cn]
    c.hide_render = False
    c.hide_viewport = False

# ---------------------------------------------------------------- camera + marker
cams = {}
for sid, fa, fb, src in SHOTS:
    s_obj = bpy.data.objects[src]
    cam = s_obj.copy()
    cam.data = s_obj.data.copy()
    cam.name = cam.data.name = "CAM_PV_" + sid
    cam.animation_data_clear()
    col_cam.objects.link(cam)
    cams[sid] = cam


def beat_at(f):
    b = BEATS[0][1]
    for fb_, name in BEATS:
        if f >= fb_:
            b = name
    return b


def shot_at(f):
    for sid, fa, fb, _ in SHOTS:
        if fa <= f <= fb:
            return sid
    return SHOTS[-1][0]


def line_at(f):
    for code, who, txt, fa, fb in LINES:
        if fa <= f <= fb:
            return who, txt
    return None


def label(f):
    """Tên marker = chữ in lên hình (stamp 'Marker' lấy marker gần nhất phía trước)."""
    ln = line_at(f)
    head = f"{shot_at(f)} {beat_at(f)}"
    if not ln:
        return head + " | -"
    who, txt = ln
    name = f"{head} | {who}: {txt}"
    while len(name.encode("utf-8")) > 63:          # giới hạn tên marker 63 byte
        txt = txt[:-1]
        name = f"{head} | {who}: {txt}…"
    return name


marker_frames = {fa for _, fa, _, _ in SHOTS}
marker_frames |= {fb_ for fb_, _ in BEATS}
for _, _, _, fa, fb in LINES:
    marker_frames |= {fa, fb + 1}
marker_frames = sorted(f for f in marker_frames if F_START <= f <= F_END)
shot_start = {fa: sid for sid, fa, _, _ in SHOTS}
for f in marker_frames:
    m = S.timeline_markers.new(label(f), frame=f)
    if f in shot_start:
        m.camera = cams[shot_start[f]]
S.camera = cams["S01"]

# ---------------------------------------------------------------- hình nộm
def dup_dummy(src, name):
    o = bpy.data.objects[src].copy()
    o.name = name
    o.animation_data_clear()
    o.hide_render = False
    o.hide_viewport = False
    col_nv.objects.link(o)
    return o


bo_dung = dup_dummy("SB_BO_DUNG", "PV_BO_DUNG")      # Bò đứng, cao ~1.7 m (tạm, chờ #2)
vit_dung = dup_dummy("SB_VIT_DUNG", "PV_VIT_DUNG")   # Vịt đứng trên ghế đẩu, cao ~0.9 m (tạm)
bo_ngoi = dup_dummy("SB_BO_NGOI", "PV_BO_NGOI")
vit_ngoi = dup_dummy("SB_VIT_NGOI", "PV_VIT_NGOI")
for o in (bo_dung, vit_dung, bo_ngoi, vit_ngoi):
    o.rotation_euler = (0.0, 0.0, o.rotation_euler[2])

# S01–S02 đứng, từ S03 ngồi (1.2 v5)
key_vis(bo_dung, [(1, 86)])
key_vis(vit_dung, [(1, 86)])
key_vis(bo_ngoi, [(87, 395)])
key_vis(vit_ngoi, [(87, 395)])

# Vịt đứng trên ghế đẩu sau bàn, S01–S02 (SB_PANELS)
vit_dung.location = (0.95, 3.97, 0.69)
key_rot(vit_dung, 1, rx_deg=0, face_deg=180)

# S01: Bò đi vòng ra sau lưng Vịt. Đường đi lấy từ MARK_Bo_Duong_Di_S01 (set 3.1),
# điểm cuối theo vị trí storyboard S01 (1.5, 3.25), hướng 170.
walk = [  # (frame, x, y, hướng mặt)
    (1, 2.30, 2.50, 110),
    (19, 1.90, 3.60, 122),
    (30, 1.55, 4.15, 250),
    (39, 1.35, 3.60, 293),
    (45, 1.50, 3.25, 293),
]
for f, x, y, a in walk:
    key_loc(bo_dung, f, (x, y, 0.0))
    key_rot(bo_dung, f, rx_deg=0, face_deg=a)
key_loc(bo_dung, 51, (1.50, 3.25, 0.0))
key_rot(bo_dung, 51, rx_deg=0, face_deg=170)
set_interp(bo_dung, "location", "LINEAR", 0)
set_interp(bo_dung, "location", "LINEAR", 1)
# nhún bước chân (z) trong lúc đi
for f in range(1, 46, 3):
    bo_dung.location[2] = 0.025 if (f // 3) % 2 else 0.0
    bo_dung.keyframe_insert("location", index=2, frame=f)
bo_dung.location[2] = 0.0
bo_dung.keyframe_insert("location", index=2, frame=46)
# S02: Bò đứng (1.4, 3.5), hướng 150 (cắt cảnh nên đổi vị trí ngay f52)
key_loc(bo_dung, 52, (1.40, 3.50, 0.0))
key_rot(bo_dung, 52, rx_deg=0, face_deg=150)

# Từ S03: ngồi đối diện qua bàn (SB_PANELS)
bo_ngoi.location = (-0.33, 3.95, 0.69)
vit_ngoi.location = (0.95, 3.97, 0.69)
key_rot(vit_ngoi, 87, rx_deg=0, face_deg=180)
key_rot(bo_ngoi, 87, rx_deg=0, face_deg=0)

# S08 và S10 "cúi" (cột Khung): đã thể hiện bằng camera chúc xuống của storyboard #3
# (CAM_SB_S08, CAM_SB_S10), nên hình nộm không cúi thêm. Che mỏ (S08), mỉm cười (S10): chờ rig, làm ở 5.2.

# S09 "Bò mắt lờ đờ, gật gù": hai lần gật
key_rot(bo_ngoi, 287, rx_deg=0, face_deg=0)
for f, rx in ((296, -10), (305, 0), (314, -10), (323, 0)):
    key_rot(bo_ngoi, f, rx_deg=rx, face_deg=0)
key_rot(bo_ngoi, 331, rx_deg=0, face_deg=0)

# ---------------------------------------------------------------- rau câu (S02)
# S02 "Vịt nhấc khuôn, rau câu ra đĩa": khuôn úp nhấc lên, đặt sang chỗ khuôn đã nhấc
khuon_up = bpy.data.objects["SM_RC_Khuon_Up_Tren_Dia"]
khuon_nhac = bpy.data.objects["SM_RC_Khuon_Da_Nhac"]
khoi = bpy.data.objects["SM_RC_Khoi_RauCau"]
for o in (khuon_up, khuon_nhac, khoi):
    o.animation_data_clear()
base = (0.55, 4.00, 0.988)
dest = (0.55, 4.45, 0.956)
key_loc(khuon_up, 1, base)
key_loc(khuon_up, 56, base)
key_loc(khuon_up, 64, (base[0], base[1], base[2] + 0.22))
key_loc(khuon_up, 72, (dest[0], dest[1], dest[2] + 0.22))
key_loc(khuon_up, 76, dest)
key_vis(khuon_up, [(1, 76)])
key_vis(khuon_nhac, [(77, 395)])
key_vis(khoi, [(1, 395)])           # khối nằm dưới khuôn từ đầu, lộ ra khi khuôn nhấc

# ---------------------------------------------------------------- render nháp
S.frame_start, S.frame_end = F_START, F_END
S.frame_current = F_START
S.render.fps, S.render.fps_base = 24, 1.0
S.render.resolution_x, S.render.resolution_y = RES
S.render.resolution_percentage = 100
try:
    S.render.engine = "BLENDER_EEVEE"
except TypeError:
    pass
if hasattr(S, "eevee"):
    S.eevee.taa_render_samples = 16
# Set chưa có đèn (chờ 3.2/5.3): AgX làm ảnh previs bạc màu, dùng Standard cho dễ đọc khối
try:
    S.view_settings.view_transform = "Standard"
except TypeError:
    pass
S.render.image_settings.file_format = "PNG"
S.render.image_settings.color_mode = "RGB"
S.render.filepath = "//5.1_previs_render/frames/pv_"
r = S.render
r.use_stamp = True
for p in ("date", "time", "render_time", "filename", "scene", "memory", "hostname",
          "lens", "camera", "frame_range", "sequencer_strip"):
    setattr(r, "use_stamp_" + p, False)
r.use_stamp_frame = True
r.use_stamp_marker = True
r.use_stamp_note = True
r.use_stamp_labels = False
r.stamp_note_text = "PREVIS 5.1 v001 - hinh nom, chua co tieng"
r.stamp_font_size = 18
r.stamp_background = (0, 0, 0, 0.6)

bpy.ops.wm.save_mainfile()
print("OK previs v001:", len(marker_frames), "marker,", len(cams), "camera")
