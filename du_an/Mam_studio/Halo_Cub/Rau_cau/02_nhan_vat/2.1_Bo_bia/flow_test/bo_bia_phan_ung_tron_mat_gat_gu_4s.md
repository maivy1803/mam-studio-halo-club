# Flow test — Bò Bía: nghe Vịt nói, trợn mắt rồi gật gù (4s)

> Session `#2_nhan_vat > 2.1_Bo_bia` — clip test biểu cảm, **chưa khóa**.
> Ngày: 2026-11-17
> Yêu cầu người dùng: "Render test 1 đoạn video ngắn khoảng 4 giây, dựa trên clip ref, phản ứng khi nghe con vịt giải thích. Mắt trợn trắng, sau đó gật gù hiểu."
> Dựa trên clip ref S05 (`01_kich_ban/1.2_phan_canh_shotlist.md`): cận Bò, Bò nghe, Vịt nói ngoài khung L08 "Rau gì cũng được." (f184–206). Nền clip ref: cây xanh xóa phông, ánh sáng mềm, tông ấm (`1.1_phan_tich_clip_tham_chieu.md` mục 2).

## Thiết lập

| Mục | Giá trị |
|---|---|
| Chế độ | Ingredients, gắn `../tham_chieu/bo_bia_turnaround_ref_01.jpg` (media `1df3a374-…` trong project) |
| Model | Omni 1.1 Flash |
| Độ dài / tỷ lệ / độ phân giải | 4s / 16:9 / 720p |
| Credit (bảng giá) | 7 |

## Prompt (một dòng)

```
4-second shot. Stylized 3D animated character, high-end feature-animation quality. Use the attached character sheet as the exact design reference: a chubby Holstein cow standing upright; dense fluffy cream-white plush fur with irregular black patches; black head with a white blaze down the face; big floppy black ears with pink insides; short curved cream horns with a small black tuft of hair between them; heavy, half-closed droopy eyelids over pale eyes; wide mauve-pink muzzle; worn brown leather collar with a small brass cowbell. Keep every design detail, proportion and color exactly as in the reference. Show a single cow, not the four-view layout of the reference sheet. SETTING: outdoors in a garden in soft warm daylight; the background of green trees is completely blurred by a shallow depth of field. FRAMING: close-up from the chest up, his head turned three-quarters toward frame left, where someone off-screen is talking to him; locked-off camera. ACTION: 0.0–1.5s: he listens with a flat, droopy-eyed face while a young Southern Vietnamese male voice off-screen says in Vietnamese: "Rau gì cũng được." 1.5–2.5s: he rolls his eyes all the way up so the whites show, an exasperated eye roll, muzzle pressed shut. 2.5–4.0s: his eyes come back down and he nods slowly a few times, as if he finally gets it. ACTING: subtle and understated like a deadpan live-action comedy. AUDIO: only the off-screen line and a light ambient garden sound. No music. No subtitles, no captions, no on-screen text, no logos.
```

Câu thoại ngoài khung lấy đúng L08 của 1.3 (cảnh S05 của clip ref). Nếu không cần tiếng thì bỏ câu đó và đổi AUDIO thành chỉ có tiếng môi trường.

## Kết quả (2026-11-17)

| Job | Credit | File |
|---|---|---|
| `rau_cau_2-1_bobia_tronmat_gatgu_01` (workflow `addf78de-…`, media `e2794535-…`) | 7 (số dư 263 → 256) | `bo_bia_phan_ung_tron_mat_gat_gu_4s.mp4` (1280×720, 24fps, 4.02s, có tiếng; bản job_collect, nén nặng, 0.5 MB) |

Bản gốc chất lượng cao chưa lấy được: trình duyệt tích hợp đã bị đăng xuất khỏi Flow.

**Soát (qua khung hình 4 fps, chưa nghe):**
- **Đạt:** nghe với mặt lờ đờ → **trợn mắt lên thấy lòng trắng** ở khoảng 1.75–2.5s → mắt hạ xuống, đầu gật nhẹ. Thiết kế mặt, sừng, chuông cổ giữ đúng.
- **Lệch:**
  - Khung **rộng hơn yêu cầu**: lấy nửa thân trên, không phải cận từ ngực trở lên.
  - **Nền chưa xóa phông**: cây và bụi hoa còn khá nét.
  - **Thân trông như bò bốn chân**: lưng kéo ngang sang phải khung, trong khi Bò Bía đứng thẳng hai chân.
  - Sau khi gật, **mõm mấp máy** và có tiếng ở 2.9–4.0s, có thể Flow tự thêm tiếng "ừ ừ". Cần nghe lại.
- Tiếng câu ngoài khung "Rau gì cũng được." nằm ở 0.54–1.50s.
