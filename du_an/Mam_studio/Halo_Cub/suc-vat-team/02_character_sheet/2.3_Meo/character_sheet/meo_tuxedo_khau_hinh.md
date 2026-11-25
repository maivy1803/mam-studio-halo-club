# Bảng khẩu hình nhép miệng — Mèo tuxedo (nháp, chưa khóa)

> Ngày 2026-11-21. Sub-session **#2.3_Meo** (phiên lớn Team-suc-vat, #2_character_sheet).
> Yêu cầu người dùng: "Giờ tạo ảnh nhép miệng cho nó đi" (sau bản sheet v5b).

## Bộ khẩu hình

Dự án chưa có quy ước khẩu hình, nên dùng bộ 9 hình chuẩn cho hoạt hình, gom theo âm tiếng Việt:

| Ô | Nhãn | Âm tiếng Việt | Hình miệng |
|---|---|---|---|
| 1 | Nghỉ | im lặng, cuối câu | ngậm, thả lỏng |
| 2 | A | a, á, ă, â | há to, hàm hạ |
| 3 | E | e, ê | mở, kéo rộng hai bên |
| 4 | I | i, y | hé, rộng, lộ răng |
| 5 | O | o, ô, ơ | tròn |
| 6 | U | u, ư | chúm nhỏ, đưa ra trước |
| 7 | M·B·P | m, b, p | mím chặt |
| 8 | PH·V | ph, v | răng trên chạm môi dưới |
| 9 | L·N·T·Đ | l, n, t, d, đ | hé, đầu lưỡi chạm sau răng trên |

## Thiết lập

- Google Flow trong trình duyệt của app, project `a9396094-f723-4393-a40e-b9786d9273b1`. Tạo ảnh, Nano Banana 2.1, **1:1**, x2, 0 credit.
- Tham chiếu: (1) sheet mèo **v5b** (media `f1d31f26-…`, bản đang dùng); (2) `../tham_chieu/meo_ref_04_vet_trang_mui.jpg` (ảnh cắt vệt trắng + mũi từ ảnh gốc).
- Flow không vẽ chữ; nhãn ghép sau bằng script.

## Prompt (một dòng)

```
Lip-sync mouth chart of the exact same cat character as in the first reference image: same stylized 3D feature-animation render, same dense plush fur, same face design in every panel: black head; the natural white blaze that starts high on the forehead with a soft narrow rounded tip and widens down to the puffy white muzzle, shaped exactly like in the second reference image; large peach-pink nose; long white whiskers; big round eyes with large dark pupils inside thin amber rings; tall black ears with pink insides; white chest. LAYOUT: a 3 by 3 grid of nine head-and-shoulders portraits of this cat, front view, all the same size, same head position, same eyes looking straight at the camera, same soft studio lighting, on one seamless plain off-white background, evenly spaced, no borders, no frames. Only the mouth changes from panel to panel; the mouth opens just below the white muzzle and the black chin moves down as the lower jaw; inside the mouth is soft pink with a small pink tongue and tiny white teeth where visible. Panels from top-left, row by row: (1) mouth closed, relaxed, at rest; (2) mouth wide open, jaw dropped, as when saying a long ah; (3) mouth open and stretched wide sideways, as when saying eh; (4) mouth slightly open and wide, teeth showing, as when saying ee; (5) mouth open in a round shape, as when saying oh; (6) small round pursed mouth pushed forward, as when saying oo; (7) lips pressed tightly together, as when saying m or b; (8) upper teeth resting on the lower lip, as when saying f or v; (9) mouth slightly open with the tongue tip raised behind the upper teeth, as when saying l or n. No text, no labels, no letters, no numbers anywhere, no collar, no bell.
```

## Kết quả lượt 1 (k1a, k1b)

2 ảnh 1024×1024 ("Cat lip-sync mouth chart"). Mặt đúng v5b ở cả 9 ô (vệt trắng, mũi, mắt, tai, yếm). Khẩu hình chưa đủ khác nhau: A há chưa to, E gần giống A, O chưa tròn, U chưa chúm; M·B·P gần giống Nghỉ. Gen lại một lượt với mô tả cường điệu hơn.

## Lượt 2 (k2a, k2b)

Cùng tham chiếu và thiết lập. Prompt:

```
Lip-sync mouth chart for animation of the exact same cat character as in the first reference image: same stylized 3D feature-animation render, same dense plush fur, same face design in every panel: black head; the natural white blaze that starts high on the forehead with a soft narrow rounded tip and widens down to the puffy white muzzle, shaped exactly like in the second reference image; large peach-pink nose; long white whiskers; big round eyes with large dark pupils inside thin amber rings; tall black ears with pink insides; white chest. LAYOUT: a 3 by 3 grid of nine head-and-shoulders portraits of this cat, front view, all the same size, same head position, same calm eyes looking straight at the camera, same soft studio lighting, on one seamless plain off-white background, evenly spaced, no borders. Only the mouth changes; each mouth shape must be clearly different and exaggerated like a classic cartoon mouth chart, so every panel is easy to tell apart. The mouth opens below the white muzzle and the black chin moves down as the lower jaw; inside the mouth is soft pink with a pink tongue and tiny white teeth. Panels from top-left, row by row: (1) mouth fully closed and relaxed; (2) mouth opened as wide as possible, jaw dropped far down, a tall open oval showing the tongue; (3) mouth open in a wide horizontal shape, corners pulled far out sideways like a big grin, upper and lower teeth visible; (4) mouth barely open, a thin wide slit with clenched teeth showing; (5) mouth open in a clear perfectly round O ring, medium size; (6) lips pushed far forward into a tiny round pucker like blowing a kiss, a very small round hole; (7) lips pressed tightly together and pulled in, a flat closed line; (8) upper front teeth biting down on the lower lip; (9) mouth half open with the pink tongue tip clearly raised and touching behind the upper teeth. No text, no labels, no letters, no numbers anywhere, no collar, no bell.
```

### Kết quả lượt 2

2 ảnh 1024×1024. Mặt đúng v5b ở cả 9 ô. Khẩu hình khác nhau rõ:

| Ô | Nhãn | k2a | k2b |
|---|---|---|---|
| 1 | Nghỉ | ngậm | ngậm |
| 2 | A | há to, thấy lưỡi | há to, thấy lưỡi |
| 3 | E | ngoác rộng, lộ răng trên dưới | ngoác rộng, lộ răng nanh |
| 4 | I | khe hẹp, răng cắn | khe hẹp, răng cắn |
| 5 | O | mở tròn | mở tròn |
| 6 | U | chúm nhỏ | chúm rõ, môi hồng |
| 7 | M·B·P | mím phẳng (gần giống ô 1) | mím phẳng (gần giống ô 1) |
| 8 | PH·V | răng trên chạm môi dưới | răng trên chạm môi dưới |
| 9 | L·N·T·Đ | lưỡi thè giữa | lưỡi liếm lệch sang bên (khác khẩu hình L) |

Chưa tải về, chưa ghép nhãn.
