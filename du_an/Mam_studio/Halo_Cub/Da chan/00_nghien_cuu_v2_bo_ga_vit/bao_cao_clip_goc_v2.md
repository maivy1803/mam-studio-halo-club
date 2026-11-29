# Nghiên cứu clip gốc v2: tập `Da chan`, thay bằng Bò, Gà, Vịt

> Ngày 2026-11-24, phiên halo-club-mv. Workflow 5 góc (nhịp, âm, vai, bối cảnh, kế hoạch) + 1 soát chéo, phiên mẹ tự xem lại cú đá văng tô và bảng ghép vai.
> Trạng thái: **tài liệu tham khảo, chưa khóa.** Chờ người dùng chốt vai, cách dựng và ngân sách credit.
> Kết quả đầy đủ: `ket_qua_phan_tich_day_du.json`. Ảnh: `anh/`.

## 1. File

| Mục | Giá trị |
|---|---|
| File | `Halo_Cub/Da chan/1795526099833_2277497963049064376_7880804814397513853.mp4` (5.444.830 byte, sha256 đầu `5833834cd015e7a5`, không sửa) |
| Nguồn | Video TikTok người thật, kênh @longendaxue (watermark), `vid:v14044g50000dbqk257og65j880lmsu0`, `aigc_label_type=0` |
| Khung | 576×1024 dọc 9:16, **30 fps thật** (không có khung lặp trong phần nội dung) |
| Nội dung | **f0–f305 = 0,00–10,17s (306 khung = 10,20s)**. Từ f306 (10,20s) là outro TikTok kèm jingle to: bỏ cả hình lẫn tiếng |
| Âm | AAC 44,1 kHz. Nhạc "som original - Mirella", **cùng bản thu với tập Da chan cũ** (r ≈ 0,98–0,99), nhưng sớm 46,4 ms, to hơn 7,8 dB, và có **điểm nối lùi 16 phách ở khoảng 9,33s**. Vì vậy **phải dùng âm tách từ chính clip này**: `am_thanh_goc_0-10.200s.wav` (PCM 16-bit, không xử lý, −17,0 LUFS, đỉnh −6,9 dBFS) |
| Lời | **Không có lời nói, hát hay tiếng hô.** Whisper chỉ ra "*music*" hoặc câu bịa. Không có tiếng hiện trường. Không cần khớp miệng |
| Nhịp | 130 BPM, phách 0,4619s, B0 = 0,276s (f8). Lưới phách: `luoi_phach_130bpm.csv` |

## 2. Cấu trúc hình

- **Một cú máy liền**, ống siêu rộng của điện thoại (khoảng 14–17 mm), máy cao khoảng 1,5–1,6 m, chúc 20–25°.
  - 0–3,20s: cầm tay, người quay đi lùi; lia trái nhanh khoảng 13° ở 2,23–2,50s.
  - Từ 3,20s: máy gần như đứng yên.
- **6 chỗ "đổi cảnh" là phóng to số** (crop ×1,87–1,92 trên chính khung rộng, tư thế liền mạch):
  - cận 1: f107–f120 (3,57–4,00s), hộp khoảng x82 y168 w308 h548;
  - cận 2: f144–f170 (4,80–5,67s), hộp khoảng x62 y162 w308;
  - cận 3: f248–f277 (8,27–9,23s), hộp khoảng x66 y159 w300.
  - Hai bên các đoạn cận là khung rộng.
  - **Chỉ cần dựng cảnh rộng liên tục 10,20s, rồi tự phóng to trên máy.**
- Người đăng phóng to từ nguồn nét hơn. Phóng to từ bản Flow 720×1280 sẽ **mềm hơn khoảng 34%** so với cận gốc.

## 3. Câu chuyện (đã sửa so với mô tả sơ bộ)

Gọi A = anh áo thun xám, B = anh cao áo ba lỗ đen, C = chị áo đen quần trắng.

| Mốc | Diễn biến |
|---|---|
| 0,00–0,83s · f0–f25 | A (trái) và C (phải) bước về máy kiểu trend đá chân, mặt hầm hố |
| 0,87–1,13s · f24–f34 | **C đá thẳng chân về ống kính**, đế giày to nhất f26–f29 |
| 1,20–1,83s · f36–f55 | C hất tóc quay đi, lùi về sau; A tiến lên |
| 1,93–2,20s · f58–f66 | A lao tới, giơ nắm đấm, há miệng hét (trúng phách B4, 2,12s) |
| 2,07–2,27s · f62–f68 | B ở tiền cảnh trái, tay trái đỡ **tô giấy kraft đồ ăn** (chưa rõ mì hay gỏi), đang nhai. **A đá trúng tô ở f67–f68 (2,23–2,27s)** |
| 2,30–2,50s · f69–f75 | Tô bay ra góc trên phải. Từ f72, **sợi đồ ăn thòng ở miệng B** tới hết clip |
| 2,50–3,53s · f75–f106 | A vẫn nhảy ăn mừng, rồi khựng lại nhìn B. B đứng như tượng, tay giữ nguyên thế cầm tô. C giật mình, che mặt |
| 3,57–4,00s · f107–f120 | Cận 1: A mếu, há miệng khóc to |
| 4,03–4,77s · f121–f143 | A khuỵu (f124–f126), **gối chạm đất f127 (4,23s)**, ngửa mặt khóc, chắp tay giơ qua đầu (f140–f147) |
| 4,80–5,67s · f144–f170 | Cận 2: **lạy rạp lần 1**, tay chạm đất khoảng f154, đầu thấp nhất f156–f160; ngóc lên chắp tay van |
| 5,70–6,57s · f171–f197 | Rộng: tay qua đầu (f172–f176), **lạy rạp lần 2** (sâu nhất f183–f189), ngóc lên (f190–f195). C ở xa cười che miệng |
| 6,60–8,23s · f198–f247 | A chống tay bò tới, ngửa mặt van; **B chìa tay ngửa lòng đòi từ f212 (7,07s)** tới hết; A ngồi lên gót chắp tay vái. C ra khỏi khung khoảng f248–f277 |
| 8,27–9,23s · f248–f277 | Cận 3: B nghiêng, tay ngửa chìa; A quỳ chắp tay, khóc ngày càng to |
| 9,27–10,17s · f278–f305 | Rộng: A cúi lạy, chống tay, ngửa mặt van. f305 là khung nội dung cuối |

Cái hài nằm ở chỗ: B mặt lạnh đứng như tượng, sợi đồ ăn thòng ở mõm, còn A van xin quá lố.

## 4. Ghép vai (đề xuất, chờ người dùng chốt)

| Người | Vai | Nhân vật | Lý do |
|---|---|---|---|
| B (cao nhất, ≈1,10 A) | Bị đá văng tô, đứng im nhai, chìa tay đòi | **Bò Bía** | Cao nhất. Mắt lờ đờ mí nặng khớp mặt lạnh. Đứng im là dễ nhất cho AI |
| A (≈1,00) | Đá, hét, khóc, quỳ, lạy rạp | **Gà** | Diễn nhiều nhất, cần nhắm mắt khóc. Gà có mí sụp nên nhắm được. Chân dài, đá cao được |
| C (≈0,84 A) | Đá về máy rồi đứng xa cười | **Vịt Lộn** | Thấp nhất. Từ 2,3s chỉ ở xa, nên mắt hạt cườm ít bị soi. Ba đoạn cận không lọt Vịt |

- Phương án phụ là A → Vịt, C → Gà: không khuyên dùng. Vịt không được nhắm hay nheo mắt, nên khó diễn 3 đoạn cận khóc, và chân Vịt ngắn khó đá tới tô.
- **Cỡ đề xuất (tạm):** Bò 1,5 m (như Uong-oi-e v003); Gà khoảng 1,15 m tính cả mào (khoảng 0,77 Bò); Vịt khoảng 0,75 m (1/2 Bò). Gà quỳ cao khoảng 0,4–0,47 Bò.
- **Rủi ro diễn:** máy cao khoảng 1,5 m mà Vịt chỉ 0,75 m, nên cú đá 0,87–1,13s không che kín ống kính như gốc. Có ba cách:
  1. cho Vịt bật nhảy lên đá (thêm cử động, cần người dùng duyệt);
  2. hạ máy riêng nhịp này;
  3. chấp nhận chân không che kín khung.
- **Giữ nét:** theo sheet chốt trong `Mam Studio/Halo Club/charactor-refs/` (Bò `bo_ref_01_4_goc.jpg`, Gà `chot_4_ga.jpg`, Vịt `chot_2_vit_lon.jpg`).
  - Vịt: mắt hạt cườm, không lòng trắng, không mí, không chớp. Gắn kèm sheet biểu cảm Vịt.
  - Gà: khóc thì nhắm chặt mắt nhưng vẫn giữ mí sụp.
  - Bò: không có ngón, chìa móng ngửa là đủ.
- Bảng tư thế cho từng con nằm trong `ket_qua_phan_tich_day_du.json`, góc VAI.

## 5. Bối cảnh và ánh sáng

- Lối đi lát gạch xương cá (xám tro, hồng đất, xám than, be) trong công viên khu chung cư. Bên trái là bãi cỏ, hàng cọ, các tòa chung cư cao, xe đậu.
- Nắng gần trưa chiếu thuận từ sau lưng máy. Tiền cảnh trong bóng râm lốm đốm của hàng cây.
- Style series là thú bông, đèn mềm. Đề xuất giữ trời nắng đẹp nhưng **làm mềm ánh sáng trên nhân vật** (bóng râm mở, đèn mềm từ trước bên phải). Nếu để nắng gắt, mắt Vịt dễ chìm dưới bóng tóc.

## 6. Kế hoạch dựng

**Phương án A (khuyên dùng): Flow Frames, 3 đoạn, chỉ dựng cảnh rộng.** Omni 1.2 Flash, 9:16, 720p, x1.

| Đoạn | Khung gốc | Dựng | Nội dung | Khung đầu |
|---|---|---|---|---|
| G1 | 0,00–3,57s · f0–f106 | 4s | Gà, Vịt bước tới, Vịt đá về máy, Gà lao tới đá văng tô của Bò, sợi đồ ăn thòng mõm Bò, Gà ăn mừng rồi khựng | Nano Banana từ khung gốc f0 (Gà trái, Vịt phải). Bò chưa có trong khung đầu, nên cần **khung cuối có Bò** (từ f106) hoặc tả Bò kỹ bằng chữ. Dùng khung cuối phải hỏi người dùng (dễ bị đứng im cuối đoạn) |
| G2 | 3,57–5,70s · f107–f170 | 3s | Gà khóc, quỳ (gối chạm đất 4,23s), chắp tay qua đầu, lạy rạp lần 1. Bò đứng im | Khung cuối của G1 |
| G3 | 5,70–10,20s · f171–f305 | 5s | Lạy lần 2, chống tay van, ngồi gót vái. Bò chìa móng ngửa từ 7,07s. Vịt ở xa cười che mỏ rồi ra khỏi khung | Khung cuối của G2 |

- Hai mối nối 3,57s và 5,70s rơi đúng chỗ phóng to nên bị che.
- **Ghép trên máy (0 credit):** nối 3 đoạn, phóng to 3 đoạn cận đúng hộp crop, ghép tiếng `am_thanh_goc_0-10.200s.wav`, xuất 9:16.
  - Flow ra 24 fps, mốc gốc theo 30 fps, nên lệch tối đa 1 khung. Có thể chốt xuất 30 fps.
- **Credit:** 4 + 3 + 5 = 12s × 3–4 credit/giây = **36–48 credit**. Cộng dự phòng làm lại 30–50% thì khoảng **50–70 credit**. Khung đầu bằng Nano Banana 0 credit.
  - Nếu G2–G3 làm theo phông xanh + tỉ lệ thật (máy đứng yên từ 3,2s), cộng thêm khoảng 20–25 credit.
- **Thời gian:** khoảng 2–2,5 giờ cho bản v001.

**Phương án B: sửa thẳng video gốc trên Flow** (dùng video làm tham chiếu chuyển động, như lần thử Da chan v001 ngày 23/11, khoảng 33–36 credit).
- Ưu điểm: giữ y nhịp và đường máy.
- Rủi ro cao:
  - video có 3 người thật, Flow có thể từ chối;
  - ô "Rights to use this video" người dùng phải tự quyết (clip của @longendaxue);
  - nhân vật sẽ ra cỡ người, Vịt cao gần bằng Bò.
- Bị từ chối thì dừng, không lách.

**KIE:** dự phòng, phải báo giá trước khi chạy.

**Lần thử cũ** `06_render/thu_flow_v001/da_chan_ga_vit_thu_v001_raw.mp4` thực ra là ảnh bìa JPEG, không phải video. Video thật vẫn còn trong project Flow `25ddc680…` và tải về miễn phí được: đáng xem để biết chế độ sửa video giữ điệu nhảy ra sao.

## 7. Cần người dùng chốt

1. Ghép vai: B → Bò, A → Gà, C → Vịt?
2. Cách dựng và ngân sách: A (50–70 credit) hay thử B trước (33–36 credit, có thể bị từ chối)?
3. Cú đá của Vịt: bật nhảy, hạ máy, hay chấp nhận chân không che kín?
4. G1 có được dùng khung cuối có Bò không?
5. Đồ ăn của Bò gọi là mì hay gỏi? (Tô giấy kraft, sợi màu cam đỏ, rau xanh, ớt.)
6. Ánh sáng: giữ nắng, làm mềm trên nhân vật (khuyên dùng), giữ nắng gắt, hay theo chuẩn sheet?
7. Có gắn outro Halo Club phía sau không? Xuất 24 hay 30 fps?
