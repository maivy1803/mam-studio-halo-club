# Kế hoạch Seedance 2.5 trong 1.000 credit — #6_render

> Ngày: 2026-11-17. **Bản đề xuất, chưa tiêu credit nào, chờ người dùng duyệt.**
> Số dư KIE lúc lập: 1.037,33 credit. Trần chi: **1.000 credit**.

## 1. Giá và giới hạn (đọc từ schema và bảng giá của KIE, 2026-11-17)

| Mục | Seedance 2.5 (`bytedance/seedance-2-5`) | Seedance 2.5 Flash (`bytedance/seedance-2-5-flash`) |
|---|---|---|
| Giá 480p, không có video đầu vào | 28 credit/giây | 18,5 credit/giây |
| Clip 4 giây (ngắn nhất) | 112 credit | 74 credit |
| Tỷ lệ chạy thành công 24 giờ | 100% | khoảng 94% |
| Ảnh / tiếng tham chiếu tối đa | 30 ảnh / 10 tiếng | 10 ảnh / 5 tiếng |

- Thời lượng mỗi lượt là số nguyên 4–30 giây. Mọi shot của tập (0,96–2,67 giây) đều ngắn hơn 4 giây, nên render dư rồi cắt.
- Ba chế độ loại trừ nhau: chữ thành video; ảnh khung đầu (kèm khung cuối nếu muốn); tham chiếu đa phương tiện (ảnh + video + tiếng). **Ảnh khung đầu không đi cùng file tiếng được.**
- File tiếng tham chiếu phải dài 2–30 giây.
- Video ra 24 fps, khớp dự án. Lượt chạy lỗi không bị trừ credit.
- Tài liệu chính thức: prompt nhận mốc thời gian theo **giây nguyên** ("0-3 seconds… 3-7 seconds") và cho phép nhiều shot cắt thẳng trong một lượt.

## 2. Vì sao 10 lượt riêng không vừa

10 shot × 4 giây × 28 credit = **1.120 credit**, vượt trần và không còn lượt làm lại.

## 3. Phương án: 7 lượt thay cho 10

Các shot dùng **cùng một camera** được gộp vào một lượt, nhân vật diễn nối tiếp các đoạn, rồi cắt ra đặt vào đúng vị trí. Trong previs đã khóa, S03/S05/S07 dùng chung một camera (cận Bò), S04/S06 dùng chung một camera (cận Vịt).

| Lượt | Dùng cho shot | Camera | Cần (frame) | Render | Chia mốc trong lượt |
|---|---|---|---|---|---|
| G1 | S01 | Trung cảnh chính diện | 51 | 4 giây | một đoạn |
| G2 | S02 | Hai nhân vật ngang vai | 35 | 4 giây | một đoạn |
| G3 | S03 + S05 + S07 | Cận Bò | 23 + 37 + 30 | 5 giây | 0–1 giây: S03 · 1–3 giây: S05 · 3–5 giây: S07 |
| G4 | S04 + S06 | Cận Vịt | 60 + 24 | 5 giây | 0–3 giây: S04 · 3–5 giây: S06 |
| G5 | S08 | Cận Vịt, máy chúc xuống | 26 | 4 giây | một đoạn |
| G6 | S09 | Qua vai Vịt | 45 | 4 giây | một đoạn |
| G7 | S10 | Cận Bò, máy chúc xuống | 64 | 4 giây | một đoạn |
| | | | **395** | **30 giây** | |

Mỗi đoạn được chia dư so với độ dài cần, để lúc dựng còn chỗ dịch hình cho khớp giọng.

## 4. Chi phí

| | Seedance 2.5 Flash | Seedance 2.5 (bản thường) |
|---|---|---|
| 7 lượt, 30 giây | **555 credit** | **840 credit** |
| Còn lại trong trần 1.000 | 445 credit, khoảng 6 lượt làm lại 4 giây | 160 credit, 1 lượt làm lại 4 giây |

## 5. Trình tự tiêu credit

1. **Lượt thử: G7 (S10) bằng Flash, 74 credit.** S10 có đủ thứ cần kiểm: im lặng, rồi Bò nói "Lát cho miếng nha.", rồi Vịt nói "Ok." ngoài khung (mõm Bò phải khép).
2. Xem lượt thử:
   - Đạt (nhân vật đúng mẫu, mõm cử động đúng lúc) → chạy 6 lượt còn lại bằng Flash. Tổng 555 credit.
   - Hình không đạt vì chất lượng Flash → chạy lại G7 bằng bản thường (112 credit). Nếu đạt thì 6 lượt còn lại dùng bản thường (728 credit). Tổng 74 + 112 + 728 = 914 credit, còn 86 credit, không đủ một lượt làm lại.
   - Không đạt vì cách dùng (ví dụ file tiếng bị từ chối) → đổi cách theo mục 6, không đổi model.
3. Dừng và báo người dùng khi tổng đã tiêu chạm 1.000 credit, hoặc khi một lượt hỏng hai lần.

## 6. Cách khớp giọng và phương án dự phòng

- **Cách chính:** chế độ tham chiếu. Ảnh storyboard của shot là `@Image 1` và được chỉ định làm khung đầu; đoạn giọng 4.1 của shot là `@Audio 1`. Shot có đoạn giọng ngắn hơn 2 giây thì đệm khoảng lặng cho đủ.
- **Chưa kiểm chứng:** tài liệu chính thức chỉ nói file tiếng tham chiếu cung cấp "nội dung thoại, giọng, âm sắc". Không nguồn chính thức nào khẳng định mõm khớp đúng từng frame với file tiếng. Lượt thử sẽ trả lời câu này.
- **Rủi ro kiểm duyệt:** giọng 4.1 cắt từ một clip có sẵn và có lớp nền. Seedance có mã lỗi riêng cho file tiếng dính bản quyền. Nếu bị từ chối thì không mất credit.
- **Dự phòng:** chế độ ảnh khung đầu (khung đầu đúng tuyệt đối), thoại viết trong prompt kèm mốc giây, tắt tiếng sinh ra. Mõm cử động theo lời model tự đọc; lúc dựng dịch hình cho khớp giọng 4.1. Độ khớp chỉ ở mức gần đúng.
- **S09** không có thoại nên dùng luôn chế độ ảnh khung đầu.
- Tiếng trong bản dựng luôn là file 4.1 gốc, không dùng tiếng do Seedance sinh.

## 7. Điểm còn mở

1. **S01:** ảnh storyboard S01 vẽ tư thế cuối shot (Bò đã đứng sau Vịt), trong khi 1.2 ghi Bò đi vòng ra sau lưng Vịt trong f1–45. Cần một ảnh khung đầu có Bò còn ở mép phải khung, hoặc chấp nhận shot bắt đầu khi Bò đã gần tới chỗ đứng.
2. **S02:** ảnh storyboard S02 vẽ lúc khuôn đã nhấc lên. Previs: f52–56 khuôn còn úp, f56–64 nhấc.
3. **S06:** ảnh storyboard S06 vẽ Vịt to hơn S04 dù previs dùng chung một camera. Gộp S04 + S06 thì S06 sẽ theo khung của S04.
4. **S09:** biểu cảm Bò theo #2 (mắt mở to, đứng hình) hay theo 1.2 v5 (lờ đờ, gật gù). Đang theo 1.2 v5.

## 8. Sau khi có đủ 7 lượt

Cắt từng đoạn theo đúng số frame của shot, ghép theo thứ tự S01→S10, đặt giọng 4.1 tại f1, phụ đề 1.3 và end card tạm như bản xem thử v001 (`06_render/scripts/6_preview_ghep.sh`).

---

## 9. Cập nhật 2026-11-17 (sau lượt thử, sau khi ba agent soát độc lập, và theo chỉ đạo người dùng)

> Mục này thay cho mục 3, 4, 5 ở trên khi có chỗ khác nhau.

### Chỉ đạo của người dùng cho mọi lượt render (2026-11-17)

1. **Nền chuyển động nhẹ, tự nhiên:** lá cây đung đưa nhẹ, dây leo và rèm lay khẽ, nắng thay đổi nhẹ. Không có vật mới vào khung.
2. **Ánh mắt không quá thấp:** nhân vật nhìn ngang tầm (về phía bạn diễn), không nhìn xuống bàn.

### Kết quả soát độc lập: kế hoạch đúng, cần sửa các điểm sau

- **Không chuyển cả phim sang bản thường.** Phủ đủ 10 shot bằng Flash trước; bản thường chỉ dùng để làm lại riêng một shot nếu cần.
- **G3 (cận Bò) render 6 giây**, chia 0–2 giây S03, 2–4 giây S05, 4–6 giây S07. Bản 5 giây chỉ dư 1 frame cho S03.
- **G4 (cận Vịt) bắt đầu từ ảnh storyboard S06**, vì ảnh S04 vẽ Vịt nhỏ trong khung rộng, lệch với previs "cận Vịt". Render 6 giây, dùng nguyên đoạn giọng f110–230 (5,04 giây, Vịt nói liên tục L05–L09), rồi cắt S04 và S06 ở đúng vị trí.
- **File giọng cho lượt gộp:** một file cho mỗi lượt, dài đúng bằng thời lượng render, chỉ chứa giọng của nhân vật trong khung. Câu nói ngoài khung (L08 ở S05, L13 ở S10) thay bằng khoảng lặng.
- **S01 và S02 cần khung đầu mới** (miễn phí, làm bằng Google Flow): S01 lúc Bò còn ở mép phải khung; S02 lúc khuôn còn úp trên đĩa.
- **Gửi từng lượt một**, soát xong mới gửi lượt sau. Mỗi lượt tối đa 2 lần tính tiền; lần thứ ba phải hỏi người dùng.
- Trước mỗi lượt: tổng đã tiêu + lượt này + chi phí rẻ nhất của các shot chưa có hình phải không quá 1.000.
- Không viết từ chửi thề của L01 vào prompt.
- **Dấu ✦ của Google Flow** trên ảnh storyboard: #6 không tự xóa, vì đó là dấu nguồn gốc AI của Google. Người dùng quyết định cách xử lý.

### Ngân sách cập nhật (Seedance 2.5 Flash, 480p)

| Lượt | Shot | Giây | Credit | Trạng thái |
|---|---|---|---|---|
| G7 lượt 1 | S10 | 4 | 74 | Đã chạy, người dùng yêu cầu chỉnh |
| G7 lượt 2 | S10 | 4 | 74 | Đang chạy: ánh mắt ngang tầm, nền chuyển động nhẹ |
| G3 | S03 + S05 + S07 | 6 | 111 | Chưa chạy |
| G4 | S04 + S06 | 6 | 111 | Chưa chạy |
| G1 | S01 | 4 | 74 | Chưa chạy, cần khung đầu mới |
| G2 | S02 | 4 | 74 | Chưa chạy, cần khung đầu mới |
| G5 | S08 | 4 | 74 | Chưa chạy |
| G6 | S09 | 4 | 74 | Chưa chạy, chờ chọn biểu cảm |
| | | | **666** | Còn 334 credit: 4 lượt làm lại 4 giây |
