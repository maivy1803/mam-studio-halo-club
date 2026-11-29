# Mèo Cam Sành: character sheet (đã chốt v1a, BỊ THAY ngày 2026-11-23)

> **2026-11-23:** người dùng gửi một sheet mèo khác và nói "Chốt lại con mèo này". Bản chốt mới: `meo_character_sheet_2026-11-23_CHOT.webp` (cùng thư mục, có bản `_raw.jpg` và `_CHOT.jpg` có nhãn). Mèo Cam Sành v1a dưới đây chỉ còn là lịch sử.

## ~~[LOCKED] 2026-11-22: v1a~~ (bị thay)

Người dùng gửi lại ảnh bản v1a và nói "Chốt cái này đi". Giữ nguyên ảnh, không sửa.

- `meo_cam_sanh_character_sheet_v1a_CHOT.webp`: ảnh người dùng gửi, 1376×768, 107.556 byte, sha256 `7f89a83b2c50dd200b84099fd7e880fbc1c3b69fb8d247a4087f499161479f51`.
- `meo_cam_sanh_character_sheet_v1a_raw.jpg`: cùng ảnh, JPEG q95, không nhãn.
- `meo_cam_sanh_character_sheet_v1a_CHOT.jpg`: bản có nhãn (tiêu đề, FRONT · Chính diện / 3/4 · Ba phần tư / SIDE · Nghiêng / BACK · Sau lưng, chân trang), 1376×936.
- Trên Flow: project `a9396094-f723-4393-a40e-b9786d9273b1`, lượt gen 1 (prompt ở mục "Prompt đầy đủ" bên dưới, bản rút gọn ~3,8k ký tự), tham chiếu `style_bo_vit_4_goc.jpg` + `meo_cam_vn_ngoi.jpg`, Nano Banana 2.1, 16:9, 0 credit.

Bản chốt trông như sau:
- Mèo cam đực thú bông mập lùn, thân quả lê bụng tròn, chân ngắn, tay buông.
- Lông dày xù, nâu cam trầm, vằn cá thu nâu đỏ có chữ M trên trán, mảng kem từ mõm xuống yếm.
- Tai to dựng, lòng hồng. Mắt hổ phách, mặt tỉnh queo, mũi hồng gạch.
- Đuôi vằn khoanh, dựng sau lưng, chóp cong như móc.
- Nền trắng ngà có đường kẻ ngang, bóng đổ sang trái, 4 góc như sheet Bò + Vịt.

Khác thiết kế ban đầu:
- Đuôi cong ở chóp, không gãy góc.
- Lông ngả nâu hơn cam.
- Thân quả lê giống dáng Chó #2.5. Người dùng vẫn chọn bản này, sau khi đã thấy các bản thân dạng cột của lượt 2 và lượt 3.
- Có dấu ✦ Gemini ở góc phải dưới.

Các lượt không dùng: lượt 1 bản B, lượt 2 và lượt 3 (thân dạng cột "cột ăng-ten", theo yêu cầu "làm cho body shape của mèo khác với con chó đã chốt ở #2.5"). Ảnh còn trên Flow.

---

> Ngày 2026-11-22, sub-session #2.3_Meo. Người dùng: "Tạo nhân vật mèo có diện mạo hoàn toàn mới, không giống bất kì nhân vật nổi tiếng nào khác, dựa trên thông tin mèo cam Việt Nam, style đồng bộ với ảnh con vịt và con bò (ảnh 3)".
> Ảnh người dùng gửi: `../tham_chieu/meo_ref_09_meo_cam_vn_nam.webp` (ảnh 1), `../tham_chieu/meo_ref_10_meo_cam_vn_ngoi.png` (ảnh 2), `../tham_chieu/style_bo_vit_lineup_4goc.jpg` (ảnh 3, trên Flow là `style_bo_vit_4_goc.jpg`).
> Các bản mèo trước (tuxedo v1–v5b, mèo cam v6–v10) không kế thừa.

## Cách làm

Một workflow 9 agent: nghiên cứu mèo cam Việt Nam (có tìm web), rút thông số style từ ảnh Bò + Vịt, lập danh sách mèo nổi tiếng cần tránh; 3 phương án thiết kế (chân thực / hình khối / tính cách); 2 giám khảo chấm; 1 bước tổng hợp. Cả 2 giám khảo chọn phương án **chân thực**.

| Phương án | Đồng bộ style | Đúng mèo cam VN | Không giống ai | Dễ nhận | Gen ổn định |
|---|---|---|---|---|---|
| chan-thuc | 8/8 | 8/9 | 7/7 | 8/8 | 7/7 |
| hinh-khoi | 7/7 | 8/8 | 6/6 | 8/9 | 6/6 |
| tinh-cach | 6/5 | 8/7 | 6/5 | 7/7 | 5/5 |

## Thiết kế chốt

**Tên gợi ý:** Cam Sành (gọi đủ: Mèo Cam Sành). Đặt theo kiểu con vật ghép món ăn như Bò Bía, Vịt Lộn. Cam sành vỏ sần mà ruột ngọt, giống mèo cam bất trị mà tình cảm; chữ "sành" (sành điệu) lại trái ngược với tính một não. Tên dự phòng: Mèo Quẩy (quẩy có màu vàng nâu với gờ sẫm như lông cam vằn, "quẩy" còn có nghĩa là quậy).

Chốt phương án chân thực (Cam Sành, bộ "ba ăng-ten"), đã ghép các nét tốt và vá các điểm yếu giám khảo nêu. Cam Sành là mèo vàng (mèo ta) đực bình thường của Việt Nam, làm thành thú bông 3D cùng khuôn với Bò và Vịt: cao khoảng 2,7 đầu (không tính tai), không cổ, thân quả lê rộng nhất ở bụng dưới, tay ống ngắn buông tới hông, chân ngắn khoảng 1/6 chiều cao, bàn tròn không ngón, lông dày xù nhẹ mờ, có viền lông tơ. Đầu tròn mềm, chỉ hơi hình nêm. Không lấy kiểu đầu nêm gắt cằm nhỏ của bản hình khối để mõm vẫn là trung tâm mặt, như Bò.

Nét chữ ký nằm ở hình khối cố định, không nằm ở biểu cảm hay phụ kiện, nên sang bảng biểu cảm và khẩu hình vẫn giữ được. Nét đó là bộ "ba ăng-ten". Hai tai mèo rất to, gốc rộng, hơi xòe chữ V, chóp bo, lòng hồng, không túm lông, không chóp sẫm. Đuôi xù có khoanh, dày đều tới chóp tròn, dựng sau lưng, cao không quá đỉnh sọ (đã hạ xuống so với bản gốc), chỉ 1/5 cuối gập ngang một góc khoảng 60 độ như đuôi gãy tự nhiên. Đuôi gập cùng một hướng ở cả 4 góc: góc sau lưng thì chóp chỉ sang trái người xem. Cái hài: ba ăng-ten dựng cao mà vẫn bắt sóng chậm.

Lông theo màu mèo cam Việt thật: cam gừng trầm, ngả bụi (#B98A55), vằn cá thu nâu cam mép mềm, không đen. Có chữ M mềm trên trán, vạch từ đuôi mắt ra má, mảng kem liền một khối từ mõm, cằm, cổ họng xuống yếm ngực, mũi hồng gạch to. Mắt hổ phách viền sẫm, cỡ vừa, đặt xa nhau, mí mềm chạm mép tròng. Mặt mặc định nhìn trân trân tỉnh queo, kiểu "một não": bỏ chữ "startled" để mắt không to ra, không sụp mí như Bò hay Garfield.

Các chỗ đã vá:
- Đuôi: bỏ cách tả "bent wire", thay bằng ống xù dày đều.
- Thêm câu chặn cáo ("round plush cat face, not a fox", không mõm nhọn, không lưng tai sẫm, không bàn chân sẫm, không chóp đuôi trắng).
- Chặn kiểu Pikachu bằng đặc điểm hình thể (không chóp tai đen, không chấm má đỏ, không đuôi tia sét zíc zắc), không nêu tên nhân vật để khỏi gợi ý ngược cho mô hình.
- Đường kẻ nền đặt ở đỉnh sọ, không phải chóp tai.
- Thêm câu chặn lây chi tiết từ ảnh tham chiếu (lấy từ bản tính cách).
- Ghi rõ đuôi hiện thế nào ở từng góc (lấy từ bản hình khối).

Không có phụ kiện. Chữ M nhíu và cái liếc ngang để dành cho bảng biểu cảm sau này, không đưa vào sheet chính.

### Nét nhận diện

- Bộ "ba ăng-ten" (nét chữ ký, nhìn bóng đen là nhận ra). Hai tai mèo rất to, mỗi tai cao khoảng 2/3 chiều cao đầu, gốc rộng, hơi xòe chữ V, chóp bo tròn, lòng hồng bụi có lông tơ kem, không túm lông, không chóp sẫm. Đuôi xù có khoanh, hơi mảnh hơn tay, dày đều tới chóp tròn, dựng sau lưng cao khoảng ngang đầu (không quá đỉnh sọ). Chỉ 1/5 cuối gập ngang một góc khoảng 60 độ, đúng một chỗ gập, cùng hướng ở cả 4 góc: góc sau lưng thì chóp chỉ sang trái người xem.
- Vằn cá thu của mèo cam Việt: chữ M mềm trên trán (không phải 3 vạch song song), mỗi bên một vạch từ đuôi mắt chạy ra má, một vạch dọc sống lưng với các sọc mảnh chạy xuống sườn, khoanh mờ ở tay, chân, đuôi. Nền cam gừng trầm khoảng #B98A55, sọc nâu cam đất khoảng #8E5E36, chỉ đậm hơn nền một đến hai tông, mép hòa vào lông, không bao giờ đen.
- Mảng kem liền một khối (khoảng #CDC0AF, tối hơn nền một bậc) gồm mõm phồng, cằm, cổ họng và yếm ngực. Mõm ngắn rộng khoảng nửa bề ngang đầu, có hai đệm ria tròn, là trung tâm mặt. Mũi to tròn màu hồng gạch trầm, khoảng 1/4 bề ngang mặt. Miệng ngậm phẳng, 3 sợi ria kem ngắn mỗi bên.
- Mắt hạnh nhân màu hổ phách, viền sẫm như kẻ mắt, mỗi mắt không rộng quá 1/5 bề ngang đầu, đặt xa nhau, tròng hổ phách lộ thành vòng quanh đồng tử tròn, mí trên mềm vừa chạm mép tròng, một chấm sáng nhỏ. Mặt mặc định nhìn trân trân tỉnh queo, không sụp mí, không trợn, không lông mày.

### Căn cứ mèo cam Việt Nam (nghiên cứu)

- Lông cam vằn cá thu: chữ M đậm, rõ trên trán, sọc dọc mảnh xuống sườn, sọc ngang quanh chân. Mèo cam luôn là mèo vằn, cả ảnh 1 và 2 đều kiểu cá thu. Màu cam đất trầm ấm theo grade của series, sọc nâu cam đậm hơn nền một bậc, không dùng sọc đen kiểu Garfield.
- Tai rất to, dựng cao, lòng tai hồng có lông tơ trắng: dấu hiệu mèo ta và mèo Đông Nam Á (tai to, đầu hình nêm). Giữ tai to trên thân thú bông mập lùn, vừa khớp style vừa tách khỏi Garfield vốn tai nhỏ tròn.
- Mảng trắng kem từ cằm, quanh mõm xuống cổ họng và ngực (mèo vàng 'nhị thể trắng-vàng', thấy ở cả hai ảnh). Mõm trắng phồng làm trung tâm mặt như mõm Bò. Mũi hồng gạch to.
- Đuôi gập khúc ở chóp: nét Đông Nam Á có căn cứ (Scientific Reports 2016, Darwin 1868; mức gập nhẹ ở chóp là phổ biến nhất), dễ đọc ở góc nghiêng và sau lưng. Không có số liệu riêng cho Việt Nam, và ảnh 2 đuôi dài thẳng, nên đây là lựa chọn thiết kế có cơ sở chứ không bắt buộc. Tránh đuôi cục bông kiểu Japanese Bobtail và Maneki-neko.
- Mắt vàng hổ phách, viền sẫm như kẻ mắt, có vạch vằn chạy từ đuôi mắt ra má (ảnh 1, ảnh 2). Biểu cảm mặc định không được là mí sụp nửa: trùng Bò Bía và ra Garfield.
- Con đực (~80% mèo cam là đực). Tính cách lấy từ meme có nguồn là 'mèo cam bất trị / một não': quậy, ngơ, tình cảm. Không dùng 'béo lười' vì không có nguồn meme Việt và trùng Garfield.

### Không được giống

- KHÔNG ghép bộ ba của Garfield: mắt to bầu dục dính liền + mí trên sụp nửa chừng + sọc đen đậm đều. Nếu dùng khung mập lùn của đội thì phải tách khỏi Garfield bằng mắt, vằn và mõm (prompt âm: no half-lidded droopy eyelids, no large conjoined oval eyes touching each other, no Garfield-like look).
- KHÔNG dùng mắt lờ đờ mí sụp làm nét chính: vừa giống Garfield/Heathcliff, vừa trùng nét đã khóa của Bò Bía.
- KHÔNG dùng mắt to long lanh, đồng tử nở kín tròng, ngấn nước, kiểu năn nỉ của Puss; không lấy mắt xanh lá to sáng làm điểm nhấn (no huge glossy pleading eyes, no fully dilated pupils, no bright green eyes).
- KHÔNG dùng mặt tối giản 2 chấm mắt + không miệng (Hello Kitty, Pusheen); không dùng mắt trắng to đồng tử khuyết hình miếng bánh (Felix).
- KHÔNG cười toe tới mang tai lộ hàm răng (Cheshire, Catbus, Felix); không cười nhếch một bên mép làm mặt mặc định (Garfield, Heathcliff); không miệng trễ cau có thường trực (Grumpy Cat); không lộ răng nanh (Meowth).
- KHÔNG mặt bẹt dí kiểu mèo Ba Tư, không chân vòng kiềng, không đuôi xù như chổi chai (Crookshanks).
- KHÔNG sọc ĐEN đậm, đều, tương phản cao như in hay như sọc hổ (Garfield, Tigger, Hobbes); không xếp đúng 3 vạch song song trên trán (Garfield, Pusheen). Vằn mèo cam Việt nên là cam sẫm/nâu đỏ, đậm hơn nền một hai tông, mép hòa vào lông (no black stripes, no high-contrast printed tiger stripes).
- KHÔNG mõm vàng nhạt phồng to chiếm nửa dưới mặt (Garfield).
- KHÔNG đổi màu thành vàng cát một màu (trùng Chó của đội), be vàng (Big Floppa) hay vàng chanh (Kero, Top Cat): phải đọc ra mèo CAM có vằn ngay từ xa.
- KHÔNG mảng tam thể trắng-cam-xám (Nyanko-sensei); không mảng màu ở giữa trán hình trăng khuyết hay đồng xu (Luna, Meowth); không mảng lông trên đầu chẻ đôi như tóc rẽ ngôi (Hachiware); không tóc hay tóc giả (Neo). Vịt Lộn đã giữ nét 'tóc bát', mèo không được có 'tóc'.
- KHÔNG đổi sang màu xanh dương (Doraemon, Oggy, Capoo, Happy), sọc hồng tím (Cheshire), hay xám xanh (Tom).
- KHÔNG thân thon cao tay chân dài, dáng kiếm sĩ hay đi nghênh ngang (Puss, O'Malley, mèo Stray, Tibbs).
- KHÔNG đầu quá to + thân tí hon + mắt to kiểu mèo con ngây thơ (Oliver, Talking Ginger, Chi): bản mèo con mũm mĩm đã bị bỏ.
- KHÔNG thân hạt đậu/bánh bao dẹt chân tí hon (Pusheen); không thân tròn như mèo thần tài (Nyanko-sensei); không đầu tròn to hơn thân + tay tròn không ngón kiểu Doraemon.
- KHÔNG lấy dáng ngồi bầy hầy dựa tường, dạng chân phơi bụng mỡ làm dáng nhận diện (Mỹ Diệu, mèo cam nổi nhất mạng Việt).
- KHÔNG giơ một tay vẫy (Maneki-neko); không khoanh tay trước bụng phệ hay nằm ườn làm dáng mặc định (Garfield); không ôm mũ năn nỉ (Puss).
- KHÔNG đuôi khoanh xoắn hay đuôi lò xo (Meowth, Tigger); không đuôi có túm lông ở chóp (Simba, Kero; Bò Bía đã có đuôi chóp túm); không 2 đuôi hay đuôi có lửa (Jibanyan).
- KHÔNG túm lông má xòe nhọn hai bên + chỏm lông dựng đứng như mào trên đỉnh đầu (Heathcliff, Toulouse, Talking Ginger). Viền lông tơ xù mềm theo style đội vẫn được.
- KHÔNG tai có túm lông đen dài ở chóp kiểu linh miêu (Big Floppa); không bỏ tai (Doraemon).
- KHÔNG phụ kiện nhận diện của mèo khác: mũ lông chim, ủng, kiếm, thắt lưng, áo choàng (Puss); nơ đỏ trên tai (Hello Kitty); nơ hay ruy băng cổ quý tộc (Aristocats); vòng cổ có chuông (Doraemon, mèo thần tài, và trùng Bò Bía); túi bụng (Doraemon); khăn quàng len (Bob); balo/dây đai/drone (Stray); đai bụng haramaki (Jibanyan); đồng xu trên trán (Meowth); mũ ống sọc (Cat in the Hat); gi-lê và mũ (Top Cat); áo xanh (Keyboard Cat); mũ nồi, bảng màu họa sĩ (Toulouse); lasagna (Garfield); cánh (Happy, Kero); yếm đỏ, áo đỏ, thỏi vàng kiểu linh vật mèo Tết Quý Mão. Mặc định là KHÔNG phụ kiện, đúng quy tắc không thêm chi tiết thừa.
- KHÔNG trùng nét nhận diện trong đội: mắt lờ đờ và chuông cổ (Bò Bía), tóc bát và mắt hạt cườm đen không lòng trắng (Vịt Lộn), lông vàng cát và xoáy lưng (Chó, nháp), dáng cợt nhã tay ôm sau gáy (Gà, nháp), mắt đen to bóng viền vàng (Thằn lằn, đã chốt).
- KHÔNG làm mặt mèo thật kiểu ảnh (Jorts, Milo, Jonesy, Stray): phải giữ chất thú bông 3D của Bò và Vịt. Meme 'mèo cam một tế bào não' chỉ dùng làm tính cách hài, không chép ảnh meme cụ thể.
- Kiểm trước khi duyệt: tô đen thành bóng (silhouette) và che màu đi. Nếu bóng hay khuôn mặt gợi ra Garfield, Puss, Heathcliff, Doraemon, Pusheen hoặc mèo thần tài thì gen lại; chỉ duyệt khi nét nhận diện nằm ở thứ của riêng con mèo mới (dạng vằn cam riêng, hình mắt, mõm, tai), không nằm ở phụ kiện.

### Prompt đầy đủ do bước tổng hợp viết

```
Create a 16:9 character turnaround sheet of one brand-new original character, an ordinary adult male Vietnamese domestic ginger tabby cat, made for the same 3D animated film as the attached cow-and-duckling turnaround sheet; use that sheet for rendering, fur, proportions, light, background and layout only, and do not draw the cow or the duckling; use the photo of the real Vietnamese ginger cat only for the coat colour, the mackerel tabby pattern, the cream chin and chest and the amber eyes. STYLE: a stylized 3D animated-film character rendered like a plush toy with a realistic, dense fur groom, with no outlines, no toon shading and no painterly texture; long, dense, slightly tousled matte fur with visible strands and soft clumps and a soft fuzzy halo of stray hairs around the whole silhouette, never sleek, groomed or cut-out edged; a muted, dusty, low-saturation palette with gentle contrast, every fur colour a step darker than the background. BUILD: chunky, short and bottom-heavy, about 2.7 heads tall from the top of the skull to the feet, not counting the ears; a soft, rounded, only very slightly wedge-shaped head sits directly on a pear-shaped body with no visible neck; the body is about 40 percent of the total height wide, at least as wide as the head, and widest at the round lower belly; short, thick tube arms hang close to the sides with no elbows and end at hip level in rounded mitten paws; short, thick legs, about one sixth of the total height, are planted slightly apart and end in rounded paws with no separate toes or claws. SIGNATURE SILHOUETTE: two very large, upright, broad-based triangular cat ears, each about two thirds of the head height, set on the top corners of the head and tilted slightly outward in a gentle V, with softly rounded tips, dusty pink insides with soft cream ear fur, no tufts and no dark tips, broad cat ears, not long narrow rabbit or fox ears; and a fluffy, ringed tail, a little thinner than the arms and the same thickness all the way to a rounded tip, held straight up behind the back to about head height and never above the top of the skull, whose last fifth bends sideways at one clear angle of about 60 degrees, like a natural kinked tail: one clean kink, not a curl, hook, spiral, zigzag or pom-pom, and no tuft at the end; the tail keeps the same shape and bends the same way in all four views: in the front view it is mostly hidden behind the body, with at most the bent tip peeking out beside the head; in the three-quarter and profile views it rises behind the back; and in the back view the bent tip points to the viewer's left. COAT: muted, dusty ginger (mid tone about #B98A55, lit fur about #D2A46A, no brighter or more saturated than the duckling's beak) in a soft mackerel tabby pattern of burnt-ginger brown (about #8E5E36), only one or two tones darker than the base, with soft edges blended into the fur, never black and never high contrast: a soft tabby M on the forehead (not three parallel bars), one dark streak from the outer corner of each eye back across the cheek, a darker line along the spine with thin vertical stripes running down the sides, and soft rings around the arms, legs and tail; warm cream (about #CDC0AF, a step darker than the background) covers the puffy muzzle, the chin, the throat and a chest bib in one connected patch; the paws are a slightly paler ginger. FACE: a round plush cat face, not a fox: a short, puffy cream muzzle with two rounded whisker pads, about half the head width, is the visual center of the face, with a large, rounded, muted brick-pink nose about a quarter of the face width, a small closed mouth with a neutral flat line and three short, soft cream whiskers per side, no pointed snout and no eyebrows; almond-shaped amber eyes with a dark eyeliner-like rim, modest in size, each no wider than about one fifth of the head width, set wide apart with a clear gap between them; the amber iris shows as a ring around a round dark pupil, soft upper eyelids rest just at the top edge of the iris, and each eye has one small soft catchlight; expression: a wide-awake, blank, deadpan stare with the ears fully up and the mouth closed. LIGHT: one large, soft, warm key light from the front right and slightly above, with gentle fill; the left side of the body falls into soft shadow; no strong rim light and no gloss except the small catchlights. BACKGROUND: a seamless, flat, warm off-white backdrop (about #E9E9E1) with no horizon and no texture; thin, faint, light-grey horizontal guide lines run across the full width at the top of the skull (not the ear tips), at the chin and at the ground; each figure stands on the ground line with a dark, soft contact shadow under the feet and a long, soft, neutral-grey cast shadow stretching to the left and slightly back, about half the figure's height long. LAYOUT: like the cow-and-duckling sheet but in a single row of four full-body views of the same cat, left to right: front view, three-quarter view facing right, full profile facing right, back view; a neutral standing pose with the arms down and an identical design in all four views, with the same scale, the same head height and the same ground line; camera at chest height with a long lens, near orthographic, with no perspective distortion; the figures are evenly spaced, with centers at about 16, 39, 62 and 85 percent of the width and clear gaps between them; each figure, from the ear tips to the feet, fills about 68 percent of the image height, with the ear tips about 14 percent below the top edge and the ground line about 82 percent of the way down, and nothing is cut off. Ignore the photo's background, pose, slim body, long legs, realistic face, short sleek fur and long whiskers, and ignore the cow's and the duckling's horns, udder, spots, collar, bell, beak, bowl-cut hair and webbed feet. Do not resemble any existing famous cartoon cat or mascot; it must read clearly as a chunky plush house cat, not a fox, not a fennec and not a lion cub. No half-lidded droopy eyelids, no big glossy pleading eyes, no eyes touching each other, no smile or smirk, no teeth, no black stripes, no crest or upright tuft on the head, no pointed cheek ruffs, no red cheek spots, no black ear tips, no dark ear backs, no dark socks, no white tail tip, no collar, no bell, no clothing and no accessories. No text, no labels, no numbers, no borders, no other characters, no props.
```

### Tham chiếu nên gắn

- 1. Ảnh 3, BẮT BUỘC, gắn đầu tiên. Đây là chuẩn style, bố cục 4 góc, nền, đèn, bóng đổ: E:\MikeVee\Freelancer\Hoat hinh AI\Mam_studio\Halo_Cub\suc-vat-team\02_character_sheet\2.3_Meo\tham_chieu\style_bo_vit_lineup_4goc.jpg
- 2. Ảnh 2, NÊN gắn, ở vị trí thứ hai. Chỉ lấy màu, vằn cá thu, chữ M, yếm kem, mắt hổ phách: E:\MikeVee\Freelancer\Hoat hinh AI\Mam_studio\Halo_Cub\suc-vat-team\02_character_sheet\2.3_Meo\tham_chieu\meo_ref_10_meo_cam_vn_ngoi.png
- 3. TÙY CHỌN, chỉ dùng ở lượt gen lại nếu chữ M hoặc vạch đuôi mắt ra má ra yếu hoặc sai: ảnh cắt cận mặt từ ảnh 1, khung từ chóp tai tới cằm, không dính logo 'Thái Bình Dương' ở thân dưới bên trái. Nguồn: E:\MikeVee\Freelancer\Hoat hinh AI\Mam_studio\Halo_Cub\suc-vat-team\02_character_sheet\2.3_Meo\tham_chieu\meo_ref_09_meo_cam_vn_nam.webp. Không gắn nguyên ảnh 1.

Ảnh 3 bắt buộc và phải gắn đầu tiên. Đây là chuẩn duy nhất cho chất lông, tỉ lệ thú bông khoảng 2,7 đầu, đèn từ phải, nền trắng ngà có kẻ ngang, bóng đổ sang trái và bố cục 4 góc. Gắn đầu để style có trọng số cao nhất. Prompt đã có câu không vẽ Bò, Vịt và câu chặn lây sừng, đốm, vú, chuông, mỏ, tóc bát, chân màng.

Ảnh mèo thật nên gắn, nhưng chỉ ảnh 2. Lý do nên gắn: chỉ dùng chữ thì Nano Banana hay ra "mèo cam hoạt hình" chung chung, sọc đều và đậm dễ ngả Garfield, hoặc ra cam trơn không vằn. Ảnh 2 cho đúng kiểu vằn cá thu của mèo cam Việt, đúng vị trí và độ to của mảng kem (cằm, cổ họng, ngực), mắt hổ phách, tai to. Đó là căn cứ để mèo đọc ra "mèo vàng Việt Nam". Lý do chọn ảnh 2 mà không chọn ảnh 1: ảnh 2 không có logo, chụp chính diện, tông cam kem nhạt gần grade trầm của series. Ảnh 1 có logo, chụp từ trên xuống, cam đồng đậm, sọc tương phản cao hơn.

Rủi ro khi gắn ảnh 2: lây thân thon chân dài và mặt mèo thật. Đây chính là lỗi đã làm hỏng bản tuxedo, vì thân bản đó theo ảnh mèo con thật. Rủi ro được chặn bằng ba thứ: ảnh 3 gắn trước, câu "use the photo only for the coat colour…" ở đầu prompt, câu "Ignore the photo's background, pose, slim body, long legs, realistic face, short sleek fur and long whiskers" ở cuối. Nếu gen ra mà thân vẫn thon, mặt vẫn giống mèo thật, hoặc dính khăn đỏ, chai nước của nền ảnh 2, thì bỏ ảnh 2 và gen lại chỉ với ảnh 3. Các mã màu trong prompt đã đủ để giữ màu.

Ảnh cắt cận mặt từ ảnh 1 là tùy chọn. Chỉ thêm ở lượt sau, khi chữ M hoặc vạch đuôi mắt ra yếu, đúng quy trình "chi tiết cần y chang thì cắt cận làm tham chiếu". Không gắn ngay từ đầu vì ba ảnh làm loãng trọng số style và kéo mặt về mèo thật. Khi gắn ảnh này, thêm vào prompt ngay sau câu về ảnh mèo thật: "The close-up face photo is only for the shape of the forehead M and the cheek streaks, not for the face shape, the eye size or the colour." Nhớ chọn khung 16:9 trong Flow.

### Danh sách soát

- Style so với ảnh 3 (đặt hai ảnh cạnh nhau): lông dày, xù nhẹ, mờ, có viền lông tơ quanh dáng, không viền nét, không toon, không bóng mượt. Màu lông tối hơn nền một bậc. Cam trầm ngả bụi, không rực hơn mỏ Vịt, không cam neon.
- Tỉ lệ: khoảng 2,7 đầu tính từ đỉnh sọ, không tính tai. Không thấy cổ. Thân quả lê, rộng bằng hoặc hơn đầu, rộng nhất ở bụng dưới. Tay ống ngắn tới hông, không khuỷu. Chân ngắn khoảng 1/6 chiều cao. Bàn tròn không ngón, không vuốt. Không thân thon, không chân dài kiểu mèo thật.
- Khung và bố cục: đúng 4 góc theo thứ tự chính diện, ba phần tư quay phải, nghiêng quay phải, sau lưng. Cùng cỡ, cùng tầm đầu, cùng đường sàn, cách đều, không chồng nhau. Chóp tai cách mép trên khoảng 14%, không sát mép, không bị cắt (lỗi cũ của bản tuxedo).
- Tai: to, gốc rộng, tam giác mèo, chóp bo, lòng hồng, hơi xòe chữ V. Không bị kéo dài hẹp thành tai thỏ hay tai cáo. Không chóp đen. Không túm lông kiểu linh miêu.
- Đuôi: ống xù có khoanh, dày đều tới chóp tròn, chỉ gập đúng một chỗ ở 1/5 cuối. Không xoắn, không móc câu, không dấu hỏi, không zíc zắc kiểu tia sét, không cục bông, không túm chóp, không mảnh như que. Cao không quá đỉnh sọ. Cả 4 góc cùng hình đuôi và cùng hướng gập: góc sau lưng chóp chỉ sang trái người xem; góc chính diện đuôi khuất, cùng lắm lộ chóp cạnh đầu.
- Vằn: có chữ M mềm trên trán (không phải 3 vạch song song), vạch từ đuôi mắt ra má, sọc sống lưng và sọc dọc mảnh xuống sườn, khoanh mờ ở tay, chân, đuôi. Sọc màu nâu cam, mép hòa vào lông, KHÔNG đen, không tương phản cao kiểu sọc hổ.
- Mảng kem: liền một khối từ mõm, cằm, cổ họng xuống yếm ngực, kem ấm, không trắng sáng lẫn vào nền. Mõm ngắn, phồng, khoảng nửa bề ngang đầu, không vàng, không chiếm nửa dưới mặt (Garfield), không nhọn dài (cáo).
- Mắt: hổ phách, viền sẫm, mỗi mắt không rộng quá 1/5 bề ngang đầu, đặt xa nhau, tròng lộ thành vòng quanh đồng tử, mí trên chạm mép tròng, một chấm sáng. Không sụp mí (Bò, Garfield), không to long lanh, không lộ tròng trắng kiểu trợn, không dính liền, không lông mày. Mặt nhìn trân trân tỉnh queo, không cau có.
- Mũi và miệng: mũi to tròn hồng gạch trầm, khoảng 1/4 bề ngang mặt. Miệng ngậm, nét phẳng, không cười, không nhếch, không răng. Ria 3 sợi ngắn mềm mỗi bên, không ria dài, không ria lông mày.
- Không có thứ thừa: không vòng cổ, chuông, áo, khăn. Không chỏm hay mào dựng trên đầu, không túm má xòe nhọn. Không lây chi tiết từ ảnh tham chiếu: sừng, đốm, vú, chuông, mỏ, tóc bát, chân màng của Bò và Vịt; khăn đỏ, chai nước, chân dài của ảnh mèo thật.
- Thử bóng đen: tô đen dáng và che màu đi. Không được gợi ra Garfield, cáo con hay fennec, Pikachu, sư tử con, Heathcliff, mèo thần tài, Doraemon. Chỉ duyệt khi nhận ra nhân vật bằng cặp tai to cộng đuôi gập chóp, và khi có màu thì bằng vằn cam cùng mảng kem.
- Đặt cạnh cả đội (Bò, Vịt, Chó): mèo phải đọc ra 'cam có vằn' từ xa. Nếu lẫn màu với Chó lông vàng cát, gen lại với cam ngả đồng (giữa khoảng #B27B4E, sọc #84552F), độ bão hòa vẫn không vượt mỏ Vịt.
- Nền, đèn, bóng: nền trắng ngà phẳng khoảng #E9E9E1. Đủ 3 đường kẻ mảnh ở đỉnh sọ, cằm và sàn. Đèn mềm từ phải, nửa trái chìm bóng nhẹ, không viền sáng mạnh. Bóng sàn xám đổ sang trái dài khoảng nửa chiều cao, có bóng tiếp xúc đậm dưới chân. Không chữ, số, logo, watermark; nếu có sao Gemini ở góc thì cắt bỏ.
