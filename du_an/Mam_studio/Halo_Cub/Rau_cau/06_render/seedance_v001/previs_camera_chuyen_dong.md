# Số liệu camera và chuyển động đọc từ previs v001 của #5

> Đọc trực tiếp từ `05_blender/5.1_previs_rau_cau_v001.blend` qua Blender (2026-11-17), không sửa file.
> Previs v001 đã khóa ở 5.1. Camera là camera storyboard, **chưa phải camera chính thức 3.3**.
> Hệ trục: 1 unit = 1 m. Yaw 0° = máy nhìn về +X. Pitch âm = máy chúc xuống. Toạ độ màn hình: x 0 = mép trái, 1 = mép phải; y 0 = mép trên, 1 = mép dưới.

## Camera từng shot

Tất cả 10 camera **đứng yên** (không có keyframe), không bật DOF.

| Shot | Frame | Lens | Góc ngang | Cao máy | Pitch | Yaw | Vị trí máy (x, y, z) | Nhân vật trong khung và khoảng cách tới máy |
|---|---|---|---|---|---|---|---|---|
| S01 | f1–51 | 28 mm | 65.5° | 1.55 m | −9.4° | −0.4° | (−1.45, 3.62, 1.55) | Vịt đứng trên ghế đẩu, đầu ở (0.38, 0.40), cách 2.38 m, quay mặt về máy. Bò đi phía sau Vịt, cách 2.9–3.9 m |
| S02 | f52–86 | 35 mm | 54.4° | 1.45 m | −4.4° | 16.6° | (−0.70, 3.20, 1.45) | Vịt bên trái khung, đầu ở (0.34, 0.47), cách 1.78 m. Bò bên phải khung, đầu ở (0.62, 0.37), cách 2.05 m |
| S03 | f87–109 | 40 mm | 48.5° | 1.42 m | 0° | 166.6° | (0.72, 3.70, 1.42) | Bò ngồi, đầu giữa khung (0.51, 0.56), cách 1.06 m. Vịt ở sau máy (ngoài khung) |
| S04 | f110–169 | 45 mm | 43.6° | 1.20 m | −3.4° | 11.6° | (−0.12, 3.75, 1.20) | Vịt ngồi, giữa khung theo chiều ngang (x 0.50), cách 1.09 m. Bò ở sau máy (ngoài khung) |
| S05 | f170–206 | 40 mm | 48.5° | 1.42 m | 0° | 166.6° | (0.72, 3.70, 1.42) | Giống hệt S03 |
| S06 | f207–230 | 45 mm | 43.6° | 1.20 m | −3.4° | 11.6° | (−0.12, 3.75, 1.20) | Giống hệt S04 |
| S07 | f231–260 | 40 mm | 48.5° | 1.42 m | 0° | 166.6° | (0.72, 3.70, 1.42) | Giống hệt S03 |
| S08 | f261–286 | 45 mm | 43.6° | 1.30 m | −12.9° | 11.8° | (−0.10, 3.75, 1.30) | Vịt ngồi, giữa khung (x 0.50), cách 1.10 m. Máy chúc xuống. Bò ngoài khung |
| S09 | f287–331 | 32 mm | 58.7° | 1.18 m | +4.0° | −172.2° | (1.35, 4.18, 1.18) | Qua vai Vịt: Vịt ở tiền cảnh góc dưới trái, cách 0.51 m. Bò giữa khung (0.50, 0.41), cách 1.68 m |
| S10 | f332–395 | 42 mm | 46.4° | 1.50 m | −7.4° | 167.6° | (0.72, 3.72, 1.50) | Bò ngồi, đầu giữa khung (0.51, 0.45), cách 1.06 m. Máy chúc xuống. Vịt ngoài khung |

## Vị trí nhân vật

- S01–S02 đứng (`PV_*_DUNG`, hiện f1–86). Từ S03 ngồi (`PV_*_NGOI`, hiện f87–395).
- Vịt: (0.95, 3.97, 0.69), không di chuyển trong cả tập.
- Bò ngồi: (−0.33, 3.95, 0.69), không di chuyển.
- Bò đứng ở S02: (1.4, 3.5), không di chuyển trong shot.

## Chuyển động có keyframe

**S01 — Bò đi vòng ra sau lưng Vịt** (toạ độ màn hình của đầu Bò, khoảng cách tới máy):

| Frame | Màn hình x | Cách máy | Ghi chú |
|---|---|---|---|
| f1 | 0.71 | 3.86 m | Bắt đầu ở bên phải khung, xa máy |
| f11 | 0.59 | 3.52 m | Đi về phía trái khung, tiến gần hơn |
| f21 | 0.46 | 3.23 m | |
| f31 | 0.39 | 2.99 m | Ở ngay sau lưng Vịt (Vịt ở x 0.38, cách máy 2.38 m) |
| f41 | 0.56 | 2.90 m | Vòng ngược lại về bên phải |
| f46 | 0.62 | 3.02 m | Dừng ở (1.5, 3.25): phía sau, bên phải Vịt trên khung |
| f51 | 0.59 | 2.88 m | Đã đứng yên, xoay người về hướng máy |

**S02 — khuôn rau câu:** f52–56 khuôn úp trên đĩa, ở góc dưới trái khung (0.23, 0.92). f56–64 nhấc thẳng lên 22 cm. f64–76 đưa sang trái ra khỏi khung và đặt xuống. Từ f77 khuôn đã nhấc nằm ngoài mép trái khung, khối rau câu lộ ra trên đĩa.

**S09 — Bò gật gù:** hai lần cúi đầu, mỗi lần gập tới khoảng 10° rồi trở lại. Lần 1 f287–305, lần 2 f305–323 (mỗi lần 18 frame = 0.75 s). Đứng yên f323–331.

**Các shot còn lại (S03–S08, S10):** hình nộm đứng yên. Previs chưa diễn: Vịt cười, Bò nheo mắt, Bò mắt tròn sững sờ, Vịt lấy cánh che mỏ, mắt lờ đờ, Bò mỉm cười, tay Vịt nhấc khuôn, khẩu hình.
