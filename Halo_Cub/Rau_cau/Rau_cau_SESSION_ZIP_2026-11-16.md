# SESSION ZIP — Mam_Studio / Halo_Cub / Tập 1 `Rau_cau`

> Bản nén toàn bộ phiên làm việc, chốt lúc 2026-11-16 ~14:00.
> Dùng để nạp lại ngữ cảnh: dán hoặc cho phiên mới đọc file này trước, rồi đọc `PROJECT_INDEX.md`.
> **Nguồn sự thật vẫn là `PROJECT_INDEX.md`.** Nếu hai file lệch nhau, tin `PROJECT_INDEX.md`.
> Thư mục gốc: `E:\MikeVee\Freelancer\Hoat hinh AI\Mam_studio\` · Thư mục tập: `Halo_Cub\Rau_cau\`

---

## 1. Vai trò và quy tắc

- Claude là **Production Coordinator**. Trả lời bằng tiếng Việt.
- Quy trình gồm **6 Session**, mỗi Session có 3 sub-session: `#1_kich_ban`, `#2_nhan_vat`, `#3_moi_truong`, `#4_sound`, `#5_blender`, `#6_render`.
- **Quy tắc bắt buộc:**
  1. **Cô lập phạm vi:** chỉ làm đúng Session hoặc sub-session đang mở. Không sửa thông số đã `[LOCKED]` khi chưa được yêu cầu.
  2. **Không suy diễn:** thiếu dữ liệu đầu vào thì hỏi lại trước khi viết nội dung hoặc script.
  3. **Lock & Handoff:** xong mỗi sub-session thì xuất khối `[LOCKED]` / `[ASSETS / OUTPUT]` / `[NEXT HANDOFF]` và ghi vào `PROJECT_INDEX.md`.
  4. **Điều hướng:** `Vào #N > N.x` để chuyển ngữ cảnh và nhắc lại các khóa liên quan. `[STATUS]` để hiện bảng tiến độ (`[ ]` chưa làm, `[/]` đang làm, `[x]` đã khóa).
  5. **Phiên song song:** `PROJECT_INDEX.md` dùng chung. Đọc lại ngay trước khi sửa, chỉ sửa dòng của Session mình, không ghi đè cả file, không sửa thư mục của Session khác.
- **Quy tắc người dùng thêm vào giữa chừng:** kịch bản phải **bám sát clip gốc**. Không tự thêm gag, hướng diễn đạt, chi tiết liền mạch hay gợi ý cho Session khác. Viết gọn, dứt khoát, hài.

---

## 2. Brief đã khóa

| Mục | Giá trị |
|---|---|
| Dự án / Series / Tập | `Mam_Studio` / `Halo_Cub` / Tập 1 `Rau_cau` |
| Mục tiêu | Clip hài ngắn theo series, đăng YouTube, TikTok, mạng xã hội |
| Khung hình | Ngang **16:9**, giữ safe zone để crop dọc về sau |
| FPS | **24** |
| Thời lượng | Khung 15–30s. Đã khóa **431 frame = 17.96s** (10 shot `f1–395` + end card `f396–431`) |

---

## 3. Cấu trúc phiên trong app

Phiên lớn mang **tên tập** chỉ để điều phối. Cả **#1–#6 là phiên con riêng**, lồng dưới phiên lớn, nằm trong nhóm sidebar **"Halo_Cub — Rau_cau"** sắp theo tên.

| Phiên | ID | Ghi chú |
|---|---|---|
| **Rau_cau** (phiên lớn) | `local_0015f6b4-8c0b-4e8d-a69b-853c851df4ee` | Điều phối, `[STATUS]`, chuyển giao giữa các Session |
| #1_kich_ban — Rau_cau | `local_19b5c080-d697-4921-8441-2052813da75b` | Đã khóa xong 1.1, 1.2, 1.3 |
| #2_nhan_vat — Rau_cau | `local_06787c3a-79ce-42d3-b381-044c284cebdd` | Đang làm 2.1 Bò Bía, 2.2 Vịt Lộn |
| #3_moi_truong — Rau_cau | `local_29503b8d-7360-490c-92a3-6d77d91ae8c6` | Đang làm 3.1 và storyboard |
| #4_sound — Rau_cau | `local_42176c21-d5fa-4d50-8663-3c938bfef4ca` | Chưa làm, đã đọc brief |
| #5_blender — Rau_cau | `local_96755a0e-255c-491f-83fb-aa641fcaea4d` | Chưa làm, đã đọc brief |
| #6_render — Rau_cau | `local_60710b04-3405-4e75-9675-b5466f61f6ef` | Chưa làm, đã đọc brief và cấu hình máy |

**Môi trường:** Windows 11; RTX 4070 SUPER 12 GB; Blender 4.0–4.5 (có Blender MCP); FFmpeg 9.0.2; Google Flow MCP (tài khoản Pro); không có Python, không có công cụ chuyển giọng nói thành văn bản. Skill dự án: `ve-storyboard-phim-ngan`.

---

## 4. Bảng tiến độ

| Session | Sub-session | Trạng thái |
|---|---|---|
| #1_kich_ban | 1.1 ý tưởng/logline · 1.2 shotlist · 1.3 thoại và nhịp | `[x]` `[x]` `[x]` |
| #2_nhan_vat | 2.1 Bò Bía · 2.2 Vịt Lộn · 2.3 asset và rig | `[/]` `[/]` `[ ]` |
| #3_moi_truong | 3.1 bố cục và đạo cụ · 3.2 ánh sáng và màu · 3.3 camera và khung hình | `[/]` `[ ]` `[ ]` |
| #4_sound | 4.1 voice · 4.2 BGM · 4.3 SFX | `[ ]` `[ ]` `[ ]` |
| #5_blender | 5.1 blockout/previs · 5.2 animation · 5.3 shading/lighting | `[ ]` `[ ]` `[ ]` |
| #6_render | 6.1 cấu hình render · 6.2 hậu kỳ · 6.3 QA và xuất bản | `[ ]` `[ ]` `[ ]` |

_#2 đã được người dùng đổi cấu trúc: mỗi nhân vật một sub-session (2.1 = Bò Bía, 2.2 = Vịt Lộn), thay cho 2.1 concept / 2.2 biểu cảm cũ._

---

## 5. #1_kich_ban — ĐÃ KHÓA XONG

**Clip tham chiếu:** `E:\MikeVee\Freelancer\Hoat hinh AI\Rau_cau_2\Requirement\1793605735827_8901268816331304868_8901268816331304868.mp4`. Đây là cảnh phim nước ngoài lồng phụ đề tiếng Việt chế, của @just.thoanh. File 4:3, 30fps, 20.57s, trong đó khoảng 16.5s là nội dung.

**1.1 — các mục đã khóa**
- **Gag cốt lõi "rau câu cũng là rau":** bác sĩ dặn ăn nhiều rau, "rau gì cũng được" → Vịt chọn rau câu → Bò bóc mẽ → khoảng lặng → Bò xin ăn ké.
- **Cấu trúc 5 nhịp:** Setup → Build → Punch 1 chơi chữ → Khoảng lặng → Punch 2 đảo chiều.
- **A = Bò Bía** (con bò): hỏi vặn, bóc mẽ, rồi xin ăn ké.
- **B = Vịt Lộn** (con vịt): làm rau câu, tự hào, lách lời dặn, bị bóc mẽ thì ngượng.
- **Bối cảnh:** ngoài trời, sân vườn và bàn ăn. **Thông điệp:** thuần giải trí.
- **Ngôn ngữ:** giữ nguyên như clip, xưng "tao/mày", **giữ cả "Duma"** ở câu mở đầu.
- **Thoại:** nguyên văn phụ đề clip.
- **Hình và tiếng:** làm mới hoàn toàn. Rau câu phải xuất hiện trong hình.
- **Logline:** _"Được bác sĩ dặn 'ăn rau gì cũng được', Vịt Lộn chọn rau câu, còn Bò Bía, đứa định bóc mẽ, lại xin ăn ké."_

**1.2 — shotlist v4** (giữ nguyên hành động clip, chỉ đổi đồ nướng thành rau câu). Gồm 10 shot, 395 frame = 16.46s, cắt thẳng, một set.

| Shot | Frame | Khung | Hành động | Thoại |
|---|---|---|---|---|
| S01 | f1–51 | Trung cảnh, máy đi theo | Bò đi vòng ra sau lưng Vịt đang làm rau câu | Bò: "Duma…" → "Biết làm rau câu luôn." |
| S02 | f52–86 | Hai nhân vật, ngang vai | Vịt nhấc khuôn, rau câu ra đĩa | Vịt: "Khi dễ tao mạy." |
| S03 | f87–109 | Cận Bò | Bò hỏi, nửa trêu | Bò: "Làm nhiều dữ he." |
| S04 | f110–169 | Cận Vịt | Vịt cười, giải thích tự tin | Vịt: "Ừ." → "Bác sĩ kêu tao…" → "…phải ăn rau nhiều vô." |
| S05 | f170–206 | Cận Bò | Bò nghe, nheo mắt nghi ngờ | Vịt (ngoài khung): "Rau gì cũng được." |
| S06 | f207–230 | Cận Vịt | Vịt nói tiếp, nghiêm túc hơn | Vịt: "Phải ăn nhiều vô." |
| S07 | f231–260 | Cận Bò | Bò bóc mẽ | Bò: "Cái mày chọn rau câu?" |
| S08 | f261–286 | Cận Vịt, cúi | Vịt lấy cánh che mỏ, đang nhai, ngượng | Vịt: "Uhuh." |
| S09 | f287–331 | Qua vai Bò | Bò im lặng, nhìn ra xa rồi cúi xuống | — |
| S10 | f332–395 | Cận Bò, cúi | Bò im lặng, rồi mỉm cười | Bò: "Lát cho miếng nha." → Vịt (ngoài khung): "Ok." |

- **Nhịp hài:** Setup f1–86 · Build f87–230 · Punch 1 f231–286 · Khoảng lặng f287–360 · Punch 2 f361–395.
- **Rau câu trong cảnh:** khối rau câu Vịt nhấc khuôn ra ở S02, và vài cục nhỏ cạnh nồi.

**1.3 — thoại và nhịp.** Mốc frame đo từ phụ đề clip, sai số ±1 frame. Khi thu giọng được lệch ±3 frame nhưng không vượt điểm cắt shot.

| Mã | Người nói | Thoại | Frame |
|---|---|---|---|
| L01 | Bò | "Duma…" | f1–15 |
| L02 | Bò | "Biết làm rau câu luôn." | f16–49 |
| L03 | Vịt | "Khi dễ tao mạy." _(là "mạy", không phải "mậy")_ | f53–80 |
| L04 | Bò | "Làm nhiều dữ he." | f88–106 |
| L05 | Vịt | "Ừ." | f113–124 |
| L06 | Vịt | "Bác sĩ kêu tao…" | f129–143 |
| L07 | Vịt | "…phải ăn rau nhiều vô." | f145–168 |
| L08 | Vịt, ngoài khung | "Rau gì cũng được." | f184–206 |
| L09 | Vịt | "Phải ăn nhiều vô." | f209–228 |
| L10 | Bò | "Cái mày chọn rau câu?" | f237–260 |
| L11 | Vịt | "Uhuh." | f268–280 |
| — | — | _(khoảng lặng)_ | f281–364 |
| L12 | Bò | "Lát cho miếng nha." | f365–383 |
| L13 | Vịt, ngoài khung | "Ok." | f384–395 |

- **Phụ đề trên hình:** chữ trắng viết thường, đặt cạnh người nói, hiện đúng frame từng câu.
- **End card** `f396–431`: logo Halo_Cub và chữ "Tập 1: Rau câu". **Logo chưa có file.**
- **Lưu ý xuất bản (cho #6):** có chửi thề nên phải kiểm tra cài đặt độ tuổi, không đánh dấu "dành cho trẻ em". Thoại lấy từ phụ đề chế của @just.thoanh, nên cân nhắc ghi credit ý tưởng.

---

## 6. #2_nhan_vat — ĐANG LÀM

**Đã khóa (Vịt Lộn, 2.2)**
- **Concept chuẩn:** `2.2_Vit_lon/tham_chieu/Duck_character_turnaround_sheet_3af3b1fe.jpg` (sheet 4 góc) và `...ebd7d6f6.jpg` (sheet 6 biểu cảm, dù tên file ghi "turnaround").
- **Mắt hạt cườm:** nhỏ, tròn, đen bóng, có một chấm sáng; không lòng trắng, không tròng màu, không mí kiểu người. Cười thì mắt thành "^ ^"; liếc thì lông tơ che bớt mắt; cau mày thì lông nhíu chữ V; ngạc nhiên thì mắt to hơn một chút.
- **Không có má hồng.** Mặt chỉ một màu lông tơ kem.
- **Biểu cảm ở S02** ("Khi dễ tao mạy"): theo clip ref, tức là tự hào, vênh, pha chút giả vờ phật ý.

**Chưa khóa / tham chiếu**
- **Bò Bía:** `2.1_Bo_bia/tham_chieu/bo_bia_turnaround_ref_01.jpg` (3D lông xù, đứng 2 chân, mắt lờ đờ) và `bo_bia_ref_02_tu_sheet_chung.jpg` (mắt mở hơn, lông xám hơn). Chưa chọn bản chuẩn.
- **Danh sách biểu cảm theo shot (nháp):** `02_nhan_vat/bieu_cam/bieu_cam_theo_kich_ban.md`, gồm B00–B08 cho Bò và V00–V05 cho Vịt. Hai sheet biểu cảm chưa render vì đang chờ Flow.
- **Clip test Flow:** Bò 12s (19 credit); Vịt 12s (19 credit), Shot A v2 (7 credit, chưa đạt) và **Shot A v3 (7 credit, đạt khóa mắt và má)**. **Tổng đã tiêu 52 credit Flow.**
- **Bài học:** muốn Flow giữ đúng mắt thì phải gắn sheet biểu cảm làm ingredient và trỏ từng nhịp diễn vào một ô của sheet.

**Câu hỏi chờ người dùng**
- Phong cách 3D chính thức của Bò.
- Mức nhân hóa.
- Tỷ lệ Bò so với Vịt (cần cho #3).
- Độ tuổi khán giả.
- Bảng màu series, trang phục, kiểu bề mặt lông.
- Hướng asset cho 2.3.
- Bầu vú ở ảnh Bò: giữ làm nét hài hay bỏ?
- Ảnh chuẩn của Bò là bản nào?
- Expression sheet đặt trong thư mục từng nhân vật hay gộp vào 2.3?

---

## 7. #3_moi_truong — ĐANG LÀM

**Đã khóa (3.1)**
- **Bố cục theo ảnh tham chiếu 01**, không lật gương: bếp chữ L bên phải, lối sân vườn và mái kính bên trái, bàn ăn dài ở giữa, cửa sau ở cuối lối đá.
- **Kiểu bối cảnh:** bếp-ăn **bán ngoài trời**, có mái che, một bên mở ra sân vườn. Người dùng xác nhận vẫn khớp khóa "ngoài trời" của #1.

**Bản nháp (chưa khóa)**
- **Blockout `03_moi_truong/3.1_blockout_moi_truong.blend`:** 1 unit = 1 m, 85 object, 41 material.
  - Rau câu: 4 cục nhỏ cạnh nồi; khối rau câu trên đĩa trước mặt Vịt có hai trạng thái, `COL_RC_TrangThai_S01` (khuôn úp) và `COL_RC_TrangThai_TuS02` (đã ra khuôn).
  - Có dấu sàn chỗ đứng của nhân vật và 4 camera xem trước `CAM_PREV_*`. Chưa có đèn.
  - Mô tả chi tiết: `3.1_bo_cuc_va_dao_cu_NHAP.md`. Ảnh lineup: `3.1_lineup/`.
- **Storyboard** (`03_moi_truong/storyboard/`):
  - Đủ 10 khung blockout S01–S10.
  - **Flow đã render 7/10 panel (S01–S07)**. S08–S10 chưa render vì đang chờ Flow.
  - Kèm `storyboard_bang_panel_NHAP.md`, `manifest.json`, `storyboard_rau_cau.blend` và ảnh tham chiếu trong `refs/`.
  - Render bằng `gen_i2i`, 0 credit. Project Flow: `808a0bcc-1a54-4958-a012-d76f8a1984fa`.
- **Skill `ve-storyboard-phim-ngan`** (`Mam_studio/.claude/skills/`): đi từ shotlist → camera và hình nộm trong blockout Blender → Flow `gen_i2i` → ghép bảng PNG bằng `ghep_storyboard.ps1`.

**Câu hỏi chờ người dùng**
- Ở S03–S10 nhân vật đứng hay ngồi.
- Duyệt chỗ đứng: Vịt ở cạnh phải bàn, Bò sau lưng bên trái Vịt, Bò đi từ cửa phòng khách vào ở S01.
- Góc qua vai Bò ở S09 thấy gì.
- Chiều cao tạm cho hình nộm.
- **Cần từ #2:** chiều cao và tỷ lệ nhân vật. Bàn nháp đang cao 0.95 m, ghế đẩu 0.69 m.

---

## 8. #4_sound · #5_blender · #6_render — CHƯA LÀM

Cả ba đã đọc brief và đang chờ đầu vào.
- **#4:** thu hoặc tạo giọng theo bảng 1.3; SFX theo bảng frame. Tông thoại: bạn thân cà khịa.
- **#5:** blockout một set, 10 camera `f1–395`, khớp khẩu hình theo frame (L08 và L13 nói ngoài khung). Cần 3.1, 3.3, 2.x và #4.
- **#6:** phụ đề và end card; bản crop dọc phải dời phụ đề vào trong khung; kiểm tra cài đặt độ tuổi. Cần logo Halo_Cub.

---

## 9. Vướng mắc hiện tại

1. **Flow đang bị chiếm.** Script `run_flow_v7.sh` của một dự án khác (có vẻ là previz Toyota) dùng chung hồ sơ Chrome của Flow, chạy liên tục từ 12:23. Phiên của Rau_cau không tự dừng script này.
   - Thứ tự đã thống nhất khi Flow rảnh: #3 render nốt S08–S10, rồi nhắn #2 dùng Flow 2 lượt để vẽ 2 sheet biểu cảm.
2. **Logo Halo_Cub** cho end card chưa có. Người dùng cung cấp, hoặc chỉ định Session làm.
3. **Thư mục lạ `Halo_Cub/Rau_cau/Rau_cau/`:** vault Obsidian, 382 file, có bản sao dự án lồng nhiều tầng (`Rau_cau/Rau_cau/Rau_cau/...`) và file của dự án Toyota. Thư mục này không thuộc cấu trúc 6 Session và chưa phiên nào động tới. Người dùng nên kiểm tra.

---

## 10. Bản đồ file chính (thư mục `Halo_Cub/Rau_cau/`)

Bản nén file: `Halo_Cub/Rau_cau_SESSION_ZIP_2026-11-16.zip`. Gồm toàn bộ `Halo_Cub/Rau_cau/` (trừ thư mục lạ `Rau_cau/Rau_cau/`) và skill `.claude/skills/ve-storyboard-phim-ngan/`.

```
PROJECT_INDEX.md                      ← nguồn sự thật
Rau_cau_SESSION_ZIP_2026-11-16.md     ← file này
01_kich_ban/
  1.1_y_tuong_logline.md              ← nguồn khóa 1.1
  1.1_phan_tich_clip_tham_chieu.md    ← phân tích clip (tham khảo)
  1.2_phan_canh_shotlist.md           ← shotlist v4
  1.3_thoai_va_nhip.md
  tham_chieu/keyframes_S01-S10.jpg
02_nhan_vat/
  2.1_Bo_bia/{tham_chieu, flow_test}/
  2.2_Vit_lon/{tham_chieu, flow_test}/   ← concept chuẩn + Shot A v3
  bieu_cam/bieu_cam_theo_kich_ban.md
03_moi_truong/
  3.1_blockout_moi_truong.blend
  3.1_bo_cuc_va_dao_cu_NHAP.md
  3.1_lineup/  tham_chieu/
  storyboard/{blockout, flow, refs}/ + storyboard_rau_cau.blend + manifest.json
04_sound/  05_blender/  06_render/    ← còn trống
```

---

## 11. Nạp lại ở phiên mới

1. Đọc file này, rồi đọc `PROJECT_INDEX.md` (bản mới nhất).
2. Gõ `[STATUS]` để xem tiến độ, hoặc `Vào #N > N.x` để vào đúng sub-session.
3. Việc nên làm tiếp:
   - Gỡ vướng Flow.
   - #2 chốt ảnh chuẩn và tỷ lệ của Bò Bía.
   - #3 render S08–S10 rồi khóa 3.1.
   - Mở 3.2, 3.3 và #4.
