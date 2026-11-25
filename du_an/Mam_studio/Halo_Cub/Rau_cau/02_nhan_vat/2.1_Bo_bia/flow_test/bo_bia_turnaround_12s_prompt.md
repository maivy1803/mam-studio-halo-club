# Flow test — Bò Bía: thoại + turnaround 12s

> Session `#2_nhan_vat` — clip test nhân vật, **không phải sub-session đã khóa**, không phải cảnh chính thức của tập.
> Ngày: 2026-11-16
> Ảnh tham chiếu: [../tham_chieu/bo_bia_turnaround_ref_01.jpg](../tham_chieu/bo_bia_turnaround_ref_01.jpg) (sheet 4 góc: trước, 3/4, nghiêng, sau)

---

## 1. Giới hạn của Flow ảnh hưởng đến yêu cầu

Theo bảng giá khảo sát ngày 2026-10-22; giá thật lấy theo dòng giá trên Flow lúc bấm tạo.

| Yêu cầu | Flow làm được không | Cách xử lý |
|---|---|---|
| Video vuông 1:1 | Không. Video chỉ có `16:9` và `9:16` | Tạo `16:9`, giữ nhân vật trong ô vuông giữa khung, crop 1:1 khi hậu kỳ (720×720) |
| 12 giây | Không trong 1 lần tạo. Omni 1.1 Flash: 4/6/8/10s; Veo 3.1: chỉ 8s | Tách 2 shot đúng điểm cắt ở giây 4: **Shot A 4s + Shot B 8s = 12s** |
| Giữ thiết kế từ ảnh | Có, dùng chế độ **Ingredients** | Gắn ảnh sheet làm ingredient. Không dùng sheet làm khung đầu (Frames), vì video sẽ mở bằng 4 con bò |
| Âm thanh của clip gốc | Không. Flow không nhận file âm thanh, nó tự tạo giọng mới | Prompt mô tả một giọng mới. Xem mục 4 về khóa bản quyền |

## 2. Thiết lập

| | Shot A (0–4s) | Shot B (4–12s) |
|---|---|---|
| Chế độ | Ingredients, gắn `bo_bia_turnaround_ref_01.jpg` | Ingredients, gắn cùng ảnh |
| Model | Omni 1.1 Flash | Omni 1.1 Flash (hoặc Veo 3.1 Fast nếu muốn chất lượng cao hơn) |
| Độ dài | 4s | 8s |
| Tỷ lệ | 16:9 | 16:9 |
| Độ phân giải | 720p | 720p |
| Credit (x1) | 7 | 12 (Veo 3.1 Fast: 20) |

Hậu kỳ: nối A → B (cắt thẳng), crop giữa về 1:1, xuất 24 fps theo khóa dự án.

---

## 3. Prompt

### Shot A — 0–4s, cận trung, thoại + cười

```
4-second shot. Stylized 3D animated character, high-end feature-animation quality. Use the attached character sheet as the exact design reference: a chubby, pear-shaped Holstein cow standing upright on two short legs; dense fluffy plush fur, cream-white with irregular black patches; black head with a white blaze down the face; big floppy black ears with pink insides; short curved cream horns with a small black tuft of hair between them; heavy, half-closed droopy eyelids over pale eyes; wide mauve-pink muzzle; worn brown leather collar with a small brass cowbell; pink udder; short stubby arms ending in dark gray hooves; thin tail with a black tuft. Keep every design detail, proportion and color exactly as in the reference. Show a single cow, not the four-view layout of the reference sheet.

Setting: seamless pure white studio background, no visible floor line, soft even lighting, soft contact shadow beneath him. Nothing else in frame.

Framing: medium close-up from the waist up, facing the camera, centered. Keep him and all of his action inside the central square of the 16:9 frame, because it will be cropped to 1:1. Locked-off camera.

Animation style: stepped animation. He snaps from one key pose to the next and holds each pose briefly, with no smooth in-betweens, like animation on threes.

Action:
0.0–0.7s: a bored, droopy-eyed stare at the camera, then he bursts into a dumb snorting laugh, nostrils flaring.
0.7–3.0s: he leans toward the camera, points a hoof at the viewer with a smug, mocking grin, and says in Vietnamese, laughing through the words, in a cheeky young Southern Vietnamese male voice, nasal and teasing: "Đụ má, biết làm rau câu luôn mày!"
3.0–4.0s: he throws his head back in a wheezing, goofy cackle, belly jiggling, cowbell clanking, and holds that pose.

Tone: dumb, cheeky, mocking buddy humor.
Audio: only his voice, snorty laughter, a cowbell clink on each pose snap, light fur rustle. No music. No subtitles, no captions, no on-screen text, no logos.
```

### Shot B — 4–12s, toàn thân, máy quay vòng 360°

```
8-second shot. The same character from the attached reference sheet: a chubby, pear-shaped Holstein cow standing upright on two short legs, dense fluffy cream-white plush fur with black patches, black head with a white face blaze, floppy black ears with pink insides, short curved cream horns, heavy droopy eyelids, wide mauve-pink muzzle, brown leather collar with a small brass cowbell, pink udder, stubby arms with dark gray hooves, thin tail with a black tuft. Keep his design, proportions and colors exactly as in the reference. Show a single cow, not the four-view layout of the reference sheet.

Setting: seamless pure white studio background, soft even lighting, soft contact shadow under his feet. Nothing else in frame.

Camera: full-body wide shot, centered, at mid-body height. The camera makes exactly one smooth, continuous 360-degree orbit around him at constant speed over the full 8 seconds: front, side, back, other side, and back to the front, ending where it started. Perfectly smooth camera motion, no cuts, no shake. Keep his whole body, including horns, ears and hooves, inside the central square of the 16:9 frame with some margin, because it will be cropped to 1:1.

Animation style: stepped animation for the character only. He snaps between key poses and holds each one briefly, with no smooth in-betweens, while the camera keeps moving smoothly. He stays in place with his feet planted and does not turn to follow the camera.

Poses, in order:
1. Hooves on hips, chest puffed out, smug droopy-eyed smirk.
2. A dumb shrug with a snorting laugh; the cowbell clinks.
3. Scratches his belly with one hoof, looking bored.
4. While the camera is behind him, he wiggles his butt and flicks his tufted tail.
5. Back at the front, arms crossed, a cocky half-lidded smirk at the camera; he holds this pose to the end.

Tone: dumb, cheeky, mocking.
Audio: occasional snorting chuckles, a cowbell clink on each pose change, light fur rustle. No dialogue. No music. No subtitles, no captions, no on-screen text, no logos.
```

### Phương án phụ — 1 lần tạo 10s

Nếu muốn tạo một lần: Omni 1.1 Flash, 10s, 16:9, Ingredients (15 credit). Ghép hai prompt trên thành một, thêm câu đầu `10-second video with one hard cut at 4.0s.`, đổi mốc Shot B thành `4.0–10.0s` và `over the remaining 6 seconds`. Tổng chỉ 10s, và model có thể không cắt đúng giây 4.

---

## 4. Kết quả chạy thử (2026-11-16)

Flow project `ce0c8123-418c-46c3-ad2f-5ecb51e601c1` (lưới Flow hiện tên "Nov 16 - 10:4Halo_Cub Rau_cau - 2.1 Bo Bia test2"). Prompt gửi đi dạng **một dòng** (Flow coi xuống dòng là Enter), nội dung như mục 3, các nhãn đoạn viết hoa (SETTING, FRAMING...).

| Job | Model / thiết lập | Credit | File |
|---|---|---|---|
| `rau_cau_2-1_bobia_shotA_01` | Omni 1.1 Flash, Ingredients, 4s, 720p, 16:9 | 7 | `bo_bia_shotA_4s_raw.mp4` (1280×720, 24fps, 3.97s, có tiếng) |
| `rau_cau_2-1_bobia_shotB_01` | Omni 1.1 Flash, Ingredients, 8s, 720p, 16:9 | 12 | `bo_bia_shotB_8s_raw.mp4` (1280×720, 24fps, 7.96s, có tiếng) |
| Ghép | A + B cắt thẳng, crop giữa `720:720:280:0` | 0 | `bo_bia_test_12s_1x1.mp4` (720×720) và `bo_bia_test_12s_16x9.mp4` (1280×720), 11.94s, 24fps |

Số dư Flow: 304 → 285 (19 credit, đúng giá báo).

**Nhận xét (xem qua khung hình, chưa nghe):**
- Giữ thiết kế tốt: sừng, mắt lờ đờ, chuông ở vòng cổ, bầu vú, đuôi chùm đen, lông xù. Chỉ có **vị trí đốm đen trên thân thay đổi giữa hai shot** → 2.1 cần khóa bản đồ đốm.
- Shot A: đủ chuỗi tư thế (lờ đờ → cười khẩy → chỉ tay → ngửa cổ cười). Flow tự thêm vài vạch chuyển động kiểu 2D ở giây ~0.5. Tiếng có từ 0.9–2.8s và 3.2–4.0s, khớp nhịp câu thoại, nhưng **chưa kiểm tra được chữ**, bạn cần nghe lại.
- Shot B: đủ 5 tư thế (chống nạnh, nhún vai, gãi bụng, lắc mông lúc quay lưng, khoanh tay). **Máy quay vòng không đều**: nửa đầu mất ~5s, đứng ở góc sau ~1.2s, rồi quay nửa vòng còn lại trong ~0.5s (giây 6.0–6.5 của shot). Bóng đổ không đổi hướng, nên trông giống bàn xoay hơn là máy bay vòng.
- Crop 1:1 vừa đủ: sừng sát mép trên ở Shot A nhưng không bị cắt.

## 5. Lưu ý đối chiếu khóa

1. **Âm thanh gốc:** khóa bản quyền của 1.1 ghi "không dùng hình, tiếng hay phụ đề gốc". Prompt này dùng giọng mới do Flow tạo. Lấy tiếng clip gốc ghép vào sau sẽ trái khóa.
2. **Câu thoại:** "Đụ má, biết làm rau câu luôn mày!" gần như trùng phụ đề gốc ("duma" → "biết làm rau câu luôn"). Khóa 1.1 yêu cầu viết lại bằng câu chữ riêng, từ chửi thề cụ thể chốt ở 1.3. Dùng được cho clip test nội bộ; muốn đưa vào tập thì cần #1 chốt ở 1.3.
3. **Bộ lọc của Google:** Flow có thể chặn hoặc làm méo từ chửi thề, và giọng tiếng Việt có thể khớp môi chưa chuẩn. Nếu bị chặn: bỏ từ chửi khỏi prompt, cho nhân vật nói câu sạch, rồi lồng tiếng thật ở #4_sound.
4. **Câu hỏi cho 2.1:** ảnh tham chiếu có bầu vú (đặc điểm bò cái), trong khi Bò Bía được gọi là "him". Giữ bầu vú như một nét hài, hay bỏ đi?
