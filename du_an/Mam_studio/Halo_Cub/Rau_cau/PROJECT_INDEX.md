# PROJECT_INDEX — Mam_Studio / Halo_Cub / Tập 1: Rau_cau

> File trạng thái gốc của tập. Cập nhật sau mỗi phiên làm việc.
> Cập nhật lần cuối: 2026-11-24

---

## 0. PROJECT BRIEF (ĐÃ KHÓA)

| Mục | Giá trị |
|---|---|
| Dự án | `Mam_Studio` |
| Series / Chủ đề | `Halo_Cub` |
| Tập hiện tại | Tập 1 — `Rau_cau` |
| Mục tiêu | Clip hài hước, chuỗi tập phim ngắn |
| Nền tảng | YouTube, TikTok, mạng xã hội |
| Tỷ lệ khung hình | Ngang `16:9` (giữ safe zone để crop dọc về sau) |
| Thời lượng | `15–30s` / tập |
| FPS | `24` → tổng `360–720` frame cho `15–30s` |

---

## 1. BẢNG TIẾN ĐỘ

Chú thích: `[ ]` Chưa làm | `[/]` Đang làm | `[x]` Đã khóa

### #1_kich_ban — Kịch bản & Phân cảnh → `01_kich_ban/`
- [x] `1.1_y_tuong_logline` — tình huống hài cốt lõi, thông điệp, bối cảnh, FPS
- [x] `1.2_phan_canh_shotlist` — scene/shot, thời lượng (giây/frame), hành động, góc máy, chuyển cảnh
- [x] `1.3_thoai_va_nhip` — lời thoại, text hiển thị, timing theo shot

### #2_nhan_vat — Nhân vật & Tạo hình → `02_nhan_vat/`
- [/] `2.1_Bo_bia` — Bò Bía: ngoại hình, tỷ lệ, bảng màu, chất liệu, đặc điểm nhận diện → `02_nhan_vat/2.1_Bo_bia/` _(người dùng đổi cấu trúc 2026-11-16: mỗi nhân vật một sub-session)_
- [/] `2.2_Vit_lon` — Vịt Lộn: như trên → `02_nhan_vat/2.2_Vit_lon/` _(expression sheet và pose theo shot của 2.2 cũ: chờ người dùng chọn chỗ đặt)_
- [ ] `2.3_asset_va_rig` — model, rig, bone, prompt tham chiếu

### #3_moi_truong — Môi trường, Ánh sáng & Camera → `03_moi_truong/`
- [/] `3.1_bo_cuc_va_dao_cu` — không gian, tỷ lệ bối cảnh, props và vị trí _(blockout nháp từ ảnh tham chiếu người dùng, 2026-11-16)_
- [ ] `3.2_anh_sang_va_mau_sac` — nguồn sáng chính/phụ, mood màu, thời điểm trong ngày
- [ ] `3.3_camera_va_khung_hinh` — focal length, góc máy 16:9, safe zone

### #4_sound — Âm thanh & Nhịp điệu → `04_sound/`
- [x] `4.1_voice_over_thoai` — kịch bản thu/AI voice, tông giọng, tốc độ, timestamp _(khóa 2026-11-17, khóa lần 3 cùng ngày: giọng cắt từ clip ref f1–395, tách giọng bằng DeepFilterNet bản v3, ngoài đoạn thoại im, timing không đổi; chờ người dùng nghe)_
- [/] `4.2_nhac_nen_bgm` — thể loại, tiết tấu, điểm nhấn hài _(chờ người dùng gửi file nhạc nền)_
- [x] `4.3_hieu_ung_sfx` — bảng SFX theo mốc thời gian/frame _(khóa 2026-11-17: **không dùng**, người dùng bỏ toàn bộ âm thanh môi trường; bản tiếng chỉ có giọng và nhạc nền)_

### #5_blender — Dựng cảnh, Animation & Script bpy → `05_blender/`
- [x] `5.1_blockout_previs` — dựng thô bố cục, vị trí, camera thô _(khóa 2026-11-17: previs v001 theo storyboard v2 của #3)_
- [ ] `5.2_animation_va_chuyen_dong` — keyframe diễn xuất, biểu cảm, camera chi tiết
- [ ] `5.3_shading_lighting_setup` — vật liệu, ánh sáng, collection, tối ưu scene

### #6_render — Kết xuất, Hậu kỳ & Kiểm duyệt → `06_render/`
- [ ] `6.1_cau_hinh_render` — engine, samples, độ phân giải, định dạng, passes
- [/] `6.2_hau_ky_ghep_noi` — compositing, ghép âm thanh, cắt ghép _(bản 1080p v009: hình Seedance 2.5 nâng 1080p bằng KIE, phụ đề phía dưới, không chữ ghi chú, giọng tách v3, không âm thanh môi trường; chờ nhạc nền; nháp, 2026-11-17)_
- [ ] `6.3_qa_va_xuat_ban` — đối chiếu với #1 và #2 trước khi xuất bản

---

## 2. SỔ KHÓA DỮ LIỆU (LOCK LOG)

Mỗi Sub-session hoàn thành sẽ ghi một khối theo mẫu dưới đây.

### Project Brief — khóa ngày 2026-11-16
- `[LOCKED]`: Dự án `Mam_Studio`; series `Halo_Cub`; tập 1 `Rau_cau`; clip hài cho YouTube/TikTok/MXH; khung `16:9` có safe zone cho crop dọc; thời lượng `15–30s`.
- `[ASSETS / OUTPUT]`: `PROJECT_INDEX.md`; 6 thư mục `01_kich_ban` → `06_render`.
- `[NEXT HANDOFF]`: Sang `1.1_y_tuong_logline` — cần FPS và tình huống hài cốt lõi của tập `Rau_cau`.

### #1_kich_ban > 1.1_y_tuong_logline — khóa ngày 2026-11-16, đổi mục Giọng 2026-11-17
- `[LOCKED]`:
  - FPS = `24` → `15s` = 360 frame, `30s` = 720 frame.
  - **Tình huống hài cốt lõi**: gag "rau câu cũng là rau", theo clip tham chiếu. Bác sĩ dặn ăn nhiều rau, "rau gì cũng được" → Vịt chọn rau câu (chơi chữ) → Bò bóc mẽ → khoảng lặng → Bò xin ăn ké (đảo chiều). Cấu trúc 5 nhịp: Setup → Build → Punch 1 chơi chữ → Khoảng lặng → Punch 2 đảo chiều.
  - **Nhân vật A = Bò Bía** (con bò): người hỏi vặn, bóc mẽ, rồi quay ra xin ăn ké.
  - **Nhân vật B = Vịt Lộn** (con vịt): người làm rau câu, tự hào, lách lời dặn của bác sĩ. _(Bỏ "bị bóc mẽ thì ngượng" 2026-11-17 cho khớp S08: Vịt che mỏ vì đang nhai.)_
  - **Bối cảnh**: ngoài trời như clip, sân vườn và bàn ăn.
  - **Thông điệp**: thuần giải trí.
  - **Mức độ ngôn ngữ**: giữ nguyên như clip. Xưng "tao/mày", có lóng, **giữ cả từ chửi thề "Duma" ở câu mở đầu** của Bò.
  - **Thoại**: **bám sát toàn bộ lời thoại (phụ đề tiếng Việt) của clip ref**, giữ nguyên câu chữ. _Đổi theo yêu cầu người dùng 2026-11-16, thay cho mục cũ "thoại viết lại bằng lời riêng"._
  - **Giọng**: **dùng lại giọng lồng tiếng Việt của clip ref**, cắt từ audio clip 0–16.46s (= f1–395). Không bắt chước, không AI clone. _Đổi theo lựa chọn người dùng ở #4, 2026-11-17, thay cho mục cũ "không dùng giọng của clip gốc"._
  - **Hình & nhạc**: làm mới hoàn toàn, không dùng hình hay nhạc của clip gốc. Rau câu phải xuất hiện trong hình.
  - **Logline**: _"Được bác sĩ dặn 'ăn rau gì cũng được', Vịt Lộn chọn rau câu, còn Bò Bía, đứa định bóc mẽ, lại xin ăn ké."_
- `[ASSETS / OUTPUT]`:
  - `01_kich_ban/1.1_y_tuong_logline.md`: **nguồn khóa của 1.1**.
  - `01_kich_ban/1.1_phan_tich_clip_tham_chieu.md`: phân tích clip tham chiếu (10 shot, thoại, nhịp hài, quy đổi 24fps ≈ 16.5s ≈ 395 frame). Chỉ để tham khảo.
  - `01_kich_ban/tham_chieu/keyframes_S01-S10.jpg`: khung đại diện từng shot của clip.
- `[NEXT HANDOFF]`:
  - **#1 > 1.2**: đã khóa, xem khối bên dưới.
  - **#2_nhan_vat**: đã có tên, vai và tính cách để mở `2.1`. Thoại có chửi thề nên nội dung thiên về teen và người lớn, liên quan câu 7 về độ tuổi khán giả của #2 (người dùng vẫn là người quyết định).
  - **#3_moi_truong**: bối cảnh sân vườn và bàn ăn ngoài trời. Prop rau câu xem khối 1.2.
  - **#4_sound**: giọng cắt từ audio clip ref 0–16.46s (= f1–395), không thu mới; #4 làm sạch nền, xem khóa 4.1. Timing từng câu theo 1.3.
  - **#6_render**: vì thoại có từ chửi thề, ở 6.3 cần kiểm tra cài đặt độ tuổi khi xuất bản (YouTube không đánh dấu "dành cho trẻ em"). Thoại lấy nguyên từ phụ đề chế của @just.thoanh và giọng cắt từ chính clip đó: cân nhắc ghi credit (ý tưởng và giọng). Giọng thuộc bản quyền clip/phim, YouTube/TikTok có thể dò ra rồi chặn hoặc tắt kiếm tiền.

### #1_kich_ban > 1.2_phan_canh_shotlist — khóa ngày 2026-11-16, bản v5 cập nhật 2026-11-17 theo chỉnh sửa người dùng khi duyệt storyboard v2
- `[LOCKED]`:
  - **10 shot, 395 frame = 16.46s @24fps**. Frame đánh số từ 1, khoảng đóng. Cắt thẳng, một set.
  - Thoại nguyên văn clip. Câu ở S05 và câu "Ok." ở S10 là Vịt, nói ngoài khung.
  - S01–S02 Vịt đứng trên ghế đẩu sau bàn. Từ S03 hai nhân vật ngồi đối diện qua bàn.
  - Rau câu trong cảnh: khối Vịt nhấc khuôn ra ở S02, vài đĩa rau câu nhỏ quanh khay trên bàn, và vài cục nhỏ cạnh nồi (set 3.1).

    | Shot | Frame | Khung | Hành động | Thoại |
    |---|---|---|---|---|
    | S01 | f1–51 | Trung cảnh, chính diện hai nhân vật | Bò đi vòng ra sau lưng Vịt đang làm rau câu | Bò: "Duma…" → "Biết làm rau câu luôn." |
    | S02 | f52–86 | Hai nhân vật, ngang vai | Vịt nhấc khuôn, rau câu ra đĩa | Vịt: "Khi dễ tao mạy." |
    | S03 | f87–109 | Cận Bò | Bò hỏi, nửa trêu | Bò: "Làm nhiều dữ he." |
    | S04 | f110–169 | Cận Vịt | Vịt cười, giải thích tự tin | Vịt: "Ừ." → "Bác sĩ kêu tao…" → "…phải ăn rau nhiều vô." |
    | S05 | f170–206 | Cận Bò | Bò nghe, nheo mắt nghi ngờ | Vịt (ngoài khung): "Rau gì cũng được." |
    | S06 | f207–230 | Cận Vịt | Vịt nói tiếp, thản nhiên | Vịt: "Phải ăn nhiều vô." |
    | S07 | f231–260 | Cận Bò | Bò bóc mẽ, mắt tròn mở to, sững sờ (ảnh `03_moi_truong/storyboard/refs/REF_BO_BIEUCAM_S07_nguoi_dung.png`) | Bò: "Cái mày chọn rau câu?" |
    | S08 | f261–286 | Cận Vịt, cúi | Vịt lấy cánh che mỏ vì đang nhai | Vịt: "Uhuh." |
    | S09 | f287–331 | Qua vai Vịt | Bò mắt lờ đờ, gật gù | — |
    | S10 | f332–395 | Cận Bò, cúi | Bò im lặng, rồi mỉm cười | Bò: "Lát cho miếng nha." → Vịt (ngoài khung): "Ok." |

  - Nhịp hài: Setup f1–86, Build f87–230, Punch 1 f231–286, Khoảng lặng f287–360, Punch 2 f361–395.
- `[ASSETS / OUTPUT]`: `01_kich_ban/1.2_phan_canh_shotlist.md`.
- `[NEXT HANDOFF]`:
  - **#2**: pose và biểu cảm theo cột Hành động. **S09 = Bò mắt lờ đờ, gật gù** (người dùng xác nhận 2026-11-24, giữ theo v5); khóa B05 "mắt mở to, đứng hình" của #2 cần sửa cho khớp.
  - **#3**: đạo cụ gồm khuôn, đĩa, khối rau câu (S02), vài đĩa rau câu nhỏ quanh khay và vài cục nhỏ cạnh nồi; 10 camera theo cột Khung.
  - **#4**: thoại theo 1.3, SFX theo bảng frame.
  - **#5**: blockout một set, 10 camera `f1–395`.

### #1_kich_ban > 1.3_thoai_va_nhip — khóa ngày 2026-11-16, cập nhật nguồn giọng 2026-11-17, đổi vị trí phụ đề và thay end card bằng outro 2026-11-24
- `[LOCKED]`:
  - **Tổng tập: 467 frame = 19.46s**, gồm 10 shot `f1–395` (khóa ở 1.2) và outro `f396–467`. _(Đổi 2026-11-24; trước là end card `f396–431`, tổng 431 frame.)_
  - 13 câu thoại nguyên văn, mỗi câu có khung frame đo từ phụ đề clip ref (sai số ±1 frame). Giọng cắt từ audio clip ref nên giữ đúng vị trí gốc; bảng dùng để soát và đặt phụ đề.

    | Mã | Người nói | Thoại | Frame |
    |---|---|---|---|
    | L01 | Bò | "Duma…" | f1–15 |
    | L02 | Bò | "Biết làm rau câu luôn." | f16–49 |
    | L03 | Vịt | "Khi dễ tao mạy." | f53–80 |
    | L04 | Bò | "Làm nhiều dữ he." | f88–106 |
    | L05 | Vịt | "Ừ." | f113–124 |
    | L06 | Vịt | "Bác sĩ kêu tao…" | f129–143 |
    | L07 | Vịt | "…phải ăn rau nhiều vô." | f145–168 |
    | L08 | Vịt, ngoài khung | "Rau gì cũng được." | f184–206 |
    | L09 | Vịt | "Phải ăn nhiều vô." | f209–228 |
    | L10 | Bò | "Cái mày chọn rau câu?" | f237–260 |
    | L11 | Vịt | "Uhuh." | f268–280 |
    | — | — | _(khoảng lặng, không thoại)_ | f281–364 |
    | L12 | Bò | "Lát cho miếng nha." | f365–383 |
    | L13 | Vịt, ngoài khung | "Ok." | f384–395 |

  - **Phụ đề trên hình**: chữ trắng viết thường, **cố định ở phía dưới, giữa khung**, mọi câu cùng một vị trí (kể cả câu nói ngoài khung), hiện đúng frame từng câu. _Đổi 2026-11-24 theo chỉ đạo người dùng ngày 2026-11-17 (qua #6), thay cho mục cũ "đặt cạnh người nói" như clip._
  - **Outro (thay end card)**: `f396–467` (72 frame = 3s), clip outro chung nhóm Halo Club **bản đã xóa dấu ✦ của #5**: `Halo_Cub/Outro/outro_16x9_06c386b3_xoa_dau_flow.mp4` (1920×1080, 24fps, có tiếng riêng); bản dọc 9:16 dùng `Halo_Cub/Outro/outro_9x16_db2360c8_xoa_dau_flow.mp4`. Không dùng file outro gốc còn dấu ✦. _Người dùng cho dùng outro sau khi #5 xóa watermark (2026-11-24), thay end card cũ (logo Halo_Cub + "Tập 1: Rau câu")._
- `[ASSETS / OUTPUT]`: `01_kich_ban/1.3_thoai_va_nhip.md`.
- `[NEXT HANDOFF]`: **#1_kich_ban đã khóa xong cả 3 sub-session.**
  - **#2**: thoại L03 là **"mạy"**, không phải "mậy".
  - **#4**: cắt giọng từ audio clip ref 0–16.46s (= f1–395), làm sạch nền theo khóa 4.1; soát theo bảng trên.
  - **#5**: khớp khẩu hình theo frame. L08 và L13 nói ngoài khung. Phần 3D là `f1–395`.
  - **#6**: phụ đề và end card; phụ đề cố định phía dưới, giữa khung (đã làm từ bản v003); bản crop dọc phải giữ phụ đề nằm trọn trong khung dọc. Outro `f396–467` dùng file đã xóa dấu ✦ (16:9 và 9:16 như trên), không cần logo riêng. Kiểm tra cài đặt độ tuổi vì có chửi thề.

### #2_nhan_vat > 2.1_Bo_bia + 2.2_Vit_lon — đang làm (mở 2026-11-16; mỗi nhân vật một sub-session và một thư mục)
- `[LOCKED]`:
  - **2.2 Vịt Lộn — concept chuẩn** (khóa 2026-11-16): sheet 4 góc `02_nhan_vat/2.2_Vit_lon/tham_chieu/Duck_character_turnaround_sheet_3af3b1fe.jpg` + sheet 6 biểu cảm `.../Duck_character_turnaround_sheet_ebd7d6f6.jpg` (tên có chữ "turnaround" nhưng là sheet biểu cảm), người dùng gửi và lưu ngày 2026-11-16. Thay cho `vit_lon_ref_01_tu_sheet_chung.jpg` (chỉ còn là tham khảo).
  - **2.2 Vịt Lộn — mắt** (khóa 2026-11-16): mắt **hạt cườm**: nhỏ, tròn, đen bóng, một chấm sáng, **không lòng trắng, không tròng màu, không mí kiểu người**, không phải mắt to kiểu hoạt hình. Biểu cảm theo sheet biểu cảm: **cười** = mắt nhắm thành vòng cung nhỏ "^ ^"; **khó chịu / liếc** = lông tơ phía trên che bớt mắt, đầu và mỏ quay ngang; **cau mày** = nếp lông nhíu chữ V giữa hai mắt; **ngạc nhiên** = mắt to hơn một chút, vẫn đen bóng không lòng trắng. Ngoài ra diễn bằng góc đầu, mỏ và cánh.
  - **2.2 Vịt Lộn — má** (khóa 2026-11-16): **không có má hồng**. Mặt chỉ một màu lông tơ kem như ảnh tham chiếu, kể cả lúc ngượng hay tức.
  - **2.1 Bò Bía — biểu cảm S09 "im lặng"** (khóa 2026-11-17, người dùng chọn ảnh): mắt mở to tròn, đồng tử nhỏ, mõm mím, đứng hình. File `02_nhan_vat/bieu_cam/bo_bia_B05_S09_im_lang.png` (gốc `..._goc_nguoi_dung.png`). Thay cho "nhìn ra xa" của clip ref ở mã B05.
  - **2.1 Bò Bía — character sheet** (khóa 2026-11-17, người dùng duyệt): `02_nhan_vat/2.1_Bo_bia/character_sheet/bo_bia_character_sheet_v1a.jpg` (bản gốc không nhãn `..._v1a_raw.jpg`). Gồm chính diện toàn thân, sau lưng toàn thân và chân dung, dựng từ `tham_chieu/bo_bia_turnaround_ref_01.jpg`. Sheet vẫn có bầu vú như ảnh tham chiếu (câu 10 chưa trả lời). Nếu bỏ bầu vú thì phải render lại.
  - **2.2 Vịt Lộn — character sheet** (khóa 2026-11-17, người dùng duyệt): `02_nhan_vat/2.2_Vit_lon/character_sheet/vit_lon_character_sheet_v1a.jpg` (bản gốc không nhãn `..._v1a_raw.jpg`). Gồm chính diện toàn thân, sau lưng toàn thân và chân dung, dựng từ 2 sheet concept đã khóa. Đúng khóa mắt hạt cườm và không má hồng.
- `[ASSETS / OUTPUT]` _(tham chiếu & test, **chưa khóa**)_:
  - `02_nhan_vat/2.1_Bo_bia/tham_chieu/bo_bia_turnaround_ref_01.jpg`: sheet 4 góc của Bò Bía do người dùng cung cấp (2026-11-16).
  - `02_nhan_vat/2.1_Bo_bia/flow_test/bo_bia_turnaround_12s_prompt.md`: prompt Google Flow cho clip test 12s (Shot A thoại 4s + Shot B turnaround 360° 8s), kèm kết quả và nhận xét.
  - `02_nhan_vat/2.1_Bo_bia/flow_test/bo_bia_test_12s_1x1.mp4` (720×720) và `bo_bia_test_12s_16x9.mp4` (1280×720): clip test đã ghép, 24fps, ~12s; clip gốc `bo_bia_shotA_4s_raw.mp4`, `bo_bia_shotB_8s_raw.mp4`. Tốn 19 credit Flow.
  - `02_nhan_vat/3D_cow_character_concept_render_5e7e22e8.jpg`: sheet 4 góc chung của Bò + vịt con tóc đen cắt bát (do người dùng để vào). Đã tách thành `2.1_Bo_bia/tham_chieu/bo_bia_ref_02_tu_sheet_chung.jpg` và `2.2_Vit_lon/tham_chieu/vit_lon_ref_01_tu_sheet_chung.jpg`.
  - `02_nhan_vat/2.2_Vit_lon/flow_test/vit_lon_turnaround_12s_prompt.md`: prompt Google Flow cho clip test 12s của Vịt Lộn (Shot A "Khi dễ tao mậy" 4s + Shot B turnaround 8s), kèm kết quả và nhận xét.
  - `02_nhan_vat/2.2_Vit_lon/flow_test/vit_lon_test_12s_1x1.mp4` (720×720) và `vit_lon_test_12s_16x9.mp4` (1280×720): clip test đã ghép, 24fps, ~12s; clip gốc `vit_lon_shotA_4s_raw.mp4`, `vit_lon_shotB_8s_raw.mp4`. Tốn 19 credit Flow (tổng 2 nhân vật: 38).
  - `02_nhan_vat/2.2_Vit_lon/flow_test/vit_lon_shotA_4s_raw_v2.mp4`: chạy lại Shot A sau khi khóa mắt hạt cườm + bỏ má hồng (7 credit, tổng 45). **Chưa đạt khóa**: Flow vẫn vẽ mắt kiểu người có lòng trắng, má hồng nhạt vẫn còn.
  - `02_nhan_vat/2.2_Vit_lon/flow_test/vit_lon_shotA_4s_raw_v3.mp4`: Shot A dùng 2 ảnh concept chuẩn làm ingredient (7 credit, tổng 52). **Đạt khóa mắt hạt cườm + không má hồng**. Bản ghép mới: `vit_lon_test_12s_1x1_v3.mp4` (720×720) và `vit_lon_test_12s_16x9_v3.mp4` (Shot B vẫn là bản cũ). Rút ra: **muốn Flow giữ đúng mắt thì phải gắn sheet biểu cảm làm ingredient** và trỏ từng nhịp diễn vào một ô của sheet.
  - `02_nhan_vat/2.1_Bo_bia/flow_test/bo_bia_phan_ung_tron_mat_gat_gu_4s.mp4` (+ `.md`): test 4s Bò nghe Vịt nói ngoài khung (L08), trợn mắt rồi gật gù (7 credit, tổng 59). Đạt phần trợn mắt + gật; lệch: khung rộng, nền chưa xóa phông, thân trông như bò 4 chân, có thể có tiếng thêm sau khi gật.
  - `02_nhan_vat/2.1_Bo_bia/flow_test/bo_bia_S05-S07_nghi_ngo_boc_me_4s.mp4` (+ `.md`, + 3 PNG nền trắng trong `png_S05-S07/`): test 4s nền trắng, Bò đứng 2 chân. Vịt ngoài khung "Rau gì cũng được." / "Phải ăn nhiều dô.", Bò "Cái mày chọn rau câu?", thái độ theo người áo đen clip ref (7 credit, tổng 66). Đạt: 2 chân, nền trắng, nheo mắt nghi ngờ → bóc mẽ mặt lạnh, nhịp thoại khớp ref. Lệch: khung toàn thân nên mặt nhỏ; mõm Bò hơi hé lúc Vịt nói.
  - `02_nhan_vat/2.1_Bo_bia/flow_test/bo_bia_S05-S07_mat_mo_to_4s.mp4` (+ 2 PNG trong `png_S05-S07_mat_mo_to/`): lần 2, thái độ mắt mở to đứng hình theo ảnh người dùng (`2.1_Bo_bia/tham_chieu/bo_bia_thai_do_mat_mo_to.png`), 7 credit, tổng 73. Đạt: mắt mở to, 2 chân, nền trắng. Lỗi: **mõm Bò mấp máy cả lúc Vịt nói** (Flow khớp mọi lời vào nhân vật duy nhất trong khung); khung vẫn toàn thân. Đề xuất: chỉ để Bò nói L10, câu Vịt lồng sau; dùng khung đầu cận để ép khung.
  - **Character sheet** (2026-11-17, Flow `gen_i2i`, 0 credit, mỗi nhân vật 2 phương án; bố cục: chính diện toàn thân · sau lưng toàn thân · chân dung, nền trắng). **Đã khóa bản v1a** của cả hai (2026-11-17, xem `[LOCKED]`). Bản v1b chỉ giữ để đối chiếu. Thư mục `02_nhan_vat/2.1_Bo_bia/character_sheet/` và `02_nhan_vat/2.2_Vit_lon/character_sheet/`, mỗi thư mục có file `.md` ghi prompt.
    - Bò Bía: `bo_bia_character_sheet_v1a.jpg` / `v1b.jpg` (có nhãn), bản gốc `..._raw.jpg`. Ảnh tham chiếu `bo_bia_turnaround_ref_01.jpg` (chưa khóa, câu 11). Bầu vú giữ như ảnh tham chiếu, chờ câu 10.
    - Vịt Lộn: `vit_lon_character_sheet_v1a.jpg` / `v1b.jpg` (có nhãn), bản gốc `..._raw.jpg`. Ảnh tham chiếu: 2 sheet concept đã khóa. Mắt hạt cườm, không má hồng.
- `[NEXT HANDOFF]`: _chưa có_

### #3_moi_truong > 3.1_bo_cuc_va_dao_cu — đang làm (mở 2026-11-16)
- `[LOCKED]`:
  - **Bố cục theo ảnh tham chiếu 01** (khóa 2026-11-16): bếp chữ L bên phải, lối sân vườn và mái kính bên trái, bàn ăn dài ở giữa, cửa sau ở cuối lối đá. Không lật gương theo ảnh 02.
  - **Kiểu bối cảnh** (khóa 2026-11-16): bếp-ăn **bán ngoài trời**, có mái che (trần gỗ và mái kính), một bên mở ra sân vườn. Người dùng xác nhận khớp với khóa "sân vườn, bàn ăn ngoài trời" của 1.1 và 1.2, không cần #1 đổi khóa.
- `[ASSETS / OUTPUT]` _(bản nháp, **chưa khóa**)_:
  - `03_moi_truong/3.1_blockout_moi_truong.blend`: blockout bếp-ăn cạnh sân vườn bằng khối cơ bản, 1 unit = 1 m. 62 khối trong `COL_3.1_Blockout` (kiến trúc, sân vườn, bàn ăn, bếp, giặt phơi, trang trí), 34 material màu mã hóa để phân biệt props, camera so ảnh `CAM_REF_Anh1` (không phải camera chính thức). Chưa có đèn. **Lineup 2026-11-16 (đề xuất, chưa duyệt):** thêm `COL_PROP_RauCau` (khuôn úp trên khay trước mặt Vịt, một khuôn chờ ở đầu bàn, nồi nấu trên bếp ga; **theo yêu cầu người dùng, rau câu chỉ còn 4 cục nhỏ cạnh nồi trên quầy bếp phải; theo 1.2 v4, thêm một khối rau câu ra khuôn trên đĩa trước mặt Vịt, chia 2 trạng thái: `COL_RC_TrangThai_S01` khuôn úp trên đĩa (ẩn), `COL_RC_TrangThai_TuS02` khối rau câu + khuôn đã nhấc (hiện)**), `COL_MARK_DanDung` (dấu sàn chỗ đứng Vịt, Bò và đường đi S01 của Bò), sân trước có cây và hàng rào làm nền cho góc ngược, 4 camera xem trước `CAM_PREV_*`. Tổng 85 object, 41 material.
  - `03_moi_truong/3.1_bo_cuc_va_dao_cu_NHAP.md`: hệ trục, phân khu, kích thước và bảng màu từng khối; mục 7 là lineup theo shot.
  - `03_moi_truong/3.1_lineup/`: mặt bằng từ trên (`00_mat_bang_tu_tren.png`), blockout qua 4 camera xem trước (đã render lại sau khi bớt rau câu), và `flow_render/F04_huong_ve_Bo_nen_san_truoc.jpg` (nền sân trước cho cận Bò, vẫn đúng). Ảnh Flow cũ có bàn đầy rau câu (F01, F02) đã chuyển vào `flow_render/v1_ban_nhieu_rau_cau_DA_BO/`. Render bằng `gen_i2i` nano2, 0 credit, 4 ảnh trong hạn mức ngày; project Flow `808a0bcc-1a54-4958-a012-d76f8a1984fa`.
  - `03_moi_truong/3.1_blockout_preview_camera.png`, `3.1_blockout_preview_tong_quan.png`: ảnh chụp blockout.
  - **Skill `ve-storyboard-phim-ngan`** (tạo 2026-11-16 theo yêu cầu người dùng ở #3; công cụ dùng chung cho mọi tập, không phải đầu ra 3.1): `Mam_studio/.claude/skills/ve-storyboard-phim-ngan/`. Quy trình: shotlist đã khóa → camera và hình nộm nhân vật trong blockout Blender → render khung blockout → Google Flow `gen_i2i` (0 credit) → ghép bảng PNG bằng `scripts/ghep_storyboard.ps1` (đã chạy thử được). Các phiên mở **sau** thời điểm tạo mới thấy skill. Chưa chạy storyboard thật cho Rau_cau: chờ #1 chỉnh xong 1.2 và #2 chốt chiều cao nhân vật.
  - `03_moi_truong/tham_chieu/ref_bep_san_vuon_01.webp` (bố cục chính) và `ref_bep_san_vuon_02_lat_guong.webp`: ảnh tham chiếu người dùng gửi.
- `[NEXT HANDOFF]`: _chưa có_

### #4_sound > 4.1_voice_over_thoai — khóa ngày 2026-11-17, khóa lần 3 cùng ngày (bản tách giọng DeepFilterNet, **v3**)
- `[LOCKED]`:
  - **Giọng = audio clip ref, tách giọng bằng DeepFilterNet (bản v3)**, đoạn 0–16.458s (= f1–395).
    - Giảm mạnh lớp nền gốc. Ngoài các đoạn thoại (liệt kê bên dưới) hạ về 0.
    - Lúc đang nói còn nền sót, rõ nhất ở 12 đoạn cứu: nền gốc dưới 3,5 kHz thấp hơn giọng khoảng 10 dB trở lên.
    - Không thu mới, không sửa câu chữ, không dời timing.
    - **Người dùng chưa nghe v3.** File có thể đổi sau khi nghe.
  - **Lý do đổi khóa:** người dùng xem bản v004 (dùng bản V1) rồi yêu cầu qua #6: "Kêu #4 loại bỏ toàn bộ tạp âm" và "Loại bỏ toàn bộ âm thanh môi trường. chỉ giữ lại giọng nhân vật và nhạc nền". Người dùng chọn công cụ DeepFilterNet ở #4. Thay cho khóa lần 2 (làm sạch V1) và khóa lần 1 (nguyên trạng).
  - **Công cụ:** DeepFilterNet3 CLI `deep-filter-0.5.6-x86_64-pc-windows-msvc.exe` (GitHub Rikorose/DeepFilterNet v0.5.6, MIT/Apache-2.0), chạy trên máy, cộng ffmpeg.
  - **Cách làm:**
    - Trộn mono, nối 4.800 mẫu cuối đảo ngược để giữ đuôi "Ok.".
    - DeepFilterNet, bù trễ 1.440 mẫu.
    - Chia dải 3,5 kHz (Linkwitz-Riley bậc 8).
    - Ở 12 đoạn cứu, dải dưới 3,5 kHz lấy từ âm gốc. Đoạn cứu chọn theo khối 5 ms: chỗ DeepFilterNet nuốt tiếng nói và tiếng nói cao hơn nền ít nhất khoảng 10 dB; bỏ mẩu dưới 20 ms. Chuyển mượt cosin 10 ms theo từng mẫu, nằm ngoài đoạn. Các đoạn (frame thập phân): f8,08–11,92; 20,08–20,92; 33,64–35,92; 40,00–40,96; 60,04–61,96; 86,68–89,80; 116,08–116,92; 129,76–131,32; 141,16–142,00; 147,04–148,00; 152,08–154,96; 157,00–157,96 (tổng 875 ms).
    - Cắt dưới 80 Hz.
    - Ngoài các **đoạn thoại** f1–80, 85–108, 112–123, 127–173, 184–204, 208–229, 236–259, 265–280, 363–381, 384–395 hạ về 0, dốc cosin 20 ms nằm ngoài đoạn. Trong đoạn không cắt lặng (ví dụ f144, giữa L06 và L07, còn −32 dB).
    - Giảm 1,5 dB để chừa đỉnh.
  - **Kết quả đo** (RMS từng frame, mono):
    - 100 frame cách đoạn thoại hơn 1 frame im tuyệt đối, gồm f282–361. Mép đoạn thoại còn −57 đến −89 dB.
    - Tiếng nói (dải 250–3500 Hz, 209 frame) thấp hơn gốc trung bình 1,8 dB.
    - 3 frame giảm hơn 6 dB, không cứu vì tiếng quá yếu so với nền hoặc quá ngắn: f22 (−7,6), f114 (−7,1), f194 (−10,3).
    - Dải xèo 7–12 kHz lúc đang nói giảm trung vị 16,2 dB, ít nhất 1,9 dB.
    - Ở đoạn cứu, dải trên 8 kHz giống hệt bản không cứu (hiệu số dưới −100 dBFS), nên không có tiếng lách cách. Đoạn cứu bắt đầu đúng chỗ tiếng nói vào, nên không có tiếng xì trước "Làm nhiều", "Bác sĩ".
    - Đỉnh −2,1 dBFS.
  - **File:** WAV PCM 24-bit, 48 kHz, stereo (2 kênh giống nhau), 790.000 mẫu = đúng 395 frame @24fps. Mẫu đầu = đầu f1. Lệch so với bản gốc 11–12 mẫu (0,25 ms, do pha bộ chia dải), không đáng kể so với 1 frame = 2.000 mẫu. Đuôi "Ok." còn đủ tới mẫu cuối, mẫu cuối khoảng −41 dBFS, không fade. End card f396–431 không có giọng.
  - **Soát với 1.3** (timing không đổi): L04–L13 có tiếng nằm trong khung 1.3, lệch không quá 1 frame. Riêng đuôi L07 vượt khung 2 frame (f169–170), trong đó f170 thuộc S05. L01–L03 (f3–78) gần như liền tiếng, chỉ trũng ngắn ở f32 và f63, không trùng mốc 1.3. Khoảng lặng: f282–361 im tuyệt đối; f364 đã có chút đầu câu L12.
  - **Hai bản tách giọng trước có lỗi**, do lượt soát độc lập tìm ra:
    - **v1:** tiếng lách cách ở mép khúc cứu; mất 28 ms cuối đuôi "Ok."; khúc cứu dùng toàn dải gốc; cứu cả những khúc tiếng quá yếu so với nền (f63, f194, f208–209); 4 mẫu chạm 0 dBFS.
    - **v2:** đã sửa các lỗi trên, nhưng khúc cứu tính theo cả frame, nên trước "Làm nhiều", "Ừ", "Bác sĩ" có khoảng 20 ms nền gốc, nghe thành tiếng xì ngắn.
- `[ASSETS / OUTPUT]`:
  - `04_sound/4.1_voice_rau_cau_f001-395_48k_tachgiong_v3.wav`: **track giọng khóa, dùng để ghép**.
  - `04_sound/4.1_tachgiong_v3_tai_tao.sh` + `04_sound/4.1_tachgiong_v3_filtergraph.txt`: tái tạo, chạy lại ra file trùng từng byte.
  - `04_sound/cong_cu/deep-filter-0.5.6-x86_64-pc-windows-msvc.exe`: công cụ.
  - `04_sound/thu_nghiem/4.1_thu_tachgiong_khong_cuu.wav`: bản không cứu, để so.
  - `04_sound/thu_nghiem/4.1_DF_trung_gian_mono.wav`: đầu ra DeepFilterNet thô.
  - `04_sound/thu_nghiem/cu_tachgiong_ban1/`: bản v1 có lỗi. File giọng cũ `_tachgiong.wav` nay tên là `4.1_tachgiong_ban1_loi_khong_dung.wav`. Không dùng.
  - `04_sound/thu_nghiem/cu_tachgiong_ban2/`: bản v2 (`4.1_voice_rau_cau_f001-395_48k_tachgiong_v2.wav`, đã dùng cho v007). Không dùng.
  - Không dùng để ghép nữa: `04_sound/4.1_voice_rau_cau_f001-395_48k_lamsach.wav` (V1, khóa lần 2, kèm `4.1_lamsach_filtergraph.txt` và 2 bản thử V1/V2 trong `thu_nghiem/`) và `04_sound/4.1_voice_rau_cau_f001-395_48k.wav` (gốc).
  - `04_sound/4.1_voice_over_thoai.md`: khóa, kết quả đo, bảng soát từng câu.
- `[NEXT HANDOFF]`:
  - ~~**#1:** sửa handoff #4 ở 1.1 và 1.3.~~ → **#1 đã sửa** (2026-11-17): các câu đó trỏ về khóa 4.1, vẫn đúng với khóa lần 3.
  - **#5 > 5.2:** khớp khẩu hình theo file `_tachgiong_v3.wav`, mẫu đầu đặt ở f1. Timing như bản gốc (lệch 0,25 ms), các mốc đã đo vẫn dùng được.
  - **#6 > 6.2:** ghép file `_tachgiong_v3.wav` tại f1, thay bản v2 (đã chuyển vào `thu_nghiem/cu_tachgiong_ban2/`). Ngoài các đoạn thoại nêu trên thì im; trong đoạn không cắt lặng. File dừng ở f395, mẫu cuối khoảng −41 dBFS, không fade; #6 có thể fade 2–5 ms khi ghép để tránh tiếng tách nhỏ. Bản tiếng chỉ còn giọng và nhạc nền 4.2. Người dùng chưa nghe v3; file có thể đổi sau khi nghe.
  - **#4 > 4.2:** nhạc nền chờ file người dùng trong `04_sound/nguon_nguoi_dung/`.

### #4_sound > 4.3_hieu_ung_sfx — khóa ngày 2026-11-17: không dùng
- `[LOCKED]`: **Không có âm thanh môi trường, không có SFX.** Bản tiếng của tập chỉ gồm giọng 4.1 và nhạc nền 4.2. Người dùng: "Loại bỏ toàn bộ âm thanh môi trường. chỉ giữ lại giọng nhân vật và nhạc nền" (qua #6), xác nhận lại ở #4 ngày 2026-11-17.
- `[ASSETS / OUTPUT]`: không có.
- `[NEXT HANDOFF]`: **#6 > 6.2:** không trộn lớp môi trường hay SFX nào.

### #5_blender > 5.1_blockout_previs — khóa ngày 2026-11-17
- `[LOCKED]`:
  - **Previs v001 duyệt nguyên trạng** (bảng mục 2 của `05_blender/5.1_bang_dung_blender.md`). 24 fps, `f1–395`, một set (3.1), 10 shot cắt thẳng, mỗi shot một camera gắn marker ở frame đầu shot.
  - **Vị trí nhân vật:** S01–S02 đứng. Vịt trên ghế đẩu (0.95, 3.97, 0.69), hướng 180°. Bò cuối S01 ở (1.5, 3.25), hướng 170°; S02 ở (1.4, 3.5), hướng 150°. Từ S03 ngồi: Bò (-0.33, 3.95, 0.69) hướng 0°, Vịt (0.95, 3.97, 0.69) hướng 180°. Hướng 0° = nhìn về +X.
  - **Chuyển động thô:** S01 Bò đi vòng ra sau lưng Vịt `f1–45` theo dấu sàn `MARK_Bo_Duong_Di_S01` của 3.1. S02 khuôn nhấc lên `f56–76`, lộ khối rau câu. S09 Bò gật gù 2 lần. S08 và S10 "cúi" thể hiện bằng góc máy chúc xuống, nhân vật không cúi thêm.
  - **Quy ước tên:** `CAM_PV_S01…S10`, `PV_BO_*`, `PV_VIT_*`, collection `COL_5.1_PREVIS`. Khi 3.3 khóa camera chính thức thì thay vào `CAM_PV_*`, giữ tên và marker.
  - 1280×720 chỉ là độ phân giải previs. Bản xuất cuối do 6.1 quyết.
- `[ASSETS / OUTPUT]`:
  - `05_blender/5.1_bang_dung_blender.md`: bảng dựng theo shot (camera, vị trí và hướng nhân vật, chuyển động previs, trạng thái rau câu, thoại), collection, điểm chờ.
  - `05_blender/5.1_previs_rau_cau_v001.blend`: bản sao `03_moi_truong/storyboard/storyboard_rau_cau.blend` (set 3.1 giữ nguyên). Thêm `COL_5.1_PREVIS`: 10 camera `CAM_PV_S01…S10` (chép từ camera storyboard, chưa phải camera 3.3) gắn marker đầu shot; hình nộm đứng S01–S02, ngồi từ S03 (chiều cao tạm Bò ~1.7 m, Vịt ~0.9 m). Chuyển động thô: Bò đi vòng ra sau lưng Vịt (S01), khuôn nhấc lên để lộ khối rau câu (S02), Bò gật gù (S09). 24 fps, `f1–395`. Blender 5.4.0 Alpha.
  - `05_blender/scripts/5.1_dung_previs.py`: script dựng, chạy lại được.
  - `05_blender/5.1_previs_rau_cau_v001.mp4`: **clip nháp** 1280×720, 24 fps, 395 frame = 16.46s, không tiếng; chữ trên hình gồm shot, nhịp, thoại 1.3 và số frame; vạch crop 9:16. Khung gốc trong `5.1_previs_render/frames/`, ảnh soát `5.1_previs_render/5.1_previs_v001_contact_sheet.jpg`.
- `[NEXT HANDOFF]`:
  - **#5 > 5.2**: thay hình nộm bằng model đã rig ở đúng vị trí đã khóa. Diễn các phần previs chưa làm được: Vịt cười, Bò nheo mắt, Bò mắt tròn sững sờ, Vịt lấy cánh che mỏ, mắt lờ đờ, Bò mỉm cười, tay nhấc khuôn. Khớp khẩu hình theo frame 1.3. Cần rig 2.3, pose và biểu cảm của #2, tiếng thật của #4.
  - **#5 > 5.3**: cần ánh sáng 3.2 và chất liệu 2.1.
  - **#2**: chiều cao đang tạm là Bò ~1.7 m, Vịt ~0.9 m. Khi khóa số khác thì báo #5 để chỉnh scale và kiểm tra lại khung.
  - **#3**: 3.3 có thể lấy `CAM_PV_*` làm điểm xuất phát. S10 đỉnh đầu Bò chạm mép trên khung. Đường đi của Bò ở S01 (đề xuất 3b) đã nằm trong previs người dùng duyệt.
  - **#4**: dùng `05_blender/5.1_previs_rau_cau_v001.mp4` làm hình tham chiếu để đặt thoại và SFX theo frame.
  - **#6**: phần 3D là `f1–395`. End card `f396–431` không dựng trong Blender.

### #6_render — bản xem thử v001 (2026-11-17), chưa khóa sub-session nào
- `[LOCKED]` _(chỉ đạo của người dùng cho bản render AI, 2026-11-17; chưa khóa sub-session nào)_:
  - Bản nhân vật chuyển động render bằng **Seedance 2.5** trên KIE, chất lượng thấp nhất (480p), **trần 1.000 credit**.
  - **Nền chuyển động nhẹ, tự nhiên** trong mọi shot (lá, dây leo, rèm, nắng); không có vật mới vào khung.
  - **Ánh mắt nhân vật không quá thấp**: nhìn ngang tầm về phía bạn diễn, không nhìn xuống bàn (nêu khi duyệt lượt thử S10).
  - **Dừng dùng Seedance 2.5** sau bản v002 (người dùng, 2026-11-17): không render thêm, không tiêu thêm credit.
  - **Phụ đề nằm cố định ở phía dưới, giữa khung**, mọi câu cùng một vị trí (người dùng, 2026-11-17). ~~⚠ Khác khóa 1.3 của #1 ("đặt cạnh người nói"); #6 làm theo chỉ đạo mới, file 1.3 chưa được #1 sửa.~~ → **#1 đã sửa khóa 1.3** cho khớp (2026-11-24).
  - **Tiếng của clip chỉ gồm giọng nhân vật và nhạc nền** (người dùng, 2026-11-17): "Loại bỏ toàn bộ âm thanh môi trường. chỉ giữ lại giọng nhân vật và nhạc nền". Bỏ toàn bộ tạp âm trong giọng; không trộn lớp môi trường (4.3). Đã chuyển cho #4.
- `[ASSETS / OUTPUT]` _(bản nháp để soát, **chưa khóa**)_:
  - `06_render/preview_v001/rau_cau_preview_v001_A_previs_blender.mp4`: render lại file previs của #5 (hình nộm, EEVEE 4 mẫu, không lưu file `.blend`) + giọng 4.1.
  - `06_render/preview_v001/rau_cau_preview_v001_B_storyboard.mp4`: 10 khung storyboard v2 của #3 giữ đúng số frame từng shot (1.2 v5) + giọng 4.1 + phụ đề 1.3 (vị trí phụ đề do #6 đặt tạm).
  - Cả hai: 1280×720, 24 fps, 431 frame = 17.96s (`f1–395` + end card tạm `f396–431`, chưa có logo), tiếng đặt tại f1.
  - `06_render/preview_v001/preview_v001.md`: cách dựng, kết quả soát, điểm lệch. Script: `06_render/scripts/6_preview_render_previs.py`, `06_render/scripts/6_preview_ghep.sh`.
  - Chưa render được nhân vật thật chuyển động **từ Blender**: file Blender của #5 mới có hình nộm, chưa có model (2.3).
  - **Bản xem thử v002 (Seedance 2.5 Flash, 480p), 2026-11-17, chưa khóa:** `06_render/preview_v002/rau_cau_preview_v002_seedance.mp4`, 1280×720, 24 fps, 431 frame = 17,96s; 10 shot đúng số frame của 1.2 v5, giọng 4.1 nguyên vẹn tại f1, phụ đề 1.3 đặt cạnh người nói, end card tạm.
  - **Bản 1080p v009 (mới nhất), 2026-11-17, chưa khóa:** `06_render/preview_v009_1080p/rau_cau_preview_v009_1080p.mp4`, 1920×1080, 24 fps, 431 frame. Nội dung như v008 (giọng tách v3, phụ đề phía dưới, không chữ ghi chú). Hình nâng từ 854×480 bằng KIE `video/upscale`, tốn 24,69 credit; tổng KIE đã tiêu 690,69 trong trần 1.000, số dư 346,64. Phụ đề và end card vẽ thẳng ở 1080p.
  - **Bản xem thử v008, 2026-11-17, chưa khóa:** `06_render/preview_v008/rau_cau_preview_v008.mp4`. Như v007; tiếng thay bằng bản tách giọng v3 của #4 (`04_sound/4.1_voice_rau_cau_f001-395_48k_tachgiong_v3.wav`), có fade 5 ms ở f395. Chưa có nhạc nền. Người dùng chưa nghe giọng tách; file có thể còn đổi.
  - **Bản xem thử v007, 2026-11-17, chưa khóa:** `06_render/preview_v007/rau_cau_preview_v007.mp4`. Như v006 (không chữ ghi chú); tiếng thay bằng bản tách giọng v2 của #4 (`04_sound/4.1_voice_rau_cau_f001-395_48k_tachgiong_v2.wav`), khoảng −14 LUFS, khoảng lặng im tuyệt đối. Chưa có nhạc nền.
  - **Bản xem thử v006, 2026-11-17, chưa khóa:** `06_render/preview_v006/rau_cau_preview_v006.mp4`. Như v005, bỏ hết chữ ghi chú nội bộ trên hình (nhãn bản dựng, nhãn shot và số frame, ghi chú end card) theo yêu cầu người dùng. Còn dấu ✦ của Google Flow ở một số shot.
  - **Bản xem thử v005, 2026-11-17, chưa khóa:** `06_render/preview_v005/rau_cau_preview_v005.mp4`. Hình và phụ đề như v003/v004; tiếng chỉ còn giọng tách bằng DeepFilterNet của #4 (`04_sound/4.1_voice_rau_cau_f001-395_48k_tachgiong.wav`, khóa 4.1 lần 3), giữa các câu im hoàn toàn, khoảng −14 LUFS. Không có âm thanh môi trường (4.3 không dùng). Chưa có nhạc nền 4.2.
  - **Bản xem thử v004, 2026-11-17, chưa khóa:** `06_render/preview_v004/rau_cau_preview_v004.mp4`. Hình và phụ đề như v003; tiếng thay bằng giọng 4.1 làm sạch của #4 (`04_sound/4.1_voice_rau_cau_f001-395_48k_lamsach.wav`), chuẩn hóa khoảng −14 LUFS. Nền ở khoảng lặng nhỏ đi khoảng 15 dB, tiếng xèo 3–7 kHz nhỏ đi khoảng 17 dB. Chưa có nhạc nền 4.2 và âm thanh môi trường 4.3. Script ghép tiếng: `06_render/scripts/6_ghep_am_thanh.sh`.
  - **Bản xem thử v003, 2026-11-17, chưa khóa:** `06_render/preview_v003/rau_cau_preview_v003_seedance.mp4`. Cùng hình và bảng cắt với v002, phụ đề chuyển về một vị trí cố định phía dưới theo chỉ đạo người dùng. Không tốn thêm credit.
  - `06_render/seedance_v001/`: 7 lượt render (`G1_S01` … `G7_S10`, mỗi thư mục có prompt, đầu vào, clip, ảnh soát); `bang_cat_v002.txt` (bảng cắt); `nhat_ky_render.md` (kết quả soát từng lượt); `so_chi_credit.jsonl` (sổ chi); `ke_hoach_1000_credit.md`; `prompt_camera_chuyen_dong_10_shot.md` và `spec_shot/` (camera và chuyển động từng shot); `previs_camera_chuyen_dong.md` (số liệu đọc từ previs của #5).
  - Ảnh khung đầu do #6 tạo riêng bằng Google Flow `gen_i2i` (0 credit), không sửa file của #3: S10 (ánh mắt ngang tầm, mõm khép), cận Vịt (khung S06 với mặt cười), S02 (khuôn còn úp trên đĩa), S01 (Bò ở cửa phòng khách, Vịt đặt cánh lên khuôn).
  - Script: `06_render/scripts/6_kie_seedance.ps1` (gửi lượt render, có chốt chặn trần credit), `6_ghep_seedance.sh` (cắt ghép theo bảng cắt), `6_soat_clip.sh`, `6_dat_khoa_kie.ps1`.
- `[NEXT HANDOFF]`: _chưa có_

### #5-post-production (hậu kỳ v001: xóa dấu ✦ Flow + outro logo chính thức) — khóa ngày 2026-11-24
- `[LOCKED]`:
  - **Bản cuối** `06_render/post_production_v001/rau_cau_post_v001_1080p24.mp4`:
    - 1920×1080, 24 fps, 467 frame = 19,458s; H.264, tag bt709.
    - Tiếng −14,0 LUFS, đỉnh −1,2 dBFS.
    - f1–395 là bản upscale Real-ESRGAN x4plus đã xóa dấu ✦; f396–467 là outro 3s.
    - Người dùng duyệt ảnh outro, chữ nhảy theo design system và cách xóa ✦ mới (2026-11-24).
  - **Xóa dấu ✦ Flow:**
    - Không dùng repo `guillaumemeyer/watermarks-remover`, vì repo chỉ xóa watermark ẩn và metadata, không xóa logo nhìn thấy, lại cần Python.
    - Cách mới, có ảnh so sánh với cách cũ:
      - mặt nạ hình sao 4 cánh khớp theo từng shot;
      - vá từng frame bằng nền cạnh bên trong cùng frame, bù màu theo mép, làm mượt theo thời gian;
      - S04/S06 vá dọc theo thanh sáng; S08, S10 lấp mịn.
    - Sạch hơn bản cũ rõ ở S03/S05/S07/S10 và S04/S06; ngang bản cũ ở S01/S02/S09; S08 cả hai bản còn mảng mờ.
  - **Outro:**
    - Giữ ảnh nhóm 5 con và nhạc của `thu_upscale_may/..._xoa_logo_outro169.mp4`. Bỏ chữ đen "halo club".
    - Logo **một hàng lấy từ Flow** (người dùng: "trên Flow đã có chữ bố cục hàng ngang"), tách 8 lớp chữ, đặt ở x 458–1465, y 44–233, không đè nhân vật.
    - **Chữ nhảy theo nhịp nhạc, theo design system Halo Club:**
      - mỗi cú nhảy: nhún 110 ms → lên 16–20% trong 240 ms → rơi 500 ms bounce.out;
      - H‑A‑L‑O‑C‑L‑U cất cánh lần lượt mỗi 0,2s, cả 8 chữ ở hợp âm 1,4s;
      - bóng nằm yên, nhún theo chữ.
    - Nền outro vẫn trắng, chưa phải Cream `#FBF7EE`.
  - **Tiếng:** dựng lại từ tiếng gốc + nhạc outro từ 16,4583s, đúng công thức outro169, nhưng không còn lỗ 41,7ms của gói AAC lỗi; +0,2 dB.
  - Không sửa nét nhân vật. Đỉnh sừng phải của Bò ở outro còn một góc cỡ 3 px, vì chỗ đó chữ cũ che mất viền gốc.
- `[ASSETS / OUTPUT]` (thư mục `06_render/post_production_v001/`):
  - `rau_cau_post_v001_1080p24.mp4` (bản cuối);
  - `tieng_rau_cau_dung_lai_19s458_48k.wav`;
  - `so_sanh_xoa_dau_flow_S01-S05_goc-cu-moi.png`, `so_sanh_xoa_dau_flow_S06-S10_goc-cu-moi.png`;
  - `logo_ngang_flow/` (ảnh Flow gốc + 8 lớp chữ RGBA);
  - `logo_chinh_thuc_tach_nen/` (logo 2 dòng chính thức đã tách nền xanh);
  - `scripts/` (node + ffmpeg) và `scripts/du_lieu/`;
  - `post_production_v001.md` (ghi chú dựng lại);
  - bản nháp duyệt `xem_duyet_outro_logo_*` (không phải bản cuối).
  - Ngoài tập (nhờ từ #1-script), ở `Halo_Cub/Outro/`: `outro_16x9_06c386b3_xoa_dau_flow_v2.mp4` (xóa ✦ phủ và sao đặc theo tay chó), `outro_9x16_db2360c8_xoa_dau_flow.mp4`, kèm ảnh so trước/sau. File gốc giữ nguyên.
- `[NEXT HANDOFF]`:
  - **#6 > 6.3 (QA / xuất bản):** soát bản cuối với #1 và #2.
  - **Khi đăng:** bật nhãn nội dung AI trên YouTube ("Altered or synthetic content") và TikTok, vì dấu ✦ nhìn thấy đã bị xóa.
  - **Chờ người dùng quyết:**
    - Bản chốt cũ `Rau-cau-done.mp4` dùng outro 7 con (`Halo_Cub/Outro/…06c386b3`), còn bản này dùng outro 5 con của outro169. Người dùng chọn outro nào cho tập.
    - Có thêm chữ "Tập 1: Rau câu" (kế hoạch 1.3) hay không.
    - Có đổi nền outro sang Cream theo design system hay không (phải tách nền cả clip nhóm).

---

## 3. CÂU HỎI ĐANG CHỜ XÁC NHẬN

### #1_kich_ban

1. ~~FPS mong muốn: 24 / 30 / 60?~~ → đã chốt `24` (2026-11-16)
2. ~~Ý tưởng / tình huống hài cốt lõi của tập `Rau_cau`?~~ → **1.1 đã khóa 2026-11-16**: gag "rau câu cũng là rau"; **Bò Bía** (A) & **Vịt Lộn** (B); ngoài trời; thuần giải trí; ngôn ngữ giữ nguyên như clip (có chửi thề ở câu mở đầu). Xem `01_kich_ban/1.1_y_tuong_logline.md`.
3. ~~_(1.2)_ Xác nhận shotlist~~ → **1.2 đã khóa 2026-11-16**: 10 shot, 395 frame, thoại nguyên văn clip. S05 và "Ok." ở S10 là Vịt.
4. ~~_(1.3)_ End card? Phụ đề trên hình?~~ → **1.3 đã khóa 2026-11-16**: có end card `f396–431`; phụ đề đặt cạnh người nói như clip. Tổng tập 431 frame = 17.96s. → **Đổi 2026-11-24:** phụ đề cố định phía dưới, giữa khung (người dùng chốt 2026-11-17).
5. ~~Logo series Halo_Cub cho end card: chưa có file. Người dùng cung cấp, hoặc chỉ định Session làm.~~ → **Không cần nữa** (2026-11-24): end card thay bằng clip outro chung Halo Club đã xóa dấu ✦ (xem khóa 1.3).
6. ~~Đề nghị của #4: đổi khóa 1.1 để dùng lại giọng clip ref~~ → **Đã đổi** (2026-11-17) theo lựa chọn người dùng ở #4: giọng lấy từ clip ref, hình và nhạc vẫn làm mới. Đã báo #4.

### #2_nhan_vat

> 2026-11-16: người dùng chọn **chờ #1 chốt tên nhân vật** rồi mới mở `2.1` (không dùng tên tạm). → 1.1 đã khóa tên, `2.1` mở được khi người dùng gọi.

**Chờ từ Session khác:**
1. ~~Tên hai nhân vật (#1 > 1.1)~~ → **Bò Bía** (A) & **Vịt Lộn** (B) (khóa ở 1.1, 2026-11-16).
2. ~~Mức độ ngôn ngữ (#1 > 1.1)~~ → giữ như clip, có chửi thề ở câu mở đầu (khóa ở 1.1). Độ tuổi khán giả vẫn do người dùng chốt ở câu 7.
3. Shotlist (#1 > 1.2) và thoại + timing (#1 > 1.3): cần cho `2.2`.

**Chờ người dùng trả lời để mở `2.1`:**
4. Phong cách 3D (hoạt hình bo tròn / chibi / vinyl toy / đất sét / low-poly / toon...), kèm ảnh tham chiếu nếu có. → Đã có ảnh tham chiếu Bò Bía (`tham_chieu/bo_bia_turnaround_ref_01.jpg`: 3D lông xù, đứng 2 chân). Chờ người dùng xác nhận đây là hướng chính thức, và tham chiếu cho Vịt Lộn.
5. Mức nhân hóa: đứng 2 chân, dùng tay/cánh như tay người, hay giữ dáng con vật thật?
6. Tỷ lệ Bò so với Vịt: Bò to hơn hẳn hay gần bằng nhau?
7. Độ tuổi khán giả: trẻ em / mọi lứa tuổi / người lớn trẻ?
8. _(Nên có)_ Bảng màu series `Halo_Cub`; trang phục/phụ kiện; bề mặt lông thật hay trơn/vẽ tay.
9. _(Cho `2.3`)_ Hướng asset: tự dựng model + rig trong Blender / model có sẵn hoặc AI rồi rig / chỉ bộ prompt tham chiếu AI?
10. Ảnh Bò Bía có bầu vú (đặc điểm bò cái), trong khi người dùng gọi nhân vật là "him". Giữ như một nét hài hay bỏ đi? → 2026-11-17: character sheet v1a đã khóa vẫn có bầu vú. Chờ người dùng xác nhận giữ hay bỏ.
11. Ảnh chuẩn của Bò Bía: ảnh gửi trong chat (`bo_bia_turnaround_ref_01.jpg`, mắt lờ đờ) hay Bò trong sheet chung (`bo_bia_ref_02_tu_sheet_chung.jpg`, mắt mở hơn, lông xám hơn)? → 2026-11-17: character sheet v1a dựng từ `ref_01` đã khóa. Chờ người dùng xác nhận câu này coi như đã chốt `ref_01`.
12. ~~Vịt Lộn: dùng vịt trong sheet chung làm chuẩn hay sẽ có ảnh riêng?~~ → **Có concept riêng** (sheet 4 góc + sheet biểu cảm, 2026-11-16), đã lưu trong `02_nhan_vat/2.2_Vit_lon/tham_chieu/`.
13. Cấu trúc mới (2.1 = Bò Bía, 2.2 = Vịt Lộn): expression sheet và pose theo shot (2.2 cũ) đặt trong thư mục từng nhân vật, hay gộp vào 2.3?
14. ~~Mắt Vịt Lộn: hạt cườm hay to tròn?~~ → **Hạt cườm như ảnh tham chiếu** (khóa 2026-11-16). ~~Má hồng Flow tự thêm ở Shot A: bỏ hay giữ?~~ → **Bỏ** (khóa 2026-11-16).
15. ~~Biểu cảm Vịt ở S02 ("Khi dễ tao mạy"): theo clip ref hay theo bản test "nghiêm túc, khó chịu"?~~ → **Theo clip ref**: cười tự hào (2026-11-16).
16. Danh sách biểu cảm theo shot (nháp, rút gọn theo đúng cột Hành động 1.2 + clip ref, 2026-11-17): `02_nhan_vat/bieu_cam/bieu_cam_theo_kich_ban.md`. Bò B00–B07, Vịt V00–V04. Bảng soát mới nhất `02_nhan_vat/bieu_cam/bang_bieu_cam_chung_v2.jpg` (B05 đã thay bằng ảnh người dùng chọn). **Chờ người dùng duyệt**; các ô nên xem lại: B01, B03, B06, V02. ~~Còn hỏi: cuối S09 có giữ động tác "cúi xuống" (B06) không.~~ → Gật đầu (người dùng xác nhận; 1.2 v5 ghi "gật gù"). **2026-11-17: đã sửa chữ theo 1.2 v5 và 1.1 mới** (#1 báo bỏ "ngượng" khỏi mô tả Vịt): B04 = mắt tròn mở to, sững sờ; V03 = nói tiếp, thản nhiên; V04 = che mỏ vì đang nhai, bỏ "ngượng". Ảnh các ô B04, V03, V04 trong sheet vẫn vẽ theo chữ cũ, cần render lại.
17. Khóa B05 của #2 (S09 "im lặng" = mắt mở to, đứng hình, 2026-11-17) **xung đột với 1.2 v5**: S09 giờ là "Bò mắt lờ đờ, gật gù", còn S07 là "mắt tròn mở to, sững sờ". Có chuyển ảnh mắt mở to sang S07 (B04) và đổi S09 theo 1.2 v5 không? #2 không tự sửa khóa. → **Người dùng chọn giữ 1.2 v5** (2026-11-24, qua #1): S09 = mắt lờ đờ, gật gù. #2 cần sửa khóa B05; việc chuyển ảnh mắt mở to sang B04 người dùng chưa nói.

### #3_moi_truong

**Chờ người dùng, để khóa `3.1`:**
1. ~~Ảnh tham chiếu là bếp-ăn **bán ngoài trời** (có mái che, một bên mở ra sân vườn). Khóa 1.1 và 1.2 ghi "sân vườn, bàn ăn ngoài trời". Vẫn coi là khớp, hay cần báo #1 đổi khóa?~~ → **Vẫn khớp**, không đổi khóa #1 (2026-11-16)
2. ~~Giữ bố cục ảnh 01 (bếp bên phải, vườn bên trái) hay lật gương theo ảnh 02?~~ → **Giữ ảnh 01** (2026-11-16)
3. Rau câu (1.2 yêu cầu: khuôn, đĩa, **nhiều rau câu**, thấy rõ ở S01, S02, S03, S08, S09): hình dạng, màu, số lượng, và đặt ở đầu bàn nào? → Người dùng giao #3 tự sắp xếp, rồi chỉnh (2026-11-16): **chỉ để vài cục nhỏ gần nồi**. Hiện có 4 cục nhỏ cạnh bếp ga, trên bàn không còn rau câu.
   - ⚠ **Lệch với khóa 1.2 của #1**: 1.2 ghi bàn phải có *nhiều* rau câu để câu "Làm nhiều dữ he" có nghĩa; S03 Bò liếc "đống rau câu trên bàn"; S09 "qua vai Bò, thấy bàn rau câu". ~~Chờ người dùng quyết: (a) báo #1 chỉnh 1.2 cho khớp bố trí mới, hay (b) giữ 1.2 và tăng lại rau câu.~~ → Người dùng chọn **(a) báo #1 chỉnh 1.2** (2026-11-16). #3 đã gửi #1 danh sách chỗ lệch. **Đã giải quyết:** #1 khóa 1.2 bản v4 (giữ nguyên hành động clip, rau câu gồm khối ra khuôn ở S02 + vài cục nhỏ cạnh nồi). #3 đã thêm khối rau câu vào blockout (2026-11-16).
5. **Storyboard** (người dùng yêu cầu bám sát kịch bản #1): **v1 đã render đủ 10 panel** (2026-11-17), chép nguyên văn 1.2 v4 + 1.3. Xem `03_moi_truong/storyboard/storyboard.md` và `storyboard/bang/storyboard_trang_01.png`, `_02.png`. Người dùng đã chọn: S01–S02 Vịt đứng trên ghế đẩu, từ S03 hai nhân vật ngồi đối diện qua bàn; chiều cao tạm Bò ~1.7 m, Vịt ~0.9 m; ảnh Bò = `bo_bia_turnaround_ref_01.jpg`; S09 qua vai Bò thấy Vịt. → **v2 (2026-11-17)** theo yêu cầu người dùng: **nhân vật 3D trong bếp thật như ảnh tham chiếu ban đầu** (người dùng đã duyệt phong cách qua ảnh thử S02); thêm 4 đĩa rau câu nhỏ quanh khay (đã thêm cả vào set 3.1); S01 đổi sang góc chính diện hai nhân vật. Bảng: `storyboard/bang_v2/`. Người dùng sửa tiếp (2026-11-17): S06 Vịt thản nhiên; S07 Bò mắt tròn sững sờ theo ảnh người dùng gửi; S08 Vịt che mỏ vì đang nhai, không ngượng; S09 đổi sang qua vai Vịt thấy Bò lờ đờ gật gù. ⚠ S01, S06, S08, S09 và các đĩa rau câu thêm giờ khác bảng 1.2 v4 của #1 → người dùng chọn **báo #1 cập nhật 1.2** (2026-11-17), #3 đã gửi #1 danh sách 6 điểm. **Đã giải quyết:** #1 khóa 1.2 bản v5 (2026-11-17); storyboard.md và chú thích bảng v2 đã khớp v5. **Chờ người dùng duyệt storyboard v2.**
3b. Chỗ đứng đề xuất: Vịt ở cạnh phải bàn gần góc trước (cận Vịt có nền là bàn và bếp), Bò sau lưng bên trái Vịt (cận Bò có nền là sân trước). Bò đi từ cửa phòng khách vòng ra sau lưng Vịt ở S01. Chờ người dùng duyệt. Vị trí nhân vật theo từng shot vẫn thuộc #5 > 5.1.

**Chờ từ Session khác:**
4. Tỷ lệ Bò Bía và Vịt Lộn (#2): 1.2 ghi hai nhân vật **đứng** cạnh bàn. Bàn nháp cao 0.95 m, ghế đẩu 0.69 m theo người thật, sẽ chỉnh khi #2 chốt chiều cao.

### #4_sound

1. ~~**Giọng thoại (4.1):** người dùng chọn cắt giọng lồng tiếng Việt có sẵn trong clip ref (2026-11-17), trái với khóa cũ của 1.1. Chờ #1 khóa lại.~~ → **#1 đã đổi khóa 1.1 mục Giọng** (2026-11-17): cắt từ audio clip ref 0–16.46s (= f1–395), giữ đúng vị trí gốc. Hình và nhạc vẫn làm mới.
2. ~~**Tách giọng:** chờ người dùng chọn cách tách.~~ → **Không tách** (người dùng, 2026-11-17). → **Đổi lại cùng ngày:** người dùng yêu cầu bỏ tạp âm (qua #6), rồi chọn **bản làm sạch V1 bằng ffmpeg**. → **Đổi lần nữa cùng ngày:** người dùng yêu cầu "loại bỏ toàn bộ tạp âm" và chọn **DeepFilterNet**. 4.1 khóa lần 3 (bản tách giọng v3), xem mục 2. **Chờ người dùng nghe bản tách giọng v3**, nhất là các đoạn cứu tiếng nói (f8–11, f33–35, f86–89, f129–131), và 2 tiếng đã bỏ ở f233, f360 (nếu là hơi thở cần giữ thì báo #4). Bản không cứu để so: `04_sound/thu_nghiem/4.1_thu_tachgiong_khong_cuu.wav`.
3. ~~**Lớp nền có phải nhạc không?**~~ → Không còn cần trả lời: ngoài đoạn thoại lớp nền đã hạ về 0; lúc đang nói còn sót, rõ nhất ở 12 đoạn cứu (khóa 4.1 lần 3).
4. **Ranh giới L01–L03:** **chờ người dùng nghe f1–80**. Nếu ranh giới câu thật nằm ở 2 chỗ trũng f32 và f63 thì lệch mốc 1.3, cần báo #1.
5. ~~**Câu handoff "tách giọng" của #1** ở 1.1 và 1.3 không còn khớp với 4.1.~~ → **#1 đã sửa** (2026-11-17): handoff #4 ở 1.1, 1.3 và 2 bản chép ở đây giờ trỏ về khóa 4.1.
6. **Nhạc nền 4.2:** người dùng chọn tự gửi file (2026-11-17). Yêu cầu: nhạc nhẹ nhàng, làm mới (không dùng nhạc clip gốc), dài tới f431 (17,96s). **Chờ file** trong `04_sound/nguon_nguoi_dung/`. _(#6 báo: script `06_render/scripts/6_ghep_am_thanh.sh` tự hạ nhạc khi có thoại, nên #4 không cần hạ trước. Âm thanh môi trường đã bỏ: 4.3 không dùng.)_
7. ~~**Âm thanh môi trường 4.3:** người dùng chọn tự gửi file.~~ → **Bỏ** (người dùng, 2026-11-17): "Loại bỏ toàn bộ âm thanh môi trường. chỉ giữ lại giọng nhân vật và nhạc nền". 4.3 khóa "không dùng".

### #5_blender

1. ~~Duyệt clip nháp 5.1~~ → **Duyệt nguyên trạng, khóa 5.1** (2026-11-17). Hiểu theo bản đã duyệt: đường đi của Bò ở S01 giữ theo dấu sàn 3.1; previs giữ 1280×720; khung S10 để 3.3 xử lý.

**Chờ từ Session khác, để mở `5.2` và `5.3`:** rig 2.3 và pose/biểu cảm (#2), chiều cao nhân vật (#2), camera chính thức (3.3), ánh sáng (3.2), chất liệu (2.1). ~~Tiếng thật (#4)~~ → đã có (xem dưới).

> 2026-11-17: **nguồn khớp khẩu hình cho 5.2** = `04_sound/4.1_voice_rau_cau_f001-395_48k_tachgiong_v3.wav` (#4 khóa 4.1 lần 3: tách giọng bằng DeepFilterNet, ngoài các đoạn thoại thì im; chi tiết ở `04_sound/4.1_voice_over_thoai.md`). 48 kHz, 790.000 mẫu = 16.458s = `f1–395`, mẫu đầu = f1 (#5 đã kiểm bằng ffprobe). Lệch so với bản gốc 0,25 ms (≈0,6% của 1 frame), không cần đối chiếu lại 1.3. **Người dùng chưa nghe bản tách giọng, file có thể còn đổi:** trước khi keyframe khẩu hình ở 5.2, kiểm tra lại dòng này và file khóa của 4.1. Không dùng `_lamsach.wav` (V1), các bản tách giọng trước, hay file gốc `4.1_voice_rau_cau_f001-395_48k.wav`.

### #6_render

1. **Bản nhân vật thật chuyển động** (2026-11-17): Blender chưa có model nên phải dùng AI video. ~~Đề xuất Google Flow Omni Flash 360p, khoảng 40 credit~~ → người dùng chọn **Seedance 2.5** (2026-11-17). Seedance 2.5 không có trên Google Flow; đường chạy trên máy là nền tảng KIE (`api.kie.ai`). Người dùng đã đặt khóa KIE thật (2026-11-17), KIE chấp nhận. Model: `bytedance/seedance-2-5`, 480p giá 28 credit/giây (0,14 USD), clip ngắn nhất 4 giây = 112 credit; 10 shot = 1.120 credit (5,60 USD). Người dùng nạp credit, số dư 1.037,33 và đặt trần **1.000 credit** (2026-11-17). Kế hoạch đề xuất: `06_render/seedance_v001/ke_hoach_1000_credit.md` — gộp shot cùng camera thành 7 lượt (30 giây): Flash 555 credit, bản thường 840 credit; thử S10 bằng Flash (74 credit) trước. Người dùng duyệt lượt thử bằng Flash. **Lượt thử G7 (S10) đã chạy 2026-11-17: thành công, tốn 74 credit, số dư 963,33.** Khung đầu gần như trùng ảnh storyboard; mõm mở đúng lúc giọng 4.1 bắt đầu, dư khoảng 5–6 frame ở cuối câu. Kết quả soát: `06_render/seedance_v001/nhat_ky_render.md`; clip: `06_render/seedance_v001/G7_S10/`. Người dùng xem lượt 1 và yêu cầu chỉnh (nền chuyển động nhẹ, ánh mắt không quá thấp). **Lượt 2 của S10 đã chạy 2026-11-17: thành công, 74 credit; tổng đã tiêu 148, số dư 889,33.** Kế hoạch cập nhật sau khi soát độc lập (mục 9 của `ke_hoach_1000_credit.md`): còn 6 lượt, 518 credit, tổng dự kiến 666. Người dùng duyệt lượt 2 và cho chạy 6 lượt còn lại. **Đã render đủ 10 shot (2026-11-17): 8 lượt tính tiền, không lượt lỗi, tổng 666 credit, số dư KIE 371,33, còn 334 credit trong trần.** Bản dựng: `06_render/preview_v002/rau_cau_preview_v002_seedance.mp4`. Prompt camera và chuyển động 10 shot (tiếng Việt): `06_render/seedance_v001/prompt_camera_chuyen_dong_10_shot.md`. Người dùng xem v002, dừng dùng Seedance và cho phụ đề về phía dưới → bản v003. Điểm lệch đã biết: S01 Bò đi thẳng tới cạnh Vịt, không vòng ra sau lưng; S02 Vịt nhấc khuôn xong mới nói; S04 theo khung cận của S06; khẩu hình canh bằng đổi tốc độ, chưa có người nghe kiểm.
2. **Biểu cảm Bò ở S09**: #2 khóa B05 "mắt mở to tròn, đứng hình"; 1.2 v5 và storyboard v2 ghi "mắt lờ đờ, gật gù" (mắt mở to nằm ở S07). Bản xem thử theo storyboard v2. ~~Chờ người dùng chọn.~~ → **Người dùng chọn giữ 1.2 v5** (2026-11-24): mắt lờ đờ, gật gù. Bản xem thử đã đúng hướng này.
3. ~~Vị trí phụ đề từng câu: #6 đặt tạm, chờ duyệt.~~ → Người dùng chốt **phụ đề cố định phía dưới** (2026-11-17), đã áp vào bản v003. ~~Khóa 1.3 của #1 còn ghi "đặt cạnh người nói": cần #1 cập nhật cho khớp.~~ → **#1 đã cập nhật khóa 1.3** (2026-11-24).
4. _(6.1, từ 2026-11-16)_ Độ phân giải bản cuối và cách làm bản dọc 9:16; công cụ hậu kỳ; danh sách file giao.
5. **Âm thanh** (người dùng, 2026-11-17, sau khi xem v003): "loại bỏ tạp âm, dùng nhạc nền nhẹ nhàng, âm thanh môi trường không quá ồn, tiếng xào nấu hiện tại quá to". Tiếng của bản v003 chỉ là file giọng 4.1; "tiếng xào nấu" là lớp nền gốc nằm sẵn trong file đó (dải 3–10 kHz khoảng −29 dB suốt f1–395). Người dùng bảo báo #5; vì việc thuộc 4.1/4.2/4.3, #6 đã gửi yêu cầu chi tiết cho **#4** và báo **#5** (file giọng là nguồn khớp khẩu hình của 5.2). Người dùng bảo "Kêu #4 làm việc, sau đó ghép lại vào clip". **#4 đã giao giọng 4.1 làm sạch (bản V1 người dùng chọn), #6 đã ghép thành bản v004.** Sau khi xem v004, người dùng yêu cầu thêm: "Kêu #4 loại bỏ toàn bộ tạp âm" và "Loại bỏ toàn bộ âm thanh môi trường. chỉ giữ lại giọng nhân vật và nhạc nền" → đã chuyển cho #4 (kèm số đo: bản V1 vẫn còn tạp âm ở khoảng nghỉ ngắn và dưới giọng). **#4 đã giao giọng tách bằng DeepFilterNet, #6 đã ghép thành bản v005.** **Còn chờ:** người dùng gửi file nhạc nền (4.2) vào `04_sound/nguon_nguoi_dung/` và #4 xuất file riêng. Không còn lớp môi trường (4.3). #6 ghép bản tiếp theo bằng `6_ghep_am_thanh.sh` với `giong=` và `nhac=`.

---

## 4. QUY TẮC VẬN HÀNH (TÓM TẮT)

1. **Cô lập phạm vi** — chỉ làm đúng Sub-session đang mở; không sửa thông số đã khóa khi chưa được yêu cầu.
2. **Không suy diễn** — thiếu dữ liệu đầu vào thì hỏi lại trước khi viết script/nội dung.
3. **Lock & Handoff** — xong mỗi Sub-session xuất khối `[LOCKED]` / `[ASSETS / OUTPUT]` / `[NEXT HANDOFF]` và ghi vào mục 2.
4. **Điều hướng** — `Vào #N > N.x` để chuyển ngữ cảnh (nhắc lại `[LOCKED]` liên quan); `[STATUS]` để xem bảng tiến độ.
5. **Phiên song song** — mỗi Session có phiên Claude riêng (xem mục 5). File này dùng chung: đọc lại ngay trước khi sửa, chỉ sửa đúng dòng của Session mình, không ghi đè cả file, không sửa file trong thư mục của Session khác.

---

## 5. PHIÊN LÀM VIỆC

Cấu trúc: phiên lớn **"Rau_cau"** điều phối toàn tập (`[STATUS]`, chuyển giao giữa các Session). Sáu phiên con #1–#6 nằm lồng dưới phiên Rau_cau trong nhóm sidebar **"Halo_Cub — Rau_cau"**, sắp xếp theo tên (#1 → #6).

| Session | Phiên |
|---|---|
| _(phiên lớn)_ | "Rau_cau": điều phối, không làm nội dung của Session nào |
| #1_kich_ban | "#1_kich_ban — Rau_cau" (`s1-kich-ban`), nhận lại 1.1 đang làm dở |
| #2_nhan_vat | "#2_nhan_vat — Rau_cau" (`s2-nhan-vat`) |
| #3_moi_truong | "#3_moi_truong — Rau_cau" (`s3-moi-truong`) |
| #4_sound | "#4_sound — Rau_cau" (`s4-sound`) |
| #5_blender | "#5_blender — Rau_cau" (`s5-blender`) |
| #6_render | "#6_render — Rau_cau" (`s6-render`) |
