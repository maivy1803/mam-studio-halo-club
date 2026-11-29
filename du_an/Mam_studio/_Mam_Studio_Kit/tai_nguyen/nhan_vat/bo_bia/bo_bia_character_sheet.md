# Character sheet — Bò Bía

> **SHEET CHỐT TỪ 2026-11-24 (Mam_Studio_Kit 1.2.2).** Người dùng chốt bản trong `Halo Club/charactor-refs/bo_ref_01_4_goc.jpg` (trả lời "Bản charactor-refs").
> Ảnh có trong bộ cài, cùng thư mục với file này:
> - `bo_bia_4_goc_2026-11-24_raw.jpg`: sheet chốt 4 góc (chính diện, 3/4, nghiêng, sau lưng), 1376×368, không nhãn. **Bản này dùng để gắn lên Flow.** Giống từng byte với `bo_ref_01_4_goc.jpg`.
> - `bo_bia_4_goc_2026-11-24_CHOT.jpg`: cùng sheet, có nhãn (1376×536), ghép bằng `tao_sheet_co_nhan.mjs`.
>
> Nhận diện bản chốt: đầu trắng kem, mảng xám đen lớn quanh hai mắt và hai bên má, sau đầu xám đen; chỏm lông xám đen giữa hai sừng kem cong ngắn; tai xám đen, trong hồng; mí nặng lờ đờ; mõm hồng tím nhạt; vòng cổ da nâu có chuông đồng; thân lông kem có đốm đen to; bầu vú hồng; móng xám đen; đuôi chỏm đen. Bảng màu đo bằng `bang_mau_tu_sheet.mjs` (k = 6): `#BBB3A9` `#7E776D` `#2D2D2C` `#504E49` `#A09A92` `#D1CEC6`.
>
> **Bản cũ v1a (mặt đen than, vệt kem từ trán xuống mõm) KHÔNG dùng nữa.** Sheet v1a, ảnh turnaround `bo_bia_turnaround_ref_01.jpg` và biểu cảm B05 đều vẽ theo mẫu cũ, đã dời ra `_bo_cai/_luu_tru_ngoai_kit/bo_bia_ban_cu_v1a_2026-11-17/`. Chưa có ảnh biểu cảm nào theo mẫu mới.
> Phần dưới đây là ghi chép lịch sử của bản v1a (2026-11-17), giữ để tra cứu. Các đường dẫn `../tham_chieu/…` là của thư mục dự án gốc.

> Session `#2_nhan_vat > 2.1_Bo_bia`. Ngày 2026-11-17.
> **[LOCKED] 2026-11-17: bản v1a** (`bo_bia_character_sheet_v1a.jpg`, gốc `..._v1a_raw.jpg`), người dùng duyệt. Bản v1b chỉ để đối chiếu.
> Yêu cầu người dùng: character sheet gồm chính diện (front), sau lưng (behind) và chân dung.

## Thiết lập

- Google Flow `gen_i2i` (Nano Banana), 16:9, 2 phương án, 0 credit (trừ hạn mức ảnh hằng ngày).
- Project `ce0c8123-418c-46c3-ad2f-5ecb51e601c1`, job `rau_cau_charsheet_bobia_v1`.
- Ảnh tham chiếu: `../tham_chieu/bo_bia_turnaround_ref_01.jpg` (ảnh chuẩn chưa khóa, câu 11).

## Prompt (một dòng)

```
Character model sheet of the exact same cow character as the reference image, stylized 3D feature-animation render, identical design in every view: chubby, pear-shaped Holstein cow standing upright on his two hind legs like a person; dense fluffy cream-white plush fur with irregular black patches; black head with a white blaze down the face; big floppy black ears with pink insides; short curved cream horns with a small black tuft of hair between them; heavy, half-closed droopy eyelids over pale eyes; wide mauve-pink muzzle; worn brown leather collar with a small brass cowbell; short arms ending in dark gray hooves; thin tail ending in a black tuft. Keep every design detail, proportion and color exactly as in the reference. LAYOUT: three panels side by side on one seamless pure white background, evenly spaced: (1) left: full body, front view, standing straight, arms relaxed at his sides, neutral face, looking at the camera; (2) middle: full body, back view, same size and pose, showing the patches on his back, his tail and the back of the collar; (3) right: portrait, head and shoulders close-up, front view, neutral face, looking at the camera. The two full-body views are the same size with their feet on the same ground line and soft contact shadows. Soft even studio lighting. No text, no labels, no numbers, no borders, no other characters.
```

## Kết quả

| File | Media | Ghi chú |
|---|---|---|
| `bo_bia_character_sheet_v1a.jpg` (gốc `..._v1a_raw.jpg`) | `fc2dbb68-…` | **Đã khóa.** Ba ô cách đều, ô chân dung đủ lề |
| `bo_bia_character_sheet_v1b.jpg` (gốc `..._v1b_raw.jpg`) | `4de1023d-…` | Ô chân dung bị cắt sát mép trái |

Soát:
- Thiết kế giữ đúng ảnh tham chiếu: sừng, chỏm lông, mắt lờ đờ, mõm hồng tím, vòng cổ có chuông, đốm đen. Đứng thẳng hai chân.
- Nền trắng ngà giống ảnh tham chiếu, không trắng tinh.
- Bầu vú giữ như ảnh tham chiếu. Chưa quyết, chờ câu 10.
- Góc phải dưới có dấu ngôi sao nhỏ của Gemini, giống ảnh tham chiếu.

Bản có nhãn do script `board/label_sheet.ps1` trong scratchpad ghép (System.Drawing).
