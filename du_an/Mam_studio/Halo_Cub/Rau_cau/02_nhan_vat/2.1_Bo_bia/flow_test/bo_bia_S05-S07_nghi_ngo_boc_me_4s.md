# Flow test — Bò Bía: S05→S07, nghe Vịt rồi bóc mẽ (4s, nền trắng)

> Session `#2_nhan_vat > 2.1_Bo_bia` — clip test diễn xuất, **chưa khóa**.
> Ngày: 2026-11-17
> Yêu cầu người dùng: nền trắng, Bò đứng 2 chân. Vịt nói "Rau gì cũng được, phải ăn nhiều dô". Bò: "Cái mày chọn rau câu?". Thái độ làm y hệt người đàn ông áo đen trong clip ref.

## Đối chiếu clip ref (nhân vật A, áo đen)

| Shot ref | Thời gian ref | Người áo đen | Áp vào Bò |
|---|---|---|---|
| S05 | 1.54s | Nghe B, nheo mắt nghi ngờ, đầu hơi nghiêng, mặt quay 3/4 về phía B | Nghe Vịt (ngoài khung), mắt nheo dần, đầu hơi nghiêng |
| S06 | 1.00s | (máy ở B, B nói "phải ăn nhiều vô") | Vịt vẫn ngoài khung, Bò giữ mặt nheo |
| S07 | 1.25s | Mặt lạnh, hỏi bóc mẽ "cái mày chọn rau câu?" | Bò nói câu này, mặt lạnh |

Nhịp lấy theo frame khóa ở 1.3, tính từ đầu S05 (f170): L08 0.58–1.50s, L09 1.63–2.42s, L10 2.79–3.75s.

## Thiết lập

Ingredients `../tham_chieu/bo_bia_turnaround_ref_01.jpg` (media `1df3a374-…`), Omni 1.1 Flash, 4s, 16:9, 720p, 7 credit.

## Prompt (một dòng)

```
4-second shot. Stylized 3D animated character, high-end feature-animation quality. Use the attached character sheet as the exact design reference: a chubby, pear-shaped Holstein cow standing upright on his two hind legs like a person, exactly as in the reference, never on four legs; dense fluffy cream-white plush fur with irregular black patches; black head with a white blaze down the face; big floppy black ears with pink insides; short curved cream horns with a small black tuft of hair between them; heavy, half-closed droopy eyelids over pale eyes; wide mauve-pink muzzle; worn brown leather collar with a small brass cowbell; short arms ending in dark gray hooves. Keep every design detail, proportion and color exactly as in the reference. Show a single cow, not the four-view layout of the reference sheet. SETTING: seamless pure white studio background, soft even lighting, soft contact shadow under his feet. Nothing else in frame. FRAMING: medium shot from the knees up, so it is clear he stands upright on two legs; his body and head turned three-quarters toward frame left, where his friend stands off-screen; locked-off camera. ACTING, deadpan and understated like a live-action comedy: 0.0–2.6s: he listens to his friend off-screen with a flat, skeptical face, his eyes slowly narrowing into a suspicious squint, head tilted very slightly; meanwhile his friend's voice off-screen, a young Southern Vietnamese male voice, says in Vietnamese: "Rau gì cũng được." and then, more seriously: "Phải ăn nhiều dô." 2.8–3.8s: with the same flat, deadpan face he calls him out, saying in Vietnamese in a low, dry young Southern Vietnamese male voice: "Cái mày chọn rau câu?" 3.8–4.0s: he holds the deadpan look. AUDIO: only the two voices. No music. No subtitles, no captions, no on-screen text, no logos.
```

Ghi chú: "dô" theo cách người dùng gõ (giọng Nam của "vô"; 1.3 khóa chữ viết là "vô").

## Kết quả (2026-11-17)

| Job | Credit | File |
|---|---|---|
| `rau_cau_2-1_bobia_S05-S07_01` (workflow `bcc32d05-…`, media `9361e59a-…`) | 7 (số dư 256 → 249) | `bo_bia_S05-S07_nghi_ngo_boc_me_4s.mp4` (1280×720, 24fps, 4.02s, có tiếng; bản job_collect) |
| PNG nền trắng 1280×720 | 0 | `png_S05-S07/bo_bia_S05_01_nghe.png` (0.75s), `bo_bia_S05_02_nheo_mat_nghi_ngo.png` (2.25s), `bo_bia_S07_03_boc_me.png` (3.33s) |

**Soát (khung hình, chưa nghe chữ):**
- **Đạt:**
  - Nền trắng trơn.
  - **Đứng thẳng hai chân**, thiết kế đúng.
  - Quay 3/4 về phía trái khung (phía Vịt).
  - Thái độ sát người áo đen: liếc phẳng, hoài nghi lúc nghe; **nheo mắt nghi ngờ** ở câu thứ hai; **mặt lạnh khi bóc mẽ**.
- **Nhịp tiếng khớp clip ref:** L08 0.30–1.12s, L09 1.54–2.48s, L10 3.02–4.0s (ref: 0.58–1.50 / 1.63–2.42 / 2.79–3.75).
- **Lệch:**
  - Khung **toàn thân, nhân vật nhỏ** (yêu cầu là từ gối trở lên), nên mặt nhỏ, khó đọc diễn.
  - Ở 0.42s (lúc Vịt nói), **mõm Bò hơi hé**, có thể khớp nhầm câu của Vịt. Cần nghe và xem lại.

## Lần 2 — thái độ mắt mở to (2026-11-17)

Người dùng: "Render lại. Dùng thái độ này và nói: cái mày chọn rau câu", kèm ảnh Bò mắt mở to đứng hình (lưu `../tham_chieu/bo_bia_thai_do_mat_mo_to.png`, media `7453acd8-…`). Áp thái độ này cho Bò suốt clip.

| Job | Credit | File |
|---|---|---|
| `rau_cau_2-1_bobia_S05-S07_02_matmoto` (ingredients: turnaround + ảnh thái độ; workflow `98b558b6-…`) | 7 (số dư 249 → 242) | `bo_bia_S05-S07_mat_mo_to_4s.mp4` (1280×720, 24fps, 3.97s); PNG `png_S05-S07_mat_mo_to/bo_bia_S05_mat_mo_to_nghe.png`, `bo_bia_S07_mat_mo_to_boc_me.png` |

Prompt: như lần 1, thay khối mắt lờ đờ bằng "ATTITUDE, exactly like the second image: eyes wide open and round, tiny black pupils, muzzle pressed shut, a stunned, blank, incredulous stare", khung "medium shot from the waist up", thêm "his muzzle shut" lúc Vịt nói.

**Soát:**
- **Đạt:** mắt mở to tròn, đồng tử nhỏ, đứng hình đúng ảnh (từ ~0.75s); đứng 2 chân; nền trắng. Nhịp tiếng: 0.25–1.11s, 1.57–2.61s, 3.08–3.97s.
- **Lỗi:**
  - **Mõm Bò mở/mấp máy trong lúc Vịt nói** (0.42s, 0.75s, 2.33s). Khung chỉ có một nhân vật nên Flow khớp mọi lời thoại vào Bò, dù prompt dặn "muzzle shut".
  - Khung vẫn **toàn thân, nhân vật nhỏ**. Ingredient là sheet toàn thân nên Flow bỏ qua "từ thắt lưng trở lên".
- **Hướng sửa đề xuất:**
  1. Bỏ câu của Vịt khỏi prompt, chỉ để Bò nói L10; câu Vịt lồng sau ở #4/#6.
  2. Dùng chế độ Frames với khung đầu là ảnh thái độ đặt trên nền trắng 16:9 để ép khung cận.
