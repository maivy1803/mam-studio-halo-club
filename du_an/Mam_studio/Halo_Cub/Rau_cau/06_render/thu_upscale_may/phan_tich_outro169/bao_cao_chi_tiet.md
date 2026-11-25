# Phân tích chi tiết: rau_cau_thu_realesrgan-x4plus_1080p_xoa_logo_outro169.mp4

Sinh tự động từ 7 agent phân tích + 2 agent soát chéo, 2026-11-24. Ảnh bằng chứng ở thư mục `anh/`. Mức độ là mức sau soát chéo nếu người soát đề nghị đổi.

## Nhân vật, liên tục, lỗi hình AI

Phần truyện f1–395 giữ nét nhân vật khá ổn: Bò có đủ sừng, vòng cổ chuông, đốm đen trắng và vú. Vịt có tóc bát úp, mỏ cam, lông tơ kem, và mắt hạt cườm đúng ở S01, S02, S08. S04 cười nhắm mắt "^ ^" không phạm quy tắc. Có một lỗi phạm quy tắc cứng: suốt S06 (f207–230, 1,0 giây), mắt trái của Vịt có mảng trắng lớn kèm nét giống lông mi, hai mắt lệch nhau. Lỗi này có sẵn từ hình gốc Seedance 480p và vẫn còn trong bản chốt Rau-cau-done. Lỗi liên tục đáng kể nhất là đạo cụ đổi hình giữa các shot (khay, khuôn, dáng khối rau câu), Vịt đứng hẳn trên mặt bàn ở cuối S02, nền sau lưng Bò không thống nhất giữa S03/S05/S07, S09 và S10, và một chỗ nhảy hình ở S07 f238. Truyện vẫn đọc được nhờ phụ đề. Real-ESRGAN x4plus không làm lông nhân vật bò lổm ngổm.

**Số liệu chính**

- 9 điểm cắt shot đo được tại f52, 87, 110, 170, 207, 231, 261, 287, 332 (điểm cắt cảnh scdet 17,9–67,4), khớp đúng 10 shot của 1.2
- Mắt Vịt sai quy tắc ở S06: f207–230 = 24 frame = 1,0 giây; đã có từ hình gốc 480p; còn trong Rau-cau-done (t=9,083s)
- S04: Vịt nhắm mắt kiểu cung "^ ^" 60/60 frame (f110–169), hợp lệ theo khóa 2.2 (ô 'cười' của sheet biểu cảm)
- S07 nhảy hình tại f238: độ chênh độ sáng giữa hai frame liền (YDIF) 7,45 và 6,29 ở f238–239; các frame còn lại của shot 0,08–3,57
- S02: Vịt rời ghế đẩu, đứng trên mặt bàn khoảng f70–86; khuôn biến từ trơn sang có rãnh ở f82–86
- Đạo cụ: 2 màu khay (gỗ nâu ở S01/S09, xanh ngọc ở S02/S04/S06/S08); khuôn đổi 5 kiểu; khối rau câu có rãnh ở S02, trơn ở S04–S09; màu rau câu ổn định, RGB khoảng (62–96, 95–126, 3–40)
- Mõm Bò: R−G = 18–19 trên sheet, 44–52 trong clip (hồng tươi hơn)
- Độ rung lông nhân vật giữa hai frame liền: x4plus 0,04–0,06, gốc phóng bicubic 0,09, KIE 0,57–1,49
- Độ sáng trung bình: shot cận Bò (nền gạch) 88,8–92,7, shot Vịt/bếp 105,8–121,8; độ bão hòa S01–S02 10,3–12,0, S03–S10 12,6–17,8

### NV-1 · Cao · S06: mắt trái Vịt có lòng trắng và nét lông mi, hai mắt lệch nhau, phạm quy tắc mắt hạt cườm

- **Vị trí:** S06 f207–230 (8,63–9,63s), rõ nhất f210–230
- **Bằng chứng:** Đã tự xem các ảnh crop. Mắt trái (phía người xem) có mảng trắng chiếm khoảng 40–50% con mắt, mép phải có các nét nhỏ như lông mi. Mắt phải là hạt đen to hơn, viền méo. Sheet chốt có hai hạt cườm đen bằng nhau, mỗi mắt một chấm sáng nhỏ. So 4 bản ở f219 (gốc 480p, KIE, x4plus, animevideov3): lỗi đã có sẵn từ hình gốc Seedance (lượt G4), x4plus chỉ làm nét hơn. Bản chốt Rau-cau-done tại t=9,083s vẫn còn lỗi.
- **Chi tiết:** Quy tắc cứng: mắt Vịt luôn là hạt cườm đen, không lòng trắng, không mí. S06 dài đúng 24 frame và lỗi kéo suốt cả shot, ngay lúc Vịt nói "Phải ăn nhiều vô", mặt cận chiếm giữa khung.
- **Đề xuất:** Sửa mắt trái từng frame f207–230 thành hạt cườm đen có một chấm sáng nhỏ, khớp cỡ với mắt phải, bám theo chuyển động đầu. Hoặc tìm đoạn khác trong lượt G4 có mắt đúng để thay. Việc này là sửa hình, cần hỏi người dùng trước khi làm. Áp dụng cho cả Rau-cau-done.
- **Soát chéo (đã soát: đúng một phần):** Mức độ nên là trung_binh. Vẫn là vi phạm quy tắc cứng về mắt Vịt nên nên ưu tiên sửa, nhưng người xem bình thường trên điện thoại khó thấy. Bỏ ý "mặt cận chiếm giữa khung". Ảnh: C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/SOAT/s06_mat_vit_zoom2x.jpg, .../SOAT/s06_mat_goc480_vs_done.jpg, .../SOAT/s06_full_4f.jpg — Lỗi có thật. Crop phóng 2x ở f207/210/213/219/225/230: mắt trái (phía người xem) có mảng trắng chiếm khoảng 40–50% con mắt và các nét như lông mi ở mép phải; mắt phải là hạt đen to hơn, viền méo. Ở hình gốc 480p f219 đã có sẵn, bản chốt ở 9.083 s vẫn còn. Nhưng mô tả "mặt cận chiếm giữa khung" là sai: S06 quay Vịt ở cỡ trung, mặt chỉ rộng khoảng 1/5 khung. Mắt trái chỉ khoảng 20x40 px, mắt phải khoảng 50x45 px ở 1080p. Ở f207 mắt trái đang nheo, lỗi rõ từ khoảng f210. Xem cả khung thu nhỏ thì rất khó thấy.

![](anh/NV_Vit_mat_so_sheet.jpg)

![](anh/NV_mat_vit_S06_f219_so_4_ban.jpg)

![](anh/NV_S06_mat_vit_f207-228.jpg)

![](anh/NV_S06_mat_vit_bien_f207-210_f229-230.jpg)

![](anh/NV_mat_vit_S06_ban_chot_done.jpg)

### NV-2 · Trung bình · Đạo cụ đổi hình giữa các shot: khay, khuôn, bát và dáng khối rau câu

- **Vị trí:** S01 f49, S02 f52/f86, S04 f140, S06 f215, S08 f275, S09 f300
- **Bằng chứng:** Đã xem bảng ghép. S01: khuôn nhôm có rãnh úp trên đĩa, khay gỗ nâu, bát inox. S02: khuôn nhôm trơn, khay xanh ngọc, bát sứ trắng, khối rau câu kiểu bundt có rãnh. S04/S06: khối thẳng cạnh, trơn, bên phải là khuôn chữ nhật bằng kim loại. S08: khối tròn trơn, khuôn đa giác. S09: lại là khay gỗ nâu, khuôn sứ trắng có rãnh. Màu rau câu ổn định (RGB khoảng 62–96 / 95–126 / 3–40).
- **Chi tiết:** Khối rau câu Vịt vừa lộ ra ở S02 (có rãnh) sang S04 thành khối trơn khác dáng, khay đổi màu nâu → xanh → nâu. Người xem kỹ sẽ thấy, nhất là cú cắt S02→S04, hai shot đều có khối rau câu ở tiền cảnh.
- **Đề xuất:** Ghi nhận là lệch đã biết nếu không render lại. Nếu sửa thì ưu tiên thống nhất dáng khối rau câu giữa S02 và S04–S09, và màu khay giữa S01/S09 với các shot còn lại.
- **Soát chéo (đã soát: đúng):** Tự xem f49, 52, 86, 140, 215, 275, 300, 331. S01 f49: khay gỗ nâu, khuôn nhôm có rãnh úp trên đĩa, bát inox. S02 f52/f86: khay xanh ngọc, bát sứ trắng, khối rau câu kiểu bundt có rãnh (đã zoom). S04 f140 và S06 f215: khối thẳng cạnh, trơn. S09 f300: khay gỗ nâu, khuôn sứ trắng có rãnh. Khay đổi nâu → xanh → nâu và khối rau câu đổi dáng ở cú cắt S02→S04 là có thật. Ảnh: evidence/SOAT_DL/nv_props_8.png, nv_jelly_S02.png, nv_S01_tray.png.

![](anh/NV_dao_cu_rau_cau_khuon_khay.jpg)

### NV-3 · Trung bình · S02: Vịt bước từ ghế đẩu xuống đứng trên mặt bàn; ghế đẩu nằm trên mặt bàn

- **Vị trí:** S02, chân trên ghế ở f52–66, bước xuống khoảng f68–70, đứng trên mặt bàn f70–86
- **Bằng chứng:** Đã xem crop. f52: chân Vịt đặt trên mặt ghế đẩu gỗ tròn, ghế nằm sau khay, chân ghế lộ ra trên mặt bàn. f80 và f86: hai bàn chân màng đứng thẳng trên mặt bàn gỗ trước ghế, có bóng đổ trên bàn.
- **Chi tiết:** Khóa 1.2: S01–S02 Vịt đứng trên ghế đẩu sau bàn. Ở đây ghế đẩu như được đặt trên bàn, rồi Vịt đi trên mặt bàn ăn. Sai vị trí và vô lý về vật lý. Người xem nhìn kỹ chân Vịt sẽ thấy.
- **Đề xuất:** Nếu dựng lại thì cắt S02 sớm hơn hoặc cúp khung để giấu chân. Nếu không thì ghi vào danh sách lệch đã biết.
- **Soát chéo (đã soát: đúng):** Đã tự xem crop. f52: Vịt đứng trên mặt ghế đẩu tròn, chân ghế chạm mặt bàn sau khay. Khoảng f69–71 Vịt bước một chân xuống mặt bàn cạnh khay. f80 và f86: hai bàn chân đứng trên mặt bàn trước ghế. Vị trí frame khớp mô tả. Ảnh: C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/SOAT/s02_overview.jpg, .../SOAT/s02_chan_vit.jpg

![](anh/NV_S02_Vit_dung_tren_mat_ban.jpg)

![](anh/NV_S02_f52-86_moi2f.jpg)

### NV-4 · Trung bình · S02: hầu như không thấy hành động nhấc khuôn, khoảnh khắc lộ rau câu bị mất

- **Vị trí:** Cắt S01→S02, f51→f52; đoạn nhấc chỉ còn f52–55
- **Bằng chứng:** f50–51: khuôn còn úp trên đĩa. f52: khuôn đã nằm trong cánh Vịt, khối rau câu đã lộ hẳn (ảnh S01-S02_cat_f50-57.jpg). Bảng cắt v002 cho thấy đoạn nhấc bị nén còn 4 frame, tốc độ ×2,16.
- **Chi tiết:** Đây là biểu hiện của điểm lệch đã biết "S02 nhấc khuôn xong mới nói". Trong bản dựng, cú lộ rau câu, vốn là hình ảnh đặt nền cho gag, gần như biến mất. Người xem lần đầu chỉ thấy rau câu đã nằm sẵn trên đĩa.
- **Đề xuất:** Cân nhắc giữ thêm vài frame nhấc khuôn ở tốc độ gốc, bắt đầu S02 sớm hơn và rút đoạn nói cho khớp giọng. Hoặc chấp nhận và ghi lại.
- **Soát chéo (đã soát: đúng):** Tự xem f50–61. f50–51 (S01 toàn cảnh): khuôn còn úp trên đĩa. f52: khuôn đã nằm trong cánh Vịt, rau câu đã lộ hẳn. Từ f52 đến f61 khuôn chỉ nhích nhẹ trước ngực. nhat_ky_render.md dòng 65 ghi 'đoạn nhấc khuôn bị nén còn 4 frame (×2,16)'. PROJECT_INDEX liệt kê là lệch đã biết. Ảnh: evidence/SOAT_DL/nv_f50-61.png.

![](anh/NV_S01-S02_cat_f50-57.jpg)

### NV-5 · Trung bình · S07: nhảy hình trong shot ở f238 (chỗ nối hai đoạn của cùng một lượt)

- **Vị trí:** S07 f237→f238 (9,88s)
- **Bằng chứng:** YDIF tại f238 = 7,45, f239 = 6,29; các frame còn lại của S07 là 0,08–3,57. scdet tại f238 = 2,59. Crop f236–239: mõm Bò đang khép bật mở, mũi to hơn và dịch xuống, đầu lệch nhẹ. Bảng cắt: S07a là 7 frame lấy từ cuối lượt G3 (5,700–5,992s), nối với S07b bắt đầu ở 4,290s.
- **Chi tiết:** Giật một nhịp ngay lúc mở đầu câu bóc mẽ "Cái mày chọn rau câu?". Người kỹ tính sẽ thấy. Hai chỗ nối trong S04 (f125, f145) có YDIF 0,50 và 2,04, không thấy giật.
- **Đề xuất:** Làm mềm f237–238 bằng 1–2 frame hòa trộn hoặc nội suy chuyển động, hoặc bỏ đoạn S07a và giữ mặt sững sờ bằng cách kéo dài đầu S07b.
- **Soát chéo (đã soát: đúng một phần):** Gộp vào TL-1. Cách sửa đúng là thay f238 (chép f239) hoặc dời điểm vào S07b sang ≥4.333 s của G3 và giữ mốc tiếng ở f238; không dùng hòa trộn. Bỏ ý "mũi to hơn". — Số liệu khớp sig.txt: YDIF f238 là 7.45, f239 là 6.29, các frame còn lại của S07 là 0.08–3.57, scd f238 là 2.59; ở S04, f125 là 0.50 và f145 là 2.04. Nhưng đây là CÙNG lỗi với TL-1, và bản chất là một frame lạc f238 chứ không phải một cú nhảy tư thế kéo dài. f238 lấy từ G3 ở 4.2917 s, lúc mắt đang mở dần nên mí sụp, hình nhòe, mõm mở. Từ f239 trở đi hình liền mạch, f237 so với f239 chỉ chênh 4.29. Tôi thấy mũi f238 thấp hơn nhưng không thấy rõ là to hơn. Đề xuất hòa trộn f237–238 sẽ không xóa được frame mí sụp.

![](anh/NV_S07_nhay_hinh_f236-239.jpg)

![](anh/NV_S04_diem_cat_trong_f123-126_f143-146.jpg)

### NV-6 · Trung bình · Nền sau lưng Bò khác nhau giữa S03/S05/S07, S09 và S10 dù cùng một hướng máy

- **Vị trí:** S03/S05/S07 (f87–260), S09 (f287–331), S10 (f332–395)
- **Bằng chứng:** Bảng 8 shot. S03/S05/S07: tường gạch, nan gỗ dọc, khăn xanh trên thanh treo, kệ chậu nhỏ, trước mặt Bò là mặt gỗ tròn. S09: gạch, 3 kệ chậu cây, mái kính, tủ trắng; Bò ngồi ghế cao bên bàn dài trải khăn caro. S10: hàng rào gỗ, gạch, kệ kiểu khung cửa sổ màu xanh ngọc, rèm xanh. S09 và S10 nối liền nhau.
- **Chi tiết:** Mỗi lượt Seedance tự sinh nền riêng (G3, G6, G7). Tông gạch ấm và cây xanh giống nhau nên người xem thường chưa chắc để ý. Người kỹ tính thấy nền đổi ở cú cắt S09→S10 và khi so S07 với S10. Bàn trước mặt Bò cũng đổi: mặt tròn ở S03–S07, bàn dài ở S09.
- **Đề xuất:** Ghi nhận là lệch đã biết. Nếu render lại thì dùng chung một ảnh khung đầu và nền cho mọi shot nhìn về phía Bò.
- **Soát chéo (đã soát: đúng):** Tự xem f100, 190, 245, 300, 331, 332, 361, 395. S03/S05/S07: gạch, nan gỗ dọc, khăn xanh tím trên thanh treo, kệ chậu, mặt bàn gỗ tròn. S09: gạch, 3 kệ chậu, mái kính, tủ trắng, Bò ngồi ghế cao bên bàn dài trải khăn caro. S10: hàng rào gỗ, kệ khung xanh ngọc, rèm xanh, cũng có mái kính. Nền đổi ở cú cắt S09→S10 (f331→f332). Chi tiết nhỏ: S09 là góc qua vai từ sau lưng Vịt, rộng hơn, nên không hẳn 'cùng một hướng máy', chỉ cùng phía nhìn về Bò. Ảnh: evidence/SOAT_DL/nv_bg_bo.png.

![](anh/NV_boi_canh_8_shot.jpg)

### NV-7 · Trung bình · Đốm mặt Bò không đều giữa các shot (S02, S09 khác sheet)

- **Vị trí:** S02 f52–86, S09 f287–331
- **Bằng chứng:** Bảng so mặt Bò. Sheet v1a, sheet chốt mới, S01, S03, S07, S10 đều có hai bên mặt sẫm và sọc trắng giữa trán xuống mõm. Ở S02 f52 và S09 f300, má phía trái người xem gần như trắng, chỉ má phải có mảng đen lớn.
- **Chi tiết:** Nét nhận diện của Bò bị lệch so với sheet chốt ở 2 shot (80 frame). Ở S09 Bò nhỏ trong khung nên khó thấy. Ở S02 dễ thấy hơn vì đặt cạnh S01.
- **Đề xuất:** Ghi nhận. Nếu chỉnh màu thì tô sẫm má trái ở S02 cho khớp sheet. Nếu render lại thì gắn sheet chân dung làm tham chiếu.
- **Soát chéo (đã soát: đúng):** Đã crop mặt Bò ở f46 (S01), f61 (S02), f100 (S03), f300 (S09) và f381 (S10). Ở S01, S03, S10 hai bên mặt đều xám sẫm, có sọc trắng ở giữa. Ở S02 vùng quanh mắt trái người xem trắng, chỉ bên phải có mảng đen lớn. S09 cũng như S02, nhưng Bò nhỏ trong khung. Ảnh: C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/SOAT/bo_mat_S01_S02_S09_S03.jpg, .../SOAT/bo_mat_5shot.jpg

![](anh/NV_Bo_mat_so_sheet.jpg)

### NV-8 · Thấp · Trục nhìn đối đáp không khớp: Vịt quay về trái ở các shot cận, Bò nhìn thẳng ống kính

- **Vị trí:** S04 f110–169, S06 f207–230, S08 f261–286 so với S02 và S09; Bò ở S03, S05, S07, S10
- **Bằng chứng:** Bảng trục nhìn. S02 f60: Vịt bên trái khung, mỏ hướng sang phải về phía Bò. S09 f300: Vịt quay lưng bên trái, Bò ngồi bên phải. Ở S04, S06, S08, mặt và mỏ Vịt hơi quay sang trái khung (góc 3/4 nhẹ). Bò ở mọi shot cận nhìn thẳng vào ống kính.
- **Chi tiết:** Nếu theo S09 thì Vịt phải nhìn sang phải mới hướng về Bò, nên đây là vượt trục 180 độ ở mức nhẹ. Mặt Vịt gần như chính diện và Bò nhìn ống kính, nên lỗi không gắt, chỉ làm yếu cảm giác hai bên đang nhìn nhau. Mức quay đầu chỉ ước bằng mắt, chưa đo.
- **Đề xuất:** Có thể lật gương các shot cận Vịt nếu không có chữ hay chi tiết bất đối xứng, cần kiểm tóc và vật dụng trước. Hoặc chấp nhận.

![](anh/NV_truc_nhin_doi_dap.jpg)

### NV-9 · Thấp · S02: khuôn trong cánh Vịt biến hình (trơn thành có rãnh)

- **Vị trí:** S02 f82–86
- **Bằng chứng:** Crop f74–86: f74–80 là khuôn nhôm trơn hình nón cụt; từ f82 nổi rãnh dọc; f84–86 thành khuôn hoa có rãnh, sáng màu hơn.
- **Chi tiết:** Lỗi hình AI, vật thể đổi dạng trong lúc cầm. Chỉ kéo dài 5 frame cuối shot và có nhòe chuyển động, nên người xem bình thường khó thấy.
- **Đề xuất:** Có thể cắt S02 sớm 3–4 frame nếu không ảnh hưởng thoại L03 (kết thúc f80). Nếu không thì để nguyên.

![](anh/NV_S02_khuon_bien_dang_f74-86.jpg)

### NV-10 · Thấp · Mõm Bò hồng tươi hơn sheet chốt

- **Vị trí:** Mọi shot có Bò (S01–S03, S05, S07, S09, S10)
- **Bằng chứng:** RGB trung bình vùng mõm: sheet v1a (125,106,102), sheet chốt mới (134,116,109), nên R−G = 18–19, màu xám tím nhạt. Clip: S01 (151,99,93), S02 (151,107,95), S03 (208,162,153), S10 (181,136,124), nên R−G = 44–52, hồng rõ.
- **Chi tiết:** Màu mõm đồng nhất suốt clip nên người xem không thấy nhảy màu. Chỉ lệch khi đặt cạnh sheet.
- **Đề xuất:** Chỉ ghi chú. Nếu muốn đúng sheet thì giảm bão hòa vùng mõm hoặc ghi rõ màu mõm trong prompt lần sau.

![](anh/NV_Bo_mat_so_sheet.jpg)

### NV-11 · Thấp · Bối cảnh nhảy từ bếp trong nhà (S01–S02) sang sân tường gạch (S03), chưa có cảnh nối

- **Vị trí:** Cắt S02→S03 tại f87; cảnh cho thấy cả hai ngồi qua bàn đầu tiên là S09 (f287)
- **Bằng chứng:** S01–S02: tủ lạnh, tường xám, cửa phòng khách có sofa, ánh sáng lạnh, độ bão hòa 10,3–12,0, nhân vật đứng. Từ S03: tường gạch, cây, Bò ngồi, độ bão hòa 17,6. Mái kính và bàn dài chỉ lộ ra ở S09.
- **Chi tiết:** Bố trí này đúng khóa 1.2 (từ S03 ngồi đối diện) và bố cục 3b (sau lưng Bò là sân trước, sau lưng Vịt là bếp). Shot cận Vịt (S04/S06/S08) có tường vữa và cột gỗ hợp với bếp. Nhưng người xem lần đầu khó hiểu sao Bò đang đứng trong bếp đã ngồi ngoài sân. Độ sáng xen kẽ 88–93 (Bò) và 106–122 (Vịt) là do nền, không phải lỗi ánh sáng.
- **Đề xuất:** Ghi chú. Có thể đưa một khung rộng kiểu S09 lên sớm hơn nếu dựng lại.

![](anh/NV_boi_canh_8_shot.jpg)

### NV-12 · Thấp · S08: Vịt đang nhai nhưng khối rau câu còn nguyên; đứng hình 6 frame cuối shot

- **Vị trí:** S08 f261–286; khối rau câu ở S08 và S09; đứng hình f281–286
- **Bằng chứng:** Crop S08: có vụn xanh trong mỏ Vịt, cánh che mỏ ổn định, không tan chảy hay thừa ngón. Khối rau câu trước mặt (S08) và trên bàn (S09) không có vết cắn. freezedetect báo đứng hình 11,667–11,917s (f281–286), YDIF 0,07–0,11.
- **Chi tiết:** Hở logic nhỏ, ít người để ý. Đoạn đứng hình rơi đúng đầu khoảng lặng nên không gây khó chịu.
- **Đề xuất:** Chỉ ghi chú.

![](anh/NV_S08_canh_che_mo_f261-286.jpg)

![](anh/NV_S08_f261-286_moi2f.jpg)

### NV-13 · Thông tin · S04: Vịt cười nhắm mắt "^ ^" không phạm quy tắc mắt

- **Vị trí:** S04 f110–169 (60/60 frame nhắm); mắt hạt cườm đúng ở S01, S02 f52–85, S08 f261–286
- **Bằng chứng:** Bảng so mắt: mắt S04 là hai vòng cung đen nhỏ, không lòng trắng, không mí, giống ô 'cười' của sheet biểu cảm (Duck_character_turnaround_sheet_ebd7d6f6.jpg) đã khóa ở 2.2. Riêng f140 có móc nhỏ ở đầu ngoài cung, hơi giống lông mi, rất nhỏ. S02 và S08: hạt đen, một chấm sáng nhỏ, đúng sheet.
- **Chi tiết:** Khóa 2.2 cho phép cười bằng vòng cung "^ ^", nên S04 hợp lệ. Lưu ý: Vịt nhắm mắt suốt 2,5 giây của S04, không lúc nào lộ hạt cườm.
- **Đề xuất:** Không cần sửa.

![](anh/NV_Vit_mat_so_sheet.jpg)

![](anh/NV_mat_vit_zoom_f52_f113_f210_f219_f228_f275.jpg)

![](anh/NV_S02_mat_vit_f52-85.jpg)

### NV-14 · Thông tin · Đối chiếu các điểm lệch đã biết trong PROJECT_INDEX

- **Vị trí:** S01 f1–51, S02 f52–86, S04/S06, S09
- **Bằng chứng:** S01: Bò đi thẳng từ cửa phòng khách tới đứng bên phải Vịt, không vòng ra sau lưng (dãy f1–49), lệch vẫn còn. S02: xem NV-4. S04 dùng khung cận của S06: đúng, cùng lượt G4, cùng khung và nền (độ sáng 118,4 và 118,4, độ bão hòa 13,8 và 13,8), cắt qua lại bình thường, không gây lỗi. S09: Bò mắt lờ đờ rồi nhắm khi gật (f290, f300), theo 1.2 v5, không theo B05 'mắt mở to' của #2.
- **Chi tiết:** Các điểm lệch đã ghi đều còn đúng như mô tả. Không phát hiện điểm nào đã được sửa.
- **Đề xuất:** Chỉ ghi chú.

![](anh/NV_S01_Bo_di_f1-49_moi4f.jpg)

![](anh/NV_S04_f110-169_moi3f.jpg)

![](anh/NV_S09_f287-331_moi3f.jpg)

### NV-15 · Thông tin · Không thấy biến dạng tay/cánh, ngón thừa hay lông bò lổm ngổm ở các đoạn chuyển động

- **Vị trí:** S01 f1–51 (Bò đi), S08 f261–286 (cánh che mỏ), S09, S10
- **Bằng chứng:** Đã xem dãy frame từng shot. Bò đi bằng hai chân, đuôi và vú ổn định. Cánh Vịt ở S08 ổn định. Không có vật thể tự hiện hay mất, ngoài cái khuôn ở NV-9. Độ rung lông nhân vật giữa hai frame liền (vùng tĩnh): x4plus 0,039 (ngực Bò, S05) và 0,055 (đầu Bò, S10), gốc phóng bicubic 0,094 và 0,087, KIE 1,494 và 0,573. Riêng nền gạch S05: x4plus 0,166, gốc 0,033, KIE 0,462.
- **Chi tiết:** Real-ESRGAN x4plus không gây rung lông nhân vật như bản KIE. Nền có hạt rung rất nhẹ. Nhìn lưng Vịt ở S09 (tiền cảnh mờ) thì cổ thon hơn sheet một chút, chấp nhận được.
- **Đề xuất:** Chỉ ghi chú.

![](anh/NV_S01_Bo_di_f1-49_moi4f.jpg)

![](anh/NV_S08_canh_che_mo_f261-286.jpg)

![](anh/NV_S09_Vit_sau_lung_so_sheet.jpg)

### NV-16 · Thông tin · Độ dễ hiểu với người xem lần đầu: đọc được nhờ phụ đề; hai câu nói ngoài khung dễ bị gán cho Bò

- **Vị trí:** L08 f184–206 (S05), L13 f384–395 (S10)
- **Bằng chứng:** Mạch truyện xem được qua dãy frame cùng phụ đề: Bò vào, Vịt lộ rau câu, đối đáp, Bò bóc mẽ, Vịt che mỏ nhai, im lặng, Bò xin ăn ké. Ở L08, trên hình là Bò mím mõm (YDIF 0,06–0,99), câu là của Vịt nói ngoài khung. Ở L13 "ok", Bò cười khép mõm. Phụ đề cố định ở giữa phía dưới, không báo ai đang nói.
- **Chi tiết:** Hai câu này được thiết kế nói ngoài khung (khóa 1.2). Mõm Bò không động nên ít gây hiểu lầm, nhưng người xem lần đầu vẫn có thể tưởng Bò nói. Câu "Làm nhiều dữ he" chỉ có 1 khối lớn và 3 đĩa nhỏ (S01) làm nền, hơi yếu nhưng vẫn hiểu được.
- **Đề xuất:** Chỉ ghi chú. Nếu cần thì thêm dấu hiệu người nói (ví dụ gạch đầu dòng hoặc tên) cho hai câu nói ngoài khung, theo quyết định của người dùng.

![](anh/NV_S05_f170-206_moi3f.jpg)

![](anh/NV_S10_f332-395_moi4f.jpg)

## Nhịp, phụ đề, khớp miệng

Phần dựng bám kế hoạch rất sát. 10 điểm cắt cùng điểm vào outro rơi đúng frame của 1.2, không shot nào lệch frame nào. 13 câu phụ đề bật và tắt đúng bảng 1.3, đúng chữ, đúng dấu, viết thường, nằm cố định giữa phía dưới. Có hai lỗi đáng sửa. Thứ nhất, ở f238 (S07, đúng lúc bắt đầu câu Punch 1) mắt Bò nhắm hờ trong 1 frame do chỗ nối hai đoạn trong shot, và lỗi này vẫn còn trong bản Rau-cau-done. Thứ hai, câu mở đầu ở S01 có tiếng từ f3 nhưng mõm Bò đến f10 mới mở, trễ khoảng 7 frame. Đoạn đứng hình f281–286 là do clip Seedance gốc tự đứng yên, không phải frame đệm. Khớp miệng ở S04, S07, S10 tốt. Nhịp Setup, Build, Punch 1, khoảng lặng, Punch 2 giữ đúng mốc, chỉ là sau chữ "ok" nhạc outro vào ngay, không có frame nghỉ nào.

**Số liệu chính**

- Điểm cắt (scdet 17.9–31.9): f52, 87, 110, 170, 207, 231, 261, 287, 332, 396. Độ dài shot 51/35/23/60/37/24/30/26/45/64 cộng outro 72 frame, đúng 1.2, lệch 0 frame
- f110 là cắt thật (score 20.38). Frame này là I-frame nhưng không phải IDR (key_frame=0), nên tính ra có 11 I-frame (10 keyframe), 146 P, 310 B
- Cắt nhảy trong S07 ở f238: chênh so với frame trước 6.96, so với frame sau 6.81 (trung vị lân cận 1.38), trong khi f237 so với f239 chỉ chênh 2.41. Đây là 1 frame lạc
- Đứng hình f281–286 (11.667–11.917 s), chênh giữa các frame 0.04–0.12. Clip nguồn G5 ở các khung 36–41 cũng chỉ chênh 0.08–0.19. S08 lấy ở tốc độ ×1.00 từ nguồn dài 4.04 s, nên không có frame đệm
- f155 là frame lặp, sinh ra khi làm chậm ×0.95 ở S04c: chênh 0.02 trên bản gốc 480p, trong khi nguồn lúc đó đang chuyển động 0.31–0.44
- Phụ đề: 13/13 câu bật và tắt đúng 1.3, lệch 0 frame. Tâm chữ x = 959–961 px, chân chữ y = 996, cỡ 57 px (5.3% chiều cao khung), phần chữ có nét lên cao khoảng 40 px
- Giọng so với phụ đề: L04 có tiếng từ 3.555 s (f86) nhưng phụ đề đến f88 mới bật (trễ 2 frame). Tiếng L07 kéo đến f170, dư 2 frame sau khi phụ đề tắt và lấn 1 frame sang S05. Các câu còn lại lệch trong ±1 frame hoặc phụ đề nán lại sau tiếng
- Khẩu hình: S01 có tiếng từ f3, mõm Bò mở từ f10 (trễ khoảng 7 frame = 0.29 s). S04 và S07 lệch 0 frame. Ở S10 mõm mở trước tiếng 1–2 frame và khép ở f380, trong khi tiếng hết ở f379
- Khoảng lặng: im tuyệt đối từ f282 đến f361. Từ hết 'uhuh' (f277) đến 'lát' (f364) là 3.58 s (silencedetect 11.56–15.14 s)
- Chữ 'ok' hết ở f395, nhạc outro vào ngay f396 (khoảng −13 dB chỉ sau 10 ms): không có frame nghỉ nào sau Punch 2
- Tốc độ đọc phụ đề: L06 22.4, L12 21.5, L10 21.0, L07 20.0, L09 19.2 ký tự/giây. 7 câu hiện dưới 20 frame. Giữa L06 và L07 phụ đề tắt đúng 1 frame (f144)

### TL-1 · Trung bình · S07 f238: mắt Bò nhắm hờ 1 frame ngay đầu câu Punch 1

- **Vị trí:** f238 (9.875 s), S07, chỗ nối S07a (f231–237) với S07b (f238–260)
- **Bằng chứng:** Chênh so với frame trước 6.96, so với frame sau 6.81, trung vị lân cận 1.38. Trong khi đó f237 so với f239 chỉ chênh 2.41, nên f238 là 1 frame lạc. Nhìn ảnh: f237 mắt tròn, f238 mí sụp nửa chừng, f239 mắt lại tròn. Kiểm bản Rau-cau-done (30fps) thấy n297 cũng nhắm hờ. Bảng cắt ghi S07b bắt đầu từ giây 4.290 của G3, mà theo nhật ký, mắt chỉ mở tròn trong khoảng 4.17–4.33 s.
- **Chi tiết:** Lỗi nằm ở chỗ nối hai đoạn trong S07 (đoạn 7 frame lấy từ cuối lượt render nối với đoạn nói ở 4.29 s). Frame đầu của đoạn nói rơi đúng lúc mắt đang mở dần, nên mắt nhảy theo kiểu tròn, nửa nhắm, rồi tròn lại trong 3 frame. Lỗi rơi đúng vào lúc bắt đầu câu 'cái mày chọn rau câu?', dễ bị đọc thành một cái giật mắt. Lỗi vẫn còn trong bản chốt.
- **Đề xuất:** Dời điểm vào S07b sang ≥4.33 s, hoặc thay f238 bằng bản sao f239. Mõm mở ở f238 trùng lúc tiếng vào, nên khi sửa cần giữ mốc tiếng ở f238.
- **Soát chéo (đã soát: đúng):** Đo Y MAD ở độ phân giải gốc: f238 chênh f237 là 8.68, chênh f239 là 7.32; f237 chênh f239 là 4.29. Số 2.41 của agent là thang đo khác, nhưng vẫn thấy f238 là frame lạc. Crop 100%: f237 mắt tròn hẳn, f238 mí trên sụp khoảng 1/3 và hình mềm (nhòe), f239 mắt tròn lại. Đã kiểm nguồn G3_t1_1.mp4: ở 4.2917 s mắt đang mở dần (còn mí), tới 4.3333 s mới tròn. Vì S07b vào ở 4.290 nên frame đầu của nó rơi đúng lúc mắt đang mở. Nhật ký ghi "mắt tròn 4,17–4,33" là sai: ở 4.25 s mắt vẫn còn nửa nhắm. Tiếng vào ở f238 (−13.2 dBFS, f237 là −36). Bản chốt ở n0=297 cũng nhắm hờ. Đây là CÙNG một lỗi với NV-5. Ảnh: C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/SOAT/s07_mat_100pct_f237-239.jpg, .../SOAT/g3_mat_4.12.jpg, .../SOAT/done_mat_n294-299.jpg

![](anh/TL_TL_S07_cat_nhay_f236-f241.jpg)

![](anh/TL_TL_khopmieng_S07_Bo_f232-f261.jpg)

![](anh/TL_TL_S07_nhay_mat_ban_done_30fps.jpg)

### TL-2 · Trung bình · S01: tiếng 'Duma…' vang lên khi mõm Bò còn ngậm (trễ khoảng 7 frame)

- **Vị trí:** f3–f9 (0.08–0.38 s), S01
- **Bằng chứng:** RMS dải giọng từ 0.08 s (f3) đã ở mức −22 đến −25 dB, lên đỉnh −11.8 dB ở f9. Ảnh từng frame f1–f16: mõm ngậm từ f1 đến f9, f10 hé, f11–f15 mở rộng. Sau đó mõm mấp máy liên tục đến f48 và khép ở f50, khớp với lúc tiếng 'luôn' hết (khoảng f48).
- **Chi tiết:** Câu mở clip có khoảng 7 frame (0.29 s) tiếng mà mõm không động. Phần 'biết làm rau câu luôn' sau đó khớp. Ở S02 (không thuộc 4 câu được giao) mỏ Vịt ngậm từ f52 đến f56 và mở từ khoảng f57–58, trong khi tiếng vẫn chạy liền. Nhật ký render ghi mỏ Vịt trễ khoảng 3 frame. Không xác định được câu L03 bắt đầu ở frame nào, nên độ trễ ở S02 chưa chắc.
- **Đề xuất:** Có thể lấy S01 sớm hơn trong clip G1 (bỏ những frame mõm ngậm), hoặc dời hình S01 lên vài frame, nhưng như vậy S01 không còn đủ 51 frame. Cũng có thể chấp nhận vì Bò ở trung cảnh, mặt khá nhỏ. Việc này cần người xem duyệt.
- **Soát chéo (đã soát: đúng):** RMS dải 250–4000 Hz từng frame: f1–2 khoảng −79 dB, f3 −25.0, f4 −26.0, f5 −27.2, f6 −29.2, f7 −22.8, f8 −17.0, f9 −14.2. Mô tả ghi đỉnh −11.8 ở f9, tôi đo −14.2; chênh do chọn dải lọc, không đổi kết luận. 1.3 ghi L01 'Duma' ở f1–15. Tự crop mặt Bò f1–f16: mõm ngậm f1–f9, hé ở f10, mở từ f11. Tiếng đi trước khẩu hình khoảng 7 frame (f3–f9, 0.29 s), đúng. Ở S02, tiếng chạy liền từ f44 đến f62, không có chỗ trũng rõ, nên đúng là không xác định được L03 bắt đầu ở đâu. Ảnh: evidence/SOAT_DL/tl_S01_mouth_f1-16.png (nhãn trong ảnh là chỉ số 0-based).

![](anh/TL_TL_khopmieng_S01_Bo_f1-f16_moi_frame.jpg)

![](anh/TL_TL_khopmieng_S01_Bo_f2-f56.jpg)

![](anh/TL_TL_khopmieng_S02_Vit_f52-f82.jpg)

### TL-3 · Thấp · Ranh giới L01/L02/L03 chưa chắc, phụ đề L02 và L03 có thể bật trễ

- **Vị trí:** f1–f80 (0–3.33 s), S01–S02
- **Bằng chứng:** Tiếng nói liền từ f3 đến f78, chỉ trũng ngắn ở f22 (−30 dB), f32 (−37 dB) và f63 (−33 dB). Tiếng vẫn chạy qua f49–53, đúng khoảng không có phụ đề giữa L02 và L03 (−16 đến −18 dB). Whisper (large-v3-turbo, mốc từng chữ, mốc thô) cho 'Má' 0.09–0.23 s, 'biết' 0.23–0.66 s (f6–16), 'khi' 2.00 s (khoảng f49).
- **Chi tiết:** Nếu mốc Whisper đúng, chữ 'biết' bắt đầu trước khi phụ đề L02 bật (f16) khoảng 5–10 frame, và chữ 'khi' bắt đầu trước khi phụ đề L03 bật (f53) khoảng 3–4 frame. Mốc chữ của Whisper không đủ chính xác đến từng frame, nên đây chỉ là dấu hiệu, chưa phải kết luận. Hồ sơ cũng đang ghi câu hỏi #4 số 4 là chờ người nghe f1–80.
- **Đề xuất:** Cho người nghe f1–80 để chốt ranh giới câu. Nếu đúng như Whisper thì dời L01 thành khoảng f1–5, cho L02 bật sớm hơn và L03 bật từ khoảng f50.

![](anh/TL_TL_timeline_phude_giong_cat.png)

![](anh/TL_TL_timeline_tung_frame.csv)

### TL-4 · Thấp · L04 phụ đề trễ 2 frame; đuôi tiếng L07 dư 2 frame, lấn sang S05

- **Vị trí:** L04 f86–88; L07 f169–170, cắt S04→S05 ở f170
- **Bằng chứng:** Đo năng lượng 10 ms: L04 bắt đầu ở 3.555 s, tức trong f86 (frame cuối S02, lúc đang hiện hai nhân vật). Phụ đề đến f88 mới bật, trễ khoảng 70 ms. Tiếng L07 ở f169 còn −20 dB, f170 còn −22 dB, đến 7.09 s mới xuống −39 dB, trong khi phụ đề tắt sau f168 và f170 đã là S05 (cận Bò).
- **Chi tiết:** Hai chỗ đều vượt sai số ±1 frame của 1.3 một chút. Người xem bình thường khó nhận ra. Các câu L05, L06, L08–L13 đều khớp: phụ đề bật trong ±1 frame so với tiếng, tắt cùng lúc hoặc nán lại sau tiếng 2–5 frame.
- **Đề xuất:** Cho L04 bật từ f87 (đầu S03) và kéo L07 tắt đến f169 (hết S04), vẫn không vượt điểm cắt.

![](anh/TL_TL_timeline_tung_frame.csv)

### TL-5 · Thấp · Phụ đề nhỏ khi xem dọc trên điện thoại; vài câu chạy nhanh; tắt 1 frame ở f144

- **Vị trí:** Toàn bộ phụ đề f1–395; khoảng trống f144
- **Bằng chứng:** Phụ đề Arial cỡ 57 px (5.3% chiều cao khung), viền 3 px đen 75%, bóng 3 px. Phần chữ có nét lên cao đo được khoảng 40 px; thân chữ thường ước khoảng 30 px theo tỉ lệ Arial. Trên điện thoại rộng khoảng 65 mm cầm dọc, khung 16:9 cao khoảng 36 mm, nên thân chữ chỉ cao khoảng 1 mm. Tốc độ đọc: L06 22.4, L12 21.5, L10 21.0, L07 20.0, L09 19.2 ký tự/giây. Giữa L06 (hết f143) và L07 (bật f145) phụ đề tắt đúng 1 frame. Sau dải chữ ở S03, S05, S07 có khoảng 19% điểm ảnh sáng (Y ≥ 180), nhưng nhìn ảnh vẫn đọc được nhờ viền.
- **Chi tiết:** Ở 1080p xem trên màn hình lớn thì chữ rõ, nằm trong vùng an toàn (cách đáy khoảng 74 px). Câu dài nhất rộng 520 px, vừa trong khung dọc 9:16 rộng 607 px. Tuy vậy, khi cắt khung dọc thì dải chữ y ≈ 945–1006 sẽ nằm sát đáy, nên phải dời lên như handoff #6 của 1.3 đã ghi. Câu chạy nhanh vì bám theo tiếng nói nhanh, không phải do đặt mốc sai. Tắt 1 frame giữa hai câu dễ gây cảm giác chữ nháy.
- **Đề xuất:** Nối L06 đến f144 để bỏ chỗ tắt 1 frame (vẫn trong sai số ±1). Nếu đăng chủ yếu cho người xem trên điện thoại, cân nhắc tăng cỡ chữ lên khoảng 70–80 px. Với bản 9:16 thì dời phụ đề vào trong khung, cao hơn đáy.

![](anh/TL_TL_phude_13cau_crop.png)

### TL-6 · Thấp · Punch 2: nhạc outro vào ngay sau 'ok', không có frame nghỉ

- **Vị trí:** f392–f397 (16.33–16.50 s), từ S10 sang outro
- **Bằng chứng:** Âm tiết cuối của 'ok' kéo đến f395 (16.44 s còn −20 dB, 16.45 s còn −26 dB). Nhạc outro đã lên −18 dB ở 16.46 s và −13 dB ở 16.47 s, đúng frame cắt hình f396. Hình S10 cũng kết thúc ở f395.
- **Chi tiết:** Mốc này đúng kế hoạch (1.3 cũng đặt end card ngay ở f396). Hệ quả là tiếng cuối của câu đùa bị nhạc chồng lên và không còn nhịp dừng sau Punch 2. Ghi chú thêm: khoảng lặng f282–361 là im tuyệt đối (−∞ dB) trong 80 frame, đúng kịch bản, nhưng hiện chưa có nhạc nền 4.2.
- **Đề xuất:** Tùy người dùng: có thể giữ thêm vài frame mặt Bò cuối S10, hoặc lùi nhạc outro khoảng 6–12 frame. Cách này không thêm chi tiết nào vào kịch bản.

![](anh/TL_TL_timeline_phude_giong_cat.png)

### TL-7 · Thông tin · Điểm cắt và độ dài shot đúng 1.2, lệch 0 frame; f110 là cắt thật

- **Vị trí:** f52, 87, 110, 170, 207, 231, 261, 287, 332, 396
- **Bằng chứng:** scdet: f52 17.89, f87 19.87, f110 20.38, f170 20.56, f207 21.08, f231 21.22, f261 23.97, f287 26.31, f332 20.37, f396 31.85. Các frame khác trong shot đều ≤2.59. Xem ảnh: f109 là cận Bò, f110 là cận Vịt. frames.csv cho thấy f110 là I-frame nhưng key_frame=0 (không phải IDR), tổng cộng 11 I-frame. Bản Rau-cau-done (30fps) có các điểm cắt ở 2.133 / 3.6 / 4.567 / 7.067 / 8.6 / 9.6 / 10.833 / 11.933 / 13.8 / 16.433 s, tức cùng dòng thời gian, chỉ làm tròn sang frame 30fps.
- **Chi tiết:** Độ dài shot: S01 51, S02 35, S03 23, S04 60, S05 37, S06 24, S07 30, S08 26, S09 45, S10 64 frame, outro f396–467 dài 72 frame (3.0 s). Bảng cắt còn có các chỗ nối hai đoạn trong cùng shot: f56 (S02), f125 và f145 (S04), f238 (S07), f365 và f379 (S10, đổi tốc độ). Chênh frame liền kề ở các chỗ này là 1.72, 0.29, 1.39, 6.96, 0.86, 1.72; chỉ f238 nổi lên bất thường (xem TL-1). Việc f110 không phải IDR chỉ ảnh hưởng tới tua nhanh, không phải lỗi hình.
- **Đề xuất:** Không cần sửa.

![](anh/TL_TL_cat_S03_S04_f109_f110.jpg)

![](anh/TL_TL_timeline_phude_giong_cat.png)

### TL-8 · Thông tin · Đứng hình f281–286 do nguồn Seedance tự đứng yên, không phải frame đệm

- **Vị trí:** f281–286 (11.667–11.917 s), 6 frame cuối S08
- **Bằng chứng:** Chênh giữa các frame liền kề ở f282–286 là 0.04–0.12. Bản hình gốc 480p cũng có đúng đoạn này (0.04–0.13). S08 lấy từ giây 0.670–1.753 của G5_t1_1.mp4 (24fps, 97 khung), tốc độ ×1.0003, nên không cần tpad. Các khung nguồn tương ứng (36–41) cũng chỉ chênh 0.08–0.19. Các frame không trùng tuyệt đối với nhau.
- **Chi tiết:** Sau tiếng 'uhuh', Vịt dừng nhai khoảng 0.25 s rồi cắt sang S09. Đây là nhịp dừng tự nhiên của clip render, không do upscale hay ghép sinh ra. Tương tự, f232–237 (đầu S07, mắt tròn sững sờ) và phần lớn S05 gần như đứng yên là đúng diễn xuất (Bò nghe, ngậm mõm suốt L08).
- **Đề xuất:** Không cần sửa.

![](anh/TL_TL_S05_Bo_nghe_L08_f170-f206.jpg)

![](anh/TL_TL_timeline_tung_frame.csv)

### TL-9 · Thông tin · Frame lặp và frame bị bỏ do đổi tốc độ: chỉ f155 xác nhận lặp, chưa thấy giật

- **Vị trí:** f155 (S04c); các đoạn S02a f52–55, S03, S04b, S07b, S09, S10b
- **Bằng chứng:** Bản gốc 480p: f146–154 khớp với khung nguồn G4 51–59. f155 chênh 0.02, tức trùng f154, trong khi nguồn lúc đó chuyển động 0.31–0.44. f156 tiếp tục với khung nguồn 60. Hệ số tốc độ theo bang_cat_v002: S02a ×2.16, S07b ×1.43, S04b ×1.28, S10b ×1.24, S03 ×1.165, S09 ×1.067, S04c ×0.95. Bản upscale khớp từng frame với bản gốc 480p (trong các shot có chuyển động, ghép đúng nhất luôn là cùng chỉ số frame).
- **Chi tiết:** Các đoạn tăng tốc bỏ bớt frame nguồn, ví dụ S07b khoảng 10 khung, S02a khoảng 5 khung. Không thấy đỉnh chênh bất thường nào ngoài f238 (f251 chênh 3.41 là lúc mõm Bò há rộng). Một frame lặp ở f155 nằm giữa câu L07 (42 ms), gần như không nhận ra.
- **Đề xuất:** Không cần sửa.

![](anh/TL_TL_timeline_tung_frame.csv)

### TL-10 · Thông tin · Phụ đề 13/13 câu đúng chữ, đúng mốc 1.3, cố định giữa dưới

- **Vị trí:** f1–395
- **Bằng chứng:** Đếm điểm ảnh trắng có viền tối trong dải y = 910–1060: L01 f1–15, L02 f16–49, L03 f53–80, L04 f88–106, L05 f113–124, L06 f129–143, L07 f145–168, L08 f184–206, L09 f209–228, L10 f237–260, L11 f268–280, L12 f365–383, L13 f384–395, đều trùng bảng 1.3, lệch 0 frame. Tâm chữ x = 959–961 px, chân chữ y = 996. Không câu nào vắt qua điểm cắt, và không có phụ đề trong outro. Ảnh cắt 13 câu: duma / biết làm rau câu luôn / khi dễ tao mạy / làm nhiều dữ he / ừ / bác sĩ kêu tao / phải ăn rau nhiều vô / rau gì cũng được / phải ăn nhiều vô / cái mày chọn rau câu? / uhuh / lát cho miếng nha / ok.
- **Chi tiết:** Chữ đúng cột 'Phụ đề trên hình' của 1.3, đúng chính tả và dấu (có 'mạy' như hồ sơ dặn), viết thường. Vị trí theo chỉ đạo mới của người dùng (cố định phía dưới), khác dòng 'đặt cạnh người nói' trong khóa cũ của 1.3. Tổng clip 467 frame có outro 3 s, khác con số 431 frame và end card f396–431 ghi trong 1.3. Đây là chênh lệch hồ sơ, không phải lỗi hình.
- **Đề xuất:** #1 nên cập nhật 1.3 cho khớp: phụ đề cố định phía dưới, outro 3 s, tổng 467 frame.

![](anh/TL_TL_phude_13cau_crop.png)

![](anh/TL_TL_timeline_phude_giong_cat.png)

### TL-11 · Thông tin · Khớp miệng tốt ở S04, S07, S10; câu Vịt nói ngoài khung không làm mõm Bò động

- **Vị trí:** S04 f124–147, S05 f170–206, S07 f232–261, S10 f360–395
- **Bằng chứng:** S04 'bác sĩ kêu tao': mỏ Vịt mở ở f129, đúng lúc tiếng vào (f129); khép ở f143–144, đúng chỗ trũng −32 dB ở f144; mở lại ở f145 cho L07. S07 'cái mày chọn rau câu?': mõm mở ở f238 (tiếng vào f238), khép ở f256 (tiếng hết f257). S10 'lát cho miếng nha': mõm mở ở f362–363, sớm 1–2 frame so với tiếng (vào 15.14 s, tức f364); khép thành nụ cười ở f380 (tiếng hết f379). L13 'ok' (f386–395) và L08 (f184–206) là Vịt nói ngoài khung: mõm Bò ngậm suốt.
- **Chi tiết:** Lỗi 'mõm dư 5–6 frame cuối câu' ghi trong nhật ký lượt render S10 không còn trong bản dựng này. Mõm mở sớm hơn tiếng 1–2 frame là chấp nhận được.
- **Đề xuất:** Không cần sửa.

![](anh/TL_TL_khopmieng_S04_Vit_f124-f147.jpg)

![](anh/TL_TL_khopmieng_S07_Bo_f232-f261.jpg)

![](anh/TL_TL_khopmieng_S10_Bo_f360-f395.jpg)

![](anh/TL_TL_S05_Bo_nghe_L08_f170-f206.jpg)

### TL-12 · Thông tin · Nhịp hài 5 đoạn giữ đúng mốc kế hoạch

- **Vị trí:** Setup f1–86, Build f87–230, Punch 1 f231–286, khoảng lặng f287–360, Punch 2 f361–395
- **Bằng chứng:** Ranh giới các nhịp trùng với điểm cắt đo được (f87, f231, f287). Punch 1: S07 giữ mặt sững sờ 7 frame (f231–237), rồi câu bóc mẽ ở f238–257, rồi 'uhuh' ở f267–277. Khoảng lặng: im tuyệt đối f282–361, tính từ hết 'uhuh' đến 'lát' là 3.58 s, gồm S09 gật gù (f287–331) và S10 nín im (f332–361). Punch 2: mõm bắt đầu mở ở f362, 'lát cho miếng nha' ở f364–379, 'ok' ở f386–395.
- **Chi tiết:** Độ dài các nhịp: Setup 3.58 s, Build 6.00 s, Punch 1 2.33 s, khoảng lặng 3.08 s theo hình (3.58 s theo tiếng), Punch 2 1.46 s, outro 3.00 s. Bản dựng giữ nguyên cấu trúc nhịp của kịch bản. Hai điểm trừ duy nhất là cú giật mắt ở f238 (TL-1) và việc không có frame nghỉ sau 'ok' (TL-6).
- **Đề xuất:** Không cần sửa cấu trúc nhịp.

![](anh/TL_TL_timeline_phude_giong_cat.png)

## Xóa dấu ✦ Google Flow

Dấu ✦ của Google Flow đã được xóa ở toàn bộ 395/395 frame phần hình (f1–395, cả 10 shot). Tôi không tìm thấy dấu ✦ hay watermark nào còn sót ở 4 góc trong cả 467 frame, kể cả outro. Cách xóa là inpaint theo mặt nạ đúng hình ngôi sao, mỗi shot một mặt nạ cố định; không phải delogo hay làm mờ cả khung chữ nhật. Vùng sửa ổn định theo thời gian, không nhấp nháy, không bị "dính màn hình" vì nền ở góc này đứng yên trong mọi shot. Lỗi đáng sửa nhất là vết lộ ở S04 và S06 (thanh sáng bị "thắt nơ", có khía tối, 84 frame); S09 còn một đốm tối nhỏ và một mảng sáng phẳng; cả hai vết vẫn còn nguyên trong bản chốt Rau-cau-done. Bước xóa nằm ở bản xoa_logo; bản xoa_logo_outro và F chỉ mang theo, F khác xoa_logo chỉ ở mức nhiễu nén lại.

**Số liệu chính**

- Vùng sửa là mặt nạ hình ✦, cố định trong từng shot. Hộp bao chung của các shot: x=1712, y=860, w=133, h=142. Shot điển hình khoảng 70×70 tại (1728–1730, 877–880); S08 là (1711,861,70×68); S09 là (1754,919,91×83); S10 là (1730,877,79×73)
- Có sửa ở 395/395 frame f1–395. Outro f396–467 không có ✦ và không bị sửa
- Mỗi frame đổi 1.530–2.700 điểm ảnh, tức khoảng 35–55% diện tích hộp bao: sửa theo hình sao, không phải cả khung chữ nhật
- Chênh |cũ−mới| trong hộp 150×150 tại (1700,855) là 2,4–9,1/255 tùy shot; phần còn lại của khung chỉ 0,64–1,42 (gấp 2,7–8,9 lần)
- Độ giống hình sao tại đúng vị trí (NCC): bản cũ 0,29–0,95, bản mới −0,20 đến 0,22 ở mọi frame, không frame nào bị sót
- Chênh giữa hai frame liền nhau trong vùng sửa 0,03–0,38/255, vòng nền ngay bên ngoài 0,04–0,45 (tỉ lệ 0,40–1,15); cao nhất 1,59 ở f371. Dấu ✦ gốc tự thay đổi tới 16,1 (f41) và 15,0 (f349)
- Độ sắc (gradient) trong vùng sửa so với vòng ngoài: S01 0,61 lần, S02 0,63 lần (mịn hơn nền); S04/S06 1,56 lần, S09 1,46 lần (có vệt thừa)
- Bước xóa nằm ở bản xoa_logo: chênh vùng logo giữa xoa_logo và F là 0,47, giữa bản cũ và xoa_logo là 5,79. F trùng từng bit với xoa_logo_outro ở f1–346; ở f347–395 PSNR 48,6–69,3 dB
- Vết lộ: S04+S06 gồm 84 frame (3,5 s), S09 gồm 45 frame (1,9 s); cả hai vẫn còn trong Rau-cau-done

### LG-1 · Trung bình · S04 và S06: vết sửa lộ, thanh sáng bị "thắt nơ" và có khía tối

- **Vị trí:** S04 f110–169 và S06 f207–230 (84 frame, khoảng 4,58–6,33 s và 8,58–9,58 s); vùng x1729–1799, y877–947; khía tối ở x1763–1768, y878–886
- **Bằng chứng:** Ảnh đã xem: evidence/LG/crop_S04.jpg, crop_S06.jpg, zoom3x_S01_S02_S03_S04.png (f140), zoom3x_S06_S08_S09_S10.png (f219), zoom6x_vet_sot_S09_S08_S04.png, ti_le_100pt_S04_S08_S09_S10.png (cỡ 100%), so_F_voi_ban_chot_done_goc_duoi_phai.png. Gradient trong vùng sửa 9,92, vòng ngoài 6,34 (gấp 1,56 lần); độ giống hình sao còn 0,14 (shot khác ≤0,06 hoặc âm).
- **Chi tiết:** Nền ở đây là thanh sáng bị nhòe ngoài tiêu cự. Phần lấp tạo một đường nối dọc ngay trục giữa ngôi sao cũ, một khía tối hình chữ V ở chỗ đỉnh trên của sao, và các vệt xòe ở mép dưới thanh. Ở cỡ 100% vẫn thấy thanh bị gấp khúc, giống hình nơ. Vết này đứng yên suốt hai shot. Bản chốt Rau-cau-done (t=5,80 s và 9,10 s) còn nguyên vết.
- **Đề xuất:** Làm lại riêng S04/S06. Nền đứng yên (chênh giữa hai frame 0,03–0,12), nên có thể vẽ một tấm nền sạch từ một frame, kéo liền dải sáng theo hướng của thanh, rồi phủ lên cả 84 frame qua mặt nạ ✦ có viền mềm 3–4 px.
- **Soát chéo (đã soát: đúng một phần):** Sai mốc giây của S04. S04 là f110–169, tức 4.54–7.04 s, không phải 4.58–6.33 s. S06 f207–230 = 8.58–9.58 s thì đúng. Phần còn lại giữ nguyên. — scdet xác nhận các điểm cắt 110/170/207/231. Đã tự xem crop phóng 3 lần f140 và f219, so F với bản thô chưa xóa logo. Có đường nối dọc ở x≈1765, khía tối hình V ở đỉnh, y≈880. Thanh sáng bị gấp khúc như hình nơ, ở cỡ 100% vẫn thấy chỗ gãy. Vết đứng yên: hiệu giữa hai frame vùng 70×70 trong S04 trung bình 0.075, lớn nhất 0.72. Rau-cau-done ở 5.80 s và 9.10 s còn nguyên vết. Mức trung_binh hợp lý. Ảnh: evidence/SOAT_DL/lg_raw_vs_F_f140_f219_3x.png, lg_F_f140_100pct.png, lg_done_580_910.png.

![](anh/LG_zoom3x_S01_S02_S03_S04.png)

![](anh/LG_zoom6x_vet_sot_S09_S08_S04.png)

![](anh/LG_ti_le_100pt_S04_S08_S09_S10.png)

![](anh/LG_so_F_voi_ban_chot_done_goc_duoi_phai.png)

![](anh/LG_crop_S06.jpg)

### LG-2 · Thấp · S09: mặt nạ rộng và méo, để lại đốm tối và một mảng sáng phẳng trên mặt bàn

- **Vị trí:** S09 f287–331 (45 frame, 11,96–13,79 s); vùng x1754–1844, y919–1001; đốm tối ở x1757–1760, y948–957; mảng sáng ở x1787–1815, y988–1002
- **Bằng chứng:** Ảnh đã xem: evidence/LG/crop_S09.jpg (f287, f310, f331), zoom3x_S09_vung_lap_rong.png, zoom6x_vet_sot_S09_S08_S04.png, so_F_voi_ban_chot_done_goc_duoi_phai.png (t=12,90 s). Mặt nạ S09 có 2.253 điểm ảnh, các shot khác 1.588–1.932 (trừ S10 là 2.478). Gradient trong vùng 13,32, vòng ngoài 9,15.
- **Chi tiết:** Ở S09, ngôi sao nằm phối cảnh trên mặt bàn và chóp trên chồm qua mép bàn, nên vùng lấp rộng và không đều. Phần lấp sinh ra một đốm xám tối khoảng 3×9 px mà bản cũ không có, một mảng sáng phẳng có cạnh thẳng khoảng 28×14 px, và làm đứt vân gỗ. Ở cỡ 100% khó thấy, phóng 2x thì rõ. Bản Rau-cau-done còn nguyên.
- **Đề xuất:** Nền đứng yên, nên chỉ cần xóa đốm tối và làm mềm mảng sáng bằng cách sao một mẩu vân gỗ ngay bên cạnh, áp chung cho cả 45 frame.

![](anh/LG_zoom3x_S09_vung_lap_rong.png)

![](anh/LG_crop_S09.jpg)

![](anh/LG_zoom6x_vet_sot_S09_S08_S04.png)

### LG-3 · Thấp · Vài vết nhỏ chỉ thấy khi phóng to (S01, S02, S08, S10, gạch S03/S05/S07)

- **Vị trí:** S01 f1–51 và S02 f52–86: vùng x1728–1799, y880–948. S08 f261–286: chóp phải ở x1776–1778, y891–894. S10 f332–395: mép lá ở chỗ đỉnh trên của sao. S03/S05/S07: mạch vữa ngang ở khoảng y≈882
- **Bằng chứng:** Ảnh đã xem: zoom4x_kieu_lap_S01_S03_S10.png, zoom3x_S06_S08_S09_S10.png, zoom6x_vet_sot_S09_S08_S04.png, crop_S01/S02/S03/S08/S10.jpg. Ở S01, gradient trong/ngoài là 1,86/3,04 và độ lệch chuẩn 6,47/8,36; ở S02 là 0,92/1,47.
- **Chi tiết:** S01 và S02: phần lấp mịn hơn nền, mất hạt và vân sàn, phóng 3x mới thấy một ô hình thoi hơi mờ hơn. S08: còn một mẩu sáng 3–4 px ở chóp phải sao cũ, sát cạnh sọc sáng sẵn có của vật thể. S10: mép lá ở chỗ đỉnh sao hơi gãy. Gạch S03/S05/S07 được nối khá tốt, chỉ có mạch vữa ngang hơi lệch bậc. Ở cỡ 100% không thấy, và không thấy lệch màu.
- **Đề xuất:** Không bắt buộc sửa. Nếu đã làm lại LG-1 thì có thể thêm chút hạt nhiễu cho vùng S01/S02 khớp với nền.

### LG-4 · Thông tin · Vùng đã sửa, các frame có sửa, và không có frame nào bị sót

- **Vị trí:** f1–395, góc dưới phải; hộp bao chung x=1712, y=860, w=133, h=142
- **Bằng chứng:** evidence/LG/vung_sua_theo_shot.txt, chenh_tung_frame_T24.csv, ban_do_chenh_trung_binh_theo_shot_x8.png, ti_le_frame_chenh_tren12_toan_khung.png, chenh_toan_khung_x8_10_shot.png (đã xem). Hộp bao theo shot, ngưỡng chênh trung bình >12: S01 (1730,880,69×67); S02 (1728,880,71×68); S03 (1728,880,70×71); S04 (1729,877,70×70); S05 (1728,880,70×72); S06 (1730,877,68×71); S07 (1727,880,71×72); S08 (1711,861,70×68); S09 (1754,919,91×83); S10 (1730,877,79×73).
- **Chi tiết:** Mọi frame f1–395 đều có vùng khác bản chưa xóa: 1.530–2.700 điểm ảnh lệch quá 8. Ngoài vùng ngôi sao, khung hình chỉ có nhiễu nén lại (viền nhân vật, phụ đề rất mờ). Độ giống hình sao tại chỗ ở bản mới ≤0,22 ở mọi frame, kể cả f41–51 lúc ✦ gốc mờ dần và f332–395 lúc ✦ gốc phập phồng, nên không frame nào lọt dấu.
- **Đề xuất:** Không cần làm gì.

![](anh/LG_ban_do_chenh_trung_binh_theo_shot_x8.png)

![](anh/LG_chenh_toan_khung_x8_10_shot.png)

![](anh/LG_ti_le_frame_chenh_tren12_toan_khung.png)

### LG-5 · Thông tin · Ổn định theo thời gian: không nhấp nháy, không bị "dính màn hình"

- **Vị trí:** Cả 10 shot, vùng sửa so với vòng nền cách mép mặt nạ 6–20 px
- **Bằng chứng:** evidence/LG/on_dinh_thoi_gian.txt. Chênh giữa hai frame liền nhau trong vùng sửa 0,03–0,38/255, vòng nền 0,04–0,45; tỉ lệ theo shot 0,40–1,15; frame lệch nhất là f371 với 1,59. Ở bản cũ, chính dấu ✦ thay đổi tới 16,1 (f41) và 15,0 (f349).
- **Chi tiết:** Nền ở góc dưới phải đứng yên trong cả 10 shot (vòng nền chỉ đổi ≤0,48/255 mỗi frame), nên một mảng vá đứng yên không gây lệch nhịp với nền. Vùng sửa không nhấp nháy hơn nền, kể cả khi dấu ✦ gốc mờ dần (S01) hay phập phồng (S10).
- **Đề xuất:** Không cần làm gì.

### LG-6 · Thông tin · Quét đủ 467 frame: không còn ✦ hay watermark ở 4 góc, kể cả outro

- **Vị trí:** f1–467, các góc TL/TR/BL/BR (mỗi góc 1/4 rộng × 1/3 cao)
- **Bằng chứng:** So mẫu ngôi sao (NCC, ở 1/4 độ phân giải) trên cả 467 frame. Ở góc dưới phải của F, điểm cao nhất chỉ ngang mức nền tự nhiên (0,54–0,74, đều trúng chi tiết nền như đốm sáng nhòe ở S10). Ở bản cũ, chính dấu ✦ đạt 0,66–0,95 ở 8/10 shot. Ảnh đã xem: quet_4_goc_S01-S05.jpg, quet_4_goc_S06-S10.jpg, quet_4_goc_outro.jpg (f396, 414, 432, 450, 467).
- **Chi tiết:** Không thấy dấu ✦, chữ Veo hay watermark khác ở cả 4 góc. Outro (nền trắng, nhóm nhân vật, chữ halo club) sạch ở cả 4 góc. Giới hạn: bộ so mẫu không bắt được dấu ✦ ở S08/S09 ngay cả trên bản cũ (sao mờ hoặc nằm phối cảnh), nên hai shot này dựa vào ảnh chênh lệch và mắt xem trực tiếp.
- **Đề xuất:** Không cần làm gì.

![](anh/LG_quet_4_goc_outro.jpg)

![](anh/LG_quet_4_goc_S01-S05.jpg)

![](anh/LG_quet_4_goc_S06-S10.jpg)

### LG-7 · Thông tin · Bước xóa logo nằm ở bản xoa_logo; xoa_logo_outro và F chỉ mang theo

- **Vị trí:** f1–395 của ba bản xoa_logo, xoa_logo_outro và F
- **Bằng chứng:** Chênh trung bình trong hộp logo 150×150: cũ↔xoa_logo 5,79; xoa_logo↔F 0,47; xoa_logo↔xoa_logo_outro 0,47. PSNR từng frame: xoa_logo↔F trung bình 51,7 dB (thấp nhất 47,7). F trùng từng bit với xoa_logo_outro ở f1–346 (346 frame PSNR vô cực); ở f347–395 PSNR 69,3 giảm dần còn 48,6 dB.
- **Chi tiết:** Hai bản outro được nén từ cùng một nguồn với cùng cấu hình. Từ f347 hai bản lệch nhau, nhiều khả năng do bộ nén x264 nhìn trước tới outro khác nhau (chưa chắc), và mức lệch không nhìn thấy được. Phần hình của F đã qua ít nhất 3 lượt nén H.264 (bản chưa xóa → xoa_logo → F), nhưng hao hụt nhỏ (≥47,7 dB). Hồ sơ dự án không ghi lại bước xóa logo: tìm 'xoa_logo' chỉ ra các ghi chú cũ 'chưa xóa dấu Flow'.
- **Đề xuất:** Ghi bước xóa logo (công cụ, mặt nạ từng shot) vào nhat_ky_render.md. Nếu làm lại, nên dựng từ hình lossless hoặc từ bản chưa nén lại, để bớt một lượt nén.

### LG-8 · Thông tin · Đoán phương pháp: inpaint theo mặt nạ hình ✦, mỗi shot một mặt nạ (chưa chắc thuật toán cụ thể)

- **Vị trí:** Toàn bộ f1–395
- **Bằng chứng:** Ảnh chênh lệch đúng hình ngôi sao, viền thêm 1–2 px (ban_do_chenh_trung_binh_theo_shot_x8.png, crop_S01–S10.jpg). Mỗi frame chỉ đổi khoảng 35–55% hộp bao. Số điểm ảnh đổi ổn định ±6% trong từng shot. Gạch S03/S05/S07 được nối tiếp mạch vữa, gradient bằng 1,03 lần nền; S01/S02 mịn hơn nền; S04/S06 có đường nối dọc trục và vệt kéo từ mép vào.
- **Chi tiết:** Không phải delogo hay boxblur, vì hai cách này thay cả một khung chữ nhật, còn ở đây phần ngoài hình sao chỉ có nhiễu nén. Không phải mảng vá dán chạy theo chuyển động: mặt nạ cố định trong từng shot và đặt đúng vị trí sao riêng của S08, S09. Dạng vết (nối tiếp cấu trúc, mịn ở vùng phẳng, đường nối và vệt kéo từ biên vào ở S04/S06) khớp với thuật toán inpaint lan từ biên (kiểu OpenCV Telea/Navier-Stokes) hoặc inpaint AI (kiểu LaMa). Không phân biệt chắc được, vì nền đứng yên nên không biết vá từng frame hay dùng một tấm vá cho cả shot.
- **Đề xuất:** Không cần làm gì. Đây là ghi chú để chọn cách làm lại LG-1/LG-2.

### LG-9 · Thông tin · Dấu ✦ là dấu nguồn gốc AI của Google, khi đăng nên tự gắn nhãn AI

- **Vị trí:** Cả clip
- **Bằng chứng:** seedance_v001/ke_hoach_1000_credit.md dòng 99 và nhat_ky_render.md dòng 102 ghi rằng #6 không tự xóa dấu ✦ vì đó là dấu nguồn gốc AI, việc xử lý do người dùng quyết định.
- **Chi tiết:** Bản này đã bỏ dấu nhìn thấy được. Clip vẫn là nội dung do AI tạo, và TikTok, YouTube đều có nhãn nội dung AI cho người đăng tự bật. Tôi chưa kiểm tra được clip còn mang dấu ẩn nào không.
- **Đề xuất:** Khi đăng, bật nhãn "nội dung AI" của nền tảng.

## Outro 16:9

Outro f396–467 (16,458–19,458s) là video AI 16:9 phủ kín khung, nền trắng, chữ "halo club" đen lông xù chữ thường. Chỉ có 5 nhân vật: mèo, vịt, bò, chó, gà. Thiếu cả 2 con heo, và không phải do khung 16:9 cắt mất: mép khung không có mảnh heo nào, bản outro 9:16 trước đó cũng chỉ có 5 con. Camera đứng yên, không zoom hay pan, chỉ nhân vật cử động, mượt, không giật. Nhạc vào đúng f396 và fade hết trước f467. Lỗi chính: chữ lệch logo chuẩn (pastel, chữ in hoa), không có chữ "Tập 1: Rau câu" theo 1.3, sừng Bò chạm đáy chữ "c", chữ sát mép trên, nét kém hơn bản chốt. "169" nghĩa là thay video 9:16 thu nhỏ đặt giữa khung (bản outro cũ) bằng video 16:9. Bản chốt Rau-cau-done.mp4 đã sửa: đủ 7 con, chữ pastel đúng logo, dùng tiếng của chính video Flow. Nhưng bản chốt có lỗi mới: 2 dấu ✦ Google Flow ở góc dưới phải suốt outro, và cứ 5 frame lặp 1 do đổi 24→30fps.

**Số liệu chính**

- Outro f396–467 = 72 frame = 3,000s (16,458–19,458s), 1920x1080, 24fps; I-frame tại f396 (403 KB); bitrate đoạn outro 7,31 Mb/s (phần chính 8,04)
- Nhân vật: 5/7 (mèo cam, vịt lộn, bò, chó Phú Quốc, gà trống); thiếu heo hồng và heo đen trắng
- Chữ "halo club": khung chữ x386–1545 (rộng 1159 px, tâm lệch +5 px), mép trên y=33 (3,1% chiều cao, nằm ngoài vùng an toàn 5%); không có chữ "Tập 1: Rau câu"
- Khe giữa sừng phải Bò và đáy chữ "c": 0 px ở f396 (cột x≈1128, y≈242), các frame khác 2–6 px
- Độ sáng: YAVG f395 = 90,2 → f396 = 140,7; khoảng 30–31% khung là trắng tuyệt đối (Y gốc ≈ 235)
- Chuyển động: khung chữ giữ nguyên suốt 72 frame (chênh vùng chữ TB 0,20) → không zoom/pan; f397–399 gần đứng (YDIF ≈ 0,1); f400–467 YDIF TB 2,01 (0,71–2,72), không có frame trùng
- Nhạc: vào lúc 16,458s (f396, lệch dưới 10 ms); hợp âm kết khoảng 17,86s (f429–430); fade 18,76–19,46s; tại 19,40s còn −62 dB; peak outro −2,5 dBFS
- Độ nét (thu nhỏ rồi phóng lại về 1080p, so với frame gốc): qua 720p mất 48,7 dB ở bản này, 41,4 dB ở outro bản chốt, 44,8 dB ở S10; qua 540p lần lượt 44,0 / 36,9 / 41,5 dB; blurdetect 6,07 so với 5,33 của bản chốt (số cao hơn = mờ hơn)
- Outro bản cũ: video 9:16 thu nhỏ 608x1080 đặt giữa (cột 656–1263), 2 bên viền trắng Y=248; âm thanh giống bản 169 từng bit (apsnr = inf); f1–395 gần như giống hệt (PSNR TB 59,6 dB)
- Outro bản chốt: 16,433–19,433s ở 30fps; trùng file Outro/Characters_performing_animated_e…_06c386b3_1080p.mp4 (PSNR khoảng 44 dB); 7 nhân vật, chữ pastel; 2 dấu ✦; cứ 5 frame có 1 frame lặp (chênh ≈ 0,05)

### OT-1 · Cao · Bản chốt Rau-cau-done.mp4: outro còn 2 dấu ✦ Google Flow suốt 3 giây

- **Vị trí:** Rau-cau-done.mp4, 16,433–19,433s, góc dưới phải khoảng x1700–1830, y860–980 (đè lên tay chó). Clip đang phân tích (outro169) KHÔNG có lỗi này.
- **Bằng chứng:** Crop góc dưới phải ở 16,433s, 17,933s và 19,400s đều thấy 2 dấu ✦ trắng mờ, còn outro169 ở f396/f431/f467 sạch. Hai dấu này có sẵn trong file nguồn Outro/Characters_performing_animated_e…_06c386b3_1080p.mp4 (và cả bản 9:16), file nguồn khớp outro bản chốt với PSNR khoảng 44 dB.
- **Chi tiết:** Bản chốt thay outro bằng video Flow mới (11-23) nhưng bỏ sót bước xóa logo mà phần chính đã làm. Có 2 dấu chứ không phải 1. Có thể một dấu là ✦ của Flow, dấu kia do AI chép lại từ ✦ có sẵn trong ảnh tham chiếu halo_club_logo.jpg. Đây chỉ là suy đoán, chưa chắc.
- **Đề xuất:** Xóa cả 2 dấu ✦ trong đoạn outro của bản chốt (cùng cách xóa logo đã dùng cho phần chính), rồi xuất lại trước khi đăng.
- **Soát chéo (đã soát: đúng một phần):** Chỉ một trong hai dấu là ✦ Flow phủ cố định: sao mờ, đứng yên ở khoảng x1702–1778, y862–938. Sao đặc chạy theo chân chó (dọc khoảng 60 px), là nội dung do AI vẽ trong cảnh. Vì vậy cách xóa bằng mặt nạ cố định như phần chính chỉ xử lý được sao mờ. Sao đặc cần mặt nạ bám theo chuyển động hoặc sửa từng frame. Mức cao vẫn đúng, nhưng là cho bản chốt Rau-cau-done, không phải F. — Đã xác nhận Rau-cau-done f494–583 (16.433–19.433 s) có 2 sao ở x1700–1830, y860–1010. F f396–467 sạch, trung bình 72 frame không thấy dấu. File nguồn 16:9 (24fps, 72 frame) có sẵn cả 2 sao. Bản nguồn 9:16 (Characters_dancing…_db2360c8, 1080×1920) có 1 ✦ đứng yên. Đổi nguồn sang 30fps rồi so với bản chốt: PSNR Y trung bình 36.2 dB, lớn nhất 44.4 dB, nên 'khoảng 44 dB' chỉ đúng với frame khớp tốt nhất. Logo tham chiếu có ✦ ở góc dưới phải, ủng hộ giả thuyết AI chép lại sao. Ảnh: evidence/SOAT_DL/ot_done_br.png, ot_done_br_grid8.png, outro_src_br_tmix72.png, outro_916_f31_vs_tmix.png.

![](anh/OT_OT_02_goc_duoi_phai_dau_flow.jpg)

![](anh/OT_OT_11_dau_flow_co_san_trong_nguon_11-23.jpg)

### OT-2 · Trung bình · Thiếu 2 con heo trong ảnh nhóm, không phải do khung 16:9 cắt

- **Vị trí:** Toàn bộ outro f396–467
- **Bằng chứng:** Chỉ có mèo, vịt, bò, chó, gà. Mép trái chỉ có đuôi mèo và tay Bò, mép phải chỉ có đuôi gà, không có mảnh hồng hay đen-trắng nào của heo. Ở giữa, Vịt đứng sát Bò, chó đứng sát Bò, không còn chỗ trống. Outro 9:16 trước đó cũng chỉ có 5 con. Hai nguồn 11-23 trong Halo_Cub/Outro và bản chốt có đủ heo đen ở giữa Vịt và Bò, heo hồng ở giữa Bò và chó.
- **Chi tiết:** Hai con heo không có trong chính video AI ngay từ đầu, kể cả bản 9:16. Đổi sang 16:9 không làm mất chúng. Ảnh nhóm của series chỉ có 5/7 thành viên. Bản chốt đã sửa.
- **Đề xuất:** Nếu còn dùng bản này thì thay outro bằng nguồn 11-23 đủ 7 con. Lần sau kiểm tra đếm đủ thành viên trước khi ghép.
- **Soát chéo (đã soát: đúng):** Outro của F ở n0=395/439/466 chỉ có mèo, Vịt, Bò, chó, gà, không có heo. Bản outro trước (xoa_logo_outro, f440) là khung 9:16 đặt giữa khung 16:9, cũng chỉ 5 con. Hai nguồn trong Halo_Cub/Outro (1080x1920 và 1920x1080, mỗi file 3 s) và Rau-cau-done đều có heo đen giữa Vịt và Bò, heo hồng giữa Bò và chó. Ảnh: C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/SOAT/ot_F.jpg, .../SOAT/ot_done.jpg, .../SOAT/outro_src_both.jpg, .../SOAT/outro_prev_f440.jpg

![](anh/OT_OT_01_ba_outro_canh_nhau.jpg)

![](anh/OT_OT_13_nguon_Outro_11-23_16x9_va_9x16.jpg)

### OT-3 · Trung bình · Chữ "halo club" lệch logo chuẩn của series

- **Vị trí:** f396–467, chữ ở x386–1545, y33–~250
- **Bằng chứng:** Outro169 dùng chữ thường màu đen, lông xù, nét tròn đậm. Logo chuẩn halo_club_logo.jpg là chữ in hoa "HALO CLUB" kiểu thú bông, mỗi chữ một màu pastel (hồng, vàng, xanh lá, tím, xanh dương). Bản chốt đã dùng chữ pastel in hoa giống logo.
- **Chi tiết:** Chữ là một phần của video AI chứ không phải chữ chèn: khung chữ cố định nhưng lông vẫn rung nhẹ, chênh vùng chữ TB 0,20. Muốn sửa phải làm lại video hoặc che chữ rồi chèn logo thật. Đây là lý do rõ nhất khiến bản chốt đổi outro, cùng với chuyện thiếu heo.
- **Đề xuất:** Dùng logo pastel chuẩn, như bản chốt đã làm.
- **Soát chéo (đã soát: đúng):** Đã xem F f396/431/467: chữ thường 'halo club' màu đen, lông xù. Logo tham chiếu ở 'E:/MikeVee/Freelancer/Hoat hinh AI/Mam Studio/Halo Club/charactor-refs/halo_club_logo.jpg' (1024×1024) là chữ in hoa 'HALO CLUB' kiểu thú bông, mỗi chữ một màu pastel, trên nền xanh dương. Outro F có 5 nhân vật, bản chốt có 7 (thêm 2 heo). Lưu ý: câu 'lý do rõ nhất khiến bản chốt đổi outro' là suy đoán, PROJECT_INDEX không ghi lý do. Ảnh: evidence/SOAT_DL/ot_F_outro3.png, logo_ref_small.png, outro_src_f37_full.png.

![](anh/OT_OT_01_ba_outro_canh_nhau.jpg)

### OT-4 · Trung bình · Thiếu chữ "Tập 1: Rau câu" theo kế hoạch đã khóa ở 1.3

- **Vị trí:** f396–467 (cả outro bản chốt 16,433–19,433s)
- **Bằng chứng:** Theo 1.3_thoai_va_nhip.md, end card f396–431 phải có logo Halo_Cub và chữ "Tập 1: Rau câu". Trong outro169 và bản chốt chỉ có chữ halo club, không có dòng tập nào. Outro cũng dài 72 frame (3s) thay vì 36 frame, tổng clip 467 frame thay vì 431. PROJECT_INDEX không ghi gì về outro hay việc đổi kế hoạch.
- **Chi tiết:** Có thể người dùng đã bỏ ý định này, nhưng hồ sơ chưa ghi. Phải hỏi lại mới biết, chưa kết luận được.
- **Đề xuất:** Hỏi người dùng có cần dòng "Tập 1: Rau câu" không. Nếu có thì chèn chữ (drawtext) ở khoảng trống dưới phải hoặc trên trái. Sau đó cập nhật PROJECT_INDEX/1.3 với outro 72 frame.
- **Soát chéo (đã soát: đúng một phần):** Hạ xuống thap hoặc thong_tin. Đây là chỗ hồ sơ lệch với bản đã làm, cần hỏi người dùng, không phải lỗi hình. — Dữ kiện đúng: 1.3_thoai_va_nhip.md dòng 40 ghi end card f396–431 có logo Halo_Cub và chữ "Tập 1: Rau câu"; PROJECT_INDEX dòng 122 và 143 vẫn ghi 431 frame, không có chữ "outro" nào. Outro của F dài 72 frame, chỉ có chữ "halo club". Nhưng bản chốt Rau-cau-done, do người dùng chốt ngày 11-23, cũng không có dòng tên tập, nên nhiều khả năng đây là thay đổi có chủ ý, chỉ là hồ sơ chưa cập nhật.

![](anh/OT_OT_08_chuyen_canh_va_ket.jpg)

### OT-5 · Trung bình · Bố cục chật: sừng Bò chạm chữ "c", chữ sát mép trên

- **Vị trí:** f396–467. Sừng phải Bò ở x≈1120–1140, y≈240–255; chỏm lông Bò ở khe giữa "o" và "c" (x≈930–1005); mép trên chữ y=33
- **Bằng chứng:** Đo theo cột x=1128 ở f396: chữ tối kéo xuống tới y≈240, rồi tới thẳng sừng (giá trị 190→153→115) mà không có đoạn trắng nào, nghĩa là khe 0 px. Ở x=1136, f431 và f467 khe còn 2–6 px. Chỏm lông Bò chồi lên ngang chân chữ, cách "o" dưới khoảng 10 px. Mép trên chữ ở y=33, tức 3,1% chiều cao, ngoài vùng an toàn chữ 5% (54 px) và cả vùng an toàn hành động 3,5% (38 px). Mào gà cách chữ "b" khoảng 35 px theo chiều ngang.
- **Chi tiết:** Chữ không che mặt nhân vật nào, nhưng giữa logo và đầu nhân vật gần như không có khoảng thở. Sừng Bò như đâm vào chữ "c". Đầu và tai nhân vật không bị mép khung cắt: tai mèo ở y≈205, mào gà ở y≈185. Đuôi mèo bị mép trái cắt, tay mèo vẫy (f467) chạm mép trái. Mọi con bị cắt ngang ngực ở mép dưới, đúng kiểu ảnh selfie.
- **Đề xuất:** Nếu giữ bản này: thu chữ nhỏ lại khoảng 85% rồi dời xuống khoảng 20 px là không làm được, vì chữ nằm trong video. Thực tế chỉ còn cách dùng nguồn mới (bản chốt có chữ nhỏ hơn, mép trên khoảng y50) hoặc làm lại với lời nhắc chừa khoảng trống trên đầu.
- **Soát chéo (đã soát: đúng):** Đo cột độ sáng. f396 ở x1128: chữ tối tới y≈238, lên tối đa 191 ở y242 rồi xuống 178→155→136 (sừng), không có đoạn trắng nào, tức sừng chạm chữ, khe 0 px. f431 và f467 ở x1132–1136: còn khoảng 2–5 px gần trắng (232–254) trước khi tới sừng, khớp mô tả 2–6 px. Mép trên chữ y=32 ở cả 3 frame, tức 3.0% chiều cao, nằm ngoài vùng an toàn 5% và 3.5%. Bản chốt có mép trên chữ khoảng y44 (mô tả ghi khoảng y50, chấp nhận được). Tai mèo khoảng y210, mào gà khoảng y190, đuôi mèo bị mép trái cắt: đúng. Ảnh: evidence/SOAT_DL/ot5_horn_c_3x.png, ot5_f396_half.png.

![](anh/OT_OT_12_sung_bo_cham_chu_c_zoom2x.jpg)

![](anh/OT_OT_04_crop100_dau_bo_ga_sat_chu.jpg)

![](anh/OT_OT_03_khe_chu_va_dau_nhan_vat.jpg)

### OT-6 · Trung bình · Mắt Vịt có vệt lông sẫm xếch như mí hoặc lông mày cau, lệch sheet chốt

- **Vị trí:** Vịt ở x≈420–800, y≈540–1000; mắt ở x≈585, y≈755; suốt f396–467
- **Bằng chứng:** Crop 100% ở f396 và f467: mắt vẫn là hạt cườm đen, có điểm sáng, không có lòng trắng. Nhưng sát trên mắt có vệt lông sẫm xếch xuống phía mỏ, che mép trên mắt, nhìn như mí sụp hoặc lông mày cau có. Sheet chot_2_vit_lon.jpg có mắt tròn trơn, không có vệt nào. Mỏ trong outro169 dài và nhọn hơn sheet, có lỗ mũi. Vịt trong bản chốt mắt tròn, không có vệt, gần sheet hơn.
- **Chi tiết:** Chưa chắc vệt này là "mí" hay chỉ là biểu cảm cau mày, nhưng quy tắc mắt Vịt không bao giờ đổi khiến nó đáng soát. Vịt vẫn cử động nhẹ: chênh liền kề TB 1,62, đầu so cuối 12,2, không đứng im. Các con khác: Bò (sừng, vòng cổ chuông, mí sụp), Gà (mặt đỏ, mí sụp, đuôi xanh), Chó (vàng, tai dựng) khớp sheet. Mèo có mắt hổ phách, mặt thon, khác sheet mèo chốt 11-23 (mắt vàng xanh, mặt tròn), nhưng sheet đó ra sau outro này (11-22).
- **Đề xuất:** Người dùng xem lại ảnh OT_05. Nếu coi là lỗi thì dùng outro bản chốt (mắt Vịt đúng hơn).
- **Soát chéo (đã soát: đúng):** Crop 100% (x 400–840, y 560–860) ở f396 và f467: mắt gần ở khoảng (585,755) là hạt đen có điểm sáng, không có lòng trắng; sát phía trên có vệt lông sẫm xếch xuống phía mỏ, nhìn như cau mày hoặc mí. Mỏ dài và nhọn hơn sheet, có lỗ mũi. Sheet chot_2_vit_lon.jpg có mắt tròn trơn, mỏ ngắn, tròn. Vịt trong bản chốt mắt tròn, không có vệt. Ghi chú: cau mày có thể tính là đổi biểu cảm, điều quy tắc cho phép; lệch chắc chắn hơn là hình dáng mỏ. Ảnh: C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/SOAT/ot_vit_mat.jpg, .../SOAT/sheet_vit_small.jpg

![](anh/OT_OT_05_mat_vit_so_sheet.jpg)

![](anh/OT_OT_09_so_sheet_nhan_vat.jpg)

### OT-7 · Thấp · Ảnh outro mềm, chi tiết thật chỉ khoảng 720p

- **Vị trí:** f396–467, rõ nhất ở lông mèo, râu mèo và mặt chó khi xem 100%
- **Bằng chứng:** Thử thu nhỏ rồi phóng lại về 1080p: qua 720p chỉ mất 48,7 dB (outro bản chốt 41,4 dB, S10 nâng bằng Real-ESRGAN 44,8 dB); qua 540p mất 44,0 dB (bản chốt 36,9, S10 41,5). blurdetect cho 6,07, bản chốt 5,33. Crop 100%: lông mịn kiểu tô vẽ, râu mèo mờ; bản chốt sắc hơn. Viền lông của chữ vẫn gọn, không vỡ khối.
- **Chi tiết:** Xem cỡ bình thường vẫn ổn, không vỡ, không có vệt nén. Nền trắng chiếm khoảng 30% khung nên số dB bị đẩy cao, nhưng bản chốt có tỉ lệ trắng gần bằng (28%) nên vẫn so được. Video nguồn 16:9 chữ đen không có trong dự án, nên không biết nó được nâng cấp thế nào (chưa chắc).
- **Đề xuất:** Không cần sửa riêng. Nếu làm lại outro thì lấy bản 1080p của Flow như nguồn 11-23.

![](anh/OT_OT_06_do_net_crop100.jpg)

### OT-8 · Thấp · Cắt thẳng từ S10 sang nền trắng: sáng vọt lên, "Ok." dính liền nhạc

- **Vị trí:** Cắt ở f395→f396 (16,458s)
- **Bằng chứng:** YAVG nhảy từ 90,2 lên 140,7 (+50 mức, chỉ số cảnh 31,85). Khoảng 30–31% khung f396 là trắng tuyệt đối (Y gốc ≈ 235, chưa vượt ngưỡng). Câu L13 "Ok." theo 1.3 ở f384–395, tiếng tắt dần tới 16,45s (−26 dB), nhạc vào ngay 16,46s, không có nhịp nghỉ. Bản chốt cũng cắt thẳng (90,3 → 144,3).
- **Chi tiết:** Khung sáng hẳn lên nhưng chưa tới mức chói gắt, vì nền chỉ chiếm khoảng 1/3 khung. Clip gốc cũng cắt thẳng sang outro TikTok ở 16,47s, nên đây là bám gốc chứ không phải lỗi.
- **Đề xuất:** Giữ nguyên nếu muốn bám gốc. Tùy chọn: hòa hình 3–4 frame hoặc chớp trắng có chủ ý.

![](anh/OT_OT_08_chuyen_canh_va_ket.jpg)

### OT-9 · Thấp · Hình hết đột ngột ở f467, đầu outro đứng 4 frame

- **Vị trí:** Đầu f396–399; cuối f467 (19,458s)
- **Bằng chứng:** f397–399 có YDIF 0,08–0,10 (gần như đứng hình), từ f400 mới chuyển động. f467 vẫn chuyển động (YDIF 1,72), không giữ khung, không fade hình. Trong khi đó nhạc fade từ 18,76s, tới 19,40s chỉ còn −62 dB.
- **Chi tiết:** Tiếng đã hết êm nên người xem ít để ý. 4 frame đứng ở đầu là kiểu mở đầu quen của video AI, chỉ 0,17s.
- **Đề xuất:** Tùy chọn: fade hình ra trắng hoặc đen khoảng 8–12 frame cuối cho khớp fade nhạc.

![](anh/OT_OT_08_chuyen_canh_va_ket.jpg)

### OT-10 · Thấp · Outro 16:9 không crop dọc 9:16 được

- **Vị trí:** f396–467
- **Bằng chứng:** Chữ rộng 1159 px, lớn hơn bề ngang 608 px của khung dọc 9:16 cắt giữa. Thử crop giữa chỉ còn "lo cl" và mặt Bò, mất mèo, vịt, chó, gà. Dự án khóa khung 16:9 có chừa vùng an toàn để crop dọc. Outro cũ (9:16 đặt giữa, cột 656–1263) thì crop dọc được.
- **Chi tiết:** Đổi sang 16:9 giúp bản ngang phủ kín khung, đổi lại bản dọc phải có outro riêng. Halo_Cub/Outro đã có sẵn nguồn 9:16 (1080x1920, ngày 11-23).
- **Đề xuất:** Khi xuất bản dọc TikTok/Shorts, thay outro bằng file 9:16 riêng thay vì crop.

![](anh/OT_OT_10_thu_crop_doc_9x16.jpg)

### OT-11 · Thấp · Bản chốt: outro cứ 5 frame lặp 1 do đổi 24→30fps

- **Vị trí:** Rau-cau-done.mp4, frame 30fps số 495, 500, 505, …, 580 (đếm từ 1)
- **Bằng chứng:** Chênh với frame liền trước chỉ khoảng 0,02–0,13 ở mỗi frame thứ 5, các frame khác 0,8–5,4. Đúng kiểu lặp frame khi nguồn 24fps bị đổi lên 30fps. Outro169 giữ 24fps gốc, không có frame trùng sau f400.
- **Chi tiết:** Chuyển động nhân vật trong bản chốt nhanh hơn (chênh 3–5 mỗi frame) nên dễ thấy khựng nhẹ. Phần chính của bản chốt có thể cũng bị như vậy. Việc này thuộc góc đo khác, ở đây chưa kiểm.
- **Đề xuất:** Xuất bản chốt ở 24fps, hoặc để đúng fps gốc của nguồn.

### OT-12 · Thông tin · Không có zoom/pan, chuyển động nhân vật mượt

- **Vị trí:** f396–467
- **Bằng chứng:** Khung chữ đứng yên ở x386–1545, y33–224 suốt 72 frame. Chênh liền kề TB của từng vùng: lưỡi Bò 6,75, chó 4,69, mắt Bò 4,39, mèo 2,02, vịt 1,62, gà 1,27, chữ 0,20. YDIF toàn khung f400–467 TB 2,01 (0,71–2,72), không có đỉnh nhảy vọt, không có frame trùng.
- **Chi tiết:** Mèo vẫy tay (f396 tay cụp, f467 giơ lòng bàn tay), Bò thè lưỡi rồi nhắm mắt, chó lắc hai tay, gà chớp mắt. Không có zoom nên không có giật zoom.
- **Đề xuất:** Không cần sửa.

![](anh/OT_OT_01_ba_outro_canh_nhau.jpg)

### OT-13 · Thông tin · Nhạc outro khớp mốc hình; bản 169 chỉ khác bản outro cũ ở phần hình

- **Vị trí:** 16,458–19,458s
- **Bằng chứng:** Nốt đầu vào lúc 16,46s, trùng f396. Hợp âm kết vào khoảng 17,86s (f429–430), đúng script soan_nhac_outro.sh (1,40s). Fade 18,76–19,46s (afade st=2.3 d=0.7), còn −62 dB ở 19,40s, peak −2,5 dBFS. Không có chuyển động hình nào trùng hợp âm kết. Âm thanh bản 169 giống bản outro cũ từng bit (apsnr = inf cả phần chính lẫn outro). Video f1–395 hai bản gần như giống hệt (PSNR TB 59,6 dB).
- **Chi tiết:** "169" nghĩa là thay video 9:16 thu nhỏ còn 608x1080 đặt giữa (2 bên viền trắng Y=248, khoảng 68% khung để trống) bằng video 16:9 phủ kín. Kiểu chữ đen và 5 nhân vật không đổi. Bản chốt bỏ nhạc tự tổng hợp, dùng luôn tiếng của video Flow: đường bao âm lượng 200 ms trùng khớp file nguồn Outro/.
- **Đề xuất:** Không cần sửa. Phần đo âm sâu để agent âm thanh làm.

### OT-14 · Thông tin · Nền trắng sạch; hồ sơ chưa ghi gì về outro

- **Vị trí:** f396–467; PROJECT_INDEX.md
- **Bằng chứng:** Nền trắng có Y gốc 234–235 (trắng chuẩn, không vượt ngưỡng). Kéo mức 230–255 lên chỉ thấy nhiễu khối ±1–3 mức, không có banding nhìn thấy được. I-frame đặt đúng ở f396. PROJECT_INDEX không có mục nào về outro, nhạc tự tổng hợp hay bản chốt. Video nguồn 16:9 chữ đen của bản này không có trong dự án; Halo_Cub/Outro chỉ có 2 nguồn 11-23 chữ pastel.
- **Chi tiết:** Thiếu ghi chép nên không truy được prompt hay nguồn của outro169.
- **Đề xuất:** Ghi vào PROJECT_INDEX: nguồn outro, nhạc, độ dài 72 frame và lý do bản chốt đổi outro.

![](anh/OT_OT_07_nen_trang_keo_muc.jpg)

## Âm thanh

Mức âm đạt chuẩn đăng tải: toàn clip −14,0 LUFS, true peak −1,5 dBTP, LRA 7,8 LU. Lúc chuyển sang nhạc outro không bị hẫng hay giật mức, mối nối 16,458s cũng sạch (không click). Nhạc outro đúng là file nhac_outro_3s_tu_tong_hop.wav, fade hết vừa đúng cuối clip. Lỗi đáng sửa nhất nằm ở timestamp của track AAC: gói #778 khai dài 3024 mẫu thay vì 1024, tạo một lỗ 41,7ms tại 16,576–16,618s (f398–399), ngay trong nốt nhạc outro đầu tiên. Trình phát nào bám theo timestamp sẽ chèn 42ms im có 2 tiếng tách; bản chốt Rau-cau-done không có lỗi này. Ngoài ra có 3,33s im tuyệt đối (mẫu bằng 0) ở 11,712–15,040s vì chưa có nhạc nền 4.2. Giọng thiếu dải cao trên khoảng 4,5 kHz do tách giọng DeepFilterNet. Phần thoại của bản chốt trùng F, chỉ khác bài nhạc outro.

**Số liệu chính**

- Toàn clip: −14,0 LUFS; LRA 7,8 LU; true peak −1,5 dBTP (sample peak −1,50 dBFS cả 2 kênh)
- Thoại 0–16,458s (f1–395): −13,9 LUFS, LRA 8,5 LU, TP −1,5 dBTP. Outro 16,458s–cuối: −14,8 LUFS, TP −2,5 dBTP
- Momentary quanh mốc nối: −14,3 (16,4s) → −14,3 (16,5s) → −14,5 (16,6s) → −13,5 LUFS (16,74s). Short-term tăng đều −18,7 → −17,4. Không hẫng mức
- Lỗ timestamp: gói AAC #778 (pts 794624) có duration 3024 thay vì 1024, hụt 2000 mẫu = 41,7ms tại 16,576–16,618s. Giải mã liền chỉ được 932000 mẫu, trong khi edit list khai 934000
- Phát theo timestamp: 2000 mẫu im, hai mép nhảy tới biên độ 0,138 (−17,2 dBFS), gấp khoảng 8 lần bước mẫu bình thường (0,0166)
- Nối giọng sang nhạc: giọng xuống dưới −40 dBFS lúc 16,4574s (fade khoảng 3–4ms), có 5,8ms ở mức −64…−69 dBFS, nhạc vượt −40 dBFS lúc 16,4632s
- Nhạc outro trùng nhac_outro_3s_tu_tong_hop.wav: r = 0,9998–1,0000; sớm 16 mẫu (0,33ms); +0,58 dB; phần dư sau khi trừ −50…−57 dB; mất 1984 mẫu đuôi fade ở mức khoảng −57 dBFS
- Im tuyệt đối 11,712–15,040s (3,33s, f282–361); tổng cộng 4,03s mẫu bằng 0 trong phần thoại
- Phổ thoại (so với tổng): 120–1000 Hz −4…−7 dB; 2–4 kHz −11,9 dB; 4–6 kHz −31,2 dB; 12–16 kHz −70 dB
- Dual mono: S/M −65,6 dB ở thoại, −44 dB ở outro. DC −0,000008. Không clip, chỉ 17 mẫu chạm ≥ −1,6 dBFS
- Rau-cau-done: −14,3 LUFS, TP −1,4 dBFS, AAC 44,1 kHz, dài 19,435s. Thoại trùng F (lệch 0 mẫu, −0,03 dB). Outro là bài nhạc khác: stereo thật, −16,1 LUFS, vào lúc 16,476s

### AT-1 · Trung bình · Lỗ timestamp 41,7ms trong nhạc outro (16,576–16,618s)

- **Vị trí:** 16,576–16,618s (f398–399), trong nốt đầu của nhạc outro; gói AAC #778
- **Bằng chứng:** ffprobe packet: gói audio #778 pts=794624 duration=3024, các gói khác đều 1024, gói cuối 160. Edit list audio khai 934000 mẫu nhưng chỉ giải mã được 932000. Tệp metrics/ebu.txt (tạo bằng ffmpeg) có mốc thời gian nhảy từ 16,599979 sang 16,741646, tức hụt 41,67ms. Mô phỏng phát theo timestamp (aresample async, min_hard_comp=0.01) chèn đúng 2000 mẫu im tại mẫu 795648–797648, hai mép ở −17,2 dBFS. Ảnh đã xem: C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/AT/AT_lo_timestamp_16576_phong_to.png và .../evidence/AT/AT_noi_16458_dang_song.png
- **Chi tiết:** Nội dung âm thanh vẫn liền mạch: giải mã liền thì nhạc khớp file nguồn với độ lệch không đổi (16 mẫu) ở cả hai phía lỗ. Chỉ timestamp khai hụt 2000 mẫu. Hậu quả tùy trình phát, chưa kiểm được trên trình phát thật. (a) Trình phát bám timestamp: nốt G4 cùng bass đang ngân bị cắt 42ms, có 2 tiếng tách, nghe như giật nhạc khoảng 0,12s sau khi outro bắt đầu. (b) Trình phát chạy liền mạch: không nghe lỗi, nhưng tiếng hết sớm 41,7ms so với hình, vô hại vì đuôi fade lúc đó ở khoảng −57 dBFS. Phần thoại lệch 0 mẫu so với giọng khóa v3 ở cả hai cách phát, nên khẩu hình không bị ảnh hưởng. Mẫu lỗi này có cả ở các bản anh em: v009 và 4 bản 431 frame cũng có lỗ 2000/2016 mẫu tại 15,061s, nằm trong đoạn im nên không nghe thấy. Bản chốt Rau-cau-done không có lỗ, chỉ có 2 gói lệch 1 mẫu do đổi tần số lấy mẫu. Chưa rõ bước ghép nào sinh ra lỗ.
- **Đề xuất:** Nếu còn dùng bản này: encode lại track audio với timestamp liền, giữ nguyên hình, ví dụ ffmpeg -i F -map 0:v -c:v copy -map 0:a -af "asetpts=N/SR/TB,apad=whole_dur=19.458333" -c:a aac -b:a 192k -movflags +faststart <file_mới>. Tốt hơn là ghép lại từ nguồn (thoại f1–395 + wav outro) bằng filter concat trong một lần encode. Kiểm lại bằng ffprobe: mọi gói phải dài 1024, trừ gói cuối. Không ghi đè file gốc.
- **Soát chéo (đã soát: đúng):** Đo lại bằng ffprobe: gói audio chỉ số 777 (gói thứ 778) có pts 794624, duration 3024; các gói khác đều 1024, gói cuối 160. duration_ts là 934000 nhưng giải mã liền chỉ ra 932000 mẫu, hụt 2000 mẫu = 41.67 ms ở 16.576–16.618 s (f398–399, khoảng 0.12 s sau khi outro bắt đầu). Mốc thời gian trong ebu.txt nhảy từ 16.599979 sang 16.741646. Khi giải mã liền, âm thanh quanh chỗ hụt vẫn liên tục, không có bước nhảy mẫu, mức khoảng −12.5 dBFS RMS (cửa sổ 10 ms, trộn mono), tức là nhạc đang kêu. Nếu trình phát bám timestamp thì sẽ nghe hụt tiếng. Các bản anh em: 4 bản 431 frame có gói 3024 ở pts 721920 (lỗ tại 15.061 s), v009 có gói 3040 (lỗ 2016 mẫu); bản outro trước cũng có lỗ ở cùng chỗ 16.576 s; Rau-cau-done chỉ có 2 gói dài 1025. Chưa kiểm trên trình phát thật.

### AT-2 · Trung bình · Thiếu nhạc nền dưới thoại: 3,33s im tuyệt đối, dễ có cảm giác mất tiếng

- **Vị trí:** 11,712–15,040s (f282–361, S09–S10); các khoảng nghỉ giữa câu 3,39–3,46s, 7,25–7,57s, 9,60–9,75s, 10,84–10,94s
- **Bằng chứng:** Đo trên mẫu giải mã: 11,712–15,040s toàn mẫu bằng 0 (dài 3,33s); trong phần thoại tổng cộng 4,03s mẫu bằng 0. Đoạn 11,562–15,140s có 93% mẫu bằng 0, RMS −72 dBFS (vài mẫu dư −45…−60 dBFS là đuôi chữ ở 11,56–11,66s). Mép vào/ra vùng im mượt (mẫu kề −95…−126 dBFS) nên không click. Phổ toàn clip đen hẳn ở 11,7–15,1s. Ảnh đã xem: C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/AT/AT_pho_F_toan_clip.png
- **Chi tiết:** Kịch bản cho S09–S10 im lặng, đúng ý đồ. Nhưng đây là im kỹ thuật số hoàn toàn: không nền phòng, không nhạc. Trong lúc nói vẫn còn chút nền sót (theo ghi chú khóa 4.1, tôi chưa đo riêng), nên sang chỗ nghỉ thì tiếng bị cắt hẳn, nghe tai nghe dễ tưởng mất tiếng. Kế hoạch tập (khóa 4.3) là chỉ giọng và nhạc nền, nhưng nhạc nền 4.2 vẫn đang chờ file người dùng, nên clip chỉ có nhạc ở 3s outro. Bản chốt Rau-cau-done cũng vậy: 94% mẫu bằng 0 ở 11,6–15,1s.
- **Đề xuất:** Người dùng chọn: thêm nhạc nền 4.2 nhỏ chạy suốt clip, hạ khi có thoại theo script 6_ghep_am_thanh.sh; hoặc giữ khoảng lặng như ý đồ nhưng đặt một lớp nền rất nhỏ (khoảng −60 dBFS) để không có im tuyệt đối. Không thêm hiệu ứng ngoài kịch bản.
- **Soát chéo (đã soát: đúng một phần):** Số đo đúng, nhưng không phải lỗi mới. Đây là hệ quả trực tiếp của các khóa người dùng đã chọn: 4.3 'không dùng' (người dùng: 'chỉ giữ lại giọng nhân vật và nhạc nền'), 4.1 tách giọng DeepFilterNet, và 4.2 đang chờ file nhạc của người dùng. PROJECT_INDEX đã ghi 'f282–361 im tuyệt đối'. Nên hạ xuống thong_tin hoặc thap, ghi là việc còn chờ. Phương án lớp nền −60 dBFS trái khóa 4.3, phải hỏi người dùng. — silencedetect −140 dB cho im số tuyệt đối từ 11.708 đến 15.045 s (3.337 s, f282–361); astats đoạn này cho peak −inf. Các khoảng 0 giữa câu: 3.370–3.461, 7.250–7.580, 9.586–9.754, 10.835–10.950 s, khớp mô tả. Rau-cau-done im số từ 11.717 đến 15.047 s (3.33 s), cũng khớp.

### AT-3 · Thấp · Giọng thiếu dải cao, hơi đục, do tách giọng DeepFilterNet

- **Vị trí:** Toàn bộ thoại f1–395
- **Bằng chứng:** Phổ trung bình của thoại (dB so với tổng): 250–500 Hz −4,1; 1–2 kHz −11,6; 2–4 kHz −11,9; 4–6 kHz −31,2; 6–8 kHz −39,7; 8–12 kHz −37,0; 12–16 kHz −70,2. Từ dải 2–4 kHz xuống dải 4–6 kHz tụt 19 dB. Giọng gốc chưa tách: 4–6 kHz −21,5; 8–12 kHz −17,4 (phần lớn là nền xèo). Giọng khóa v3 cho số gần như trùng F. Ảnh đã xem: .../evidence/AT/AT_pho_F_toan_clip.png và C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/AT/AT_pho_phong_to_2.5-5.6s.png (năng lượng giọng dồn dưới khoảng 4,5 kHz, gần như không còn gì trên 11,5 kHz)
- **Chi tiết:** Giọng không gắt; âm xuýt dồn vào khoảng 3,5–4,5 kHz. Trên 4,5 kHz bị cắt mạnh nên giọng nghe hơi giống qua điện thoại. Đây là cái giá của việc bỏ nền xèo 3–10 kHz theo khóa 4.1 lần 3, có sẵn từ file giọng chứ không do bước upscale hay outro. Có vài vệt nhiễu mã hóa rất nhỏ (khoảng −84 dB) ở dải cao, không nghe thấy.
- **Đề xuất:** Tùy chọn: thử nâng nhẹ dải cao (high-shelf +3…+5 dB từ khoảng 5 kHz) trên giọng v3 rồi nghe lại. Hoặc để #4 thử DeepFilterNet có giới hạn mức suy giảm. Không bắt buộc trước khi đăng.

### AT-4 · Thông tin · Mối nối 16,458s sạch: không click, không hẫng mức

- **Vị trí:** 16,4458–16,4792s (giữa f395 và f396)
- **Bằng chứng:** Bao biên độ theo khối 1ms: giọng −19 dBFS (16,454s) → −34 (16,457s) → −52 (16,458s), tức fade khoảng 3–4ms. Sau đó 5,8ms ở mức −64…−69 dBFS: file nhạc mở đầu bằng 240 mẫu 0, có thể do độ trễ của alimiter. Nhạc vượt −40 dBFS lúc 16,4632s rồi lên −9 dBFS trong khoảng 7ms. astats tự tính trên cửa sổ 5ms: 16,455s RMS −38,7, peak −28,4 dBFS, bước mẫu lớn nhất 0,0032; trong đoạn thoại ngay trước, bước mẫu lớn nhất 0,02–0,19. Ảnh đã xem: C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/AT/AT_noi_giong_sang_nhac_40ms.png
- **Chi tiết:** Khoảng trũng 5,8ms quá ngắn để nghe thành khoảng hở, và nhạc vào có attack mềm. Momentary −14,3 LUFS ở cuối câu "Ok." và −14,3/−14,5 LUFS ở đầu nhạc nên không giật mức. Outro thấp hơn thoại 0,9 LU về loudness tích hợp; đỉnh momentary của outro −11,7 LUFS lúc 18,24s (hợp âm kết), thoại đạt tối đa −8,4 LUFS lúc 1,9s.
- **Đề xuất:** Không cần sửa.

### AT-5 · Thông tin · Nhạc outro đúng file tự tổng hợp, fade hết đúng cuối clip

- **Vị trí:** 16,458–19,458s (f396–467)
- **Bằng chứng:** Tương quan với nhac_outro_3s_tu_tong_hop.wav (đặt tại mẫu 790000): lệch cố định 16 mẫu (nhạc sớm 0,33ms), r = 0,9998–1,0000 ở 11 cửa sổ 16,46–19,0s, gain +0,58 dB, phần dư sau khi trừ −50…−57 dB (mức nhiễu AAC). Loudness: file nguồn −15,4 LUFS, sample peak −3,1 dBFS; trong F −14,8 LUFS, −2,5 dBTP. File nguồn 144000 mẫu (3,000s); F chứa 142016 mẫu, mất 1984 mẫu đuôi mà ở đó mức chỉ khoảng −57 dBFS. 5ms cuối của F có peak −56,7 dBFS, mẫu cuối −85,9 dBFS. Script soan_nhac_outro.sh: afade out st=2.3 d=0.7, pan c1=c0, alimiter 0.8. So dạng sóng: .../evidence/AT/AT_dang_song_F_vs_done.png
- **Chi tiết:** Fade-out chạy 18,758→19,458s và kết thúc cùng lúc với clip, không kết sớm, không cụt nghe được, không click ở cuối. Nhạc là mono (hai kênh giống nhau theo script). Nhạc nặng bass: dải 20–120 Hz −6,4 dB so với tổng (thoại chỉ −20,9 dB), còn tiếng shaker lên tới khoảng 20 kHz. Loa điện thoại mất phần bass dưới 120 Hz nên outro có thể nghe mỏng hơn số LUFS.
- **Đề xuất:** Không cần sửa. Nếu muốn outro nghe đầy hơn trên điện thoại thì cân nhắc nâng nốt ở dải 200–500 Hz.

### AT-6 · Thông tin · Loudness đạt mục tiêu nền tảng; gain trôi chậm do chuẩn hóa động

- **Vị trí:** Toàn clip; rõ nhất ở L12–L13 (f365–395)
- **Bằng chứng:** Toàn clip −14,0 LUFS, TP −1,5 dBTP, LRA 7,8. So từng câu với giọng khóa v3: L01–L03 −0,1…−0,2 dB; L04 +0,3; L07 +1,0; L11 +1,6; L12 +2,7; L13 +1,8 dB. Chênh loudness giữa các câu giảm từ 5,0 LU (v3: −11,3…−16,3) xuống 3,3 LU (F: −11,5…−14,8). Chỉ 17 mẫu chạm ≥ −1,6 dBFS, nằm trong 11 khối 10ms.
- **Chi tiết:** Mức −14 LUFS bằng mức tham chiếu của YouTube, nên YouTube sẽ không hạ âm lượng. TikTok và Reels không công bố số chính thức, nhưng mức này nằm trong vùng thường gặp. True peak −1,5 dBTP vẫn còn dư cho lần mã hóa lại của nền tảng. Gain thay đổi theo thời gian cho thấy loudnorm chạy chế độ động; bản v009 và bản xoa_logo cũng có xu hướng này. Script 6_ghep_am_thanh.sh đặt linear=true, nên có thể loudnorm đã tự chuyển sang chế độ động; chưa chắc bước nào gây ra. Hệ quả: các câu sau khoảng lặng to hơn bản giọng khóa khoảng 2–3 dB, giữa các câu đều hơn, không thấy pumping.
- **Đề xuất:** Không bắt buộc. Nếu muốn giữ đúng tương quan câu như giọng khóa thì chuẩn hóa tuyến tính một lần ở bước cuối.

### AT-7 · Thông tin · Stereo là dual mono; DC và clipping bình thường

- **Vị trí:** Toàn clip
- **Bằng chứng:** astats: RMS L −18,018575 / R −18,018581 dB, peak cả hai kênh −1,500244 dBFS, DC −0,000008, flat factor 0, không NaN. Năng lượng L−R so với L+R: −65,6 dB ở thoại, −44,0 dB ở outro (chênh lớn nhất −27 dBFS lúc 17,672s, nhiễu mã hóa AAC). Mở đầu sạch: 1ms đầu −78 dBFS, tiếng nói bắt đầu ở 85ms.
- **Chi tiết:** Hai kênh thực chất giống nhau: giọng v3 có 2 kênh trùng, nhạc outro pan c1=c0. Không có lỗi pha hay lệch kênh. AAC LC 48 kHz khoảng 148 kb/s là đủ cho nội dung mono.
- **Đề xuất:** Không cần sửa.

### AT-8 · Thông tin · So với bản chốt Rau-cau-done.mp4: thoại trùng, outro dùng nhạc khác

- **Vị trí:** Toàn clip; khác biệt chỉ từ 16,458s
- **Bằng chứng:** Bản chốt: AAC 44,1 kHz, 857082 mẫu = 19,435s (F khai 19,458s). Thoại sau khi resample lên 48 kHz khớp F với lệch 0 mẫu, gain −0,03 dB, phần dư −40…−48 dB; phổ thoại trùng tới 0,1 dB. Outro không tương quan với wav tự tổng hợp (r ≤ 0,57, độ lệch nhảy lung tung), phổ có nhiều 4–12 kHz (−17…−19 dB) và cắt ở khoảng 15,5 kHz, stereo thật (S/M −0,4 dB), −16,1 LUFS (F −14,8), vào lúc 16,476s, kết thúc fade về 0 tuyệt đối. Toàn bài −14,3 LUFS, LRA 7,8, peak −1,4 dBFS. Không có nhạc nền hay SFX dưới thoại (11,6–15,1s 94% mẫu bằng 0). Không có lỗ timestamp. Tag te_is_reencode=1 cho thấy được xuất bằng phần mềm dựng khác. File Rau-cau-done.MP3 cùng thư mục là cùng tiếng, lệch 25ms do độ trễ của MP3. Ảnh đã xem: .../evidence/AT/AT_dang_song_F_vs_done.png và C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/AT/AT_pho_done_toan_clip.png
- **Chi tiết:** Bản chốt đã thay bài nhạc outro tự tổng hợp bằng một bài khác (chuỗi khoảng 8 nốt gảy, sáng và rộng hơn, nhỏ hơn 1,3 LU). Chưa rõ nguồn bài này; nếu lấy từ thư viện nhạc của app dựng thì cần kiểm tra quyền dùng trên YouTube. Phần thoại và loudness tổng gần như giữ nguyên.
- **Đề xuất:** Ghi nguồn nhạc outro của bản chốt vào hồ sơ (4.2 / 6.2) và kiểm tra quyền dùng trên từng nền tảng.

### AT-9 · Thông tin · Rủi ro bản quyền giọng và từ chửi thề (ghi chú)

- **Vị trí:** Thoại f1–395, L01 "Duma…" ở f1–15
- **Bằng chứng:** PROJECT_INDEX.md, mục handoff #6 (dòng 90): giọng cắt từ clip ref có phụ đề chế của @just.thoanh, thuộc bản quyền clip/phim; YouTube/TikTok có thể dò ra rồi chặn hoặc tắt kiếm tiền. Thoại có từ chửi thề nên cần kiểm tra cài đặt độ tuổi. Đo được: thoại F trùng giọng khóa v3 với lệch 0 mẫu, nghĩa là dùng nguyên giọng clip gốc.
- **Chi tiết:** Đây là rủi ro khi đăng, không phải lỗi kỹ thuật. Content ID nhận diện theo nội dung âm thanh, nên việc đã tách giọng không loại được rủi ro.
- **Đề xuất:** Ghi credit ý tưởng và giọng; không đánh dấu "dành cho trẻ em"; chuẩn bị cho khả năng bị tắt kiếm tiền.

## Chất lượng upscale

Clip F (Real-ESRGAN x4plus) là bản nét nhất trong các bản upscale trên máy (blurdetect 6.31, thấp nhất trong 5 bản). Bản này không tạo viền sáng, giữ nguyên nét mặt Bò và Vịt, mắt Vịt vẫn là hạt cườm đen. Phụ đề được vẽ sau khi upscale ở 1080p nên chữ sắc, không bị model làm méo. Có ba lỗi đặc trưng của x4plus: (1) hậu cảnh vốn mờ như tường gạch và cây treo bị làm nét, nên nền nét hơn lông Bò (tỉ lệ chi tiết nền/nhân vật 1.32–1.93, ở hình gốc là 0.51–0.66); (2) tường gạch nhấp nháy theo thời gian, mạnh gấp 6.6–7.5 lần hình gốc ở S03/S05; (3) lông tơ Vịt và lông Bò bệt kiểu nét cọ, trông như đồ nhựa. Bản chốt Rau-cau-done.mp4 dùng hình của F (PSNR 41.6–42.0 dB so với F), nên ba lỗi này có trong bản chốt. Xếp hạng cho clip này: KIE > x4plus (F) > animevideov3 > x4plus-anime > lanczos.

**Số liệu chính**

- Độ nét trung bình 10 frame (f30, f75, f100, f140, f190, f220, f250, f275, f310, f380; dòng 0–899, bỏ phụ đề), lần lượt lanczos / KIE / animev3 / x4p-anime / F: phương sai Laplacian 9.7 / 136.1 / 28.1 / 119.0 / 109.6; gradient Sobel 21.35 / 27.68 / 21.88 / 26.28 / 27.39; blurdetect (thấp là nét) 8.39 / 6.96 / 7.99 / 6.64 / 6.31
- Độ giống hình gốc (thu về 854x480, bỏ phụ đề, f1–395), lần lượt KIE / animev3 / x4p-anime / F: PSNR 34.80 / 41.02 / 36.54 / 37.58 dB; SSIM 0.956 / 0.983 / 0.962 / 0.969. F chỉ đạt khoảng 33.8–34.0 dB ở S03/S05/S07, đúng những shot có nền gạch bị làm nét
- Chi tiết nền mờ chia cho chi tiết lông Bò (f100, f250): gốc 0.51–0.66, KIE 0.10–0.20, animev3 0.57–0.84, x4p-anime 0.57–1.54, F 1.32–1.93
- Nhấp nháy tường gạch (độ chênh trung bình giữa hai frame liền kề), F so với gốc: S03 0.593/0.090 (6.6x), S05 0.545/0.072 (7.5x), S09 0.479/0.145 (3.3x), S10 0.316/0.150 (2.1x). Tỉ lệ pixel đổi quá 3 mức: S03 3.28% (gốc 0.00%), S05 2.96% (0.00%), S09 2.91% (0.06%). Nhịp nhấp nháy của F trùng với nhịp của gốc (hệ số tương quan 0.87–0.95)
- Viền sáng ở mép tóc Vịt f140 (độ vọt sáng lớn nhất): F 1 mức, x4p-anime 8 mức, KIE 10 mức
- Phụ đề f250, chênh lệch trên pixel chữ giữa F và animev3 / x4p-anime / KIE preview: 1.42 / 1.28 / 1.93 mức; trên pixel nền là 5.56 / 4.71 / 9.34 mức
- Mắt Vịt: số pixel đen của mắt phải, gốc so với F: f220 1881/1851, f275 1684/1817; không có pixel trắng nào trong khung mắt phải
- F so với bản x4plus thô: PSNR 46.5 dB (thấp nhất 43.2). Rau-cau-done so với F: 41.6–42.0 dB; so với KIE: 26.6–27.4 dB
- F tối hơn gốc trung bình 3.75 mức luma (KIE 2.62, animev3 0.83)

### UP-1 · Trung bình · Hậu cảnh vốn mờ bị làm nét, nền nét hơn nhân vật

- **Vị trí:** S03 f87–109, S05 f170–206, S07 f231–260 (tường gạch, cây treo và nan gỗ sau Bò); S09 f287–331 (tường gạch, chậu cây, khăn bàn); S10 f332–395
- **Bằng chứng:** Lấy chi tiết mịn của nền mờ chia cho chi tiết lông Bò: gốc 0.51 / 0.66 / 0.59 (f100 gạch / f100 cây treo / f250); F 1.42 / 1.93 / 1.32; KIE 0.10 / 0.15 / 0.20; animev3 0.57 / 0.84 / 0.66. Ở thang 480p, F làm chi tiết gạch S03 tăng 2.23 lần và cây treo tăng 2.29 lần so với gốc; KIE là 0.81 và 0.98 lần. PSNR của F so với gốc thấp nhất đúng ở S03/S05/S07 (33.95 / 33.88 / 33.75 dB).
- **Chi tiết:** Ở hình gốc Seedance, nền phía sau Bò bị mờ theo độ sâu trường ảnh. x4plus coi vùng mờ này là chi tiết bị mất nên vẽ lại: mạch vữa gạch sắc, lá cây treo có viền tối như cắt giấy, ô caro khăn bàn ở f310 bị cong vênh. Kết quả là nền nét hơn lông Bò, hình bị dẹt và lộ chất AI. x4plus-anime còn nặng hơn (cây treo f100 có vệt bịa, gạch có vết nứt lạ). KIE giữ được độ mờ của nền.
- **Đề xuất:** Nếu muốn sửa: ghép vùng nền của S03/S05/S07 từ bản lanczos hoặc animev3 (hoặc làm mờ nhẹ phần nền) và giữ nhân vật từ F. Cách khác là dùng hình KIE 1080p đã có sẵn (hinh_1080p_kie_f001-395.mp4) cho các shot cận. Cả hai cách đều chưa thử, cần hỏi người dùng trước khi sửa.
- **Soát chéo (đã soát: đúng):** Đo độc lập ở f100 bằng |Y − gblur σ1.5| tại 1080p. Gạch phải và gạch trái lần lượt: gốc lanczos 0.73/0.77, F 2.91/3.03, KIE 0.73/0.80, animev3 0.93/0.97, x4plus-anime 2.21/2.03. Lông Bò (ngực/má): gốc 1.85/1.85, F 2.83/2.79, KIE 6.13/5.19. Tỉ lệ nền/lông: gốc khoảng 0.4, F khoảng 1.03–1.09, KIE 0.12–0.15. Ở thang 480p, gạch f100 của F gấp 1.9 lần gốc, KIE 0.84 lần. Xem crop 100%: gạch của F có mạch vữa sắc như đang lấy nét, còn gốc và KIE vẫn mờ. Đo theo vùng của tôi thì nền nét NGANG lông Bò, chưa hẳn nét hơn; tỉ lệ 1.3–1.9 của agent là vùng khác. Câu "x4plus-anime còn nặng hơn" mâu thuẫn với số đo gạch: XA 2.2 so với F 2.9, và bảng của chính agent cũng ghi 1.14 so với 2.36. Ảnh: C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/SOAT/up_gach_long_f100_G_F_K.png

![](anh/UP_UP_crop_gach_la_f100.png)

![](anh/UP_UP_crop_gach_S03_f100.png)

![](anh/UP_UP_crop_gach_cay_f310.png)

![](anh/UP_UP_crop_khan_ban_f310.png)

![](anh/UP_texture_table.txt)

### UP-2 · Trung bình · Texture tường gạch nhấp nháy theo thời gian

- **Vị trí:** Tường gạch S03 f88–109 và S05 f172–206 (vùng x1480–1720, y60–460); S09 f289–331 (x150–1050, y90–210); S10 f334–395 (x20–200, y220–620)
- **Bằng chứng:** Độ chênh trung bình giữa hai frame liền kề, F so với gốc lanczos: S03 0.593/0.090, S05 0.545/0.072, S09 0.479/0.145, S10 0.316/0.150. Tỉ lệ pixel đổi quá 3 mức: F 3.28% / 2.96% / 2.91% / 0.94%; gốc 0.00% / 0.00% / 0.06% / 0.08%. Ở S03/S05, KIE là 0.253/0.264 và animev3 0.087/0.079, gần bằng gốc. Nhịp nhấp nháy của F trùng với nhịp của gốc (hệ số tương quan 0.95 / 0.87 / 0.88 / 0.93). Tường vữa trơn S04 không bị (F 0.149, gốc 0.113, chỉ 0.01% pixel đổi quá 3 mức). Ảnh hiệu hai frame f95–96 khuếch đại 12 lần: vùng gạch của F lấm tấm trắng, các bản khác gần như đen.
- **Chi tiết:** Model biến nhiễu nén rất nhỏ khác nhau ở từng frame của hình 480p thành texture gạch khác nhau ở mỗi frame, nên mặt gạch lăn tăn dù máy quay đứng yên. Lỗi rõ nhất ở các cận Bò trên nền gạch. Biên độ nhỏ, chủ yếu 3–6 mức (0.43–0.68% pixel đổi quá 6 mức): người kỹ tính hoặc xem màn lớn sẽ thấy. Chưa tách riêng được phần do bộ mã hóa x264. Phần do các lần mã hóa lại khi xóa logo hay thêm outro không đáng kể, vì F so với x4plus thô đạt 46.5 dB.
- **Đề xuất:** Có thể khử nhiễu theo thời gian, chỉ ở vùng nền của các shot gạch (ví dụ atadenoise hoặc hqdn3d mạnh về thời gian), hoặc ghép nền từ animev3. Chưa thử, cần hỏi người dùng trước khi sửa.
- **Soát chéo (đã soát: đúng một phần):** Số đo đúng, nhưng nên hạ mức độ xuống thap: chưa chứng minh được là nhìn thấy bằng mắt. Mức thay đổi trung bình chỉ khoảng 0.5 mức Y, và f95/f96 phóng 2 lần trông y hệt nhau. Có thể ghi lại để khử nhiễu theo thời gian nếu làm lại. — Đo lại cùng vùng x1480–1720, y60–460, lấy hiệu Y giữa hai frame liền kề. S03 (f88–109): F 0.50, gốc 480p lanczos 0.076. S05 (f172–206): F 0.47, gốc 0.061. Tỉ lệ pixel đổi quá 3 mức: F 3.2%/3.0%, gốc khoảng 0.00%. Quá 6 mức: F 0.50%/0.44%. Tương quan F với gốc 0.95/0.87, khớp con số đã nêu. Tương quan với frame B chỉ 0.25/−0.11, nên không phải nhịp GOP của x264. Số của KIE lệch so với mô tả: tôi đo 0.356/0.236, mô tả ghi 0.253/0.264. Ảnh hiệu khuếch đại 12 lần cho thấy đốm lấm tấm thưa. Ảnh: evidence/SOAT_DL/up_f95_f96_2x_diffx12.png, số liệu ở dF.txt, dG.txt, dK.txt, tF3.txt, tF6.txt.

![](anh/UP_UP_flicker_diff_x12_S03_f95-96.png)

![](anh/UP_flicker_pct.txt)

![](anh/UP_flicker_table.txt)

### UP-3 · Trung bình · Lông tơ Vịt và lông Bò bệt kiểu nét cọ sơn dầu, trông như nhựa

- **Vị trí:** Lông tơ ở mặt và cổ Vịt S04 f140; Vịt cảnh xa S01 f30; lông ngực Bò S10 f380; tai và mí Bò S03 f100; mặt Bò S07 f250 và S01 f30
- **Bằng chứng:** Chi tiết mịn ở 1080p, vùng lông mặt và cổ Vịt f140: F 1.08/1.19, KIE 1.78/1.50, animev3 0.75/0.62, lanczos 0.54/0.50. Lông ngực Bò f380: F 2.08, KIE 5.31. Ở thang 480p, F vẫn giữ 1.06–1.28 lần chi tiết gốc nên không xóa chi tiết; animev3 làm mất (0.77–0.87 lần). Ảnh crop 100%: lông của F thành nét cọ trơn, có gai trắng chĩa ra ở mép lông ngực Bò f380, mũi Bò f100 mất lỗ chân lông, Vịt xa ở f30 trông như đồ chơi nhựa.
- **Chi tiết:** x4plus không xóa lông mà vẽ lại thành mảng trơn với vài nét cọ, mất độ bông mềm của hình gốc. KIE cho lông thật hơn nhưng lại bịa quá tay (Vịt f30 xù như nhím). x4plus-anime bệt hơn F và có viền sáng quanh mí Bò f100. Người xem trên điện thoại khó thấy; ở cận cảnh S04/S06/S08/S10 trên màn lớn thì thấy rõ.
- **Đề xuất:** Chấp nhận được nếu chỉ đăng mạng xã hội trên điện thoại. Nếu cần chất lông thật cho các cận Vịt và Bò, cân nhắc dùng hình KIE đã có cho các shot đó; cần hỏi người dùng trước.
- **Soát chéo (đã soát: đúng một phần):** Hạ xuống thap. Lông của F hơi bệt kiểu vẽ khi so với KIE, nhưng giữ được khoảng 1.0–1.35 lần chi tiết gốc. Chữ "như nhựa" là phóng đại. Ảnh: C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/SOAT/up_vit_long_f140_G_F_K.png — Đo ở f140. Tại 1080p, má và cổ Vịt: gốc 0.62/0.97, F 1.01/2.12, KIE 1.96/2.82, animev3 0.76/1.03. Tại 480p: má F 0.74 so với gốc 0.73, cổ 1.56 so với 1.16. Như vậy F không làm mất chi tiết so với hình gốc, chỉ kém KIE về độ sợi lông. Xem crop 100%: lông của F mượt hơn, ở cổ có vệt kiểu nét cọ, nhưng vẫn bông, chưa tới mức "như nhựa". Hình gốc Seedance vốn đã mềm.

![](anh/UP_UP_crop_vit_long_to_f140.png)

![](anh/UP_UP_crop_vit_toc_f140.png)

![](anh/UP_UP_crop_bo_long_nguc_f380.png)

![](anh/UP_UP_crop_bo_long_tai_f100.png)

![](anh/UP_UP_crop_bo_mat_mui_f100.png)

![](anh/UP_UP_crop_bo_mat_f250.png)

![](anh/UP_UP_crop_bo_xa_f030.png)

![](anh/UP_UP_crop_vit_xa_f030.png)

### UP-4 · Thấp · Mắt trái Vịt ở S06 có mảng trắng lớn và gai như lông mi, có sẵn từ hình gốc, F làm rõ hơn

- **Vị trí:** S06 f208–229, mắt bên trái khung hình (quanh x850, y400)
- **Bằng chứng:** Dải crop hình gốc lanczos (hàng trên) so với F (hàng dưới); các ô n0–n5 là f208, f212, f216, f220, f224, f229. Hình gốc 480p đã có đốm trắng chiếm khoảng nửa trên của mắt và 2–3 gai nhỏ bên phải. Ở F, mép mắt và các gai sắc hơn. Ảnh zoom 3 lần f220 cho thấy cả 5 bản đều có chi tiết này.
- **Chi tiết:** Upscale không tạo ra lỗi này. Tuy vậy, mảng trắng lớn và gai có thể bị đọc thành lòng trắng hoặc mi, trái quy tắc mắt Vịt là hạt cườm. Chưa chắc là vi phạm, vì có thể chỉ là đốm phản chiếu. Lỗi thuộc hình Seedance gốc, không thuộc khâu upscale.
- **Đề xuất:** Báo cho người dùng tự xem S06 và quyết định có cần sửa mắt không. Theo quy tắc, sửa ảnh phải hỏi trước.

![](anh/UP_UP_mat_vit_trai_S06_goc_vs_F.png)

![](anh/UP_UP_zoom3x_mat_vit_f220.png)

### UP-5 · Thông tin · Upscale giữ đúng mắt Vịt và nét mặt nhân vật

- **Vị trí:** f75 (S02), f220 (S06), f275 (S08); nét mặt Bò f30, f100, f250
- **Bằng chứng:** Mắt Vịt ở cả 5 bản vẫn là hạt cườm đen, không thêm lòng trắng hay mí. Số pixel đen (Y<60) của mắt phải, gốc so với F: f220 1881/1851 (−1.6%), f275 1684/1817 (+7.9%); không có pixel trắng nào (Y>200) trong khung mắt phải. Mắt trái tăng 12–22% vì bản lanczos của gốc mờ hơn. Ảnh zoom 3 lần: F chỉ làm mép hạt cườm sắc hơn, chỗ lõm và vệt sáng nhỏ vốn có trong gốc. Bò và Vịt giữ nguyên biểu cảm (mí sụp f100, mắt trợn f250, miệng f30).
- **Chi tiết:** Không phát hiện upscale làm đổi mắt Vịt hay nét mặt.
- **Đề xuất:** Không cần sửa.

![](anh/UP_UP_zoom3x_mat_vit_f220.png)

![](anh/UP_UP_zoom3x_mat_vit_f275.png)

![](anh/UP_UP_zoom_mat_vit_nho_f075.png)

![](anh/UP_UP_crop_mat_vit_f220.png)

![](anh/UP_UP_crop_mat_vit_f275.png)

### UP-6 · Thông tin · Phụ đề được vẽ sau khi upscale, ở 1080p, nét chữ sắc

- **Vị trí:** Toàn bộ phụ đề f1–395; đo tại f250 "cái mày chọn rau câu?"
- **Bằng chứng:** Trên pixel chữ (Y>225), F lệch so với animev3 / x4p-anime / KIE preview v009 lần lượt 1.42 / 1.28 / 1.93 mức, chỉ ngang nhiễu nén. Trên pixel nền, mức lệch là 5.56 / 4.71 / 9.34. Ảnh zoom 3 lần cho thấy chữ và viền đen giống hệt nhau ở cả 4 bản.
- **Chi tiết:** Nét chữ giống nhau ở mọi bản dù nền khác nhau, nghĩa là phụ đề được vẽ bằng cùng một cách ở 1080p, sau khi upscale, giống như bản KIE preview. Model không làm méo dấu tiếng Việt.
- **Đề xuất:** Không cần sửa.

![](anh/UP_UP_zoom3x_phu_de_f250.png)

### UP-7 · Thông tin · F không có viền sáng đáng kể; x4plus-anime thì có

- **Vị trí:** Mép tóc Vịt áp tường f140 (x1200–1340, y200–300); sừng Bò áp nan gỗ f100; mí mắt Bò f100
- **Bằng chứng:** Độ vọt sáng ở mép tóc, tính trên 100 dòng: F lớn nhất 1 mức, lanczos 0, animev3 0, x4p-anime 8, KIE 10. Ảnh zoom 3 lần: x4p-anime có đường viền kép sáng dọc mép tóc, F thì sạch. x4p-anime còn có viền sáng quanh mí Bò f100.
- **Chi tiết:** Lỗi viền sáng thường gặp của Real-ESRGAN không xuất hiện ở F.
- **Đề xuất:** Không cần sửa.

![](anh/UP_UP_zoom3x_vien_halo_f140_f100.png)

![](anh/UP_UP_crop_bo_mat_mui_f100.png)

### UP-8 · Thông tin · Bảng độ nét và độ giống hình gốc của 5 bản

- **Vị trí:** 10 frame f30, f75, f100, f140, f190, f220, f250, f275, f310, f380 (mỗi shot một frame, dòng 0–899); PSNR và SSIM tính trên f1–395
- **Bằng chứng:** Lần lượt lanczos / KIE / animev3 / x4p-anime / F: phương sai Laplacian 9.7 / 136.1 / 28.1 / 119.0 / 109.6; gradient Sobel 21.35 / 27.68 / 21.88 / 26.28 / 27.39; blurdetect 8.39 / 6.96 / 7.99 / 6.64 / 6.31. PSNR so với gốc 480p (bỏ phụ đề), lần lượt KIE / animev3 / x4p-anime / F: 34.80 / 41.02 / 36.54 / 37.58 dB; SSIM 0.956 / 0.983 / 0.962 / 0.969. Độ sáng lệch so với gốc: F −3.75, KIE −2.62, x4p-anime −3.44, animev3 −0.83 mức luma. F so với bản x4plus thô: 46.5 dB.
- **Chi tiết:** F nét nhất theo blurdetect và gần bằng KIE về gradient. animev3 giống gốc nhất nhưng gần như không nét hơn lanczos. KIE lệch gốc nhiều nhất vì bịa lông nhiều nhất. F hơi tối hơn gốc, khoảng 1.5%, mắt thường khó thấy. Bảng số chi tiết nằm trong thư mục so_lieu.
- **Đề xuất:** Chỉ là số liệu tham khảo.

![](anh/UP_sharp_table.txt)

![](anh/UP_blur_table.txt)

![](anh/UP_fidelity.txt)

### UP-9 · Thông tin · Bản chốt Rau-cau-done.mp4 dùng hình của F

- **Vị trí:** Rau-cau-done.mp4 frame 30fps số 125, 250, 385 (cùng thời điểm với F frame 0-based 100, 200, 308)
- **Bằng chứng:** PSNR của Rau-cau-done so với F là 41.6 / 42.0 / 41.7 dB; so với KIE 27.4 / 26.8 / 26.6; so với animev3 khoảng 30; so với x4p-anime 30.5–31.3.
- **Chi tiết:** Hình của bản chốt 11-23 lấy từ x4plus (F), nên các lỗi UP-1, UP-2, UP-3 đều có trong bản chốt.
- **Đề xuất:** Nếu quyết định sửa nền hoặc nhấp nháy thì phải dựng lại cả bản chốt; cần hỏi người dùng.

![](anh/UP_fidelity.txt)

### UP-10 · Thông tin · Xếp hạng các bản cho clip này: KIE > x4plus (F) > animevideov3 > x4plus-anime > lanczos

- **Vị trí:** f1–395, so sánh trên cùng frame
- **Bằng chứng:** (1) KIE: lông thật nhất (chi tiết lông ngực Bò 5.31, F là 2.08); giữ độ mờ của nền (tỉ lệ nền/nhân vật 0.10–0.20); gạch S03/S05 nhấp nháy ít hơn F khoảng 2.3 lần (0.253/0.264 so với 0.593/0.545). Nhược điểm: lệch gốc nhiều nhất (34.8 dB), bịa lông quá tay ở Vịt xa f30, nhấp nháy ở S09 không kém F (0.542, 1.54% pixel đổi quá 3 mức) và tốn credit (24,69). (2) F: nét nhất (blurdetect 6.31), không viền sáng (vọt sáng 1 mức), giữ mắt và nét mặt, PSNR 37.6 dB. Nhược điểm là UP-1, UP-2, UP-3. (3) animevideov3: giống gốc nhất (41.0 dB, SSIM 0.983), không nhấp nháy, nhưng gần như không nét hơn lanczos (Laplacian 28.1 so với 9.7, blurdetect 7.99 so với 8.39) và lông láng như sáp (0.77–0.87 lần chi tiết gốc). (4) x4plus-anime: viền sáng 8 mức, lá cây bịa kiểu cắt giấy mạnh nhất (tỉ lệ nền/nhân vật 1.54 ở cây treo f100), PSNR 36.5, S09 nhấp nháy 2.06% pixel đổi quá 3 mức. (5) lanczos: mềm nhất (Laplacian 9.7).
- **Chi tiết:** Trong các bản chạy trên máy, F là lựa chọn hợp lý nhất và đã được dùng cho bản chốt. KIE đẹp hơn ở các cận lông và nền mờ, nhưng bịa chi tiết nhiều hơn và tốn credit. Xếp animevideov3 trên x4plus-anime vì sạch lỗi, dù gần như không tăng độ nét.
- **Đề xuất:** Giữ F nếu chỉ đăng mạng xã hội. Nếu cần chất lượng màn lớn thì xử lý UP-1 và UP-2 ở các shot gạch S03/S05/S07/S09, hoặc thay bằng hình KIE cho các shot cận; cần hỏi người dùng trước.

![](anh/UP_UP_crop_rau_cau_f310.png)

![](anh/UP_UP_crop_gach_la_f100.png)

![](anh/UP_UP_crop_bo_mat_f250.png)

![](anh/UP_texture_table.txt)

## Kỹ thuật file và đăng tải

Về kỹ thuật, file sạch. Nén CRF 16, 7.93 Mb/s. Crop 100% không thấy khối hay banding, kể cả ở frame ít bit nhất. Mọi điểm cắt shot và đầu outro đều có I-frame. Tiếng và hình dài đúng bằng nhau, 19.458333 s. Loudness −14.0 LUFS, TP −1.5 dBFS, hợp YouTube. Lỗi kỹ thuật chính là tag màu lệch chuẩn: transfer=13 (sRGB), matrix=2 (để trống), không có hộp colr. Trình phát thường đoán đúng BT.709 và CapCut đã giữ nguyên màu. Riêng ffmpeg lại đọc file thành BT.601: hai file pixel y hệt so ra chỉ được PSNR Y 39.5 dB. Sửa bằng remux không nén lại, đã thử thành công. Về đăng tải: bản 16:9 dùng được cho YouTube và Facebook feed. Chưa có bản 9:16 nên không thành Shorts và sẽ hiện nhỏ trên TikTok/Reels; cắt giữa 9:16 thì mất nhân vật và mất outro. Bản chốt Rau-cau-done giữ đúng màu và phần chính (PSNR Y 49.3 dB). Nhưng nó đổi 24→30 fps bằng cách lặp 1/5 frame nên giật nhịp, và bỏ f395 (hụt 0.025 s). Outro mới của nó có 2 hình sao ✦ ở góc dưới phải, cần xem lại.

**Số liệu chính**

- 1920×1080, H.264 High@L5.0 (ref=5), CRF 16, 24p CFR, 467 frame = 19.458333 s, closed GOP, faststart
- Video 7.93 Mb/s. Theo shot từ 5.38 Mb/s (S04) đến 13.04 Mb/s (S03); outro 7.31 Mb/s; đỉnh 1 giây 12.6 Mb/s; frame lớn nhất f170 (I, 634.6 KB)
- 11 I (10 IDR tại f1, 52, 87, 170, 207, 231, 261, 287, 332, 396; f110 là I thường), 146 P, 310 B. GOP dài nhất 83 frame (f87–169, 3.46 s)
- VUI: colour_primaries=1, transfer=13 (sRGB), matrix=2 (để trống), full_range=0; không có hộp colr. Rau-cau-done: 1/1/1 + colr nclx
- ffmpeg 9.0.2 coi matrix để trống là BT.601: hai file pixel y hệt chỉ được PSNR Y 39.5 dB. f140 thạch RGB 59/83/0 (đọc 709) so với 61/92/1 (đọc 601)
- Điểm ngoài 16–235: Y<16 trung bình 0.016%/frame, Y>235 0.07%/frame (tối đa 0.28% ở f449); nền trắng outro Y=235
- A/V cùng 19.458333 s, start 0; −14.0 LUFS, TP −1.5 dBFS, LRA 7.8 LU; AAC 48 kHz 148 kb/s, gần như mono nhân đôi (L−R −69.9 dB)
- Rau-cau-done: 30p lặp 1/5 frame (mpdecimate bỏ 117/583 frame); PSNR Y 49.3 dB so với bản này; mất f395 (hụt 0.025 s); Main@4.0, 9.95 Mb/s, GOP cố định 150 frame

### KT-1 · Cao · Chưa có bản 9:16: không lên được YouTube Shorts, trên TikTok/Reels sẽ hiện nhỏ giữa viền đen

- **Vị trí:** Toàn clip. Ví dụ f1, f70, f275, outro f440; phụ đề f40, f160, f250
- **Bằng chứng:** Vẽ khung 9:16 cắt giữa (608×1080, x=656–1264). f1: Bò nằm ngoài khung. f70: Vịt bị cắt nửa người. f440: outro mất chữ "halo club" và 3/5 nhân vật. Phụ đề dài nhất "cái mày chọn rau câu?" rộng khoảng x 672–1248, mỗi bên chỉ dư 8–16 px; chân chữ ở y≈996, tức 8% đáy khung.
- **Chi tiết:** Theo quy định công khai tới 2025, YouTube Shorts chỉ nhận video vuông hoặc dọc. Bản quy định mới chưa kiểm tra được vì không có mạng. File 16:9 này sẽ lên YouTube thành video thường. TikTok và Reels vẫn nhận 16:9 nhưng hình nhỏ, có viền đen. Cắt giữa máy móc thì mất nhân vật và mất outro. Phụ đề lại nằm đúng vùng chữ caption và nút của TikTok/Reels. PROJECT_INDEX cũng đã ghi bản dọc phải dời phụ đề. Lỗi này chỉ áp dụng nếu định đăng lên các nền tảng dọc.
- **Đề xuất:** Dựng riêng bản 1080×1920: reframe từng shot theo nhân vật đang nói, dời phụ đề lên khoảng 60–70% chiều cao, làm lại outro theo khung dọc. Dựng từ file đã sửa tag (KT-2) và khai báo bt709 khi xử lý bằng ffmpeg.
- **Soát chéo (đã soát: đúng một phần):** Mức độ nên là trung_binh, ghi là việc giao bản 9:16 còn mở chứ không phải lỗi của F. Phát hiện thật đáng ghi là vùng an toàn để cắt dọc không được giữ (f1, f70, outro). Lề phụ đề đo lại khoảng 20 px mỗi bên tính tới lõi chữ trắng. Ảnh: C:/Users/PC/AppData/Local/Temp/claude/8d50c2f30429163e/04e1153d-2beb-48ee-90b5-166396a355c5/scratchpad/clip_analysis/evidence/SOAT/khung_doc_4f.jpg — Số đo đúng. Tôi vẽ khung giữa 608x1080 (x=656–1264) và tự xem: f1 Bò đứng ở cửa, nằm ngoài khung; f70 Vịt bị mép trái cắt nửa người; f440 chỉ còn Bò và một phần Vịt, chữ "halo club" bị cắt, mất mèo, chó và gà. Phụ đề f250 "cái mày chọn rau câu?": lõi chữ trắng ở x 676–1242, chân chữ ở y≈1006, nên mỗi bên còn dư khoảng 20–22 px tính tới lõi trắng (viền tối ăn thêm vài px). Nhưng đây không phải lỗi của chính clip F: 16:9 là khung đã khóa trong PROJECT_INDEX, còn bản dọc 9:16 là việc còn mở (câu hỏi 6.1). Bản chốt Rau-cau-done cũng là 16:9. Câu "phụ đề nằm đúng vùng caption TikTok/Reels" chỉ đúng với bản đã cắt dọc; khi đăng nguyên 16:9 thì hình có viền đen, phụ đề không bị che. Quy định Shorts năm 2026 chưa kiểm được.

![](anh/KT_KT_khung_doc_9x16_giua_f1_f70_f275_f440.png)

![](anh/KT_KT_phu_de_vs_khung_doc_9x16_giua_f40_f160_f250.png)

### KT-2 · Trung bình · Tag màu lệch chuẩn: transfer sRGB, matrix để trống, không có hộp colr

- **Vị trí:** Toàn file: SPS/VUI của H.264 và container MP4
- **Bằng chứng:** trace_headers đọc SPS: colour_primaries=1, transfer_characteristics=13, matrix_coefficients=2 (unspecified), video_full_range_flag=0. MP4 không có hộp 'colr'; Rau-cau-done có colr nclx 1/1/1. Thử trong scratchpad: remux đổi tag rồi so với bản gốc, đặt cùng tag thì PSNR = inf (pixel y hệt). Không chỉnh tag thì ffmpeg 9.0.2 tự đổi ma trận, PSNR Y chỉ còn 39.5 dB. Đọc f140 theo hai ma trận: thạch RGB 59/83/0 (709) và 61/92/1 (601); mỏ vịt 175/111/43 và 169/108/47.
- **Chi tiết:** Chrome, YouTube, VLC/mpv và iOS thường đoán BT.709 cho video HD khi matrix để trống, nên hiển thị giống Rau-cau-done. CapCut đã đọc đúng: Rau-cau-done giữ nguyên YUV, lệch trung bình YAVG 0.02, UAVG 0.05, PSNR Y 49.3 dB. Rủi ro thứ nhất: công cụ dựa trên ffmpeg/swscale coi matrix để trống là BT.601. Nếu dùng ffmpeg dựng bản dọc hay ghép thêm mà không khai báo, màu sẽ lệch: xanh ngả vàng, cam nhạt đi. Rủi ro thứ hai: transfer=13 (sRGB) khác 709; trình phát có quản lý màu (Safari/QuickTime) có thể hiển thị sáng tối khác một chút. Điểm này chưa kiểm được trên thiết bị Apple. Bên trong file không thấy lệch ma trận: tường f140 lệch nguồn ≤1 mức. Ở thạch, mô hình lệch 601↔709 dự đoán V −2.8 nhưng đo được +1.3.
- **Đề xuất:** Remux không nén lại: ffmpeg -i in.mp4 -map 0 -c copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart out.mp4. Đã thử trong scratchpad: pixel y hệt, có colr nclx 1/1/1, đủ 467 frame. Từ lần sau, khai báo cùng ma trận bt709 cho cả bước trích PNG và bước encode, rồi gắn tag bt709 để giữ nguyên giá trị YUV như hiện tại.
- **Soát chéo (đã soát: đúng):** Tự đo lại trên F: trace_headers đọc SPS ra colour_primaries=1, transfer=13, matrix=2, full_range=0. Quét byte không thấy hộp 'colr' trong F. Rau-cau-done có colr nclx 0001/0001/0001. Giải mã f140 bằng ffmpeg mặc định cho kết quả y hệt khi ép in_color_matrix=bt601 (PSNR inf), còn so với giải mã bt709 thì PSNR RGB chỉ 41.6 dB. Vậy công cụ dựa trên swscale sẽ đọc thành 601 nếu không khai báo, đúng như mô tả. Phần Safari/QuickTime với transfer=13 chưa kiểm, đúng như chính phát hiện đã ghi. Mức trung_binh chấp nhận được, vì chỉ cần remux sửa tag, rẻ và nên làm trước khi đăng. Ảnh: evidence/SOAT_DL/kt_f140_default.png, kt_f140_709.png, kt_f140_601.png.

![](anh/KT_KT_f140_ma_tran_709_vs_601.png)

### KT-3 · Trung bình · Rau-cau-done đổi 24→30 fps bằng cách lặp frame (1/5), làm giật nhịp

- **Vị trí:** Rau-cau-done.mp4, toàn clip: frame lặp ở f2, f7, f12, f17… (cứ 5 frame một lần)
- **Bằng chứng:** YDIF trên Rau-cau-done: frame lặp chỉ 0.01–0.06, frame thường khoảng 1.0–1.6. mpdecimate giữ 466/583 frame, tức 117 frame trùng. Không có frame trộn: frame 30 fps thứ n lấy đúng frame gốc floor(0.8n). Phép so khớp này có lệch YAVG trung bình nhỏ nhất, 0.025.
- **Chi tiết:** Cứ 4 frame gốc thì có 1 frame bị giữ 66.7 ms thay vì 33.3 ms. Trên màn 60 Hz nhịp thành 2-2-2-4, so với 2-3-2-3 của 24p. Trên màn 120 Hz, 24p chạy đều 5-5 còn bản này 4-4-4-8. Lộ rõ hơn khi máy quay hoặc nhân vật chuyển động đều: S01 Bò đi vào, S07 zoom nhanh f237–243. Không thêm chi tiết hình nào, chỉ làm file nặng hơn.
- **Đề xuất:** Xuất lại từ CapCut ở 24 fps. YouTube, TikTok và Reels đều nhận 24 fps. Nếu buộc phải 30 fps thì đừng bật nội suy hay optical flow.
- **Soát chéo (đã soát: đúng):** Ghi thêm: ở outro (từ n494) vị trí frame lặp lệch pha thành n495, 500, …; mpdecimate mặc định ra 423 chứ không phải 466. — Phát hiện này nói về Rau-cau-done, không phải F, và không bị nhầm. Bản chốt có 583 frame ở 30 fps. YDIF (đo ở 480x270) ở các frame 1-based 2, 7, 12, 17… là 0.01–0.06, các frame thường 0.9–1.8. Tổng cộng 117 vị trí lặp: 99 ở phần chính và 18 ở outro. Ở outro nhịp lặp lệch pha sang n495, 500, … 580. 583−117 = 466 frame khác nhau. mpdecimate mặc định cho tôi 423 frame, vì nó bỏ cả các frame đứng hình; con số 466 là đúng theo đếm nhịp lặp. Ở n0=297 (bản chốt) đúng là frame f238 của F, khớp với ánh xạ floor(0.8n). Mức trung_binh chấp nhận được, nhưng đây là cách đổi 24→30 phổ biến và chỉ người kỹ tính mới thấy.

### KT-4 · Trung bình · Outro của Rau-cau-done có 2 hình sao 4 cánh ✦ ở góc dưới phải (chưa chắc là dấu Flow)

- **Vị trí:** Rau-cau-done f494–583 (16.433–19.433 s), vùng khoảng x 1690–1850, y 880–1010
- **Bằng chứng:** Cả 8 frame lấy mẫu từ f494 đến f583 đều có một sao đặc và một sao mờ cạnh chân chó, vị trí xê dịch 30–40 px. Outro của bản này ở cùng góc thì sạch (f440). Outro của Rau-cau-done khác hẳn bản này: từ f494 PSNR Y chỉ khoảng 11.6 dB, logo "HALO CLUB" màu pastel, 7 nhân vật (thêm 2 con heo).
- **Chi tiết:** Hình sao giống dấu ✦ của Google Flow và nằm đúng vùng góc dưới phải, chỗ bản này đã xóa dấu. Nhưng nó di chuyển theo chân chó và có thêm một bản mờ, nên cũng có thể là hiệu ứng lấp lánh của cảnh. Chưa kết luận được.
- **Đề xuất:** Xem bằng mắt ở 100%. Nếu đúng là dấu Flow thì xóa như đã làm ở bản này rồi mới đăng.
- **Soát chéo (đã soát: đúng một phần):** Đã kết luận được, không còn 'chưa chắc'. Lấy trung bình 72 frame file nguồn Outro/Characters_performing…_06c386b3_1080p.mp4 ở góc dưới phải thì còn lại đúng một sao sắc nét, đứng yên, ở khoảng x1702–1778, y862–938. Đó là sao mờ, tức dấu ✦ phủ cố định của Flow. Sao đặc thì chạy theo chân chó (dọc khoảng 60 px, ngang khoảng 20 px, không phải 30–40 px), nên là chi tiết do AI vẽ trong cảnh. Ảnh logo tham chiếu halo_club_logo.jpg cũng có sẵn ✦ ở góc dưới phải. Vùng chung là x1700–1830, y860–1010. Lỗi thuộc Rau-cau-done f494–583, không thuộc F. Mức độ nên là cao, giống OT-1, vì sao trắng đặc cỡ khoảng 70 px nằm trên chân chó suốt 3 s. Phát hiện này trùng với OT-1. — Mốc outro của Rau-cau-done đúng: scdet cho cắt tại idx 493, tức f494 = 16.433 s. Đã tự xem 8 frame (f494, 506, … 583) có lưới và ảnh trung bình thời gian. Góc dưới phải của F f396/431/451/467 không có sao, trung bình 72 frame cũng không thấy dấu đứng yên. Rau-cau-done có 7 nhân vật (có 2 heo), chữ HALO CLUB pastel: đúng. Ảnh: evidence/SOAT_DL/ot_done_br_grid8.png, outro_src_br_grid8.png, outro_src_br_tmix72.png, F_outro_br_tmix72.png.

![](anh/KT_KT_Rau-cau-done_outro_vung_1600-1920x840-1080_8_frame.png)

![](anh/KT_KT_goc_duoi_phai_outro_ban_nay_f440_vs_done_f550_f580.png)

![](anh/KT_KT_outro_ban_nay_f440_vs_Rau-cau-done_f550.png)

### KT-5 · Thấp · Level H.264 5.0 do dùng 5 khung tham chiếu ở 1080p, kén thiết bị cũ

- **Vị trí:** Toàn file (SPS)
- **Bằng chứng:** avc1.640032: level_idc=50, max_num_ref_frames=5, max_dec_frame_buffering=5. Tham số x264: crf=16 ref=5 bframes=3 b_pyramid=2 keyint=250 keyint_min=24 scenecut=40 open_gop=0. Rau-cau-done là Main@4.0 (avc1.4d4028).
- **Chi tiết:** Ở 1080p, L4.1 chỉ cho tối đa 4 khung tham chiếu, nên x264 gắn L5.0. YouTube, TikTok và Facebook luôn nén lại nên không ảnh hưởng việc đăng. Chỉ rủi ro khi gửi file thẳng cho TV, đầu phát hay điện thoại cũ chỉ giải mã tới L4.1.
- **Đề xuất:** Nếu cần bản phát trực tiếp: encode với -level 4.1 -refs 4. Chỉ upload thì không cần sửa.

### KT-6 · Thấp · Vùng tối hơi tối hơn và màu hơi nhạt hơn so với nguồn 480p

- **Vị trí:** f1–395, rõ nhất ở S03, S05, S07
- **Bằng chứng:** Trung bình theo shot, lấy bản này trừ nguồn hinh_goc_480p: YLOW −1.3 đến −5.0 (S03 −5.0, S05 −4.6, S07 −5.0); YAVG −0.9 đến −2.7; SATAVG −0.2 đến −0.8, tức khoảng −3% đến −7%. Bản KIE lệch ít hơn: YLOW −0.3 đến −1.5. Ở S09 f330 vùng tóc Vịt có YLOW=16 nhưng không lộ khối.
- **Chi tiết:** Không phải do tag hay do nén: CRF không làm đổi mức sáng, và Rau-cau-done giữ nguyên mức này. Nhiều khả năng sinh ra ở bước upscale x4plus, nhưng chưa tách riêng được. Chỉ thấy khi đặt cạnh bản nguồn hoặc bản KIE.
- **Đề xuất:** Không bắt buộc sửa. Nếu muốn khớp nguồn thì nâng nhẹ vùng tối ở bước encode.

![](anh/KT_KT_toi_S09_f330_toc_vit_100pct_va_khuech_dai_x6.png)

### KT-7 · Thông tin · Chất lượng nén tốt: không thấy khối hay banding

- **Vị trí:** Bitrate theo shot; crop ở f168, f229, f330, f466, f238, f242
- **Bằng chứng:** Bitrate theo shot (Mb/s): S01 6.79, S02 7.22, S03 13.04, S04 5.38, S05 10.00, S06 6.04, S07 12.17, S08 6.28, S09 8.77, S10 8.09, outro 7.31; phần chính 8.04. Đỉnh 1 giây 12.6 Mb/s ở giây thứ 7. Đã crop 100% rồi khuếch đại độ sáng ×10–16 ở các frame ít bit nhất: tường S04 f168, tường S06 f229 (frame B chỉ 2.6 KB), vùng tối S09 f330, nền trắng outro f466, chuyển động nhanh S07 f238/f242. Không có viền khối 8×8 hay 16×16, không có dải banding; chỉ có hạt nhiễu mịn và chút nhiễu quanh chữ outro, phải khuếch đại ×16 mới thấy. Nền trắng outro Y=234–235, U/V 127–129. Tường của bản này mượt hơn nguồn 480p, vốn có vết nén loang.
- **Chi tiết:** Bitrate tự phân bổ theo độ chi tiết: cận mặt Bò với nền gạch tốn nhiều bit nhất, Vịt trước tường trơn tốn ít nhất. CRF 16 dư chất lượng cho bản master.
- **Đề xuất:** Giữ CRF 16, không cần tăng bitrate.

![](anh/KT_KT_bang_tuong_S04_f168_100pct_va_khuech_dai_x10.png)

![](anh/KT_KT_bang_tuong_S06_f229_100pct_va_khuech_dai_x10.png)

![](anh/KT_KT_zoom300_tuong_S06_f229_khuech_dai_x12.png)

![](anh/KT_KT_soc_doc_tuong_S04_f168_ban_nay_vs_nguon480p_khuech_dai_x12.png)

![](anh/KT_KT_outro_f466_chu_halo_100pct_va_khuech_dai_lech_trang_x16.png)

![](anh/KT_KT_chuyen_dong_S07_f238_f242_100pct.png)

### KT-8 · Thông tin · Cấu trúc GOP: I-frame trùng mọi điểm cắt, GOP dài nhất 83 frame

- **Vị trí:** IDR tại f1, 52, 87, 170, 207, 231, 261, 287, 332, 396; I thường tại f110
- **Bằng chứng:** Bảng stss trùng khớp với 10 IDR. f110 (đầu S04) là I thường, không phải IDR, vì chỉ cách f87 có 23 frame, dưới keyint_min 24. Độ dài các GOP: 51, 35, 83, 37, 24, 30, 26, 45, 64, 72 frame. Dài nhất 83 frame = 3.46 s (f87–169). Closed GOP; keyint 250 chưa lần nào chạm tới.
- **Chi tiết:** Tua tới đoạn S03–S04 phải giải mã tối đa 82 frame kể từ f87; với máy hiện nay không đáng kể. Trong CapCut hay phần mềm dựng, kéo thanh thời gian ở đoạn này có thể hơi trễ. YouTube khuyến nghị closed GOP dài khoảng nửa fps, nhưng nền tảng nén lại toàn bộ nên không ảnh hưởng.
- **Đề xuất:** Không cần sửa. Muốn tua mượt hơn thì thêm -g 48 (2 s).

### KT-9 · Thông tin · Dải mức limited khai báo đúng; điểm vượt 16–235 không đáng kể

- **Vị trí:** Toàn clip; nhiều điểm vượt nhất ở f449 (outro)
- **Bằng chứng:** video_full_range_flag=0 (tv). Các shot nội dung: YLOW 25–65, YHIGH 149–172 (phân vị 10% và 90%). Outro YHIGH=235, đúng mức trắng limited. YMIN<16 xuất hiện ở cả 467 frame, YMAX>235 ở 464 frame (cực trị 0 và 255). Nhưng tính theo tỷ lệ điểm ảnh: Y<16 trung bình 0.016%/frame, Y>235 trung bình 0.07%/frame, tối đa 0.28% ở f449; BRNG trung bình 0.087%. Rau-cau-done: YMIN 6, YMAX 243, BRNG 0.03%.
- **Chi tiết:** Đây là những điểm lẻ vọt quá ở viền nét. Màn hình cắt chúng về đen hoặc trắng nên không nhìn thấy. Không có dấu hiệu lẫn full-range.
- **Đề xuất:** Không cần sửa.

### KT-10 · Thông tin · Tiếng và hình khớp tuyệt đối về độ dài và điểm bắt đầu

- **Vị trí:** 0–19.458 s; ranh giới thoại/outro ở 16.458 s (f396)
- **Bằng chứng:** Hình 467 frame = 19.458333 s; tiếng 934000 mẫu ở 48 kHz = 19.458333 s; start_time cả hai đều 0. 1024 mẫu mồi AAC (gói đầu pts −0.0213 s) được edit list xử lý. moov nằm trước mdat. Thoại "ok" hết khoảng 16.44 s, nhạc outro vào 16.46 s, nhỏ dần về −64 dB RMS ở 19.45 s, không bị cụt. L và R gần như trùng nhau: L−R RMS −69.9 dB so với tổng −18.0 dB.
- **Chi tiết:** Âm thanh thực chất là mono nhân đôi sang hai kênh. Đúng với script soạn nhạc outro (pan c1=c0) và không gây lỗi gì.
- **Đề xuất:** Không cần sửa.

### KT-11 · Thông tin · Loudness và thông số đối chiếu chuẩn đăng tải

- **Vị trí:** Toàn clip; phần thoại f1–395, outro f396–467
- **Bằng chứng:** Toàn clip −14.0 LUFS, TP −1.5 dBFS, LRA 7.8 LU. Phần thoại −13.9 LUFS; outro −14.8 LUFS, TP −2.5 dBFS. Rau-cau-done −14.3 LUFS, TP −1.4 dBFS. File: 1920×1080, SAR 1:1, 24p CFR, H.264 High, closed GOP, AAC-LC 48 kHz stereo 148 kb/s, faststart.
- **Chi tiết:** Đối chiếu khuyến nghị upload của YouTube (công khai tới 2025): 1080p SDR 24–30 fps khoảng 8 Mb/s, bản này 7.93 Mb/s là đạt. AAC-LC 48 kHz đạt; khuyến nghị 384 kb/s stereo, bản này 148 kb/s thấp hơn nhưng đủ cho thoại vì YouTube sẽ nén lại. Màu khuyến nghị BT.709, phải sửa tag (KT-2). YouTube chuẩn hóa về −14 LUFS nên clip không bị giảm âm lượng. TP −1.5 dBTP vẫn trong mức ≤ −1 dBTP; sau khi nền tảng nén lại có thể nhích thêm khoảng 0.5 dB, vẫn dưới 0. TikTok và Reels khuyến nghị 1080×1920 (9:16), nhận 24–60 fps, không công bố mức LUFS cố định. Độ dài 19.5 s hợp mọi nền tảng.
- **Đề xuất:** Bản 16:9 đăng được lên YouTube và Facebook feed sau khi sửa tag. Muốn dư an toàn cho đỉnh âm thì đặt limiter TP −2 dBTP. Bản dọc: xem KT-1.

### KT-12 · Thông tin · So với bản chốt Rau-cau-done: phần chính giống, màu giữ nguyên, mất f395, outro khác

- **Vị trí:** Rau-cau-done f1–493 tương ứng f1–394 của bản này; outro Rau-cau-done f494–583
- **Bằng chứng:** Sau khi đặt cùng tag: PSNR Y trung bình 49.3 dB, thấp nhất 46.8 dB; lệch YAVG 0.02, UAVG 0.05, VAVG 0.03. Frame cuối của Rau-cau-done (f493) khớp f394 của bản này (40.97 dB) hơn f395 (40.25 dB). 395 frame × 1.25 = 493.75, làm tròn xuống thành 493 frame = 16.433 s thay vì 16.458 s. Đó là chỗ hụt 0.025 s. Outro Rau-cau-done dài 90 frame = 3.000 s. Rau-cau-done: Main@4.0, video 9.95 Mb/s; GOP cố định 150 frame (IDR f1, 151, 301, 451, không trùng điểm cắt); tag bt709 đủ cả VUI và colr nclx 1/1/1; AAC 44.1 kHz 155 kb/s. Metadata có te_is_reencode=1, bitrate=12000000, Hw=1, có thể do CapCut ghi (chưa chắc).
- **Chi tiết:** Việc mất f395 (frame tĩnh cuối câu "ok") không nhìn thấy được. Dù không có I-frame ở điểm cắt, toàn bộ phần chính vẫn đạt ≥46.8 dB so với bản này. Ngoài hai điểm KT-3 (30 fps lặp frame) và KT-4 (nghi vấn ✦), về kỹ thuật bản chốt sẵn sàng đăng: đã có tag màu chuẩn và L4.0 dễ giải mã hơn.
- **Đề xuất:** Nếu xuất lại Rau-cau-done thì chọn 24 fps và xem kỹ góc dưới phải của outro. Còn lại giữ nguyên.
