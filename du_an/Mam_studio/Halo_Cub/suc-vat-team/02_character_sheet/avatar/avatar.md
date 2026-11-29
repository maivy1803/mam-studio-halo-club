# Avatar nhóm — suc-vat-team (nháp, chưa khóa)

> Phiên #2_character_sheet, 2026-11-21. Người dùng: "Tạo avatar các nhân vật chung trong 1 khung này, nhìn hài hước cợt nhã giống ref".

## Tham chiếu

- `tham_chieu/avatar_ref_01_selfie_bo.webp` (736×1176): ảnh ref người dùng gửi. Đàn bò chụp selfie góc rộng, con trước thè lưỡi giơ chân cầm máy, đeo chuông. Có con đeo kính tim hồng, con đội vòng hoa cúc. Nền đồng cỏ nông trại lúc hoàng hôn: hàng rào gỗ, hoa, đồi, hồ, nhà có hoa.
- Bản đưa lên Flow: JPEG 160×256 (10.759 byte, sha256 `1b0530c5…`), tên `avatar_ref_selfie.jpg`. Thu nhỏ để nạp bằng base64; ref này chỉ dùng cho bố cục và không khí.
- Nhân vật: lineup v1b (`02_character_sheet/lineup/lineup.md`), cùng 5 sheet: Bò v1a, Vịt 4 góc, Mèo v8b, Gà v4a, Chó v8b.

## Thiết lập

- Google Flow, làm tay trong trình duyệt của app. Project `a9396094-f723-4393-a40e-b9786d9273b1`. Nano Banana 2.1, **9:16** (dọc như ref), x2, 0 credit.
- Thứ tự tham chiếu trong ô prompt: ảnh selfie → lineup v1b → Bò → Vịt → Mèo → Gà → Chó.
- Bò đứng trước cầm máy vì con bò trước trong ref đeo chuông giống Bò Bía. Kính tim và vòng hoa chép từ ref; con nào đeo thì để Flow tự chọn.

## Prompt (một dòng)

```
A funny, cheeky group selfie of the five cartoon characters from the character references, recreating the composition, camera angle and mood of the group selfie photo (the first reference image): a wide-angle selfie taken from very close and slightly low, the front character's arm reaching toward the camera at the lower left as if holding the phone, the other four crowding in behind and around it, heads squeezed together and filling the frame. Keep every character exactly like its own reference sheet (the lineup image and the character sheets): same design, proportions, colors, markings, fur and face; do not mix features between characters. The cow with droopy eyelids, short horns and the brass cowbell collar is in front holding the camera, sticking his tongue out at the lens. Behind him: the duckling with the glossy navy-black bowl-cut hair, the ginger tabby kitten, the white chicken with the big red comb, red wattles and smug half-closed eyes, and the tan puppy with big upright ears. Silly cheeky expressions like in the photo: tongues out, a big toothy grin, a smug squint; one of them wears pink heart-shaped sunglasses and two of them wear small daisy flower crowns. Background like the photo: a green farm meadow with a wooden fence and flowers at golden-hour sunset, warm backlight and sun flare, hills, a lake and a flower-covered cottage, soft shallow depth of field. Render in the same stylized 3D feature-animation style with dense fluffy plush fur as the character sheets, not photorealistic animals. Ignore all text, title bars and star marks in the reference images. No text, no watermark, no other characters.
```

## Kết quả (2026-11-21)

2 ảnh 768×1376 (9:16) trên Flow, 0 credit. **Chưa tải về máy, chưa khóa.**

| Bản | Media trên Flow | Ghi chú |
|---|---|---|
| avatar v1a | `84a73c35-db70-4b22-9d63-deb7e1dfd2b5` (ô trên cùng bên trái) | Chó đeo kính tim, thè lưỡi. Bò đội vòng hoa. Mèo cài một bông cúc trên tai. Gà há mỏ cười, **mắt mở to** (mất vẻ lim dim vênh). Vịt há mỏ cười |
| avatar v1b | `88bf8f27-41b8-4e2d-b881-e17458ca608d` (ô thứ hai) | **Đề xuất.** Chó đeo kính tim, thè lưỡi. Bò đội vòng hoa, thè lưỡi to. Mèo đội vòng hoa, cười toe. **Gà mắt lim dim vênh** đúng nét. Vịt há mỏ cười |

Soát (cả hai bản):
- Bố cục như ref: selfie góc rộng, Bò đứng trước, tay vươn về góc trái dưới như cầm máy, thè lưỡi. Bốn con kia chen sau và quanh Bò, đầu chụm kín khung.
- Nét nhận diện:
  - Bò: mắt lờ đờ, sừng, vòng cổ có chuông, lông đen trắng.
  - Vịt: tóc bát xanh đen, mắt hạt cườm, mỏ cam.
  - Mèo: mèo con cam.
  - Gà: trắng, mào và tích đỏ.
  - Chó: vàng cát, tai to.
- Trò cợt nhã chép từ ref: thè lưỡi, cười toe, kính tim hồng, vòng hoa cúc.
- Nền như ref: đồng cỏ nông trại lúc hoàng hôn, hàng rào gỗ, hoa, đồi, hồ, nhà có hoa, nắng ngược, xóa phông nhẹ.
- Chung style 3D lông xù của series, không thành ảnh thú thật. Không chữ.
- Bò không thấy bầu vú (khung cắt ngang bụng). Mèo trong ảnh hơi khác v8b: mặt to, tròn hơn.
- Muốn dùng làm avatar tròn hay vuông: cắt vuông từ ảnh 9:16 (giữ cụm mặt), không cần gen lại.

---

# Avatar v2 (2026-11-21)

Người dùng: "Tạo avt nhóm giống ref ảnh cuối, con mèo khoe nail, con chó nhìn gangster, con bò lè lưỡi, con gà thì mặt ngầu, con vịt thì liếc đám còn lại".

## Tham chiếu

- Bố cục: `tham_chieu/avatar_ref_02_selfie_bo_ban_ngay.webp` (736×981, 3:4). Đàn bò selfie ống kính mắt cá, góc thấp, con trước giơ chân cầm máy. Ban ngày, trời xanh mây trắng, đồng cỏ, nhà kho.
- Biểu cảm, mỗi con một ảnh người dùng gửi:
  - `tham_chieu/v2_bieu_cam_meo_khoe_nail.png`: mèo đen trắng giơ chân che miệng, móng giả hồng dài, mi giả.
  - `tham_chieu/v2_bieu_cam_cho_gangster.png`: chó nheo mắt thè lưỡi, emoji tay 🤘.
  - `tham_chieu/v2_bieu_cam_bo_le_luoi.png`: bò cận ống kính mắt cá, lè lưỡi, mắt tròn.
  - `tham_chieu/v2_bieu_cam_ga_mat_ngau.png`: gà chọi ngầu, ánh lửa.
  - `tham_chieu/v2_bieu_cam_vit_liec.png`: vịt 2D liếc ngang, mí nặng.
- Đưa lên Flow 2 file nhỏ (chép base64 theo khúc 2.500 ký tự; workflow nạp song song, kiểm sha từng khúc):
  - `v2_dai_bieu_cam.jpg`: dải 640×128, 5 ô theo thứ tự mèo, chó, bò, gà, vịt (13.226 byte, sha256 `e0a513b8…`).
  - `v2_selfie_ban_ngay.jpg`: 156×208 (7.808 byte, sha256 `4ab0762b…`).
- Nhân vật: avatar v1b (cùng 5 con, cùng style selfie) và lineup v1b.

## Thiết lập

- Nano Banana 2.1, **3:4** (như ảnh ref cuối), x2, 0 credit.
- Thứ tự tham chiếu: selfie ban ngày → avatar v1b → dải biểu cảm → lineup v1b.

## Prompt (một dòng)

```
A funny, cheeky group selfie of the five cartoon characters, recreating the composition, fisheye wide-angle camera and mood of the cow group selfie photo (the first reference image): taken from very close and slightly low with a wide-angle lens, the front character's arm reaching toward the camera at the lower left as if holding the phone, the other four crowding in behind and around, all heads squeezed together with their faces close to the lens, on a sunny daytime farm with a bright blue sky, big white clouds, green grass, a shed and trees in the distance. Keep every character exactly like the second reference (an earlier group selfie of these same five characters) and the fourth reference (the lineup): same design, proportions, colors, markings, fur and face; do not mix features between characters. Each character copies the expression of its own panel in the expression strip (the third reference, panels from left to right: cat, dog, cow, rooster, duck): the cow with droopy eyelids, short horns and the brass cowbell collar is in front holding the camera and sticks his tongue out at the lens, like the cow panel; the ginger tabby kitten shows off long glossy pink acrylic nails, holding one paw up near its mouth with the nails spread, with long false eyelashes, like the cat panel; the tan puppy looks gangster, squinting with its tongue out and both paws making the rock-on hand sign, like the dog panel; the white chicken with the big red comb and red wattles has a cool, tough, intense stare with narrowed eyes and his head held high, like the rooster panel; the duckling with the glossy navy-black bowl-cut hair gives the others an unimpressed side-eye with heavy half-closed eyelids, like the duck panel. Render in the same stylized 3D feature-animation style with dense fluffy plush fur as the character references, not photorealistic animals and not 2D. Ignore the emoji, UI icons, fire effects and any text in the reference images. No text, no watermark, no other characters.
```

## Kết quả (2026-11-21) — **chưa đạt, người dùng phản đối**

2 ảnh 896×1200 (3:4) trên Flow, 0 credit: v2a `e7e0957b-3434-4d30-85b5-77301fb13457`, v2b `dfcbfe34-4aab-487b-acd5-306abeaffeb3`. Chưa tải về.

Người dùng: "sao lại tự ý thay đổi chất lượng nhân vật". Các chỗ nhân vật bị đổi so với sheet:
- **Vịt:** mắt người có lòng trắng và mí nặng để liếc. Sai khóa mắt hạt cườm (Rau_cau 2.2: không lòng trắng, không mí kiểu người; liếc thì lông tơ phía trên che bớt mắt, đầu và mỏ quay ngang).
- **Mèo:** prompt tự thêm mi giả dài, lấy từ ảnh ref, người dùng không yêu cầu. v2a còn sót vòng hoa từ avatar v1b.
- **Bản cũ:** Mèo và Chó lấy từ avatar v1b và lineup, tức Mèo v8b và Chó v8b. Bản mới nhất ở sub-session là Mèo v10b (có nail) và Chó v9b (mắt thâm, lé trong).
- Phiên #2 đã định sửa riêng Chó ở v2b mà chưa hỏi, đã dừng, chưa gửi lệnh sửa nào.

## Avatar v3 — nền trắng, chữ halo_club (2026-11-21)

Người dùng: "giữ nguyên chất liệu nhân vật trong lineup, render avatar nền trắng, phía trên có chữ halo_club". Chữ để đúng như người dùng gõ: `halo_club` (series tên `Halo_Cub`).

- Nano Banana 2.1, 3:4, x2, 0 credit.
- Tham chiếu theo thứ tự:
  1. lineup v1b
  2. sheet Bò v1a
  3. sheet Vịt 4 góc
  4. sheet Mèo: bản hiện tại trên Flow là v8b đã gắn nail hồng của #2.3; thân, lông và mặt vẫn như v8b
  5. sheet Gà v4a
  6. ảnh selfie ban ngày (bố cục)
  7. dải biểu cảm
- **Không gắn sheet Chó:** cả 4 sheet chó trên Flow đã bị sửa chồng lên v9 (mắt thâm, lé), khác lineup. Nét chó lấy hẳn từ lineup (v8b). Không dùng avatar v1b làm tham chiếu.

Prompt (một dòng):

```
Group avatar of the five cartoon characters exactly as they appear in the lineup (the first reference image): the cow, the duckling with the black bowl-cut hair, the ginger kitten, the white chicken and the tan puppy. Keep every character's design, proportions, colors, markings, fur material and render exactly as in the lineup and in its own sheet (references 2 to 5: cow, duckling, kitten, chicken; the puppy only from the lineup); do not change, add or mix any feature, change only their poses and facial expressions. Composition like the cow group selfie photo (the sixth reference): a close, slightly low wide-angle selfie, the cow in front reaching one arm toward the camera at the lower left as if holding the phone, the other four crowding in behind and around him with their heads close together. Expressions from the expression strip (the seventh reference, panels from left to right: cat, dog, cow, rooster, duck): the cow sticks his tongue out at the lens; the kitten shows off its pink nails, one paw raised near its mouth with the nails spread; the puppy looks gangster, squinting with its tongue out and both front paws making the rock-on hand sign; the chicken has a cool, tough look with narrowed eyes and his head held high; the duckling side-eyes the others with his head and bill turned to the side and the fluffy down above his eyes lowered over them, keeping his tiny solid black bead eyes with no eye whites and no human eyelids. Do not add eyelashes, accessories or anything else to any character. Plain pure white background, soft even studio lighting, soft shadows. At the top center, the text "halo_club" in bold black lowercase letters. No other text, no watermark, no props, no other characters.
```

Kết quả: 2 ảnh 896×1200 trên Flow. **Chưa tải về, chưa khóa.**

| Bản | Media trên Flow | Soát |
|---|---|---|
| v3a | `0089ad56-2f99-44a6-957c-a684633d9d98` | ✗ Vịt vẫn mắt người có lòng trắng và mí (sai khóa). Các con khác đạt |
| v3b | `0292399a-5fdc-4c3c-98d4-c9c988533943` | Phiên #2 từng đề xuất, ghi "đạt". **Sau đó người dùng báo mắt Vịt sai concept** (xem v4), nên không dùng |

Soát chi tiết v3b:
- Vịt: mắt hạt cườm đen bóng, liếc ngang.
- Bò: mí lờ đờ, sừng, chuông, lè lưỡi; tay vươn ra góc trái dưới như cầm máy.
- Mèo: giơ tay khoe nail hồng gần miệng, không mi giả, nét như v8b.
- Chó: nheo mắt, thè lưỡi, hai tay 🤘, nét như lineup.
- Gà: nheo mắt ngầu, ngẩng đầu.
- Nền trắng; chữ `halo_club` đen đậm, chữ thường, giữa phía trên.

## Avatar v3b — đổi font chữ (2026-11-21)

Người dùng gửi ảnh chữ 3D kiểu đồ chơi: "Lấy font chữ này cho chữ halo club. bỏ dấu gạch chân này đi".

- Tham chiếu font: `tham_chieu/v3_font_ref_chu_3d.png`. Đưa lên Flow bản 208×208 `v3_font_ref.jpg` (8.255 byte, sha256 `890c8506…`), nạp base64 bằng workflow.
- Làm bằng **sửa ảnh** trên v3b (0 credit), chỉ đổi vùng chữ, không gen lại nên nhân vật giữ nguyên. Bản v3b gốc (chữ `halo_club`) vẫn còn trên Flow.

| Lượt | Media trên Flow | Kết quả |
|---|---|---|
| sửa 1 | `85e51013-8e54-4510-a8f1-341c5b4f689e` | `halo club` có dấu cách, chữ 3D bóng đúng màu kem, tím, xanh chuối, nhưng nét mảnh và nhỏ hơn mẫu |
| sửa 2 | `166bd8eb-755c-47a9-b91a-8b46757dd7fb` | Chữ béo, phồng như mẫu nhưng **mất dấu cách** (`haloclub`) |
| sửa 3 | `808db70d-0b8d-4511-9d7e-163f2b3bfb08` | **Đề xuất.** Chữ béo, phồng, bóng như mẫu; có khoảng cách `halo club`; không gạch dưới |

Còn lưu ý ở bản sửa 3:
- Các chữ `hal` màu kem trên nền trắng nên hơi chìm.
- Khoảng cách giữa hai chữ hẹp.
- Có dấu ✦ Gemini nhỏ trên ngực Vịt, đã có từ bản v3b.

Nhân vật không đổi so với v3b. Chưa tải về, chưa khóa.

## Avatar v4 (2026-11-21)

Người dùng: "Mắt con vịt bị sai concept. Cho vị trí con bò vào giữa, các nhân vật khác dàn trải đều khung hình. Cho biểu cảm của các nhân vật over hơn. Đổi font chữ, chất liệu như ref, màu đen". Kèm 3 ảnh:
- `tham_chieu/v4_ref_meo_selfie_bieu_cam.png`: đàn mèo selfie, biểu cảm lố.
- `tham_chieu/v4_font_ref_chu_long_xu.png`: chữ ABC lông xù.
- `tham_chieu/v4_loi_mat_vit_sai.png`: ảnh cắt mắt Vịt bị sai ở v3b.

**Mắt Vịt:** v3b vẽ mắt có mí và viền sáng, sai concept khóa (hạt cườm đen bóng, một chấm sáng, không lòng trắng, không mí). Để Flow chép đúng, cắt ô "liếc" trong sheet biểu cảm Vịt đã khóa (`2.2_Vit_lon/tham_chieu/Duck_character_turnaround_sheet_ebd7d6f6.jpg`, ô trên trái) thành `tham_chieu/v4_vit_liec_concept_cat_tu_sheet_khoa.jpg`.

Đưa lên Flow 3 file nhỏ (base64 theo khúc, nạp bằng workflow):
- `v4_meo_selfie.jpg`: 160×190
- `v4_font_long_xu.jpg`: 220×112
- `v4_vit_liec_concept.jpg`: 160×201

Thiết lập:
- Nano Banana 2.1, 3:4, x2, 0 credit.
- 9 tham chiếu theo thứ tự:
  1. lineup v1b
  2. sheet Bò v1a
  3. sheet Vịt 4 góc bản đủ cỡ (`style_vit_lon_4_goc.jpg`, 1376×768)
  4. ô Vịt liếc cắt từ sheet biểu cảm khóa
  5. sheet Mèo (v8b có nail)
  6. sheet Gà v4a
  7. ảnh mèo selfie
  8. dải biểu cảm
  9. chữ lông xù
- Chó lấy từ lineup.

Prompt (một dòng):

```
Group avatar of the five cartoon characters exactly as they appear in the lineup (the first reference image). Keep each character's design, proportions, colors, markings, fur material and render exactly as in the lineup and in its own references (cow: 2nd reference; duckling: 3rd and 4th references; kitten: 5th reference; chicken: 6th reference; puppy: only from the lineup). Do not change, add or mix any feature; change only poses and facial expressions. The duckling's eyes must stay exactly like in the 3rd and 4th references: tiny solid black glossy bead eyes with one small white highlight, no eye whites, no irises, no pupils, no eyelids, no eyebrows, nothing drawn around the eyes. Composition: a close, wide-angle group selfie with the lively mood of the cat group selfie photo (the 7th reference), with the cow exactly in the center of the frame and the other four characters spread evenly across the frame around him, two on his left and two on his right, every face fully visible and none cut off. Over-the-top, exaggerated, cheeky expressions, much stronger than in the expression strip (the 8th reference, panels from left to right: cat, dog, cow, rooster, duck): the cow, keeping his heavy droopy eyelids, sticks his tongue far out at the lens with a goofy face; the kitten proudly shows off her long pink nails with one paw raised beside her face and a big smug grin, with no eyelashes added; the puppy goes full gangster with a heavy squint, tongue out and both front paws thrust forward in the rock-on hand sign; the chicken gives a very intense, tough, cool stare with narrowed eyes, head held high and chest puffed out; the duckling turns his head and bill sharply to the side and glares at the others exactly like in the 4th reference. Plain pure white background, soft even studio lighting, soft shadows. At the top center, the words "halo club" (lowercase, two words with a clear space, no underscore) made of fluffy black fur exactly like the furry letters in the 9th reference: chunky, puffy, rounded letters covered in soft dense black fur. No other text, no watermark, no props, no other characters.
```

Kết quả: Flow chỉ trả **1 ảnh** (`45b1a339-5e1c-4f9b-90cf-700f04dbffd0`, 896×1200; ô thứ hai kẹt 99% rồi không ra). Chưa tải về, chưa khóa.

Soát:
- Chữ `halo club` đen, lông xù như mẫu, có khoảng cách, không gạch dưới.
- Bố cục: Bò ở giữa. Mèo (trên) và Vịt (dưới) bên trái, Gà (trên) và Chó (dưới) bên phải.
- Mắt Vịt: hạt cườm sẫm, có lông tơ nhíu che phía trên, giống ô "khó chịu/liếc" trong sheet biểu cảm khóa; không lòng trắng.
- Biểu cảm từng con:
  - Bò: thè lưỡi dài, mí lờ đờ, chuông.
  - Chó: nheo tịt mắt, thè lưỡi, hai tay 🤘.
  - Gà: nheo mắt vênh, ngẩng đầu.
  - Vịt: cau có. Mặt quay gần chính diện, chưa quay ngang hẳn.
  - Mèo: giơ tay khoe nail hồng nhưng mặt còn hiền, chưa lố.
- Mèo sát mép trái khung. Có dấu ✦ Gemini nhỏ góc dưới phải (trên người Chó).

Bài học: avatar và lineup chỉ đổi biểu cảm, tư thế, khung. Nét nhân vật phải lấy đúng sheet mới nhất của từng sub-session và đúng các khóa; không thêm chi tiết từ ảnh ref ngoài thứ người dùng gọi tên.

## Avatar v4 thay nhân vật đã chốt (2026-11-22)

Người dùng: "Bây giờ thay thế các nhân vật trong line up vừa tạo vào avatar avatar_v4_ban_sao". Ảnh gốc: `avatar_v4_ban_sao.jpg` trên Flow (media `ecca425e-1ef0-4b37-9477-c1fc7eaad8f6`, 896×1200, 3:4).

- Giữ nguyên bố cục, chữ `halo club`, nền trắng, vị trí, tư thế, biểu cảm. Bò và Vịt giữ như ảnh gốc, vì đã đúng sheet chốt.
- Thay 3 con bằng bản chốt trong lineup v2: Mèo → Mèo Cam Sành v1a, Gà trắng → Gà trống đỏ đen CHOT, Chó cũ → Chó Phú Quốc PQ v1.
- Flow project `a9396094…`, Nano Banana 2.1, 3:4, x2, 0 credit. Tham chiếu tự tải lên: 5 sheet chốt `chot_*`, ảnh cắt `cho_pq_mat_can.jpg`, `cho_pq_chinh_dien.jpg`, `meo_cam_sanh_chinh_dien.jpg` (cắt từ sheet chốt).

Các lượt:

| Lượt | Đầu vào | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | avatar gốc + sheet Mèo, Gà, Chó | `160156f8…`, `8149f00c…` | Mèo, Gà đã thay; **Chó vẫn là con cũ**. Mèo còn nail hồng: **sai**, người dùng: "Con mèo của tao chốt có nail đéo đâu" |
| 2 | `8149f00c` + 2 ảnh cắt Chó PQ | `e190de5d…` (Chó đúng PQ), `d79560a7…` (tai Chó ngắn, kém hơn) | Chỉ thay Chó |
| 3 | `e190de5d` + ảnh cắt Mèo chính diện + avatar gốc (mặt gà) + sheet Gà | `ef0e339d…` (Mèo quay về mèo con cũ: **hỏng**), **`11041b35-99aa-403b-b046-ed2dd0d57cce` (đề xuất)** | Bỏ nail Mèo; Gà cười đểu như con gà trong ảnh gốc (người dùng: "Cho con gà của tao cười như ref") |

Prompt lượt 3 (một dòng):

```
Recreate the first image exactly: the same 3:4 group selfie composition, the same white background, the same black fuzzy "halo club" text, and the same cow, duckling and dog unchanged in the same places, poses and expressions. Make only two changes. (1) The ginger tabby cat on the left: it has NO nails at all. Its raised paw is a plain round fluffy ginger striped paw exactly like the paws of the cat in the second reference, with no nail polish, no fingernails, no claws and nothing pink on the paw. Keep the cat's design, place, raised-paw pose and smug face. (2) The red-and-black rooster at the top right: give it the same smug grin as the white chicken in the third reference, with half-closed confident eyes and the beak curled up into a cheeky closed-mouth smile, while keeping the rooster's own design from the fourth reference exactly: red skin face, lumpy red comb, no wattle, cream beak, orange neck mane, black chest, maroon shoulders, orange wings and dark teal-green tail feathers. Do not copy anything else from the third reference. Same stylized 3D plush render and lighting as the first image. Ignore the small star marks. No other changes, no extra text, no extra characters, no props.
```

Chưa tải về, chưa khóa.

## Outro 3 giây từ avatar 11041b35 (2026-11-22)

Người dùng: "Tạo outtro khoảng 2-3giây cho avatar này".

- Video trên Flow chỉ có khung 16:9 hoặc 9:16. Avatar là 3:4, đưa thẳng vào 9:16 sẽ bị cắt hai bên (mất nửa mặt Mèo, tay Chó). Nên làm trước bản 9:16 bằng Nano Banana (0 credit): giữ nguyên ảnh, neo đáy, chỉ nới nền trắng phía trên.
  - `01247113-0dde-4edf-8cca-6005681c14b0` (768×1376): **dùng làm khung đầu**; nền liền, nhân vật và chữ giữ nguyên.
  - `28bddc16…`: có vệt nối giữa nền cũ và nền mới, không dùng.
- Video: chế độ Frames, khung đầu `01247113`, Omni 1.2 Flash, 720p, 3 giây, 9:16, x2, **18 credit**.

Prompt video (một dòng):

```
A 3-second outro end card, static locked camera, starting exactly from this frame. The five characters keep exactly the same designs, places, poses and expressions as in the frame and only add small lively selfie motion through the whole clip: the cow wiggles its stuck-out tongue and slowly blinks its droopy eyelids; the dog bobs its two raised paws in the same hand signs with its eyes squinted and tongue out; the cat gives a small wave with its raised plain paw, which has no nails; the rooster gives a slow smug nod while keeping its smug grin; the duckling keeps glaring sideways and turns its head a little. The black fuzzy "halo club" text stays perfectly still, sharp and unchanged. Plain pure white background. No camera cut, no zoom, no new characters, no new objects, no new text, no changes to any character design. End on the group holding the same pose.
```

Kết quả, 2 clip 720×1280 trên Flow, chưa tải về:

| Clip | Media | Độ dài |
|---|---|---|
| outro A | `c22c2986-86de-4522-a8c1-48a5825881c0` | 3,02 s |
| outro B | `59cd8c76-4422-4ab4-a1dc-0411d45e9366` | 2,97 s |

Xem nhanh (giây 1,5 và cuối clip): chữ đứng yên, nét 5 con giữ đúng bản chốt, Mèo không nail, Gà vẫn cười đểu. Ở cả hai clip, Chó mở mắt ra cười chứ không nheo suốt như ảnh.

## Avatar nhóm 7 con, chữ HALO CLUB pastel, 16:9 và 9:16 (2026-11-23)

Người dùng: "Tạo 2 ảnh 9:16 và 16:9 avt group có tất cả 6 con đã chốt ở subsession", kèm ảnh ref avatar có chữ `HALO CLUB` lông xù pastel (lưu trên Flow: `ref_avatar_halo_club_pastel.jpg`).

- 6 sub-session #2.1–#2.6. #2.6 có 2 con heo, nên ảnh có **7 con**: Bò, Vịt, Mèo, Gà, Chó, Heo đen trắng, Heo hồng.
- Mèo dùng **bản chốt mới 2026-11-23** của #2.3 (`meo_character_sheet_2026-11-23_raw.jpg`), không dùng Mèo Cam Sành v1a.
- Tham chiếu theo thứ tự: 1 avatar ref, 2 `chot_1_bo_bia`, 3 `chot_2_vit_lon`, 4 `chot_3_meo_2026-11-23`, 5 `chot_4_ga`, 6 `chot_5_cho_pq`, 7 `chot_6a_heo_den_trang`, 8 `chot_6b_heo_hong`.
- Nano Banana 2.1, x2, 0 credit. 5 con cũ giữ biểu cảm như ảnh ref. 2 con heo giữ mặt như sheet của chúng (người dùng chưa giao biểu cảm).
- Chữ: `HALO CLUB` lông xù pastel, đúng màu từng chữ như ref: H hồng, A vàng, L xanh lá, O tím, C xanh dương, L hồng, U vàng, B xanh lá.

Bố cục:
- 16:9, từ trái sang phải: Mèo, Vịt, Heo đen trắng, Bò (giữa), Heo hồng, Chó, Gà.
- 9:16: chữ trên cùng, Bò giữa; quanh đầu Bò là Mèo, Heo đen trắng, Heo hồng, Gà; phía trước là Vịt (trái) và Chó (phải).

Kết quả 16:9 (1376×768, chưa tải về):

| Bản | Media | Ghi chú |
|---|---|---|
| 16:9 A | `fca27d65-61fd-49c1-a57f-2e0ada0dfb72` | Chữ to; mắt Mèo hơi ngả hổ phách |
| 16:9 B | `b6e2ae9c-a887-47ad-a0e9-2ddae2fa2f3d` | **Đề xuất**: mắt Mèo xanh vàng đúng sheet mới; chữ nhỏ hơn; Heo hồng cười hé miệng |

Kết quả 9:16 (768×1376, chưa tải về; lượt gửi đầu không ăn nên gửi lại):

| Bản | Media | Ghi chú |
|---|---|---|
| 9:16 A | `6c640bb7-1cab-40f4-a391-5f558598067f` | **Đề xuất**: đủ 7 mặt, không con nào bị cắt; Mèo giơ tay trơn |
| 9:16 B | `47af1130-c527-48f7-a2c6-8bf353288b56` | Mèo sát mép trái, bị cắt một phần; Heo đen trắng nhỏ |

Prompt (một dòng; bản 9:16 chỉ khác câu mở đầu "Tall 9:16 vertical…" và phần bố cục như mục Bố cục ở trên):

```
Wide 16:9 group selfie avatar of seven cartoon characters. Base it on the first reference image: the same plain pure white background, the same soft studio lighting, the same cheeky close-up selfie mood, and the same "HALO CLUB" title at the top center made of chunky puffy pastel fur letters with exactly the same letter colors in the same order as the first reference: pink H, yellow A, green L, purple O, blue C, pink L, yellow U, green B. Every character must look exactly like its own locked reference sheet; copy its design, body shape, colors, markings, fur and face; do not change, add or mix any feature: the cow (2nd reference), the cream duckling with the dark navy bowl-cut hair (3rd), the orange tabby cat with the white chest and yellow-green eyes (4th), the red-and-black rooster (5th), the ginger dog (6th), the black-and-white pig with the black head and black rump (7th), the pink pig (8th). Keep the expressions and poses from the first reference for the five characters that are in it: the cow sticks his tongue out with his droopy eyelids and wears his collar with the bell; the cat raises one plain paw with no nails; the duckling glares sideways exactly like in the first reference; the rooster wears its smug grin; the dog squints with its tongue out and makes rock-on hand signs with both paws. Add the two pigs into the group with the faces from their own sheets. Layout across the wide frame, left to right: cat, duckling, black-and-white pig, the cow in the exact center, pink pig, dog, rooster; all seven faces fully visible, none cut off, packed close together like a selfie. No other text, no props, no other characters.
```

## Outro ~2 giây từ avatar 7 con 16:9 (2026-11-23)

Người dùng: "Bây giờ làm khoảng 2giây animation outro ảnh đang mở, không thêm tiếng, consistency các nhân vật". Ảnh đang mở: avatar 7 con **16:9 `b6e2ae9c`**.

- Video: chế độ Frames, khung đầu `b6e2ae9c`, Omni 1.2 Flash, 720p, 16:9, x2, **18 credit**.
- Độ dài: Flow cho ngắn nhất **3 giây**, không chọn được 2 giây.
- Tiếng: trên Flow không có nút tắt tiếng. Prompt đã ghi "video im lặng", nhưng chưa kiểm tra được clip có rãnh âm thanh hay không.

Prompt (một dòng):

```
A very short outro end card, about 2 seconds of motion, static locked camera, starting exactly from this frame. Completely silent video: no music, no sound effects, no voices, no audio at all. All seven characters keep exactly the same designs, colors, fur, faces, places, sizes, poses and expressions as in the frame for the whole clip, with only small lively selfie motion: the cow wiggles his stuck-out tongue and slowly blinks his droopy eyelids; the dog bobs its two raised paws in the same hand signs with its eyes squinted and tongue out; the cat gives a small wave with its raised plain paw, which has no nails; the rooster gives a slow smug nod while keeping its smug grin; the duckling keeps glaring sideways; the two pigs blink and bob their heads slightly. The pastel fuzzy "HALO CLUB" letters stay perfectly still, sharp and unchanged. Plain pure white background. No camera cut, no zoom, no new characters, no new objects, no new text, no changes to any character design. End on the group holding the same pose.
```

Kết quả, 2 clip 3 giây trên Flow, chưa tải về:

| Clip | Trang sửa trên Flow | Ghi chú |
|---|---|---|
| outro A | `edit/a9821135-62c8-4711-903e-d3cb98aeba4c` | Tên "Animated animal characters holdi…" |
| outro B | `edit/f63bf761-49c0-4af0-b2a0-2c98847e19fa` | |

Xem nhanh: 7 con giữ đúng nét, chữ đứng yên, Mèo tay trơn. Ở cả hai clip, Chó mở mắt ra cười giữa clip chứ không nheo suốt như ảnh.

## Sửa mắt Vịt + tay Mèo, outro có nhạc (2026-11-23)

Người dùng xem outro 16:9: "mắt vịt bị sai rồi, ghi nhớ không thay đổi mắt vịt. Cho tay con mèo lật ra phía trước luôn. => thêm nhạc outtro". Kèm 2 ảnh cắt: mắt Vịt lòng trắng có mí (sai), tay Mèo lật lòng bàn tay ra trước thấy đệm hồng (đúng ý).

Đã ghi vào memory: không bao giờ đổi mắt Vịt, kể cả trong video.

**Lượt 1, sửa ảnh** (Nano Banana 2.1, 16:9, x2, 0 credit):
- Tham chiếu:
  - `b6e2ae9c` (avatar gốc);
  - `vit_mat_chot_can.jpg` (cắt ô cận mặt từ sheet Vịt chốt v1a);
  - `chot_2_vit_lon`;
  - `meo_tay_lat_truoc_ref.jpg` (ảnh tay Mèo người dùng gửi);
  - `chot_3_meo_2026-11-23`.
- Chỉ đổi 2 chỗ: mắt Vịt thành hạt cườm đúng sheet; tay Mèo lật lòng bàn tay ra trước, đệm hồng, không móng.
- Kết quả:
  - `56ae3855-1354-46d9-ab55-29df9542437d`: **dùng làm khung đầu**. Mắt Vịt hạt cườm đen, tay Mèo đúng.
  - `57defb9f-9934-45b5-b0da-260e5a1ed394`: cũng đạt, tay Mèo kém rõ hơn.

**Lượt 2, outro có nhạc**:
- Khung đầu `56ae3855`, Frames, Omni 1.2 Flash, 720p, 16:9, 3 giây, x2, 18 credit.
- Prompt: tiếng chỉ có một đoạn nhạc outro vui (không giọng, không tiếng con vật, không hiệu ứng). Mắt Vịt giữ nguyên suốt clip (không chớp, không nheo). Tay Mèo giữ lòng bàn tay hướng ra trước suốt clip.

Kết quả outro có nhạc, 2 clip 3 giây trên Flow, chưa tải về:

| Clip | Trang sửa trên Flow | Soát mắt Vịt |
|---|---|---|
| nhạc A | `edit/5f512712-7f5f-4f23-8e65-162d7dab51fd` | **Trượt**: khoảng giây 1 Vịt nhắm mắt; giây 2 trở lại mắt hạt cườm |
| nhạc B | `edit/5c9ded17-55dc-4286-9196-80800553b4c1` | **Trượt**: khoảng giây 1 Vịt chớp mắt (lấy mẫu mặt Vịt suốt clip, khung 7–8 nhắm); các khung khác đúng hạt cườm |

- Tay Mèo giữ lòng bàn tay ra trước.
- Nhạc: chưa nghe được, người dùng tự nghe trên Flow.
- Hướng sửa đề xuất: gen lại, cho Vịt đứng yên hoàn toàn như ảnh tĩnh, khung cuối cũng là `56ae3855` (thêm 18 credit).

## Outro 9:16 có nhạc (2026-11-23)

Người dùng: "Bây giờ làm thêm 1 cái outtro cho khung 9:16".

- Ảnh 9:16 đề xuất `6c640bb7` cũng có mắt Vịt kiểu liếc có mí và tay Mèo quay mu bàn tay ra trước. Sửa như bản 16:9 (Nano Banana 9:16, x2, 0 credit). Tham chiếu: `6c640bb7`, `vit_mat_chot_can.jpg`, `chot_2_vit_lon`, `meo_tay_lat_truoc_ref.jpg`, `chot_3_meo_2026-11-23`.
  - `8d6a17f6-8604-424c-b73f-a48fbe5872b1`: **dùng**. Mắt Vịt hạt cườm, tay Mèo lật đệm hồng ra trước.
  - `907c320c-137e-4aa6-985b-23e23a236671`: bản còn lại, chưa xem kỹ.
- Video: Frames, **khung đầu và khung cuối đều là `8d6a17f6`**, Omni 1.2 Flash, 720p, 9:16, 3 giây, x2, 18 credit.
- Prompt đặt khóa Vịt lên đầu: Vịt đứng yên hoàn toàn như ảnh tĩnh, mắt không chớp, không nhắm, không nheo. Tiếng chỉ có một đoạn nhạc outro.

Kết quả outro 9:16, 2 clip 3 giây trên Flow, chưa tải về:

| Clip | Trang sửa trên Flow | Soát |
|---|---|---|
| 9:16 A | `edit/9d0616c7-26eb-4e71-ad1c-e71b3b9728f9` (tên "Animated cartoon c…") | **Đạt mắt Vịt**: lấy mẫu 24 khung suốt clip, Vịt đứng yên, mắt hạt cườm, không chớp lần nào. 6 khung toàn cảnh: nhân vật đúng nét, chữ đứng yên, Gà gật nhẹ |
| 9:16 B | ô cạnh 9:16 A trên lưới | Chưa soát (người dùng đang mở xem clip) |

Bài học: cho Vịt "đứng yên hoàn toàn như ảnh tĩnh", đặt khóa này lên đầu prompt, và để khung đầu và khung cuối cùng một ảnh. Làm vậy thì Vịt không chớp mắt. Hai lượt 16:9 trước không làm vậy nên Vịt đều chớp.

### Render lại outro 9:16, Vịt cử động (2026-11-23)

Người dùng phản đối bản `9d0616c7`: "ai mượn kêu con vịt đứng yên" và dặn "sau này render 1 bản thôi". Đã ghi cả hai điều vào memory.

- Render lại **1 bản (x1), 9 credit**. Khung đầu và khung cuối là `8d6a17f6`, Omni 1.2 Flash, 720p, 9:16, 3 giây.
- Prompt: Vịt nhún, lắc đầu nhẹ như các con khác. Chỉ khóa mắt: hạt cườm, không chớp, không nhắm, không nheo. Tiếng chỉ có nhạc outro.
- Kết quả: **`edit/a41c85f6-2cb1-4b23-b567-3bdabbf24d3e`**, đạt.
  - Lấy mẫu mặt Vịt 23 khung suốt clip: Vịt nghiêng, lắc đầu, mắt luôn hạt cườm, không chớp.
  - 6 khung toàn cảnh: 7 con đúng nét, chữ đứng yên.
  - Nhạc chưa nghe được.
  - Chưa tải về.

### Render lại lần 2, outro 9:16, bỏ khung cuối (2026-11-23)

Người dùng báo `a41c85f6` đứng im từ giây 2 tới giây 3. Nguyên nhân: đặt khung cuối trùng khung đầu, model về tư thế cuối sớm rồi đứng yên. Đã ghi vào memory.

- Render 1 bản, 9 credit. **Chỉ đặt khung đầu** `8d6a17f6`.
- Prompt thêm: chuyển động liên tục tới khung cuối, không chậm lại, không đứng im ở cuối. Vịt cử động, khóa mắt.
- Kết quả **`edit/12f0e239-2767-4c92-9254-fcee14eb4cbe`**:
  - Chuyển động: có tới cuối clip. Lấy mẫu toàn khung theo đồng hồ player, độ khác giữa các khung giữ khoảng 19–24 cả đoạn 2,0–2,9 giây.
  - **Mắt Vịt: trượt.** Lấy mẫu 24 khung thì Vịt chớp mắt 2 lần (khung 4–6 và 13–14, khoảng giây 0,6 và 1,9).
