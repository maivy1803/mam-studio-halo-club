# Mam Studio / Halo Club: chuyển sang Mac

Repo này gom từ máy Windows ngày 2026-11-25. Đây là **bản nhẹ**:
- Có: tài liệu, script, ảnh (sheet, khung, storyboard), PDF, skill Claude, bộ nhớ dự án, ghi chú các sub-session, và transcript phiên Claude đã nén.
- **Không có:** video, âm thanh, zip, rar, blend, exe, file trên 95 MB. Danh sách đầy đủ ở `_file_khong_dua_len.tsv`, khoảng 2,1 GB. Chuyển các file này qua Google Drive hoặc USB.
- Mọi API key trong transcript đã được thay bằng `[DA_AN_KEY]`. Trên Mac phải đặt lại key.

## 0. Cài công cụ

```bash
brew install git git-lfs ffmpeg node
```

Cài Claude Code (CLI hoặc app Claude desktop, tab Code).

## 1. Lấy repo

```bash
git clone https://github.com/maivy1803/mam-studio-halo-club.git
cd mam-studio-halo-club
```

## 2. Thư mục dự án

- `du_an/Mam_studio`: dữ liệu tập phim, gồm `Halo_Cub/<tập>/PROJECT_INDEX.md`, `_bo_cai/Mam_Studio_Kit`, `_Mam_Studio_Kit`.
- `du_an/Mam Studio`: thư mục làm việc của phiên halo-club-mv, có `Halo Club/charactor-refs/` (8 sheet nhân vật CHỐT).
- `du_an/rau_cau`, `du_an/Rau_cau_2`: các thư mục phụ.

Chép ra chỗ cố định, ví dụ `~/MikeVee/Hoat hinh AI/`. Rồi chép video và âm thanh (từ Drive hoặc USB) vào đúng chỗ cũ theo `_file_khong_dua_len.tsv`.

## 3. Skill

```bash
mkdir -p ~/.claude/skills
cp -R claude/skills/* ~/.claude/skills/
```

- Skill gồm: 12 skill Remotion, 17 skill cộng đồng (nguồn ghi ở `claude/skills/_NGUON_SKILL_CAI_THEM.txt`), 4 skill của Mam_Studio_Kit, `kie-models`, `video-shotcraft`…
- Có thể cài lại kit bằng `bash du_an/Mam_studio/_bo_cai/Mam_Studio_Kit/install.sh`.
- Plugin thì cài lại từ marketplace, xem `claude/plugins/known_marketplaces.json`: blender-skills, lemo-opuscar.

## 4. Bộ nhớ dự án

Claude Code lưu bộ nhớ theo thư mục dự án: `~/.claude/projects/<slug>/memory/`. `<slug>` là đường dẫn thư mục dự án, thay mọi ký tự không phải chữ hoặc số bằng `-`. Ví dụ: `/Users/vy/MikeVee/Hoat hinh AI/Mam Studio` thành `-Users-vy-MikeVee-Hoat-hinh-AI-Mam-Studio`.

```bash
SLUG=$(pwd | sed 's/[^a-zA-Z0-9]/-/g')   # chay trong thu muc du an tren Mac
mkdir -p ~/.claude/projects/$SLUG/memory
cp claude/memory/E--MikeVee-Freelancer-Hoat-hinh-AI-Mam-Studio/* ~/.claude/projects/$SLUG/memory/
```

Bộ nhớ còn nhắc đường dẫn Windows (`E:\MikeVee\…`, `C:\Users\PC\…`). Trên Mac, coi đó là ví dụ, hoặc nhờ Claude sửa lại.

## 5. Transcript phiên Claude (để mở lại phiên)

```bash
cat claude/sessions/phien_claude_Mam-Studio.tar.gz.part-* > /tmp/phien.tar.gz
mkdir -p /tmp/phien && tar -xzf /tmp/phien.tar.gz -C /tmp/phien
cp -R /tmp/phien/E--MikeVee-Freelancer-Hoat-hinh-AI-Mam-Studio/* ~/.claude/projects/$SLUG/
```

Trong thư mục dự án, chạy `claude --resume` để chọn phiên mở lại. Lưu ý:
- Danh sách phiên trên sidebar app desktop, liên kết phiên mẹ với sub-session, và tên phiên **không** chuyển được. Đó là dữ liệu riêng của app Windows. Transcript vẫn đủ nội dung để mở lại bằng `--resume`.
- Phiên cũ có đường dẫn Windows nên một số lệnh cũ sẽ không chạy nguyên trạng.

| Phiên (app Windows) | ID transcript |
|---|---|
| halo-club-mv-local_baee6dae-… (phiên mẹ) | `04e1153d-2beb-48ee-90b5-166396a355c5` |
| #1-script | `47b5e44e-6ab1-47bd-a7bf-a038fc51239f` |
| #2-characters-context (mới) | `6017d634-7992-4af2-b61d-d0d3fe3c48f9` |
| #2-charectors-context (cũ, đã xóa trên app) | `1dc66539-67fc-4cd0-837d-5e157b5eae75` |
| #3-sound | `1e3bc13f-ad3d-4292-b1f0-c87a7eba787f` |
| #4-editing-render | `ae3da31a-dfac-49f1-b94a-9753066b048f` |
| #5-post-production | `487cd433-f75c-4fd6-b15a-2f0a1e1f0d17` |

Ghi chú bàn giao của các sub-session nằm ở `claude/side-session-notes/`.

## 6. MCP và key

- `claude/mcp_servers_da_an_gia_tri.json` liệt kê các MCP server cũ: blender, flow-studio, google-flow, voicestudio, gemini-image. Mọi giá trị env và header đã ẩn. Trên Mac thêm lại bằng `claude mcp add …` nếu cần.
  - `gemini-image` là MCP tự viết, nằm ở `~/.mcp-servers/gemini-image` trên máy Windows, không có trong repo này.
  - VoiceStudio là app Windows (`D:\VoiceStudio`).
- Đặt lại key trong `~/.zshrc`: `export ELEVENLABS_API_KEY=…`, `export KIE_API_KEY=…`, `export GEMINI_API_KEY=…`.
- Google Flow làm tay trong trình duyệt của app (xem bộ nhớ `feedback-google-flow-trinh-duyet-app.md`).

## 7. Việc đang dở lúc chuyển máy

Da chan v2 (thay 3 người bằng Bò, Gà, Vịt) bằng Flow Omni, tài khoản thomhouse:
- E1 và E2 đã dùng được; E3 chưa đạt. Đã dùng 42/60 credit.
- Ghi chú ở `du_an/Mam_studio/Halo_Cub/Da chan/06_render/ban_omni_v001/ghi_chu.md` (nếu có). Video không có trong repo.
