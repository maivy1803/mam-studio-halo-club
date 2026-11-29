# Storyboard Rau_cau

## v2 — nhân vật 3D trong bếp thật (2026-11-17, chờ duyệt)

> Nguồn: `01_kich_ban/1.2_phan_canh_shotlist.md` **bản v5** (đã khóa 2026-11-17; #1 cập nhật theo các chỉnh sửa người dùng làm trên storyboard này) và `1.3_thoai_va_nhip.md` (không đổi).
> Bảng: [bang_v2/storyboard_trang_01.png](bang_v2/storyboard_trang_01.png), [bang_v2/storyboard_trang_02.png](bang_v2/storyboard_trang_02.png). Khung đỏ nét đứt là vùng crop 9:16. Ảnh: `flow_v2_bep_that/SB_S01…S10.jpg`. Danh sách: `manifest_v2.json`.

### Phong cách và lựa chọn của người dùng

- **Bối cảnh như ảnh chụp thật**, giống ảnh bếp tham chiếu ban đầu; **Bò và Vịt là nhân vật 3D**. Người dùng duyệt qua ảnh thử `flow_v2_bep_that/TEST_S02_bep_that.jpg`.
- S01–S02 Vịt **đứng trên ghế đẩu** sau bàn (bàn quầy 0.95 m). Từ S03 Bò và Vịt **ngồi đối diện qua bàn**.
- Chiều cao tạm cho hình nộm: Bò ~1.7 m, Vịt ~0.9 m (chờ #2 khóa).
- Ảnh Bò Bía: `02_nhan_vat/2.1_Bo_bia/tham_chieu/bo_bia_turnaround_ref_01.jpg`. Vịt Lộn: 2 sheet đã khóa ở 2.2. S07 dùng thêm ảnh biểu cảm người dùng gửi: `refs/REF_BO_BIEUCAM_S07_nguoi_dung.png`.
- Đạo cụ: khối rau câu ra khuôn từ S02, 4 đĩa rau câu nhỏ quanh khay, 4 cục nhỏ cạnh nồi.

### Panel (theo 1.2 v5)

| Panel | Frame | Khung | Hành động | Thoại | Ảnh |
|---|---|---|---|---|---|
| S01 | f1–51 | Trung cảnh, chính diện hai nhân vật | Bò đi vòng ra sau lưng Vịt đang làm rau câu | L01–L02 Bò | [SB_S01](flow_v2_bep_that/SB_S01.jpg) |
| S02 | f52–86 | Hai nhân vật, ngang vai | Vịt nhấc khuôn, rau câu ra đĩa | L03 Vịt | [SB_S02](flow_v2_bep_that/SB_S02.jpg) |
| S03 | f87–109 | Cận Bò | Bò hỏi, nửa trêu | L04 Bò | [SB_S03](flow_v2_bep_that/SB_S03.jpg) |
| S04 | f110–169 | Cận Vịt | Vịt cười, giải thích tự tin | L05–L07 Vịt | [SB_S04](flow_v2_bep_that/SB_S04.jpg) |
| S05 | f170–206 | Cận Bò | Bò nghe, nheo mắt nghi ngờ | L08 Vịt (ngoài khung) | [SB_S05](flow_v2_bep_that/SB_S05.jpg) |
| S06 | f207–230 | Cận Vịt | Vịt nói tiếp, thản nhiên | L09 Vịt | [SB_S06](flow_v2_bep_that/SB_S06.jpg) |
| S07 | f231–260 | Cận Bò | Bò bóc mẽ, mắt tròn mở to, sững sờ | L10 Bò | [SB_S07](flow_v2_bep_that/SB_S07.jpg) |
| S08 | f261–286 | Cận Vịt, cúi | Vịt lấy cánh che mỏ vì đang nhai | L11 Vịt | [SB_S08](flow_v2_bep_that/SB_S08.jpg) |
| S09 | f287–331 | Qua vai Vịt | Bò mắt lờ đờ, gật gù | — | [SB_S09](flow_v2_bep_that/SB_S09.jpg) |
| S10 | f332–395 | Cận Bò, cúi | Bò im lặng, rồi mỉm cười | L12 Bò → L13 Vịt (ngoài khung) | [SB_S10](flow_v2_bep_that/SB_S10.jpg) |

### Chỗ ảnh Flow lệch so với blockout (nguồn đúng về vị trí là file `.blend`)

- S02: 2 bát trắng trống thay cho đĩa rau câu nhỏ.
- S06: Vịt ngồi ghế tựa thay cho ghế đẩu.
- S09: "gật gù" là động tác; ảnh tĩnh chỉ thể hiện mắt lờ đờ.
- Bản cũ của S06–S09 (trước khi người dùng sửa) ở `flow_v2_bep_that/cu_truoc_sua_S06-S09/`. Lần đầu S08 bị Flow vẽ mất tóc Vịt, đã vẽ lại.

### File

- `storyboard_rau_cau.blend`: bản sao set 3.1 + `COL_STORYBOARD` (hình nộm đứng/ngồi, 10 camera `CAM_SB_S01…S10`) + text `SB_PANELS` (vị trí, camera từng panel). Đây là camera storyboard, **chưa phải camera chính thức 3.3**.
- `blockout/`: 10 khung blockout (S01 và S09 đã đổi camera theo v5). `refs/`: ảnh ghép cho Flow (tối đa 2 ảnh tham chiếu mỗi lượt; `REF_BEPTHAT_*` = ảnh bếp thật + nhân vật).
- Flow: project `d84a10e6-f694-43ca-888e-a977a12ff759`, `gen_i2i` nano2, **0 credit**.

---

## v1 — bối cảnh hoạt hình (2026-11-16, đã thay bằng v2, chỉ để đối chiếu)

- Theo 1.2 **v4** (cũ). Bảng: [bang/storyboard_trang_01.png](bang/storyboard_trang_01.png), `_02.png`. Ảnh: `flow/SB_S01…S10.jpg`. Danh sách: `manifest.json`.
- Khác v2: bối cảnh hoạt hình; S01 máy đi theo Bò từ phía sau; S06 "nghiêm túc hơn"; S08 có "ngượng"; S09 qua vai Bò; chưa có đĩa rau câu thêm.
