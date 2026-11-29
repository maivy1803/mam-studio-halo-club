# #2-charectors-context — provider tạo ảnh/video (kiểm 2026-11-24, không gen gì)

- **Google Flow** (trình duyệt app): đã đăng nhập, avatar M, gói PRO. Còn **84 credit**, reset 01/12 10:02. Nano Banana ảnh 0 credit (hạn mức ngày). Omni 1.2 Flash video ~3–4 credit/giây. "Visible watermarking" bật và bắt buộc ở khu vực này → ảnh/video Flow có dấu ✦ (liên quan #5 post-production).
- **Codex**: không có trên PATH, nhưng có app Codex (MS Store). CLI đi kèm: `C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.5083.0_x64__2p2nqsd0c76g0\app\resources\codex.exe` (codex-cli 0.171.0-alpha). Đăng nhập ChatGPT gói **Plus** (hạn 29/11/2026). Feature `image_generation` = stable/true; đã từng ra 11 ảnh ở `~/.codex/generated_images` (06/11). Không làm video (`image_generation_animation` đang phát triển).
- **Gemini**: không có CLI `gemini`, không có GEMINI_API_KEY / GOOGLE_API_KEY (các `.env` chỉ có tên biến, để trống). Có cài Google Antigravity (IDE) nhưng không gọi được từ đây.
- **KIE** (api.kie.ai): biến môi trường User `KIE_API_KEY` và `KIE_AI_API_KEY` (khác nhau nhưng cùng số dư → cùng tài khoản). Số dư **346,64 credit** (~1,73 USD). Giá: Nano Banana 4 cr/ảnh, Nano Banana 2 8 cr (1K), NB Pro 18 cr, Veo 3.1 Lite 30 cr/clip 720p; Seedance 2.5 Flash 480p 74 cr/4s, 111 cr/6s (theo sổ Rau_cau). Skill `kie-models` có sẵn. Script đọc số dư: scratchpad `kie_credit.mjs`.
- **9router**: gateway mã nguồn mở, một endpoint kiểu OpenAI cho nhiều provider; ảnh đi qua route Codex (gpt-image-2). Chưa cài, không có cổng nào chạy. Không cần vì gọi Codex trực tiếp được.
- MCP khác: blender, flow-studio, google-flow (không dùng Flow MCP theo bộ nhớ). Plugin lemo-opuscar là phim dựng bằng code, không liên quan.

## Cập nhật: MCP gemini-image (2026-11-24)
- Đã đăng ký MCP `gemini-image` cấp user (Node thuần, `C:\Users\PC\.mcp-servers\gemini-image\server.mjs`), trạng thái Connected. Tool: `gemini_status` (free), `gemini_image` (tốn tiền, x1, ghi `ledger.jsonl`).
- Còn thiếu GEMINI_API_KEY: người dùng tự tạo ở aistudio.google.com/apikey và đặt biến User. Tool chỉ hiện ở phiên mới.

## Test kết nối (2026-11-24, không gen)
- Flow: mở được project `a9396094…` (Nov 21 - 10:40), lưới media tải, fetch ảnh thành blob OK (200, image/jpeg). Khung prompt: Nano Banana 2.1, 16:9, Thinking High, đã đặt **x1**, "0 credits". Tab Video: Omni 1.2 Flash, Frames/Ingredients, 720p 8s x1 = 24 credit. Chưa thử tải ảnh lên (tránh thêm file vào project).
- Codex: `codex.exe exec --skip-git-repo-check --ephemeral -s read-only -c model_reasoning_effort="low"` chạy 22s, trả "OK GPT-6 / image_gen: yes", 8k token. Có cờ `-i <FILE>` để đưa ảnh tham chiếu.
- MCP gemini-image: tool đã hiện ở phiên này, `gemini_status` trả "chưa có key".
- Tải lên Flow: OK (2026-11-24). Ảnh cắt cận mặt Bò từ `bo_ref_01_4_goc.jpg` (crop 212×140 tại 124,22; 5.505 byte, sha 63c6530d…bfa1) → base64 nạp vào trang, sha khớp, thả DragEvent → hiện ô `bo_mat_chot_can.jpg` trên lưới project `a9396094…`. Bản trên máy: scratchpad `flow_upload/bo_mat_chot_can.jpg`.

## Cập nhật sau Mam_Studio_Kit 1.2.0 (2026-11-24)
- **Bỏ KIE** theo `mam-studio-quy-tac` (dòng 23: "không dùng KIE"). Ảnh: Flow mặc định, Codex/Gemini dự phòng. Video: chỉ còn Flow Omni (Gemini Veo chỉ khi có key và thêm tool video vào MCP).
- So sheet kit (`_Mam_Studio_Kit/tai_nguyen/nhan_vat/`) với `charactor-refs/` bằng SSIM: Vịt, Mèo, Gà, Chó PQ, Heo đen trắng, Heo hồng **trùng** (SSIM ≥ 0,9976, chỉ khác nén).
- **Bò LỆCH**: `charactor-refs/bo_ref_01_4_goc.jpg` (dải 4 góc 1376×368, mặt sáng có mảng tối quanh mắt) khác hẳn kit `bo_bia_character_sheet_v1a_raw.jpg` / `tham_chieu/bo_bia_turnaround_ref_01.jpg` (mặt đen than, vệt kem giữa trán xuống mõm, mắt lờ đờ). Đang hỏi người dùng bản nào chốt. Ảnh `bo_mat_chot_can.jpg` đã tải lên Flow cắt từ bản charactor-refs.
- Không thấy "sheet biểu cảm Vịt" trong kit/nhan_vat (chỉ có `bo_bia/bieu_cam/`, `vit_lon/tham_chieu/` 2 turnaround). Logo không có trong kit.
- **Đảo lại (2026-11-24): người dùng chốt "Dùng lại KIE".** Không có ghi chép nào cho thấy người dùng từng cấm KIE; luật trong kit là do phiên đóng gói suy ra. KIE quay lại làm dự phòng ảnh + video (số dư 346,64 credit), báo giá trước mỗi lần.
- **Sheet Bò chốt (2026-11-24):** người dùng chọn "Bản charactor-refs", tức `charactor-refs/bo_ref_01_4_goc.jpg`. Bò trong kit (mặt đen, vệt kem) là bản cũ, không dùng. Ảnh `bo_mat_chot_can.jpg` trên Flow đúng bản chốt.
