# SESSION ZIP — Mam_Studio / Halo_Cub / suc-vat-team / #2_character_sheet

> Bản nén toàn bộ phiên **#2_character_sheet** và các sub-session của nó, chốt lúc 2026-11-21.
> Dùng để nạp lại ngữ cảnh: cho phiên mới đọc file này trước, rồi đọc `Halo_Cub/suc-vat-team/PROJECT_INDEX.md` và file `.md` trong thư mục từng nhân vật.
> **Nguồn sự thật là `PROJECT_INDEX.md` và các file `.md` trong từng thư mục.** Nếu lệch với file này thì tin các file đó.
> **Ngoại lệ:** quy tắc 5 trong mục 4 của PROJECT_INDEX, và dòng 12 của `2.3_Meo/character_sheet/meo_tuxedo_character_sheet.md`, vẫn ghi "nhờ người dùng bấm Upload media". Câu đó **đã cũ**. Người dùng đã chốt: **tự tải ảnh lên Flow, không nhờ người dùng** (xem mục 1 và mục 4 dưới đây).
> Thư mục gốc: `E:\MikeVee\Freelancer\Hoat hinh AI\Mam_studio\` · Thư mục nhóm: `Halo_Cub\suc-vat-team\`

---

## 1. Vai trò và quy tắc

- Claude là **Production Coordinator**, trả lời bằng tiếng Việt, theo quy trình 6 Session + sub-session như tập Rau_cau.
- **Quy tắc bắt buộc** (mục 4 của PROJECT_INDEX):
  1. Chỉ làm đúng sub-session đang mở. Không sửa thông số đã khóa khi chưa được yêu cầu.
  2. Thiếu dữ liệu đầu vào thì hỏi lại.
  3. Xong sub-session thì ghi `[LOCKED]` / `[ASSETS / OUTPUT]` / `[NEXT HANDOFF]` vào PROJECT_INDEX.
  4. PROJECT_INDEX dùng chung: đọc lại ngay trước khi sửa, chỉ sửa dòng của mình, không sửa thư mục của sub-session khác.
  5. ~~Ảnh tham chiếu thì nhờ người dùng bấm "Upload media"~~ (quy tắc 5 cũ trong PROJECT_INDEX, đã bị thay bằng quy tắc người dùng dưới đây).
- **Quy tắc người dùng thêm trong phiên (2026-11-21):**
  - **Google Flow làm tay trong trình duyệt của app** (Ctrl+Shift+B). Không dùng MCP `google-flow` hay `flow-studio`.
  - **Tự tải ảnh tham chiếu lên Flow, không nhờ người dùng** (người dùng rất bực khi bị nhờ bấm Upload).
  - **Ảnh nhóm (lineup, avatar) không được đổi nét nhân vật.** Chỉ đổi biểu cảm, tư thế, khung. Ảnh ref biểu cảm chỉ lấy đúng thứ người dùng gọi tên. Muốn sửa ảnh thì hỏi trước.
    - Lệnh mới nhất của người dùng cho avatar: "giữ nguyên chất liệu nhân vật trong lineup".
    - **Chỗ vênh cần người dùng quyết:** lineup dùng Mèo v8b, Chó v8b; còn sub-session đã có bản mới hơn (Mèo v10b có nail, Chó v9b mắt thâm, lé).
    - Các khóa riêng thì luôn giữ, ví dụ mắt hạt cườm của Vịt.
  - **Muốn chi tiết y chang ảnh gốc thì cắt cận vùng đó làm tham chiếu**, đừng chỉ tả bằng chữ.
  - Tải file kết quả từ Flow về máy phải hỏi trước.
  - Không tự thêm chi tiết ngoài ảnh tham chiếu.

---

## 2. Brief nhóm suc-vat-team

| Mục | Giá trị |
|---|---|
| Dự án / Series | `Mam_Studio` / `Halo_Cub` |
| Nhóm | `suc-vat-team`, thư mục `Halo_Cub/suc-vat-team/` (người dùng chọn 2026-11-21) |
| Mục tiêu, nền tảng, khung hình, thời lượng, FPS | **chưa có**, đang chờ người dùng |
| Style chung | 3D lông xù, thú bông mập lùn như Bò Bía và Vịt Lộn (ở tập Rau_cau) |
| Tên nhóm trên avatar | `halo club` (người dùng gõ `halo_club`, sau bảo bỏ gạch dưới; thư mục series vẫn là `Halo_Cub`) |

---

## 3. Cấu trúc phiên trong app

Phiên lớn **Team-suc-vat** chỉ điều phối. **#2_character_sheet** điều phối các nhân vật. Mỗi nhân vật là một sub-session (một phiên riêng) lồng dưới #2.

| Phiên | ID trong app | Session Claude Code | Ghi chú |
|---|---|---|---|
| Team-suc-vat (phiên lớn) | `local_1cee1cdc-4775-41e9-8540-f5a309a33a0f` | — | Điều phối, tạo PROJECT_INDEX |
| #2_character_sheet | `local_78068ed1-d5a0-4324-a72f-388ff9d471aa` | `78068ed1-d5a0-4324-a72f-388ff9d471aa` | Điều phối #2.x, làm lineup và avatar nhóm |
| #2.1_Bo_bia | `local_c6d9ea04-70a9-419d-9d15-dbca28e2a233` | `e8b54497-c975-47d7-aae7-7214338fc2d7` | Bò Bía |
| #2.2_Vit_lon | `local_6ceac9db-b395-4ec6-b895-348990523844` | `06ec1f55-0257-4e6d-b08d-45ca80943a5a` | Vịt Lộn |
| #2.3_Meo | `local_7d2cb375-6a01-4870-84fb-15e7442d3812` | `7d2cb375-6a01-4870-84fb-15e7442d3812` | Mèo (tách ra từ #2 khi đang làm dở) |
| #2.4_Ga | `local_443b34ed-bda0-4f3c-9d72-80c725573686` | `76e4c962-3a27-459a-bb3a-139baec94bad` | Gà, nhận số #2.4 |
| ~~#2.4_Than_lan~~ | `local_0e09cc5b-25ec-4322-8437-fe15ba528114` | `0b50272f-774d-4fab-9c71-badce51b7d6e` | **Phiên đã bị người dùng xóa**, không còn hội thoại. Thư mục `2.4_Than_lan/` vẫn còn |
| #2.5_Cho | `local_aff0da79-e504-42b8-846d-5b275bfa53be` | `04384ab2-1cf5-4d31-a67e-c405c545904c` | Chó |

Hội thoại của 6 phiên còn lại đã xuất vào thư mục `_hoi_thoai/` trong zip, mỗi phiên một file zip. Đó là bản xuất của app, gồm hội thoại, hội thoại của subagent và metadata.

---

## 4. Google Flow

- **Tài khoản:** đăng nhập trong trình duyệt của app (avatar "M", gói Pro). Khác tài khoản MCP cũ, nên các project cũ như `ce0c8123…` (sheet Bò, Vịt ở Rau_cau) không mở được.
- **Project chính:** `a9396094-f723-4393-a40e-b9786d9273b1` ("Nov 21 - 10:40"), dùng chung cho #2, #2.1, #2.3, #2.4_Ga, #2.5, Thằn lằn. #2.2 làm bảng nhép miệng ở project riêng `ac404659-5dad-42af-95b0-c677be92cbc7`.
- **Media id có 2 loại:** id của ô trong lưới (`data-media-id`, ví dụ trong `lineup.md`) và id trong đường dẫn trang sửa (`/edit/...`, ví dụ trong file của sub-session). Cùng một bản có thể mang 2 id khác nhau.
- **Thiết lập:**
  - Tắt Agent mode (công tắc trong khung prompt).
  - Tạo ảnh: Nano Banana 2.1, Thinking High, x2, Flow báo 0 credit.
  - Khung: 16:9 cho sheet và bảng nhép miệng của Bò, Vịt; 1:1 cho bảng khẩu hình của Mèo, Thằn lằn; 3:4 hoặc 9:16 cho avatar.
  - Sửa ảnh (ô "What do you want to change?", 0 credit): mỗi lượt sửa tạo một media mới hoặc chồng thêm vào lịch sử của media cũ.
- **Tải ảnh lên** (trình duyệt app chặn chọn file, Ctrl+V, `clipboard.read`). Hai cách chạy được, chi tiết trong `_cong_cu/ghi_chu_flow/`:
  1. **base64 + DragEvent:** nén JPEG nhỏ, nạp base64 theo khúc ≤2.500 ký tự qua `javascript_tool`, kiểm sha256 từng khúc và cả file, dựng `File`, rồi dispatch `dragenter/dragover/drop` lên lưới media.
     - Chép tay base64 dễ sai: một lần chép 14 nghìn ký tự liền bị hỏng hẳn.
     - Phiên #2 dùng workflow `_cong_cu/scripts/workflow_flow_nap_base64_song_song.js` để nhiều agent nạp song song, mỗi agent tự kiểm sha.
  2. **Server 127.0.0.1:** server tĩnh chỉ bind 127.0.0.1 (`_cong_cu/scripts/serve_refs_127001.js`), trong trang `fetch` với `targetAddressSpace: 'local'`, rồi DragEvent. Đây là cách #2.2, #2.4_Ga và #2.5 dùng (`flow_tai_anh_qua_127001.md`). Gọi `http://localhost` thường thì bị `ERR_BLOCKED_BY_CLIENT`.
- **Lỗi hay gặp:**
  - Ô gen kẹt 99%, hoặc trang sửa ảnh đen màn hình: thường tải lại trang là thấy kết quả. Có lúc ô đó không ra ảnh luôn: avatar v4 chỉ được 1 trong 2 ảnh.
  - **Thả ảnh xong phải đợi ô ảnh hiện hẳn trong lưới rồi mới chuyển trang.** Chuyển trang sớm thì mất bản tải lên và mất dữ liệu đã nạp trong trang.
  - Sửa ảnh chồng lên một media làm đổi bản hiện tại của media đó. Ví dụ: sheet Mèo giờ là v10b có nail, sheet Chó giờ là v9 mắt thâm, lé. #2.3 cũng từng lỡ gắn nail lên sheet Bò Bía trong project (bản đó đã bỏ; lúc kiểm sau đó, preview sheet Bò vẫn là bản gốc). **Lấy ảnh nào làm tham chiếu thì kiểm preview trước.**
  - Ảnh Nano Banana hay có dấu ✦ Gemini ở góc.

---

## 5. Trạng thái từng nhân vật (2026-11-21)

LOCK LOG của #2 trong PROJECT_INDEX chưa ghi `[LOCKED]` nào.
- Người dùng mới chốt duy nhất sheet Thằn lằn: "Chốt con này đi".
- Bò và Vịt có sheet đã khóa từ tập Rau_cau; trong thư mục này là bản chép, không sửa bản gốc.

**Bảng nhép miệng chưa đồng bộ giữa các con:**
- Bò: 7 ô (Nghỉ, A, E, I, O, U, M-B-P).
- Vịt: 9 khẩu hình kiểu tiếng Anh (A/I, F/V, L, W/Q…), mỗi khẩu hình có chính diện và 3/4.
- Mèo tuxedo (đã bỏ) và Thằn lằn: bộ 9 khẩu hình gom theo âm tiếng Việt (Nghỉ, A, E, I, O, U, M·B·P, PH·V, L·N·T·Đ). Bộ này được ghi là "để cả team đồng bộ".
- Cần người dùng chọn một bộ chung.

### #2.1 Bò Bía — `2.1_Bo_bia/`
- **Sheet:** v1a khóa ở Rau_cau ngày 2026-11-17 (chính diện, sau lưng, chân dung). Thiết kế: bò Holstein đứng 2 chân, sừng có chỏm lông, mắt lờ đờ, mõm hồng tím, vòng cổ có chuông, có bầu vú.
- **Nhép miệng** (bảng khẩu hình 7 ô, nháp). Loại ảnh "bảng khẩu hình" là cách phiên hiểu, người dùng chưa xác nhận:
  - Bản 1 mắt lờ đờ: `78503b10…` và một ảnh có chữ (chưa ghi media id).
  - Bản 2 mắt mở to: `8edf55c2…`, `737b48dd…`, chưa soát.
  - Cả hai bản đều chưa tải về.
- **Chờ người dùng:**
  - Dùng nguyên sheet v1a hay làm mới.
  - Giữ hay bỏ bầu vú (câu 10 ở Rau_cau).
  - Xác nhận ảnh chuẩn là ref_01 (câu 11).
  - Chọn bảng nhép miệng và cho tải về.

### #2.2 Vịt Lộn — `2.2_Vit_lon/`
- **Sheet:** v1a khóa ở Rau_cau ngày 2026-11-17.
- **Concept chuẩn** (khóa 2026-11-16):
  - Sheet 4 góc: `tham_chieu/Duck_character_turnaround_sheet_3af3b1fe.jpg`.
  - Sheet 6 biểu cảm: `…_ebd7d6f6.jpg`.
- **Khóa:**
  - **Mắt hạt cườm** nhỏ, đen bóng, một chấm sáng; không lòng trắng, không tròng màu, không mí kiểu người.
  - Không má hồng.
  - Tóc bát xanh đen, mỏ và chân cam.
  - Liếc hay khó chịu: lông tơ che bớt mắt, đầu và mỏ quay ngang.
- **Nhép miệng:** v1a (`a2f174aa…`) và v1b (`46841df4…`), lưới 9 khẩu hình × (chính diện + 3/4). Đã tải về `nhep_mieng/`, chờ người dùng chọn. Còn dấu ✦ đè ô cuối, ô F/V chưa rõ.

### #2.3 Mèo — `2.3_Meo/`
- **Lịch sử:**
  - Ban đầu là mèo tuxedo theo style Bò (v1–v5b, bảng khẩu hình k2), đã bỏ.
  - Từ v6 thiết kế lại thành **mèo cam vằn thú bông** theo style 4 góc của Vịt.
  - v8b: thân mũm mĩm, mặt mèo con. Bản này dùng trong lineup.
  - v10: gắn nail hồng.
- **Mới nhất:**
  - **v10b** (thân mũm mĩm, nail hồng): soát đạt nhưng còn lưu ý. Móng hơi dài, mỗi tay thấy rõ 3 móng, gốc móng chưa có lông phủ.
  - v10a chưa đạt.
  - Các bản v8 đến v10 chồng trên cùng media `605c4d42…`.
- Chưa tải về, chưa có tên.
- **Nhật ký:** `character_sheet/meo_tuxedo_character_sheet.md` (tên file vẫn ghi "tuxedo").

### #2.4 Gà — `2.4_Ga/`
- **Yêu cầu:** gà trắng mào đỏ theo ảnh gà đang nhảy, style theo sheet Vịt bản v1b (3 ô).
- **Mới nhất:** v4a và v4b. Media id theo trang sửa; trong lưới Flow, v4a là `9176cfa4…`.
  - v4a (`1fd51b1b…`): cánh xuôi mềm, mặt thẳng; là bản dùng trong lineup.
  - v4b (`4395f429…`): cánh xòe, đầu vênh.
- Người dùng chọn không tải về. Chưa có tên, chưa khóa.

### Thằn lằn — `2.4_Than_lan/` (phiên đã xóa)
- **Sheet đã chốt:** v1-A bản 1 (trắng hồng, đứng 2 chân, bụng tròn, da trơn): `character_sheet/than_lan_character_sheet_v1a_CHOT.webp`.
- Gọi "thằn lằn", không gọi "tắc kè".
- **Bảng khẩu hình:** k1a (`38121f8c…`) và k1b (`e8b02cdb…`), chưa tải về.
- **Chờ người dùng:** giữ thằn lằn (đánh số mới) hay bỏ.

### #2.5 Chó — `2.5_Cho/`
- **Style:** 4 góc như Vịt, đứng 2 chân (phương án tự chọn).
- **Thiết kế:** lông vàng ấm, xoáy lưng mềm to đậm. v9 thêm mắt thâm và lé trong.
- **Mới nhất:**
  - Đề xuất **v9b**.
  - v9a: xoáy dựng thành mào.
  - v8b là bản dùng trong lineup.
  - Trên Flow, mỗi ô giữ lịch sử sửa: ô dòng a là `/edit/b5fd0e42…`, ô dòng b là `/edit/dfffbaa2…`.
  - Trong lưới, v8b từng có id `a96ce861…`. Ô này giờ đã chồng tới v9.
- Còn lỗi: đuôi ở góc sau lưng, dấu ✦.
- Chưa tải về, chưa có tên.

---

## 6. Việc phiên #2 tự làm: lineup và avatar

### Lineup — `lineup/lineup.md`
- 5 con đứng chính diện chung một đường đất, theo thứ tự Bò v1a, Vịt (4 góc khóa), Mèo v8b, Gà v4a, Chó v8b. Chiều cao là tạm.
- Đề xuất **v1b** (`d805ca38…`). Chưa tải về, chưa khóa.
- Người dùng chỉ định "giữ nguyên chất liệu nhân vật trong lineup". Lineup là **chuẩn nét nhân vật cho ảnh nhóm**.

### Avatar nhóm — `avatar/avatar.md`

| Bản | Nội dung | Kết quả |
|---|---|---|
| v1 | Selfie cợt nhã theo ảnh đàn bò hoàng hôn, 9:16 | Đề xuất v1b |
| v2 | Selfie ban ngày, biểu cảm riêng từng con | **Người dùng phản đối**: đổi nét (Vịt mắt người, Mèo mi giả), dùng bản cũ. Bỏ |
| v3 | Nét theo lineup, nền trắng, chữ `halo_club` | Phiên #2 từng ghi "v3b đạt" rồi sửa chữ 3 lượt theo font 3D đồ chơi, ra `halo club` (`808db70d…`). **Sau đó người dùng báo mắt Vịt ở v3b sai concept** (có mí, viền sáng), nên v3b và bản sửa chữ `808db70d…` đều **không dùng được** |
| **v4** (mới nhất) | Bò ở giữa, các con dàn đều, biểu cảm lố hơn, chữ `halo club` **đen lông xù**; mắt Vịt dùng ô "liếc" cắt từ sheet biểu cảm khóa | 1 ảnh `45b1a339…`. Mèo còn hiền, Vịt chưa quay ngang hẳn. Chưa tải về, chưa khóa |

**Biểu cảm người dùng yêu cầu cho avatar:**
- Mèo khoe nail.
- Chó nhìn gangster (nheo mắt, thè lưỡi, tay 🤘).
- Bò lè lưỡi.
- Gà mặt ngầu.
- Vịt liếc cả đám (vẫn mắt hạt cườm).

---

## 7. Câu hỏi đang chờ người dùng

1. Brief suc-vat-team: mục tiêu, nền tảng, khung hình, thời lượng, FPS.
2. Tên cho Mèo, Gà, Chó (và Thằn lằn nếu giữ).
3. Giữ hay bỏ Thằn lằn. Nếu giữ thì đánh số mới (ví dụ #2.6).
4. Bò, Vịt: dùng nguyên sheet khóa từ Rau_cau hay làm sheet mới cho suc-vat-team. Riêng Bò còn 2 câu: giữ hay bỏ bầu vú (câu 10), xác nhận ảnh chuẩn là ref_01 (câu 11).
5. **Chọn bản của từng con** (Mèo v10b, Gà v4a/v4b, Chó v9b/v9a) và cho tải về, ghép nhãn, khóa.
6. Ảnh nhóm lấy Mèo, Chó theo lineup (v8b) hay theo bản mới nhất (Mèo v10b, Chó v9b).
7. Bảng nhép miệng:
   - Chọn một bộ khẩu hình chung cho cả team.
   - Chọn bản cho Bò, Vịt, Thằn lằn.
   - Xác nhận loại ảnh nhép miệng của Bò.
   - Mèo cam chưa có bảng.
8. Lineup: chọn v1a hay v1b (đề xuất v1b), cho tải về, khóa. Chiều cao tương đối giữa các con đang để tạm.
9. Avatar v4: gen thêm bản cho Mèo và Vịt lố hơn, hay dùng bản hiện tại. Có tải về không.

---

## 8. Nội dung zip

```
Halo_Cub/suc-vat-team/PROJECT_INDEX.md
Halo_Cub/suc-vat-team/02_character_sheet/
  02_character_sheet_SESSION_ZIP_2026-11-21.md   (file này)
  2.1_Bo_bia/  2.2_Vit_lon/  2.3_Meo/  2.4_Ga/  2.4_Than_lan/  2.5_Cho/
  lineup/lineup.md
  avatar/avatar.md + avatar/tham_chieu/
_cong_cu/
  ghi_chu_flow/   ghi chú chung các phiên: tải ảnh lên Flow (base64, 127.0.0.1), khung trình duyệt ẩn, ảnh chụp cũ
  scripts/        label_sheet.ps1 (ghép nhãn sheet), workflow_flow_nap_base64_song_song.js
  ghi_nho/        ghi nhớ của Claude về quy trình và các phản hồi của người dùng
_hoi_thoai/       bản xuất hội thoại 6 phiên: #2, #2.1, #2.2, #2.3, #2.4_Ga, #2.5
```

**Lưu ý:** phần lớn ảnh kết quả **chỉ nằm trên Flow, chưa tải về** vì người dùng chưa đồng ý tải. Trong zip chỉ có ảnh tham chiếu, các file đã tải về (sheet Bò, Vịt chép từ Rau_cau, bảng nhép miệng Vịt, sheet Thằn lằn chốt) và các file `.md` ghi media id để tìm lại trên Flow.
