# Nhật ký render Seedance 2.5 — #6_render

> Sổ chi chi tiết: `so_chi_credit.jsonl`. Trần chi: 1.000 credit.

| Lượt | Shot | Model | Cấu hình | Credit | Số dư sau | Kết quả |
|---|---|---|---|---|---|---|
| G7_S10_t1 | S10 | Seedance 2.5 Flash | 480p, 16:9, 4 giây, chế độ tham chiếu (ảnh khung đầu + sheet Bò + giọng 4.1 đã bỏ câu "Ok.") | 74 | 963,33 | Thành công, render 188 giây |
| G7_S10_t2 | S10 | Seedance 2.5 Flash | 480p, 16:9, 4 giây, chế độ tham chiếu; khung đầu mới (ánh mắt ngang tầm, mõm khép chưa cười); prompt cho nền chuyển động nhẹ | 74 | 889,33 | Thành công, render 155 giây |
| G3_t1 | S03 + S05 + S07 | Seedance 2.5 Flash | 480p, 16:9, 6 giây, chế độ tham chiếu (ảnh S03 làm khung đầu, sheet Bò, ảnh mắt tròn của người dùng, giọng Bò ghép 6 giây) | 111 | 778,33 | Thành công |
| G4_t1 | S04 + S06 | Seedance 2.5 Flash | 480p, 16:9, 6 giây, chế độ tham chiếu (khung S06 sửa mặt cười làm khung đầu, sheet Vịt, ảnh S06 gốc, giọng Vịt ghép 6 giây) | 111 | 667,33 | Thành công |
| G5_t1 | S08 | Seedance 2.5 Flash | 480p, 16:9, 4 giây, chế độ tham chiếu (ảnh S08, sheet Vịt, giọng S08) | 74 | 519,33 | Thành công |
| G6_t1 | S09 | Seedance 2.5 Flash | 480p, 4 giây, chế độ ảnh khung đầu, không tiếng | 74 | 519,33 | Thành công |
| G2_t1 | S02 | Seedance 2.5 Flash | 480p, 16:9, 4 giây, chế độ tham chiếu (khung đầu mới: khuôn còn úp trên đĩa; hai sheet; ảnh S02 gốc cho lúc đã nhấc; giọng S02) | 74 | 445,33 | Thành công |
| G1_t1 | S01 | Seedance 2.5 Flash | 480p, 16:9, 4 giây, chế độ tham chiếu (khung đầu mới: Bò ở cửa phòng khách, Vịt đặt cánh lên khuôn; hai sheet; ảnh S01 gốc cho vị trí cuối; giọng S01) | 74 | 371,33 | Thành công |

## G7_S10_t1 — kết quả soát (2026-11-17)

- **Clip:** `G7_S10/G7_S10_t1_1.mp4`, 854×480, 24 fps, 97 frame (4,04 giây), có tiếng do model sinh.
- **Bản xem với giọng gốc:** `G7_S10/G7_S10_t1_xem_voi_giong_4.1.mp4` = 64 frame đầu (đúng độ dài S10) + giọng 4.1 f332–395.
- **Khung đầu:** gần như trùng ảnh storyboard đã gửi (`soat/t1_khung_dau_gui_di_va_khung_dau_clip.jpg`). Chế độ tham chiếu giữ được khung đầu.
- **Nhân vật:** đúng mẫu suốt 4 giây, máy đứng yên, không có vật lạ vào khung.
- **Khẩu hình:** mõm bắt đầu mở ở 1,375 giây, đúng lúc giọng 4.1 bắt đầu (f365). Mõm còn cử động tới khoảng 2,2 giây, trong khi giọng 4.1 dứt ở 1,96 giây (f378): dư khoảng 5–6 frame.
- **Tiếng model sinh:** chỉ có lời thoại ở 1,42–2,22 giây, không mang lớp nền của file tham chiếu. Model đọc lại lời theo mốc của file tiếng chứ không phát lại nguyên file.
- **Lúc nói Bò lộ hàm răng.** Character sheet không có tư thế mở miệng để đối chiếu.
- **Dấu ✦ của Flow** từ ảnh storyboard theo vào video ở góc dưới phải (`soat/t1_goc_duoi_phai_dau_flow.jpg`). Không thấy watermark rõ của Seedance hay KIE.
- **Kiểm duyệt:** file giọng cắt từ clip có sẵn được chấp nhận ở lượt này.
- **Chi phí:** đúng 74 credit như dự tính.

## G7_S10_t2 — kết quả soát (2026-11-17)

Làm lại theo hai chỉ đạo của người dùng sau lượt 1: nền chuyển động nhẹ tự nhiên hơn, ánh mắt không quá thấp.

- **Clip:** `G7_S10/G7_S10_t2_1.mp4`, 854×480, 24 fps, 97 frame. Bản xem với giọng gốc: `G7_S10/G7_S10_t2_xem_voi_giong_4.1.mp4`.
- **Khung đầu:** `G7_S10/dau_vao/S10_khung_dau_mat_ngang_v1a_16x9.jpg`, sửa từ ảnh storyboard S10 bằng Google Flow `gen_i2i` (0 credit): chỉ đổi hướng nhìn và mõm. Bản thứ hai `..._v1b.jpg` giữ để đối chiếu.
- **Ánh mắt:** nhìn ngang tầm về phía máy suốt 4 giây, mí vẫn lờ đờ (`soat/t2_mat_mom_8_thoi_diem.jpg`).
- **Nền:** mức sai khác giữa các khung ở vùng lá và rèm tăng khoảng 3–4 lần so với lượt 1 (0,28 và 0,35 so với 0,11 và 0,08). Chuyển động nhẹ; cần người dùng xem để đánh giá.
- **Mõm:** khép, chưa cười ở giây đầu; cười và nói từ khoảng 1,2 giây; khép lại sau 2,2 giây. Giọng 4.1 ở 1,375–1,96 giây, nên mõm vẫn dư khoảng 5 frame cuối câu như lượt 1. Miệng mở rộng hơn lượt 1.
- **Tiếng model sinh:** lần này có thêm tiếng môi trường suốt clip. Không dùng trong bản dựng.
- **Chi phí:** 74 credit. Tổng đã tiêu 148, số dư 889,33.

## G3, G4, G5, G6 — kết quả soát (2026-11-17)

Người dùng duyệt S10 lượt 2 và cho chạy 6 lượt còn lại.

- **G3 cận Bò (S03 + S05 + S07), 6 giây:** đạt. Bò nói câu L04 ở 0,29–1,21 giây, im lặng nheo mắt tới 4,1 giây, mắt mở tròn ở 4,17–4,33 giây, nói câu L10 ở 4,29–5,42 giây rồi giữ mặt sững sờ. Cả ba đoạn cùng một nền. Cách gộp shot dùng được.
- **G4 cận Vịt (S04 + S06), 6 giây:** đạt. Vịt cười nhắm mắt nói "Ừ." (0,08–0,35 giây), "Bác sĩ kêu tao…" (1,0–1,8 giây), "…phải ăn rau nhiều vô." (2,1–3,05 giây); mặt chuyển sang thản nhiên mở mắt ở khoảng 3,25 giây; nói "Phải ăn nhiều vô." ở 4,35–5,05 giây. Khung theo ảnh S06 (cận), không theo ảnh S04 (rộng).
- **G5 S08, 4 giây:** đạt. Vịt để cánh ở mỏ, nhai nhẹ, tiếng "Uhuh" ở 0,92–1,42 giây.
- **G6 S09, 4 giây:** đạt. Bò mắt lờ đờ, gật gù trong khoảng 0,33–2,17 giây rồi ngồi yên. Chế độ ảnh khung đầu chạy được, clip ra 854×480.
- **Điều rút ra về khẩu hình:** model đọc lời theo nhịp ghi trong prompt chứ không bám đúng mốc của file giọng, và đọc chậm hơn giọng 4.1 (dài hơn khoảng 15–45%). Khi dựng phải canh từng câu theo tiếng model sinh ra rồi tăng tốc đoạn đó cho khớp giọng 4.1.
- Tổng đã tiêu sau bốn lượt: 518 credit, số dư 519,33.

## G2, G1 — kết quả soát (2026-11-17)

- **G2 S02, 4 giây:** hình đạt. Vịt nhấc khuôn ở 0,33–1,0 giây làm lộ khối rau câu xanh, nhìn Bò và nói ở 0,96–2,05 giây, đặt khuôn xuống bên trái ở 2,0–2,8 giây. **Lệch với khóa:** previs cho Vịt nói trong lúc nhấc khuôn (giọng từ f53, nhấc f56–64); clip nhấc xong mới nói.
- **G1 S01, 4 giây:** hình đạt. Bò từ cửa phòng khách đi tới cạnh Vịt trong khoảng 2 giây, vừa đi vừa nói (tiếng 0,12–2,12 giây), rồi đứng yên. **Lệch với khóa:** Bò đi thẳng tới bên phải Vịt, không vòng ra sau lưng Vịt rồi quay lại như previs. File giọng có từ chửi thề ở câu đầu vẫn được chấp nhận.
- **Tổng kết:** 8 lượt tính tiền, không lượt nào lỗi. Đã tiêu 666 credit, số dư KIE 371,33; còn 334 credit trong trần 1.000.

## Bản dựng v002

`06_render/preview_v002/rau_cau_preview_v002_seedance.mp4`: 1280×720, 24 fps, 431 frame = 17,96 giây. Cắt theo `bang_cat_v002.txt` bằng `06_render/scripts/6_ghep_seedance.sh`.

- Mỗi shot đúng số frame của 1.2 v5; tổng 395 frame hình + 36 frame end card tạm.
- Tiếng là file 4.1 nguyên vẹn đặt tại f1. Tiếng do Seedance sinh không dùng.
- Đoạn có thoại được canh theo vị trí lời trong clip rồi đổi tốc độ cho khớp giọng 4.1: nhanh nhất ×1,43 (câu của Bò ở S07), còn lại từ ×0,95 đến ×1,28.
- S02: đoạn nhấc khuôn bị nén còn 4 frame (×2,16) để lời khớp giọng; mỏ Vịt vẫn trễ so với giọng khoảng 3 frame.
- S04 gồm ba đoạn cắt từ cùng một lượt (bỏ bớt khoảng nghỉ giữa các câu). S07 gồm hai đoạn: 7 frame đầu lấy từ cuối lượt (mắt tròn, mõm khép) rồi tới đoạn nói.
- Độ khớp khẩu hình được canh bằng số đo, chưa có người nghe kiểm lại.

## Bản dựng v003 (2026-11-17)

Người dùng chỉ đạo sau khi xem v002: **không dùng thêm Seedance 2.5**, và **phụ đề nằm cố định ở phía dưới**, không đặt mỗi câu một chỗ.

- `06_render/preview_v003/rau_cau_preview_v003_seedance.mp4`: cùng bảng cắt với v002 (`bang_cat_v002.txt`), không render lại shot nào, không tốn credit.
- Phụ đề: 13 câu của 1.3, cùng một vị trí giữa khung phía dưới, cùng đường chân chữ, chữ trắng viết thường cỡ 38 có viền tối. Mốc bật tắt từng câu giữ theo 1.3. Ảnh soát: `preview_v003/soat/v003_13_phu_de_cung_vi_tri.jpg`.
- Câu dài nhất rộng khoảng 380 px, nằm trong dải giữa 405 px của khung dọc 9:16.
- Khác khóa 1.3 ("phụ đề đặt cạnh người nói"): thay đổi này do người dùng chỉ đạo ở #6; file 1.3 của #1 chưa được sửa.
- Credit không đổi: đã tiêu 666, số dư KIE 371,33.

## Bản dựng v004 (2026-11-17)

Người dùng: "loại bỏ tạp âm, dùng nhạc nền nhẹ nhàng, âm thanh môi trường không quá ồn, tiếng xào nấu hiện tại quá to", rồi "Kêu #4 làm việc, sau đó ghép lại vào clip". #4 đã giao giọng 4.1 làm sạch; nhạc nền 4.2 và âm thanh môi trường 4.3 còn chờ người dùng gửi file nguồn vào `04_sound/nguon_nguoi_dung/`.

- `06_render/preview_v004/rau_cau_preview_v004.mp4`: hình và phụ đề như v003; tiếng là `04_sound/4.1_voice_rau_cau_f001-395_48k_lamsach.wav` đặt tại f1. Chưa có nhạc nền và âm thanh môi trường.
- Độ to chuẩn hóa về khoảng −14 LUFS, đỉnh −0,9 dBFS (v003 là −12,1 LUFS, đỉnh −0,3 dBFS, chưa chuẩn hóa).
- Đo trên clip: nền ở khoảng lặng f281–364 từ −24,3 dB xuống −39,2 dB; dải 3–7 kHz (tiếng xèo xèo) từ −31,5 dB xuống −49,0 dB. Lúc có thoại, tiếng xào gốc vẫn còn nhỏ dưới giọng (đúng như #4 báo).
- Script: `06_render/scripts/6_ghep_am_thanh.sh` (thay tiếng, tự hạ nhạc và môi trường khi có thoại, chuẩn hóa 2 lượt). Khi có nhạc và môi trường thì chạy lại với `nhac=` và `moitruong=`.

## Bản dựng v005 (2026-11-17)

Người dùng: "Kêu #4 loại bỏ toàn bộ tạp âm", rồi "Loại bỏ toàn bộ âm thanh môi trường. chỉ giữ lại giọng nhân vật và nhạc nền". #4 khóa lại 4.1 lần 3: tách giọng bằng DeepFilterNet, file `04_sound/4.1_voice_rau_cau_f001-395_48k_tachgiong.wav`. 4.3 khóa là không dùng.

- `06_render/preview_v005/rau_cau_preview_v005.mp4`: hình và phụ đề như v003/v004; tiếng là giọng tách đặt tại f1. Chưa có nhạc nền (chờ người dùng gửi file cho #4).
- File giọng: 790.000 mẫu, 48 kHz, khớp timing file gốc (tương quan cao nhất ở độ lệch 0).
- Đo trên clip: khoảng lặng f281–364 còn −93,6 dB (v004 là −39,2 dB), khoảng nghỉ f229–236 còn −57,1 dB (v004 là −33,1 dB). Giữa các câu im hoàn toàn: f176–181 và f338–360 không còn tín hiệu.
- Độ to khoảng −14,1 LUFS, đỉnh −1,5 dBFS.

## Bản dựng v006 (2026-11-17)

Người dùng: "Xoá những chi tiết thừa trong frame" / "Xoá những thông tin này trong frame" (kèm ảnh chụp dòng nhãn "PREVIEW #6 v005 | …" ở góc trên).

- `06_render/preview_v006/rau_cau_preview_v006.mp4`: như v005 nhưng bỏ hết chữ ghi chú nội bộ: nhãn bản dựng ở góc trên, nhãn shot và số frame ở góc dưới trái, dòng "(end card tạm - chờ logo Halo_Cub)" ở end card.
- Còn lại trên hình: phụ đề phía dưới, end card "Halo_Cub" + "Tập 1: Rau câu" (khóa 1.3), và dấu ✦ của Google Flow ở góc dưới phải một số shot (dấu nguồn gốc AI, #6 không tự xóa).
- Muốn bật lại nhãn để soát nội bộ: chạy `6_ghep_seedance.sh` với `NHAN_NOI_BO=1`.

## Bản dựng v007 (2026-11-17)

Người dùng: "Sau khi #4 làm xong voice, chèn lại vào clip và render lại". #4 giao bản tách giọng v2 (khóa 4.1 lần 3 sửa lại), thay bản tách giọng v1 có lỗi; file v1 đã được #4 chuyển vào `04_sound/thu_nghiem/cu_tachgiong_ban1/`.

- `06_render/preview_v007/rau_cau_preview_v007.mp4`: hình, phụ đề và end card như v006 (không có chữ ghi chú); tiếng là `04_sound/4.1_voice_rau_cau_f001-395_48k_tachgiong_v2.wav` đặt tại f1, khoảng −14,1 LUFS, đỉnh −1,5 dBFS.
- File giọng v2: 790.000 mẫu, 48 kHz, khớp timing file gốc (tương quan cao nhất ở độ lệch 0).
- Đo trên clip: khoảng lặng f282–361 im tuyệt đối; khoảng nghỉ f229–236 khoảng −57 dB. Lúc nói mức như v006.
- Chưa có nhạc nền (chờ người dùng gửi file cho #4).
- Ghi chú: v005 và v006 dựng từ file tách giọng v1, nay nằm ở `thu_nghiem/cu_tachgiong_ban1/4.1_tachgiong_ban1_loi_khong_dung.wav`.

## Bản dựng v008 (2026-11-17)

#4 giao bản tách giọng v3, thay v2 (v2 đã chuyển vào `04_sound/thu_nghiem/cu_tachgiong_ban2/`). Khác v2 ở các khúc cứu tiếng nói: bỏ tiếng xì ngắn khoảng 20 ms trước "Làm nhiều", "Ừ", "Bác sĩ".

- `06_render/preview_v008/rau_cau_preview_v008.mp4`: hình, phụ đề, end card như v006/v007; tiếng là `04_sound/4.1_voice_rau_cau_f001-395_48k_tachgiong_v3.wav` đặt tại f1, khoảng −14,1 LUFS, đỉnh −1,4 dBFS.
- Đo trên clip: ngay trước "Ừ" (f112–113) từ −38,5 dB (v007) xuống −71,0 dB; khoảng lặng f282–361 im tuyệt đối; lúc nói như v007. Timing khớp file v3 (lệch 0 mẫu).
- Thêm fade 5 ms ở cuối file giọng (theo đề nghị của #4) để không có tiếng tách khi tiếng về 0 ở f396; đã kiểm: sau f395 mức tụt xuống dưới −77 dB rồi im.
- #4 lưu ý: người dùng chưa nghe bản tách giọng, file có thể còn đổi. Chưa có nhạc nền.

## Bản 1080p v009 (2026-11-17)

Người dùng: "Nâng chất lượng clip lên 1080P".

- **Cách làm:** ghép phần hình f1–395 ở độ phân giải gốc của clip Seedance (854×480, không phụ đề, không end card) → nâng lên 1920×1080 bằng KIE `video/upscale` (1080P) → thêm phụ đề, end card ở 1080p và giọng tách v3.
- **Chi phí:** 24,69 credit (16,46 giây × 1,5). Tổng đã tiêu 690,69 credit, số dư KIE 346,64, còn 309,31 trong trần 1.000. Ghi trong `so_chi_credit.jsonl` (nhãn `UP_v009_1080P`).
- **File:** `06_render/preview_v009_1080p/rau_cau_preview_v009_1080p.mp4`, 1920×1080, 24 fps, 431 frame = 17,96 giây, khoảng −14,1 LUFS. Hình nguồn và hình sau nâng cấp: `preview_v009_1080p/nang_cap/`.
- **Độ nét:** mật độ cạnh trên 6 frame mẫu tăng khoảng 80% so với bản chỉ phóng to thường (5,36 so với 2,98). Lông Bò, tóc và lông tơ của Vịt rõ hơn hẳn (`preview_v009_1080p/soat/so_net_*.jpg`, trái là phóng to thường, phải là KIE).
- **Nhược điểm đo được:** ở vùng nền đứng yên, sai khác giữa hai frame liền nhau tăng từ 0,09 lên 0,51 (trên thang 255), tức có rung hạt rất nhẹ do AI vẽ thêm chi tiết.
- Phụ đề vẽ thẳng ở 1080p (cỡ 57, cùng vị trí giữa phía dưới); end card vẽ thẳng ở 1080p. Dấu ✦ của Google Flow vẫn còn ở một số shot.
- Script: `06_render/scripts/6_ghep_seedance.sh` (thêm `CHI_HINH=1`, `OUT_W/OUT_H`), `6_kie_upscale.ps1`, `6_hoan_thien_1080p.sh`, `6_ghep_am_thanh.sh`.
