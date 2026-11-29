# Bản xem thử v001 — #6_render

> Ngày: 2026-11-17. **Bản nháp để soát, chưa khóa gì.**
> Yêu cầu: render chất lượng thấp nhất, 16:9, để soát toàn bộ clip từ đầu ra của #1–#5.

## Vì sao có hai clip

File Blender của #5 (`5.1_previs_rau_cau_v001.blend`) mới có **hình nộm**, chưa có model Bò Bía và Vịt Lộn (2.3 chưa làm). Nhân vật thật hiện chỉ có dưới dạng ảnh: character sheet và biểu cảm của #2, 10 khung storyboard v2 của #3. Vì vậy chưa render được nhân vật thật chuyển động từ Blender. Hai clip dưới đây dùng hết những gì đang có:

| File | Hình | Tiếng | Chữ trên hình |
|---|---|---|---|
| `rau_cau_preview_v001_A_previs_blender.mp4` | Render lại file previs của #5 (hình nộm, có chuyển động thô S01, S02, S09) | Giọng 4.1 | Nhãn Blender: shot, nhịp, thoại, số frame |
| `rau_cau_preview_v001_B_storyboard.mp4` | 10 khung storyboard v2 của #3, mỗi khung giữ đúng số frame của shot theo 1.2 v5 | Giọng 4.1 | Phụ đề theo 1.3; nhãn shot và số frame ở góc dưới trái |

## Thông số chung

- 1280×720 (16:9), 24 fps, **431 frame = 17.96s**: `f1–395` phần hình + end card tạm `f396–431`.
- Giọng: `04_sound/4.1_voice_rau_cau_f001-395_48k.wav`, mẫu đầu đặt ở f1, giữ nguyên trạng. End card không có tiếng.
- Nén: H.264 CRF 28, AAC 128 kbps. Chỉ để xem thử.
- End card là **bản tạm**: nền tối, chữ "Halo_Cub" và "Tập 1: Rau câu" theo 1.3. Chưa có logo.

## Clip A — previs Blender

- Blender 5.4.0 Alpha chạy nền, EEVEE **4 mẫu**, 1280×720, ảnh JPEG. Render 395 khung hết khoảng 30 giây.
- Không lưu và không sửa file `.blend` của #5. Chỉ đổi trong bộ nhớ: đường dẫn ra, số mẫu, nhãn in trên hình.
- Camera, vị trí nhân vật và chuyển động giữ nguyên previs v001 đã khóa ở 5.1.

## Clip B — storyboard

- Ảnh: `03_moi_truong/storyboard/flow_v2_bep_that/SB_S01…S10.jpg` (1376×768), thu về cao 720 rồi cắt mỗi bên 5 px cho đúng 16:9.
- Số frame từng shot: 51, 35, 23, 60, 37, 24, 30, 26, 45, 64 (tổng 395), cắt thẳng.
- Phụ đề: 13 câu của 1.3, chữ trắng viết thường, bật và tắt đúng frame của từng câu, đặt cạnh người nói. **Vị trí từng câu do #6 đặt tạm**, chưa duyệt. Hai câu ngoài khung (L08, L13) đặt bên trái khung.

## Đã soát

- Cả hai clip: 431 frame, 17.958s, 1280×720, 24 fps, có tiếng stereo 48 kHz.
- Điểm cắt S06→S07 nằm đúng f230/f231; phụ đề L10 bật đúng f237 và còn ở f260; S08 bắt đầu đúng f261.
- Mức tiếng trong clip khớp file gốc của #4 (trung bình -15.5 dB so với -15.4 dB).

## Điểm lệch tìm thấy khi đối chiếu

1. **Biểu cảm Bò ở S09.** #2 khóa B05 cho S09 là "mắt mở to tròn, đồng tử nhỏ, mõm mím, đứng hình". 1.2 v5 và storyboard v2 (sửa sau đó) ghi S09 là "mắt lờ đờ, gật gù", còn mắt mở to chuyển sang S07. Clip B theo storyboard v2. Chờ người dùng chọn.
2. **Ảnh storyboard có dấu ✦ của Flow** ở góc dưới phải. Nếu dùng các ảnh này làm khung đầu cho video thì dấu sẽ theo vào hình.
3. Các chỗ ảnh Flow lệch blockout mà #3 đã ghi (S02 hai bát trắng trống, S06 ghế tựa) vẫn còn trong clip B.
4. Lớp nền gốc nằm sẵn trong track giọng (câu hỏi đang chờ của #4): nghe clip để xác định là nhạc hay tiếng môi trường.

## Cách dựng lại

```bash
# 1. Render khung previs (không lưu file .blend)
blender.exe -b 05_blender/5.1_previs_rau_cau_v001.blend --python 06_render/scripts/6_preview_render_previs.py -a -- <thư_mục_tạm>/pv6_ 4
# 2. Ghép hai clip
bash 06_render/scripts/6_preview_ghep.sh <thư_mục_tạm> <thư_mục_tạm_2> AB
```

Khung previs là file tạm, không lưu trong dự án.
