# Báo cáo review V0.4 · The Alien Trail · 20 tập

- Người review: Tèo (Claude) · 12/12/2026
- Bản được review: commit `0fa5e4778b843b4db32e48c2b26931b269908d99`, `the-alien-trail/index.html` (gọi tắt là "index", số dòng tính theo file tại commit này) và `the-alien-trail/tap-01-wow-signal/kich-ban.md`
- Đối chiếu: [Báo cáo review V0.3 (commit 5c15dcc)](https://github.com/chutieuhamchoi/Nghiencuu/blob/5c15dcc87ae8f6a058acab8d3e62fe63c01c9f0c/the-alien-trail/review/TAT-Review-V0.3-dung-hinh-bf75a09.md); bản V0.3 ở commit bf75a09
- Phạm vi: chỉ review và đề xuất. Không sửa repo, không sửa lời thu.

---

## 0. Kết luận

**Chưa đủ để giao dựng. V0.4 đúng hướng và sạch về cơ học, nhưng còn bốn lỗi bắt buộc chung cho cả sáu tập có cue.**

**Phần đã làm tốt.** Sáu tập 01, 03, 06, 09, 14 và 16 có tổng cộng 220 cue, mỗi tập 34–39 cue.
- Câu neo On đều trích nguyên văn lời thu hiện hành, mỗi câu xuất hiện đúng một lần.
- Câu Exit on luôn trùng câu On của cue kế tiếp.
- A+B+C+D của từng cue khớp khoảng thời gian giữa hai mốc. Tổng từng chương và tổng ghi ở đầu tập đều khớp.
- Tập 01 đã dùng lời thu v0.2.4, với mốc và cue trùng với `kich-ban.md`.
- Đoạn mở của sáu tập đã rút xuống 39–58 từ, câu hỏi trung tâm vào ở khoảng giây 15–20.

**Bốn lỗi bắt buộc còn lại:**

1. **Mốc cue của Tập 03, 06, 09, 14 và 16 tính theo khoảng 139 từ/phút, nhưng mốc chương vẫn là khuôn cố định.**
   - Cue cuối mỗi chương phải gánh phần giờ dư. Ví dụ Tập 16: cue 3.7 có 70 từ trong 72 giây, cue 4.8 có 52 từ trong 67 giây, cue 5.8 có 79 từ trong 83 giây.
   - Phần lớn D trong các cue cuối chương là **khoảng trống do cách tính mốc**, không phải do thiếu hình.
   - Tập 01 không bị lỗi này: tính đều 113 từ/phút, cộng khoảng nghỉ.
2. **Trường Text gần như để trống.** 216/220 cue chỉ ghi câu chung "Keep only the identifiers needed for this cue and the credit". Đội dựng không biết phải gõ chữ gì lên hình.
3. **Nhãn chung chung.** 99 cue ghi "SOURCE CREDIT · label modeled elements ILLUSTRATION / MODEL" mà không nói phần nào là mô phỏng. Các cảnh dữ liệu giả lập hoặc giả thuyết chưa gắn nhãn riêng như MOCK DATA hay HYPOTHESIS.
4. **Cách phân loại A/B/C/D thiếu căn cứ, theo cả hai chiều.**
   - Mọi cảnh giữ hình chỉ được tính B 6 giây, mọi cảnh động chỉ được tính C 9–12 giây, phần còn lại đẩy hết vào D.
   - Văn bản (lời khai, trích đoạn, báo cáo) lại được tính là B, trong khi theo quy tắc phải là A.
   - Tính lại theo quy tắc đã thống nhất: **Tập 16 có A khoảng 282 giây (33,6%), vượt trần 20%**. Chuỗi A liền nhau dài nhất khoảng 75 giây (cue 3.1–3.4) và một khối 67 giây (cue 4.8).

**Mười bốn tập chưa phân bổ hình (Unallocated) là đúng chỉ đạo.** Lời thu hiện chỉ đọc được 2:56–4:59 phút. Mục 2 đề xuất hướng xử lý cho từng tập.

---

## 1. Phương pháp và loại số liệu

- **Cách đọc dữ liệu:** tách `RESEARCH_SCRIPTS` của cả 20 tập bằng script. Kiểm từng câu On và Exit on với lời thu hiện hành, cộng A/B/C/D theo cue, so với mốc cue và mốc chương. Tập 01 đối chiếu thêm `kich-ban.md`.
- **Tốc độ đọc:** tính tốc độ ngầm định giữa hai mốc cue liền nhau bằng số từ chia khoảng thời gian.
- **Ba loại số trong báo cáo:**
  - **Số ghi trong cue:** lấy nguyên A/B/C/D mà V0.4 ghi.
  - **Số tính lại:** phân loại lại theo quy tắc đã thống nhất, dựa trên mô tả hình của cue và mốc hiện có.
    - Cảnh giữ ảnh hoặc đồ thị có thông tin: B cho trọn thời lượng của cue.
    - Cảnh mà văn bản là nội dung chính (lời khai, trích đoạn, báo cáo, tiêu đề bài): A.
    - Cảnh động chỉ mô tả một hành động: giữ đúng số C mà V0.4 ghi, phần còn lại là D.
  - **Số ước tính:** thời lượng tính theo số từ, giả định 113 từ/phút (tốc độ của Tập 01 v0.2.4), cộng khoảng nghỉ.
- **Số đo từ bản dựng:** chưa có. Chưa có bản thu hay bản dựng nào để đo.

---

## 2. Bảng 20 tập

Thời lượng đọc ước tính = số từ ÷ 113 từ/phút + khoảng nghỉ (cộng 18 giây cho các tập không ghi nghỉ). Bản đầy đủ của hai cột cuối nằm ở mục 2b.

| Tập | Số từ | Mục tiêu | Đọc ước tính | Trạng thái hình | A/B/C/D (giây) ghi trong cue → tính lại | Việc cần làm |
|---|---|---|---|---|---|---|
| 01 | 1.549 | 13:58 | 13:58 (đã tính, 113 từ/phút + nghỉ 19 s) | 34 cue V0.4 | 0/117/129/592 → **0/474/129/235** | Ghi chữ và nhãn cụ thể; tách nhịp ch3 và ch4; chia nhỏ 15 cảnh giữ hình >15 s |
| 02 | 349 | 14:00 | 3:23 | Unallocated | — | Hạ mục tiêu |
| 03 | 1.568 | 14:00 | ≈14:10 | 35 cue | 0/113/140/587 → **51/394/140/255** | Tính lại mốc; cue 3.6 (68 s), 5.6 (53 s) |
| 04 | 398 | 14:00 | 3:49 | Unallocated | — | Bổ sung lời |
| 05 | 366 | 14:00 | 3:32 | Unallocated | — | Hạ mục tiêu |
| 06 | 1.544 | 14:00 | ≈13:58 | 37 cue | 0/95/189/556 → **0/333/189/318** | Tính lại mốc; cue 3.6 (58 s), 4.8 (60 s) |
| 07 | 514 | 14:00 | 4:50 | Unallocated | — | Bổ sung lời |
| 08 | 530 | 14:00 | 4:59 | Unallocated | — | Hạ mục tiêu |
| 09 | 1.473 | 14:00 | ≈13:20 | 37 cue | 0/101/178/561 → **29/363/178/270** | Tính lại mốc; cue 4.7 (75 s), 5.7 (65 s), 3.7 (67 s) |
| 10 | 347 | 14:00 | 3:22 | Unallocated | — | Bổ sung lời |
| 11 | 307 | 14:00 | 3:01 | Unallocated | — | Hạ mục tiêu |
| 12 | 512 | 14:00 | 4:49 | Unallocated | — | Bổ sung lời |
| 13 | 439 | 14:00 | 4:11 | Unallocated | — | Bổ sung lời |
| 14 | 1.426 | 14:00 | ≈12:55 | 38 cue | 0/112/167/561 → **66/399/167/208** | Tính lại mốc; cue 4.7 (80 s), 5.7 (69 s), 3.7 (54 s) |
| 15 | 350 | 14:00 | 3:23 | Unallocated | — | Hạ mục tiêu |
| 16 | 1.516 | 14:00 | ≈13:43 | 39 cue | 0/143/151/546 → **282/287/151/120** | **A vượt trần 20%**; tính lại mốc; cue 3.7, 4.8, 5.8 |
| 17 | 464 | 14:00 | 4:24 | Unallocated | — | Bổ sung lời |
| 18 | 298 | 14:00 | 2:56 | Unallocated | — | Hạ mục tiêu |
| 19 | 376 | 14:00 | 3:37 | Unallocated | — | Bổ sung lời |
| 20 | 462 | 14:00 | 4:23 | Unallocated | — | Bổ sung lời |

### 2a. Ghi chú về cột A/B/C/D

- **Số ghi trong cue cộng đúng**, nhưng phương pháp đặt B và C theo hạn mức cố định (B 6 s, C 9–12 s) chứ không theo nội dung hình. Ví dụ Tập 01 cue 2.5 dài 44 giây, mô tả "Compare the sample clock with the half-power beam width on separate rulers", chỉ được ghi B 6 / D 38.
- **B tính lại tăng mạnh nhưng không phải B tốt.** Phần lớn là một ảnh đứng yên quá 15 giây: Tập 01 có 15 cảnh như vậy, Tập 03 có 11, Tập 06 có 9, Tập 09 có 7, Tập 14 có 7, Tập 16 có 5. Các cảnh này cần chia nhịp (mục 5).
- **A tính lại khác 0 ở Tập 03, 09, 14 và 16.**
  - Tập 03: cue 5.3 "papers side by side" (31 s), 6.3, 6.4.
  - Tập 09: cue 5.2 "ISSI review" (29 s).
  - Tập 14: cue 3.5 "Congressional Record passage" (30 s), 5.1, 6.4.
  - **Tập 16: 13 cue với tổng 282 giây**, gồm 1.2, 2.3, 2.4, 3.1–3.4, 3.6, 4.8, 5.1, 5.5, 5.7 và 6.2.
- **Tổng 6 tập (5.038 giây):** ghi trong cue A 0 / B 681 / C 954 / D 3.403; tính lại A 428 / B 2.250 / C 954 / D 1.406.

### 2b. Hướng xử lý cho 14 tập Unallocated

Lời thu hiện có ở các tập này là dàn ý: 5 trong 6 chương chỉ có 45–75 từ.

| Tập | Hướng đề xuất | Lý do ngắn |
|---|---|---|
| 02 | Hạ mục tiêu xuống khoảng 6 phút (≈650 từ) | Tập kỹ thuật dẫn nhập (waterfall, drift, cadence). Tập 03 BLC1 đã đi sâu phần ứng dụng. Chỉ có 2 nguồn |
| 04 | Bổ sung lên ≈1.500 từ, giữ 14 phút | Tư liệu dày: Project Phoenix, Arecibo và Jodrell Bank, kiểm tra chéo hai trạm, vệ tinh. Chương 2 đã có 133 từ |
| 05 | Hạ mục tiêu xuống khoảng 6 phút | Bài khái niệm dựa trên một nguồn chính (Wright et al. 2018); kéo tới 14 phút dễ lặp |
| 07 | Bổ sung lên ≈1.500 từ | G-HAT và WISE có số liệu khảo sát cụ thể. Chương 5 đã có 197 từ |
| 08 | Hạ mục tiêu xuống khoảng 7 phút | Chủ đề suy đoán, chỉ 2 nguồn. Chương 3 có 267 từ có thể làm trục |
| 10 | Bổ sung lên ≈1.500 từ | Có câu chuyện nguồn mạnh: Sagan et al. 1993 dùng tàu Galileo nhìn Trái Đất |
| 11 | Hạ mục tiêu xuống khoảng 5 phút, hoặc gộp làm cầu nối sang 12–14 | Chủ yếu khung so sánh, trùng nội dung với ba tập sau |
| 12 | Bổ sung lên ≈1.500 từ | Có từ kế Galileo và bộ thiết bị của Europa Clipper. Chương 2 đã có 251 từ |
| 13 | Bổ sung lên ≈1.500 từ | Có dữ liệu phosphate 2023 và phổ khối của Cassini. Chương 3 đã có 184 từ |
| 15 | Hạ mục tiêu xuống khoảng 5–6 phút | Thí nghiệm tư duy, gắn nhãn giả định; ít vật chứng |
| 17 | Bổ sung lên ≈1.500 từ | Có hình học GoFast trong báo cáo NASA, đi cặp với Tập 16. Chương 5 đã có 185 từ |
| 18 | Hạ mục tiêu xuống khoảng 5 phút | 298 từ, 2 nguồn; phần lớn là quy trình minh họa |
| 19 | Bổ sung lên ≈1.500 từ | Có tranh cãi phosphine trên Sao Kim (Greaves và Villanueva) làm trục |
| 20 | Bổ sung lên ≈1.500 từ | Tập khép mùa; chương 4 đã có 180 từ; dùng lại Tập 01 |

Các mức số từ là ước tính ở 113 từ/phút. Chốt lại sau khi đọc thử.

---

## 3. Đối chiếu với báo cáo V0.3

### 3a. Các mục review

| Mục V0.3 | Trạng thái | Vị trí trong V0.4 / ghi chú |
|---|---|---|
| Bắt buộc 1: mỗi cue phủ trọn một chương | **Đã xử lý** (6 tập) | 220 cue, neo nguyên văn. Index dòng 53–121 (Tập 01), 152–217 (03), 280–352 (06), 413–486 (09), 611–682 (14), 713–785 (16) |
| Bắt buộc 2: 14 tập thiếu lời thu | **Một phần** | Đã gắn "Picture planning status — Unallocated" (dòng 124, 220, 252, 355, 385, 489, 520, 551, 582, 685, 788, 818, 848, 880). Chưa chọn hướng bổ sung lời hay hạ mục tiêu |
| Bắt buộc 3: Tập 01 có hai bản | **Đã xử lý** | Index Tập 01 dùng lời v0.2.4, 13:58; 34 câu On trùng `kich-ban.md` |
| Bắt buộc 4: đoạn mở quá 30 giây | **Đã xử lý ở 6 tập; chưa xử lý ở 14 tập** | Lời mở của Tập 01, 03, 06, 09, 14, 16 còn 58/47/40/40/43/39 từ, câu hỏi vào ở khoảng giây 15–20. Lời mở 14 tập còn lại vẫn 64–70 từ |
| Bắt buộc 5: fallback giống hệt nhau | **Một phần** | Footage có fallback riêng "STILL FROM OFFICIAL VIDEO" (12 cue), ảnh có "SOURCE IMAGE" (10 cue). Còn lại vẫn là 2 câu mẫu, mỗi câu lặp 99 lần. Fallback FLIR và GoFast chưa ghi khung hình hay timecode |
| Nên sửa: giữ hình để đọc số | **Một phần** | Có B 6 s cho cảnh giữ hình, nhưng Text không ghi giá trị cần hiện. Tập 01 cue 4.2 cho giá trị Méndez lên trước khi lời thu nhắc tới |
| Nên sửa: cảnh A dài | **Không còn ở 6 tập theo cách V0.4 ghi; vẫn còn theo quy tắc** | Tập 16 có A khoảng 282 giây (xem 2a) |
| Nên sửa: nhãn dữ liệu thật và mô phỏng | **Một phần** | Nhãn vẫn chung chung; cảnh giả lập chưa có MOCK DATA hay HYPOTHESIS (Tập 01 cue 5.3, Tập 09 cue 4.5, Tập 14 cue 6.6) |
| Nên sửa: mốc ngược thứ tự ở Tập 01 ch2 | **Đã xử lý** | Phần ghi chú mốc cũ đã bỏ, thay bằng mốc v0.2.4 |
| Tùy chọn: bỏ "C 160 s" | **Đã xử lý** | Thay bằng "Provisional cue totals" có D riêng (dòng 55, 154, 282, 415, 613, 715) |
| Prompt mục 7: số liệu Tập 03 | **Đã xác minh** | Sheikh et al. §4.2: 36/111 và 27/310 mirrored; §4.4.2: bội số 133.33 MHz; Bảng 1: 982.0024 MHz. Lời thu Tập 03 ch3–4 khớp |

### 3b. Ba bộ cue mẫu

**Ví dụ 1 · Tập 01 chương 3** (V0.4 ở 03:20–06:19, cue 3.1–3.6, index dòng 84–90)

| Cue mẫu V0.3 | On/Exit còn trong lời v0.2.4? | Trạng thái V0.4 |
|---|---|---|
| "Imagine a streetlight seen through the edge of a window." | Có | **Dùng**, cue 3.1 |
| "Big Ear had a comparable effect in radio." | Có | **Dùng**, cue 3.2 |
| "Big Ear listened through two feed horns" | Có | **Dùng**, cue 3.3 |
| "The Wow! Signal appeared in only one." | Có | **Gộp** vào cuối 3.3. Không có nhịp chiếu lại một búp có tín hiệu, một búp trống |
| "Either the source switched off within minutes" | **Không còn** (v0.2.4 đã thay câu) | **Thay** bằng 3.4, neo "A fixed source could have changed in brightness, or the signal could have reached the receiver by another path." **Hình lệch ý:** 3.4 vẽ "Run the two possible horn assignments in opposite order", tức ý của câu sau |
| "And because we cannot tell which horn caught it" | Có | **Gộp** vào 3.4 (45 s) |
| "The uncertainty extends in both directions in time." | Có | **Gộp** vào 3.4. Thiếu hai nhịp trước/sau riêng |
| "A later team can look at both directions with a better instrument" | Có | **Gộp** vào 3.5, chỉ giữ hai vùng. Không có nhịp quét qua hai vùng ứng viên |

**Ví dụ 2 · Tập 01 chương 4** (V0.4 ở 06:19–09:30, index dòng 96–97)

| Cue mẫu V0.3 | On/Exit còn trong lời? | Trạng thái V0.4 |
|---|---|---|
| "Ehman placed the channel center at 1420.4556 megahertz." | Có | **Gộp sai nhịp**: cue 4.2 cho vạch Ehman và vạch Méndez lên cùng lúc ("Hold Ehman's frequency beside the revised estimate"), nên giá trị Méndez hiện khoảng 3,7 giây trước khi lời thu nhắc tới |
| "The 2025 archival reanalysis by Abel Méndez and colleagues" | Có | Không có cue riêng |
| Exit "These values come from different reductions" | Có | Cue 4.3 dành cho thông lượng, có ghi "lower limit" trong Picture, nhưng Text chưa ghi số |

**Ví dụ 3 · Tập 16 chương 4** (V0.4 ở 06:10–09:20, index dòng 757–764)

| Cue mẫu V0.3 | On/Exit còn trong lời? | Trạng thái V0.4 |
|---|---|---|
| "Now the clip itself." | Có | **Dùng**, cue 4.1, kèm fallback STILL FROM OFFICIAL VIDEO |
| "Around the edges, the display shows numbers and symbols" | Có | **Dùng**, cue 4.3 (9 s). Nguồn cho số đọc ghi [1, 3, 6], nhưng **báo cáo NASA [3] phân tích GoFast, không phải clip FLIR 2004**. Chưa có nguồn nào giải nghĩa số đọc trên clip FLIR |
| "But each is measured in the camera's own terms" | Có | **Dùng**, cue 4.6. Thiếu chữ "Range unknown" |
| "Fravor wrote that the video shows no infrared plume" | Có | **Dùng một phần**, cue 4.7 ("without adding a plume"). Thiếu nhãn quy nhận xét cho Fravor |

---

## 4. Rà sâu

### 4a. Lỗi tính mốc ở Tập 03, 06, 09, 14 và 16

Tốc độ ngầm định giữa các mốc cue là khoảng 136–147 từ/phút, riêng cue cuối mỗi chương chỉ 26–71 từ/phút. Ví dụ:

| Tập · cue | Số từ / khoảng | Tốc độ ngầm định |
|---|---|---|
| 03 · 3.6 | 51 từ / 68 s | 45 từ/phút |
| 06 · 4.8 | 33 từ / 60 s | 33 từ/phút |
| 09 · 5.7 | 33 từ / 65 s | 30 từ/phút |
| 14 · 5.7 | 30 từ / 69 s | 26 từ/phút |
| 16 · 5.8 | 79 từ / 83 s | 57 từ/phút |

Tốc độ trung bình của các chương là 95–126 từ/phút. Đọc đều thì các mốc cue trôi muộn dần, còn chương có thể dài hơn hoặc ngắn hơn khuôn. Ví dụ Tập 16 chương 5 đọc ở 113 từ/phút sẽ kết thúc lúc khoảng 12:12, không phải 12:30.

### 4b. Tập 01 chương 3: đề xuất cue (113 từ/phút, mốc ước tính)

Thay cue 3.3–3.5 ở index dòng 87–89. Tổng thời lượng không đổi (03:20–06:19).

```
On: “Big Ear listened through two feed horns, aimed at slightly different strips of sky.” (~04:12) | Picture + source: Two adjacent beam strips; a fixed source crosses strip 1, a clock runs ≈3 min, the source crosses strip 2. [B, Effect of Dual-Horn Feed System] | Text: Two feeds · ~3 min apart | Label: ILLUSTRATION · beam geometry from instrument design | Exit on: “The Wow! Signal appeared in only one.” | Fallback: Two strips with a dashed arrow and "~3 min" ruler, SCHEMATIC | A 0 s · B 0 s · C 19 s · D 0 s
On: “The Wow! Signal appeared in only one.” (~04:31) | Picture + source: Replay both crossings: strip 1 lights the six recorded readings; strip 2 stays flat. [B] | Text: ONE FEED ONLY | Label: ILLUSTRATION · readings from printout [B] | Exit on: “A fixed source could have changed in brightness, or the signal could have reached the receiver by another path.” | Fallback: Side-by-side lit/flat lanes | A 0 s · B 0 s · C 4 s · D 0 s
On: “A fixed source could have changed in brightness, or the signal could have reached the receiver by another path.” (~04:34) | Picture + source: Split into two possibilities: left, the source dims before the second crossing; right, a signal path enters the receiver chain without crossing the beams. | Text: Changed brightness? · Another path? | Label: ILLUSTRATION · possibilities, not findings | Exit on: “And because we cannot tell which horn caught it, the record leaves two possible positions.” | Fallback: Two labelled icons revealed in turn | A 0 s · B 0 s · C 10 s · D 0 s
On: “And because we cannot tell which horn caught it, the record leaves two possible positions.” (~04:44) | Picture + source: The single sky strip resolves into two candidate positions. [B; C §V, Table 4] | Text: Two possible positions | Label: Based on Ehman [B]; Méndez et al. 2025 [C] | Exit on: “The uncertainty extends in both directions in time.” | Fallback: Static two-position map, SCHEMATIC | A 0 s · B 0 s · C 8 s · D 0 s
On: “The uncertainty extends in both directions in time.” (~04:52) | Picture + source: One timeline, two replays. On “If the first feed saw the signal, we are missing the crossing that should have come afterward.” the dashed empty crossing appears after the six readings; on “If the second feed saw it, the missing crossing should have come before.” it appears before. | Text: Missing crossing · after / before | Label: ILLUSTRATION | Exit on: “On the paper the six readings themselves look the same in either case.” | Fallback: Two stacked timelines | A 0 s · B 0 s · C 20 s · D 0 s
On: “On the paper the six readings themselves look the same in either case.” (~05:12) | Picture + source: Both replays collapse onto one identical six-bar profile; hold. [B] | Text: Same six readings | Label: PUBLISHED EVIDENCE · Big Ear printout [B] | Exit on: “The identity of the receiving feed would have changed the sky coordinates we assign to that line of data.” | Fallback: Static six bars | A 0 s · B 7 s · C 0 s · D 0 s
On: “The identity of the receiving feed would have changed the sky coordinates we assign to that line of data.” (~05:19) | Picture + source: Sky map; on “We can draw the geometry from the telescope’s design and show two patches rather than a point.” a point dissolves into two patches; hold on the patches. [C Table 4] | Text: Two candidate patches | Label: Redrawn from Méndez et al. 2025, Table 4 | Exit on: “We cannot choose one by making the sketch more detailed.” | Fallback: Static patch map | A 0 s · B 8 s · C 11 s · D 0 s
On: “We cannot choose one by making the sketch more detailed.” (~05:38) | Picture + source: Zoom into both patches; neither resolves into a point. | Text: — | Label: ILLUSTRATION | Exit on: “A later team can look at both directions with a better instrument, but that work begins with two possibilities the original record could not distinguish.” | Fallback: Hold the patch map | A 0 s · B 0 s · C 5 s · D 0 s
On: “A later team can look at both directions with a better instrument, but that work begins with two possibilities the original record could not distinguish.” (~05:44) | Picture + source: A modern pointing marker sweeps across patch 1, then patch 2. | Text: Look both ways | Label: ILLUSTRATION · not a real observation | Exit on: “The shape through one beam is the strongest reason to take the sky seriously.” | Fallback: Two arrows on the static map | A 0 s · B 0 s · C 13 s · D 0 s
```

Hiệu quả so với cue 3.3–3.5 hiện tại (105 giây: C 18 / B 6 / D 81): khoảng 71 giây chuyển từ D sang C, 9 giây từ D sang B. Mỗi chuyển động ứng với một trạng thái hình học mà lời thu đang nói, không có chuyển động trang trí.

### 4c. Tập 01 chương 4: đề xuất cue

Thay cue 4.2–4.3 ở index dòng 96–97.

```
On: “Ehman placed the channel center at 1420.4556 megahertz.” (~06:57) | Picture + source: Frequency axis with the hydrogen reference kept; Ehman marker slides in. [B, Frequency of Observation] | Text: Ehman: 1420.4556 MHz | Label: Based on Ehman [B] | Exit on: “The 2025 archival reanalysis by Abel Méndez and colleagues estimated 1420.726 megahertz, with an uncertainty of 0.005 megahertz.” | Fallback: Static axis with the same marker | A 0 s · B 0 s · C 4 s · D 0 s
On: “The 2025 archival reanalysis by Abel Méndez and colleagues estimated 1420.726 megahertz, with an uncertainty of 0.005 megahertz.” (~07:01) | Picture + source: Second marker with a ±0.005 MHz band enters; hold both values legible for at least 7 s. [C Table 4] | Text: Méndez et al. 2025: 1420.726 ± 0.005 MHz | Label: Redrawn from Méndez et al. 2025, Table 4 | Exit on: “Its peak flux-density estimate was a lower limit of about 256 janskys, with a stated uncertainty of 63.” | Fallback: Same, static | A 0 s · B 7 s · C 3 s · D 0 s
On: “Its peak flux-density estimate was a lower limit of about 256 janskys, with a stated uncertainty of 63.” (~07:11) | Picture + source: Separate panel: a bar at 256 Jy with a ±63 error bar and an open upward arrow showing the true peak may be higher. [C Eq. 4] | Text: Peak flux density ≥ 256 ± 63 Jy · LOWER LIMIT | Label: Redrawn from Méndez et al. 2025, Eq. 4 | Exit on: “These values come from different reductions of the same historical observation.” | Fallback: Static bar with arrow | A 0 s · B 7 s · C 3 s · D 0 s
On: “These values come from different reductions of the same historical observation.” (~07:21) | Picture + source: One printout feeds two labelled reduction paths (2007 / 2025); on “It also narrows the candidate regions without telling us which feed saw the event.” both patches shrink and both remain. [B; C] | Text: Same record · two reductions | Label: ILLUSTRATION | Exit on: “An earlier paper by the same group proposed a natural mechanism: a burst of radiation could briefly amplify emission from a cold hydrogen cloud.” | Fallback: Two-column diagram | A 0 s · B 0 s · C 12 s · D 10 s
```

D 10 giây còn lại là câu "The newer paper draws on other material from the survey archives…". Giữ D cho tới khi chọn được hình tư liệu khảo sát cụ thể.

Cũng nên tách cue 4.5 (dòng 99, 47 s: C 9 / D 38) theo từng câu:
- "A transmitter in space…": cho nguồn phát chạy qua lượt quét còn thiếu, C 6.
- "A terrestrial cause…": đường tín hiệu đi thẳng vào bộ thu, C 10.
- "A stronger account would identify something else…": hai bài kiểm tra (chĩa ăng-ten vào một trong hai vị trí; thử lại phản ứng của bộ thu), C 15.
- "That is the step…": giữ hình, B 9.

Ước tính khoảng 22 giây chuyển từ D sang C, 9 giây từ D sang B.

### 4d. Các khoảng D lớn ở Tập 01

Cue 2.5 (dòng 79, 44 s: B 6 / D 38):

```
On: “The samples were about twelve seconds apart.” (~01:54) | Picture + source: Tick marks every ~12 s accumulate to a 72 s ruler under the six readings. [B] | Text: ~12 s per sample · 6 samples ≈ 72 s | Label: Based on Ehman [B] | Exit on: “There is a second number people sometimes confuse with that one.” | Fallback: Static ruler | A 0 s · B 0 s · C 9 s · D 0 s
On: “There is a second number people sometimes confuse with that one.” (~02:03) | Picture + source: A separate ruler: the beam response curve with its half-power width; tag it TELESCOPE on “That figure describes the telescope, not the signal.” [B] | Text: Beam ≈37 s at half power | Label: Based on Ehman [B] | Exit on: “Ehman's point was that the six readings rise and fall the way a compact source would, if it drifted through a beam of exactly that shape.” | Fallback: Static curve | A 0 s · B 10 s · C 7 s · D 0 s
On: “Ehman's point was that the six readings rise and fall the way a compact source would, if it drifted through a beam of exactly that shape.” (~02:20) | Picture + source: Overlay the six bars on the beam curve as the source drifts. [B, WOWFIT] | Text: — | Label: ILLUSTRATION · fit, readings from printout | Exit on: “Frequency was recorded with a similar compromise.” | Fallback: Static overlay | A 0 s · B 4 s · C 14 s · D 0 s
```

Ước tính khoảng 30 giây chuyển từ D sang C, 14 giây từ D sang B.

Cue 2.6 (dòng 80, 42 s: B 6 / D 36): tách ở "If there had been a repeating pattern…". Ở nhịp này cho hai cấu trúc minh họa (xung lặp nhanh, hai vạch sát nhau) cùng sụp vào một cột 10 kHz, nhãn `ILLUSTRATION · hypothetical structure`, C 16. Ở "The surviving artifact gives us enough to sketch the event…" cho đường vẽ dừng ở mép mẫu và mép kênh, C 6, rồi giữ B 8 kể cả khoảng nghỉ. Ước tính khoảng 22 giây chuyển từ D sang C, 8 giây từ D sang B.

### 4e. Tập 16 chương 4 và các khoảng D lớn

**Chung cho Tập 16:**
- **Lỗi bắt buộc:** A khoảng 282 giây (33,6%), vượt trần 20%. Chuỗi A liền nhau dài nhất: cue 3.1–3.4 khoảng 75 giây (trang lời khai, đoạn trích, độ cao, câu "60 dặm"), cue 4.8 khoảng 67 giây.
- **Cách giảm:** đặt lời khai cạnh hình phiên điều trần trên House.gov (B), đưa các số liệu được kể lại lên trục thời gian hoặc sơ đồ, giới hạn mỗi đoạn trích ≤8 giây.

**Đề xuất cho chương 4** (thay hoặc bổ sung cue 4.3, 4.4, 4.6, 4.7 ở index dòng 759–763):

```
On: “Around the edges, the display shows numbers and symbols from the aircraft's systems.” (~06:40) | Picture + source: Freeze the official FLIR frame; outline the readout zones only, without naming values. [1, 6] | Text: Display readouts · not interpreted here | Label: STILL FROM OFFICIAL VIDEO · U.S. Navy/DoD via NAVAIR | Exit on: “In the next episode, we will see how NASA's study team used readouts like them — the camera's angle, the aircraft's altitude and a measured range — to rebuild the geometry of a different Navy video.” | Fallback: Same still from the official file; frame timecode to be specified | A 0 s · B 9 s · C 0 s · D 0 s
On: “In the next episode, we will see how NASA's study team used readouts like them — the camera's angle, the aircraft's altitude and a measured range — to rebuild the geometry of a different Navy video.” (~06:49) | Picture + source: Official GoFast excerpt at original speed. [3, 6] | Text: GoFast · a separate Navy video | Label: OFFICIAL VIDEO · U.S. Navy/DoD via NAVAIR | Exit on: “Without them, a clip like this gives us something limited.” | Fallback: STILL FROM OFFICIAL VIDEO (GoFast), timecode to be specified | A 0 s · B 0 s · C 12 s · D 9 s
On: “But each is measured in the camera's own terms: angles, pixels and the camera's choice of zoom.” (~07:32) | Picture + source: Generic line-of-sight diagram beside the FLIR still: angle arc and pixel grid; range bar left empty. [3] | Text: Angles · pixels · zoom · Range unknown | Label: ILLUSTRATION · generic geometry, not this event | Exit on: “Fravor wrote that the video shows no infrared plume, no hot exhaust from a normal engine.” | Fallback: Static before/after pair | A 0 s · B 0 s · C 9 s · D 6 s
On: “Fravor wrote that the video shows no infrared plume, no hot exhaust from a normal engine.” (~07:47) | Picture + source: Hold the official FLIR frame unaltered; outline the area behind the target. [1, 4, 6] | Text: Witness reading · to be tested | Label: STILL FROM OFFICIAL VIDEO · U.S. Navy/DoD via NAVAIR | Exit on: “NASA's study group made the general point bluntly.” | Fallback: Same still | A 0 s · B 8 s · C 0 s · D 18 s
```

Ghi chú cho chương 4:
- Cue 4.4 nên ghi rõ "a separate Navy video" để người xem không lẫn GoFast với clip FLIR 2004.
- Cue 4.7 còn D 18 giây (câu "That is his reading of the footage, and it is worth testing…"). Giữ D cho tới khi có khung hình phù hợp.

**Cue 4.8** (dòng 764, 67 s: B 6 / D 61). Lời thu đọc ở 113 từ/phút chỉ dài khoảng 27,5 giây; khoảng 40 giây còn lại là giờ dư do cách tính mốc.
- "NASA's study group made the general point bluntly.": bìa báo cáo NASA [3], B 4.
- "Data on these events, it said, …calibration are often missing.": trích ≤8 giây (A 8), cần ghi số trang của báo cáo NASA; sau đó khung FLIR với các ô hiệu chuẩn để trống, B 6.
- "So the clip is a genuine record, but a narrow one.": giữ khung có nhãn "Genuine · narrow", B 6.
- "What other records would we need?": hiện các làn còn trống (radar, dữ liệu bay, thiết lập cảm biến), nối sang chương 5, C 3.
- Tổng: A 8 / B 16 / C 3. Giờ dư khoảng 40 giây tự mất khi tính lại mốc.

**Cue 3.7** (dòng 753, 72 s: B 6 / D 66). Lời thu khoảng 37 giây.
- "So the case rests on two records…": hai thẻ hồ sơ có ngày, B 7.
- "One is a pilot's account of what he saw.": làm nổi bên lời khai, dùng hình phiên điều trần, B 5.
- "The other is a sensor recording from a later flight.": clip FLIR chạy, C 5.
- "Neither can confirm the details of the other.": đường nối giữa hai hồ sơ đứt, B 4.
- "The clip cannot show us the object Fravor describes at the moment he describes it…": hai khung thời gian không chồng nhau (C 8), ô "range" trên clip để trống (B 7).
- Tổng: B 23 / C 13. Khoảng 35 giây giờ dư mất khi tính lại mốc.

**Cue 5.8** (dòng 775, 83 s: B 6 / D 77). Lời thu khoảng 42 giây.
- "Until records like that are public…": khung FLIR và trang lời khai cạnh nhau, B 7.
- "A trained pilot reported a striking encounter, under oath.": hình phiên điều trần kèm "Sworn testimony · July 26, 2023", B 5.
- "A later flight recorded an infrared clip that the Pentagon has authenticated…": clip FLIR chạy, C 9.
- "Neither record, on its own, establishes how far away the object was, how fast it moved, or what it was.": khung đứng có ba ô trống "Range — · Speed — · Identity —", B 11.
- "That is not a dismissal…" và "It is a description of what it would take to go further.": quay lại các làn đa cảm biến với làn radar trống, B 5 / C 5.
- Tổng: B 28 / C 14. Khoảng 35 giây giờ dư mất khi tính lại mốc.

---

## 5. Danh sách sửa

### Bắt buộc trước khi dựng

| # | Tập / vị trí | Việc cần sửa |
|---|---|---|
| B1 | 03, 06, 09, 14, 16 · toàn bộ cue | Tính lại mốc cue từ số từ ở một tốc độ thống nhất (113 từ/phút như Tập 01, hoặc tốc độ đọc thử), cộng khoảng nghỉ; suy mốc chương từ đó. Cập nhật "Provisional cue totals" và chapters |
| B2 | 6 tập · trường Text (216 cue) | Ghi đúng chữ hiện trên hình cho từng cue (giá trị, đơn vị, nhãn trục), hoặc "—" nếu không có chữ. Mẫu ở 4b–4e |
| B3 | 6 tập · trường Label (99 cue) | Ghi cụ thể phần nào là mô phỏng, phần nào là dữ liệu. Thêm `MOCK DATA` cho Tập 01 cue 5.3 (dòng 107), `HYPOTHESIS · ILLUSTRATION` cho Tập 09 cue 4.5, `HYPOTHETICAL` cho Tập 14 cue 6.6 |
| B4 | 6 tập · A/B/C/D | Phân loại theo nội dung hình: văn bản là nội dung chính thì tính A; cảnh giữ ảnh có thông tin tính B cho trọn thời lượng; chỉ phần thiếu mô tả mới để D |
| B5 | 16 · A ≈ 33,6% | Đưa A về ≤20% theo 4e; không đoạn trích nào giữ quá 8 giây |
| B6 | 01 · cue 3.3–3.5 (dòng 87–89) | Thay bằng 9 cue ở 4b. Cue 3.4 hiện vẽ hình lệch với câu neo |
| B7 | 01 · cue 4.2–4.3 (dòng 96–97) | Thay bằng 4 cue ở 4c: vạch Ehman và vạch Méndez vào theo đúng câu; thẻ thông lượng ghi rõ "LOWER LIMIT" |
| B8 | 16 · cue 4.3 (dòng 759) | Không gán nghĩa cho số đọc trên clip FLIR khi chưa có nguồn mô tả: báo cáo NASA [3] nói về GoFast. Chỉ khoanh vùng số đọc |
| B9 | 16 · FLIR và GoFast fallback | Ghi tên tệp NAVAIR và timecode của khung tĩnh cho từng cue dùng STILL FROM OFFICIAL VIDEO |
| B10 | 14 tập Unallocated | Ông chủ chọn hướng theo bảng 2b trước khi phân bổ hình |

### Nên sửa

| # | Tập / vị trí | Việc cần sửa |
|---|---|---|
| N1 | 6 tập · cảnh giữ hình >15 s (tổng 54 cảnh) | Chia nhịp theo câu như mẫu ở 4d. Ưu tiên: Tập 03 cue 3.6 (68 s), 5.6 (53 s); Tập 06 cue 3.6 (58 s); Tập 09 cue 4.7 (75 s), 5.7 (65 s); Tập 14 cue 4.7 (80 s), 5.7 (69 s), 3.7 (54 s) |
| N2 | 01 · cue 4.5 (dòng 99), 2.5–2.6 (dòng 79–80) | Tách theo đề xuất ở 4c và 4d |
| N3 | 16 · cue 3.7, 4.8, 5.8 | Tách theo đề xuất ở 4e (sau khi làm B1) |
| N4 | 16 · cue 4.4, 6.6 | Thêm chữ "GoFast · a separate Navy video" để không lẫn với clip FLIR |
| N5 | 16 · cue 4.8 | Ghi số trang báo cáo NASA cho câu trích về hiệu chuẩn |
| N6 | 6 tập · fallback dạng câu mẫu | Ghi rõ hình thay thế cụ thể cho cue nào cần |

---

## 6. Chưa xác minh

- **Quyền sử dụng tư liệu:**
  - Bản quét lưu trữ Big Ear và chữ viết tay của Ehman.
  - Hình trong Sheikh et al. 2021 và Smith et al. 2021 (Nature Astronomy).
  - Hình của Boyajian, Bodman và Montet; ảnh ESO eso1737d.
  - Ảnh NASA và JPL (PIA26368, SVS 31352).
  - Footage NAVAIR và DoD; hình phiên điều trần trên House.gov.
- **Timecode khung tĩnh** của FLIR và GoFast chưa có.
- **Số trang báo cáo NASA UAP** cho câu trích ở Tập 16 cue 4.8 và 5.7.
- **Thời lượng thực:** mọi mốc trong báo cáo là ước tính ở 113 từ/phút. Chưa có bản đọc thử hay bản dựng để đo.
- **Số liệu nguồn:** chỉ xác minh lại được Tập 01 (Méndez et al. 2025) và Tập 03 (Sheikh et al. 2021). Bốn tập 06, 09, 14 và 16 chưa đối chiếu số liệu với nguồn.
