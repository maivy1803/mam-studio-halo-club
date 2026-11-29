# Voice nhân vật (#4\_sound > 4.1)

Trạng thái 2026-11-28: đã có 24 ứng viên cho 7 nhân vật (mục 3), mỗi ứng viên là một voice id đã lưu trong VoiceStudio. Đang chờ anh nghe và chọn; chưa khóa giọng nào.

**Mục lục:** 1. VoiceStudio thiết kế giọng thế nào · 2. Những gì VoiceStudio không chỉnh được · 3. Ứng viên từng nhân vật · 4. Lựa chọn và voice id đã khóa

File âm thanh nằm ở `Halo_Cub/00_series/sound/4.1_voice_nhan_vat/<nhân vật>/`, đặt tên thư mục theo file sheet (bo, vit, cho, ga, meo, heo\_hong, heo\_den\_trang) để không phụ thuộc vào tên nhân vật chưa chốt.

## 1. VoiceStudio thiết kế giọng thế nào?

VoiceStudio chạy trên máy này (mô hình k2-fsa/OmniVoice, bản 0.5.7), nên không tốn tiền. Một giọng thiết kế chỉ có bốn nút: giới tính, tuổi (trẻ con, thiếu niên, thanh niên, trung niên, già), cao độ (5 mức, từ rất trầm đến rất cao) và seed. Cùng một mô tả, mỗi seed cho ra một người nói khác. Khi lưu giọng, VoiceStudio đọc một câu mẫu bằng giọng đó rồi dùng bản đọc ấy làm mẫu nhận dạng cho mọi câu về sau. Nhờ vậy voice id (mã hồ sơ giọng trong VoiceStudio) giữ nguyên giọng giữa các câu và giữa các tập.

### Các bước cho mỗi nhân vật

1. Đổi cột "Từ khóa thiết kế" ở mục 4 của tab chính sang bốn nút trên.
2. Thử nhanh khoảng 6 seed, đo cao độ, giữ 3 seed vừa đúng thứ tự trầm đến cao của cả xóm (Heo Ba Chỉ trầm nhất, Vịt Lộn cao nhất).
3. Lưu 3 seed đó thành 3 hồ sơ giọng. Cả 7 nhân vật dùng chung một câu mẫu nhận dạng: "Nhà trọ Halo nằm trong một con hẻm nhỏ ở Sài Gòn, có bếp chung, bàn ăn dài và dây phơi ngoài sân."
4. Đọc câu thử của nhân vật bằng từng hồ sơ. Whisper (cũng chạy trên máy) nghe lại để bắt chữ bị đọc sai.
5. Chỉnh nhịp bằng ffmpeg atempo, giữ cao độ. VoiceStudio đọc ở tốc độ 1.0, vì ép nhanh hơn thì nó hay nuốt chữ (dự án academy gặp lỗi này ngày 2026-11-23).

Giới tính theo đề xuất ở mục 2 của tab chính: Mèo Mướp và Heo Quay là nữ, năm con còn lại là nam. Giới tính của Mèo còn mở nhiều nhất, nên Mèo có thêm một ứng viên nam để anh so.

### Hai bản thử ngày 2026-11-27

| File (trong `_thu_nghiem/`) | Voice id | Thông số | Đo được |
| --- | --- | --- | --- |
| thu\_bo\_bb2a3faf\_seed101.wav | bb2a3faf | male, young adult, low pitch; seed 101 | 150 Hz; Whisper nghe đúng "Duma biết làm rau câu luôn" |
| thu\_bo\_bb2a3faf\_mau\_nhan\_dang.wav | bb2a3faf | câu mẫu nhận dạng của hồ sơ trên | 147 Hz, 5,5 giây |
| thu\_vit\_khong\_profile\_seed202.wav | chưa lưu hồ sơ | male, teenager, very high pitch; seed 202 | 286 Hz |

Câu thử của Bò qua hồ sơ và câu mẫu nhận dạng chênh nhau 3 Hz, tức giọng giữ được qua voice id. Hồ sơ bb2a3faf là bản thử, chưa phải ứng viên chính thức.

## 2. VoiceStudio không chỉnh được gì?

| Yêu cầu ở mục 4 | VoiceStudio | Cách bù |
| --- | --- | --- |
| Giọng Nam hay Bắc | Không có nút vùng miền cho tiếng Việt (chỉ có giọng tiếng Anh và phương ngữ tiếng Trung). Giọng vùng do mô hình và seed quyết định | Anh nghe và chọn seed ra giọng Nam. Tôi không tự nghe được giọng vùng. Nếu không seed nào ra giọng Nam thì phải clone từ một giọng mẫu miền Nam, và nguồn giọng mẫu do anh quyết |
| Chất giọng: khàn, giọng mũi, run, hụt hơi, ngái ngủ | Không có nút; VoiceStudio bỏ qua các từ này | Chọn seed nghe gần nhất; nếu cần thì hậu kỳ (EQ, vibrato) ở bước mix |
| Tốc độ: rất chậm, nhanh, cộc | Có tham số speed, nhưng trên 1.0 dễ nuốt chữ | Đọc ở 1.0 rồi đổi nhịp bằng atempo |
| Cao độ vượt 5 mức sẵn có | Mức rất trầm và rất cao vẫn có thể chưa đủ xa cho giọng hoạt hình | Dịch cao độ bằng ffmpeg; hợp với Vịt Lộn (giọng vịt) và Heo Ba Chỉ (rất trầm) |

## 3. Ứng viên từng nhân vật

Mỗi ứng viên là một hồ sơ giọng trong VoiceStudio, tên "Halo\_Cub - \<nhân vật> - \<chữ> - seed \<số>". File nghe thử nằm ở `<nhân vật>/<nhân vật>_<chữ>_<voice id>.wav`, đã chỉnh nhịp theo cột tốc độ của bible và đưa về cùng âm lượng (−20 LUFS). Cùng chỗ đó còn bản gốc chưa chỉnh (`.raw.wav`), câu mẫu nhận dạng (`.mau.wav`) và file `.json` ghi đủ thông số. Cao độ trong bảng là trung vị đo trên bản gốc của câu thử. Cách chọn seed: mỗi nhân vật thử 6 seed bằng câu mẫu chung, giữ 3 seed có cao độ hợp vị trí của nhân vật trong xóm (bản sàng lọc ở `<nhân vật>/sang_loc/`).

Ô vàng: Whisper nghe lệch chữ, nên nghe kỹ bản đó.

### Thứ tự cao độ của cả xóm

Heo Ba Chỉ 104–115 Hz, Bò 134–164, Gà 160–169, Chó 170–182, Mèo (nữ) 243–270, Vịt 256–315, Heo Quay 363–389. Thứ tự này khớp bảng giọng ở mục 4 trừ Vịt: mức "very high" của giọng thiếu niên nam vẫn thấp hơn giọng nữ "high" của Heo Quay. Vì vậy mỗi ứng viên Vịt có thêm một bản nâng 5 bán cung (`.cao5.wav`, 343–422 Hz). Bản nâng này nâng cả cao độ lẫn âm sắc nên nghe giống giọng hoạt hình hơn. Gà và Chó sát nhau về cao độ; hai giọng khác nhau ở tuổi (Gà là giọng già) và ở nhịp.

### Dấu hiệu về giọng vùng

Whisper nghe chữ "Duma" của Bò B và Bò C thành "Zuma". Đọc "d" thành âm \[z\] là cách đọc miền Bắc. Cả ba bản Heo Quay đều bị nghe thành "cả nhà yêu… tôi review" chứ không phải "iu… tui". Hai dấu hiệu này nghiêng về giọng Bắc hoặc giọng chuẩn. Tuy vậy Whisper cũng hay tự sửa về chính tả chuẩn, nên chỉ tai anh quyết được.

### Heo Ba Chỉ (heo\_den\_trang)

Câu thử "Hả? Ăn trước tính sau." Mô tả VoiceStudio: male, young adult, very low pitch. Nhịp ×0,85.

| Ứng viên | Voice id | Seed | Cao độ | Whisper nghe |
| --- | --- | --- | --- | --- |
| A | cabec0e2 | 123 | 104 Hz | "Ăn trước tính sau" (không nghe ra "Hả?") |
| B | c95929fd | 19 | 112 Hz | Đúng |
| C | 660584f8 | 88 | 115 Hz | Đúng |

### Bò Bía (bo)

Câu thử "Duma… Biết làm rau câu luôn." Mô tả VoiceStudio: male, young adult, low pitch. Nhịp ×0,92.

| Ứng viên | Voice id | Seed | Cao độ | Whisper nghe |
| --- | --- | --- | --- | --- |
| A | a0b7b057 | 7 | 164 Hz | Đúng |
| B | 5a66fbcf | 19 | 144 Hz | "Zuma biết làm rau câu luôn" |
| C | a6b1df3d | 88 | 134 Hz | "Zuma biết làm rau câu luôn" |

### Gà Kho (ga)

Câu thử "Nội quy điều 7! Mười giờ đóng cổng!", đưa vào VoiceStudio dưới dạng "điều bảy". Mô tả VoiceStudio: male, elderly, kèm mức cao độ trong bảng. Nhịp ×1,12. Whisper viết số bằng chữ số ("điều 7, 10 giờ"); đổi lại thành chữ thì cả ba bản đều đúng.

| Ứng viên | Voice id | Mức cao độ | Seed | Cao độ | Whisper nghe |
| --- | --- | --- | --- | --- | --- |
| A | b8b0c910 | low | 7 | 160 Hz | Đúng |
| B | 688dd59b | moderate | 19 | 169 Hz | Đúng |
| C | 3eaeabef | moderate | 88 | 169 Hz | Đúng |

### Mèo Mướp (meo)

Câu thử "Ờ. Rồi sao?" Mô tả VoiceStudio: young adult, low pitch, kèm giới tính trong bảng. Nhịp ×0,9. D là ứng viên nam, dành cho trường hợp anh muốn Mèo là mèo đực.

| Ứng viên | Voice id | Giới tính | Seed | Cao độ | Whisper nghe |
| --- | --- | --- | --- | --- | --- |
| A | a8c5ce0f | Nữ | 42 | 270 Hz | Đúng |
| B | d0af48cc | Nữ | 19 | 243 Hz | Đúng |
| C | 50c0ff36 | Nữ | 123 | 269 Hz | Đúng |
| D | f14ae02e | Nam | 517 | 170 Hz | Đúng |

### Chó Xúc Xích (cho)

Câu thử "Lỡ có chuyện gì thì sao?" Mô tả VoiceStudio: male, young adult, moderate pitch. Nhịp ×1,08.

| Ứng viên | Voice id | Seed | Cao độ | Whisper nghe |
| --- | --- | --- | --- | --- |
| A | 48a38131 | 256 | 170 Hz | Đúng |
| B | 914d5717 | 123 | 179 Hz | Đúng |
| C | 56774c31 | 7 | 182 Hz | Đúng |

### Heo Quay (heo\_hong)

Câu thử "Hello cả nhà iu! Hôm nay tui review rau câu nha!" Mô tả VoiceStudio: female, young adult, high pitch. Nhịp ×1,08.

| Ứng viên | Voice id | Seed | Cao độ | Whisper nghe |
| --- | --- | --- | --- | --- |
| A | c7780556 | 42 | 373 Hz | "cả nhà yêu… tôi review" |
| B | a3149e70 | 88 | 389 Hz | "cả nhà yêu… tôi review" |
| C | 518621ce | 19 | 363 Hz | "cả nhà yêu… tôi review" |

### Vịt Lộn (vit)

Câu thử "Khi dễ tao mạy." Mô tả VoiceStudio: male, teenager, very high pitch. Nhịp ×1,0. Whisper không biết chữ lóng "mạy" nên nghe thành "mày" hoặc "mạnh" ở mọi giọng. Lỗi thật nằm ở A và B: cả hai đọc "tao" thành "tào", thêm dấu phẩy vào câu cũng không hết. Vì vậy Vịt có thêm D và E.

| Ứng viên | Voice id | Seed | Cao độ gốc | Cao độ bản nâng 5 bán cung | Whisper nghe |
| --- | --- | --- | --- | --- | --- |
| A | a0c8c41a | 19 | 260 Hz | 347 Hz | "Khi dễ tào mạnh" |
| B | fa4a1790 | 88 | 284 Hz | 378 Hz | "Khi dễ tào mạnh" |
| C | 835d9813 | 42 | 315 Hz | 422 Hz | "Khi dễ tao mày" |
| D | 50a2bc17 | 256 | 306 Hz | 414 Hz | "Khi dễ tao mày" |
| E | 2f9795e2 | 7 | 256 Hz | 343 Hz | "Khi dễ tao mạnh" |

## 4. Lựa chọn và voice id đã khóa
