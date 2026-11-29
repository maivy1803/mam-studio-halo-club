# Lineup nhân vật — suc-vat-team

> **Bản mới nhất: v2, dùng 5 sheet đã chốt (2026-11-22)**, xem mục ngay dưới. Lineup v1 (2026-11-21, Mèo/Gà/Chó bản cũ) giữ ở cuối làm lịch sử.

## Lineup v2 — 5 nhân vật đã chốt (2026-11-22)

Người dùng: "Line up các nhân vật đã chốt #2.1 #2.2 #2.3 #2.4 #2.5".

### Thiết lập

- Google Flow, làm tay trong trình duyệt của app. Project `a9396094-f723-4393-a40e-b9786d9273b1`. Nano Banana 2.1, 16:9, x2, 0 credit.
- Tự tải 5 sheet chốt lên Flow qua server 127.0.0.1 (đúng kích thước byte), gắn vào ô prompt theo thứ tự trái → phải:

| # | Nhân vật | Sheet chốt (máy) | Tên trên Flow |
|---|---|---|---|
| 2.1 | Bò Bía | `2.1_Bo_bia/character_sheet/bo_bia_character_sheet_v1a_raw.jpg` | `chot_1_bo_bia.jpg` |
| 2.2 | Vịt Lộn | `2.2_Vit_lon/character_sheet/vit_lon_character_sheet_v1a_raw.jpg` | `chot_2_vit_lon.jpg` |
| 2.3 | Mèo Cam Sành | `2.3_Meo/character_sheet/meo_cam_sanh_character_sheet_v1a_raw.jpg` | `chot_3_meo_cam_sanh.jpg` |
| 2.4 | Gà trống đỏ đen | `2.4_Ga/character_sheet/ga_character_sheet_CHOT.png` | `chot_4_ga.png` |
| 2.5 | Chó Phú Quốc PQ v1 | `2.5_Cho/character_sheet/cho_pq_character_sheet_v1_raw.jpg` | `chot_5_cho_pq.jpg` |

- Chiều cao tương đối giữ như v1 (vẫn tạm): Bò cao và to nhất; Mèo, Gà, Chó khoảng 2/3 Bò; Vịt khoảng 1/2 Bò.

### Prompt (một dòng)

```
Character lineup of the five characters from the five reference sheets, standing side by side in one row in this exact order from left to right: (1) the black-and-white cow from the first reference, (2) the cream duckling with the dark navy bowl-cut hair from the second reference, (3) the chubby ginger tabby cat from the third reference, (4) the red-and-black rooster from the fourth reference, (5) the chubby ginger dog from the fifth reference. Each character must look exactly like its own reference sheet: same design, body shape, proportions, colors, markings, fur and face; copy them, do not redesign, do not add or remove any detail, do not mix features between characters. Locks: the cow keeps its heavy droopy eyelids, short cream horns, dark hair tuft, big ears with pink insides, mauve muzzle, brown leather collar with brass bell, pink udder and black tail tuft. The duckling keeps tiny solid black bead eyes with a single white highlight, no eye whites, no eyelids, no eyebrows, its flat orange bill, small fluffy wings and orange webbed feet. The cat keeps its pear-shaped chubby body, brownish-orange fur with dark brown stripes, tall ears with pink insides, amber eyes, pink nose, white muzzle and white chest patch. The rooster keeps its red skin face with heavy droopy eyelids and a bored look, cream beak with a downturned mouth, lumpy red comb, no wattle, orange neck mane, black chest and belly, maroon shoulders, orange wings, dark teal-green tail feathers showing behind its body on the right side, and red legs. The dog keeps its chubby plush body, ginger fur with a cream belly, big upright pointed ears with pink insides, heavy-lidded eyes, black nose and its low tail. All five in front view, standing upright on their two hind legs, the same relaxed neutral pose as in their sheets, arms or wings relaxed at their sides, calm faces with the same expressions as in their sheets, looking at the camera, evenly spaced with clear gaps between them, all feet on the same ground line, soft contact shadows. Relative sizes: the cow is clearly the tallest and widest; the cat, the rooster and the dog are smaller, roughly two thirds of the cow's height; the duckling is the smallest, about half of the cow's height. Same stylized 3D feature-animation render, dense fluffy plush fur, soft even studio lighting and seamless warm off-white background as the reference sheets. Ignore the close-up panels, all text and the small star marks in the reference images. No text, no labels, no numbers, no borders, no other characters, no props.
```

### Kết quả

2 ảnh 1376×768 trên Flow, 0 credit. **Chưa tải về máy, chưa ghép nhãn, chưa khóa.**

| Bản | Media trên Flow | Ghi chú |
|---|---|---|
| lineup v2a | `4d70d76e-9ef9-4dba-b54b-882538d43845` (ô trên trái, "Five characters standing in lineup") | **Đề xuất.** Bò đứng thẳng, gần sheet hơn; Vịt to hơn một chút |
| lineup v2b | `340b12c1-2242-4d8f-b8d7-78e445b8efad` (ô trên phải, "Five characters standing in row") | Mặt Mèo tròn hơn, mào Gà cao hơn, Chó nhỏ hơn một chút |

Cả hai bản có dấu ✦ Gemini nhỏ ở góc phải dưới, cạnh chân Chó.

Soát (cả hai bản), so với từng sheet chốt:
- Đúng thứ tự trái → phải: Bò, Vịt, Mèo, Gà, Chó. Chính diện, đứng thẳng 2 chân, chung đường đất, bóng mềm, nền trắng ngà, không chữ.
- Bò: mí sụp lờ đờ, sừng kem ngắn, chỏm lông đen, tai lòng hồng, mõm tím nhạt, vòng cổ da có chuông đồng, bầu vú hồng, đuôi chỏm đen.
- Vịt: tóc bát xanh đen, **mắt hạt cườm đen đặc một chấm sáng, không lòng trắng, không mí**, mỏ cam dẹt, chân màng cam.
- Mèo Cam Sành: thân quả lê mũm mĩm, lông cam nâu vằn nâu sẫm, tai to lòng hồng, mắt hổ phách, mũi hồng, mõm và yếm trắng.
- Gà: mặt da đỏ mí sụp chán đời, mỏ kem miệng mếu, mào cục, không tích, bờm cổ cam, ngực bụng đen, vai maroon, cánh cam, đuôi xanh chai lộ bên phải ảnh, chân đỏ.
- Chó PQ: thú bông mập lùn, lông vàng gừng bụng kem, tai dựng to lòng hồng, mí nặng, mũi đen. Đuôi buông thấp và xoáy lưng không thấy ở góc chính diện.
- Chiều cao thực tế: Bò cao nhất; Vịt khoảng 1/2 Bò; Mèo khoảng 3/4; Gà (tính cả mào) và Chó khoảng 4/5 Bò, cao hơn mức "2/3" trong prompt. Chiều cao vẫn là tạm.

---

## Lineup v1 (2026-11-21, lịch sử: Mèo/Gà/Chó bản cũ, chưa chốt)

> Phiên #2_character_sheet, 2026-11-21. Người dùng: "Tạo lineup những nhân vật ở #1 #2 #3 #4 #5" (sub-session #2.1–#2.5).

### Thiết lập

- Google Flow, làm tay trong trình duyệt của app. Project `a9396094-f723-4393-a40e-b9786d9273b1`. Tạo ảnh Nano Banana 2.1, 16:9, x2, 0 credit.
- Tham chiếu, đúng thứ tự trong ô prompt (trái → phải trong lineup):

| # | Nhân vật | Bản dùng | Trên Flow |
|---|---|---|---|
| 2.1 | Bò Bía | sheet v1a đã khóa (bản có nhãn) | `bo_bia_character_sheet_v1a.jpg` |
| 2.2 | Vịt Lộn | sheet 4 góc concept đã khóa | `style_vit_4goc.jpg` |
| 2.3 | Mèo | **v8b** (thân mũm mĩm, chưa chốt) | media `6db8fd6d…`, bản cuối trong lịch sử sửa |
| 2.4 | Gà | **v4a** (cánh xuôi kiểu thú bông, chưa chốt) | media `9176cfa4…` |
| 2.5 | Chó | **v8b** (#2.5 đề xuất, chưa chốt) | media `a96ce861…` |

- Mèo, Gà, Chó chưa được người dùng chốt bản. Lineup dùng bản mới nhất hoặc bản sub-session đề xuất; đổi bản thì gen lại.
- **Chiều cao tương đối là tạm** (chưa ai khóa): Bò cao và to nhất; Mèo, Gà, Chó khoảng 2/3 Bò; Vịt nhỏ nhất, khoảng 1/2 Bò.

### Prompt (một dòng)

```
Character lineup of the five characters from the five reference sheets, standing side by side in one row in this exact order from left to right: (1) the cow from the first reference, (2) the duckling with the black bowl-cut hair from the second reference, (3) the ginger tabby kitten from the third reference, (4) the white chicken with the red comb from the fourth reference, (5) the tan puppy from the fifth reference. Each character must look exactly like its own reference sheet: same design, proportions, colors, markings, fur and face; do not mix features between characters. All five in front view, standing upright on their two hind legs, relaxed neutral pose, arms or wings relaxed at their sides, calm neutral faces looking at the camera, evenly spaced with clear gaps between them, all feet on the same ground line, soft contact shadows. Relative sizes: the cow is clearly the tallest and widest; the kitten, the chicken and the puppy are smaller, roughly two thirds of the cow's height; the duckling is the smallest, about half of the cow's height. Same stylized 3D feature-animation render, dense fluffy plush fur, soft even studio lighting and seamless warm off-white background as the reference sheets. Ignore the title bar, all text labels and the small star marks in the reference images. No text, no labels, no numbers, no borders, no other characters, no props.
```

### Kết quả (2026-11-21)

2 ảnh 1376×768 trên Flow, 0 credit. **Chưa tải về máy, chưa ghép nhãn, chưa khóa.**

| Bản | Media trên Flow | Ghi chú |
|---|---|---|
| lineup v1a | `6ab0ebb8-32bd-4b6b-b181-a2ef3ec5d78b` (ô trên trái) | Có dấu ✦ Gemini góc phải dưới, cạnh chân Chó |
| lineup v1b | `d805ca38-51e8-4243-a17d-56d9a0e5b7c8` (ô trên phải) | **Đề xuất.** Không thấy dấu ✦; nhân vật to hơn một chút trong khung |

Soát (cả hai bản):
- Đúng thứ tự trái → phải: Bò, Vịt, Mèo, Gà, Chó. Tất cả chính diện, đứng thẳng 2 chân, chung đường đất, bóng mềm, nền trắng ngà, không chữ.
- Từng con khớp sheet của mình:
  - Bò: mắt lờ đờ, sừng, vòng cổ có chuông, bầu vú, đuôi chỏm đen.
  - Vịt: tóc bát xanh đen, mắt hạt cườm, mỏ cam.
  - Mèo: mèo con cam, bụng kem, mũm mĩm (v8b).
  - Gà: trắng, mào và tích đỏ to, mắt lim dim vênh (v4a).
  - Chó: vàng cát, tai to trong nâu đỏ, mõm sẫm, vệt trên trán. Xoáy lưng không thấy ở góc chính diện.
- Chung một style render, nhìn ra cùng một series.
- Chiều cao thực tế: Bò cao nhất; Vịt khoảng 1/2 Bò (đúng ý); Mèo khoảng 2/3; Gà (tính cả mào) và Chó khoảng 4/5 Bò, cao hơn mức "2/3" trong prompt. Chiều cao vẫn là tạm.
- Bản B: Gà lim dim vênh rõ hơn bản A.
