# Bộ cài Mam_Studio_Kit 1.1.0: bàn giao (2026-11-24)

- File zip: `E:\MikeVee\Freelancer\Hoat hinh AI\Mam_studio\_bo_cai\Mam_Studio_Kit_v1.1.0.zip` (2.272.679 byte, 89 file). Thư mục nguồn ở cạnh đó: `_bo_cai\Mam_Studio_Kit\`.
- Bản 1.0.0 do phiên trước làm. Bản này làm tiếp trên đó, không làm lại. `Mam_Studio_Kit_v1.0.0.zip` vẫn để cạnh, chưa xóa.
- Design system: người dùng chọn "Cả hai".
  - Skill `mam-studio-design-system`: quy chuẩn hình ảnh, `tao_sheet_co_nhan.mjs`, `bang_mau_tu_sheet.mjs`.
  - `tai_nguyen/design_system/`.
  - Trang Design System riêng tư: https://claude.ai/artifact/FTKDxFtAASthBFtXpbcm7E
- Trình cài và gỡ đã viết lại:
  - Hỏi trước khi thay file không phải của bộ cài, có sao lưu bản cũ.
  - Sổ `~/.claude/mam-studio-kit.install.txt` ghi sha256 từng file.
  - Uninstall chỉ gỡ theo sổ, giữ file đã sửa, trả lại bản cũ.
- Đã kiểm:
  - install.ps1/uninstall.ps1 ở HOME tạm: 36 mục qua.
  - install.sh/uninstall.sh chạy bằng Git Bash ở HOME tạm: cùng kịch bản, qua hết.
  - Chế độ plugin, cả hai bản, với `claude.exe` 2.1.330 và `CLAUDE_CONFIG_DIR` tạm.
  - `claude plugin validate` qua cho marketplace và plugin.
  - Giải nén bằng unzip và Expand-Archive: trùng từng byte. `.sh`/`.command` có quyền 0755.
  - Cài/gỡ thẳng từ bản giải nén.
  - `~/.claude` thật không bị đụng.
- Chưa kiểm: chạy thật trên Mac (bash 3.2, công cụ BSD, Gatekeeper, font Arial cho script ghép nhãn).
- Bộ nhớ `reference-bo-cai-mam-studio-kit.md` đã cập nhật cho bản 1.1.0.

## Cập nhật 1.2.0 (2026-11-24)

- Zip mới: `_bo_cai\Mam_Studio_Kit_v1.2.0.zip` (4.517.054 byte, 105 file).
- Đã soát 961 ảnh trong `Halo_Cub` bằng workflow 9 agent, chỉ đọc. Người dùng chọn "Thêm cả 12 ảnh":
  - 2 sheet concept của Vịt;
  - sheet 4 góc nguồn của Bò và biểu cảm B05;
  - 6 bản có nhãn;
  - ảnh style Bò + Vịt;
  - ảnh nguồn bếp Rau_cau.
- Thêm bản có nhãn Heo 1 vào `heo/`. Thêm file mô tả Mèo và ghi chú bộ cài trong các file mô tả. Trang Design System có thêm nhóm "Tham chieu".
- Còn treo: Thằn lằn (sheet chốt chỉ còn trong zip 2026-11-21); ảnh mẫu ô bình luận còn tên người thật; 2 zip cũ 1.0.0 và 1.1.0 vẫn để cạnh.
- 2026-11-24: người dùng chọn **bỏ Thằn lằn**. README, bộ nhớ và `_style_chung/README.md` đã ghi lại; zip 1.2.0 đã nén lại (4.517.181 byte). `suc-vat-team/PROJECT_INDEX.md:30` vẫn ghi "chờ người dùng nói giữ hay bỏ": file gốc dự án nên chưa sửa, phiên điều phối cần ghi.

## Đẩy lên GitHub (2026-11-24)

- Người dùng bảo đẩy bộ cài lên https://github.com/maivy1803/mam-studio-workflow. Repo **công khai**; người dùng chọn "Đẩy hết, để công khai", gồm cả ảnh ô bình luận có tên người thật và tài liệu clip gốc.
- Commit `468c420` lên nhánh `main`: 106 file (105 file của bộ cài và `.gitattributes`); 8 file `.sh`/`.command` giữ mode 100755.
  - Đã clone lại kiểm: trùng từng byte với thư mục kit.
- Thư mục `_bo_cai\Mam_Studio_Kit\` giờ là repo git.
  - `dong_goi_zip.mjs` bỏ qua `.git*`.
  - Zip 1.2.0 đã nén lại, vẫn 105 file.
