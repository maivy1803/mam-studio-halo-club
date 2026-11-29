# PROJECT_INDEX — Mam_Studio / Halo_Cub / Tập 1: Rau_cau

> File trạng thái gốc của tập. Cập nhật sau mỗi phiên làm việc.
> Cập nhật lần cuối: 2026-11-16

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
- [ ] `4.1_voice_over_thoai` — kịch bản thu/AI voice, tông giọng, tốc độ, timestamp
- [ ] `4.2_nhac_nen_bgm` — thể loại, tiết tấu, điểm nhấn hài
- [ ] `4.3_hieu_ung_sfx` — bảng SFX theo mốc thời gian/frame

### #5_blender — Dựng cảnh, Animation & Script bpy → `05_blender/`
- [ ] `5.1_blockout_previs` — dựng thô bố cục, vị trí, camera thô
- [ ] `5.2_animation_va_chuyen_dong` — keyframe diễn xuất, biểu cảm, camera chi tiết
- [ ] `5.3_shading_lighting_setup` — vật liệu, ánh sáng, collection, tối ưu scene

### #6_render — Kết xuất, Hậu kỳ & Kiểm duyệt → `06_render/`
- [ ] `6.1_cau_hinh_render` — engine, samples, độ phân giải, định dạng, passes
- [ ] `6.2_hau_ky_ghep_noi` — compositing, ghép âm thanh, cắt ghép
- [ ] `6.3_qa_va_xuat_ban` — đối chiếu với #1 và #2 trước khi xuất bản

---

## 2. SỔ KHÓA DỮ LIỆU (LOCK LOG)

Mỗi Sub-session hoàn thành sẽ ghi một khối theo mẫu dưới đây.

### Project Brief — khóa ngày 2026-11-16
- `[LOCKED]`: Dự án `Mam_Studio`; series `Halo_Cub`; tập 1 `Rau_cau`; clip hài cho YouTube/TikTok/MXH; khung `16:9` có safe zone cho crop dọc; thời lượng `15–30s`.
- `[ASSETS / OUTPUT]`: `PROJECT_INDEX.md`; 6 thư mục `01_kich_ban` → `06_render`.
- `[NEXT HANDOFF]`: Sang `1.1_y_tuong_logline` — cần FPS và tình huống hài cốt lõi của tập `Rau_cau`.

### #1_kich_ban > 1.1_y_tuong_logline — khóa ngày 2026-11-16
- `[LOCKED]`:
  - FPS = `24` → `15s` = 360 frame, `30s` = 720 frame.
  - **Tình huống hài cốt lõi**: gag "rau câu cũng là rau", theo clip tham chiếu. Bác sĩ dặn ăn nhiều rau, "rau gì cũng được" → Vịt chọn rau câu (chơi chữ) → Bò bóc mẽ → khoảng lặng → Bò xin ăn ké (đảo chiều). Cấu trúc 5 nhịp: Setup → Build → Punch 1 chơi chữ → Khoảng lặng → Punch 2 đảo chiều.
  - **Nhân vật A = Bò Bía** (con bò): người hỏi vặn, bóc mẽ, rồi quay ra xin ăn ké.
  - **Nhân vật B = Vịt Lộn** (con vịt): người làm rau câu, tự hào, lách lời dặn của bác sĩ, bị bóc mẽ thì ngượng.
  - **Bối cảnh**: ngoài trời như clip, sân vườn và bàn ăn.
  - **Thông điệp**: thuần giải trí.
  - **Mức độ ngôn ngữ**: giữ nguyên như clip. Xưng "tao/mày", có lóng, **giữ cả từ chửi thề "Duma" ở câu mở đầu** của Bò.
  - **Thoại**: **bám sát toàn bộ lời thoại (phụ đề tiếng Việt) của clip ref**, giữ nguyên câu chữ. _Đổi theo yêu cầu người dùng 2026-11-16, thay cho mục cũ "thoại viết lại bằng lời riêng"._
  - **Hình & tiếng**: làm mới hoàn toàn, không dùng hình, giọng hay nhạc của clip gốc. Rau câu phải xuất hiện trong hình.
  - **Logline**: _"Được bác sĩ dặn 'ăn rau gì cũng được', Vịt Lộn chọn rau câu, còn Bò Bía, đứa định bóc mẽ, lại xin ăn ké."_
- `[ASSETS / OUTPUT]`:
  - `01_kich_ban/1.1_y_tuong_logline.md`: **nguồn khóa của 1.1**.
  - `01_kich_ban/1.1_phan_tich_clip_tham_chieu.md`: phân tích clip tham chiếu (10 shot, thoại, nhịp hài, quy đổi 24fps ≈ 16.5s ≈ 395 frame). Chỉ để tham khảo.
  - `01_kich_ban/tham_chieu/keyframes_S01-S10.jpg`: khung đại diện từng shot của clip.
- `[NEXT HANDOFF]`:
  - **#1 > 1.2**: đã khóa, xem khối bên dưới.
  - **#2_nhan_vat**: đã có tên, vai và tính cách để mở `2.1`. Thoại có chửi thề nên nội dung thiên về teen và người lớn, liên quan câu 7 về độ tuổi khán giả của #2 (người dùng vẫn là người quyết định).
  - **#3_moi_truong**: bối cảnh sân vườn và bàn ăn ngoài trời. Prop rau câu xem khối 1.2.
  - **#4_sound**: tông thoại là bạn thân cà khịa, xưng "tao/mày", có một từ chửi thề ở câu mở đầu. Thoại nguyên văn clip đã có trong bản nháp 1.2; timing từng câu chờ 1.3.
  - **#6_render**: vì thoại có từ chửi thề, ở 6.3 cần kiểm tra cài đặt độ tuổi khi xuất bản (YouTube không đánh dấu "dành cho trẻ em"). Thoại lấy nguyên từ phụ đề chế của @just.thoanh, nên cân nhắc ghi credit ý tưởng khi đăng.

### #1_kich_ban > 1.2_phan_canh_shotlist — khóa ngày 2026-11-16 (bản v4: giữ nguyên hành động và thoại clip ref, chỉ đổi đồ nướng thành rau câu)
- `[LOCKED]`:
  - **10 shot, 395 frame = 16.46s @24fps**. Frame đánh số từ 1, khoảng đóng. Cắt thẳng, một set.
  - Thoại nguyên văn clip. Câu ở S05 và câu "Ok." ở S10 là Vịt, nói ngoài khung.
  - Rau câu trong cảnh: khối Vịt nhấc khuôn ra ở S02, và vài cục nhỏ cạnh nồi (set 3.1).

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

  - Nhịp hài: Setup f1–86, Build f87–230, Punch 1 f231–286, Khoảng lặng f287–360, Punch 2 f361–395.
- `[ASSETS / OUTPUT]`: `01_kich_ban/1.2_phan_canh_shotlist.md`.
- `[NEXT HANDOFF]`:
  - **#2**: pose theo cột Hành động.
  - **#3**: đạo cụ gồm khuôn, đĩa, khối rau câu (S02) và vài cục nhỏ cạnh nồi; 10 camera theo cột Khung.
  - **#4**: thoại theo 1.3, SFX theo bảng frame.
  - **#5**: blockout một set, 10 camera `f1–395`.

### #1_kich_ban > 1.3_thoai_va_nhip — khóa ngày 2026-11-16
- `[LOCKED]`:
  - **Tổng tập: 431 frame = 17.96s**, gồm 10 shot `f1–395` (khóa ở 1.2) và end card `f396–431`.
  - 13 câu thoại nguyên văn, mỗi câu có khung frame đo từ phụ đề clip ref (sai số ±1 frame). Khi thu giọng được lệch ±3 frame, không vượt điểm cắt shot.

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

  - **Phụ đề trên hình**: giống clip, chữ trắng viết thường, đặt cạnh người nói, hiện đúng frame từng câu.
  - **End card**: `f396–431`, logo Halo_Cub và chữ "Tập 1: Rau câu". Logo **chưa có file**.
- `[ASSETS / OUTPUT]`: `01_kich_ban/1.3_thoai_va_nhip.md`.
- `[NEXT HANDOFF]`: **#1_kich_ban đã khóa xong cả 3 sub-session.**
  - **#2**: thoại L03 là **"mạy"**, không phải "mậy".
  - **#4**: thu hoặc tạo giọng theo bảng trên.
  - **#5**: khớp khẩu hình theo frame. L08 và L13 nói ngoài khung. Phần 3D là `f1–395`.
  - **#6**: phụ đề và end card; bản crop dọc phải dời phụ đề vào trong khung. Cần logo Halo_Cub. Kiểm tra cài đặt độ tuổi vì có chửi thề.

### #2_nhan_vat > 2.1_Bo_bia + 2.2_Vit_lon — đang làm (mở 2026-11-16; mỗi nhân vật một sub-session và một thư mục)
- `[LOCKED]`:
  - **2.2 Vịt Lộn — concept chuẩn** (khóa 2026-11-16): sheet 4 góc `02_nhan_vat/2.2_Vit_lon/tham_chieu/Duck_character_turnaround_sheet_3af3b1fe.jpg` + sheet 6 biểu cảm `.../Duck_character_turnaround_sheet_ebd7d6f6.jpg` (tên có chữ "turnaround" nhưng là sheet biểu cảm), người dùng gửi và lưu ngày 2026-11-16. Thay cho `vit_lon_ref_01_tu_sheet_chung.jpg` (chỉ còn là tham khảo).
  - **2.2 Vịt Lộn — mắt** (khóa 2026-11-16): mắt **hạt cườm**: nhỏ, tròn, đen bóng, một chấm sáng, **không lòng trắng, không tròng màu, không mí kiểu người**, không phải mắt to kiểu hoạt hình. Biểu cảm theo sheet biểu cảm: **cười** = mắt nhắm thành vòng cung nhỏ "^ ^"; **khó chịu / liếc** = lông tơ phía trên che bớt mắt, đầu và mỏ quay ngang; **cau mày** = nếp lông nhíu chữ V giữa hai mắt; **ngạc nhiên** = mắt to hơn một chút, vẫn đen bóng không lòng trắng. Ngoài ra diễn bằng góc đầu, mỏ và cánh.
  - **2.2 Vịt Lộn — má** (khóa 2026-11-16): **không có má hồng**. Mặt chỉ một màu lông tơ kem như ảnh tham chiếu, kể cả lúc ngượng hay tức.
- `[ASSETS / OUTPUT]` _(tham chiếu & test, **chưa khóa**)_:
  - `02_nhan_vat/2.1_Bo_bia/tham_chieu/bo_bia_turnaround_ref_01.jpg`: sheet 4 góc của Bò Bía do người dùng cung cấp (2026-11-16).
  - `02_nhan_vat/2.1_Bo_bia/flow_test/bo_bia_turnaround_12s_prompt.md`: prompt Google Flow cho clip test 12s (Shot A thoại 4s + Shot B turnaround 360° 8s), kèm kết quả và nhận xét.
  - `02_nhan_vat/2.1_Bo_bia/flow_test/bo_bia_test_12s_1x1.mp4` (720×720) và `bo_bia_test_12s_16x9.mp4` (1280×720): clip test đã ghép, 24fps, ~12s; clip gốc `bo_bia_shotA_4s_raw.mp4`, `bo_bia_shotB_8s_raw.mp4`. Tốn 19 credit Flow.
  - `02_nhan_vat/3D_cow_character_concept_render_5e7e22e8.jpg`: sheet 4 góc chung của Bò + vịt con tóc đen cắt bát (do người dùng để vào). Đã tách thành `2.1_Bo_bia/tham_chieu/bo_bia_ref_02_tu_sheet_chung.jpg` và `2.2_Vit_lon/tham_chieu/vit_lon_ref_01_tu_sheet_chung.jpg`.
  - `02_nhan_vat/2.2_Vit_lon/flow_test/vit_lon_turnaround_12s_prompt.md`: prompt Google Flow cho clip test 12s của Vịt Lộn (Shot A "Khi dễ tao mậy" 4s + Shot B turnaround 8s), kèm kết quả và nhận xét.
  - `02_nhan_vat/2.2_Vit_lon/flow_test/vit_lon_test_12s_1x1.mp4` (720×720) và `vit_lon_test_12s_16x9.mp4` (1280×720): clip test đã ghép, 24fps, ~12s; clip gốc `vit_lon_shotA_4s_raw.mp4`, `vit_lon_shotB_8s_raw.mp4`. Tốn 19 credit Flow (tổng 2 nhân vật: 38).
  - `02_nhan_vat/2.2_Vit_lon/flow_test/vit_lon_shotA_4s_raw_v2.mp4`: chạy lại Shot A sau khi khóa mắt hạt cườm + bỏ má hồng (7 credit, tổng 45). **Chưa đạt khóa**: Flow vẫn vẽ mắt kiểu người có lòng trắng, má hồng nhạt vẫn còn.
  - `02_nhan_vat/2.2_Vit_lon/flow_test/vit_lon_shotA_4s_raw_v3.mp4`: Shot A dùng 2 ảnh concept chuẩn làm ingredient (7 credit, tổng 52). **Đạt khóa mắt hạt cườm + không má hồng**. Bản ghép mới: `vit_lon_test_12s_1x1_v3.mp4` (720×720) và `vit_lon_test_12s_16x9_v3.mp4` (Shot B vẫn là bản cũ). Rút ra: **muốn Flow giữ đúng mắt thì phải gắn sheet biểu cảm làm ingredient** và trỏ từng nhịp diễn vào một ô của sheet.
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

### #4_sound — chưa làm
- `[LOCKED]`: _chưa có_
- `[ASSETS / OUTPUT]`: _chưa có_
- `[NEXT HANDOFF]`: _chưa có_

### #5_blender — chưa làm
- `[LOCKED]`: _chưa có_
- `[ASSETS / OUTPUT]`: _chưa có_
- `[NEXT HANDOFF]`: _chưa có_

### #6_render — chưa làm
- `[LOCKED]`: _chưa có_
- `[ASSETS / OUTPUT]`: _chưa có_
- `[NEXT HANDOFF]`: _chưa có_

---

## 3. CÂU HỎI ĐANG CHỜ XÁC NHẬN

### #1_kich_ban

1. ~~FPS mong muốn: 24 / 30 / 60?~~ → đã chốt `24` (2026-11-16)
2. ~~Ý tưởng / tình huống hài cốt lõi của tập `Rau_cau`?~~ → **1.1 đã khóa 2026-11-16**: gag "rau câu cũng là rau"; **Bò Bía** (A) & **Vịt Lộn** (B); ngoài trời; thuần giải trí; ngôn ngữ giữ nguyên như clip (có chửi thề ở câu mở đầu). Xem `01_kich_ban/1.1_y_tuong_logline.md`.
3. ~~_(1.2)_ Xác nhận shotlist~~ → **1.2 đã khóa 2026-11-16**: 10 shot, 395 frame, thoại nguyên văn clip. S05 và "Ok." ở S10 là Vịt.
4. ~~_(1.3)_ End card? Phụ đề trên hình?~~ → **1.3 đã khóa 2026-11-16**: có end card `f396–431`; phụ đề đặt cạnh người nói như clip. Tổng tập 431 frame = 17.96s.
5. Logo series Halo_Cub cho end card: chưa có file. Người dùng cung cấp, hoặc chỉ định Session làm.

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
10. Ảnh Bò Bía có bầu vú (đặc điểm bò cái), trong khi người dùng gọi nhân vật là "him". Giữ như một nét hài hay bỏ đi?
11. Ảnh chuẩn của Bò Bía: ảnh gửi trong chat (`bo_bia_turnaround_ref_01.jpg`, mắt lờ đờ) hay Bò trong sheet chung (`bo_bia_ref_02_tu_sheet_chung.jpg`, mắt mở hơn, lông xám hơn)?
12. ~~Vịt Lộn: dùng vịt trong sheet chung làm chuẩn hay sẽ có ảnh riêng?~~ → **Có concept riêng** (sheet 4 góc + sheet biểu cảm, 2026-11-16), đã lưu trong `02_nhan_vat/2.2_Vit_lon/tham_chieu/`.
13. Cấu trúc mới (2.1 = Bò Bía, 2.2 = Vịt Lộn): expression sheet và pose theo shot (2.2 cũ) đặt trong thư mục từng nhân vật, hay gộp vào 2.3?
14. ~~Mắt Vịt Lộn: hạt cườm hay to tròn?~~ → **Hạt cườm như ảnh tham chiếu** (khóa 2026-11-16). ~~Má hồng Flow tự thêm ở Shot A: bỏ hay giữ?~~ → **Bỏ** (khóa 2026-11-16).
15. ~~Biểu cảm Vịt ở S02 ("Khi dễ tao mạy"): theo clip ref hay theo bản test "nghiêm túc, khó chịu"?~~ → **Theo clip ref**: tự hào, vênh, pha chút giả vờ phật ý (2026-11-16). Danh sách biểu cảm theo shot (nháp): `02_nhan_vat/bieu_cam/bieu_cam_theo_kich_ban.md`, B00–B08 và V00–V05. Sheet render chờ Flow rảnh (phiên #3 đang dùng).

### #3_moi_truong

**Chờ người dùng, để khóa `3.1`:**
1. ~~Ảnh tham chiếu là bếp-ăn **bán ngoài trời** (có mái che, một bên mở ra sân vườn). Khóa 1.1 và 1.2 ghi "sân vườn, bàn ăn ngoài trời". Vẫn coi là khớp, hay cần báo #1 đổi khóa?~~ → **Vẫn khớp**, không đổi khóa #1 (2026-11-16)
2. ~~Giữ bố cục ảnh 01 (bếp bên phải, vườn bên trái) hay lật gương theo ảnh 02?~~ → **Giữ ảnh 01** (2026-11-16)
3. Rau câu (1.2 yêu cầu: khuôn, đĩa, **nhiều rau câu**, thấy rõ ở S01, S02, S03, S08, S09): hình dạng, màu, số lượng, và đặt ở đầu bàn nào? → Người dùng giao #3 tự sắp xếp, rồi chỉnh (2026-11-16): **chỉ để vài cục nhỏ gần nồi**. Hiện có 4 cục nhỏ cạnh bếp ga, trên bàn không còn rau câu.
   - ⚠ **Lệch với khóa 1.2 của #1**: 1.2 ghi bàn phải có *nhiều* rau câu để câu "Làm nhiều dữ he" có nghĩa; S03 Bò liếc "đống rau câu trên bàn"; S09 "qua vai Bò, thấy bàn rau câu". ~~Chờ người dùng quyết: (a) báo #1 chỉnh 1.2 cho khớp bố trí mới, hay (b) giữ 1.2 và tăng lại rau câu.~~ → Người dùng chọn **(a) báo #1 chỉnh 1.2** (2026-11-16). #3 đã gửi #1 danh sách chỗ lệch. **Đã giải quyết:** #1 khóa 1.2 bản v4 (giữ nguyên hành động clip, rau câu gồm khối ra khuôn ở S02 + vài cục nhỏ cạnh nồi). #3 đã thêm khối rau câu vào blockout (2026-11-16).
5. **Storyboard** (người dùng yêu cầu bám sát kịch bản #1): bảng panel nháp `03_moi_truong/storyboard/storyboard_bang_panel_NHAP.md`, 10 panel chép nguyên văn 1.2 v4 + 1.3. Chưa render. Chờ người dùng chọn: đứng hay ngồi ở S03–S10; chỗ đứng/ngồi của Bò và Vịt; S09 qua vai Bò thấy gì; chiều cao tạm cho hình nộm; ảnh Bò Bía chuẩn (#2 chưa khóa).
3b. Chỗ đứng đề xuất: Vịt ở cạnh phải bàn gần góc trước (cận Vịt có nền là bàn và bếp), Bò sau lưng bên trái Vịt (cận Bò có nền là sân trước). Bò đi từ cửa phòng khách vòng ra sau lưng Vịt ở S01. Chờ người dùng duyệt. Vị trí nhân vật theo từng shot vẫn thuộc #5 > 5.1.

**Chờ từ Session khác:**
4. Tỷ lệ Bò Bía và Vịt Lộn (#2): 1.2 ghi hai nhân vật **đứng** cạnh bàn. Bàn nháp cao 0.95 m, ghế đẩu 0.69 m theo người thật, sẽ chỉnh khi #2 chốt chiều cao.

### #4_sound
_chưa có_

### #5_blender
_chưa có_

### #6_render
_chưa có_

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
