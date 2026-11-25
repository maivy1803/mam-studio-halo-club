# Bảng nhép miệng (khẩu hình mỏ) — Vịt Lộn

> Sub-session `#2_character_sheet > 2.2_Vit_lon`, 2026-11-21. **Nháp, chưa khóa.**
> Yêu cầu người dùng: "làm cho tao ảnh nhép miệng của con vịt này". Người dùng chọn: **một bảng nhiều ô**, **bộ chuẩn 9 khẩu hình**, **mỗi khẩu hình có chính diện và góc 3/4**.

## Thiết lập

- Google Flow, làm tay trong trình duyệt của app. Tài khoản avatar "M". Project mới `ac404659-5dad-42af-95b0-c677be92cbc7` ("Nov 21 - 11:56").
- Tạo ảnh, Nano Banana 2.1, Thinking High, 16:9, x2, Flow báo 0 credit. Agent mode tắt.
- Ảnh tham chiếu (cắt, thu nhỏ từ bản chép trong `2.2_Vit_lon/`, tự tải lên Flow qua `127.0.0.1`, sha256 khớp):
  1. `vitlon_ref_chan_dung.jpg` (360×439): ô chân dung của `character_sheet/vit_lon_character_sheet_v1a_raw.jpg`.
  2. `vitlon_ref_bieu_cam.jpg` (560×313): `tham_chieu/Duck_character_turnaround_sheet_ebd7d6f6.jpg` (sheet biểu cảm).
- Bố cục: lưới 3 hàng × 6 cột = 9 cặp. Mỗi cặp: trái chính diện, phải 3/4 quay sang phải, cùng khẩu hình.
  - Hàng 1: nghỉ (ngậm mỏ) · A/I · E
  - Hàng 2: O · U · M/B/P
  - Hàng 3: F/V · L · W/Q

## Prompt v1 (một dòng)

```
Lip-sync mouth chart of the exact same duckling as the reference images (the first is his portrait, the second is his expression sheet), stylized 3D feature-animation render, identical design in every panel: small round fluffy duckling, soft pale cream-yellow down, a thick glossy navy-black bowl-cut hairdo shaped like a helmet with straight blunt bangs just above his eyes, two tiny solid black bead eyes each with one small highlight, no eye whites, no colored iris, no human eyelids, no blush, a small flat orange-yellow bill. Keep every design detail, proportion and color exactly as in the references; only the bill changes from panel to panel, the eyes stay neutral and identical in every panel. LAYOUT: 18 head-and-shoulders portraits on one seamless pure white background, a grid of 3 rows by 6 columns, evenly spaced, all heads the same size. The portraits go in pairs: in each pair the left portrait is a front view looking at the camera and the right portrait is a three-quarter view turned to the right, both with the same bill shape. Row 1: (1) rest, bill closed and relaxed; (2) A/I, bill wide open; (3) E, bill half open, stretched wide at the corners. Row 2: (4) O, bill open in a round shape; (5) U, bill almost closed, pushed forward with a small round opening; (6) M/B/P, bill pressed tightly shut. Row 3: (7) F/V, lower bill tucked under the edge of the upper bill; (8) L, bill half open with the tongue tip touching the upper bill; (9) W/Q, bill pushed forward and puckered with a small narrow opening. Soft even studio lighting. No text, no labels, no numbers, no borders, no other characters.
```

## Kết quả v1 (2026-11-21, chưa chọn)

Flow đặt tên "Duckling lip-sync mouth chart". Tải bản gốc 1K (JPEG 1376×768) qua nút Download của Flow.

| File | Media (edit id) | Ghi chú |
|---|---|---|
| `vit_lon_nhep_mieng_v1a_raw.jpg` | `a2f174aa-7618-486c-bc1d-23418974441e` | 18 ô cách đều, không tách cặp |
| `vit_lon_nhep_mieng_v1b_raw.jpg` | `46841df4-8d84-421e-bb5b-50c45ead7b94` | Cặp tách rõ (có khoảng trống giữa các cặp) |

Soát:
- Cả hai đúng khóa: mắt hạt cườm đen, không lòng trắng, không má hồng; tóc cắt bát xanh đen; đúng bố cục 3 × 6, chính diện + 3/4 quay phải.
- Cả hai: **dấu ngôi sao Gemini nằm đè lên mỏ ô cuối** (W/Q góc 3/4, góc phải dưới).
- Cả hai: F/V gần giống nghỉ / M-B-P (mỏ vịt khó thể hiện "môi dưới chạm răng").
- v1b: mắt ô 3/4 của U (hàng 2) và F/V (hàng 3) bị nheo lại, không trung tính.
- v1a: mắt ô 3/4 của L (hàng 3) hơi nheo.
