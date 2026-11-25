# Da chan v2 — bản Omni v002: làm lại 3 đoạn để giữ nét nhân vật (2026-11-25)

Lý do: soát design system ở v001 (`../ban_omni_v001/ghi_chu.md`, bảng `../ban_omni_v001/soat_nhan_vat_so_sheet.jpg`) cho thấy chưa nhất quán: Gà có thêm tích, mỏ vàng, chân vàng; mỗi đoạn Bò một mặt; Vịt ở E3 có má hồng, tóc dài; màu tươi hơn chuẩn.
Người dùng duyệt: "Làm lại 3 đoạn (~30 cr)".

- Cùng project Flow `140a3b85-12a3-40f8-bd87-6df872dcf632`, tài khoản thomhouse, cùng clip nguồn đã tải lên ở v001 (E1 `4c6d5cfa…`, E2b `043ec490…`, E3 `5d1ba82a…`). Trước khi gửi đều chọn lại clip gốc trong cột lịch sử.
- Ảnh gắn (5): image 1 `bo_ref_01_4_goc.jpg`, image 2 `chot_4_ga.jpg`, image 3 `chot_2_vit_lon.jpg`, **image 4 `bo_mat_can_tu_sheet.jpg`** (cắt cận mặt Bò từ ô chính diện của sheet, crop 210×170 tại 125,22, phóng 3 lần), **image 5 `ga_mat_can_tu_sheet.jpg`** (cắt cận mặt Gà từ ô chân dung, crop 200×200 tại 515,40, phóng 3 lần). Hai ảnh cắt ở `dau_vao_tai_len/`.
- Không gắn sheet 6 biểu cảm Vịt (có ô nhắm mắt).
- Credit: E1 9 + E2b 9 + E3 12 = **30**. Số dư Flow trước đợt này: 965.

## Khối nhận diện dùng chung (ghép vào cả 3 lệnh)
```
COW = the cow from image 1, face exactly as the close-up in image 4: grey face with a creamy-white blaze down the middle of the forehead, grey around both eyes and on both cheeks (symmetrical), heavy half-closed sleepy eyelids, dusty mauve-pink muzzle, grey ears with pink inside, short cream curved horns with a small dark tuft between them, tan leather collar with a brass bell. Chubby plush body exactly as image 1: about 2.7 heads tall, creamy ivory fur (not pure white) with charcoal patches (not jet black), pink udder, short stubby legs, hooves, no fingers. No brown patch, no blush, no white tuft, no wide-open eyes.

ROOSTER = the rooster from image 2, face exactly as the close-up in image 5: red skin face, heavy droopy half-closed eyelids, pale cream beak, sad frown, a rounded lumpy red comb, NO wattle under the beak. Orange-rust neck mane, maroon shoulders, orange wings, charcoal-black chest and belly, dark bottle-green tail, short RED legs and feet. Not a yellow beak, not yellow legs, not a serrated comb. Plush proportions about 2.7 heads tall.

DUCK = the duckling from image 3: cream-yellow fluffy body, glossy navy-black bowl-cut hair shaped like a helmet with straight bangs, ending at ear level (not a long bob), flat orange beak, orange webbed feet. Eyes always open: round solid black beads with one highlight, no eye whites, no eyelids, never closed, never blink. No blush cheeks.

STYLE = Style for all three: plush 3D cartoon toys with deep, dense, slightly tousled matte fur, muted slightly dusty low-contrast colors, charcoal instead of jet black, warm ivory instead of pure white. Soft light on the characters.
```

## Phần hành động từng đoạn
Giữ như v001 (E1 t1, E2b t1, E3 t3). Khác biệt:
- E1: "the rooster kicks high and his foot hits the single paper bowl in the cow's hoof".
- E2b: thêm "She stays small and far away" cho Vịt; bỏ câu "Soft natural light" riêng (đã có trong STYLE).
- E3: giữ các câu máy của t3 ("same zoom-in close-up… back to the same wide shot"), "Nobody walks toward the camera and nobody grows bigger".

## Kết quả tải về (sha khớp, đã bỏ tiếng Flow; bản có tiếng trong `tho_co_tieng_flow/`, không dùng)

| Đoạn | File chỉ hình | ID video Flow | Thời lượng |
|---|---|---|---|
| E1 | `E1_omni_v002_chi_hinh.mp4` | `26a308c9-2783-4f4d-adeb-6dbcde9921fc` | 3,69s |
| E2b | `E2b_omni_v002_chi_hinh.mp4` | `9d9e62a8-e070-48aa-9c35-b1441a7e1537` | 3,2s (dùng tới f170) |
| E3 | `E3_omni_v002_chi_hinh.mp4` | `c544504e-0a7c-4afd-b8bc-9ee4091a84b5` | 4,5s |

- Bản xem 10,2s, chỉ tiếng gốc: `da_chan_omni_v002_xem.mp4`; bản so cạnh gốc: `da_chan_omni_v002_so_canh_goc.mp4` (script `dung_ban_xem.sh`).
- Bảng so sheet: `soat_nhan_vat_so_sheet_v002.jpg`. Khung soát: `soat_v002/`.
- Credit đã kiểm: 965 → 935.

## Soát consistency v002 (workflow 4 giám khảo + 4 phản biện, 2026-11-25)
Kết quả đầy đủ: `C:\Users\PC\.claude\projects\E--MikeVee-Freelancer-Hoat-hinh-AI-Mam-Studio\6017d634-7992-4af2-b61d-d0d3fe3c48f9\subagents\workflows\wf_e2aa3396-2fd\journal.jsonl`. Chỉ ghi lỗi đã được phản biện xác nhận.

**Cải thiện so với v001:** mặt Bò đúng sheet và giống nhau ở cả 3 đoạn (mặt xám, vệt kem giữa trán, mí nặng, chỏm lông tối, vòng cổ có chuông). Gà chân đỏ, mỏ kem, mí sụp. Mắt Vịt hạt cườm ở mọi khung soi được; không còn má hồng.

**Lỗi nặng:**
1. Gà vẫn có **tích** đỏ dưới mỏ ở cả 3 đoạn, dù lệnh ghi "NO wattle" và có gắn ảnh cận mặt.
2. E1: **2 tô cùng lúc** (2,25–3,0s): một tô bay lên góc trên phải trong khi Bò vẫn cầm một tô mì; Bò còn cầm tô tới hết đoạn (E2b thì tay không).
3. E1: **logo TikTok kèm tên tài khoản bịa "@bom.t.at"** ở góc phải dưới, 0,75–2,0s.
4. Tóc Vịt thành **bob dài tới đáy mỏ** ở cả 3 đoạn; ở E1 và E2b còn đen tuyền, không ánh xanh. E3 đúng màu, chỉ hơi dài.
5. E2b 0,5–1,0s: **mất Bò** và máy dồn vào Gà (Gà to, đứng chứ không quỳ). Clip gốc lúc này có anh áo ba lỗ bên trái.

**Lỗi vừa, nhẹ:**
- Bò thiếu bầu vú ở E1, E2b (E3 có).
- Vịt E1 thân mịn như nỉ, cam chói, bàn chân giơ lên ở 1,0s phình to.
- Gà E1 thiếu mảng vai maroon.
- Tay Bò ở E2b ngả nâu.
- Gà E3 thân dưới xám nỉ.
- Mì ở E3 thành nắm dày hơn E2b; ở E1 t2.1 tô đựng thứ khác mì.

**Bác bỏ (không phải lỗi):** mõm Bò E3 hồng hơn (đo màu như nhau); Vịt E3 tiến lại gần (chỉ là bước chân, cạnh khung); dáng Vịt E1 (vẫn khoảng 2,3 đầu). Vịt ra khỏi khung ở E3 khớp gốc (chị rời khung khoảng 8,27s).

**So bản tốt nhất từng đoạn:** E1 v001 (một tô, không logo, Bò gần sheet; vẫn có tích Gà) tốt hơn E1 v002. E2b: v001 đủ Bò nhưng mặt Bò mở to mắt; v002 đúng mặt Bò nhưng mất Bò 0,5s. E3 v002 tốt hơn E3 t3 (mặt Bò đúng, có bầu vú).
