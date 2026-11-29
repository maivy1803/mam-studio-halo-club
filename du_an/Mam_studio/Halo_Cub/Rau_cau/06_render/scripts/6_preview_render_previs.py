# 6_preview_render_previs.py  (#6_render, ban xem thu)
# Render file previs cua #5 o chat luong thap, KHONG luu file .blend.
# Chay nen:
#   blender.exe -b "<...>/05_blender/5.1_previs_rau_cau_v001.blend" \
#       --python "<...>/06_render/scripts/6_preview_render_previs.py" -a -- "<thu muc ra>/pv6_" [samples]
# Chi doi thiet lap trong bo nho cua phien nen: duong dan ra, so mau, nhan in tren hinh.
# Giu nguyen cua #5: camera theo marker, f1-395, 24 fps, 1280x720, EEVEE.
import sys

import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if not argv:
    raise SystemExit("Thieu duong dan ra: ... -- <prefix> [samples]")
out_prefix = argv[0]
samples = int(argv[1]) if len(argv) > 1 else 4

s = bpy.context.scene
r = s.render

r.filepath = out_prefix
r.resolution_x, r.resolution_y, r.resolution_percentage = 1280, 720, 100
try:
    s.eevee.taa_render_samples = samples
except Exception as e:  # ten thuoc tinh co the doi theo ban Blender
    print("[6_preview] khong dat duoc so mau EEVEE:", e)

# Anh JPEG de nhe dia; neu ban Blender khong nhan thi giu dinh dang hien co.
fmt_ids = [i.identifier for i in r.image_settings.bl_rna.properties["file_format"].enum_items]
if "JPEG" in fmt_ids:
    try:
        r.image_settings.file_format = "JPEG"
        r.image_settings.quality = 85
    except Exception as e:
        print("[6_preview] giu dinh dang cu:", e)

r.use_stamp = True
r.use_stamp_note = True
r.stamp_note_text = "PREVIEW #6 v001 - hinh nom 5.1 + giong 4.1"

print("[6_preview] engine=%s res=%dx%d fps=%s f%d-%d fmt=%s out=%s" % (
    r.engine, r.resolution_x, r.resolution_y, r.fps, s.frame_start, s.frame_end,
    r.image_settings.file_format, r.filepath))
