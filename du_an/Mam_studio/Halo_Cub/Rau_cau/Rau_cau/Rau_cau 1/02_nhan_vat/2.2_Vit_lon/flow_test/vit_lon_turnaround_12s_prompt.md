# Flow test — Vịt Lộn: thoại + turnaround 12s

> Session `#2_nhan_vat > 2.2_Vit_lon` — clip test nhân vật, **chưa khóa**, không phải cảnh chính thức của tập.
> Ngày: 2026-11-16
> Ảnh tham chiếu: [../tham_chieu/vit_lon_ref_01_tu_sheet_chung.jpg](../tham_chieu/vit_lon_ref_01_tu_sheet_chung.jpg), là hàng dưới (vịt) cắt từ `02_nhan_vat/3D_cow_character_concept_render_5e7e22e8.jpg`. Tin nhắn yêu cầu không kèm ảnh riêng, nên dùng ảnh này cho đến khi người dùng gửi ảnh khác.

---

## 1. Thiết lập

Giới hạn của Flow giống bản Bò Bía (xem `../../2.1_Bo_bia/flow_test/bo_bia_turnaround_12s_prompt.md`, mục 1): video không có khổ vuông, mỗi lần tạo tối đa 10s, Flow không nhận file âm thanh.

| | Shot A (0–4s) | Shot B (4–12s) |
|---|---|---|
| Chế độ | Ingredients, gắn `vit_lon_ref_01_tu_sheet_chung.jpg` | Ingredients, gắn cùng ảnh |
| Model | Omni 1.1 Flash | Omni 1.1 Flash |
| Độ dài | 4s | 8s |
| Tỷ lệ / độ phân giải | 16:9 / 720p | 16:9 / 720p |
| Credit (x1, bảng 2026-10-22) | 7 | 12 |

Hậu kỳ: nối A → B (cắt thẳng), crop giữa `720:720:280:0` về 1:1, 24 fps.

**Mỗi prompt viết trên một dòng.** Ô prompt của Flow coi xuống dòng là Enter, có thể gửi lệnh trước khi dán xong.

**Cập nhật 2026-11-16 (sau lượt chạy thử):** mắt **hạt cườm** và **không má hồng** đã khóa, nên cả hai prompt được siết lại (mắt đen đặc, một chấm sáng, không lòng trắng, không mắt to kiểu hoạt hình; má cùng màu lông tơ kem). Lượt chạy ở mục 3 dùng bản prompt cũ.

**Điểm sửa so với bản Bò Bía:** ở test Bò, máy quay nửa vòng sau chỉ trong ~0.5s. Bản này ghi rõ mốc góc máy theo giây (mỗi 2s quay 90°) để giữ tốc độ đều.

---

## 2. Prompt

### Shot A — 0–4s, cận trung, mặt khó chịu + thoại

```
4-second shot. Stylized 3D animated character, high-end feature-animation quality. Use the attached character sheet as the exact design reference: a small, round, fluffy duckling standing upright; soft pale cream-yellow down feathers; a thick, glossy, blue-black bowl-cut hairdo shaped like a helmet, with straight blunt bangs cut just above his eyes; tiny solid black bead eyes, glossy, each with one small highlight, no visible whites, never big cartoon eyes; no blush, his cheeks are the same cream down as the rest of his face; a small flat orange-yellow bill; short stubby wings at his sides; thin orange legs with webbed feet; a tiny tuft of tail feathers. Keep every design detail, proportion and color exactly as in the reference. Show a single duckling, not the four-view layout of the reference sheet, and no cow. SETTING: seamless pure white studio background, no guide lines, no visible floor line, soft even lighting. Nothing else in frame. FRAMING: medium close-up from the chest up, facing the camera, centered; his head and upper body fill most of the frame height, and his legs and feet are out of frame. Keep him and all of his action inside the central square of the 16:9 frame, because it will be cropped to 1:1. The camera makes one very slow, smooth, dramatic push-in toward his face across the whole shot. ANIMATION STYLE: stepped animation. He snaps from one key pose to the next and holds each pose briefly, with no smooth in-betweens, like animation on threes, while the camera moves smoothly. ACTION: 0.0–1.0s: a dead-serious, offended stare straight into the camera, eyelids lowered halfway over his bead eyes, bill pressed tight, completely still. 1.0–3.0s: he tilts his head slightly, leans in, and says slowly in Vietnamese, in a flat, low, deadpan young Southern Vietnamese male voice that is offended and a little sarcastic, with a short pause before the last word: "Khi dễ tao mậy." 3.0–4.0s: he snaps into a cocky side-eye glare with one wing on his hip, lets out a tiny scoff through his bill, and holds that pose. TONE: mock-serious and grave, a tiny fluffy duck acting like a tough guy, cheeky and sarcastic underneath. AUDIO: only his voice, the short scoff, a soft feather rustle on each pose snap. No music. No subtitles, no captions, no on-screen text, no logos.
```

### Shot B — 4–12s, toàn thân, máy quay vòng 360°

```
8-second shot. The same character from the attached reference sheet: a small, round, fluffy duckling standing upright, soft pale cream-yellow down feathers, a thick glossy blue-black bowl-cut hairdo shaped like a helmet with straight blunt bangs just above his eyes, tiny solid black bead eyes with one small highlight and no visible whites, never big cartoon eyes, no blush on his cheeks, a small flat orange-yellow bill, short stubby wings, thin orange legs with webbed feet, a tiny tuft of tail feathers. Keep his design, proportions and colors exactly as in the reference. Show a single duckling, not the four-view layout of the reference sheet, and no cow. SETTING: seamless pure white studio background, no guide lines, soft even lighting, soft contact shadow under his feet. Nothing else in frame. CAMERA: full-body wide shot, centered, at his mid-body height. The camera makes exactly one smooth, continuous 360-degree orbit around him at a perfectly constant speed, 90 degrees every 2 seconds: front view at 0s, his side at 2s, his back at 4s, his other side at 6s, and front view again at 8s, ending where it started. Perfectly smooth camera motion, no speeding up, no pauses, no cuts, no shake. Keep his whole body, including the hair, bill and webbed feet, inside the central square of the 16:9 frame with some margin, because it will be cropped to 1:1. ANIMATION STYLE: stepped animation for the character only. He snaps between key poses and holds each one briefly, with no smooth in-betweens, while the camera keeps moving smoothly. He stays in place with his feet planted and does not turn to follow the camera. POSES, IN ORDER: (1) wings on hips, chest puffed out, a serious, offended glare; (2) lifts his bill and turns his head away with a dismissive scoff; (3) flicks his bangs with one wing tip, smug and unimpressed; (4) while the camera is behind him, a tiny dismissive shake of his tail feathers; (5) back at the front, wings crossed, a deadpan, unimpressed stare at the camera, holding this pose to the end. TONE: mock-serious, grave, cheeky. AUDIO: an occasional short scoff, a soft feather rustle on each pose change, light webbed-foot pats. No dialogue. No music. No subtitles, no captions, no on-screen text, no logos.
```

---

## 3. Kết quả chạy thử (2026-11-16)

Flow project `ce0c8123-418c-46c3-ad2f-5ecb51e601c1` (dùng chung với test Bò Bía). Ảnh tham chiếu tải lên: media `4352ca77-fac9-4e2f-a6e3-e9719a933ce4`.

| Job | Thiết lập | Credit | File |
|---|---|---|---|
| `rau_cau_2-2_vitlon_shotA_01` | Omni 1.1 Flash, Ingredients, 4s, 720p, 16:9 | 7 | `vit_lon_shotA_4s_raw.mp4` (1280×720, 24fps, 3.97s, có tiếng) |
| `rau_cau_2-2_vitlon_shotB_01` | Omni 1.1 Flash, Ingredients, 8s, 720p, 16:9 | 12 | `vit_lon_shotB_8s_raw.mp4` (1280×720, 24fps, 8.01s, có tiếng) |
| Ghép | A + B cắt thẳng, crop giữa `720:720:280:0` | 0 | `vit_lon_test_12s_1x1.mp4` (720×720) và `vit_lon_test_12s_16x9.mp4` (1280×720), 11.98s, 24fps |

Số dư Flow: 285 → 266 (19 credit, đúng giá báo).

**Nhận xét (xem qua khung hình, chưa nghe):**
- **Giữ thiết kế:** tóc cắt bát đen bóng, mỏ cam, lông tơ kem, chân màng cam đều đúng. Riêng **Shot A có lệch nhẹ**: Flow thêm má hồng, và mắt to tròn có lòng trắng thay vì mắt hạt cườm đen như tham chiếu. Shot B gần tham chiếu hơn.
- **Shot A:** khung hình rộng hơn yêu cầu (lấy toàn thân thay vì từ ngực trở lên); đẩy máy chậm có, thấy rõ ở cuối shot. Biểu cảm theo thứ tự: nhìn thẳng → nheo mắt khó chịu → nói → liếc ngang, một cánh chống hông. Tiếng nói nằm trong khoảng 1.4–2.5s (khoảng 1.1s, vừa đủ 4 tiếng), có tiếng "hừ" ngắn ở 3.3s. **Chưa kiểm tra được chữ**, bạn cần nghe lại.
- **Shot B:** đủ các tư thế (chống hông, hếch mỏ quay đi, vuốt tóc mái, khoanh cánh). **Máy quay đều hơn hẳn bản Bò**: góc sau đúng giây 4, nhưng về lại chính diện sớm (~6.5s) rồi đứng yên đến hết. Cách ghi mốc góc theo giây có tác dụng.
- Crop 1:1 vừa đủ, vịt nằm gọn giữa khung.

### Chạy lại Shot A (v2, 2026-11-16) sau khi khóa mắt hạt cườm và bỏ má hồng

| Job | Thiết lập | Credit | File |
|---|---|---|---|
| `rau_cau_2-2_vitlon_shotA_02` | như Shot A cũ; prompt siết mắt + má, khung từ ngực trở lên, bỏ bóng đổ dưới chân | 7 | `vit_lon_shotA_4s_raw_v2.mp4` (1280×720, 24fps, 3.97s, có tiếng) |

Số dư Flow: 266 → 259.

**Kết quả: chưa đạt khóa.**
- **Mắt vẫn sai:** Flow vẫn vẽ mắt hạnh nhân có mí, lòng trắng và tròng nâu, kiểu mắt người, nhất là khi nheo hoặc liếc. Không phải mắt hạt cườm.
- **Má hồng vẫn còn**, nhạt hơn bản cũ nhưng vẫn thấy.
- Khung hình tốt hơn: gần hơn, chân gần như ra khỏi khung, đẩy máy rõ. Tiếng nói ở 1.7–2.7s, tiếng "hừ" ở 3.1–3.5s.
- **Nguyên nhân có thể:** (1) ảnh tham chiếu là sheet 4 góc, mặt vịt rất nhỏ nên Flow ít bám chi tiết mắt; (2) các chỉ dẫn diễn xuất (hạ mí, liếc ngang, nheo) kéo model về mắt biểu cảm kiểu người.
- Không ghép lại bản 12s vì Shot A v2 chưa đạt khóa.

### Bước tiếp theo (2026-11-16)

- Người dùng gửi **concept chuẩn** của Vịt Lộn: sheet 4 góc (mặt to, rõ hơn) và sheet 6 biểu cảm (cười = mắt vòng cung, cau mày = nếp lông chữ V, ngạc nhiên = mắt to hơn nhưng vẫn đen bóng). Lần chạy sau dùng **hai ảnh này làm ingredient** thay cho `vit_lon_ref_01_tu_sheet_chung.jpg`, và đổi chỉ dẫn diễn xuất theo cách diễn mắt trong sheet biểu cảm.
- Thử tạo ảnh khung đầu bằng gen_i2i (job `rau_cau_2-2_vitlon_frameA_01`) **thất bại, không tốn gì**: công cụ chỉ nhận ảnh tham chiếu là file trên máy, không nhận media ID của Flow.

### Shot A v3 — theo concept chuẩn (đã chạy 2026-11-16, ĐẠT khóa)

**Kết quả:**

| Job | Thiết lập | Credit | File |
|---|---|---|---|
| `rau_cau_2-2_vitlon_shotA_03` | Ingredients: 2 ảnh concept (media `7ae95345-…` 4 góc, `89ab569c-…` biểu cảm), Omni 1.1 Flash, 4s, 720p, 16:9 | 7 | `vit_lon_shotA_4s_raw_v3.mp4` (1280×720, 24fps, 4.03s, có tiếng) |
| Ghép | A v3 + Shot B cũ, crop giữa `720:720:280:0` | 0 | `vit_lon_test_12s_1x1_v3.mp4` (720×720) và `vit_lon_test_12s_16x9_v3.mp4` (1280×720), 12.04s, 24fps |

- **Mắt hạt cườm đúng ở mọi khung:** đen đặc, có chấm sáng, không lòng trắng. Cau mày có nếp lông chữ V; khi liếc thì lông tơ che bớt phía trên mắt, đúng như sheet biểu cảm. **Không có má hồng.**
- Khung hình: giây 0–1 còn thấy chân rồi đẩy máy vào từ ngực trở lên. Biểu cảm theo thứ tự bình thường → cau mày + nói → liếc ngang, chống cánh.
- Tiếng nói ở 1.95–2.89s, tiếng "hừ" ở 3.45–3.64s. Chưa kiểm tra được chữ.
- **Cách lấy file:** hồ sơ gflow bị script `run_flow_v7.sh` của dự án khác giữ liên tục, nên clip được tải qua trình duyệt tích hợp của ứng dụng (đăng nhập Google), bằng link có chữ ký của video trên `flow-content.google`. Sau đó `job_collect` đã settle job trong ledger (DONE, 7 credit, số dư 259 → 252). Bản job_collect tải về (`google-flow-mcp/out/428bf597-…_baa7e59d.mp4`, 0.44 MB) nén nặng hơn; file trong thư mục này là bản gốc từ CDN (1.84 MB), nên giữ bản này.
- Shot B trong bản ghép là bản cũ (ảnh tham chiếu cũ, mắt gần đúng, chân ngắn hơn concept mới). Muốn đồng bộ thì chạy lại Shot B với 2 ảnh concept (12 credit).

**Prompt đã dùng:**

Ingredients: `../tham_chieu/Duck_character_turnaround_sheet_3af3b1fe.jpg` (4 góc) + `../tham_chieu/Duck_character_turnaround_sheet_ebd7d6f6.jpg` (biểu cảm). Omni 1.1 Flash, 4s, 720p, 16:9, 7 credit.

Khác v2: hai ảnh concept mới thay ảnh cũ; bỏ "hạ mí", "nheo"; mỗi nhịp diễn xuất trỏ thẳng vào một ô của sheet biểu cảm (bình thường → cau mày chữ V → liếc ngang).

```
4-second shot. Stylized 3D animated character, high-end feature-animation quality. The two attached images are the exact design of this duckling: the first is his four-view turnaround, the second is his expression sheet. Match them exactly: a small, round, fluffy duckling standing upright; soft pale cream-yellow down feathers; a thick, glossy, navy-black bowl-cut hairdo shaped like a helmet, with straight blunt bangs just above his eyes; two tiny solid black bead eyes, glossy, each with one small highlight, no eye whites, no colored iris, no human eyelids, never big cartoon eyes; no blush, his cheeks are the same cream down as the rest of his face; a small flat orange-yellow bill; short stubby wings; thin orange legs with large webbed feet. His eyes always stay bead eyes; he shows emotion only the way the expression sheet does, with the fluffy down around his eyes, his head angle, his bill and his wings. Show a single duckling, not the layout of the reference sheets. SETTING: seamless pure white studio background, no visible floor line, soft even lighting. Nothing else in frame. FRAMING: medium close-up from the chest up, facing the camera, centered; his head and upper body fill most of the frame height, and his legs and feet are out of frame. Keep him and all of his action inside the central square of the 16:9 frame, because it will be cropped to 1:1. The camera makes one very slow, smooth, dramatic push-in toward his face across the whole shot. ANIMATION STYLE: stepped animation. He snaps from one key pose to the next and holds each pose briefly, with no smooth in-betweens, like animation on threes, while the camera moves smoothly. ACTION: 0.0–1.0s: the neutral face from the expression sheet, dead-serious, bill shut, staring straight into the camera, completely still. 1.0–3.0s: he snaps into the frowning face from the expression sheet, a V-shaped furrow in the down between his bead eyes, leans in slightly and says slowly in Vietnamese, in a flat, low, deadpan young Southern Vietnamese male voice that is offended and a little sarcastic, with a short pause before the last word: "Khi dễ tao mậy." 3.0–4.0s: he snaps into the side-glare face from the expression sheet, head turned three-quarters, the fluffy down covering the top of his bead eyes, bill turned away, one wing on his hip, lets out a tiny scoff through his bill, and holds that pose. TONE: mock-serious and grave, a tiny fluffy duck acting like a tough guy, cheeky and sarcastic underneath. AUDIO: only his voice, the short scoff, a soft feather rustle on each pose snap. No music. No subtitles, no captions, no on-screen text, no logos.
```

## 4. Lưu ý đối chiếu khóa

1. **Âm thanh gốc:** như bản Bò Bía. Flow tự tạo giọng mới; ghép tiếng clip gốc vào sau sẽ trái khóa bản quyền 1.1 ("không dùng hình, tiếng hay phụ đề gốc").
2. **Câu thoại** "Khi dễ tao mậy." gần như trùng phụ đề gốc ở shot S02 ("khi dễ tao mạy"). Khóa 1.1 yêu cầu viết lại bằng câu chữ riêng. Dùng được cho clip test nội bộ; muốn đưa vào tập thì cần #1 duyệt ở 1.3.
3. **Đẩy máy chậm ở Shot A** là cách tôi thể hiện chữ "nghiêm trọng", bạn không yêu cầu. Muốn máy đứng yên như bản Bò thì đổi câu camera thành `Locked-off camera.`
4. **Ảnh tham chiếu** có đường kẻ ngang trên nền; prompt đã dặn nền trắng trơn, không có đường kẻ.
