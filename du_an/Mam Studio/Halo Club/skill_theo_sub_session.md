# Skill của từng sub-session Halo Club

## Cập nhật 2026-11-24, khoảng 20:00: đã cài và giao 17/18 skill trong tài liệu

Tất cả nằm ở `C:\Users\PC\.claude\skills`. Nguồn và commit ghi trong `_NGUON_SKILL_CAI_THEM.txt` cùng thư mục. Mỗi skill đã được đọc hết từng file trước khi cài. Chỉ chép SKILL.md và tài liệu tham khảo, bỏ EVAL.md và test.

| Sub-session | Skill được giao | Lưu ý chính |
|---|---|---|
| **#1-script** | shot-list, storyboard-previsualization, cinematic-shot-direction; phụ: cinematography, long-form-continuity-bible | Kịch bản bám gốc, không thêm hook, CTA hay beat. `ve-storyboard-phim-ngan` thì đọc thẳng từ `Mam_studio/.claude/skills` |
| **#2-charectors-context** | character-consistency, character-design-continuity, long-form-continuity-bible, cinematography, cinematic-shot-direction | Sheet chốt và quy tắc mắt Vịt ưu tiên hơn skill. `cinematography` không chạy genmedia/fal |
| **#3-sound** | audio-cleanup, dialogue-editing-adr, sound-design-foley, music-supervision-scoring, audio-mixing-mastering | Script của audio-cleanup và audio-mixing-mastering cần Python, máy không có, nên gọi thẳng ffmpeg. Giữ sound gốc. Sinh nhạc ElevenLabs thì hỏi trước |
| **#4-editing-render** | editing-montage, cutting-rhythm, cut-list, remotion-elements, audio-mixing-mastering (bước xuất) + 12 skill Remotion, remotion-license, video-shotcraft | `remotion-elements`: chạy `--dry-run` rồi hỏi trước khi cài gói npm. Lệnh `video-agent` của cutting-rhythm cần Python |
| **#5-post-production** | vfx-compositing, color-grading-finishing + blender-skills:compositing, vfx-fx | Chuyển hướng dẫn Nuke/Resolve sang ffmpeg. Xuất SDR bt709. Báo người dùng việc gắn nhãn nội dung AI |

**Không cài:** `ffmpeg-skill` (kajisho5). Mọi việc trong skill đều chạy qua 42 script Python không đi kèm thư mục skill, còn máy không có Python. Đã chép vài lưu ý của nó vào tin gửi #4.

**Mam_Studio_Kit 1.2.0 đã cài (khoảng 20:10):**
- 4 skill ở cấp user, cài ở chế độ skills, bỏ bộ nhớ, CLAUDE.md và model:
  - `mam-studio-quy-tac` (mọi phiên);
  - `mam-studio-design-system` (#2, #5);
  - `thay-nhan-vat-clip-goc` (#2, #3, #4, #5);
  - `ve-storyboard-phim-ngan` (#1).
- Tài nguyên (44 file) nằm ở `Mam_studio\_Mam_Studio_Kit\`. Sổ cài đặt ở `C:\Users\PC\.claude\mam-studio-kit.install.txt`; gỡ bằng `uninstall.cmd`.
- Kit nâng lên **1.2.1** (cài lại khoảng 20:20): người dùng chốt dùng lại KIE làm dự phòng, nên luật "không dùng KIE" đã thay bằng "KIE dự phòng, báo giá credit trước". Zip mới ở `_bo_cai/Mam_Studio_Kit_v1.2.1.zip`.
- Kit nâng lên **1.2.2**: thay sheet Bò bằng bản chốt trong `charactor-refs` (4 góc, mặt trắng kem) và dời ảnh Bò mẫu cũ ra `_bo_cai/_luu_tru_ngoai_kit/`. Zip mới ở `_bo_cai/Mam_Studio_Kit_v1.2.2.zip`.

---

## Đối chiếu trước khi cài (19:30)

Đối chiếu ngày 2026-11-24, lúc 19:30. Nguồn là transcript của từng phiên: danh sách skill app nạp vào phiên, các lệnh gọi Skill, các file skill mỗi phiên đã mở, và MCP từng phiên đã gọi.

## Điều quan trọng

- Năm sub-session chạy cùng thư mục `E:\MikeVee\Freelancer\Hoat hinh AI\Mam Studio`, nên **cùng thấy một kho skill**: skill cấp user, plugin đã cài và skill có sẵn của app, tổng cộng 167 skill.
- Ba skill mới cài lúc 19:2x (`audio-cleanup`, `character-consistency`, `cutting-rhythm`) đã hiện trong #1, #3, #5. #2 và #4 sẽ thấy ở lượt kế tiếp của chúng.
- **Chưa phiên nào gọi skill nào qua lệnh Skill.** Các phiên mới chỉ mở đọc file skill khi cần (xem cột "Đã mở").
- **Skill KHÔNG hiện cho các phiên này:**
  - `ve-storyboard-phim-ngan`: nằm ở `Mam_studio\.claude\skills`, là thư mục khác với `Mam Studio`.
  - Bộ `Mam_Studio_Kit`, 4 skill (mam-studio-design-system, mam-studio-quy-tac, thay-nhan-vat-clip-goc, ve-storyboard-phim-ngan): chưa cài.
  - 49 skill trong `C:\Users\PC\tools\OpenMontage\.claude\skills` (ffmpeg, elevenlabs, music, sound-effects, text-to-speech, video-edit…): đây là skill cấp dự án của OpenMontage, chỉ hiện khi làm trong thư mục đó.
- 15/18 skill cộng đồng trong tài liệu (shot-list, cinematography, sound-design-foley, audio-mixing-mastering, color-grading-finishing, vfx-compositing…) **chưa có trên máy**. Đang có workflow tìm nguồn.

## Theo từng sub-session

| Sub-session | Skill đang dùng được, hợp vai | Đã gọi / đã mở | MCP đã gọi | Còn thiếu cho vai |
|---|---|---|---|---|
| **#1-script** | `anthropic-skills:docs`, `anthropic-skills:deep-research`, `artifact-design` (trang trình bày) | Chưa gọi skill nào | (chỉ app) | shot-list, storyboard-previsualization, cinematography, cinematic-shot-direction; `ve-storyboard-phim-ngan` chưa hiện |
| **#2-charectors-context** | `character-consistency` (mới, hiện ở lượt sau), `kie-models`, `img2threejs`, `anthropic-skills:built-in-browser` (Flow), các skill Blender tạo nhân vật/bối cảnh/ánh sáng/góc máy (`blender-skills:character-artist`, `creature-artist`, `environment-artist`, `set-dressing`, `lighting`, `camera-cinematography`, `cartoon-style`, `stylized-style`) | Đã mở `kie-models/SKILL.md` | Claude_Browser (Flow) | character-design-continuity, long-form-continuity-bible, cinematography, cinematic-shot-direction; `mam-studio-design-system` (kit chưa cài). MCP `gemini-image` đã cài nhưng phải có key Gemini và mở phiên mới mới dùng được |
| **#3-sound** | `audio-cleanup` (mới; script cần Python, máy chưa có), `video-shotcraft` (tìm và canh hiệu ứng âm thanh), `remotion-multimedia` | Đã mở skill `elevenlabs` của OpenMontage (đọc tham khảo, không cài) | computer-use (cài VoiceStudio), voicestudio | dialogue-editing-adr, sound-design-foley, music-supervision-scoring, audio-mixing-mastering |
| **#4-editing-render** | `cutting-rhythm` (mới, hiện ở lượt sau), 12 skill Remotion (`remotion-create`, `-markup`, `-captions`, `-studio`, `-render`, `-multimedia`, `-interactivity`, `-maps`, `-saas`, `-docs`, `-upgrade`, `-best-practices`) và `remotion-license`, `video-shotcraft`, `render` (Blender) | Đã mở thư mục `video-shotcraft` | (chỉ app) | cut-list, editing-montage, ffmpeg-skill, remotion-elements |
| **#5-post-production** | `blender-skills:compositing`, `blender-skills:vfx-fx`, `video-shotcraft` | Đã mở `remove-ai-marks` của repo watermarks-remover (bản clone, chưa cài thành skill) | (chỉ app) | color-grading-finishing, vfx-compositing |

## Toàn bộ 167 skill mỗi phiên đang có

**Mới cài hôm nay (3):** audio-cleanup, character-consistency, cutting-rhythm

**Skill cấp user (24):** cad, engineering-drawing, fea, img2threejs, kie-models, pcb, print3d, remotion-best-practices, remotion-captions, remotion-create, remotion-docs, remotion-interactivity, remotion-license, remotion-maps, remotion-markup, remotion-multimedia, remotion-render, remotion-saas, remotion-studio, remotion-upgrade, render, robot-simulation, sendcutsend, video-shotcraft

**Có sẵn trong app (19):** artifact-capabilities, artifact-design, artifact-diagramming, claude-api, code-review, dataviz, fewer-permission-prompts, init, keybindings-help, loop, plugin-authoring, run, schedule, security-review, ship-local, simplify, steward, update-config, workflow-authoring

**anthropic-skills (16):** algorithmic-art, built-in-browser, chrome-browser, computer-use, consolidate-memory, deep-research, docs, docx, explain-usage, import-memory, morning, pdf, pptx, setup-claude, skill-creator, xlsx

**design-skills (10):** accessibility-audit, design-critique, design-elevation, design-ops, design-systems, interaction-design, journey-mapping, ux-research, ux-strategy, ux-writing

**lemo-opuscar (1):** lemo-opuscar

**blender-skills (94):**
- Chung: blender-director, blender-modeler, animation, rigging, sculpting, retopology, uv-workflow, texture-workflow, materials, lookdev, lighting, rendering, compositing, vfx-fx, camera-cinematography, scene-assembly, set-dressing, qa-review.
- Nhân vật và tài sản: character-artist, character-archetypes, creature-artist, environment-artist, prop-artist, vehicle-artist, vegetation-artist, hair-groom, hard-surface, procedural-modeling, geometry-nodes, cloth-sim, physics-sim, collision-proxy, asset-optimization, lod-pipeline, export-pipeline, godot-export, unity-export, unreal-export.
- Phong cách:
  - 3D và hoạt hình: cartoon-style, stylized-style, chibi-style, anime-style, manga-style, comic-book-style, realistic-style, painterly-style, hand-painted-style, lowpoly-style, minimalist-style, vector-style, isometric-style, voxel-style, stop-motion-craft-style.
  - Retro: pixel-art-style, retro-8bit-style, retro-16bit-style, hd-2d-style, psx-horror-style, visual-console-eras, frutiger-aero-style.
  - Kinh dị và siêu thực: noir-style, horror-style, indie-horror-aesthetics, body-horror-style, folk-horror-style, analog-found-footage-horror, mascot-puppet-horror, cosmic-eldritch-horror, dream-weirdcore-style, liminal-space-style.
- Không khí: cozy-wholesome-mood, dark-gritty-mood, dream-surreal-mood, brutalist-mood, neon-retrofuturism.
- Thế giới: fantasy-worlds, historical-worlds, sci-fi-punk-worlds, apocalypse-worlds, biome-worlds, archviz.
- Thể loại game: genre-action-combat, genre-card-party-idle, genre-metroidvania-roguelike, genre-narrative-vn, genre-open-world-sandbox, genre-puzzle-platformer, genre-racing-sports, genre-rpg, genre-shooter, genre-soulslike, genre-stealth, genre-strategy-sim, genre-survival.
