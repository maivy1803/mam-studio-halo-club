# Ảnh nhép miệng — Bò Bía

> Sub-session `#2_character_sheet > 2.1_Bo_bia`, suc-vat-team. Ngày 2026-11-21.
> Yêu cầu người dùng: "kết nối với google flow trong ctrl shift B làm cho tao ảnh nhép miệng của con bò này".
> Hiểu là **bảng khẩu hình** (người dùng chưa xác nhận loại ảnh): 7 ô theo bộ đã nêu khi hỏi: nghỉ, A, E, I, O, U, M-B-P.

## Thiết lập

- Google Flow làm tay trong trình duyệt của app, project `a9396094-f723-4393-a40e-b9786d9273b1` (tài khoản mới), Nano Banana 2.1, 16:9, x2.
- Tham chiếu: `bo_bia_character_sheet_v1a.jpg` (bản có nhãn, khóa ở Rau_cau 2026-11-17), đã có sẵn trong project do #2.3 tải lên. Lấy ô chân dung.

## Prompt (một dòng)

```
Lip-sync mouth chart of the exact same cow character as the reference image, stylized 3D feature-animation render, identical design in every panel. Use the portrait panel of the reference as the model: same head, fur, black patches, white blaze, floppy ears, horns with the tuft between them, eyes with heavy half-closed droopy eyelids, mauve-pink muzzle, collar and cowbell, all exactly as in the reference. Ignore the dark title bar and all text labels of the reference image. LAYOUT: seven head-and-shoulders portraits, front view, looking at the camera, same size, same head position and same eyes in every panel; only the mouth changes: (1) rest, mouth closed and relaxed; (2) A as in "ah", mouth wide open; (3) E as in "eh", mouth half open and stretched wide; (4) I as in "ee", mouth slightly open and stretched wide; (5) O, mouth open and round; (6) U as in "oo", lips pushed forward with a small round opening; (7) M-B-P, lips pressed together. Two rows on one seamless plain off-white background like the reference: four panels in the top row, three panels centered in the bottom row, evenly spaced. Soft even studio lighting. No text, no labels, no numbers, no borders, no other characters.
```

## Kết quả (2026-11-21, 0 credit)

2 ảnh 1376×768 trong project Flow, **chưa tải về máy** (chờ người dùng cho phép tải và chọn bản).

| Bản | Media Flow | Ghi chú |
|---|---|---|
| 1 "Cow lip-sync mouth chart" | `78503b10-c6a3-4e02-81f1-ff79201dda4d` | Đúng bố cục 4 + 3, không chữ. Mắt lờ đờ giữ đều cả 7 ô. |
| 2 "Cow character lip sync chart" | _(chưa ghi)_ | Có nhãn REST, A, E, I, O, U, M-B-P dù prompt dặn không chữ; có dải trắng dưới mỗi hàng. Vài ô mắt mở to hơn ảnh tham chiếu. |

## Phiên bản 2 — Bò mắt mở to (2026-11-21)

Người dùng gửi ảnh Bò mắt mở to tròn, đồng tử nhỏ, mõm mím ("Làm thêm 1 phiên bản nhép miệng cho con bò này"). Ảnh trùng byte với `Halo_Cub/Rau_cau/02_nhan_vat/2.1_Bo_bia/tham_chieu/bo_bia_thai_do_mat_mo_to.png` → đã chép vào `../tham_chieu/bo_bia_thai_do_mat_mo_to.png`.

- Tải lên Flow bằng base64 + kéo thả giả lập (bản JPEG q88 366×323, 20.128 byte, sha256 khớp), tên trong Flow `bo_bia_thai_do_mat_mo_to.jpg`. Chỉ gắn ảnh này làm tham chiếu (không gắn sheet v1a).
- Cùng thiết lập: Nano Banana 2.1, 16:9, x2, 0 credit.

Prompt (một dòng):

```
Lip-sync mouth chart of the exact same cow character as the reference image, stylized 3D feature-animation render, identical design in every panel: same head, fur, black patches, white blaze, floppy ears, horns with the tuft between them, wide-open round eyes with small black pupils, mauve-pink muzzle, collar and cowbell, all exactly as in the reference. LAYOUT: seven head-and-shoulders portraits, front view, looking at the camera, same size, same head position and the same wide-open eyes in every panel; only the mouth changes: (1) rest, mouth closed and relaxed; (2) A as in "ah", mouth wide open; (3) E as in "eh", mouth half open and stretched wide; (4) I as in "ee", mouth slightly open and stretched wide; (5) O, mouth open and round; (6) U as in "oo", lips pushed forward with a small round opening; (7) M-B-P, lips pressed together. Two rows on one seamless plain off-white background like the reference: four panels in the top row, three panels centered in the bottom row, evenly spaced. Soft even studio lighting. No text, no labels, no numbers, no borders, no other characters.
```

Kết quả: 2 ảnh 1376×768, media `8edf55c2-3a9d-44eb-bec5-0dd26bd2c74d` ("Cow lip-sync mouth chart") và `737b48dd-ba06-4e78-92a1-cab2eaf7099f` ("Cow character lip sync chart"). **Chưa soát bằng mắt** (khung trình duyệt của app bị ẩn nên không chụp được ảnh), **chưa tải về máy**.
