# Prompt camera và chuyển động nhân vật — 10 shot tập Rau_cau

> #6_render, 2026-11-17. Dùng để duyệt trước khi render bằng Seedance 2.5. **Chưa khóa.**
> Nguồn: 1.2 v5, 1.3, previs 5.1, storyboard v2 của #3, các khóa của #2, giọng 4.1. Mỗi shot đã qua một lượt soạn, hai lượt soát (độ bám khóa, độ đầy đủ) và một lượt sửa; tài liệu này qua thêm một lượt đối chiếu với bản mô tả gốc.
> Bản mô tả đầy đủ từng shot (tiếng Anh, có nguồn của từng nhịp): `spec_shot/S01.json` … `S10.json`. Kết quả soát liên tục giữa các shot: `spec_shot/_soat_lien_tuc.json`.

## Chỉ đạo của người dùng áp cho mọi shot (2026-11-17)

1. **Nền chuyển động nhẹ, tự nhiên:** lá đung đưa nhẹ, dây leo và vải treo lay khẽ, nắng thay đổi nhẹ. Không có vật mới vào khung.
2. **Ánh mắt không quá thấp:** nhân vật nhìn ngang tầm về phía bạn diễn, không nhìn xuống bàn.

## Quy ước

- 24 fps, frame đánh số từ 1, khoảng đóng. "Giây trong shot" tính từ frame đầu của shot.
- Mọi camera đứng yên. "Cúi" ở S08 và S10 là máy chúc xuống, nhân vật không cúi thêm (khóa 5.1).
- Seedance render tối thiểu 4 giây, nên mỗi shot có "phần dư" sau frame cuối và phần này bị cắt bỏ.
- Trong prompt: `{FRAME}` là ảnh khung đầu, `{BO_SHEET}` và `{VIT_SHEET}` là character sheet, `{AUDIO}` là đoạn giọng 4.1 của shot.
- Khi render thật, các shot cùng camera được gộp vào một lượt (S03 + S05 + S07; S04 + S06). Prompt của từng lượt nằm trong thư mục `G*/` tương ứng.

## Câu hỏi chờ người dùng quyết định

1. **S09:** mặt Bò theo khóa B05 của #2 (mắt mở to tròn, đứng hình) hay theo 1.2 v5 và storyboard v2 (mắt lờ đờ, gật gù hai lần)? Đang làm theo 1.2 v5.
2. **S01:** ảnh storyboard vẽ Bò đã đứng ở cuối đường đi. Chọn: giữ ảnh và cho Bò xoay người rồi đi vòng ra sau Vịt; làm ảnh khung đầu mới có Bò còn ở cửa phòng khách; hoặc bỏ đoạn đi. Vịt ở S01 có đặt hai cánh lên khuôn (đang làm rau câu) hay đứng yên như ảnh?
3. **S02:** ảnh storyboard vẽ khuôn đã nhấc sẵn. Làm lại khung đầu có khuôn còn úp trên đĩa, hay chấp nhận shot bắt đầu khi khuôn đã nhấc? Khuôn sau khi nhấc đặt ngửa (theo previs) hay đặt úp (như ảnh S09)?
4. **S08:** ảnh storyboard vẽ cánh chỉ chạm mép mỏ, mỏ đang mở. Làm lại cho đúng "lấy cánh che mỏ vì đang nhai", hay chấp nhận như ảnh?
5. **Đạo cụ không nhất quán giữa các ảnh storyboard:** khay gỗ nâu hay khay xanh, khuôn có múi hay trơn, số đĩa rau câu nhỏ. Chọn một bộ chuẩn để #3 sửa các ảnh còn lại.
6. **Màu Bò:** theo character sheet đã khóa (mũi xám tím) hay theo ảnh storyboard (mũi hồng)?
7. **Giọng f1–80:** nghe lại file 4.1 và xác nhận ranh giới câu. Bò nói hết ở f49 và Vịt bắt đầu ở f53 như 1.3, hay ranh giới thật ở chỗ trũng f32 và f63?

Đã giải quyết: S10 đã render với ảnh khung đầu mới (ánh mắt ngang tầm, mõm khép chưa cười) và người dùng đã duyệt. Ba cận Bò và hai cận Vịt render gộp theo từng camera nên nền nhất quán trong mỗi nhóm.

---
### S01 — f1–51 (51 frame, 2,13 giây) · trung cảnh chính diện

**Camera.** Trung cảnh chính diện thấy cả Bò và Vịt, ống kính 28 mm, máy cao 1,55 m, chúc xuống nhẹ 9,4 độ, nhìn vuông góc với cạnh dài của bàn, nét sâu toàn khung. Máy đứng yên suốt shot và cả phần dư: không lia, không zoom, không đẩy, không rung, không đi theo Bò.

**Chuyển động nhân vật**

| Frame | Giây trong shot | Nhân vật | Làm gì |
|---|---|---|---|
| f1–10 | 0,00–0,42 | Bò | Từ tư thế trong ảnh khung đầu (đứng thẳng hai chân sau ở điểm cuối, phía sau và bên phải Vịt, tay buông), xoay tại chỗ sang trái khung. Đến f11 đứng nghiêng, mặt hướng trái khung, sẵn sàng bước. Miệng bắt đầu nói. Suốt shot giữ mặt gốc mắt lim dim, mắt nhìn ngang tầm về phía Vịt, không nhìn xuống bàn hay khuôn (đổi theo chỉ đạo mới, bản cũ cho mắt hướng về Vịt và khuôn như trong ảnh khung đầu). |
| f1–51 | 0,00–2,13 | Vịt | Đứng yên trên ghế đẩu sau bàn, quay mặt về máy, cánh buông hai bên, không chạm khuôn. Không quay đầu, không phản ứng khi Bò đi qua sau lưng. Mắt nhìn ngang tầm về phía máy, không cúi nhìn bàn. Chỉ thở rất nhẹ. |
| f11–23 | 0,42–0,96 | Bò | Đi sang trái khung dọc theo phía xa của bàn, về phía sau lưng Vịt, người nghiêng hướng trái. Bước thường, tay buông, không điệu bộ. Từ khoảng f17 mõm bắt đầu khuất sau đầu Vịt. |
| f24–30 | 0,96–1,25 | Bò | Tới ngay sau lưng Vịt (cách Vịt khoảng 0,6 m) và quay người lại tại chỗ, không dừng. Lúc xoay có đi qua tư thế hướng mặt về máy. Đầu Bò khuất một phần sau đầu Vịt. Không cúi vào, không ngó qua vai Vịt, không chạm gì. |
| f31–45 | 1,25–1,88 | Bò | Đi ngược về bên phải khung, người nghiêng hướng phải. Dừng ở f45, đúng chỗ đứng trong ảnh khung đầu. |
| f46–51 | 1,88–2,13 | Bò | Đứng tại chỗ, không bước thêm, xoay người từ hướng phải về chính diện máy. Ở f48 còn nghiêng, f50–51 đã hướng mặt về máy. Miệng khép từ f50. Hết f51 Bò phải đứng yên hẳn, nếu còn đi hoặc còn xoay thì bản quay hỏng. |

**Thoại và miệng.** Chỉ Bò nói. Bò nói "Duma…" ở f1–15 (0,00–0,63) và "Biết làm rau câu luôn." ở f16–49 (0,63–2,04). Miệng Bò chỉ động trong hai khoảng này, khép từ f50 và suốt phần dư. Vịt ngậm mỏ suốt f1–51 và cả phần dư, kể cả lúc mõm Bò khuất sau đầu Vịt (khoảng f17–27). Tiếng thật vẫn còn ở f50–51, nên miệng Bò có thể còn động thêm hai frame này.

**Đạo cụ và nền.** Khuôn rau câu úp trên đĩa trắng, đặt trên khay ngay trước Vịt, đứng yên và không ai chạm (chỉ được nhấc ở S02, không nhấc sớm). Khay, bát nhỏ bên phải khay, ba đĩa rau câu nhỏ (kem, xanh, hồng), ghế đẩu và bàn trải khăn đỏ đều đứng yên. Bò đi ở phía xa bàn, không chạm bàn. Nền chuyển động nhẹ và tự nhiên theo chỉ đạo mới (thay cho bản cũ ghi mọi thứ đứng yên): lá cây đung đưa nhẹ, dây leo và vải treo lay khẽ, nắng dịch chuyển một chút. Không có gì mới đi vào khung.

**Phần dư sau frame cuối.** Từ sau f51 đến hết clip 4 giây, Bò đứng yên ở điểm cuối, hướng mặt về máy, miệng khép, Vịt và khuôn giữ nguyên, máy đứng yên, nền vẫn lay nhẹ, không thoại, không cắt cảnh, và cả đoạn này bị cắt bỏ khi chỉ giữ 51 frame đầu.

**Ảnh khung đầu lệch so với khóa**
- `SB_S01.jpg` cho Bò đứng sẵn ở điểm CUỐI shot (phía sau, bên phải Vịt). Bản dựng đã khóa (`pv_0001.png`) cho Bò ở f1 còn đứng nghiêng ở cửa phòng khách, sát mép phải khung, cách máy 3,86 m, rồi mới đi vào. Từ ảnh này không quay được đoạn đi vào đó.
- Thân Bò trong ảnh xoay khoảng 3/4 về bên trái khung, mắt liếc xuống bên trái. Tư thế khóa cuối shot là thân chính diện máy (lệch khoảng 20–30 độ). Theo chỉ đạo mới, mắt phải ngang tầm, hướng về Vịt.
- Vịt trong ảnh đứng không, cánh buông, khuôn chưa ai chạm. Kịch bản khóa ghi "Vịt đang làm rau câu".
- Dấu Flow ở góc dưới bên phải ảnh sẽ theo vào video nếu chưa xóa. Đạo cụ trong ảnh cũng khác ảnh khung đầu S02 (khay gỗ nâu thành khay xanh lục lam, khuôn nhôm có gân thành cốc thép trơn, ghế cam thành ghế gỗ tối), nên hình sẽ nhảy ở chỗ cắt.

**Giả định chờ duyệt**
- Cách mở shot khi ảnh khung đầu là tư thế cuối. Đang dùng: giữ ảnh này, Bò xoay sang trái trong f1–10 (đoạn nối này không có trong tài liệu nào), đi vòng ra sau lưng Vịt rồi quay về chỗ cũ, bỏ đoạn đi vào từ cửa phòng khách. Hai cách khác: làm ảnh khung đầu mới có Bò ở mép phải khung, hoặc cho Bò chỉ đứng nói, không đi vòng. Prompt bên dưới chỉ đúng với cách đang dùng.
- Vịt làm gì trong shot. Đang dùng: đứng yên như trong ảnh, cánh buông, không chạm khuôn, tức là không thể hiện "Vịt đang làm rau câu". Cách khác: làm ảnh khung đầu mới có cánh Vịt đặt trên khuôn.
- Diễn xuất của Bò. Đang dùng: mặt gốc mắt lim dim, không diễn ngạc nhiên (bản phân tích clip gốc ghi Bò ngạc nhiên), tay buông, bước thường, quay người lại sau lưng Vịt không dừng và không ngó qua vai Vịt.
- Tư thế cuối của Bò. Đang dùng: quay chính diện về máy theo bản dựng đã khóa. Cách khác: trở về đúng tư thế trong ảnh khung đầu (thân xoay 3/4 về phía Vịt).

**Prompt cho Seedance (tiếng Anh)**

```text
First frame: {FRAME}. Cow exactly as {BO_SHEET}. Duckling exactly as {VIT_SHEET}: tiny black bead eyes, no eye whites, no blush. Set, props, lighting as in {FRAME}. Static camera: frontal medium two-shot, 28mm, slightly high angle, deep focus. No pan, tilt, zoom, dolly or shake.
0-2 seconds, in this order: the cow, upright on two hind legs, turns to screen-left, walks at a normal pace along the far side of the table until he is directly behind the duckling's back, turns around, walks back to screen-right, stops on the spot where he stands in {FRAME} and turns to face the camera. By second 2 he stands still.
2-4 seconds: both hold still.
The duckling stays on its stool, facing the camera, eyes level, wings at its sides, bill always closed, no reaction. The jelly mould stays upside down on its plate, untouched. Table props still.
Background: leaves, vines and hanging cloth stir softly, sunlight shifts a little. Nothing new enters the frame.
Only the cow speaks, lip-synced to {AUDIO}, within 0-2 seconds: "Duma…" then "Biết làm rau câu luôn." After second 2 nobody speaks. His muzzle stays shut. Flat droopy-eyed deadpan face, eyes level on the duckling, not on the table, arms at his sides, no gestures.
No music, no subtitles, no text, no watermark, no extra characters, no cuts.
```

---

### S02 — f52–86 (35 frame, 1,46 giây) · Hai nhân vật, ngang vai

**Camera.** Cảnh hai nhân vật ngang vai, ống kính 35 mm, máy cao 1,45 m, chúc xuống 4,4 độ, xoay ngang 16,6 độ, gần chính diện Vịt và ba phần tư với Bò (số của camera previs, ảnh khung đầu thấy nhiều mặt bàn hơn một chút). Máy đứng yên suốt 35 frame, giữ nguyên khung của ảnh khung đầu, không zoom, lia, đẩy, rung hay đổi nét.

**Chuyển động nhân vật**

| Frame | Giây trong shot | Nhân vật | Làm gì |
|---|---|---|---|
| f52–56 | 0,00–0,21 | Vịt | Đứng yên trên ghế đẩu sau bàn, hai cánh đặt trên khuôn nhôm đang úp trên đĩa. Khuôn chưa nhúc nhích. Đầu ngang, giữ hướng như khung đầu, không cúi nhìn xuống bàn. Từ f53 cười tự hào nhỏ, mắt nhắm thành hai vòng cung. |
| f52–86 | 0,00–1,46 | Bò | Đứng yên bên phải khung, thân xoay ba phần tư về trái khung, hai tay xuôi. Mắt nhìn ngang tầm sang mặt Vịt, không nhìn xuống bàn. Chỗ này thay cho ánh mắt hạ xuống khuôn và rau câu trong bản khóa, theo chỉ đạo 17/11. Mí nặng, bình thản, chỉ thở nhẹ. Không bước, không quay đầu, không gật, không điệu bộ. |
| f57–64 | 0,21–0,54 | Vịt | Hai cánh nhấc khuôn thẳng lên 22 cm. Khối rau câu lộ ra, nằm yên trên đĩa. |
| f65–72 | 0,54–0,88 | Vịt | Giữ nguyên độ cao, đưa khuôn 45 cm sang trái khung, tới phía trên chỗ trống cạnh khay. Chân không rời ghế, thân chỉ nghiêng vừa đủ để với, đầu vẫn ngang. |
| f73–76 | 0,88–1,04 | Vịt | Hạ khuôn, đặt ngửa (miệng khuôn hướng lên) xuống mặt bàn cạnh khay, buông cánh ở f76. Khuôn lật ngay trong động tác đưa sang và hạ xuống, không có nhịp lật riêng. |
| f77–80 | 1,04–1,21 | Vịt | Hai cánh thu về xuôi hai bên, thân thẳng lại trong lúc nói nốt câu. Không điệu bộ. |
| f81–86 | 1,21–1,46 | Vịt | Đứng yên, thẳng người, hai cánh xuôi, mỏ ngậm, vẫn giữ nụ cười nhỏ. |

**Thoại và miệng.** Vịt nói "Khi dễ tao mạy." trong f53–80 (0,04–1,21 giây), mỏ chỉ cử động trong khoảng này và khớp theo tiếng thoại gốc. Tiếng nghe được dứt ở khoảng f78, nên thực tế mỏ ngậm từ khoảng f79. Mỏ Vịt ngậm ở f52 (dù đoạn tiếng đã có âm ở frame này) và ở f81–86. Bò không có thoại, miệng ngậm suốt f52–86, kể cả lúc Vịt đang nói. Sau 1,46 giây đoạn tiếng là im lặng.

**Đạo cụ và nền.** Khuôn nhôm: f52–56 úp trên đĩa, che rau câu. f57–64 lên thẳng 22 cm. f65–72 sang trái khung 45 cm. f73–76 hạ xuống, nằm ngửa trên mặt bàn trống bên trái khay, không bao giờ đặt vào hay lên cái bát. f77–86 nằm yên, không ai chạm. Khối rau câu xanh nằm yên trên đĩa cả shot, lộ dần ở f57–64, thấy trọn từ f64, không ai chạm, không rung. Đĩa, khay, ghế đẩu, bàn, khăn ca rô trên bàn và bát trắng trước mặt Bò đứng yên. Mốc kiểm khi nhận clip: hết 1,04 giây khuôn đã nằm trên bàn và đã buông, hết 1,21 giây hai cánh đã xuôi và mỏ đã ngậm, trễ hơn thì loại. Nền: thay cho "nền đứng yên" của bản khóa, nền chuyển động nhẹ và tự nhiên theo chỉ đạo 17/11. Lá khẽ đung đưa, dây leo và vải treo lay nhẹ, nắng xê dịch chút ít. Không có gì mới đi vào khung.

**Phần dư sau frame cuối.** Từ 1,46 đến 4,00 giây mọi thứ giữ nguyên trạng thái f86 (Vịt đứng thẳng, hai cánh xuôi, mỏ ngậm, vẫn cười nhẹ, Bò đứng yên ngậm miệng nhìn Vịt, khuôn nằm ngửa cạnh khay), chỉ nền tiếp tục lay nhẹ, không hành động mới, không thoại, không ai ngồi xuống hay bước đi, máy không động, và đoạn này bị cắt bỏ.

**Ảnh khung đầu lệch so với khóa**
- SB_S02.jpg vẽ khuôn đã nhấc khỏi rau câu, Vịt cầm nghiêng ngang ngực (ứng với khoảng f60–64). Bản khóa: f52–56 khuôn còn úp trên đĩa, che rau câu.
- Bát trắng bên trái khay trong SB_S02.jpg nằm đúng chỗ đặt khuôn. Trong SB_S02_blockout.png chỗ đó chính là cái khuôn đã nhấc, nên khuôn có mặt hai lần trong khung đầu.
- SB_S02.jpg vẽ Bò nhìn xuống khuôn và rau câu. Theo chỉ đạo 17/11 Bò phải nhìn ngang tầm sang Vịt.
- Khay màu xanh ngọc và khuôn trơn trong SB_S02.jpg, nhưng khay gỗ nâu và khuôn có múi trong SB_S01.jpg và SB_S09.jpg. Góc dưới phải SB_S02.jpg còn dấu sao bốn cánh, sẽ theo vào clip nếu không xóa.

**Giả định chờ duyệt**
- Ảnh khung đầu. Mặc định: vẽ lại với khuôn còn úp trên đĩa, hai cánh Vịt đặt trên khuôn (S01 cũng nên kết thúc như vậy), bỏ bát trắng bên trái. Nếu giữ ảnh cũ: khuôn nhảy ở điểm cắt f51/f52, model nhấc tiếp từ tư thế đã nhấc, và khuôn đặt xuống mặt bàn trống ngay bên trái cái bát.
- Khuôn đặt xuống ngửa hay úp. Mặc định: ngửa, lật ngay trong động tác đưa sang và hạ xuống (f65–76). Phương án khác: đặt úp như đang cầm, không lật.
- Nụ cười của Vịt. Mặc định: cười nhỏ, mắt nhắm thành hai vòng cung, mỏ cười, bắt đầu ở f53 và giữ đến hết shot. Phương án khác: mắt hạt mở, mỏ cười mở như bảng biểu cảm nháp.
- Ánh mắt theo chỉ đạo 17/11. Mặc định: Bò nhìn ngang tầm sang mặt Vịt cả shot, Vịt giữ đầu ngang theo hướng của khung đầu và không quay sang Bò. Ảnh khung đầu còn vẽ Bò nhìn xuống khuôn và rau câu, chờ quyết định có sửa ảnh cho khớp hay không.

**Prompt cho Seedance (tiếng Anh)**

```text
First frame: {FRAME}. Designs exactly as {VIT_SHEET} (duckling: black bead eyes, no eye whites, no blush) and {BO_SHEET} (cow). One continuous shot, no cuts. CAMERA: static, locked-off two-shot at shoulder height, exactly the framing of the first frame; no zoom, pan, tilt, shake or focus change.
0-1 seconds: the duckling, feet staying on the stool, head level, direction unchanged, lifts the aluminium mould straight up off the green jelly with both wings, moves it to frame left and sets it down open side up on the bare table left of the tray, never in or on a bowl, and lets go. Meanwhile he says, lip-synced to {AUDIO}, with a small proud smile, eyes closed into two small arcs: "Khi dễ tao mạy." The mould is on the table and released by 1 second.
1-4 seconds: he finishes the line, his bill closes, his wings are back at his sides; he keeps the small smile. Then nobody moves; no new action, no speech.
The cow at frame right stands still throughout: calm, half-lidded eyes level on the duckling's face, not down at the table, muzzle shut; he never speaks, nods or gestures. The jelly stays untouched on its plate. Background: any leaves, vines or hanging cloth sway gently, sunlight shifts a little. Nothing new enters the frame. Understated acting. No music, no subtitles, no text.
```

---

### S03 — f87–109 (23 frame, 0,96 giây) · Cận Bò từ ngực lên

**Camera.** Cận cảnh một mình Bò từ ngực trở lên, ống kính 40 mm, máy cao 1,42 m ngang tầm đầu Bò đang ngồi, góc ngang (không chúc, không ngước), nhìn Bò gần như chính diện. Máy đứng yên suốt 23 frame: không lia, không zoom, không đẩy, không rung, không đổi nét.

**Chuyển động nhân vật**

| Frame | Giây trong shot | Nhân vật | Làm gì |
|---|---|---|---|
| f87 | 0,00–0,04 | Bò | Ngồi yên, đúng ảnh khung đầu. Mõm khép, mí sụp nửa, cười mỉm lệch một bên. Mắt nhìn ngang tầm mắt về phía ống kính, nơi Vịt ngồi sau máy (hơi lệch phải). |
| f88–106 | 0,04–0,83 | Bò | Nói câu thoại, giọng hỏi nửa trêu, diễn tiết chế. Chỉ mõm cử động theo tiếng, nghỉ khi tiếng dứt và khép muộn nhất ở cuối f106. Đầu, thân, tay giữ nguyên, không gật, không quay đầu, không cử chỉ. Mắt giữ hướng nhìn ngang tầm mắt về phía Vịt, không nhìn xuống bàn, không chớp. Tai và chuông yên. Nét mặt không đổi. |
| f107–109 | 0,83–0,96 | Bò | Mõm khép. Giữ nguyên dáng, nét mặt và hướng nhìn đến lúc cắt. Không chớp mắt. Tai và chuông yên. |

**Thoại và miệng.** Bò nói "Làm nhiều dữ he." ở f88–106 (0,04–0,83 giây), mõm chạy theo tiếng trong {AUDIO}. Mõm khép ở f87, bắt đầu cử động từ f88, khép lại muộn nhất từ f107. Bản thu thật có tiếng ở f87–105, sớm 1 frame so với bảng thoại và nằm trong dung sai ±1 frame, nên mõm dự kiến đã nghỉ ở f106. Ngoài câu thoại, Bò không nhai, không thêm âm tiết, không cười rộng thêm. Vịt ở ngoài khung và im lặng, shot này không có tiếng Vịt.

**Đạo cụ và nền.** Vòng cổ da và chuông đồng trên ngực Bò treo yên, không đung đưa, không kêu. Mép mặt bàn gỗ tròn nhỏ ở đáy khung đứng yên. Khối rau câu, khuôn và các đĩa nằm ngoài khung, không được thêm vào hình. Nền chuyển động nhẹ, tự nhiên theo chỉ đạo mới, thay cho ghi chú cũ "nền đứng yên": lá cây trong chậu trên kệ và bụi cây ở hai góc dưới lay nhẹ, chiếc khăn tím nhạt trên thanh treo khẽ động, nắng xê dịch chút ít. Khung này không có dây leo, vải treo duy nhất là chiếc khăn tím. Vách nan gỗ và kệ đứng yên. Không có gì mới đi vào khung.

**Phần dư sau frame cuối.** Từ 0,96 giây đến hết clip 4 giây, Bò giữ nguyên dáng cuối của f109 với mõm khép, máy vẫn đứng yên, nền vẫn lay nhẹ, không có hành động hay tiếng mới, và đoạn này bị cắt bỏ.

**Ảnh khung đầu lệch so với khóa**
- Hướng mặt: SB_S03.jpg vẽ Bò quay thẳng vào ống kính, mắt nhìn ống kính. Previs đã khóa cho Bò quay khoảng 13 độ sang phải khung, về phía Vịt.
- Ngoại hình Bò: SB_S03.jpg có mõm hồng tươi, mặt trắng xám rộng, cười mỉm lệch. Bản khóa bo_bia_character_sheet_v1a.jpg có mõm xám tím, đầu sẫm với vệt trắng hẹp, miệng trễ xuống.
- Nền và bàn: SB_S03.jpg có vách nan gỗ dọc sau lưng Bò và mép bàn gỗ tròn nhỏ ở đáy khung, previs không có hai thứ này. Kệ xanh có chậu cây ngay sau đầu Bò trong previs thì ảnh lại thiếu. SB_S05.jpg và SB_S07.jpg dùng cùng máy nhưng vẽ nền và bàn khác hẳn, nên ba shot sẽ không khớp nhau nếu không sửa cho đồng nhất.
- Dấu Flow: góc dưới phải SB_S03.jpg có dấu lấp lánh của Flow, dấu này sẽ theo vào video.

**Giả định chờ duyệt**
- Hướng đầu và mắt: mặc định giữ đúng ảnh khung đầu, Bò nhìn thẳng ống kính ngang tầm mắt suốt shot, không quay đầu. Hướng nhìn này vốn không thấp nên không phải sửa theo chỉ đạo về mắt, prompt chỉ ghi rõ thêm "không nhìn xuống bàn". Nếu muốn góc lệch 13 độ của previs thì vẽ lại ảnh khung đầu, không thêm động tác quay.
- Diễn xuất: mặc định chỉ mõm cử động, không gật, không cử chỉ, không chớp mắt, tai và chuông yên. Nét "nửa trêu" là mí sụp nửa và cười mỉm lệch có sẵn trong ảnh, giữ nguyên, không nhướn mày, không cười toe.
- Ảnh khung đầu: mặc định dùng nguyên trạng, Bò giữ ngoại hình theo ảnh chứ không theo bản thiết kế đã khóa, không sửa nền, chưa xóa dấu Flow. Cần quyết có vẽ lại theo thiết kế khóa, đồng nhất nền ba shot S03, S05, S07 và xóa dấu trước khi sinh hay không.
- Âm thanh và khớp miệng: mặc định {AUDIO} là đoạn thoại đã khóa f87–109 (0,96 giây) nối thêm khoảng lặng cho đủ 4 giây, S03 sinh riêng thành clip 4 giây rồi cắt lấy 23 frame đầu. Khớp miệng chính xác từng frame chưa được kiểm chứng. Nếu lệch thì trượt hình khi dựng. Tiếng do máy sinh bị bỏ, tiếng cuối luôn là bản thoại đã khóa.

**Prompt cho Seedance (tiếng Anh)**

```text
Start from {FRAME} and keep its framing and set unchanged: chest-up close-up of the cow Bò Bía, a 3D character seated at a table in a photoreal kitchen, centred, facing the camera. The cow keeps exactly the look of {FRAME} in every frame; {BO_SHEET} is identity reference only, do not change its colours or markings. CAMERA: locked-off static shot, 40 mm lens, eye level; no pan, tilt, zoom, dolly, shake or focus change. ACTION, understated and restrained: from 0.04 s the cow asks one line, half teasing, in Vietnamese, lip-synced to {AUDIO}: "Làm nhiều dữ he." On the cow only the muzzle moves; the half-closed eyelids and slight smirk of the first frame stay; eyes stay at eye level on the camera, where its scene partner sits, not down at the table; no blink; head, body, ears and bell stay still; no nod, head turn or gesture. By 0.83 s the muzzle is closed; it stays closed, same pose and look, to 0.96 s. From 0.96 s to the clip's end the cow holds that pose, muzzle shut, no new action, no cut. BACKGROUND moves gently and naturally: leaves sway slightly, the hanging towel stirs softly, sunlight shifts a little; nothing new enters. The cow is alone in frame; no other character or body part enters. No other voice, no music, no subtitles, no on-screen text, no logos, no added props.
```

---

### S04 — f110–169 (60 frame, 2,5 giây) · cận cảnh Vịt một mình

**Camera.** Cận cảnh Vịt một mình, đầu chiếm khoảng 40% chiều cao khung, ống kính 45 mm, máy cao 1,2 m ngang tầm đầu Vịt, chúc xuống nhẹ 3,4 độ và lệch ngang 11,6 độ, là góc đảo của S03. Máy đứng yên suốt 60 frame: không zoom, không đẩy, không lia ngang hay dọc, không rung, không đổi nét.

**Chuyển động nhân vật**

| Frame | Giây trong shot | Nhân vật | Làm gì |
|---|---|---|---|
| f110–112 | 0,00–0,13 | Vịt | Ngồi trên ghế đẩu, giữ đúng tư thế khung đầu: thân thẳng, hai cánh co bên sườn, cười tự tin, mắt nhắm cong "^ ^". Mặt giữ ngang tầm mắt, hướng về Bò ngồi sau máy quay, sát bên trái ống kính, không cúi xuống bàn. Mỏ giữ nụ cười mở của khung đầu, chưa động. |
| f113–124 | 0,13–0,63 | Vịt | Nói "Ừ.": mỏ động một âm tiết rồi khép lại thành nụ cười. Đầu, thân, cánh không động. |
| f125–128 | 0,63–0,79 | Vịt | Nghỉ giữa hai câu: mỏ khép, vẫn cười, không động. |
| f129–143 | 0,79–1,42 | Vịt | Nói "Bác sĩ kêu tao…": mỏ động theo lời, vẫn cười, tự tin. Không quay đầu, không gật, không vung cánh. |
| f144 | 1,42–1,46 | Vịt | Một frame hở giữa câu: mỏ giữ nguyên hình ở cuối f143, không khép rồi mở lại, đi thẳng vào câu sau. |
| f145–168 | 1,46–2,46 | Vịt | Nói "…phải ăn rau nhiều vô.": mỏ động theo lời, vẫn nụ cười đó. Thân, đầu, cánh đứng yên. Mỏ khép lại thành nụ cười trước khi hết f168. |
| f169 | 2,46–2,50 | Vịt | Frame cuối: mỏ khép, cười, giữ nguyên tư thế, mặt vẫn ngang hướng về Bò. Cắt thẳng sang S05. |

**Thoại và miệng.** Vịt nói cả ba câu: "Ừ." ở f113–124 (giọng thật nằm ở f114–120), "Bác sĩ kêu tao…" ở f129–143, "…phải ăn rau nhiều vô." ở f145–168 (đuôi giọng còn ngân tới f170). Mỏ Vịt chỉ động trong ba khoảng này. Mỏ khép ở f125–128 và f169, đứng yên ở f110–112 và f144. Bò ở ngoài khung, không có câu nào trong shot này.

**Đạo cụ và nền.** Khối rau câu chỉ lộ mặt trên ở góc dưới bên trái, đứng yên, không ai chạm, không rung. Mặt ghế đẩu của Vịt là một dải sát mép dưới, đứng yên. Khay, đĩa, khuôn và cột gỗ không có trong khung đầu và không được thêm vào. Nền động nhẹ, tự nhiên theo chỉ đạo ngày 17/11, thay cho nền đứng yên trước đó. Khung này chỉ có tường vữa trơn phía sau, không có lá, dây leo hay vải treo, nên chuyển động nền là ánh nắng trên tường xê dịch nhẹ. Không có gì mới đi vào khung.

**Phần dư sau frame cuối.** Clip tạo ra dài 4 giây (96 frame), từ 2,5 đến 4,0 giây Vịt giữ nguyên tư thế cuối, cười, mỏ khép, không thoại, máy đứng yên, nắng trên tường vẫn xê dịch nhẹ, và đoạn này bị cắt bỏ.

**Ảnh khung đầu lệch so với khóa**
- Khung đầu là SB_S04.jpg cắt lại còn 720 x 405 px để đầu Vịt chiếm khoảng 40% chiều cao khung như previs khóa. Panel gốc vẽ cả người Vịt trên ghế, đầu chỉ khoảng 21%. Ảnh cắt nhỏ, phóng lên sẽ hơi mềm ở độ phân giải cao.
- Phần dưới: khung đầu thấy cả thân, hai cánh, hai bàn chân cam và mặt ghế đẩu. Previs khóa che hết phần dưới ngực sau khối rau câu và khay.
- Tiền cảnh và nền: không có mép khay, đĩa, khuôn ở góc dưới phải, không có cột gỗ. Rau câu chỉ còn mặt trên ở góc dưới trái, dáng nón cụt trơn, khác dáng vòm có khía trong SB_S02.jpg.
- Mặt Vịt: mỏ đã mở cười ngay frame đầu dù thoại bắt đầu ở f113. Mắt nhắm cong "^ ^", khác ô biểu cảm nháp (mắt hạt mở).

**Giả định chờ duyệt**
- Khung đầu. Mặc định: dùng panel S04 cắt lại thành cận cảnh. Lựa chọn khác: vẽ lại panel từ blockout cho khớp tiền cảnh previs, hoặc dùng panel nguyên (thành trung cảnh rộng, dính watermark).
- Mắt và hướng nhìn. Mặc định: mắt nhắm cong "^ ^" suốt shot, không chớp, không mở. Vì mắt nhắm nên shot này không có ánh mắt cúi phải sửa. Hướng nhìn thể hiện bằng mặt giữ ngang, hướng về Bò, không cúi xuống bàn. Lựa chọn khác: mở mắt hạt, nhìn Bò ngang tầm mắt như clip tham khảo.
- Diễn xuất. Mặc định: chỉ mỏ động. Không gật, không quay đầu, không nghiêng người, không vung cánh.
- S04 và S06 dùng chung một máy nhưng hai panel đang khác nhau (S06 đầu to hơn, mắt mở, có mép khay và cột gỗ). Mặc định: khung S04 làm chuẩn, S06 bắt đầu theo khung này. Lựa chọn khác: chấp nhận lệch, mỗi shot bắt đầu từ panel riêng.

**Prompt cho Seedance (tiếng Anh)**

```text
{FRAME} is the first frame: start exactly on it. One continuous 4-second shot, no cuts. Locked-off static close-up framed exactly as {FRAME}: no zoom, push-in, pan, tilt, shake or focus change. One character only: the duckling of {VIT_SHEET} (appearance only: tiny black bead eyes with no whites, no blush). He stays seated. Body, head direction and wings stay exactly as in {FRAME}: no head turn, no nod, no wing gesture. His face stays level at eye height, toward his off-screen listener, never tipped down at the table. He keeps the confident smile of {FRAME}, eyes closed in its "^ ^" smile arcs the whole time. Understated acting. Only his bill moves, and only while his voice is heard in {AUDIO}. Before the first word it is held as in {FRAME}.
0-3 seconds: he says in Vietnamese, exactly as in {AUDIO} and with its timing: "Ừ." - short pause, bill closed, still smiling - then without a break "Bác sĩ kêu tao…" "…phải ăn rau nhiều vô."
3-4 seconds: silent, bill closed, smile held, he stays still. Nothing new happens.
Background moves gently and naturally: sunlight on the wall shifts a little. Jelly and stool stay still. Nothing new enters the frame. Audio: only {AUDIO}. No music, no sound effects, no subtitles, no on-screen text, no logo, no cow, no other characters, no new objects.
```

---

### S05 — f170–206 (37 frame, 1,54 giây) · Cận Bò một mình

**Camera.** Cận cảnh Bò một mình, lấy đầu và ngực trên, gần chính diện, ống kính 40 mm, máy cao 1,42 m, đặt ngang (không chúc, không ngửa), cách Bò 1,06 m. Máy đứng yên suốt 37 frame: không lia, không zoom, không đẩy, không rung, không đổi nét.

**Chuyển động nhân vật**

| Frame | Giây trong shot | Nhân vật | Làm gì |
|---|---|---|---|
| f170–183 | 0,00–0,58 | Bò | Ngồi yên sau bàn, giữ nguyên dáng của khung đầu. Thân thẳng, đầu thẳng, gần chính diện, tai xòe hai bên. Mắt nheo nghi ngờ, ánh nhìn ngang tầm mắt về phía Vịt ngoài khung, sát bên phải ống kính, không nhìn xuống bàn. Mõm khép. Không quay đầu, không nghiêng, không gật, không chớp mắt. |
| f184–206 | 0,58–1,54 | Bò | Nghe Vịt nói ngoài khung, vẫn giữ nguyên dáng và nét mặt đó. Mắt vẫn nheo, ánh nhìn vẫn ngang tầm mắt về phía Vịt, không hạ xuống bàn. Mõm khép, không nhép theo tiếng Vịt. Không gật, không quay đầu, không chớp mắt, không mở to mắt. |

**Thoại và miệng.** Vịt nói ngoài khung câu "Rau gì cũng được." ở f184–206 (0,58–1,54), tiếng nghe được thật sự ở f186–201 (0,67–1,33). Bò không có thoại. Mõm Bò khép ở mọi frame f170–206, kể cả f170 còn đuôi câu trước của Vịt và suốt lúc Vịt nói: không nhép theo tiếng, không nhai, không thở dài, không khịt mũi. Vịt không lên hình nên không có miệng nào cần khớp. Clip tạo ra câm, tiếng Vịt ghép ở hậu kỳ.

**Đạo cụ và nền.** Vòng cổ da và chuông đồng nằm yên trên ngực Bò, không lắc, không kêu. Mép bàn gỗ chạy dọc cạnh dưới khung, trống, không đặt thêm gì. Tay và móng Bò ở dưới khung và ở yên đó. Khối rau câu, khuôn, khay, các đĩa rau câu nhỏ và các cục rau câu nhỏ cạnh nồi nằm ngoài khung, không được xuất hiện. Nền chuyển động nhẹ và tự nhiên: lá monstera và dương xỉ ở góc dưới trái khẽ đung đưa, tạp dề tím và khăn tím treo bên phải lay nhẹ, nắng xê dịch một chút. Tường gạch, vách nan gỗ và kệ nồi đứng yên. Không có gì mới đi vào khung.

**Phần dư sau frame cuối.** Từ 1,54 đến 4,00 giây (frame 38–96 của clip) Bò giữ nguyên dáng cuối, mắt nheo, mõm khép, không có hành động mới, máy vẫn đứng yên, nền vẫn lay nhẹ như trước, và đoạn này bị cắt bỏ.

**Ảnh khung đầu lệch so với khóa**
- `SB_S05.jpg` có dấu lấp lánh của Flow ở góc dưới phải. Dùng ảnh như hiện có thì dấu này nằm suốt clip.
- `SB_S05.jpg` có một khối xanh lá kiểu low-poly ở góc dưới phải, sau vai Bò. Đây là cây giả của bản dựng thô (thấy cùng chỗ trong `pv_0170.png`), chưa thành cây thật, nhìn như lỗi hình trong căn bếp ảnh thật.
- Nền của `SB_S05.jpg` khác `SB_S03.jpg` và `SB_S07.jpg` dù ba shot cùng một máy. S05 có monstera và dương xỉ góc dưới trái, tạp dề tím và khăn tím bên phải, mép bàn ván thẳng. Nền sẽ nhảy giữa S03, S05 và S07.
- Màu Bò lệch bảng nhân vật đã khóa `bo_bia_character_sheet_v1a.jpg`: mõm hồng tươi thay vì xám tím, mảng lông xám than thay vì gần đen. `SB_S07.jpg` lại có mõm xám tím nên màu mõm cũng nhảy giữa S05 và S07.

**Giả định chờ duyệt**
- Cách tạo và tiếng: mặc định dùng chế độ ảnh khung đầu, chỉ đưa vào `{FRAME}`, không kèm bảng nhân vật, không kèm tiếng, clip câm, câu của Vịt ghép ở hậu kỳ từ bản thu đã khóa. Phương án khác là chế độ tham chiếu có bảng Bò và tiếng, khi đó khung đầu không chắc khớp tuyệt đối.
- Cử động nhỏ của Bò: mặc định Bò đứng yên hoàn toàn, không thở thấy được, không chớp mắt. Phương án khác, nếu Bò trông như ảnh đóng băng, là thêm nhịp thở rất nhẹ, tai và chuông vẫn yên.
- Nền của S03, S05, S07: mặc định tạo từ ảnh khung đầu của S05 như hiện có và chấp nhận nền nhảy ở các chỗ cắt. Phương án khác là làm lại ba ảnh khung đầu cho chung một nền, hoặc tạo ba shot trong một lượt từ một ảnh.
- Chuẩn bị ảnh khung đầu: mặc định chỉ cắt giữa ảnh (1376 x 768) về 16:9, chưa xóa dấu Flow, chưa xóa khối xanh, chưa chỉnh màu Bò theo bảng nhân vật.

**Prompt cho Seedance (tiếng Anh)**

```text
First frame: {FRAME}. One continuous 4-second shot, 16:9. A stylized 3D-animated cow in a real photographed kitchen. Keep his design and colours and the set exactly as in {FRAME}. CAMERA: locked-off static close-up, level camera, 40 mm lens. Framing and focus stay identical to {FRAME} throughout. ACTION, 0-4 seconds: the cow sits still behind the table and listens to someone off screen, just past the camera on screen right. From the first frame to the last he holds the same pose and face as in {FRAME}, with no change at any point: eyes narrowed in a suspicious squint, gaze fixed at eye level on the off-screen partner, never down at the table, muzzle closed. He never speaks and never opens or moves his mouth. He does not blink, nod, tilt or turn his head, raise his arms or widen his eyes. Ears and collar bell stay still. BACKGROUND moves gently: leaves sway slightly, the hanging apron and towel stir softly, sunlight shifts a little. Nothing new enters the frame. Understated, deadpan acting. SOUND: silent shot, nobody speaks, no voice. FORBIDDEN: music, subtitles, captions, on-screen text, logos, any other character or hand entering the frame, new props or objects on the table, camera movement (pan, tilt, zoom, dolly, shake), focus change, cuts, fades, abrupt lighting changes.
```

---

### S06 — f207–230 (24 frame, 1,00 giây) · Cận cảnh Vịt một mình

**Camera.** Cận cảnh Vịt một mình, ống kính 45 mm, máy cao 1,20 m, chúc xuống 3,4°, cách Vịt 1,09 m, ống kính gần ngang tầm đầu Vịt và nhìn Vịt gần chính diện (lệch khoảng 12° về phía Bò). Máy đứng yên suốt 24 frame: không lia, không nghiêng, không zoom, không đẩy, không rung, nét giữ trên mặt Vịt và không đổi nét.

**Chuyển động nhân vật**

| Frame | Giây trong shot | Nhân vật | Làm gì |
|---|---|---|---|
| f207–208 | 0,00–0,08 | Vịt | Ngồi yên sau bàn, giữ đúng tư thế của ảnh khung đầu. Đầu hơi quay sang trái khung, mắt nhìn ngang tầm mắt về phía Bò (ngoài khung, sát bên trái ống kính). Mỏ giữ hình đang mở như trong ảnh, chưa cử động. |
| f209–228 | 0,08–0,92 | Vịt | Nói tiếp, thản nhiên: "Phải ăn nhiều vô." Chỉ có mỏ cử động. Đầu, thân và cánh giữ yên. Mắt vẫn ngang tầm mắt về phía Bò, không nhìn xuống bàn, không nhìn ống kính. Không gật, không nghiêng đầu, không chớp mắt, không giơ cánh. |
| f229–230 | 0,92–1,00 | Vịt | Hết câu. Mỏ khép lại, kiểu mỏ khép bình thường của bảng thiết kế. Giữ nguyên tư thế, hướng nhìn và nét mặt thản nhiên cho đến lúc cắt. |

**Thoại và miệng.** Vịt nói câu L09 "Phải ăn nhiều vô." trong f209–228 (0,08–0,92 giây), tiếng nghe được ở f210–226 (0,13–0,83 giây). Ở f207–208 mỏ giữ nguyên hình trong ảnh khung đầu, không cử động. Ở f229–230 mỏ khép và đứng yên. Không thêm âm tiết, không nhai. Bò ở ngoài khung và im lặng, không có tiếng thở hay tiếng phản ứng. Âm thanh đưa vào chỉ gồm đoạn giọng f207–230, sau đó là im lặng đến 4,00 giây, để Vịt không nhép theo các câu sau. Độ khớp mỏ theo từng frame chưa được kiểm chứng. Nếu lệch, khi dựng sẽ dịch cửa sổ 24 frame cho mỏ rơi vào f209–228.

**Đạo cụ và nền.** Khối rau câu xanh trên đĩa trắng nằm ở tiền cảnh bên trái, đã ra khỏi khuôn từ S02, đứng yên: không ai chạm, không rung, không trượt. Khay gỗ xanh ở đáy khung và khuôn kim loại ở góc phải dưới đứng yên. Ghế đẩu của Vịt gần như khuất sau bàn, không có lưng tựa. Không thêm đĩa, khuôn hay vật nào không có trong ảnh khung đầu. Theo chỉ đạo mới, nền chuyển động nhẹ và tự nhiên, thay cho nền đứng im. Khung này chỉ thấy tường trơn và cột gỗ, nên phần động là nắng trên tường xê dịch nhẹ. Lá, dây leo hay vải treo chỉ đung đưa khẽ nếu đã có sẵn trong khung. Không có gì mới đi vào khung.

**Phần dư sau frame cuối.** Clip sinh ra dài 4,00 giây (96 frame), sau f230 Vịt giữ nguyên tư thế f230 với mỏ khép, mặt thản nhiên, không giơ cánh, không nói thêm, máy vẫn đứng yên, nền vẫn chỉ lay nhẹ, và toàn bộ phần này bị cắt bỏ.

**Ảnh khung đầu lệch so với khóa**
- Mỏ: SB_S06.jpg vẽ mỏ đang mở, khóe hơi nhếch như cười nhẹ, thấy lưỡi, ngay từ frame đầu. Thoại đến f209 mới bắt đầu, và kịch bản ghi "thản nhiên" (nụ cười thuộc về S04).
- Vị trí Vịt: tâm đầu ở x 0,54 và y 0,36 trong SB_S06.jpg, so với x 0,50 và y 0,49 trong pv_0207.png. Đầu lệch phải khoảng 0,04 và cao hơn khoảng 0,13 khung hình. Mép phải của đầu chạm x 0,665, hơi ra ngoài vùng cắt dọc 9:16 (x 0,342–0,658).
- Đạo cụ và độ nét: trong SB_S06.jpg khối rau câu to hơn, bị đẩy sát mép trái và bị mép khung cắt, không che thân Vịt như trong pv_0207.png. Khay chỉ còn một góc, cột gỗ rộng gấp khoảng ba lần, vật kim loại ở góc phải dưới to hơn và khác hình. Tiền cảnh và nền mờ, còn previs nét toàn khung.
- Không khớp panel Vịt cùng máy: SB_S04.jpg rộng hơn nhiều, có vườn và cửa phía sau. Hai cận Vịt sẽ lệch cỡ hình và nền nếu không sửa một trong hai panel.

**Giả định chờ duyệt**
- Mỏ và nét mặt: ảnh khung đầu đã có mỏ mở và khóe mỏ hơi nhếch. Mặc định: dùng nguyên ảnh khung đầu, coi mỏ mở là hình bắt đầu câu, khóe mỏ không nhếch rộng thêm, hết câu thì mỏ khép bình thường. Phương án khác: vẽ lại panel với mỏ khép hoặc mỏ phẳng hơn.
- Diễn xuất và hướng nhìn: không nguồn nào ghi cử chỉ hay hướng mắt của Vịt. Mặc định: chỉ mỏ cử động, không gật, không nghiêng đầu, không chớp mắt, không giơ cánh. Đầu hơi quay sang trái khung về phía Bò, không nhìn ống kính. Theo chỉ đạo mới, mắt ngang tầm mắt, không nhìn xuống bàn. Hướng quay đầu này ngược với clip gốc, nơi người nói quay sang phải khung.
- Bố cục và ảnh khung đầu: ảnh khung đầu đặt Vịt cao hơn và lệch phải so với previs, máy đứng yên nên không sửa được trong shot. Mặc định: sinh từ ảnh khung đầu hiện có, giữ nguyên bố cục của nó, chỉ cắt về 16:9 (1366x768) và xóa dấu lấp lánh của Flow ở góc phải dưới. Phương án khác: vẽ lại panel theo bố cục previs trước khi sinh.
- Sinh riêng hay gộp: kế hoạch credit đề xuất gộp S04 và S06 trong một lần sinh 5 giây, chưa duyệt. Mặc định: S06 là một clip riêng dài 4,00 giây, bắt đầu từ ảnh khung đầu của S06. Nếu duyệt phương án gộp thì S06 theo khung hình của S04 và ảnh khung đầu này không dùng nữa.

**Prompt cho Seedance (tiếng Anh)**

```text
First frame: {FRAME}. Keep its framing, set, focus and style (3D animated duckling in a real kitchen) unchanged. Duckling design: {VIT_SHEET} - cream down, navy-black bowl-cut hair, tiny black bead eyes, no eye whites, no blush.
CAMERA: close-up of the duckling, 45mm, completely locked off. No pan, tilt, zoom, dolly, shake or focus change.
ACTION: the duckling sits still behind the table, head turned slightly to screen-left, eyes at eye level on a listener off-screen, not down at the table, not at the camera. Calm, matter-of-fact face, eyes open; restrained acting.
0-1 seconds: he speaks at once, plainly, in Vietnamese, lip-synced to {AUDIO}: "Phải ăn nhiều vô." The line ends before 1 second. Only his bill moves; head, body and wings stay still.
1-4 seconds: bill closed and neutral; he holds the same pose and face, motionless and silent. Nothing new happens.
The green jelly on its plate, the tray and the metal mould never move.
BACKGROUND: sunlight on the wall shifts gently; visible leaves, vines or cloth sway slightly. Nothing new enters the frame.
FORBIDDEN: any other character, the cow, hands; new objects or props; gestures, nod, head turn, blink, chewing, wider smile, new expressions; extra words or sounds; music; subtitles, captions, text, logos; cuts or transitions.
```

---

### S07 — f231–260 (30 frame, 1,25 giây) · Cận Bò, ngực trở lên

**Camera.** Cận cảnh một mình Bò từ ngực trở lên, ống kính 40 mm, máy cao 1,42 m, đặt ngang (góc chúc 0°), gần chính diện, cách Bò 1,06 m, cùng máy với S03 và S05. Máy đứng yên cả 30 frame: không lia, không zoom, không đẩy vào, không rung, không đổi nét, cắt thẳng vào ở f231 và cắt thẳng ra sau f260.

**Chuyển động nhân vật**

| Frame | Giây trong shot | Nhân vật | Làm gì |
|---|---|---|---|
| f231–236 | 0,00–0,25 | Bò | Ngồi yên ở bàn, hai móng trước đặt trên mép bàn. Mắt tròn mở to, sững sờ. Mắt nhìn ngang tầm mắt về phía Vịt, không nhìn xuống bàn. Mõm giữ nguyên hình như ảnh khung đầu, không động. Không chớp mắt. |
| f237–256 | 0,25–1,08 | Bò | Nói "Cái mày chọn rau câu?" kiểu bóc mẽ, diễn tiết chế. Chỉ hàm và môi động, mở vừa phải. Mắt vẫn tròn to. Đầu, tai, thân và móng giữ nguyên. |
| f257–260 | 1,08–1,25 | Bò | Hết câu. Mõm khép lại rồi đứng yên. Giữ nguyên cái nhìn mắt tròn đến lúc cắt. Không chớp mắt, không gật, không thêm hành động. |

**Thoại và miệng.** Bò nói "Cái mày chọn rau câu?" trong f237–260 (0,25–1,25 giây). Giọng thật nằm ở f238–256 (0,29–1,08 giây) và môi phải theo giọng. Ở f231–236 mõm Bò không được động. Sau f256 mõm khép lại và đứng yên đến hết. Vịt ở ngoài khung và im lặng cả shot, không được nghe tiếng Vịt. Lớp tiếng nền nằm sẵn trong đoạn giọng không được làm môi Bò động. Môi động trước f237, hoặc động lại sau khi mõm đã khép, là loại.

**Đạo cụ và nền.** Vòng cổ da và chuông đồng treo yên, không đung đưa, không kêu, vì Bò không cử động. Mép bàn dưới móng Bò đứng yên, chỉ thấy một dải mỏng ở đáy khung. Khối rau câu, khuôn đã nhấc và các đĩa nhỏ nằm ngoài khung, không thêm rau câu vào shot này. Nền chuyển động nhẹ và tự nhiên, thay cho yêu cầu "nền đứng yên" trước đây: lá cây trên kệ và ở tiền cảnh lay nhẹ, khăn xanh navy trên thanh treo khẽ động, nắng xê dịch chút ít. Tường gạch, vách nan gỗ, kệ và mặt gỗ tròn sau lưng Bò đứng yên. Không có gì mới đi vào khung.

**Phần dư sau frame cuối.** Clip sinh ra dài 4,00 giây (96 frame) nhưng chỉ giữ 30 frame đầu, từ 1,25 đến 4,00 giây Bò giữ nguyên tư thế của f260 (mắt tròn to, mõm khép, không chớp, không gật, không nói thêm), máy vẫn đứng yên, nền vẫn lay nhẹ, Vịt không vào khung, và đoạn này bị cắt bỏ.

**Ảnh khung đầu lệch so với khóa**
- `SB_S07.jpg`: mõm Bò đang mở giữa chừng, thấy răng và lưỡi, ngay từ frame đầu. Lẽ ra f231–236 chưa có thoại, và ảnh `REF_BO_BIEUCAM_S07_nguoi_dung.png` có mõm khép.
- `SB_S07.jpg`: Bò nhìn gần như thẳng vào ống kính, mặt gần chính diện. Theo vị trí đã khóa, Vịt ngồi lệch khoảng 13° về bên phải màn hình, và trong `pv_0231.png` mũi hình nộm Bò chỉ rõ sang phải.
- `SB_S07.jpg`: hai móng trước đặt trên mép bàn và có một dải mặt bàn mỏng ở đáy khung. `pv_0231.png`, `SB_S03` và `SB_S05` không có móng, còn `SB_S09` thì có.
- `SB_S07.jpg` không khớp `SB_S05` dù cùng máy và cùng bối cảnh: S05 có chuông vàng, mõm hồng tươi, tạp dề và khăn tím, cây sau đầu, mặt bàn chạy hết đáy khung. S07 có chuông màu đồng, mõm tím nhạt, không tạp dề, khăn xanh navy, mặt gỗ tròn sau lưng Bò. Hình sẽ nhảy khi dựng S05, S06, S07 liền nhau.

**Giả định chờ duyệt**
- Mõm ở f231–236. Ảnh khung đầu đang mở mõm trong khi chưa có thoại. Mặc định đang dùng: giữ ảnh khung đầu hiện có, mõm giữ hình mở và bất động đến f237 rồi mới nói, không khép rồi mở lại. Phương án nên chọn hơn: vẽ lại ảnh khung đầu với mõm khép, mắt giữ nguyên.
- Hướng mắt và chớp mắt. Mặc định: mắt giữ đúng như ảnh khung đầu, ngang tầm mắt, hướng về Vịt ngồi sau máy, lệch nhẹ về bên phải ống kính, không liếc, không chớp, đồng tử nhỏ. Shot này vốn không có đoạn mắt cúi nên không phải thay gì, chỉ thêm lệnh cấm nhìn xuống bàn.
- Biểu cảm và cử động khi nói. Mặc định: mắt tròn mở to, sững sờ suốt shot theo phân cảnh v5 và ảnh biểu cảm S07 của đạo diễn, không dùng kiểu "mặt lạnh" mắt lim dim của bản nháp danh sách biểu cảm. Chỉ hàm và môi động, đầu, tai, thân và móng giữ yên.
- Bối cảnh nhảy và dấu watermark. Mặc định: sinh từ ảnh khung đầu như hiện có, chấp nhận hình nhảy giữa S05 và S07, để nguyên dấu sparkle của Flow ở góc dưới phải cho lượt thử chất lượng thấp nhất. Phương án khác: vẽ lại các ảnh cận Bò của S03, S05, S07 cho chung một bối cảnh và xóa dấu trước khi sinh.

**Prompt cho Seedance (tiếng Anh)**

```text
First frame: {FRAME}. Cow design reference: {BO_SHEET}. Lip-sync audio: {AUDIO}.
One static close-up of the cow seated at the table, framed exactly as {FRAME}. Locked-off level camera, 40 mm: no pan, tilt, zoom, push-in, shake, focus change or cut. The background moves gently and naturally: plant leaves sway slightly, the hanging towel stirs softly, sunlight shifts a little. Nothing new enters the frame.
For the whole clip the cow keeps the stunned look of {FRAME}: eyes round and wide open with small pupils, gaze staying exactly where it is in {FRAME}, level at eye height toward his scene partner behind the camera, never down at the table; never the half-closed eyelids of {BO_SHEET}. No blink, no eye movement, no nod, no head, ear, body or hoof movement; the cowbell hangs still. Understated acting.
0.00-0.25 s: the cow is frozen and silent, muzzle not moving.
0.25-1.08 s: he says in Vietnamese, lips matching {AUDIO}: "Cái mày chọn rau câu?" Only his muzzle moves, moderately.
1.08-4.00 s: the line is over; the muzzle closes and stays shut, he holds the same wide-eyed stare, perfectly still, to the end. No new action.
Only the cow is in the shot; nobody else enters the frame. No extra speech or sounds, no music, no subtitles, no captions, no on-screen text, no logos.
```

---

### S08 — f261–286 (26 frame, 1,08 giây) · Cận Vịt, máy chúc xuống

**Camera.** Cận cảnh một mình Vịt, lấy đầu và ngực trên, nhìn qua bàn từ phía Bò, ống kính 45 mm, máy cao 1,3 m, chúc xuống 12,9 độ. Máy đứng yên suốt 26 frame, không đẩy, không lia, không zoom, không rung, không đổi nét, và chữ "cúi" trong phân cảnh là do máy chúc xuống chứ Vịt không cúi đầu.

**Chuyển động nhân vật**

| Frame | Giây trong shot | Nhân vật | Làm gì |
|---|---|---|---|
| f261–263 | 0,00–0,13 | Vịt | Ngồi yên trên ghế, đầu thẳng. Cánh bên phải khung (cánh trái của Vịt) đã đặt sẵn ở góc mỏ như ảnh khung đầu. Mỏ đang hé, thấy miếng rau câu xanh, khép lại trong 3 frame này, hết thấy miếng rau câu. Mắt ngang tầm, nhìn về phía Bò ở ngoài khung, hơi lệch trái ống kính, không nhìn xuống bàn. |
| f264–267 | 0,13–0,29 | Vịt | Mỏ đã khép. Bắt đầu nhai nhẹ, mỏ vẫn khép, khoảng hai nhịp mỗi giây. Cánh giữ nguyên ở mỏ. Đầu, thân và cánh còn lại không động. |
| f268–280 | 0,29–0,83 | Vịt | Ậm ừ "Uhuh." một lần, miệng đầy, mỏ vẫn khép. Vẫn nhai cùng nhịp. Không gật, không quay đầu, không nhún vai. Mắt vẫn ngang tầm về phía Bò. |
| f281–286 | 0,83–1,08 | Vịt | Im lặng. Giữ nguyên tư thế, cánh vẫn ở mỏ, mỏ khép, nhai nhẹ cùng nhịp. Không hạ cánh, không có gì mới. |

**Thoại và miệng.** Vịt là người nói duy nhất, câu "Uhuh." ở f268–280 (0,29–0,83 giây). Tiếng thật trong bản âm thanh đã khóa nằm ở f267–276 (0,25–0,67 giây), sớm 1 frame. Câu này là một tiếng ậm ừ bị nghẹt vì miệng đầy, mỏ khép, không nhép miệng theo lời. Mỏ Vịt chỉ hé ở f261–263 lúc đang khép lại, ở f264–286 phải khép và không mở lại, cử động duy nhất là nhai nhẹ. Bò ở ngoài khung, im lặng, không được thấy và không được nghe.

**Đạo cụ và nền.** Khối rau câu xanh đã ra khỏi khuôn, nằm trên đĩa trắng trong khay gỗ xanh ngọc, ở tiền cảnh góc dưới trái, đứng yên, không rung. Khuôn nhôm bị cắt ở góc dưới phải, đứng yên. Không thêm đĩa rau câu nhỏ hay miếng rau câu nào khác. Nền là tường xám trơn và khung cửa gỗ sát mép phải. Theo chỉ đạo mới, nền không còn đứng yên tuyệt đối như ghi chú cũ: nắng và bóng trên tường xê dịch nhẹ, tự nhiên. Khung này không có lá, dây leo hay vải treo nên không thêm vào, và không có gì mới đi vào khung.

**Phần dư sau frame cuối.** Clip sinh ra dài 4 giây (96 frame) nhưng chỉ dùng 26 frame đầu, phần từ 1,08 đến 4,00 giây Vịt giữ nguyên như f286 (cánh ở mỏ, mỏ khép, nhai nhẹ, im lặng, không có tiếng "Uhuh" thứ hai), nắng trên tường vẫn xê dịch nhẹ, rồi bị cắt bỏ.

**Ảnh khung đầu lệch so với khóa**
- SB_S08.jpg: cánh chỉ chạm góc mỏ bên phải khung, phần lớn mỏ vẫn lộ, trong khi phân cảnh đã khóa ghi cánh che mỏ. Đang xử lý bằng cách giữ cánh đúng như ảnh, không trượt thêm.
- SB_S08.jpg: mỏ đang hé, thấy miếng rau câu xanh bên trong, mô hình video dễ hiểu nhầm là Vịt đang nói. Đang xử lý bằng nhịp khép mỏ ở f261–263.
- SB_S08.jpg: dấu lấp lánh của Flow nằm trên khuôn nhôm ở góc dưới phải, sẽ theo vào video nếu dùng ảnh nguyên trạng. Dấu này nằm ngoài dải cắt dọc 9:16. Bản thử chấp nhận dấu này, bản giữ lại thì chờ đạo diễn quyết có làm ảnh sạch trước hay không.
- SB_S08.jpg so với pv_0261.png: đầu Vịt quay sang trái khung nhiều hơn, và mép phải là khung cửa gỗ rộng có bản lề thay cho cột gỗ hẹp.

**Giả định chờ duyệt**
- Cánh che mỏ: phân cảnh ghi cánh che mỏ, ảnh khung đầu chỉ che một góc. Mặc định đang dùng: giữ nguyên ảnh, cánh đứng yên suốt shot, không có động tác đưa cánh lên hay hạ xuống. Phương án khác: vẽ lại ảnh khung đầu với cánh che kín mỏ đã khép.
- Cách nói "Uhuh.": mặc định là một tiếng ậm ừ bị nghẹt, mỏ khép, không nhép miệng, không gật đầu. Mỏ khép xong trong 3 frame đầu (f261–263).
- Nhịp nhai: mặc định nhai nhỏ, mỏ khép, một nhịp khoảng 12 frame (0,5 giây), khoảng 2 nhịp trong shot, không phồng má, không nuốt.
- Nét mặt và mắt: mặc định giữ nét mặt trung tính của ảnh khung đầu, không ngượng, không chớp mắt. Hướng nhìn theo chỉ đạo mới: ngang tầm mắt về phía Bò, không nhìn xuống bàn hay khối rau câu. Ghi chú cũ chỉ nói giữ hướng nhìn của ảnh khung đầu, ảnh này vốn đã nhìn ngang nên không phải vẽ lại.

**Prompt cho Seedance (tiếng Anh)**

```text
First frame: {FRAME}. Keep its framing, set and props. The duckling matches {VIT_SHEET}: fluffy cream duckling, navy-black bowl-cut hair, tiny glossy black bead eyes, no eye whites, no blush. One continuous shot, no cut. CAMERA: locked-off static close-up, 45 mm lens, high angle tilted down about 13 degrees from 1.3 m height. No camera movement, no focus change. ACTION: the duckling sits still, head upright. One wing stays at his bill exactly as in the first frame and never moves. His bill, slightly open in the first frame, closes at once and stays closed for the whole clip. He keeps chewing: small closed-bill chews, about two per second. 0-1 second: early in this second, mouth full, he hums one muffled "Uhuh." through the closed bill, once only, following {AUDIO}. No nod. 1-4 seconds: silent, same pose, wing still at the bill, same quiet chewing, nothing new happens. Expression unchanged: neutral, not embarrassed. Gaze at eye level, toward his off-screen partner left of the lens, never down at the table. No blink, no head turn, no gesture. The green jelly, plate, tray and metal mould do not move. BACKGROUND: sunlight and shadows on the wall shift gently. No cow, no other character, nothing enters the frame. No music, no subtitles, no captions, no on-screen text, no logos.
```

---

### S09 — f287–331 (45 frame, 1,88 giây) · Trung cảnh qua vai Vịt

**Camera.** Trung cảnh Bò nhìn qua vai phải của Vịt, số đo theo camera previs khóa: ống kính 32 mm, máy cao 1,18 m, ngước lên 4,0°, nhìn Bò gần như chính diện (lệch khoảng 8°), nét cố định ở mặt Bò. Máy đứng yên suốt 45 frame, không lia, đẩy, zoom, rung hay đổi nét, và clip giữ đúng khung hình của ảnh khung đầu, vốn cao hơn và nhìn hơi xuống.

**Chuyển động nhân vật**

| Frame | Giây trong shot | Nhân vật | Làm gì |
|---|---|---|---|
| f287–331 | 0,00–1,83 | Vịt | Ngồi yên, quay lưng về máy ở góc dưới trái, chỉ thấy gáy, cổ và lưng trên. Không quay đầu, không cử động cánh. Cánh đưa lên mỏ ở cuối S08 vẫn khuất sau đầu, không lộ vào khung. |
| f287–296 | 0,00–0,38 | Bò | Gật lần 1, cúi: đầu chúi tới khoảng 10° ngay từ frame đầu, thấp nhất ở f296. Mí sụp lờ đờ, mắt vẫn nhìn ngang tầm về phía Vịt, không nhìn xuống bàn. |
| f297–305 | 0,42–0,75 | Bò | Gật lần 1, ngẩng: đầu trở về vị trí ban đầu ở f305. |
| f306–314 | 0,79–1,13 | Bò | Gật lần 2, cúi: lại chúi khoảng 10°, thấp nhất ở f314. Mắt vẫn giữ ngang tầm về phía Vịt. |
| f315–323 | 1,17–1,50 | Bò | Gật lần 2, ngẩng: đầu trở về vị trí ban đầu ở f323. |
| f324–331 | 1,54–1,83 | Bò | Ngồi yên hẳn cho tới điểm cắt ở hết f331, đầu ngẩng như frame đầu. Mí vẫn sụp, mõm khép, chưa cười. |

**Thoại và miệng.** Không có câu thoại nào trong f287–331 (khoảng lặng kéo dài f281–364). Bò khép mõm ở mọi frame và cả trong phần dư: không nhép, không cử động mõm, không phát tiếng. Mỏ Vịt khuất sau đầu và phải đứng yên, đầu và hàm không cử động kiểu đang nói hay đang nhai. Bò không phản ứng theo tiếng động nền của bản tiếng đã khóa (tiếng lách cách ở f293 và f303, tiếng động ở f307–318).

**Đạo cụ và nền.** Khối rau câu đã tháo khuôn trên đĩa trong khay, cái khuôn đã nhấc ra và một đĩa rau câu nhỏ cạnh khay đều đứng yên, rau câu không rung. Khay, bàn, khăn ca rô đỏ trắng và ghế đẩu đứng yên. Chuông đồng ở vòng cổ Bò treo yên, không tự lắc. Nền theo chỉ đạo mới, thay cho "nền đứng yên" trước đây: lá các chậu cây trên kệ lay khẽ, chậu cây dây treo ở mép phải đung đưa nhẹ, nắng qua mái kính dịch chuyển một chút. Khung này không có vải treo ở nền. Không có gì mới đi vào khung.

**Phần dư sau frame cuối.** Từ 1,88 đến 4,00 giây Bò giữ nguyên tư thế cuối (đầu ngẩng, mí sụp, mõm khép), Vịt ngồi yên, máy đứng yên, nền vẫn lay nhẹ, không có lần gật thứ ba, nụ cười, tiếng nói, hành động mới, điểm cắt hay mờ hình, và đoạn này bị cắt bỏ khi dựng.

**Ảnh khung đầu lệch so với khóa**
- SB_S09.jpg đặt Bò lệch phải: đầu ở khoảng (0,66, 0,33) thay vì giữa khung (0,50, 0,41) như previs khóa. Mép phải của khung cắt dọc 9:16 (x 0,658) chạy ngang mặt Bò, nên bản dọc sẽ cắt vào mặt.
- Cảnh rộng hơn và máy cao hơn: thấy cả Bò ngồi trên ghế đẩu với chân thõng và đuôi, mặt Bò khoảng 14% bề ngang khung (trong previs đầu Bò khoảng 18%). Máy nhìn hơi xuống, mặt bàn chiếm một phần ba dưới và chạy chéo từ tiền cảnh trái, trong khi camera khóa thấp 1,18 m và ngước lên 4°.
- Khay màu gỗ tự nhiên trong SB_S09.jpg, nhưng màu xanh ngọc trong previs và trong SB_S08.jpg: lệch màu ngay qua điểm cắt.
- Góc dưới phải của SB_S09.jpg còn dấu Flow (ngôi sao bốn cánh) và ảnh 1376x768 hơi rộng hơn 16:9: phải xóa dấu và cắt khoảng 5–6 px mỗi bên trước khi dùng.

**Giả định chờ duyệt**
- Mắt Bò: bản khóa biểu cảm B05 ghi mắt mở to tròn, đứng hình. Phân cảnh v5 và ảnh khung đầu ghi mắt lờ đờ, gật gù. Đang dùng: mắt lờ đờ, mí sụp nửa chừng, gật 2 lần, không chớp. Theo chỉ đạo mới, mắt nhìn ngang tầm về phía Vịt, không rơi xuống bàn kể cả lúc đầu cúi.
- Đầu vào và bố cục: chỉ nạp ảnh khung đầu, không kèm âm thanh hay bảng nhân vật, nên prompt chỉ có {FRAME}. Đang dùng: giữ ảnh hiện có với Bò lệch phải. Nếu muốn Bò ở giữa như previs khóa thì phải vẽ lại ảnh khung đầu trước khi tạo.
- Cách gật: chỉ đầu và cổ cúi khoảng 10°. Thân, hai móng trước đặt trên mép bàn, tai và đuôi giữ nguyên. Mô hình chỉ nhận mốc giây nguyên nên prompt ghi hai lần gật trong 0–2 giây. Đang dùng: đúp chỉ đạt khi cả hai lần gật xong và đầu đã ngẩng lại muộn nhất ở f323 (1,50 giây), rồi Bò yên ở f323–331.
- Nối sang S10: ảnh S09 có hai móng trước đặt trên mép bàn và ghế đẩu, ảnh S10 có chân thõng hai bên, ghế có tựa và tường sau khác. Đang dùng: S09 giữ nguyên tư thế của ảnh khung đầu, không thêm cử động nào để nối, kết thúc chưa cười. Cần chọn vẽ lại ảnh nào.

**Prompt cho Seedance (tiếng Anh)**

```text
{FRAME} is the first frame; keep its composition, set, lighting and both character designs exactly. One continuous shot, locked-off static camera over the duckling's shoulder: no pan, tilt, zoom, dolly, shake or focus change; focus stays on the cow. The cow sits across the table facing the duckling: drowsy half-closed eyelids, hooves on the table. Silent shot: nobody speaks, no lip movement, no vocal sound. 0-2 seconds: starting at once, the cow gives two small nods back to back, each dipping his head about 10 degrees and coming back up in under one second; both done by 1.5 seconds, then he is still. 2-4 seconds: he stays completely still, head up as in the first frame. Throughout: his eyes stay at eye level on the duckling, never down at the table, even mid-nod; no blink, no eye roll, eyes never widening; muzzle closed, no smile; body and hooves do not move; bell, ears and tail do not move on their own. The duckling in the left foreground, seen from behind, stays motionless: no head turn, no wing movement. Jelly, mould and plates stay still. Background moves gently, naturally: leaves sway slightly, the hanging vine stirs softly, sunlight shifts a little; nothing new enters the frame. Understated acting. No music, no on-screen text, no extra characters, no cuts, no new action.
```

---

### S10 — f332–395 (64 frame, 2,67 giây) · Cận Bò, máy chúc nhẹ

**Camera.** Cận một mình Bò đang ngồi, lấy từ ngực trở lên, ống kính 42 mm, máy cao 1,5 m, góc hơi cao chúc xuống 7,4 độ, gần chính diện. Máy đứng yên suốt 64 frame, không lia, không zoom, không rung, không đổi nét, cắt thẳng vào ở f332.

**Chuyển động nhân vật**

| Frame | Giây trong shot | Nhân vật | Làm gì |
|---|---|---|---|
| f332–343 | 0,00–0,50 | Bò | Im lặng, mõm khép. Đưa mắt từ hướng nhìn xuống của ảnh khung đầu lên ngang tầm mắt, nhìn về phía Vịt ngoài khung, ngay bên phải ống kính. Mí vẫn lim dim, đầu và thân giữ nguyên. Nhịp này thay cho ánh nhìn cúi xuống giữ suốt shot trước đây. |
| f344–360 | 0,50–1,21 | Bò | Ngồi yên, im lặng, mõm khép. Mắt giữ ngang tầm, nhìn về phía Vịt. Miệng giữ như ảnh khung đầu, tức đã mỉm nhẹ. Không gật, không chớp mắt, không cử chỉ. |
| f361–364 | 1,21–1,38 | Bò | Nụ cười mỉm có sẵn rõ hơn một chút, không rộng hơn một nụ cười nhỏ. Mõm vẫn khép. Không gì khác cử động. |
| f365–378 | 1,38–1,96 | Bò | Nói "Lát cho miếng nha." và giữ nụ cười mỉm. Chỉ mõm cử động theo tiếng. Đầu, mắt, tai và thân đứng yên. |
| f379–383 | 1,96–2,17 | Bò | Hết câu. Mõm khép, giữ nụ cười mỉm, không cử động gì thêm. |
| f384–395 | 2,17–2,67 | Bò | Giữ nguyên tư thế cuối trong lúc Vịt nói "Ok." ngoài khung. Mỉm cười nhỏ, mõm khép, mắt vẫn nhìn về phía Vịt. Không gật, không phản ứng. |

**Thoại và miệng.** Bò nói "Lát cho miếng nha." trong f365–383 (1,38–2,17 giây). Tiếng thật nằm ở f365–378, nên mõm chỉ cử động ở f365–378 và khép lại từ f379. Vịt nói "Ok." ngoài khung trong f384–395 (2,17–2,67 giây), chỉ nghe tiếng, không thấy miệng. Bò phải khép mõm ở f332–364 và f379–395, không nhép theo "Ok.", không phản ứng với mấy tiếng động nhỏ ở f341, f345 và f360.

**Đạo cụ và nền.** Vòng cổ và chuông nằm yên trên ngực Bò, không lắc, không kêu. Ghế của Bò đứng yên, gần như bị che. Bàn ăn, khối rau câu, khuôn và các đĩa nằm ngoài khung, không được đưa vào. Nền chuyển động nhẹ, tự nhiên: lá ở hai góc dưới và tán lá góc trên trái đung đưa nhẹ, chậu cây treo bên trái và khăn xanh mép phải lay khẽ, nắng xê dịch một chút. Tường gạch, vách nan gỗ, kệ xanh và các chậu trên kệ đứng yên. Không có gì mới đi vào khung. Yêu cầu nền đứng im trước đây đã được thay bằng mô tả này.

**Phần dư sau frame cuối.** Clip tạo ra dài 4,00 giây, nên từ 2,67 đến 4,00 giây Bò giữ nguyên tư thế của f395 (mỉm cười nhỏ, mõm khép, mắt vẫn nhìn về phía Vịt), máy đứng yên, nền vẫn lay nhẹ, không có hành động hay câu thoại mới, và đoạn này bị cắt bỏ.

**Ảnh khung đầu lệch so với khóa**
- SB_S10.jpg vẽ Bò cúi đầu, mõm trùm lên vòng cổ, mắt nhìn xuống. Khóa: Bò ngồi thẳng, chữ "cúi" trong shotlist chỉ là máy chúc xuống, và S09 kết thúc với đầu ngang. Ánh nhìn xuống này cũng trái chỉ đạo mới về ánh nhìn.
- SB_S10.jpg đã có nụ cười mỉm ngay từ frame đầu. Khóa: Bò im lặng trước, rồi mới mỉm cười.
- SB_S10.jpg lấy trọn đầu, sừng và chỏm tóc, còn khoảng trống phía trên, nhìn gần ngang tầm mắt. Previs khóa: đỉnh đầu chạm mép trên, máy chúc xuống 7,4 độ. Khi tạo, khung và góc đi theo ảnh này.
- Mõm trong SB_S10.jpg màu hồng tươi, còn bảng nhân vật khóa bo_bia_character_sheet_v1a.jpg là tím xám. Sau vai Bò có lưng ghế tựa, trong khi bối cảnh khóa và SB_S09.jpg là ghế đẩu không lưng.

**Giả định chờ duyệt**
- Ánh nhìn của Bò. Ảnh khung đầu đang nhìn xuống. Mặc định: giữ ảnh hiện tại, cho Bò đưa mắt lên ngang tầm về phía Vịt trong 0,50 giây đầu (f332–343), đầu vẫn giữ góc hơi cúi của ảnh. Cách khác: vẽ lại ảnh khung đầu với đầu ngang, mắt nhìn Vịt, khi đó bỏ nhịp đưa mắt và hết cú nhảy tư thế ở điểm cắt từ S09.
- Hướng mắt qua điểm cắt. Ở S09 Vịt nằm bên trái khung, ở S10 Vịt ở sau máy, hơi lệch phải, nên khi Bò nhìn Vịt thì hướng mắt đổi bên qua điểm cắt. Mặc định: giữ nguyên hai máy đã khóa và chấp nhận điểm này.
- Nụ cười. Shotlist không ghi frame của nụ cười. Mặc định: giữ nụ cười mỉm có sẵn của ảnh khung đầu trong f332–360, cho rõ hơn một chút ở f361–364, rồi mới nói ở f365. Cách khác: vẽ lại miệng thành khép bình thường để nụ cười chỉ xuất hiện từ f361, đúng thứ tự im lặng rồi mỉm cười.
- Gật đầu và cử động vặt. Mặc định: S10 không có cái gật nào (gật gù kết thúc ở S09, f323), không chớp mắt, không vẫy tai, chuông đứng yên, cùng lắm là nhịp thở rất nhẹ.

**Prompt cho Seedance (tiếng Anh)**

```text
First frame: {FRAME}. {BO_SHEET} is a design reference for the cow only; colours and look stay as in the first frame. Voice track: {AUDIO}.
One continuous 4-second shot, no cuts. Keep the 3D cow and the real brick kitchen garden unchanged.
CAMERA: locked-off static close-up; framing, camera angle and lens exactly as in the first frame. No zoom, pan, tilt, dolly, shake or focus change.
ACTION, understated:
0-1 seconds: the seated cow is silent, muzzle closed, mouth and head as in the first frame. Within 0.5 s his half-lidded eyes rise to eye level, looking just right of the camera, and stay there.
1-2 seconds: at about 1.2 s his small closed smile becomes slightly clearer, never wider than a small smile; from about 1.4 s he says in Vietnamese: "Lát cho miếng nha." His muzzle is closed from about 2 s.
2-4 seconds: muzzle shut, small smile held, still. A different voice off screen answers "Ok."; the cow does not mouth it and does not react. Nothing new happens.
Otherwise only his muzzle moves, and only during his own line. No nod, no head movement, no blink, no gesture; ears and bell stay still.
Background: leaves, hanging plant and towel stir gently, sunlight shifts a little.
No other character, nothing enters the frame. No music, no subtitles, no on-screen text, no logos.
```
