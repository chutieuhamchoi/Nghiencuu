# Báo cáo review V0.3 · The Alien Trail · 20 tập

- Người review: Tèo (Claude)
- Bản được review: commit `bf75a09f81026e454a942e34b2a72b36e9cf1515`, `the-alien-trail/index.html`
- Bản nền: `main` (56d247a; trang Alien Trail tương ứng commit 2d0fc55)
- Ngày gửi trong chat: 11/12/2026
- Ghi chú: báo cáo này chỉ có trong chat, chưa từng được đưa lên GitHub. Tệp này chép lại nguyên văn nội dung đã gửi; chỉ bỏ thẻ trích dẫn của giao diện chat và ghi nguồn trích vào ngoặc.

---

**Kết luận của Tèo: mục tiêu 98,8% hình động (830/840 giây C) mới chỉ là số phân bổ trên giấy, chưa dựng được theo cue.** Tính lại theo giây, C chỉ có căn cứ ở khoảng 22% tổng thời lượng 20 tập. Khoảng 69% thuộc nhóm D: cue không mô tả đủ hình cho phần thời gian đó.

Có ba nguyên nhân gốc:

1. **Mỗi chương chỉ có một cue.** V0.3 có 120 cue, tức 6 cue mỗi tập. Mỗi cue phủ trọn một chương dài 160–190 giây, nhưng phần mô tả hình chỉ có một câu hành động, không có câu neo nào ở giữa.
2. **14/20 tập chưa có đủ lời thu.** Lời thu ở 14 tập này chỉ có 298–530 từ cho 14 phút, tức 21–38 từ/phút. Nghĩa là mỗi chương 160–190 giây chỉ có khoảng 25–35 giây lời đọc. Phần còn lại không có lời, cũng không có hình được mô tả.
3. **Mốc chương là khuôn mẫu.** Cả 20 tập dùng đúng một bộ mốc 0:30 / 3:10 / 6:10 / 9:20 / 12:30 / 14:00, không suy ra từ số từ của từng tập.

**Có thể đưa đội dựng sau khi tách cue:** Tập 01, 03, 06, 09, 14 và 16. Đây là sáu tập đã có lời thu đủ 1.449–1.580 từ. Riêng Tập 01 phải chốt bản nào là bản gốc trước (xem lỗi bắt buộc số 3).

**Chưa thể giao:** 14 tập còn lại (02, 04, 05, 07, 08, 10, 11, 12, 13, 15, 17, 18, 19, 20). Cần viết đủ lời thu, hoặc hạ thời lượng mục tiêu, rồi mới tách cue.

## Phương pháp và dữ liệu

- **Nguồn đọc:** `RESEARCH_SCRIPTS` trong `index.html` tại commit bf75a09, đủ 20 mục, 120 chương. Em tách lời thu, nguồn, chỉ dẫn hình cũ và cue V0.3 bằng script.
- **So với bản nền trên main:** main ở 56d247a; trang Alien Trail trên main tương ứng commit 2d0fc55. Kết quả:
  - Lời thu, mốc chương và danh sách nguồn **trùng khớp 100%** ở cả 20 tập.
  - V0.3 chỉ thêm ba trường: dòng cue V0.3, *Timing and labels*, *Fallback*.
  - Ba trường cũ được đổi tên, nội dung giữ nguyên: *Visual* → *Reference picture*, *Edit development* → *Reference edit notes*, *Edit timing* → *Earlier timing notes*.
- **Cách phân loại:**
  - Mỗi chương được chia thành các nhịp hình lấy từ câu Picture của V0.3, *Reference picture*, *Reference edit notes* và *Earlier timing notes*.
  - Nhịp có hành động cụ thể bám lời: tính C, mặc định khoảng 15 giây mỗi nhịp, theo đúng ví dụ trong yêu cầu. Nhịp mô tả rõ nhiều bước (chiếu lại hai lần, đi qua từng mục) được tính 25–30 giây.
  - Ảnh, bản đồ, đồ thị đứng để đọc: tính B. Thẻ chữ, ma trận, bảng: tính A.
  - Phần còn lại của chương: tính D.
- **Đoạn mở 30 giây:** chấp nhận theo các mốc 3/15/25 giây trong *Reference picture*. Mở bằng ảnh tĩnh thì tách B 8–10 giây.
- **Mốc nào có thật:**
  - Tập 01 và 03 có mốc giờ cụ thể trong *Earlier timing notes*.
  - Tập 06, 09, 14 và 16 chỉ ghi trình tự ý, kèm chú thích "provisional at 145 wpm".
  - 14 tập còn lại không có mốc nào. Toàn bộ số liệu ở các tập này là ước tính.
- **Tốc độ đọc giả định:** 113–120 từ/phút cho sáu tập đủ lời, khớp tốc độ 113 từ/phút của Tập 01 bản v0.2.4. 120 từ/phút cho 14 tập thiếu lời.
- **Kiểm nguồn:** em chỉ đối chiếu mẫu Tập 01 và 03, 18 tập còn lại chưa kiểm (xem mục cuối).

## B. Bảng 20 tập (giây / % trên 840 giây)

| Tập | Tổng | A | B | C | D | Slide dài nhất | Ngưỡng A | Việc cần sửa |
|---|---|---|---|---|---|---|---|---|
| 01 | 840 | 30 / 3,6% | 148 / 17,6% | 302 / 36,0% | 360 / 42,9% | 15 s | Đạt | Chốt bản v0.2.3 hay v0.2.4; tách cue theo câu |
| 02 | 840 | 0 | 40 / 4,8% | 170 / 20,2% | 630 / 75,0% | — | Đạt | Thiếu lời thu (349 từ) |
| 03 | 840 | 35 / 4,2% | 125 / 14,9% | 230 / 27,4% | 450 / 53,6% | 15 s | Đạt | Tách cue; kiểm số 36/27, 982.002 MHz |
| 04 | 840 | 20 / 2,4% | 25 / 3,0% | 185 / 22,0% | 610 / 72,6% | 20 s | Đạt | Thiếu lời (398 từ) |
| 05 | 840 | 10 / 1,2% | 20 / 2,4% | 205 / 24,4% | 605 / 72,0% | 10 s | Đạt | Thiếu lời (366 từ) |
| 06 | 840 | 15 / 1,8% | 140 / 16,7% | 220 / 26,2% | 465 / 55,4% | 15 s | Đạt | Tách cue; giữ hình đủ lâu để đọc dữ liệu đa bước sóng |
| 07 | 840 | 0 | 45 / 5,4% | 170 / 20,2% | 625 / 74,4% | — | Đạt | Thiếu lời (514 từ) |
| 08 | 840 | 40 / 4,8% | 25 / 3,0% | 175 / 20,8% | 600 / 71,4% | **40 s** | Đạt, nhưng có cảnh A dài | Thiếu lời; bốn thẻ liền nhau ở ch5 |
| 09 | 840 | 0 | 73 / 8,7% | 257 / 30,6% | 510 / 60,7% | — | Đạt | Tách cue |
| 10 | 840 | 35 / 4,2% | 25 / 3,0% | 155 / 18,5% | 625 / 74,4% | 20 s | Đạt | Thiếu lời (347 từ) |
| 11 | 840 | 45 / 5,4% | 15 / 1,8% | 155 / 18,5% | 625 / 74,4% | **30 s** | Đạt, nhưng có cảnh A dài | Thiếu lời; thẻ quyết định và ma trận |
| 12 | 840 | 0 | 40 / 4,8% | 175 / 20,8% | 625 / 74,4% | — | Đạt | Thiếu lời (512 từ) |
| 13 | 840 | 20 / 2,4% | 40 / 4,8% | 175 / 20,8% | 605 / 72,0% | 20 s | Đạt | Thiếu lời (439 từ) |
| 14 | 840 | 25 / 3,0% | 120 / 14,3% | 145 / 17,3% | 550 / 65,5% | 15 s | Đạt | Tách cue; fallback cho ảnh rover |
| 15 | 840 | 10 / 1,2% | 25 / 3,0% | 140 / 16,7% | 665 / 79,2% | 10 s | Đạt | Thiếu lời (350 từ) |
| 16 | 840 | 20 / 2,4% | 65 / 7,7% | 180 / 21,4% | 575 / 68,5% | 20 s | Đạt | Tách cue; fallback cho footage FLIR |
| 17 | 840 | 0 | 25 / 3,0% | 190 / 22,6% | 625 / 74,4% | — | Đạt | Thiếu lời; fallback cho footage GoFast |
| 18 | 840 | 0 | 50 / 6,0% | 150 / 17,9% | 640 / 76,2% | — | Đạt | Thiếu lời (298 từ) |
| 19 | 840 | 35 / 4,2% | 30 / 3,6% | 135 / 16,1% | 640 / 76,2% | 20 s | Đạt | Thiếu lời (376 từ) |
| 20 | 840 | 15 / 1,8% | 43 / 5,1% | 187 / 22,3% | 595 / 70,8% | 15 s | Đạt | Thiếu lời (462 từ) |
| **Chung** | **16.800** | **355 / 2,1%** | **1.119 / 6,7%** | **3.701 / 22,0%** | **11.625 / 69,2%** | | | |

- **Nhóm A thấp vì chưa ai mô tả cảnh, không phải vì đã thay bằng chuyển động.** Không tập nào vượt mục tiêu 15%. Nhưng V0.3 ghi "A 0 s", trong khi các chỉ dẫn hình cũ vẫn yêu cầu thẻ chữ ở nhiều chỗ: Tập 01 ch4 (thẻ dự đoán), 04 ch5 (thẻ kết luận), 08 ch5 (thẻ phân tử, độ phong phú, nguồn gốc), 10 ch2, 11 ch2 và ch5, 13 ch4, 14 ch5, 16 ch5 (bảng dữ liệu còn thiếu), 19 ch2 và ch5. **Câu Picture của V0.3 mâu thuẫn với chỉ dẫn hình cũ** ở các chương này.
- **Nhóm B gần như bị xóa.** V0.3 chỉ chừa 10 giây B mỗi tập. Những cảnh cần giữ hình đứng để người xem đọc vật chứng không còn chỗ: hai giá trị tần số ở Tập 01 ch4, ba khung so sánh ở 03 ch3, dữ liệu đa bước sóng ở 06 ch4, hai khung đồ thị ở 19 ch4, các số đọc trên màn hình ở 17 ch4. **V0.3 tính quá tay C** ở đúng những chỗ người xem cần thời gian đọc.

## C. Lỗi theo mức độ

### Bắt buộc sửa trước khi dựng

**1. Cả 120 cue: mỗi cue phủ trọn một chương.**
- Câu Picture chỉ đủ cho khoảng 15–30 giây đầu chương. Câu neo là chín từ đầu của chương, câu thoát là chữ đầu của chương sau, ở giữa không có mốc nào.
- Sửa: tách mỗi chương dài thành 6–10 cue, mỗi cue neo vào một câu nguyên văn khi lời dẫn chuyển ý. Mẫu ở Ví dụ 1 và 2 bên dưới.

**2. Mười bốn tập thiếu lời thu (21–38 từ/phút).**
- Ví dụ Tập 02 ch2 (0:30–3:10): lời chỉ có 60 từ, khoảng 30 giây, cho một cảnh 160 giây có một chỉ dẫn duy nhất "Stack successive mock spectra".
- Sửa: viết đủ lời khoảng 1.500 từ, hoặc hạ mục tiêu xuống 5–6 phút, rồi mới phân bổ hình. Tỷ lệ 98,8% ở các tập này không có cơ sở.

**3. Tập 01 có hai bản mâu thuẫn trên cùng nhánh.**
- `tap-01-wow-signal/kich-ban.md` v0.2.4 (commit fb2e365) đã viết lại lời thu, mở bằng "On this printout…", dài 13:58, mốc chương 00:31 / 03:20 / 06:19 / 09:30 / 12:12, có 24 cue chi tiết.
- Cue V0.3 trong `index.html` vẫn neo vào lời v0.2.3 ("August fifteenth, 1977…") và bộ mốc khuôn mẫu.
- Sửa: chọn một bản làm gốc. Nếu chốt v0.2.4, cue V0.3 của Tập 01 coi như bỏ.

**4. Đoạn mở của cả 20 tập vượt 30 giây.**
- Đoạn mở có 64–70 từ. Đọc 120 từ/phút thì câu hỏi trung tâm bắt đầu ở giây 22,5–27,5 và kết thúc ở giây **32–35**.
- Trong khi đó cue chương 2 vào lúc 0:30, tức vào khi câu hỏi chưa đọc xong. Muốn kịp 30 giây phải đọc ≥130–140 từ/phút, nhanh hơn hẳn 113 từ/phút ở các chương sau.
- Cả 20 tập đều đạt mốc 3 giây (thấy chủ thể ngay) và mốc 15 giây (thấy vật chứng).
- Sửa: rút lời mở về ≤58 từ như Tập 01 v0.2.4, hoặc lùi mốc chương 2. Neo cue chương 2 vào câu, không vào giờ.

**5. Fallback giống hệt nhau ở cả 120 cue, không dùng được cho footage.**
- Câu fallback ở mọi cue đều là "make an original moving diagram…", rồi chép lại nguyên văn câu Picture.
- Với footage chính thức thì vẽ lại thành sơ đồ động là sai ý, và dễ khiến người xem tưởng hình vẽ là bản ghi thật. Các cue bị ảnh hưởng: Tập 16 mở và ch4 (FLIR), Tập 17 mở và ch4 (GoFast), ảnh rover ở Tập 14, các ảnh tàu vũ trụ ở Tập 09, 12, 13 và 18.
- Sửa: fallback cho các cue này phải là khung tĩnh có credit, gắn nhãn "STILL FROM OFFICIAL VIDEO", không làm động.

### Nên sửa

- **Khoảng giữ để đọc số:** chừa B 5–8 giây ở mọi cảnh có số liệu hoặc đồ thị cần đọc (xem Ví dụ 2). Ở sáu tập đủ lời, nên dành khoảng 10–15% thời lượng cho B.
- **Cảnh A dài liền mạch:** Tập 08 ch5 (bốn thẻ, khoảng 40 giây) và Tập 11 ch2 (ba thẻ, khoảng 30 giây). Nên chuyển thành sơ đồ nhánh có chuyển động, tách thẻ theo từng câu.
- **Chuyển giữa dữ liệu thật và dữ liệu giả lập:** nhãn hiện chỉ ghi chung "ILLUSTRATION / MODEL". Cần ghi rõ lúc chuyển từ dữ liệu thật sang mô phỏng, ví dụ Tập 02 chuyển từ phổ Voyager đo thật sang thác phổ giả lập.
- **Lỗi có sẵn từ bản nền:** Tập 01 ch2 có hai mốc ngược thứ tự trong *Earlier timing notes*: "00:55 receiver column" đứng trước "00:48 character-code diagram".

### Tùy chọn

- Bỏ cụm "C 160 s" trong *Timing and labels* cho tới khi có bản dựng. Con số này tạo cảm giác đã đo, trong khi thực tế chưa đo.

### Ví dụ 1 · Tập 01, 03:10–06:10 "One pass through the beam" (khoảng 95 giây chuyển từ D sang C)

Lý do: mỗi câu lời dẫn tương ứng với một trạng thái hình học khác nhau. Cho người xem thấy nguồn trôi qua hai búp sóng thì họ hiểu vì sao chỉ có một lần đi qua lại để ngỏ hai vị trí.

```
On “Imagine a streetlight seen through the edge of a window.” / Picture + source: A lamp drifts past a window edge; brightness rises and falls while the lamp stays constant. / Text: — / Label: ILLUSTRATION / Exit on: “Big Ear had a comparable effect in radio.” / Fallback: Two-frame lamp/window diagram, ILLUSTRATION.
On “Big Ear had a comparable effect in radio.” / Picture + source: Fixed source drifts through one beam profile as Earth turns; the six samples [2] light up in order on the profile. / Text: Beam profile · ILLUSTRATION / Label: ILLUSTRATION / Exit on: “Big Ear listened through two feed horns” / Fallback: Static beam curve with six dots, SCHEMATIC.
On “Big Ear listened through two feed horns” / Picture + source: Two adjacent beam strips; the source crosses strip 1, a timer runs ≈3 min to strip 2 [2]. / Text: Two feeds · ~3 min apart / Label: ILLUSTRATION / Exit on: “The Wow! Signal appeared in only one.” / Fallback: Two strips with a dashed arrow, SCHEMATIC.
On “The Wow! Signal appeared in only one.” / Picture + source: Replay: crossing 1 lights the six samples; crossing 2 stays flat. / Text: ONE FEED ONLY / Label: ILLUSTRATION / Exit on: “Either the source switched off within minutes” / Fallback: Side-by-side lit/flat traces.
On “Either the source switched off within minutes” / Picture + source: Three branches animate in turn: source switches off; source moves; signal enters another path. / Text: — / Label: ILLUSTRATION / Exit on: “And because we cannot tell which horn caught it” / Fallback: Three labelled icons revealed in sequence.
On “And because we cannot tell which horn caught it” / Picture + source: Sky strip resolves into two candidate patches [2][3 §V]. Hold 6 s. / Text: Two possible positions / Label: Based on Ehman; Méndez et al. 2025 / Exit on: “The uncertainty extends in both directions in time.” / Fallback: Static two-patch map, SCHEMATIC.
On “The uncertainty extends in both directions in time.” / Picture + source: Timeline plays twice: missing crossing after (feed 1), then before (feed 2); the six readings stay identical. / Text: Missing crossing · after / before / Label: ILLUSTRATION / Exit on: “We can draw the geometry from the telescope’s design” / Fallback: Two stacked timelines.
On “A later team can look at both directions with a better instrument” / Picture + source: Two pointing arrows sweep to both patches. / Text: — / Label: ILLUSTRATION / Exit on: next chapter / Fallback: Arrows on static map.
```

### Ví dụ 2 · Tập 01, 06:10–09:20: giữ đủ lâu để đọc hai giá trị tần số

```
On “Ehman placed the channel center at 1420.4556 megahertz.” / Picture + source: Frequency axis; Ehman marker slides in [2]. / Text: Ehman: 1420.4556 MHz / Label: Based on Ehman / Exit on: “The 2025 archival reanalysis by Abel Méndez and colleagues” / Fallback: Static axis with marker.
On “The 2025 archival reanalysis by Abel Méndez and colleagues” / Picture + source: Second marker with ±0.005 MHz band enters; then HOLD 6 s with both values legible [3 Table 4]. / Text: Méndez et al. 2025: 1420.726 ± 0.005 MHz · ≥256 ± 63 Jy / Label: Redrawn from Méndez et al. 2025 / Exit on: “These values come from different reductions” / Fallback: Same, static.
```

Hai giá trị này em đã đối chiếu với nguồn và đều khớp. Bài tái phân tích ghi tần số 1420.726 ± 0.005 MHz; mật độ thông lượng đỉnh 256 ± 63 Jy, và tác giả nói rõ đây là giới hạn dưới (Méndez et al. 2025, arXiv 2508.10657v1). Bài cũng ghi không tìm thấy đài truyền hình nào phát trên các kênh đã kiểm tra, khớp với lời thu.

### Ví dụ 3 · Tập 16, 06:10–09:20: fallback cho footage FLIR

```
On “Now the clip itself.” / Picture + source: Official DoD FLIR release at original speed, frame edges intact. / Text: Official Navy video · 2004 event / Label: U.S. Navy / DoD / Exit on: “Around the edges, the display shows numbers and symbols” / Fallback: Credited still frame, "STILL FROM OFFICIAL VIDEO", no animation.
On “Around the edges, the display shows numbers and symbols” / Picture + source: Freeze; outline only the documented readouts; HOLD 6 s. / Text: Sensor readouts / Label: U.S. Navy / DoD / Exit on: “In the next episode” / Fallback: Same still.
On “But each is measured in the camera's own terms” / Picture + source: Pixel grid and angle arc over the frame; range left blank. / Text: Angles · pixels · zoom · Range unknown / Label: ILLUSTRATION over official frame / Exit on: “Fravor wrote that the video shows no infrared plume” / Fallback: Diagram beside still.
On “Fravor wrote that the video shows no infrared plume” / Picture + source: Highlight the region behind the target; tag as witness reading. / Text: Witness reading · to be tested / Label: — / Exit on: next anchor / Fallback: Same on still.
```

## Chưa xác minh

- **Nguồn của Tập 03:** phần tóm tắt bài Sheikh et al. chỉ ghi "dozens of instances" nhiễu có hình dạng giống blc1 và tần số "near 982 MHz" (arXiv 2111.06350). Các con số "36 lookalikes · 27 mirrored", 982.002 MHz và khoảng cách 133.33/2 MHz cần đối chiếu với thân bài.
- **18 tập còn lại:** em chưa kiểm số liệu, trục đồ thị và địa điểm theo nguồn.
- **Quyền hình:** chưa kiểm quyền ảnh quét lưu trữ Big Ear, hình trong các bài báo, ảnh NASA, JPL và DoD.
- **Đo bằng thời gian thực:** muốn đo tỷ lệ C thật cần shot list theo cue mới, hoặc bản dựng thử. Mọi con số ở trên là ước tính trên giấy, chưa có âm thanh để đo.

## Prompt gửi Tí

```
Tí ơi, sửa kế hoạch hình V0.3 của The Alien Trail (commit bf75a09) lên V0.4. Lượt này chỉ dành cho sáu tập đã có đủ lời thu: 01, 03, 06, 09, 14, 16.
1. Tập 01: chọn bản gốc. Nếu chốt v0.2.4 (tap-01-wow-signal/kich-ban.md), bỏ cue V0.3 của Tập 01 trong index.html và đồng bộ index.html theo v0.2.4.
2. Mỗi chương dài: tách thành 6–10 cue, mỗi cue neo vào một câu nguyên văn khi lời dẫn chuyển ý, theo mẫu On / Picture + source / Text / Label / Exit on / Fallback. Mẫu cho Tập 01 ch3 và ch4, Tập 16 ch4 có trong báo cáo của Tèo.
3. Chừa B 5–8 giây ở mọi cảnh có số liệu hoặc đồ thị cần đọc (Tập 01 ch4, 03 ch3, 06 ch4, 16 ch4). Ghi lại A/B/C/D theo từng cue, không phân bổ theo chương.
4. Viết fallback riêng cho từng cue. Footage chính thức (FLIR, GoFast) và ảnh tàu vũ trụ: fallback là khung tĩnh có credit, nhãn "STILL FROM OFFICIAL VIDEO", không vẽ lại thành sơ đồ động.
5. Xử lý các chỗ chỉ dẫn hình cũ còn yêu cầu thẻ chữ (prediction cards, decision cards, evidence cards, missing-data table): đổi thành sơ đồ có chuyển động, hoặc chấp nhận tính A và ghi rõ.
6. Đoạn mở: rút lời về ≤58 từ, hoặc lùi mốc chương 2 cho câu hỏi đọc xong trước khi chuyển chương; neo cue chương 2 vào câu, không vào giờ.
7. Tập 03: đối chiếu thân bài Sheikh et al. 2021 cho các số 36/27, 982.002 MHz, 133.33 MHz và 2 MHz; ghi số trang hoặc mục.
8. Mười bốn tập còn lại: chưa phân bổ hình. Báo ông chủ chọn: viết đủ lời thu khoảng 1.500 từ, hoặc hạ mục tiêu thời lượng.
9. Bỏ cụm "C 830 s" khỏi phần đầu mỗi tập cho tới khi có bản dựng để đo.
```

## Nguồn

- Méndez et al. 2025, Arecibo Wow! II: https://arxiv.org/html/2508.10657v1
- Sheikh et al. 2021, BLC1: https://arxiv.org/abs/2111.06350
