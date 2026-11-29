# Công cụ hậu kỳ cho bản nháp Blender

Cả hai script chạy bằng Git Bash và ffmpeg. Trước khi chạy, chép các font sau từ `C:/Windows/Fonts` vào cùng thư mục với script (ffmpeg drawtext cần đường dẫn font tương đối): `arial.ttf`, `arialbd.ttf`, `timesbd.ttf`, `seguisym.ttf`. Chạy script từ chính thư mục đó.

- `review_overlay/make_review.sh <master_16x9.mp4> <thư_mục_ra>`: tạo bản duyệt có khung 1:1 và tên cảnh, bản cắt 1:1, clip riêng từng cảnh, bảng khung hình. Nhãn cảnh nằm trong `l1.txt`…`l8.txt` (8 cảnh); khoảng khung hình của từng cảnh và tên file ra được ghi cứng trong script (hiện là bản v7, 864 khung hình = 36 giây).
- `poster_mockup/make_poster.sh <khung_cuoi_1x1.jpg> <ra.jpg>`: ghép bố cục chữ theo poster mẫu (tên đại lý, VELOZ CROSS, slogan, 5 ưu đãi, tên và hotline) lên khung cuối của outro.
