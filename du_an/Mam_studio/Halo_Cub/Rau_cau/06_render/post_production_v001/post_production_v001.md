# post_production_v001 — Rau câu (#5-post-production, 2026-11-24)

## Bản cuối
`rau_cau_post_v001_1080p24.mp4`
- 1920×1080, 24 fps, 467 frame = 19,458s.
- H.264 (crf 16), tag bt709.
- Tiếng AAC 256k 48 kHz stereo, −14,0 LUFS, đỉnh −1,2 dBFS.
- f1–395: phần chính lấy từ `thu_upscale_may/rau_cau_thu_realesrgan-x4plus_1080p.mp4`, đã xóa dấu ✦ Flow ở cả 10 shot.
- f396–467: outro 3s. Ảnh nhóm 5 con và nhạc lấy từ `..._xoa_logo_outro169.mp4`. Chữ đen "halo club" đã xóa, thay bằng logo một hàng lấy từ Flow; từng chữ nhảy theo nhạc theo design system Halo Club.
- Tiếng dựng lại từ nguồn: tiếng gốc chạy đủ 17,96s, trộn nhạc `nhac_outro_3s_tu_tong_hop.wav` từ 16,4583s, rồi +0,2 dB. Công thức này giống outro169, nhưng không còn lỗ 41,7ms ở gói AAC lỗi. File: `tieng_rau_cau_dung_lai_19s458_48k.wav`.
- Ngoài vùng sửa, ảnh giống bản gốc: PSNR 46 dB, lệch màu trung bình dưới 0,1 mức.

## Xóa dấu ✦ (phần chính)
- Repo `guillaumemeyer/watermarks-remover` không dùng được: repo này chỉ xóa watermark ẩn (C2PA/EXIF, SynthID), không xóa logo nhìn thấy, và cần Python.
- Mỗi shot có một mặt nạ hình sao 4 cánh khớp theo shot. S09 và S10 đặt tay.
- Vá từng frame bằng nền cạnh bên trong cùng frame, bù màu theo mép, làm mượt theo thời gian:
  - S04/S06 vá dọc theo thanh sáng;
  - S08, S10 lấp mịn từ mép.
- Ảnh so 100% (gốc | cũ | mới, đầu/giữa/cuối shot): `so_sanh_xoa_dau_flow_S01-S05_goc-cu-moi.png`, `..._S06-S10_...png`.
- Còn sót: một u nhỏ trên mép thanh sáng ở S04/S06, mảng mịn ở S08, chấm nhỏ ở mép bàn S09 (bản cũ cũng có).

## Outro
- Logo lấy từ ảnh nhóm 16:9 trong project Flow "Nov 21 - 10:40" (`logo_ngang_flow/anh_flow_...jpg`, sha256 9de262c2…), tách thành 8 lớp chữ `chu_*.png`. O và U được vá chỗ khuyết bằng nửa đối xứng lật gương.
- Lúc đứng yên, logo nằm ở x 458–1465, y 44–233 (1007×190 px), không đè nhân vật.
- Chuyển động theo design system:
  - Mỗi cú nhảy: nhún 110 ms → lên 16–20% chiều cao chữ trong 240 ms → rơi 500 ms bounce.out.
  - Cất cánh đúng nốt nhạc 150 BPM: H‑A‑L‑O‑C‑L‑U lần lượt mỗi 0,2s, rồi cả 8 chữ ở hợp âm 1,4s.
  - Bóng không nhảy theo chữ, nhún theo chữ, khi chữ bay lên thì nhòe và nhạt dần.
- Chữ đen cũ được lấp theo màu nền lân cận từng frame. Sừng, mào, tai được giữ nguyên. Đỉnh sừng phải còn một góc cỡ 3 px, chỗ đó chữ cũ che mất viền gốc.
- Lệch design system còn lại: nền trắng của clip nhóm, chưa phải Cream `#FBF7EE`.
- `logo_chinh_thuc_tach_nen/`: logo chính thức 2 dòng đã tách nền xanh (RGBA + lớp bóng), để dùng sau.

## File phụ (bản nháp duyệt, không phải bản cuối)
`xem_duyet_outro_logo_f431.png` (logo 2 dòng), `xem_duyet_outro_logo_ngang_*` (logo một hàng, trước khi theo design system).

## Dựng lại
- Script ở `scripts/` chạy bằng node + ffmpeg, không cần Python. Dữ liệu ở `scripts/du_lieu/` (kế hoạch mặt nạ, đỉnh nhân vật outro, tham số dấu outro).
- Đọc/ghi luôn theo bt709 (biến môi trường `C709=1`) với làm tròn chính xác (`accurate_rnd+full_chroma_int`). Đường mặc định của ffmpeg làm tối ảnh khoảng 1 mức.
