# TAT · Review V0.8 · Chốt phương án cue hình và âm thanh của Tí

- **Pin:** `6f080793b867e9c3d3ed196d671692a1ae4d1767`
- **Báo cáo gốc:** [TAT-Review-V0.7](https://github.com/chutieuhamchoi/Nghiencuu/blob/a1aa64ced4a1e9f1d5003845f74ef78dd1c1ab00/the-alien-trail/review/TAT-Review-V0.7-6f08079-cue-hinh-am-thanh.md)
- **Người rà:** Tèo · 13/12/2026
- **Phạm vi:** chỉ trao đổi. Chưa sửa repo, tiêu đề, trạng thái hay hồ sơ bàn giao.

Mọi tỷ lệ nhạc trong file này được tính lại bằng cách mô phỏng thay đổi trên lưới 0,1 s và lấy hợp các khoảng có nhạc, nên mỗi giây chỉ đếm một lần.

## Bảng chốt

| Điểm | Đồng ý / Cần chỉnh | Cue hoặc câu neo | Bản sửa cụ thể |
|---|---|---|---|
| 1a. Bỏ khung chung 45–60%, dùng A 42–52 / B 50–58 / C 50–58 | **Đồng ý** | Header Music plan | `**Music plan · Season 1** — N s scored / total (x%; type A/B/C, band …). Dry protection takes precedence over the band.` |
| 1b. T11 chuyển C → B | **Đồng ý, cần chỉnh** | T11 6.2 là chọn bất định trước, tức phương pháp. Chỉ 6.1 "Suppose each mission finds…" là giả định | Loại B có trần 58%, mà T11 đang **59,3%** (319,5/539 s). B07 ch2 (00:33–02:13) cho ra trước câu "Decide those controls before the spacecraft goes…" với fade 2 s, kết thúc khoảng 02:05, để câu chốt khô. Bớt khoảng 8 s, còn **khoảng 57,8%**. B05 vẫn giữ ở 6.1–6.1-s2. |
| 1c. T19 chuyển C → B | **Đồng ý** | T19 2.1 "Start with the smallest statement the evidence supports." là khung phương pháp, không phải giả định. 5.4 là hai hồ sơ Tic Tac thật | Giữ 54,7%. Hệ quả: **2.1–2.1-s2 đổi B05 sang B01**. B05 chỉ còn ở 3.1 "Imagine an analyst…" và recall 3.1-s2 phải khô 4 s. |
| 2a. T03 giữ 46,4% | **Đồng ý** | — | Không đổi. |
| 2b. T06 | **Đồng ý** | 4.4 "An opaque object — a solid panel, a planet, a giant structure — block…" → ra trước "That is what the filters showed." | `**Audio:** B02 (BGM-INV-003, loop 1:19) · in on “An opaque object — a solid panel” · −22 dB under voice · out 1 s fade before “That is what the filters showed.” · ~07:10–07:46`. Cue 3.4 B05 vào trễ 4 s. Kết quả **443,6/838 s = 52,9%**, khớp Tí. |
| 2c. T16 2.3, 2.4 | **Đồng ý** | 2.3 và 2.4 đã khô 4 s mỗi cue | Nới thêm 3 s, khô 00:54–01:01 và 01:24–01:31, che đủ 7 s trích văn bản. |
| 2d. T16, tám T02 | **Đồng ý** | 07:14.8, 07:42.8, 07:59.8, 08:08.8, 11:22.8, 11:35.8, 12:58.8, 13:17.8 | Bỏ. Bed tắt bằng fade 1 s. |
| 2e. T16, T02 ở 06:49.8 | **Đồng ý, cần chỉnh cách ghi** | Kịch bản **đã có sẵn** T02 06:49.8–06:51.0, không cần "thêm". Đây là lần đầu GoFast xuất hiện nên hợp quy tắc 1. Em rút lại mục H4 với cue này. | Ghi rõ: `T02 · single sting from silence · −20 dB · no bed before`. |
| 2f. T16 GoFast 4.4 | **Đồng ý, nhưng phải sửa số giây** | Cue 4.4 dài 25 s (06:51–07:16). Hình phát 12 s nguyên tốc (stream 00:11–00:23) rồi giữ khung tối đa 5 s. Kịch bản lại ghi `B 7 s · C 18 s` và "source panel 7 s first", tự mâu thuẫn. | `Source audio: muted (cockpit audio not used)` · NO MUSIC 06:51–07:03. Sửa số giây thành **A 0 · B 17 · C 8 · Replacement seconds: 17 s**. B03 vào ở 07:03, dưới khung giữ không có tiếng. |
| 2g. T16 GoFast 6.6 | **Đồng ý, nhưng phải sửa số giây** | Cue 6.6 dài 11 s (13:19–13:30). Hình phát 8 s (stream 00:14–00:22) và giữ khung bằng chứng cuối 3 s. Kịch bản ghi `B 7 · C 4`, mâu thuẫn với chỉ dẫn giữ khung bằng chứng. | Muted, NO MUSIC suốt 13:19–13:30 (bỏ B04 13:23–13:27). Sửa thành **A 0 · B 11 · C 0 · Replacement seconds: 11 s**. |
| 2h. T16 tổng | **Đồng ý** | — | Hợp các khoảng có nhạc ra **359,7/810 s = 44,4%**. Tí ghi 44,3%; lệch khoảng 1 s do làm tròn đuôi fade. Chốt "khoảng 44%", số cuối tính lại sau khi sửa. |
| 3a. T08 5.1 giữ B05 | **Đồng ý** (em rút lỗi D2 của V0.7) | “Suppose a real team saw a candidate absorption band.” | B05 giữ. Recall 5.1-s2 khô 4 s. |
| 3b. T12 3.1 giữ B05 | **Đồng ý** | “Try two versions of the ocean in a drawing.” | Recall 3.1-s2 Kivelson Fig. 4 khô 4 s. **Riêng 5.3–5.3-s2** (“Here is a useful comparison for the two instruments.”) không phải giả định, nên **đổi B05 sang B07**. |
| 3c. T15 3.2 giữ B05 | **Đồng ý, cần chỉnh thêm** | “Imagine two histories…” | T15 là loại C nhưng B05 đang chiếm **74,7%** (183/245 s), vượt trần 50%. Đổi sang B07 ở **3.2-s2** (“The difference concerns what environments endured…”, 03:30–03:56) và **4.1–4.1-s2** (“A second example would make it harder…”, 04:54–05:35). B05 còn khoảng 116 s, tức **khoảng 47%**. Giữ B05 ở 2.1–2.2-s2 và 3.2. |
| 3d. T19 3.1 giữ B05 | **Đồng ý** | “Imagine an analyst can reproduce a plot from the same file.” | Như 1c. |
| 3e. T20 | **Đồng ý, cần chỉnh thêm** | B01 cho 4.4, B04 cho 5.1–5.1-s2 | Sau sửa của Tí, B05 vẫn chiếm **61%** (233/382 s), vượt trần. Đổi thêm **4.3–4.3-s2** (“Frequency needs the same care.”, 07:42–08:30) sang B01, để cả chương 4 dùng B01. B05 chỉ còn ở chương 2–3 (thao tác MOCK DATA): **185,6 s, khoảng 48,6%**. B04 ở 5.1 lấy **đoạn đầu file** (0:00–0:42); B04 chương 6 giữ đuôi back-timed, tránh nghe trùng đoạn. Các recall bản in Big Ear (2.2, 3.3, 3.4-s2, 4.4, 5.1) đã có 4 s khô sẵn trong kịch bản, đạt. |
| 3f. Các chỗ B05 khác Tí chưa nhắc | **Cần chốt** | T02 4.5, 6.7; T09 4.6; T13 3.3; T05 3.2–3.3-s2, 4.1-s2; T07 3.1–3.2-s2; T10 3.3–4.1-s2; T04 3.1-s2, 3.2-s2 | Các cue này không có “Suppose / Imagine / Try” và không mang nhãn MOCK, nên đổi sang bed giai đoạn như V0.7. **T17 6.1-s2: em rút lỗi**, vì cue này tiếp nối “Suppose a second calibrated camera…”. Giữ B05 nhưng recall khô 4 s. |
| 4a. D6, tổng sáu tập | **Đồng ý** | T04 23 · T05 25 · T07 51 · T10 51 · T19 54 = 204 s chuyển B sang C | Tổng cũ B 514 / C 3547 / tổng 4061. Mới **0 / 310 / 3751 / 0 = 4061 s**, khớp. Nhãn phải đổi theo: T08 1.1 `PUBLISHED EVIDENCE · NASA/ESA/CSA/STScI` (credit chính xác: chưa xác minh); T10 3.1 `PUBLISHED EVIDENCE · Sheikh et al. 2025 Fig. 1 (4 s) → ILLUSTRATION`; T19 5.4 `PUBLISHED EVIDENCE · Fravor, U.S. House written statement p. 2 (4 s) → ILLUSTRATION`. |
| 4b. Hệ quả của D6 | **Cần thêm** | — | Sau khi chuyển, các khoảng hơn 90 s không có B ở T04, T05, T07, T10, T19 dài hơn (H2). Phải thêm recall 4 s, rồi đo lại. |
| 4c. T06 4.6 | Locator | “That is what the filters showed.” | **Boyajian et al. 2018, ApJL 853 L8, Fig. 7**: dip Elsie ở B, r′, i′, B/i′ = 1,94 ± 0,06, r′/i′ = 1,31 ± 0,04. Cue 4.7: **Bodman et al. 2019 Fig. 7** (tỷ số độ sâu theo cỡ hạt), số liệu ở Table 1. |
| 4d. T06 5.5 | Locator, **sai nội dung hình** | “The color data from 2017 help here too.” | Lời đọc nói về màu của độ mờ giữa các dip năm 2017 (Bodman), **không có UV**. Bỏ chữ "Optical · ultraviolet". Hình: **Bodman et al. 2019 Fig. 6** (tỷ số độ sâu tổng so với nền mờ dần) hoặc Table 1, cột secular. Text `2017 · COLORED DIMMING BETWEEN DIPS`. GALEX (Davenport et al. 2018, Fig. 3–4) là dữ liệu 2011–2012, không dùng ở câu này. |
| 4e. T04 EQ Pegasi | Locator | 4.1–4.1-s2 | Không có hình hay đồ thị công bố nào của sự kiện. Nguồn là bài kể của Shostak trên NBC [5] (chữ). Recall phải là thẻ chữ có credit, đếm là **A**, không phải B. Trang Project Phoenix [4]: ghi đúng mục mô tả trạm. Mọi hình trạm: chưa xác minh. |
| 4f. T14 WATSON | Locator | 2.3, 2.4, 4.1, 6.1 | **PIA26368 · WATSON (SHERLOC) · 18/7/2024, sol 1212 · NASA/JPL-Caltech/MSSS**. Thước tỷ lệ trên ảnh: chưa xác minh. |
| 4g. T14 khoáng vật | Locator | 4.3, 5.3, 6.2 | Hurowitz et al. 2025 (Nature): số hình bản đồ PIXL vivianite/greigite **chưa xác minh**, PDF không mở được. |
| 4h. T09 quỹ đạo | Locator | 5.7 “Observed arc only” (cũng dùng được cho 2.2–2.3) | **Micheli et al. 2018, Fig. 2**: phần dư RA/Dec, bên trái chỉ có hấp dẫn, bên phải thêm gia tốc A1·r⁻² (bản ESA/Hubble heic1813a). Sơ đồ đường bay: chưa xác minh. |
| 4i. T16 2.6 | Locator | “There is also a gap in what was released.” | **DVIDS 955825 · stream 00:12 (khung IR)** cùng **Fravor written statement p. 2** (băng radar). Gắn `STREAM ONLY · CHECK MASTER`. |
| 5. Pilot và thứ tự sửa | **Đồng ý** | T20 → T16 → T06 → T04/T15 → các tập còn lại | Thêm **T11** vào nhóm đầu (vượt trần B), cùng T15 (vượt trần B05). |
| 6. Mẫu recall | **Đồng ý** | Mọi recall | `Audio: NO MUSIC for the full 4 s recall. Resume with 1 s fade only if the next shot keeps the same bed; otherwise enter the next bed on the next cue anchor. No T02 for recalls.` |

## Lỗi chặn dựng (đã chốt)

| Mã | Nội dung | Cue |
|---|---|---|
| D1 | Tắt tiếng gốc GoFast, khô dưới đoạn trích | T16 2.3, 2.4, 4.4, 6.6 |
| D1b | Sửa số giây GoFast | T16 4.4 thành B 17 / C 8; 6.6 thành B 11 / C 0 |
| D2 | Thu hẹp còn: B05 dưới dữ liệu thật hoặc câu kết | T09 4.6; T12 5.3–5.3-s2; T15 3.2-s2, 4.1–4.1-s2; T20 4.3–5.1-s2 |
| D3 | B05 ngoài cảnh giả định | T02 4.5, 6.7; T04 3.1-s2, 3.2-s2; T05 3.2–3.3-s2, 4.1-s2; T07 3.1–3.2-s2; T10 3.3–4.1-s2; T13 3.3; T19 2.1–2.1-s2 |
| D4 | Recall khô 4 s theo mẫu mới | Toàn mùa |
| D5 | Lần đầu lộ bằng chứng khô 4 s | T04 2.2-s2; T11 2.2-s2; T13 2.2; T17 3.1-s2; T18 2.2-s2 |
| D6 | Chuyển 204 s từ B sang C, sửa nhãn 3 cue còn giữ B | Như 4a |
| D7 | Locator | Như 4c–4i. T06 5.5 phải sửa nội dung hình |
| D8 | T06 thêm B02 | Như 2b |
| D9 (mới) | Vượt trần | T11 (trần B), T15 và T20 (trần B05) |

## Lỗi chặn bàn giao

H1–H10 giữ như V0.7, với các chỉnh sau:

- **H4:** bỏ T16 06:49.8 khỏi danh sách.
- **H2:** đo lại sau D6.
- **H10:** header cập nhật T06 52,9%; T11 khoảng 57,8%; T16 khoảng 44%.

## Chỉ kết luận được sau khi nghe bản trộn

1. B05 so với B01, B07 khi đổi màu ở T15, T19, T20.
2. Bed −20 dB có che lời ở T16 chương 3 không.
3. T02 bắt đầu từ im lặng ở T16 06:49.8 có quá gắt không.
4. Hai đoạn B04 trong T20 có nghe trùng không.
5. Đuôi B04 back-timed rơi đúng câu kết (T06, T14, T16, T20).
6. Mối nối E01, tiếng lạo xạo B06, nốt D lặp đầu M01.

## Đề xuất thống nhất để trình ông chủ duyệt

1. Ba loại tỷ lệ A/B/C, trần B05 50% ở loại C. T11 và T19 chuyển sang B.
2. T03 giữ; T06 lên 52,9%; T16 khoảng 44% với GoFast tắt tiếng.
3. Ranh giới B05 theo câu neo “Suppose / Imagine / Try” hoặc nhãn MOCK, không phải theo cả chương.
4. Cách xử lý D6 và tổng 0/310/3751/0.
5. Mẫu recall mới.
6. Thứ tự sửa: T20 pilot, rồi T16, T06, T11, T15, T04, sau đó các tập còn lại.
