# #5-post-production — Rau câu (ghi chú bàn giao, 2026-11-24)

## Repo watermarks-remover (guillaumemeyer)
- Đã clone vào scratchpad và đọc SKILL.md, README, install script, hooks, clean_video.py.
- Repo này chỉ xóa watermark ẨN: metadata C2PA/EXIF, Unicode ẩn, watermark thống kê trong văn bản, SynthID/TrustMark ở mức pixel (backend GPU tùy chọn). Nó KHÔNG xóa logo nhìn thấy như dấu ✦.
- Cần Python 3.10+ (máy không có), có thể thêm Docker. Không cần API key cho phần lõi, chạy service local 127.0.0.1:8765. Backend pixel tùy chọn cần GPU/torch và HF_TOKEN.
- Script cài không làm gì lạ: chỉ chép skill vào ~/.claude/skills. Nếu cài dạng plugin thì có hook PostToolUse chạy Python mỗi lần ghi file.
- => Không dùng được cho việc này. Dấu ✦ được xóa bằng script node + ffmpeg tự viết.

## Xóa ✦ (cách mới, đang chờ người dùng duyệt)
- Dấu ✦ do Seedance vẽ vào cảnh (không phải lớp phủ cố định): mỗi shot lệch vị trí và độ đậm. S08 bị khúc xạ qua ly, S09 nằm trên mặt bàn ở khoảng (1801,957), S10 có viền đôi.
- Cách làm: mặt nạ hình sao 4 cánh khớp theo từng shot. Vá bằng nền cạnh bên trong cùng frame, bù màu theo mép và làm mượt theo thời gian. S04/S06 vá dọc theo thanh sáng. S08 và S10 lấp mịn từ mép.
- Kết quả so 100%: sạch hơn rõ ở S03/S05/S07 (bản cũ nhòe gạch), S10, S04/S06 (bản cũ lõm hình sao; bản mới còn một u nhỏ trên mép thanh sáng). Ngang bản cũ ở S01/S02/S09. S08 cả hai bản đều còn mảng mờ.
- Độ động trong vùng vá ≈ độ động của chính vùng nền được lấy để vá (+~0,1 mức sáng/frame), nên không đứng yên.
- Ảnh so sánh: Rau_cau/06_render/post_production_v001/so_sanh_xoa_dau_flow_S01-S05_goc-cu-moi.png và ..._S06-S10_...png (mỗi shot: đầu|giữa|cuối, mỗi ô gốc|cũ|mới).

## Outro logo (đang chờ duyệt)
- Logo tách nền xanh, giữ bóng mềm, bỏ dấu ✦ trong file logo. Chữ đen "halo club" cũ được xóa (lấp theo màu nền lân cận, không đụng nhân vật). Logo đặt giữa phía trên, khối chữ 281×208 px tại (819,10). Đây là cỡ lớn nhất không đè nhân vật (chỏm lông Bò ở y≈227).
- Ảnh duyệt: post_production_v001/xem_duyet_outro_logo_f431.png

## Cập nhật 2026-11-24 (sau góp ý của người dùng)
- Người dùng: "chữ nhỏ… dàn hàng ngang rồi cho chữ bự ra", "trên Flow đã có chữ bố cục hàng ngang, lên Flow lấy", "các chữ phải nhảy theo nhịp nhạc".
- Logo một hàng lấy từ Flow, project "Nov 21 - 10:40" (a9396094…): ảnh nhóm 16:9 có 5 con, 1376×768, sha256 9de262c2…. Tách thành 8 lớp chữ. O và U được vá chỗ khuyết bằng nửa đối xứng lật gương.
- Logo đứng yên ở x 442–1495, y 38–236, rộng 1053 px. Chữ nhảy theo nhạc 150 BPM: 7 chữ H‑A‑L‑O‑C‑L‑U nhảy lần lượt mỗi 0,2s (0–1,2s), cả 8 chữ nhảy ở 1,4s, nảy nhỏ ở 1,8s và 2,2s.
- Clip duyệt: post_production_v001/xem_duyet_outro_logo_ngang_nhay_3s.mp4. Frame đứng yên: xem_duyet_outro_logo_ngang_f462.png. **Chờ người dùng duyệt.**
- Lưu ý của phiên mẹ đã áp dụng: đọc/ghi theo bt709. Tiếng dựng lại từ nguồn (tiếng gốc + nhạc outro từ 16,4583s, đúng công thức của outro169, sai số −40 dB), không còn lỗ 41,7ms, đo được −14,2 LUFS.
- Việc của #1-script: đã xóa ✦ ở 2 clip trong Halo_Cub/Outro → outro_16x9_06c386b3_xoa_dau_flow.mp4 và outro_9x16_db2360c8_xoa_dau_flow.mp4, kèm so_sanh_xoa_dau_flow_outro_truoc-sau.png. Đã báo #1.

- Người dùng yêu cầu thêm (qua #1): xóa cả ngôi sao đặc chạy theo tay chó ở outro 16:9. Đã làm xong → **Halo_Cub/Outro/outro_16x9_06c386b3_xoa_dau_flow_v2.mp4** (v1 vẫn giữ), kèm so_sanh_xoa_dau_flow_outro16x9_v2_truoc-sau.png. Đã soát đủ 72 frame cho cả 16:9 v2 và 9:16: 0 điểm trắng sót. Tin báo #1 chưa xác nhận đã nhận (2026-11-24 ~20:20).

## XONG (2026-11-24 ~20:45)
- Người dùng chọn "Theo design system". Chữ nhảy: nhún 110 ms → lên 16–20% → rơi 500 ms bounce.out, cất cánh đúng nốt nhạc, bóng nằm yên. Logo 1007×190 px.
- Bản cuối: Rau_cau/06_render/post_production_v001/rau_cau_post_v001_1080p24.mp4 (467 frame, bt709, −14,0 LUFS). Đã ghi khối khóa vào PROJECT_INDEX (mục 2, sau #6_render).
- Phát hiện khi QA: đường giải mã mặc định của ffmpeg làm tối ảnh khoảng 1 mức. Đã render lại mọi thứ với accurate_rnd. 2 clip Outro (16x9 v2, 9x16) đã được **ghi đè đúng tên** bằng bản sửa lệch màu, giờ lệch < 0,1 mức so với gốc.

## File trung gian (scratchpad, chưa vào dự án)
- render/phan_chinh_xoa_sao_f001-395_v2.mkv (ffv1), render/outro_logo_moi_72f.mkv (ffv1)
- Tiếng: lấy nguyên AAC của _outro169.mp4 (đã đo −14,0 LUFS).
