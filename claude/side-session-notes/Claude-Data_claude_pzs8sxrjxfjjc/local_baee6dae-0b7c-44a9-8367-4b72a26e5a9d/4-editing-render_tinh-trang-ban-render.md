# #4-editing-render — tình trạng bản render (kiểm 2026-11-24, chưa render gì)

Gốc: `E:/MikeVee/Freelancer/Hoat hinh AI/Mam_studio/Halo_Cub/`

| Tập | Bản mới nhất | Thông số | Sẵn sàng đăng? |
|---|---|---|---|
| Rau_cau | `06_render/Rau-cau-done/Rau-cau-done.mp4` (23/11 12:18, kèm .MP3) | 1920×1080 16:9, 30 fps (nguồn 24, 466/583 khung khác nhau → nhân khung), 19,43s, H.264 Main ~10 Mbps, AAC 44,1k 155k, −14,3 LUFS, TP −1,4 dB | Chưa: outro Halo Club còn dấu ✦ (2 dấu chồng, góc phải dưới). Chờ #5 (`post_production_v001/` chưa có). Chưa có bản 9:16. |
| Uong-oi-e | `uong-oi-e-done/uong-oi-e-done.mp4` (23/11 13:15, người dùng tự xuất) | 1080×1920 9:16, 30 fps (nguồn 24, 933/1163 khác nhau), 38,78s, H.264 Main ~9,8 Mbps, AAC 44,1k 194k, −19,7 LUFS, TP −3,6 dB | Chưa: dài 38,8s (vượt 15–30s), nhỏ hơn −14 LUFS ~5,7 LU, ✦ ở outro, ô bình luận còn tên/avatar người thật, chưa có 16:9, chưa có PROJECT_INDEX. |
| Da chan | chưa có bản dựng; `06_render/thu_flow_v001/da_chan_ga_vit_thu_v001_raw.mp4` là file hỏng (35 KB, mjpeg 288×512, không tiếng) | gốc 576×1024, 13,12s (nội dung 11,05s), −22,4 LUFS | Chưa: mới xong nghiên cứu. |
| Outro (chung) | 2 clip Flow 3s: `Characters_dancing…_1080p.mp4` 1080×1920, `Characters_performing…_1080p.mp4` 1920×1080 | 24 fps, H.264 High, AAC 48k, ~−16 LUFS | Nguyên liệu, có ✦. |
| suc-vat-team | không có video, chỉ character sheet | — | — |

- **Sheet Bò chốt mới (2026-11-24):** `Mam Studio/Halo Club/charactor-refs/bo_ref_01_4_goc.jpg` (kit 1.2.2: `_Mam_Studio_Kit/tai_nguyen/nhan_vat/bo_bia/bo_bia_4_goc_2026-11-24_raw.jpg`). Mặt trắng kem, mảng xám đen quanh mắt, có bầu vú hồng; bỏ v1a mặt đen than. Mình xem nhanh: Bò trong Rau câu vẫn là kiểu v1a mặt xám đen (lệch sheet mới); Bò trong Uống ói è và outro Halo Club gần sheet mới (Uống ói è thiếu bầu vú). Có làm lại hình hay không do người dùng quyết.
- Hai bản "done" không có đoạn đen hình (blackdetect) hay đứng hình >1,5s (freezedetect); hình và tiếng cùng bắt đầu ở 0, lệch độ dài <11 ms.
- Logo Halo Club: `E:/MikeVee/Freelancer/Hoat hinh AI/Mam Studio/Halo Club/charactor-refs/halo_club_logo.jpg`.

## Đồ họa thương hiệu Halo Club (người dùng chỉ định 2026-11-24)
- Canvas: https://claude.ai/artifact/HXTLmjEhGffExJqArtYqSa ("Halo Club — Design System & Landing"); bộ nhớ `reference-halo-club-design-system.md`.
- Dùng cho tiêu đề, chữ động, end card, thumbnail, Remotion. Font Google Fonts có tiếng Việt: Baloo 2 (tiêu đề), Playpen Sans (lời nói/tiếng kêu/nhãn dán), Plus Jakarta Sans (caption, nút).
- Màu: Blue 500 `#4C93E1` (nền logo), Ink `#101533`, Cream `#FBF7EE`, Sun `#FFD84D`. Màu pastel nhân vật chỉ dùng khi nhân vật đó có mặt.
- Chuyển động: chỉ nhân vật và chữ plush được nảy (`spring.bouncy`); chữ thường trượt êm.
- Phụ đề trong clip vẫn theo khóa của tập (Rau câu: trắng, viết thường, giữa dưới) cho tới khi người dùng đổi.

## Lỗi Rau câu cần sửa khi xuất lại (phiên mẹ phân tích, 2026-11-24; chờ người dùng giao)
Nguồn: `Rau_cau/06_render/thu_upscale_may/phan_tich_outro169/tom_tat.md` + `bao_cao_chi_tiet.md` (mục TL, KT).
1. f238 (S07, đầu Punch 1) lạc frame mắt sụp/nhòe ở chỗ nối S07a/S07b, còn trong Rau-cau-done → thay bằng f239, hoặc vào S07b từ ≥4,333s của `seedance_v001/G3_canBo_S03_S05_S07/G3_t1_1.mp4`, giữ mốc tiếng f238. Không hòa trộn.
2. Rau-cau-done 24→30 fps lặp 1/5 frame, mất f395 → xuất lại 24 fps.
3. File `thu_upscale_may` thiếu tag màu (matrix trống, không colr) → ffmpeg đọc BT.601. Luôn khai bt709 khi decode/encode; chỉ sửa tag: `-c copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1`.
4. outro169 gói AAC #778 tạo lỗ 41,7 ms ở 16,576–16,618s → encode lại tiếng khi mux.
5. S01: tiếng "Duma…" từ f3, mõm Bò f10 mới mở.
6. 9:16: phải reframe từng shot (cắt giữa mất Bò f1, nửa Vịt f70, mất outro), phụ đề dời lên ~60–70% chiều cao.
Đạt: cắt cảnh lệch 0 frame so 1.2; 13/13 phụ đề đúng mốc 1.3; −14,0 LUFS, TP −1,5.

## Công cụ
- ffmpeg 9.0.2 full_build (gyan, winget): libx264, libx265, h264_nvenc, hevc_nvenc, ass/subtitles/drawtext, loudnorm/ebur128, libplacebo, zscale.
- node v24.22.1, npm 11.19.1. Không có Python.
- Remotion: **chưa cài, chưa có dự án**. Chỉ có template của skill video-shotcraft (`C:/Users/PC/.claude/skills/video-shotcraft/template`, khai báo remotion 4.0.484), chưa `npm install`.
- Script đo: scratchpad phiên #4 `probe.sh` (ffprobe + ebur128).

## Skill của #4 (phiên mẹ giao 2026-11-24, đã hiện trong danh sách)
- `editing-montage`, `cutting-rhythm`, `cut-list`: chỉ dùng phần hướng dẫn. Làm bằng ffmpeg trim/concat hoặc Remotion. Lệnh `uv run video-agent` cần Python nên không chạy được. EDL CMX3600 chỉ xuất khi người dùng hỏi. Thông số nền tảng ghi tháng 07/2026, cần kiểm lại.
- `remotion-elements`: luôn `--dry-run` trước, báo gói npm và file sẽ thêm, hỏi người dùng rồi mới `--yes`. Không `--overwrite`. Cần Remotion ≥4.0.543, mà template video-shotcraft đang là 4.0.484, nên phải tạo dự án mới hoặc nâng cấp.
- `audio-mixing-mastering`: đo loudness bằng ffmpeg; script Python không chạy được.
- Mam_Studio_Kit 1.2.0 (skill cấp user): `thay-nhan-vat-clip-goc` (phần ghép ffmpeg, 7 script trong `~/.claude/skills/thay-nhan-vat-clip-goc/scripts/`: ghép phông xanh, tỉ lệ thật, sửa khớp miệng, tìm độ trễ miệng...) và `mam-studio-quy-tac`. Tài nguyên ở `Mam_studio/_Mam_Studio_Kit/`, quy trình đầy đủ ở `quy_trinh/quy_trinh_day_du.md`. `<dự án>` = thư mục `Mam_studio`. ~~Không dùng KIE~~ → **đính chính 2026-11-24 (kit 1.2.1): người dùng bỏ luật này. KIE là dự phòng, phải báo giá credit trước khi chạy; Flow vẫn là mặc định.**
- Lưu ý từ `ffmpeg-skill` (không cài): đổi VFR sang CFR trước khi dựng; cắt bằng `-c copy` lệch keyframe; TikTok/Reels có vùng an toàn cho phụ đề.

## Da chan v2 (Bò, Gà, Vịt) — phần ghép đã sẵn sàng (2026-11-24)
- Thư mục: `Halo_Cub/Da chan/06_render/ban_nhap_bo_ga_vit_v001/`. Script `ghep_v001.sh`, kiểm hộp `kiem_hop_crop.mjs`, chi tiết và khối bàn giao ở `ghi_chu.md`.
- Đã thử trên clip gốc: hộp crop của phiên mẹ khớp, lệch ≤2 px; ra 245 khung @24 = 10,208s, bt709, tiếng 10,200s, không cần fade.
- Mức nét giả lập (phóng ×1,87 từ 720p): chỉ lanczos mờ hơn cận gốc ~20%, unsharp 0,6 ~12% (mặc định), unsharp 1,0 ~8%.
- Chờ #2 bỏ G1/G2/G3 vào `flow/` rồi đo lại hộp theo chỗ Bò/Gà đứng và ghép thật.
- Người dùng chốt unsharp 0,6 cho đoạn cận (2026-11-24), đúng mặc định của script.

## Da chan v2 — đã ghép bản nháp thật (2026-11-24)
- `Halo_Cub/Da chan/06_render/ban_nhap_bo_ga_vit_v001/da_chan_bo_ga_vit_v001_nhap.mp4`: 1080×1920, 30 fps, 306 khung = 10,20s, bt709 (Flow gắn BT.601, đã đổi ma trận), tiếng chỉ wav gốc (lệch 0 ms), −17,0 LUFS, không đen hình, 0 khung lặp.
- XEM_NHANH của #2 lặp khung: G1 lặp 11, G3 lặp 16, G2 bỏ 8 → giật. Bản #4 dùng nội suy chuyển động cho G1 và G3; G2 vẫn bỏ khung.
- Mối nối 3,57s và 5,70s không nhảy cỡ. Hộp crop đo lại trên bản dựng: Z1 82/168/310, Z2 109/208/307, Z3 112/200/302 (hệ 576). Cận 2, 3 cắt nhẹ tai Bò và đuôi Gà.
- Cận mờ hơn cận gốc 46–97% (blurdetect); cảnh rộng Flow mờ hơn gốc 13–28%.
- Chi tiết + điểm chờ người dùng: `ban_nhap_bo_ga_vit_v001/ghi_chu.md`.

## Da chan v2 — bản nháp v002 (G1 t2), 2026-11-24 — BẢN HIỆN HÀNH
- `Halo_Cub/Da chan/06_render/ban_nhap_bo_ga_vit_v002/da_chan_bo_ga_vit_v002_nhap.mp4`: như v001 nhưng G1 = `G1_t2` (#2 sửa lỗi Vịt co nhỏ). 306 khung @30, bt709, tiếng wav gốc lệch 0 ms, 0 khung lặp, không đen hình.
- v001 dùng G1 t1 (lỗi) → không dùng. Script v001 đã trỏ tên mới của G1 t1.
- Chờ: #5 xóa ✦; người dùng quyết bóng mờ nội suy khung 62–65, tô mì rơi xuống đất, Gà quỳ trễ, PROJECT_INDEX. Chi tiết: `ban_nhap_bo_ga_vit_v002/ghi_chu.md`.

## Da chan v2 — bản nháp v003 (sạch ✦, G1 t2), 2026-11-24 — BẢN HIỆN HÀNH
- `Halo_Cub/Da chan/06_render/ban_nhap_bo_ga_vit_v003/da_chan_bo_ga_vit_v003_nhap.mp4`, nguồn `v001/flow_sach/G1t2-G2t2-G3_sach_chi_hinh_30fps.mp4` (#5).
- Bản sạch của #5 kế thừa lặp khung từ XEM_NHANH (G1 11, G3 15). `ghep_v003.sh` bỏ đúng các khung lặp → còn G1 96 / G3 120 khung Flow → nội suy lại như v002. Kết quả 0 khung lặp, SSIM với v002 0,984 (cùng nhịp), không còn ✦, tiếng lệch 0 ms.
- Nếu người dùng chốt G1 lần 3: cần bản sạch mới từ #5 rồi chạy lại `ghep_v003.sh` với `RONG_SACH=…` ra v004.
- Gợi ý cho #2/#5 lần sau: nên xóa ✦ trên 3 file `*_chi_hinh.mp4` 24 fps gốc (chưa lặp khung) hơn là trên XEM_NHANH.
