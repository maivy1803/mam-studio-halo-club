# SESSION SYNC — Mam_Studio / Halo_Cub (2026-11-29)

> Bản đồng bộ toàn bộ phiên chính và phiên con trên máy Mac, chốt ngày 2026-11-29. Không sửa lỗi, không kiểm tra lại nội dung.
> Phiên mới nạp lại ngữ cảnh: đọc file này trước, rồi `Halo_Cub/Rau_cau/PROJECT_INDEX.md` (nguồn sự thật của tập 1), rồi hai file trong `_sessions/docs/`.
> Bản trước: `Halo_Cub/Rau_cau/Rau_cau_SESSION_ZIP_2026-11-16.md` (từ máy Windows).

---

## 1. Repo này chứa gì

| Đường dẫn | Nội dung |
|---|---|
| `Halo_Cub/Rau_cau/` | Tập 1 Rau_cau: #1 kịch bản, #2 nhân vật, #3 môi trường và storyboard (đủ 10 panel), #4–#6 còn trống |
| `Halo_Cub/00_series/nhan_vat/tham_chieu/` | 7 sheet nhân vật người dùng gửi ngày 2026-11-27 (bo, vit, cho, ga, meo, heo_hong, heo_den_trang) |
| `Halo_Cub/00_series/sound/4.1_voice_nhan_vat/` | Kết quả phiên con 4.1: giọng ứng viên của 7 nhân vật, `ung_vien_tat_ca.json`, script `_tools/voice_candidates.py` |
| `.claude/skills/ve-storyboard-phim-ngan/` | Skill vẽ storyboard; có thêm `scripts/ghep_storyboard.swift` (bản macOS) cạnh `ghep_storyboard.ps1` (bản Windows) |
| `_sessions/docs/` | Bản xuất markdown của doc bible nhân vật: tab 1 (bible) và tab 2 (Voice) |
| `_sessions/transcripts/` | Transcript đầy đủ của phiên chính và phiên con (zip xuất từ app) |
| `_sessions/memory/` | Hai ghi nhớ của Claude về dự án này |

Thư mục gốc trên Mac: `/Users/mac/Projects/thomhouse-soraflow/` (đóng vai thư mục `Mam_studio` bên Windows). Repo này là bản sao, dựng ở `/Users/mac/Projects/mam-studio-halo-club/`.

---

## 2. Các phiên

| Phiên | ID | Trạng thái |
|---|---|---|
| Phiên chính "Đồng bộ file Rau cau" (Mac) | Claude Code `f97fab76-ce41-491b-9ac9-954cf7460b26` | Điều phối, storyboard, bible, đồng bộ |
| Phiên con "#4_sound 4.1 — Voice nhân vật Halo_Cub" (Mac) | `local_f8292ff1-e6d7-43c4-ad16-56076062d1c2`, Claude Code `0c688570-055c-429d-96e1-5df270bdbb25` | Đã làm 24 giọng ứng viên, **đang chờ người dùng chọn** |
| Phiên Rau_cau và #1–#6 (Windows) | Xem bản SESSION_ZIP 2026-11-16 | Không có trên máy Mac |

---

## 3. Phiên chính đã làm gì

1. **2026-11-16 — Đồng bộ zip từ Windows.** Giải nén `Rau_cau_SESSION_ZIP_2026-11-16.zip` vào thư mục dự án, giữ nguyên, không sửa lỗi.
2. **Cài PowerShell 7.6.9** (`brew install powershell`). `ghep_storyboard.ps1` vẫn không chạy trên Mac vì System.Drawing cần GDI+ của Windows.
3. **Viết `ghep_storyboard.swift`** (cùng tham số, cùng bố cục, cùng tên file ra). Cách chạy đã ghi trong SKILL.md, mục 6.
4. **Render storyboard S08–S10** bằng Google Flow trên Mac. Tài khoản Flow trên Mac là thomhouseq7, không phải tài khoản Pro bên Windows. Project Flow mới: "Halo_Cub Rau_cau - storyboard" (`99ff0079-850e-49d6-a850-cb115a283e93`). Model nano2, 3 ảnh tham chiếu mỗi panel, tốn 0 credit. Ảnh ở `storyboard/flow/SB_S08–S10.jpg`, bảng ghép mới ở `storyboard/bang/`. Ghi chép render và lỗi từng panel ở cuối `storyboard/storyboard_bang_panel_NHAP.md`:
   - S08: Vịt nhỏ hơn khung blockout, đầu chưa cúi rõ.
   - **S09: Vịt đứng trên mặt bàn**, trong khi blockout đặt Vịt sau bàn. Chưa vẽ lại.
   - S10: đầu Bò chỉ cúi rất nhẹ.
5. **2026-11-27 — Bible nhân vật (nháp).** Doc Claude Docs: https://claude.ai/artifact/3A7tALspVQQcH1ucPir83s (id `11783665-8ee7-4d05-a50a-8f998581c25a`). Gồm bối cảnh nhà trọ Halo, 7 nhân vật, sơ đồ quan hệ, gợi ý giọng, danh sách cần chốt. Bản xuất: `_sessions/docs/bible_tab1_nhan_vat.md` (sơ đồ quan hệ không xuất được ra markdown, chỉ còn dòng chú thích).
6. **Lưu 7 sheet nhân vật** vào `Halo_Cub/00_series/nhan_vat/tham_chieu/`.
7. **Mở phiên con #4_sound 4.1** để làm giọng bằng VoiceStudio.

---

## 4. Phiên con 4.1 Voice đã làm gì

- VoiceStudio chạy cục bộ, miễn phí: backend `http://127.0.0.1:3900`, model OmniVoice. Giọng thiết kế bằng giới tính, tuổi, 5 mức cao độ và seed; id của hồ sơ giọng chính là voice id.
- Đã có **24 voice id ứng viên** cho 7 nhân vật, mỗi giọng đã đọc câu thử. Bảng đầy đủ: tab "Voice" của doc (bản xuất `_sessions/docs/bible_tab2_voice.md`) và `Halo_Cub/00_series/sound/4.1_voice_nhan_vat/ung_vien_tat_ca.json`.
- **Chưa khóa giọng nào.** Người dùng cần nghe và chọn.
- Giới hạn: VoiceStudio không chỉnh được giọng Nam hay Bắc, và bỏ qua các từ tả chất giọng. Whisper nghe "Duma" của Bò thành "Zuma", cho thấy giọng đọc thiên về Bắc hoặc giọng chuẩn. Muốn giọng Nam có thể phải clone từ một giọng mẫu miền Nam; nguồn giọng mẫu do người dùng quyết.

---

## 5. Đang chờ người dùng

**Bible nhân vật (mục 5 của doc)**
- Tên series là "Halo club" hay "Halo_Cub"?
- Tên 5 nhân vật đề xuất: Chó Xúc Xích, Gà Kho, Mèo Mướp, Heo Quay, Heo Ba Chỉ.
- Giới tính đề xuất: Mèo Mướp và Heo Quay là nữ, còn lại là nam.
- Sheet Bò mới có thay hai ảnh cũ ở 2.1 không; giữ hay bỏ bầu vú.
- Nghề và quan hệ đề xuất giữ hay đổi.
- Giọng vùng miền: cả xóm giọng Nam, hay riêng Gà Kho giọng Bắc.
- Độ tuổi khán giả (quyết định mức chửi thề của cả series).

**Voice:** chọn giọng cho từng nhân vật trong 24 ứng viên; quyết có clone giọng Nam hay không.

**Storyboard:** vẽ lại S09 (thêm 1 ảnh) hay giữ; duyệt storyboard để khóa.

**Còn mở từ bản 2026-11-16:** tỷ lệ chiều cao Bò/Vịt; đứng hay ngồi ở S03–S10; logo Halo_Cub cho end card; mức nhân hóa, bảng màu, hướng asset 2.3.

---

## 6. Chưa làm

- `PROJECT_INDEX.md` **chưa cập nhật** storyboard S08–S10, bible nhân vật và voice (chờ duyệt; bản gốc vẫn ở máy Windows).
- Chưa viết `storyboard/storyboard.md` (skill yêu cầu khi khóa storyboard).
- Bước 5 của skill (ghép hai sheet nhân vật thành một ảnh tham chiếu) chưa có bản macOS.
- MCP `gflow` đã bị gỡ khỏi cấu hình của Claude trên Mac trong lúc làm; muốn dùng Flow lại phải thêm lại.

---

## 7. Nạp lại ở phiên mới

1. Đọc file này, rồi `Halo_Cub/Rau_cau/PROJECT_INDEX.md`, rồi `_sessions/docs/`.
2. Gõ `[STATUS]` hoặc `Vào #N > N.x` như quy trình 6 Session.
3. Việc nên làm tiếp: chốt các điểm ở mục 5, chọn giọng 4.1, quyết S09, rồi cập nhật PROJECT_INDEX.

---

## 8. Gộp với bản bàn giao Windows (tối 2026-11-29)

- Repo giờ gồm hai phần. **Bản Windows 2026-11-25:** `du_an/`, `claude/`, `HUONG_DAN_MAC.md`, `_file_khong_dua_len.tsv`. **Bản Mac:** các mục 1–7 ở trên.
- **34 transcript phiên Windows** (phiên mẹ halo-club-mv và các sub-session #1–#5) đã giải nén vào `~/.claude/projects/-Users-mac-Projects-mam-studio-halo-club/`. Mở lại bằng `claude --resume` trong thư mục repo. Bảng ID ở `HUONG_DAN_MAC.md`, mục 5. Sidebar app và liên kết phiên mẹ với sub-session không chuyển được.
- **Bộ nhớ dự án** của thư mục repo: 9 ghi nhớ của `Mam_Studio_Kit` và 2 ghi nhớ Halo_Cub từ Mac.
- **Skill:** đã thêm 32 skill vào `~/.claude/skills/`. Không ghi đè 13 skill remotion có sẵn. Skill `ve-storyboard-phim-ngan` dùng bản Mac trong `.claude/skills/`.
- **Chưa chuyển:** video và âm thanh bên Windows (khoảng 2,1 GB, danh sách ở `_file_khong_dua_len.tsv`), MCP và API key, plugin.
