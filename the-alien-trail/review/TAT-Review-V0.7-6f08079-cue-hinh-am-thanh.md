# TAT · Review V0.7 · Cue hình và âm thanh · 20 tập dài

- **Pin:** `6f080793b867e9c3d3ed196d671692a1ae4d1767` (nhánh `edit/tat-v0.5.1`)
- **Chuẩn:** QUY-TRINH v1.1 §1.1, TAT-Music-Brief-S1 v1.0, 10 nguyên tắc bàn giao, chuẩn hình đã chốt (vòng V0.6)
- **Người rà:** Tèo · 12/12/2026
- **Phạm vi:** chỉ phản biện. Không sửa kịch bản, tiêu đề, trạng thái hay hồ sơ bàn giao. Không rà Short AI.

## 0. Cách đo

- Em tách toàn bộ dòng `**Audio:**` (582 dòng) và Cue (640 cue) ở pin trên.
- **% nhạc** tính trên lưới 0,1 s và lấy hợp các đoạn, nên mỗi giây chỉ đếm một lần. Đã gồm bed, motif M01, T02 drop, T01 turn và đuôi fade. Không tính E01 thử.
- Kết quả khớp số Tí ghi ở header cả 20 tập, lệch nhiều nhất 0,1 điểm (T01 51,3 so với 51,4; T15 53,2 so với 53,3). **Số tỷ lệ trên kịch bản là đúng.**
- Đã kiểm:
  - 12 file mp3 được trỏ tới đều có trong `nhac-nen/mp3`.
  - Mức nhạc chỉ có −20 dB (290 dòng) và −22 dB (36 dòng), nằm trong khoảng 18–22 dB.
  - Mọi câu neo On/Exit của cue đều có trong lời đọc.
  - Tổng A/B/C/D khớp header.
- **Đo được trên kịch bản:** % nhạc, vị trí khô, mã, file, mức, neo, bed nằm dưới cue nào.
- **Chỉ xét được khi nghe mix:**
  - B05 có tách được khỏi B01 không;
  - bed −20 dB có che lời ở đoạn đọc nhanh của T16 không;
  - nhịp ducking có bị "bơm" khi T02 dày không;
  - đuôi B04 back-timed có rơi đúng câu kết không;
  - mối nối E01, tiếng lạo xạo B06, các nốt D đầu M01.

Mục 4 tách riêng các điểm này.

## 1. Tỷ lệ nhạc: một khung mùa, ba mức theo loại tập

**Đề xuất:** khung mùa vẫn là **45–60%**, nhưng bỏ mục tiêu dựng chung 55%. Thay bằng mục tiêu theo loại tập. Bảo vệ đoạn khô luôn được ưu tiên trước con số.

| Loại | Tập | Dải | Mục tiêu dựng | Lý do, dẫn chứng trong kịch bản |
|---|---|---|---|---|
| **A · Đọc hồ sơ gốc** (bản in, lời khai, video chính thức, ảnh rover) | 01, 03, 09, 14, 16 | 42–52% | ~47% | Người xem phải đọc tận mắt: dải 133,33 MHz và đồng hồ ~2 MHz ở T03 4.5–4.6; lời khai Fravor ở T16 ch3 (3:04–6:04); ảnh Cheyava Falls ở T14. Nhạc ở đây đẩy nhịp đúng lúc cần dừng. |
| **B · Giải thích phép đo, phương pháp** | 02, 04, 05, 06, 07, 10, 12, 13, 17, 18 | 50–58% | ~54% | Phần lớn là hình C (sơ đồ) kéo dài 25–35 s. Bed giữ nhịp, còn bằng chứng gốc xuất hiện theo nhịp nhắc lại 4 s. |
| **C · Giả định, dữ liệu giả lập** | 08, 11, 15, 19, 20 | 50–58% | ~54% | Có cảnh HYPOTHETICAL / MOCK DATA. Thêm giới hạn: **B05 ≤ 50% tổng nhạc của tập, và không bao giờ nằm dưới cảnh nhắc lại bằng chứng thật hay dưới câu kết luận.** |

- Trung bình mùa (theo trọng số thời lượng) hiện là **52,6%**. Sau các sửa ở mục 3, em ước còn khoảng 52%. Không cần thêm nhạc để kéo số lên.
- T11 đang ở **59,3%**, sát trần. Không thêm nhạc vào T11.
- Dòng header nên sửa thành:

> `**Music plan · Season 1** — N s scored / total (x%; type A/B/C band …). Dry protection takes precedence over the coverage band.`

## 2. Quyết định cho T03, T06, T16

### T03: **GIỮ 46,4%** (loại A)

Bốn đoạn khô dài đều đang làm đúng việc:

| Đoạn khô | Nội dung đoạn đó |
|---|---|
| **02:08–03:17** (69 s) | 2.5 vệt trôi chéo, 2.6 "Candidate flagged", 2.7 BLC1 PUBLISHED EVIDENCE. Lần đầu người xem thấy ứng viên. |
| **05:00–06:04** (64 s) | 3.5–3.8: so dạng vệt với bản ghi lân cận và độ bất định của Parkes. Đoạn chuyển ý, cần nghe rõ. |
| **07:47–09:37** (110 s) | 4.5 "multiples of 133.33 MHz", 4.6 clock ~2 MHz, 4.7 "Compare the original line…". Đây là phép đo lõi, có câu "Compare" mời người xem nhìn. |
| **09:40–10:47** (67 s) | 5.1 "Mechanism supported · device unresolved". Kết luận phải đọc khô để không nghe như phán quyết bằng nhạc. |

Không thêm hay bớt nhạc. T02 dùng 7 lần (1,0 lần vào nhạc mỗi phút), vẫn ổn.

### T06: **CHỈNH lên khoảng 53,0%** (loại B)

Vấn đề: từ **05:23 đến 09:14** gần như khô liền (48 s, rồi T01 3 s, rồi cả chương "Follow the colors" 180 s khô). Tức là gần 3 phút 50 giây không có nhạc, trong đó có 37 s là hình minh họa mô hình, không phải bằng chứng.

Sửa:

1. **Thêm B02** (BGM-INV-003, `mp3/BGM-INV-003_tat-measure_loop.mp3`).
   - Vào ở câu "An opaque object — a solid panel, a planet, a giant structure — block…" (cue 4.4, ~07:10). Ra bằng fade 1 s, kết thúc ngay trước "That is what the filters showed." (cue 4.6, ~07:46).
   - Mức **−22 dB** dưới lời. Cộng **+36 s**.
   - Không cần T02 ở 07:46, vì bed tắt, rồi 4.6 lộ bảng độ sâu theo kính lọc trong khoảng khô ≥4 s.
2. **Cue 3.4 (~04:30):** B05 vào trễ 4 s, ở 04:34, để 4 s nhắc lại Boyajian Fig. 1 được khô. Trừ **−4 s**.

Kết quả: 412 + 36 − 4 = **444 / 838 s, khoảng 53,0%**.

Về nhịp: chương 4 có một nhịp thở giữa hai lần lộ dữ liệu thật (4.3 bảng kính lọc và 4.6 độ sâu đo). Khoảng khô dài nhất còn khoảng 101 s (05:23–07:10, gồm T01), chấp nhận được.

### T16: **GIỮ ở loại A, sẽ xuống khoảng 44–45% sau sửa lỗi** (không thêm nhạc để bù)

Các đoạn khô đang làm đúng việc:

- **03:04–03:41** và **04:13–06:04** (111 s): đọc lời khai Fravor (3.1–3.11). Đây là cảnh tường thuật lời nhân chứng, giữ khô.
- **06:07–06:50** (43 s): "Now the clip itself." (4.1–4.3) là lần đầu nhìn kỹ FLIR.
- **02:04–03:01**: 2.5 "Notice what each of those statements establishes", câu mời người xem nhìn.

Phải bớt nhạc ở các chỗ sau (lỗi quy tắc 2 và nhịp):

| Cue | Hiện tại | Sửa | Giây |
|---|---|---|---|
| 2.3 (~00:54) | B06 dưới 7 s trích văn bản DoD | NO MUSIC suốt 7 s trích, B06 vào lại khi chuyển về still FLIR | −7 |
| 2.4 (~01:24) | B06 dưới 7 s trích câu chữ bản công bố 2020 | Như trên | −7 |
| 4.4 (~06:51) | B03 vào ở 06:55, khi GoFast còn phát nguyên tốc tới ~07:03 | Kịch bản **chưa nói tiếng gốc GoFast xử lý thế nào** (bản gốc có tiếng phi công, có câu chửi). Chọn một trong hai: (a) phát tiếng gốc thì khô tới 07:03, B03 vào ở 07:03; (b) tắt tiếng gốc thì ghi rõ `source audio muted` trong cue. Em đề xuất (b) cộng giữ khô tới 07:03. | −8 |
| 6.6 (~13:19) | B04 4 s dưới GoFast handoff | Cùng chính sách như 4.4 | −4 |
| T02 ×15 | 1,7 lần vào nhạc mỗi phút, chương 3 có 6 T02 trong 105 s | Chỉ giữ T02 trước **lần đầu** mỗi bằng chứng mới. Các lần còn lại bed tắt bằng fade 1 s. Đánh dấu bỏ: 07:14.8, 07:42.8, 07:59.8, 08:08.8, 11:22.8, 11:35.8, 12:58.8, 13:17.8 | khoảng −6 |

Kết quả: khoảng 387 − 32 ≈ **355 s / 810 s, khoảng 44%**. Con số này nằm trong dải loại A, và đúng tính chất tập lời khai cộng video chính thức.

## 3. Bảng 20 tập

Chữ viết tắt trong bảng:
- "Recall" là nhịp nhắc lại 4 s bằng chứng gốc.
- "Lộ lần đầu" là lần đầu nguồn [n] xuất hiện trên hình.
- "B05 ngoài giả định" là B05 nằm dưới cue không mang nhãn HYPOTHETICAL / MOCK DATA / MODEL.

| Tập | Cue hình đạt / cần sửa | Cue âm thanh đạt / cần sửa | % nhạc tính lại | Giữ / chỉnh | Cue hoặc câu neo và bản sửa |
|---|---|---|---|---|---|
| 01 | Đạt phần lớn. Cần sửa 7 cue B ghi `[B]` chưa có định vị (1.1, 2.4, 2.6, 2.8, 4.1, 5.4…) | Đạt. B05 98 s chủ yếu trên cue giả định. 5.5 và 6.6 không mang nhãn H | 51,3 | Giữ | Ghi locator: "Ehman 6EQUJ5 printout · Big Ear archive scan [B]". 5.5 và 6.6 đổi B05 sang B01 (BGM-INV-002 loop) |
| 02 | Đạt (pilot). Một khoảng 6:56→8:37 (101 s) không quay về bằng chứng | Cần sửa: B05 dưới 4.5 "RETURN TO THE TARGET" và 6.7 "TRANSFER THE TEST" | 52,9 | Giữ | Thêm recall 4 s Petroff Fig. 1 khoảng 07:45. 4.5 và 6.7 đổi B05 sang B01 |
| 03 | Đạt | Đạt | 46,4 | **Giữ** | Xem mục 2 |
| 04 | Cần sửa: 1.1 nhãn ILLUSTRATION nhưng tính B 23 s. 9 recall trỏ "Project Phoenix account and station descriptions", không có trang hay hình. 0:00→1:46 chưa có bằng chứng | Cần sửa: 2.2-s2 lộ lần đầu [4] dưới bed. B05 dưới 3.1-s2 và 3.2-s2 (không nhãn H) và recall 3.2. E01 chỉ có ở tập này | 54,5 | Giữ | 1.1 chuyển C 23 s. Recall đổi sang tài liệu có định vị (trang hoặc ảnh cụ thể của Project Phoenix, hoặc Shostak/NBC đã kiểm). 2.2-s2: NO MUSIC 4 s đầu. 3.1-s2 và 3.2-s2 đổi sang B06 |
| 05 | Cần sửa: 1.1 nhãn ILLUSTRATION tính B 25 s. 0:00→1:44 chưa có bằng chứng | Cần sửa: B05 chiếm 57% nhạc, nằm dưới 3.2–3.3 và 4.1-s2 (giải thích độ phủ khảo sát, không phải giả định), cộng 3 recall Wright Table 1. Màu giai đoạn lệch (B02, không có B01/B06) | 50,7 | Giữ, đổi màu | 1.1 chuyển C và mở bằng Wright Table 1 p. 12 trong 4 s đầu. B05 từ 3.2 đến 3.3-s2 đổi sang B01. Recall khô 4 s |
| 06 | Cần sửa: 8 cue B thiếu số hình (Spitzer 2.6, 3.6, 3.7; kính lọc 4.2, 4.3, 4.6; 5.2, 5.5). 2:43→4:30 (107 s) | Cần sửa: khô gần 3:50 (05:23–09:14). Recall 3.4 dưới B05 | 49,1 → **~53,0** | **Chỉnh** | Xem mục 2. Ghi số hình Boyajian 2018 và Spitzer cho từng cue |
| 07 | Cần sửa: 5.1 và 5.1-s2 nhãn ILLUSTRATION tính B 51 s. Khoảng 5:33→7:30 và 8:28→10:16 | Cần sửa: B05 200 s (51%), nằm dưới 3.1–3.2 "CITY → … → GALAXY" và 3 recall G-HAT | 53,9 | Giữ, đổi màu | 5.1 chuyển C 51 s, hoặc thay hình bằng bảng Griffith. 3.1–3.2 đổi B05 sang B02. Recall khô 4 s |
| 08 | Cần sửa: 1.1 nhãn ILLUSTRATION tính B 21 s. 0:00→1:42 | Cần sửa: **B05 dưới 5.1 và 5.1-s2, phổ thật NIRSpec WASP-39 b** | 54,2 | Giữ | 5.1 và 5.1-s2 đổi sang B02 (BGM-INV-003). 4.1 giữ B05 (mô hình Lin 2014) nhưng recall 4 s khô |
| 09 | Đạt phần lớn. 5 cue B thiếu ID ảnh (3.1, 3.6, 5.7, 6.1, 6.5). Khoảng 0:24→2:01 (97 s) | Cần sửa: B05 dưới 4.6 "Hydrogen outgassing · critique" (phản biện đã công bố) | 52,6 | Giữ | Thêm "eso1737d" vào các cue thiếu. 4.6 đổi sang B03 (BGM-TEN-002) |
| 10 | Cần sửa: 3.1 và 3.1-s2 nhãn ILLUSTRATION tính B 55 s. Khoảng 2:54→4:46 | Cần sửa: B05 206 s (51%), nằm dưới 3.3–4.1 "DETECTION LIMIT · INSTRUMENT" và "DIRECTED · INTERMITTENT" | 55,0 | Giữ, đổi màu | 3.1 chuyển C 55 s, hoặc mở Sheikh Fig. 1. B05 từ 3.3 đến 4.1-s2 đổi sang B02. Recall khô |
| 11 | Đạt. 6.2 thiếu trang | Cần sửa: 2.2-s2 lộ lần đầu [4] dưới bed | 59,3 | Giữ, **không thêm** | 2.2-s2: NO MUSIC 4 s, T02 trước đó |
| 12 | Đạt. 7.1 thiếu định vị | Cần sửa: **B05 dưới 3.1 và 5.3, dữ liệu từ kế Galileo E26 thật** | 53,1 | Giữ | 3.1, 3.1-s2, 5.3, 5.3-s2 đổi sang B07 (BGM-WON-003) |
| 13 | Đạt | Cần sửa: 2.2 lộ lần đầu Postberg Fig. 1 dưới bed. B05 dưới 3.3 "SAMPLE MIX" (không nhãn H) | 54,4 | Giữ | 2.2: NO MUSIC 4 s. 3.3 và 3.3-s2 đổi sang B07 |
| 14 | Cần sửa: 8 cue B thiếu ID (1.1, 2.2, 2.3, 2.4, 4.1, 5.3…). Khoảng 6:47→8:36 | Câu trích nghị quyết ngân sách đã khô, đạt. Cần sửa: T02 ×8. T02 ở 08:40 vào từ chỗ đang khô. B04 back-timed bị cắt 3 khúc | 50,3 | Giữ | Ghi "PIA26368" cho mọi cue Cheyava. Bỏ T02 08:40. Ghi offset trong file B04 cho từng khúc |
| 15 | Cần sửa: 2.2-s2, 3.2, 3.3-s2 thiếu ID ảnh Shaler. 0:00→1:47 | Cần sửa: **B05 chiếm 75% nhạc, kể cả recall ảnh Shaler thật** (2.2-s2, 3.2) | 53,2 | Giữ, đổi màu | 2.1 giữ B05 ("GRANT A SECURE FINDING"). 2.2 đến 4.1-s2 đổi sang B07, recall khô. Ghi PIA hoặc sol cho Shaler |
| 16 | STREAM ONLY · CHECK MASTER 23 cue, đã tách riêng, đạt. 2.6, 3.10, 6.1 thiếu định vị. Chưa có chính sách tiếng gốc GoFast | Cần sửa: nhạc dưới trích 2.3, 2.4, GoFast 4.4, 6.6. T02 ×15 | 47,8 → **~44** | **Giữ** (loại A) | Xem mục 2 |
| 17 | STREAM ONLY 4 cue, đạt. Khoảng 0:50→2:28 | Cần sửa: 3.1-s2 lộ lần đầu NASA report p. 28 dưới B05. B05 dưới 6.1-s2 (hình học thật). Không có B01 giai đoạn | 56,1 | Giữ | 3.1-s2: khô 4 s. 6.1-s2 đổi sang B01. B05 chỉ giữ ở 3.1, 5.1–5.1-s3 (WITHOUT RANGE · HYPOTHETICAL) |
| 18 | Đạt. 0:00→1:54 chưa có bằng chứng | Cần sửa: 2.2-s2 lộ lần đầu Loeb Fig. 2 dưới bed | 55,0 | Giữ | 2.2-s2: NO MUSIC 4 s. Mở 1.x bằng 4 s Desch 2024 hoặc Loeb Fig. 2 |
| 19 | Cần sửa: 5.4 và 5.4-s2 nhãn ILLUSTRATION tính B 58 s. Khoảng 8:54→10:45 | Cần sửa: B05 dưới khung phương pháp 2.1 "FEATURE → IDENTIFICATION → ORIGIN" và 3.1. 6 màu bed, 1,3 lần vào nhạc mỗi phút | 54,7 | Giữ, rút gọn | 2.1–3.1 đổi B05 sang B01. Rút bed còn B01 + B03 (giai đoạn 16–20), thêm B05 cho cảnh giả định |
| 20 | Đạt. Nhãn MOCK DATA rõ | Cần sửa: **B05 chiếm 81% nhạc**, không có B01/B03 giai đoạn. B05 dưới 4.4 "MODERN AGREEMENT" và 5.1 "EXPLAINED · UNRESOLVED · CONFIRMED" | 50,6 | Giữ, **đổi màu** | B05 chỉ giữ ở 2.1, 2.1-s2, 2.2-s2, 3.4, 4.3, 4.3-s2. Chương 4 còn lại đổi sang B01. 5.1 và 5.1-s2 đổi sang B04 (BGM-RES-002 60 s back-timed, kết ở câu cuối chương 5). Recall printout khô 4 s |

## 4. Ba điều chốt cho Tí

### (a) Tỷ lệ nhạc mùa 1

- Khung mùa **45–60%**, mục tiêu theo loại: **A 42–52% · B 50–58% · C 50–58%**.
- **Ở loại C, B05 không vượt 50% tổng nhạc của tập.**
- Bảo vệ đoạn khô luôn thắng con số. Không thêm nhạc chỉ để kéo tỷ lệ lên.
- Header ghi rõ loại tập.

### (b) T03, T06, T16

- **T03:** giữ 46,4%.
- **T06:** chỉnh lên khoảng 53,0% (+B02 ở 07:10–07:46 −22 dB; 3.4 khô 4 s).
- **T16:** giữ ở loại A, xuống khoảng 44% sau sửa lỗi (khô dưới 2.3, 2.4, GoFast 4.4, 6.6; bỏ 8 T02).

### (c) Lỗi chặn dựng (phải sửa trước khi giao dựng)

| Mã | Lỗi | Cue | Sửa |
|---|---|---|---|
| **D1** | Chưa có chính sách tiếng gốc, nhạc nằm dưới trích dẫn | T16 2.3, 2.4, 4.4, 6.6 | Như mục 2. Thêm vào cue: `Source audio: muted (cockpit audio not used)` hoặc `Source audio: played · NO MUSIC` |
| **D2** | B05 nằm dưới dữ liệu thật hoặc kết luận | T08 5.1/5.1-s2; T12 3.1/3.1-s2/5.3/5.3-s2; T09 4.6; T15 2.2–4.1-s2; T17 6.1-s2; T20 4.4–5.1-s2 | Đổi sang bed giai đoạn như bảng |
| **D3** | B05 ngoài cảnh giả định (giải thích phương pháp) | T02 4.5, 6.7; T04 3.1-s2, 3.2-s2; T05 3.2–3.3-s2, 4.1-s2; T07 3.1–3.2-s2; T10 3.3–4.1-s2; T13 3.3/3.3-s2; T19 2.1–3.1 | Đổi sang bed giai đoạn |
| **D4** | Recall 4 s bằng chứng thật nằm dưới B05 | Mọi recall trong đoạn B05: T04, T05, T06 3.4, T07, T08, T10, T15, T17, T19, T20 | Thêm vào mẫu recall: `Audio: NO MUSIC for the 4 s recall; bed resumes with 1 s fade.` |
| **D5** | Lộ lần đầu bằng chứng không khô 4 s | T04 2.2-s2 [4]; T11 2.2-s2 [4]; T13 2.2 [3]; T17 3.1-s2 [1]; T18 2.2-s2 [3] | T02 trước neo, rồi NO MUSIC ≥4 s |
| **D6** | Nhãn ILLUSTRATION nhưng tính là B (233 s) | T04 1.1 (23); T05 1.1 (25); T07 5.1, 5.1-s2 (51); T08 1.1 (21); T10 3.1, 3.1-s2 (55); T19 5.4, 5.4-s2 (58) | Chuyển sang C và tính lại tổng A/B/C/D, hoặc thay hình bằng tài liệu nguồn có định vị |
| **D7** | Bằng chứng không định vị được (dựng viên không tìm ra đúng hình) | T06 2.6, 3.6, 3.7, 4.2, 4.3, 4.6, 5.2, 5.5; T04 9 recall cộng 3.2, 4.1-s2, 4.2; T15 2.2-s2, 3.2, 3.3-s2 | Ghi số hình, trang, ID ảnh |
| **D8** | Khô gần 3:50 làm hỏng nhịp | T06 05:23–09:14 | +B02 như mục 2 |

### (c) Lỗi chặn bàn giao (sửa trước khi đóng gói TAT-XX-Video-v1.0-Handoff)

| Mã | Lỗi | Cue | Sửa |
|---|---|---|---|
| **H1** | Rights PENDING ở 277 cue có hình nguồn | Cả 20 tập | Xác nhận quyền dùng hoặc thay bằng hình dự phòng đã ghi |
| **H2** | Hơn 90 s không quay về bằng chứng | T02 6:56–8:37; T04 0:00–1:46; T05 0:00–1:44; T06 2:43–4:30; T07 5:33–7:30, 8:28–10:16; T08 0:00–1:42; T10 2:54–4:46; T11 0:00–1:46; T14 6:47–8:36; T15 0:00–1:47; T17 0:50–2:28; T18 0:00–1:54; T19 8:54–10:45 (T09 97 s, T16 97–100 s: chấp nhận) | Thêm recall 4 s, hoặc sửa D6 trước rồi đo lại |
| **H3** | Thiếu định vị ở chỗ nguồn đã rõ | T01 [B]; T09 eso1737d; T10 7.1; T11 6.2; T12 7.1; T14 PIA26368; T16 2.6, 3.10, 6.1 | Ghi ID vào từng cue |
| **H4** | T02 quá dày, có T02 vào từ chỗ đang khô | T16 (15), T14 (8), T03 (7), T01 (6), T20 (6) | Tối đa 1 T02 mỗi chương trước lần đầu bằng chứng mới. Bỏ T02 khi trước đó đang khô (T14 08:40; T16 06:49.8) |
| **H5** | B04 back-timed 60 s bị cắt nhiều khúc | T06 bridge, T14 ch6, T16 ch5–6 | Ghi offset trong file cho từng khúc, sao cho khúc cuối kết đúng đuôi file |
| **H6** | E01 chỉ có ở T04 | T04 | Chờ chủ kênh duyệt. Hoặc thêm dòng `E01 · MUSIC PENDING` cho cả 20 tập (không tính vào %), hoặc bỏ ở T04 |
| **H7** | Màu bed lệch giai đoạn | T05, T17, T19, T20 | Theo bảng |
| **H8** | Nhãn mẫu hai nghĩa "ILLUSTRATION / HYPOTHETICAL when returning…" (21 cue) | Nhiều tập | Mỗi cue chọn đúng một nhãn |
| **H9** | STREAM ONLY · CHECK MASTER | T16 (23), T17 (4) | Đối chiếu bản master trước khi xuất. Giữ tách riêng như hiện tại |
| **H10** | Cập nhật header % sau sửa | T06 ~53,0; T16 ~44; các tập đổi màu không đổi % | Tính lại bằng cách hợp đoạn |

### Chỉ xét được khi nghe mix (không chặn)

1. B05 so với B01 khi đổi màu ở T05, T07, T10, T20.
2. Bed −20 dB dưới lời đọc nhanh ở T16 chương 3. Nếu che lời thì xuống −22 dB.
3. Mối nối E01.
4. Tiếng lạo xạo B06 (T01, T04, T16, T19).
5. Nốt D lặp đầu M01.
6. Đuôi B04 rơi đúng câu kết ở T06, T14, T16, T20.
