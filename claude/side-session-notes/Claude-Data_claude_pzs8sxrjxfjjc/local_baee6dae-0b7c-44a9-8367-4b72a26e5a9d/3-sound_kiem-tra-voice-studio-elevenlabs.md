# #3-sound — kiểm tra voice-studio + ElevenLabs (2026-11-24)

- voice-studio: KHÔNG có. Không có trong MCP (~/.claude.json chỉ có blender, flow-studio, google-flow), không có skill/plugin, không có thư mục/app trên E:\MikeVee\Freelancer\Hoat hinh AI, C:\Users\PC (sâu 5), Program Files. Không file nào trong dự án nhắc tới tên này.
- ElevenLabs key: biến môi trường User `ELEVENLABS_API_KEY` (shell của Claude thấy được). `.env` của OpenMontage có dòng ELEVENLABS_API_KEY nhưng để trống.
- Key còn sống (đọc miễn phí /v1/user/subscription, /v2/voices, HTTP 200): gói Starter, active, đã dùng 18.319 / 30.045 ký tự (còn ~11.726), reset 2026-11-29; voice slot 8/10; có Instant Voice Cloning, không có Professional.
- 38 voice, gồm 5 voice "MamStudio_Bo_A..E" (generated) và vài voice tiếng Việt (Thanh Ngọc, Hoa, Kim, Lam Vy, Bảo Ngọc, Minh Ngọc, Hạ Vi...).
- Gọi API trực tiếp bằng node fetch được, không cần cài gì. Script đọc thử: scratchpad el_check.mjs (chỉ đọc, không in key).
- Có sẵn C:\Users\PC\tools\OpenMontage (skill elevenlabs viết bằng Python, có .venv riêng) — chưa dùng.
- 4 ký tự cuối của key: bị chặn quyền đọc giá trị, chưa lấy.

## Cập nhật: voice-studio = github.com/debpalash/voicestudio
- App Electron chạy local (thay ElevenLabs): clone giọng, thiết kế giọng, lồng tiếng video, tách giọng, chép lời, SFX. Có tiếng Việt. Bản mới nhất v0.5.9-beta.9 (23/11/2026), bộ cài win-x64.exe ~157 MB, tự tải Python/FFmpeg/model (~10 GB).
- CHƯA cài trên máy (không có thư mục, không có gì nghe ở cổng 3900).
- MCP gắn sẵn ở http://localhost:3900/mcp/ khi app chạy.
- Weights mặc định OmniVoice là CC-BY-NC (phi thương mại) — rủi ro nếu clip kiếm tiền.
- Máy: RTX 4070 SUPER 12 GB, RAM 32 GB, D: còn ~466 GB.

## Đã cài VoiceStudio 0.5.8 (2026-11-24)
- App: D:\VoiceStudio\app\VoiceStudio.exe; runtime + data + model: D:\VoiceStudio\env\VoiceStudio (6.5 GB runtime CUDA).
- MCP `voicestudio` (http, http://localhost:3900/mcp/) đã thêm vào ~/.claude.json — phiên mới mới thấy tool; app phải đang mở.
- check_health: ok, cuda RTX 4070 SUPER, engine omnivoice. 9 tool: generate_speech, clone_voice, design_voice, describe_voice, transcribe, list_voices, list_personalities, list_languages, check_health.
- Weights model giọng CHƯA tải (models/ ~13 KB) — chờ người dùng chọn engine (OmniVoice mặc định là CC-BY-NC).
- Script thử MCP bằng node: scratchpad vs_mcp_check.mjs.

## Engine mặc định: VoxCPM2 (2026-11-24 20:55)
- Apache-2.0 (thương mại OK), 48 kHz mono, tiếng Việt, clone + thiết kế giọng. Engine ở D:\VoiceStudio\engines\voxcpm2.
- Thử: D:\VoiceStudio\mcp_io\thu_voxcpm2_1_giong_mac_dinh.wav (đọc đúng), thu_voxcpm2_2_giong_be_trai.wav (thiết kế "bé trai", đọc "Bò Bía" thành "Bobby"). ~12 s cho câu 3–4 s.
- OmniVoice + Whisper large-v3 + NLLB đã tải; OmniVoice cần người dùng tự đồng ý CC-BY-NC trong app.
