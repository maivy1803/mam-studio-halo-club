# Da chan v2 — bản Omni v001 (phiên #2-characters-context, 2026-11-25)

Cách làm: Google Flow Omni 1.2 Flash **sửa thẳng clip gốc**, chia 3 đoạn tại chỗ cắt cảnh. Người dùng chốt ở phiên mẹ: "Sử dụng google flow đi, dùng Omni". Trần lượt này 60 credit Flow, render x1.

- Tài khoản Flow: thomhouse (PRO). Credit trước khi làm: 1.019.
- Project Flow: `140a3b85-12a3-40f8-bd87-6df872dcf632` ("Tháng 11 25 - 12:41").
- Vai: anh áo ba lỗ = Bò Bía (image 1 `bo_ref_01_4_goc.jpg`), anh áo xám = Gà (image 2 `chot_4_ga.jpg`), chị áo đen = Vịt Lộn (image 3 `chot_2_vit_lon.jpg`).
- **Không gắn** sheet biểu cảm Vịt `Duck_…ebd7d6f6.jpg` (đã tải lên project): trong sheet có ô Vịt nhắm mắt cười, dễ làm Omni đổi mắt hạt cườm.
- Quyền video: người dùng chọn "Đồng ý, dựng tiếp" (2026-11-25) cho hộp "Quyền sử dụng video này".

## Đầu vào (`dau_vao_tai_len/`, đã bỏ tiếng)

| Đoạn | Khung gốc | Thời lượng | Ghi chú |
|---|---|---|---|
| E1 | f0–f106 | 3,567s | media Flow `4c6d5cfa-d8b1-41cb-ae9b-1853e2ad2f4e` |
| E2 | f107–f170 | 2,133s | media `d88eae4a-e7c0-4d95-97c3-2054bf236bf3`. **Flow từ chối: "Video phải dài ít nhất 3 giây"** |
| E2b | f107–f199 | 3,100s | thay E2; dựng xong chỉ giữ 64 khung đầu (tới f170), phần f171–f199 bỏ |
| E3 | f171–f305 | 4,500s | |

## Lệnh

### E1 (9 credit)
```
Replace the three real people with the three plush 3D cartoon characters from the reference images. Keep everything else exactly as in the video: same park background, same handheld camera movement, same framing, same timing, same motion paths.
- Man in grey T-shirt (left, walks toward camera, later kicks the bowl) = the rooster from image 2: red face and comb, droopy eyelids, orange-rust neck feathers, black chest, dark green tail. Colors exactly as image 2.
- Woman in black top and white pants (right) = the duckling from image 3: cream fluffy body, black bowl-cut hair, orange beak. Its eyes stay solid black beads with one highlight: no eye whites, no eyelids, never blink.
- Tall man in black tank top (foreground left, from about 2.0s, holding a kraft paper bowl and chewing) = the cow from image 1: white fur with black patches, grey around the eyes, small horns, brown collar with bell, pink udder. Hooves, no fingers.
Key actions, keep the exact timing:
- 0.87-1.13s: the duckling kicks one foot straight at the camera.
- 2.23-2.27s: the rooster kicks the single paper bowl out of the cow's hoof; the bowl flies to the top right corner and out of frame. Only ONE bowl.
- From 2.40s to the end: a strand of orange noodles hangs from the cow's mouth; the cow stands frozen, hoof still in the holding pose.
- After the kick: the rooster celebrates, then freezes and stares at the cow; the duckling covers its face in shock.
Each character takes the exact spot and screen size of the person it replaces, no zooming in or out. Soft natural light on the characters. Remove the TikTok logo and username watermark.
```

### E2b (9 credit) — media nguồn `043ec490-ff7a-4ca1-92c6-2a6359f14c2d`
(Mốc giây tính từ đầu đoạn: 0s = f107 = 3,567s gốc.) Có một bản E2b tải lên trùng (`eb4393f2-…`), không dùng.
```
Replace the two men with the plush 3D cartoon characters from the reference images. Keep everything else exactly as in the video: same park background, same camera, same zoom-in cuts, same timing, same motion paths.
- Man in black tank top (tall, left, standing still) = the cow from image 1: white fur with black patches, grey around the eyes, small horns, brown collar with bell, pink udder. Hooves, no fingers. He stands frozen like a statue the whole time, empty hoof still held in the bowl-holding pose, a strand of orange noodles hanging from his mouth. No bowl.
- Man in grey T-shirt (crying, kneeling, bowing) = the rooster from image 2: red face and comb, droopy eyelids, orange-rust neck feathers, black chest, dark green tail. Colors exactly as image 2. When crying, his eyes squeeze shut under the droopy lids.
- The small woman far in the background right = the duckling from image 3: cream fluffy body, black bowl-cut hair. Solid black bead eyes, no eye whites, no eyelids, never blink.
Key actions, keep the exact timing:
- 0.00-0.43s: close-up, the rooster cries loudly, beak wide open.
- 0.66s: the rooster drops to his knees.
- 1.10-1.33s: wings pressed together, raised above his head.
- 1.63-1.77s: deepest bow, head down to the ground, then he lifts up begging with wings pressed together.
- 2.53-2.73s: second deep bow.
Each character keeps the exact spot and screen size of the person it replaces, no zooming in or out. Soft natural light on the characters. Remove the TikTok logo and username watermark.
```

### E3 (12 credit) — media nguồn `5d1ba82a-69bb-4053-9edd-48844cc3f3a7`
(0s = f171 = 5,700s gốc.)
```
Replace the three real people with the plush 3D cartoon characters from the reference images. Keep everything else exactly as in the video: same park background, same camera, same zoom-in cuts, same timing, same motion paths.
- Man in black tank top (tall, standing on the left) = the cow from image 1: white fur with black patches, grey around the eyes, small horns, brown collar with bell, pink udder. Hooves, no fingers. A strand of orange noodles hangs from his mouth the whole time. He stands still with a cold, blank face.
- Man in grey T-shirt (kneeling, bowing, begging) = the rooster from image 2: red face and comb, droopy eyelids, orange-rust neck feathers, black chest, dark green tail. Colors exactly as image 2. He cries with eyes squeezed shut under the droopy lids.
- The woman far in the background right = the duckling from image 3: cream fluffy body, black bowl-cut hair. She laughs covering her beak with a wing. Her eyes stay solid black beads, no eye whites, no eyelids, never closed, never blink.
Key actions, keep the exact timing:
- 0.00-0.17s: the rooster raises his pressed wings above his head.
- 0.40-0.60s: deep bow, head to the ground; 0.63-0.80s he lifts up.
- 0.90-2.50s: the rooster crawls forward on his wings and looks up begging.
- From 1.37s to the end: the cow holds out one hoof, palm up, demanding payment.
- About 2.57s: the duckling walks out of frame.
- 2.57-3.53s: close-up, the cow leans with hoof held out; the rooster kneels with wings pressed together, crying louder.
- 3.57s to the end: the rooster bows again, then looks up begging.
Each character keeps the exact spot and screen size of the person it replaces, no zooming in or out. Only one cow, one rooster, one duckling. Soft natural light on the characters. Remove the TikTok logo and username watermark.
```

### E3 làm lại t2 (12 credit), cùng nguồn `5d1ba82a…`
Lệnh giống E3 t1, thêm khóa dáng Bò: "chubby plush toy cow… big round head, round fluffy body… short stubby arms and legs, about 2.7 heads tall. NOT a tall slim body, NOT long legs, NOT a person in a cow costume", và câu cuối đổi thành "stays on the exact spot of the person it replaces and keeps its own body proportions from its reference image".

## Kết quả (tải về, kiểm sha, đã bỏ tiếng Flow; bản có tiếng Flow để trong `tho_co_tieng_flow/`, KHÔNG dùng)

| Đoạn | File chỉ hình | ID video Flow | Thông số | Soát nhanh |
|---|---|---|---|---|
| E1 t1 | `E1_omni_t1_chi_hinh.mp4` | `b9c1e63e-924b-479f-b449-37bc802518ff` | 720×1280, 24 fps, 88 khung, 3,667s | Bò, Gà, Vịt đúng sheet; mắt Vịt hạt cườm; một tô, bay ra góc trên phải; mì thòng mõm Bò. Yếu: cú đá của Gà nhẹ, Gà đứng sau Bò nên không chạm hẳn vào tô; Vịt đá trễ khoảng 0,25s; Bò nhỏ hơn người gốc |
| E2b t1 | `E2b_omni_t1_chi_hinh.mp4` | `15d8da7f-915b-4d56-bc82-6c6ed709d1f7` | 24 fps, 76 khung, 3,167s | Gà khóc há mỏ (có giọt nước mắt), lạy rạp đúng nhịp; Bò đứng im có mì; mắt Vịt hạt cườm; giữ được các cú phóng to. Yếu: Gà quỳ trễ khoảng 0,3s; **Bò to hơn Bò ở E1 khoảng 20%**; cảnh rộng sau cận 2 tới sớm khoảng 2 khung (#4 cắt ở chỗ đổi cảnh của chính E2b) |
| E3 t1 | `E3_omni_t1_chi_hinh.mp4` | `69601be1-f9ef-472e-b972-bd9e5629c04d` | 24 fps, 108 khung, 4,5s | Bố cục, máy, nhịp khớp gốc: Gà lạy, Bò chìa móng từ khoảng 1,4s, Vịt ra khỏi khung. **Lỗi: Bò sai nét (cao gầy, chân dài như người mặc đồ bò); Vịt cười NHẮM MẮT "^ ^"** |
| E3 t2 | `E3_omni_t2_chi_hinh.mp4` | `b78b9e26-5f23-49a2-841e-5b7372c56ff1` | 24 fps, 4,5s | Bò mập kiểu thú bông (má hồng, chibi hơn sheet). **Lỗi: Vịt cười nhắm mắt "^ ^"; Vịt to, đứng gần; từ khoảng 2,5s máy ở cận tới hết (gốc về cảnh rộng ở 3,57s); Gà và Bò to dần** |

- Mọi bản đều có ✦ góc phải dưới (#5 xóa). Logo TikTok đã được Omni xóa.
- Credit: E1 9 + E2b 9 + E3 12 + E3 làm lại 12 = **42 / 60**. Số dư Flow 1.019 → 977 (đã kiểm).
- Bản xem nhanh (nối 3 đoạn, khớp đúng độ dài gốc 10,2s, 30 fps, chỉ tiếng gốc `am_thanh_goc_0-10.200s.wav`), dựng bằng `dung_ban_xem.sh`:
  - `da_chan_omni_v001_E3t1_xem.mp4`, `da_chan_omni_v001_E3t1_so_canh_goc.mp4`
  - `da_chan_omni_v001_E3t2_xem.mp4`, `da_chan_omni_v001_E3t2_so_canh_goc.mp4`
- Còn 18 credit trong trần. Nếu làm lại E3 lần nữa (12 credit): bỏ chữ "laughs", chỉ cho Vịt che mỏ bằng cánh, mắt mở tròn; giữ khóa dáng Bò của t2. Chờ người dùng quyết.

### E3 làm lại t3 (12 credit, người dùng duyệt "Làm lại E3") — ID video `539dfc57-6252-418a-b6c2-baf77a29ea6b`
Lệnh như t2 (khóa dáng Bò), thêm: Vịt "stays small and far away… covers her beak with one wing. Her eyes are always open: round solid black beads with one highlight… no smiling eyes, never closed" (bỏ chữ "laughs"); máy "2.57-3.53s the same zoom-in close-up… 3.57s to the end: back to the same wide shot"; "Nobody walks toward the camera and nobody grows bigger".

- File: `E3_omni_t3_chi_hinh.mp4` (24 fps, 4,5s). Bản xem: `da_chan_omni_v001_E3t3_xem.mp4`, `da_chan_omni_v001_E3t3_so_canh_goc.mp4`.
- Soát: **đạt hơn t1, t2.** Bò mập kiểu thú bông, cỡ gần bằng Bò ở E1; máy rộng, cận 2,57–3,53s rồi về rộng đúng như gốc; mắt Vịt mở tròn hạt cườm suốt (kiểm 13 khung, cách 5 khung một lần); Vịt nhỏ ở xa, che mỏ rồi ra khỏi khung; Bò chìa móng từ khoảng 1s. Yếu: Vịt có thêm má hồng (sheet không có); cuối đoạn Gà nhích lại gần máy, to hơn người gốc một chút; Bò hơi "chibi" hơn sheet.
- **Credit tổng: 54 / 60.** Số dư dự kiến 965.
- Đề xuất bộ dùng: E1 t1 + E2b t1 (cắt tới f170) + E3 t3.

## Soát design system và consistency nhân vật (2026-11-25, sau E3 t3)
Bảng so: `soat_nhan_vat_so_sheet.jpg` (sheet chốt | E1 | E2 | E3 t3). Kết luận: **chưa đạt consistency**.

| Nhân vật | E1 | E2 | E3 t3 |
|---|---|---|---|
| Bò (sheet: mảng xám đen quanh **cả hai** mắt, chỏm lông **đen** giữa sừng, mí nặng sụp, lông kem đốm đen than, tông bụi) | Gần sheet nhất (mảng mắt, chỏm đen, mí nặng); mắt hơi lồi | Mắt mở tròn ngạc nhiên, **mất mí nặng**; chỏm lông trắng | **Mặt khác hẳn**: mảng xám lệch một bên mắt, chỏm trắng, mõm hồng tươi, **thêm mảng nâu trên bụng**, má hồng; dáng chibi |
| Gà (sheet: mào cục, **không tích**, **mỏ kem**, **chân đỏ**) | **Có tích**, mỏ vàng; chân đỏ đúng | Có tích, mỏ vàng, **chân vàng, dài** (sheet chân ngắn khoảng 1/6) | **Mào răng cưa đỏ tươi** (không phải mào cục), có tích, mỏ vàng, chân vàng; mắt khóc kiểu chibi |
| Vịt (sheet: tóc bát xanh đen, mỏ cam, mắt hạt cườm, không má hồng) | Đạt | Đạt | Mắt đạt; **thêm má hồng**, tóc dài thành kiểu bob tới má, có chỏm |

- Màu chung: Omni ra tươi, tương phản cao, đen gần đen tuyền, lông mịn kiểu đồ chơi nỉ (nhất là E3). Design system muốn tông trầm, hơi bụi, đen than, lông xù mờ.
- Lệch quy trình: design system dặn có Vịt thì gắn sheet 6 biểu cảm `Duck_…ebd7d6f6.jpg`. Phiên này cố ý không gắn, vì sheet có ô Vịt nhắm mắt cười; khóa mắt giữ bằng lệnh (E3 t3 đạt).
- Hướng sửa: (1) làm lại cả 3 đoạn với lệnh nhận diện chặt hơn cộng ảnh cắt cận mặt Bò, Gà từ sheet, khoảng 30 credit, vượt trần 60 nên cần người dùng duyệt ngân sách mới; (2) chỉnh màu ở hậu kỳ (0 credit), chỉ gần tông DS hơn, không sửa được dáng và chi tiết.
