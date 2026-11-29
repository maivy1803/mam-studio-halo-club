# s3-moi-truong: đã tạo skill vẽ storyboard (2026-11-16)

- Skill `ve-storyboard-phim-ngan` nằm ở `E:\MikeVee\Freelancer\Hoat hinh AI\Mam_studio\.claude\skills\ve-storyboard-phim-ngan\` (SKILL.md, `references/blender_storyboard.md`, `references/prompt_flow.md`, `scripts/ghep_storyboard.ps1`, `assets/manifest_mau.json`).
- Quy trình: shotlist đã khóa → camera `CAM_SB_<panel>` và hình nộm nhân vật trong bản sao của set blockout 3.1 → render khung blockout (ẩn dấu sàn) → Google Flow `gen_i2i` với refs là đường dẫn file (0 credit, tính vào hạn mức ảnh ngày) → ghép bảng PNG bằng PowerShell System.Drawing (máy không có Python).
- Các phiên đã mở từ trước có thể chưa thấy skill trong danh sách. Phiên mới mở trong thư mục Mam_studio sẽ thấy.
- Chưa chạy storyboard thật cho Rau_cau: chờ #1 chỉnh 1.2 (rau câu chỉ còn vài cục cạnh nồi) và #2 chốt chiều cao Bò/Vịt cho hình nộm.
