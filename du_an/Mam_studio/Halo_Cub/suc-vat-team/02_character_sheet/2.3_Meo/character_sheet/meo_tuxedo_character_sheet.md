# Character sheet — Mèo tuxedo (nháp, chưa khóa, chưa có tên)

> Ngày 2026-11-21. Phiên lớn **Team-suc-vat**, phiên con **#2_character_sheet**, sub-session **#2.3_Meo**.
> Yêu cầu người dùng: "Tạo nhân vật mèo có style giống con bò". Sau v1: "body và làm mặt mèo giống y chang ảnh 1 và 2" (ảnh 1 = thân, ảnh 2 = mặt).
> Thư mục: `Halo_Cub/suc-vat-team/02_character_sheet/2.3_Meo/` (sub-session #2.3; người dùng chọn `suc-vat-team` và chia mỗi nhân vật một sub-session, 2026-11-21).

## Thiết lập

- Google Flow, **làm tay trong trình duyệt của app** (người dùng yêu cầu bỏ MCP google-flow và flow-studio, 2026-11-21). Tạo ảnh, Nano Banana 2.1, Thinking High, 16:9, x2, Flow báo 0 credit.
- Tài khoản Flow đăng nhập trong trình duyệt của app, **khác tài khoản MCP cũ** (project của sheet Bò `ce0c8123…` không mở được).
- Project mới `a9396094-f723-4393-a40e-b9786d9273b1` (tên "Nov 21 - 10:40"), Agent mode tắt.
- Trình duyệt trong app không chọn được file từ máy, Ctrl+V ảnh cũng không được: người dùng tự bấm "Upload media".

## v1 — 2026-11-21 (đã thay bằng v2, không tải về)

Tham chiếu theo thứ tự: (1) ảnh mèo chụp màn hình cắt sát mặt ("Screenshot 2026-11-21 103336.png", gần giống `../tham_chieu/meo_ref_01_anh_that.png`), (2) sheet Bò Bía **bản có nhãn** `bo_bia_character_sheet_v1a.jpg`.

Prompt v1 = prompt ở bản ghi trước của file này (thân bầu như Bò, mắt hổ phách đồng tử nhỏ), thêm câu: "Ignore the dark title bar and all text labels of the second reference image; take only its style and its three-panel layout."

Kết quả: 2 ảnh 1376×768. Đúng style Bò và đúng mèo tuxedo, nhưng:
- Miệng há tròn như đang sốc (ảnh gốc: miệng ngậm, cằm đen). Đồng tử nhỏ (ảnh gốc: đồng tử to, viền hổ phách mỏng).
- Thân tròn như quả bóng, khác ảnh thân người dùng gửi sau đó.
- Bản 1: ô chân dung cắt sát mép phải, có dấu ✦ của Gemini. Bản 2: ô chân dung có mép trái thẳng như ảnh dán, mép phải bị cắt.

## v2 — 2026-11-21

Tham chiếu theo thứ tự:
1. `../tham_chieu/meo_ref_02_than.png` (540×720): **thân** — mèo con tuxedo ngồi trên trụ cào.
2. `../tham_chieu/meo_ref_03_mat.png` (225×225): **mặt** — mèo tuxedo nhìn trừng.
3. `bo_bia_character_sheet_v1a.jpg` (bản có nhãn, đã có trong project): **style và bố cục**.

Prompt (một dòng):

```
Character model sheet of a cat character, stylized 3D feature-animation render in exactly the same style as the cow character sheet in the third reference image: same dense fluffy plush fur rendering, same soft even studio lighting, same seamless off-white background, same three-panel layout, the character standing upright on two hind legs like a person. Ignore the dark title bar and all text labels of the third reference image, and do not copy the cow itself. FACE, identical in every view: exactly the face of the cat in the second reference image: black head; a narrow white blaze starting on the forehead, running down between the eyes and widening into a puffy white muzzle; small pink nose; mouth closed, with black fur on the chin right under the white muzzle (not an open mouth); long white whiskers; big round wide-open eyes, each a large dark pupil inside a thin amber-yellow ring with one small white highlight, staring straight ahead. BODY, identical in every view: exactly the body shape, proportions and markings of the cat in the first reference image: slim young cat build, black shoulders, back, legs and tail; a white bib running from the chin down the chest and belly; white front paws; white hind feet; tall upright black ears with pale pink insides and white ear tufts. LAYOUT: three panels side by side, evenly spaced, nothing cut off at the image edges: (1) left: full body, front view, standing upright on two hind legs, arms relaxed at the sides, mouth closed, wide-eyed stare, looking at the camera; (2) middle: full body, back view, same size and pose, showing the black back, the tail and the back of the ears; (3) right: portrait, head and shoulders close-up, front view, same face, looking at the camera, fully inside the frame. The two full-body views are the same size with their feet on the same ground line and soft contact shadows. No text, no labels, no numbers, no borders, no other characters, no collar, no bell, no horns, no udder.
```

Ghi chú prompt:
- Từ Bò: chỉ còn chất render, lông, ánh sáng, nền, bố cục 3 ô và dáng đứng 2 chân. **Bỏ "thân bầu như Bò"** vì người dùng muốn thân giống ảnh 1.
- Mặt theo ảnh 2: miệng ngậm, cằm đen, đồng tử to trong viền hổ phách mỏng.
- Thân theo ảnh 1: dáng mèo con thon, yếm trắng từ cằm xuống bụng, bàn chân trước và sau trắng, tai to dựng.

### Tải ảnh tham chiếu lên Flow (không cần người dùng)

Trình duyệt trong app không cho chọn file, Ctrl+V, đọc clipboard hay gọi server localhost. Cách đã chạy được:
- Đổi 2 ảnh sang JPEG nhỏ (thân 432×576 q85 = 43.899 byte; mặt 225×225 q90 = 7.430 byte).
- Nạp base64 vào trang bằng `javascript_tool`, kiểm sha256 từng khúc và cả file. Có 1 ký tự chép sai, tìm bằng băm từng đoạn rồi vá.
- Dựng `File`, thả vào lưới media bằng DragEvent `dragenter/dragover/drop`.

Hướng dẫn chi tiết cho phiên khác: `C:\Users\PC\AppData\Roaming\Claude-Work\side-session-notes\local_78068ed1-d5a0-4324-a72f-388ff9d471aa\flow_tu_tai_anh_len_bang_base64.md`.

### Kết quả

2 ảnh 1376×768, media `b6af7bbc-20e3-4c3a-a4cd-7ea0af54870c` (v2a) và `f1d31f26-52fd-469d-8a0e-6cefd276a5e4` (v2b).

Soát:
- Thân đúng ảnh 1: dáng mèo con thon, yếm trắng cằm→bụng, bàn chân trước/sau trắng, tai to dựng hồng bên trong.
- Mặt: vệt trắng, mũi hồng, ria trắng, đồng tử to viền hổ phách, cằm đen.
- Style Bò: lông xù 3D, nền trắng ngà, 3 ô, đứng 2 chân; không chữ, không vòng cổ/chuông/sừng/bầu vú.
- Lệch: ô chân dung cắt sát mép phải (sheet Bò cũng vậy); dấu ✦ Gemini trên ngực ô chân dung; v2a mảng cằm đen nhìn hơi giống miệng há.
- Khác nhau: v2a đuôi thẳng thòng; v2b đuôi dài cong.

## v3 — sửa mũi (2026-11-21)

Người dùng gửi ảnh cắt vùng mũi của ảnh mặt: "làm cái chỗ mũi này cho giống với đặc trưng nhất của con mèo".

Cách làm: chức năng sửa ảnh của Flow (Nano Banana 2.1, khung gốc, 0 credit) trên từng bản v2, gắn `meo_ref_03_mat.jpg` làm tham chiếu, chỉ đổi vùng mũi và mõm. Bản sửa chồng lên cùng media id (phiên bản mới).

Yêu cầu sửa (v3a; v3b giống, câu cằm đổi thành "Mouth fully closed with no visible mouth opening; the chin under the white muzzle is covered in black fur."):

```
Edit only the nose and muzzle area of the cat in the front view and the portrait so it matches the cat in the reference image exactly; this is the cat's most recognizable feature. The white blaze starts as a narrow stripe at the top of the forehead, then widens as it runs down between the eyes until it covers the whole broad nose bridge, and flares into a large, puffy, rounded white muzzle with big plump white whisker pads. The nose is a large, soft, peach-pink rounded triangle sitting low at the bottom of the white bridge, right on top of the whisker pads. Black fur around the eyes and on the cheeks right up to the edges of the white blaze. Mouth closed; a small patch of black fur on the chin under the white muzzle, not an open mouth. Keep everything else exactly the same: same eyes, ears, whiskers, body, pose, back view, fur, layout, background and lighting. No text.
```

### Kết quả v3

2 ảnh 1376×768, là phiên bản mới chồng lên media `b6af7bbc-…` (v3a, từ v2a) và `f1d31f26-…` (v3b, từ v2b). Chưa tải về.

Soát vùng mũi so với ảnh mũi người dùng gửi:
- Cả hai: vệt trắng hẹp ở đỉnh trán, rộng dần xuống phủ sống mũi; mõm trắng phồng, má râu đầy; mũi to hơn v2, hình tam giác tròn, nằm thấp ngay trên má râu. Thân, ô sau lưng, bố cục giữ nguyên.
- Mũi hơi ngả cam hơn ảnh gốc (ảnh gốc hồng đào nhạt hơn). Vệt trắng trên sống mũi vẫn hẹp hơn ảnh gốc một chút.
- v3a: mảng đen dưới mõm vẫn giống miệng há (rõ ở ô chính diện).
- v3b: miệng ngậm hẳn, cằm đen nằm dưới mõm trắng: gần ảnh gốc hơn.
- Vẫn còn dấu ✦ Gemini trên ngực ô chân dung, ô chân dung cắt sát mép phải.

## v4b — làm tròn đầu vệt trắng (2026-11-21)

Người dùng gửi ảnh cắt đỉnh vệt trắng của ảnh gốc: "làm tròn cái phần này", rồi so với v3: "có tròn đéo đâu". v3 có đỉnh vệt trắng nhọn, mảnh như sợi lông, vì prompt v3 ghi sai "narrow stripe at the top of the forehead". Ảnh gốc: đỉnh vệt trắng là **vòm tròn rộng như đầu ngón tay cái**, vệt trắng là dải rộng gần đều từ trán xuống sống mũi.

Sửa ảnh trên Flow (0 credit), chỉ trên v3b, tham chiếu `meo_ref_03_mat.jpg`:

```
Edit only the top end of the white blaze on the cat's forehead, in the front view and in the portrait, to match the reference image exactly. The top end of the white blaze must be wide and smoothly rounded, a soft round dome shape like the tip of a thumb, with a clean curved edge against the black fur. It must NOT be pointed, NOT a thin stripe, NOT a spiky or feathered tip. The white blaze is a broad band of almost even width from that rounded top down between the eyes to the nose bridge, then flares into the puffy white muzzle. Keep everything else exactly the same: nose, eyes, ears, closed mouth, black chin, whiskers, body, pose, back view, tail, fur, layout, background and lighting. No text.
```

Kết quả: phiên bản mới của media `f1d31f26-…`. Đỉnh vệt trắng thành vòm tròn rộng ở cả ô chính diện và chân dung; dải trắng rộng gần đều xuống sống mũi rồi loe ra mõm. Phần còn lại giữ nguyên v3b. Thanh tiến độ trên trang đứng ở 53%, tải lại trang mới thấy kết quả. Chưa tải về.

## v5b — vệt trắng y như ảnh gốc (2026-11-21)

Người dùng: v4b "tròn quá rồi, mất tự nhiên, làm y chang hình ref". Đỉnh vòm của v4b quá rộng và tròn đều như vẽ compa.

Cách làm: cắt vùng vệt trắng và mũi từ `meo_ref_03_mat.png` (vùng 150×190 từ điểm 55,15, phóng 2× lên 300×380): `../tham_chieu/meo_ref_04_vet_trang_mui.jpg` (9.856 byte). Tự nạp lên Flow bằng base64 + DragEvent, sha256 khớp. Sửa ảnh trên v4b (0 credit) với ảnh cắt này làm tham chiếu duy nhất:

```
The reference image is a close-up photo of this cat's real face. Redraw only the white blaze on the forehead and nose bridge, in the front view and in the portrait, so its shape copies the reference photo exactly. In the reference the blaze is a natural fur marking: it starts high on the forehead with a gently rounded tip, about as narrow as one eye is wide, a soft natural tip like a fingertip, slightly uneven, with soft fuzzy fur edges blending into the black fur; it is not a perfect circle, not a wide dome, not a semicircle, not pointed. From that tip it gets gradually wider down between the eyes and over the nose bridge, then opens into the puffy white muzzle. Make the current dome at the top of the blaze narrower and more natural, exactly like the reference photo. Keep everything else exactly the same: nose, eyes, ears, closed mouth, black chin, whiskers, body, pose, back view, tail, fur, layout, background and lighting. No text.
```

Kết quả: phiên bản mới của media `f1d31f26-…`. Vệt trắng bắt đầu cao trên trán, đầu bo mềm, rộng chừng một con mắt, mép lông mềm tự nhiên, rộng dần xuống sống mũi rồi mở ra mõm phồng. Mũi, mắt, miệng ngậm, cằm đen, thân, ô sau lưng giữ như v4b. Còn dấu ✦ Gemini trên ngực ô chân dung. Chưa tải về.

**Ghi nhớ cho prompt sau:** vệt trắng của mèo này: đầu bo mềm, hẹp cỡ một con mắt, mép lông tự nhiên; không nhọn như sợi chỉ (v3), không vòm tròn rộng (v4b). Muốn hình chính xác thì đưa ảnh cắt cận vùng đó làm tham chiếu, đừng chỉ tả bằng chữ.

---

## v6 — THIẾT KẾ LẠI: mèo cam vằn, style Vịt (2026-11-21)

Sau khi soát style (`meo_tuxedo_soat_style.md`: mèo tuxedo lệch rõ so với Bò/Vịt), người dùng: "Thiết kế lại con mèo này như ảnh 1, có style giống con vịt ảnh 2".
- Ảnh 1: mèo cam vằn đang nhảy (`../tham_chieu/meo_ref_05_meo_cam_nhay.png`) → **ngoại hình mới**: lông cam vằn, ngực/bụng kem, mũi hồng, mắt hổ phách.
- Ảnh 2: sheet 4 góc của Vịt Lộn (`../tham_chieu/style_vit_lon_4goc.jpg`) → **style và bố cục**: thú bông lông xù, thân tròn trứng, chân ngắn, mặt đơn giản, 4 góc (chính diện, ba phần tư, nghiêng, sau lưng).
- Mèo tuxedo (v1–v5b, bảng khẩu hình) giữ làm lịch sử, không dùng tiếp.
- Tải ảnh lên Flow: bản JPEG nhỏ (mèo cam 290×500; Vịt 400×223), nạp base64 theo khúc ngắn, kiểm sha256 từng khúc và cả file, thả DragEvent.

Prompt v6 (16:9, x2, tham chiếu: (1) ảnh mèo cam, (2) sheet 4 góc Vịt):

```
Character turnaround sheet of a new cat character for the same series as the fluffy duckling in the second reference image. Copy the duckling sheet's style exactly: stylized 3D feature-animation render of a soft plush toy, deep dense fluffy matte fur with a soft halo of stray hairs around the whole silhouette, chunky round egg-shaped body with no neck, short stubby legs, tiny stubby arms flush to the body, simple understated face, muted warm colors, soft even studio light, warm off-white seamless background, soft long floor shadows. Do not copy the duckling itself. CAT DESIGN from the first reference photo: a ginger orange tabby cat: warm orange fur with darker orange tabby stripes on the head, back, sides, legs and tail; cream-white chest, belly and inner legs; cream muzzle; small pink nose; small amber eyes with dark pupils, kept small and simple like the duckling's eyes; upright pointed ears with cream insides; a thick fluffy striped tail. Proportions like the duckling: about 2.5 heads tall, big round head, plump round body, short legs, rounded mitten paws without toes. LAYOUT: four views side by side in one row, evenly spaced, same size, feet on the same ground line, exactly like the duckling sheet: (1) front view, (2) three-quarter front view facing right, (3) side profile facing right, (4) back view showing the striped back and the fluffy tail. Neutral standing pose, arms at the sides, calm neutral face with closed mouth, looking at the camera in the front view. No text, no labels, no numbers, no borders, no other characters, no collar.
```

### Kết quả v6

Thứ tự tham chiếu thực tế trong ô prompt: (1) sheet Vịt, (2) ảnh mèo cam. Prompt gọi tham chiếu theo nội dung ("duckling reference image", "photo of the jumping orange cat") nên thứ tự không ảnh hưởng.

2 ảnh 1376×768 (v6a, v6b), 0 credit. Mèo cam vằn kiểu thú bông: thân tròn trứng, đầu to, chân ngắn, tay ngắn sát người, lông xù dày mờ, ngực/bụng kem, mắt nhỏ hổ phách, mũi hồng, đuôi xù vằn. 4 góc: chính diện, ba phần tư, nghiêng, sau lưng, chân cùng đường nền, nền trắng ngà, bóng mềm. v6a bụng kem rộng hơn; v6b bụng kem hẹp hơn, bàn chân có vạch ngón nhẹ. Chưa tải về.

### Soát độc lập v6 (3 góc nhìn, 2026-11-21)

Kết luận chung: **cả hai gần series hơn hẳn mèo tuxedo**, chỉ còn lỗi nhỏ, không lỗi chặn. Dáng (không cổ, thân trứng, tay chân ngắn, đầu ~40% chiều cao, Vịt ~37%), độ dày lông, viền lông tơ, mắt nhỏ, nền, bóng, cỡ nhân vật trong khung, bố cục 4 góc đều khớp Vịt. Màu lông cam khớp ảnh gốc gần như tuyệt đối.

| Góc nhìn | v6a | v6b | Chọn |
|---|---|---|---|
| Style series | lỗi nhỏ | lỗi nhỏ | B (sọc mềm hơn, lông xù hơn, mắt nhỏ hơn, má râu nhỏ hơn) |
| Giống ảnh mèo | lỗi nhỏ | lỗi nhỏ | B (sọc mảnh hơn, chóp đuôi kem như ảnh) |
| Chất lượng sheet 4 góc | lỗi nhỏ | lỗi nhỏ | A (sọc đậm nên dễ khớp giữa các góc) |

Còn lệch (cả hai):
- Cam quá rực (độ bão hòa ~0,53, Vịt ~0,25, Bò ~0,11): series tông trầm. Sửa: giảm bão hòa 20–30%, ngả cam mơ nhạt.
- Nét "thú bông bán hàng": mảng bụng kem hình bầu dục viền gắt, má râu phồng to, miệng cười cong. Series mặt tỉnh, hơi lạ. Sửa: bụng kem hòa dần vào lông cam, má râu nhỏ lại, miệng phẳng trung tính.
- Sọc đều, tương phản cao như in (v6a gần kiểu Garfield). Ảnh gốc sọc mờ, rõ nhất ở chân và đuôi. Sửa: giảm tương phản, mép sọc hòa vào lông, sọc thân và trán mờ hơn.
- Mất nét riêng của ảnh gốc: mắt lim dim nheo, vẻ láu cá. Sheet đang mắt tròn mở. Sửa: mí trên nặng hơn, mắt hơi nheo.
- Ánh sáng hơi phẳng so với Vịt; nền hơi vàng.
- Sheet: đuôi ở ô sau lưng không thấy gốc mọc ra từ đâu; các ô hơi sát nhau; góc ba phần tư hơi nông (~30°); mõm nhìn nghiêng hơi phẳng; dấu ✦ Gemini cạnh chân ô sau lưng.
- Ảnh gốc có thể có vòng cổ mảnh màu tối và ria trắng rõ; sheet không có ria rõ, không vòng cổ (prompt ghi "no collar").

## v7 — mèo thon thả (2026-11-21)

Người dùng gửi ảnh mèo cam vằn đứng 2 chân, thân thon dài: "Vẽ lại con mèo thon thả như ảnh này". Lưu `../tham_chieu/meo_ref_06_meo_cam_thon.png`; bản nhỏ 300×449 tự nạp lên Flow (5 khúc base64, sha256 khớp).

Tham chiếu (gọi theo nội dung trong prompt): ảnh mèo thon đứng 2 chân (dáng + mảng màu), sheet v6b (mặt, chất lông), sheet 4 góc Vịt (bố cục, style render). 16:9, x2, 0 credit.

```
Character turnaround sheet of the same ginger tabby cat character as in the orange plush cat turnaround sheet reference (same face, same ginger tabby coloring, same soft plush 3D fur render, same series style as the fluffy bowl-cut duckling reference), but redesigned with a slim, slender, long-limbed body exactly like the real cat in the photo of a cat standing on its hind legs: slim waist, long slender torso, long thin legs and arms, a visible neck, a long slender tail, standing upright on its two hind legs like a person. Markings from that photo: ginger orange tabby with soft mackerel stripes, white muzzle and chin, white chest and belly running down the front, white inner arms, white paws on all four feet, pink nose, amber eyes, tall upright ears with pale insides. Keep the series render: dense fluffy matte fur with a soft halo of stray hairs, muted warm colors with a softer, less saturated orange, soft studio light, warm off-white seamless background, soft long floor shadows. Calm neutral face, mouth closed. LAYOUT: four views side by side in one row, evenly spaced with clear gaps between them, same size, feet on the same ground line, like the duckling sheet: (1) front view, (2) three-quarter front view facing right, (3) side profile facing right, (4) back view showing the tail growing from the base of the spine. Arms relaxed at the sides in every view. No text, no labels, no numbers, no borders, no other characters, no collar.
```

### Kết quả v7

2 ảnh 1376×768 (v7a, v7b), 0 credit. Thứ tự tham chiếu trong ô prompt: ảnh mèo thon, v6b, sheet Vịt.

- Cả hai: mèo cam vằn **thon thả** như ảnh: thân dài, eo thon, tay chân dài, có cổ, đuôi dài; đứng 2 chân; ngực/bụng kem trắng chạy dọc thân trước, mặt trong tay trắng, 4 bàn chân trắng; mũi hồng, mắt hổ phách nhỏ; tai to dựng. Chất lông xù mờ, viền lông tơ, nền trắng ngà, bóng mềm, 4 góc như Vịt, các ô cách đều, đuôi ô sau lưng mọc từ cuối sống lưng.
- v7a: đầu tròn hơn, mặt giống v6b, nét thú bông hơn.
- v7b: mặt thon và tự nhiên hơn, gần ảnh mèo thật hơn.
- Còn: cam vẫn hơi rực; có dấu ✦ Gemini góc phải dưới. Chưa tải về.

## v8 — đáng yêu như mèo con (2026-11-21)

Người dùng gửi ảnh mèo con cam lông xù đứng 2 chân, dang tay: "Làm cho nó đáng iu giống ảnh này". Lưu `../tham_chieu/meo_ref_07_meo_con_dang_yeu.png`; bản nhỏ 260×369 tự nạp lên Flow (5 khúc base64, sha256 khớp `1abcf236…`).

Sửa ảnh trên Flow (0 credit), từ **v7b**, tham chiếu ảnh mèo con. Hai lượt sửa nối nhau trên cùng media `605c4d42-…`:

**v8a** (sửa từ v7b), giữ thân thon:

```
Make this cat much cuter, like the fluffy ginger kitten in the reference photo, in all four views: give it the kitten's face and head: a bigger, rounder head, large ears with pink insides, big round eyes like the kitten's, a small pink nose, a short soft muzzle and round fluffy cheeks. Make the fur longer, fluffier and softer like the kitten's, with a gentle halo of stray hairs, in a softer pale apricot-ginger with faint soft stripes. Keep the same character markings, the same slim upright standing body and pose, the same four-view layout and spacing, the same background, lighting and floor shadows. No text.
```

**v8b** (sửa tiếp từ v8a), dáng mèo con mũm mĩm:

```
Give this cat the body proportions of the fluffy ginger kitten in the reference photo, in all four views: a big round kitten head, a short, chubby, round fluffy body with a soft round belly, short thick fluffy arms and legs, small round paws, and a short fluffy tail, so it looks like a small cute kitten standing upright. Keep the same cute kitten face, ears, eyes, nose, fur color, stripes and markings, the same upright standing pose, the same four-view layout (front, three-quarter, side profile, back) with the same spacing, all feet on the same ground line, the same background, lighting and floor shadows. No text.
```

### Kết quả v8

- Cả hai: mặt mèo con (đầu to tròn, mắt to tròn, tai to trong hồng, mũi hồng nhỏ, má phúng), lông dài xù mềm, màu cam mơ nhạt (hết cam rực của v7), ngực bụng kem, sọc mờ; giữ 4 góc, nền, ánh sáng, bóng sàn.
- v8a: thân vẫn thon, tay chân dài như v7.
- v8b: thân mũm mĩm, bụng tròn, tay chân dày hơn; gần dáng thú bông mập lùn của Bò, Vịt hơn (điểm lệch lớn nhất ở bản soát style). Đuôi ô nhìn nghiêng vẫn khá dài.
- Còn: dấu ✦ Gemini góc phải dưới. Chưa tải về.

## v9 — gắn bộ nail hồng (2026-11-21)

Người dùng gửi ảnh mèo meme có bộ móng giả acrylic hồng dài: "Cho con bò có bộ nail này", rồi sửa lại là cho **con mèo**. (Lượt đầu đã lỡ gắn nail cho sheet Bò Bía trên Flow; bản đó bỏ, không dùng.) Lưu `../tham_chieu/meo_ref_08_nail_hong.png`.

Tham chiếu: cắt vùng bàn tay có móng từ ảnh meme (285×165), che phần mắt bằng mảng màu sáng để Flow không chép lông mi; tự nạp lên Flow tên `bo_nail_cat.jpg` (2 khúc base64, sha256 khớp `a8b36f1e…`).

Sửa ảnh trên Flow (0 credit), media `605c4d42-…`, mỗi bản một lượt từ v8b và v8a:

```
Give this cat a set of long fake nails exactly like the long glossy hot-pink coffin-shaped acrylic nails in the cropped nail photo: same bright pink color, same glossy shine, same long tapered coffin shape with squared tips. One long nail sticks out from the tip of each toe of both front paws (her hands), like in the photo, visible in all four views. Change nothing else: same cat, same face, eyes, ears, fur, colors, stripes and markings, same body, pose, four-view layout, background, lighting and shadows. No text.
```

### Kết quả v9

- **v9b** (từ v8b, thân mũm mĩm): 4–5 móng dài hồng bóng mỗi tay, thuôn dài, đầu hơi bo; thấy ở ô chính diện, ba phần tư, nghiêng; ô sau lưng tay khuất nên không thấy móng. Phần còn lại giữ nguyên.
- **v9a** (từ v8a, thân thon): móng ngắn hơn v9b, cong nhọn giống vuốt hơn; thấy ở cả 4 ô (kể cả sau lưng).
- Màu: móng ảnh gốc hồng kẹo ngả tím (trung bình RGB ~228,106,193); móng gen đậm và ngả đỏ hơn (v9a ~205,96,147).
- Chưa tải về.
- Lưu ý: lượt sửa v9a có thể đã gắn nhầm ảnh tham chiếu (danh sách ảnh trong Flow đổi thứ tự, bấm trúng ảnh mắt chó của #2.5); móng v9a ra chỉ nhờ chữ trong prompt. Từ v10 trở đi, trước khi gửi đều kiểm ảnh gắn kèm đúng là ảnh nail 285×165.

### Soát độc lập v9b (3 góc nhìn)

Kết luận: **chưa đạt** về độ giống nail; nhân vật ngoài nail giữ nguyên.

| Mức | Lệch | Sửa |
|---|---|---|
| cao | Móng quá dài, thò tới giữa đùi, như vuốt (ảnh gốc dài ~1/4–1/3 bề ngang bàn tay) | ghi độ dài ~1/3 bề ngang bàn tay |
| cao | Đầu móng nhọn/bo, dáng stiletto; ảnh gốc là coffin đầu cắt vuông | ghi rõ coffin, đầu vuông, không nhọn, không cong |
| vừa | Màu hồng sen đậm ngả đỏ; ảnh gốc hồng kẹo ánh tím (~228,106,193) | ghi màu ~#E46AC1 |
| vừa | Ô sau lưng không thấy móng | ghi đầu móng ló dưới bàn tay hai bên hông |
| thấp | Móng chụm bó, tiết diện tròn như ống, gốc móng như dán, số móng lệch giữa các ô | 4 móng tách đều, tấm dẹt, lông phủ gốc, bóng tiếp xúc |

## v10 — làm lại nail theo kết quả soát (2026-11-21)

Sửa lại từ bản chưa có nail (v8a, v8b), không sửa tiếp trên v9. Mỗi bản 2 lượt (0 credit): lượt 1 gắn nail, lượt 2 chỉ chỉnh màu móng.

Lượt 1 (v10b dùng màu "soft bubblegum pink... lighter and softer", ra nhạt quá; v10a dùng câu màu dưới đây):

```
Give this cat acrylic nails exactly like the ones in the cropped nail photo. Shape: coffin (ballerina) nails with straight tapered sides and a flat, square-cut tip; not pointed, not curved, not claw-like. Flat glossy acrylic nail plates, not round tubes. Color: the same vivid bubblegum pink as the photo, a bright saturated pink with a slight violet tint (about #E46AC1), glossy; not pale pastel, not lavender, not magenta-red. Length: each nail sticks out past the fingertip by about one third of the paw's width, never reaching down the thigh. Exactly four separate nails on each front paw, one per finger, evenly spaced, not bundled. Keep the round white paws the same size; the nails start at the tips of the paws, with paw fur slightly overlapping each nail base and a soft contact shadow on the fur below. Show them in all four views; in the back view, the pink nail tips peek out below each paw at the sides of the hips. Change nothing else: same cat, face, eyes, ears, fur, colors, stripes, markings, body, pose, four-view layout, background, lighting and shadows. No text.
```

Lượt 2 (chỉnh màu):

```
Change only the color of the nails: make them the same vivid bubblegum pink as the nails in the cropped nail photo, a bright saturated pink with a slight violet tint (about #E46AC1), glossy, clearly brighter and more saturated than now, not pale pastel, not lavender, not magenta-red. Keep the nail shape, size, length, count and position exactly the same, and change nothing else in the image. No text.
```

### Kết quả v10

| Bản | Từ | Màu móng đo được (RGB trung bình) | Ghi chú |
|---|---|---|---|
| v10a | v8a (thân thon) | ~210,88,165 | coffin đầu bằng, ngắn vừa, ~4 móng mỗi tay, thấy cả ô sau lưng |
| v10b | v8b (mũm mĩm) | ~210,107,171 | như trên; màu sát ảnh gốc nhất |

Ảnh gốc: ~228,106,193. Chưa tải về.

### Soát độc lập v10 (3 góc nhìn)

- **v10b: đạt có lưu ý** (3/3 góc nhìn). **v10a: chưa đạt** (2/3): móng tròn như ống, đầu bo, dính cục, màu hồng sen gắt.
- Đã sửa được so với v9: hết dáng vuốt dài; ô sau lưng có móng; v10b đúng màu hồng kẹo ánh tím, móng trên đầu cắt vuông; nhân vật ngoài nail giữ nguyên, không lông mi.
- Còn lại (cả hai bản):
  - Móng vẫn dài gần bằng bề ngang bàn tay.
  - Ô chính diện mỗi tay thấy rõ 3 móng (1 trên, 2 dưới sát nhau), chưa đủ 4 móng tách đều.
  - Móng gắn ở cạnh trong bàn tay thay vì đầu ngón.
  - Gốc móng không có lông phủ, thiếu bóng tiếp xúc, có quầng hồng nhẹ sau lượt chỉnh màu.
  - v10b ô sau lưng móng mảnh, hơi cong.
- Nếu cần sửa tiếp: sửa trên v10b, chỉ vùng bàn tay: 4 móng xếp hàng ở mép dưới đầu ngón, ngắn hơn, lông phủ gốc.
