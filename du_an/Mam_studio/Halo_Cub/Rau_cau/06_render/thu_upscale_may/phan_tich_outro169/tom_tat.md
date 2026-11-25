# Tóm tắt phân tích: rau_cau_thu_realesrgan-x4plus_1080p_xoa_logo_outro169.mp4

Ngày 2026-11-24, phiên halo-club-mv. Có 7 góc phân tích, 2 lượt soát chéo độc lập, và phiên mẹ tự kiểm lại 4 điểm chính. Chi tiết đầy đủ kèm 131 ảnh bằng chứng nằm ở [bao_cao_chi_tiet.md](bao_cao_chi_tiet.md).

**Thông số file:** 1920×1080, H.264 High, CRF 16, 24fps CFR, 467 frame = 19,458s, khoảng 7,9 Mb/s, AAC 48kHz. Gồm f1–395 phần truyện và f396–467 outro 3s.

## Đạt

- 10 điểm cắt và điểm vào outro trùng bảng 1.2, lệch 0 frame.
- 13/13 câu phụ đề đúng chữ, đúng dấu, đúng mốc 1.3, cố định giữa phía dưới.
- Loudness −14,0 LUFS, true peak −1,5 dBTP, LRA 7,8 LU. Mối nối thoại/outro không click.
- Nén sạch: không khối, không banding. Mọi điểm cắt có I-frame. Có faststart.
- Dấu ✦ Flow đã xóa ở đủ 395/395 frame. Quét 467 frame không còn watermark nào.
- Mắt Vịt là hạt cườm ở S01, S02, S08. Kiểu cười "^ ^" ở S04 không phạm quy tắc.
- Upscale x4plus không làm đổi nét mặt và mắt nhân vật. Phụ đề vẽ sau upscale nên chữ sắc.

## Phải sửa

| # | Lỗi | Vị trí | Còn trong Rau-cau-done? | Cách sửa |
|---|---|---|---|---|
| 1 | Mắt trái Vịt có mảng trắng và nét giống lông mi, hai mắt lệch nhau, **phạm quy tắc mắt hạt cườm**. Lỗi có từ hình gốc Seedance | S06 f207–230 (8,6–9,6s) | Có | Sửa vùng mắt thành hạt cườm theo sheet. Phải hỏi người dùng trước |
| 2 | 1 frame lạc ngay đầu câu Punch 1: mắt Bò sụp 1/3, hình nhòe, do chỗ nối S07a/S07b | f238 (9,875s) | Có | Thay f238 bằng f239, hoặc dời điểm vào S07b từ ≥4,333s của G3 |
| 3 | Outro bản chốt còn dấu ✦ Flow cố định suốt 3s, ở x1702–1778, y862–938. Ngôi sao đặc chạy theo chân chó là hình AI vẽ, không phải watermark | Rau-cau-done 16,43–19,43s | (chỉ bản chốt) | Xóa bằng mặt nạ cố định. Nguồn: `Halo_Cub/Outro/` |
| 4 | Gói AAC #778 khai 3024 mẫu thay vì 1024, tạo lỗ 41,7ms có 2 tiếng tách trên trình phát bám timestamp | 16,576–16,618s (f398–399) | Không | Mux lại tiếng (encode lại AAC) |
| 5 | Tag màu lệch chuẩn: transfer sRGB, matrix để trống, không có hộp colr. ffmpeg đọc thành BT.601 nên màu sẽ lệch nếu xử lý tiếp bằng ffmpeg | Toàn file | Không (bản chốt có tag bt709) | Remux không nén lại, gắn tag bt709. Khi xử lý bằng ffmpeg luôn khai báo bt709 |
| 6 | Bản chốt đổi 24→30fps bằng cách lặp 1/5 frame, gây giật nhịp | Rau-cau-done toàn clip | (chỉ bản chốt) | Xuất lại ở 24fps |

## Nên sửa

- **Vết xóa logo:** S04 và S06 có thanh sáng bị "thắt nơ" (84 frame). S09 còn đốm tối và mảng sáng phẳng trên mặt bàn. Chỉ thấy khi phóng to, và vẫn còn trong bản chốt.
- **Khớp miệng S01:** tiếng "Duma…" bắt đầu ở f3 nhưng mõm Bò đến f10 mới mở, trễ khoảng 7 frame.
- **Outro của bản này** (bản chốt đã sửa gần hết):
  - chỉ có 5 nhân vật, thiếu 2 con heo;
  - chữ "halo club" đen, không phải logo chính thức;
  - không có chữ "Tập 1: Rau câu" như kế hoạch 1.3;
  - sừng Bò chạm chữ "c";
  - Vịt có vệt lông xếch như mí.
- **Liên tục giữa các shot** (giới hạn của AI, muốn sửa phải gen lại):
  - khay, khuôn và dáng khối rau câu đổi giữa các shot;
  - S02 Vịt bước xuống đứng trên mặt bàn, còn đoạn nhấc khuôn chỉ còn 4 frame;
  - nền sau lưng Bò khác nhau giữa S03/S05/S07, S09 và S10;
  - đốm mặt Bò ở S02 và S09 lệch sheet.
- **Upscale:** x4plus làm nét cả hậu cảnh vốn mờ. Tỉ lệ chi tiết nền/lông khoảng 1,0, trong khi hình gốc khoảng 0,4. Xếp hạng chung: KIE > x4plus (bản này) > animevideov3 > x4plus-anime > lanczos.
- **Bản 9:16:** chưa có. Cắt giữa khung thì mất nhân vật ở f1, f70 và mất outro. Cần reframe từng shot và dời phụ đề lên.
- **Khoảng lặng:** S09–S10 im tuyệt đối 3,33s vì chưa có nhạc nền 4.2, đúng theo các khóa hiện tại.
