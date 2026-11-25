# Storyboard Rau_cau — Bảng panel (NHÁP, chờ duyệt)

> Lập ngày 2026-11-16 bằng skill `ve-storyboard-phim-ngan`.
> Nguồn duy nhất: `01_kich_ban/1.2_phan_canh_shotlist.md` (**bản v4, đã khóa**) và `01_kich_ban/1.3_thoai_va_nhip.md` (đã khóa).
> Các cột Khung, Hành động, Thoại, Người nói **chép nguyên văn**, không thêm chi tiết. Chưa render ảnh nào.

## Bảng panel: 10 panel = 10 shot, f1–395

| Panel | Nhịp | Frame (giây) | Khung | Hành động | Thoại | Trong khung | Tiêu cự gợi ý (suy từ "Khung") |
|---|---|---|---|---|---|---|---|
| S01 | Setup | f1–51 (2.13s) | Trung cảnh, máy đi theo | Bò đi vòng ra sau lưng Vịt đang làm rau câu | L01 Bò: "Duma…" → L02 Bò: "Biết làm rau câu luôn." | Bò, Vịt | 28–35 mm |
| S02 | Setup | f52–86 (1.46s) | Hai nhân vật, ngang vai | Vịt nhấc khuôn, rau câu ra đĩa | L03 Vịt: "Khi dễ tao mạy." | Bò, Vịt | 28–35 mm |
| S03 | Build | f87–109 (0.96s) | Cận Bò | Bò hỏi, nửa trêu | L04 Bò: "Làm nhiều dữ he." | Bò | 50–85 mm |
| S04 | Build | f110–169 (2.50s) | Cận Vịt | Vịt cười, giải thích tự tin | L05 Vịt: "Ừ." → L06 "Bác sĩ kêu tao…" → L07 "…phải ăn rau nhiều vô." | Vịt | 50–85 mm |
| S05 | Build | f170–206 (1.54s) | Cận Bò | Bò nghe, nheo mắt nghi ngờ | L08 Vịt (ngoài khung): "Rau gì cũng được." | Bò | 50–85 mm |
| S06 | Build | f207–230 (1.00s) | Cận Vịt | Vịt nói tiếp, nghiêm túc hơn | L09 Vịt: "Phải ăn nhiều vô." | Vịt | 50–85 mm |
| S07 | Punch 1 | f231–260 (1.25s) | Cận Bò | Bò bóc mẽ | L10 Bò: "Cái mày chọn rau câu?" | Bò | 50–85 mm |
| S08 | Punch 1 | f261–286 (1.08s) | Cận Vịt, cúi | Vịt lấy cánh che mỏ, đang nhai, ngượng | L11 Vịt: "Uhuh." | Vịt | 50–85 mm |
| S09 | Khoảng lặng | f287–331 (1.88s) | Qua vai Bò | Bò im lặng, nhìn ra xa rồi cúi xuống | _(không thoại)_ | Bò (vai ở tiền cảnh) | 35–50 mm |
| S10 | Khoảng lặng → Punch 2 | f332–395 (2.67s) | Cận Bò, cúi | Bò im lặng, rồi mỉm cười | L12 Bò: "Lát cho miếng nha." → L13 Vịt (ngoài khung): "Ok." | Bò | 50–85 mm |

Nhịp hài (1.2): Setup f1–86 · Build f87–230 · Punch 1 f231–286 · Khoảng lặng f287–360 · Punch 2 f361–395.

## Đạo cụ trong khung (theo 1.2 v4 và set 3.1)

- S01: khuôn nhôm úp trên đĩa, trên khay trước mặt Vịt (`COL_RC_TrangThai_S01`).
- Từ S02: khối rau câu trên đĩa, khuôn đã nhấc ra (`COL_RC_TrangThai_TuS02`).
- Vài cục rau câu nhỏ cạnh nồi trên quầy bếp: có trong set, thấy hay không tùy góc máy.
- Phụ đề **không vẽ vào ảnh**. Phụ đề làm ở hậu kỳ (#6), cạnh người nói theo 1.3.

## Kịch bản không ghi, cần người dùng chọn trước khi render

1. **Đứng hay ngồi** ở S03–S10. 1.2 v4 giữ hành động của clip ref; trong clip, S01–S02 hai người đứng ở bếp nướng, S03–S10 ngồi ở bàn có chai gia vị (theo `1.1_phan_tich_clip_tham_chieu.md`).
2. **Chỗ đứng / ngồi** của Bò và Vịt quanh bàn. Dấu trên sàn trong blockout 3.1 (Vịt ở cạnh phải bàn, Bò sau lưng bên trái Vịt) chỉ là đề xuất của #3, chưa duyệt.
3. **S09 "qua vai Bò"**: phía sau vai Bò thấy gì (Vịt, mặt bàn hay sân)?
4. **Hình nộm cần chiều cao**: Bò và Vịt cao bao nhiêu (tạm), vì #2 chưa khóa tỷ lệ.
5. **Ảnh Bò Bía chuẩn**: #2 chưa khóa concept Bò (còn chọn giữa `bo_bia_turnaround_ref_01.jpg` và `bo_bia_ref_02_tu_sheet_chung.jpg`). Concept Vịt Lộn đã khóa (2 sheet trong `02_nhan_vat/2.2_Vit_lon/tham_chieu/`).

## Khi render (sau khi duyệt)

- 10 ảnh Google Flow `gen_i2i` (nano2, 0 credit, tính vào hạn mức ảnh ngày), mỗi panel một ảnh.
- Ảnh tham chiếu bối cảnh: `03_moi_truong/tham_chieu/ref_bep_san_vuon_01.webp`.
