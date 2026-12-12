# Đánh giá độc lập 20 kịch bản sản xuất · The Alien Trail · bản ghim daa9615

- Người đánh giá: Tèo (Claude) · 12/12/2026 · gửi Tí, trình ông chủ
- Bản rà: [`daa9615`](https://github.com/chutieuhamchoi/Nghiencuu/blob/daa9615841667199bedaa6cd3abd4ee8baeb168a/the-alien-trail/index.html), `RESEARCH_SCRIPTS` T01–T20. Short AI không thuộc phạm vi.
- Chuẩn đối chiếu (nhánh `main`):
  - [QUY-TRINH.md](https://github.com/chutieuhamchoi/Nghiencuu/blob/main/the-alien-trail/QUY-TRINH.md)
  - [skill build-documentary-scripts](https://github.com/chutieuhamchoi/Nghiencuu/blob/main/.agents/skills/build-documentary-scripts/SKILL.md)
  - [10 quy tắc và chuẩn bàn giao](https://github.com/chutieuhamchoi/Nghiencuu/blob/main/the-masked-archivist/quy-trinh-va-tieu-chuan-kich-ban-ban-giao.md)
- Truy vết: [V0.5.3](https://github.com/chutieuhamchoi/Nghiencuu/blob/946b4357ed21337bb2b51c2da61f8576e2c244b8/the-alien-trail/review/TAT-Review-V0.5.3-chot-trinh-duyet.md) và bản trước `748d594`.
- Phạm vi: chỉ đánh giá. Không sửa kịch bản, tiêu đề, trạng thái hay hồ sơ bàn giao.

**Cách kiểm**
- Lời và cue tách bằng script.
- Thời lượng = số từ × 60 / 113 + các khoảng giữ hình ghi trong kịch bản.
- Kiểm tự động trên cả 20 tập:
  - tổng A/B/C/D so với header;
  - neo On / Exit / Finish và cụm từ trích trong Picture có đúng nguyên văn lời thu;
  - chữ tĩnh quá 8 s;
  - fallback và cue âm thanh lặp nguyên văn;
  - câu chỉ dẫn dựng lọt vào lời thu.
- Nhận định quyết định kết luận được đối chiếu nguồn ở mục 5.

**Bốn mức sẵn sàng**
- **Sửa lời:** phải sửa lời trước khi thu.
- **Đọc thử:** đủ để thu thử và căn mốc.
- **Dựng nháp:** cue đủ cụ thể để người dựng khác làm bản nháp.
- **Bàn giao:** đủ đầu vào theo checklist mục 6 của chuẩn bàn giao.

---

## 0. Kết luận thẳng

1. **Đọc thử ngay được 12 tập:** 01, 02, 03, 05, 06, 07, 09, 10, 14, 16, 17, 20.
2. **8 tập phải sửa lời trước khi thu:** 04, 08, 11, 12, 13, 15, 18, 19.
   - Sáu tập (04, 08, 11, 13, 15, 19) có câu chỉ dẫn dựng lọt vào lời thu.
   - T12 sai chu kỳ 11,1 giờ.
   - T18 vừa có câu chỉ dẫn dựng, vừa ghi sai nguồn [5] và thiếu giả thuyết đối chứng chính.
   - Mỗi tập chỉ cần thay 1–5 câu.
3. **Dựng nháp được 6 tập:** đúng sáu tập có cue từ trước (01, 03, 06, 09, 14, 16).
4. **14 tập Unallocated chưa dựng nháp được.** Lời đã thành bản dài, nhưng cue mới ở mức khung:
   - Cue trung bình dài khoảng 51 s, dài nhất 70 s; cue ngắn (10–24 s) chủ yếu là cue mở hoặc bridge.
   - 100% là đồ họa tự dựng (B = 0, kể cả nơi đã có hình chính thức).
   - Fallback lặp nguyên văn một câu cho mọi cue.
   - Cue âm thanh lặp "the established cleared low bed", nhưng chưa có bed nào được xác định.
5. **Đủ để bàn giao: 0/20.**
   - Chưa tập nào có đủ sáu tệp: lời dẫn sạch, CSV mốc dựng, chapters, SRT tiếng Việt, README, ZIP.
   - Chưa có cột tình trạng quyền theo cue.
   - Phân loại B/C lệch.
   - T16 và T17 chưa đối chiếu master.
6. **Khác với đánh giá của Tí** ("complete full-length research drafts… resolve narration and cue gaps"), xem mục 4.

---

## 1. Bảng 20 tập

Thời lượng thực tính lấy từ số từ hiện tại cộng các khoảng giữ hình. Mục tiêu là mức đã bàn ở V0.5.3.

| Tập | Thời lượng thực tính / mục tiêu | Mức sẵn sàng | Lỗi quan trọng nhất | Bước tiếp theo |
|---|---|---|---|---|
| T01 Wow! | 12:47 / 12:49 (−0:02) | Đọc thử · Dựng nháp | Cue 4.5 chưa cho thấy hai lần giản lược khác nhau ở đâu (B5) | Sửa cue 4.5; đọc thử để kiểm câu hỏi kết ở giây 29,2 |
| T02 Alien Signal | 12:05 / 12:00 (+0:05) | Đọc thử | 0:25–6:03 không có vật chứng thật ngoài Voyager; không cue nào dùng hình trong Petroff 2015 (B1) | Thu thử; viết lại cue theo chuẩn B1 |
| T03 BLC1 | 12:37 / 12:37 | Đọc thử · Dựng nháp | Không có lỗi chặn | Dựng nháp; ghi tình trạng quyền theo cue |
| T04 Second Telescope | 12:19 / 13:00 (−0:41) | **Sửa lời** | Lời ch3 lọt chỉ dẫn dựng (A1). Khung 0–3 s là bản đồ tự dựng, chưa có dấu vết (B2) | Thay 1 câu rồi đọc thử |
| T05 Haystack | 8:54 / 9:00 (−0:06) | Đọc thử | Khung 0–3 s là minh họa bồn tắm, chưa có dấu vết thật (B2). Hai số ATA chưa xác minh | Thu thử; Tí ghi trang bảng của Wright 2018 |
| T06 Tabby's Star | 13:58 / 13:58 | Đọc thử · Dựng nháp | Không có lỗi chặn | Dựng nháp |
| T07 Waste Heat | 12:14 / 13:00 (−0:46) | Đọc thử | Ch2 (312 từ, khoảng 2:50) toàn nguyên lý, không vật chứng. Không dùng hình WISE hoặc G-HAT III (B1) | Thu thử; thêm cue B |
| T08 Alien Industry | 9:48 / 10:00 (−0:12) | **Sửa lời** | Ch3–4 có 4 câu chỉ dẫn dựng ("Keep this plot…", "the audience could think…") (A2) | Thay 4 câu rồi đọc thử |
| T09 ʻOumuamua | 13:20 / 13:20 | Đọc thử · Dựng nháp | Không có lỗi chặn | Dựng nháp |
| T10 Detect Earth | 12:12 / 13:00 (−0:48) | Đọc thử | Mốc 1.000 lần nói đúng (mục 5). Ch5 412 từ chưa có con số nào cho NO₂ và đèn đô thị; chưa dùng hình Sheikh 2025 (B1) | Thu thử; thêm số liệu Sheikh 2025 vào ch5 nếu có |
| T11 Look First | 9:04 / 9:00 (+0:04) | **Sửa lời** | 1 câu chỉ dẫn dựng ở ch7 (A3) | Thay 1 câu |
| T12 Europa | 12:10 / 13:00 (−0:50) | **Sửa lời** | "about eleven point one hours" sai; nguồn ghi khoảng 11 giờ (chu kỳ synodic 11,2 h) (A4) | Sửa số rồi đọc thử |
| T13 Enceladus | 12:09 / 13:00 (−0:51) | **Sửa lời** | 3 câu chỉ dẫn dựng ("Put … on screen") (A5) | Thay 3 câu |
| T14 Cheyava Falls | 11:20 / 11:20 | Đọc thử · Dựng nháp | Chờ duyệt ngoại lệ và tiêu đề | Dựng nháp sau khi duyệt |
| T15 Life → Intelligence | 7:49 / 8:00 (−0:11) | **Sửa lời** | 3 câu chỉ dẫn dựng ("Open an inset for it", "On the next picture…") (A6) | Thay 3 câu |
| T16 Tic Tac | 13:31 / 13:21 (+0:10) | Đọc thử · Dựng nháp (bản stream) | 23 timecode mới đọc từ bản stream. Quy đổi "sixty miles ≈ 97 km" lặp hai câu liền, trong khi nguồn chỉ ghi "miles" (A9) | Đối chiếu master; tùy chọn rút quy đổi |
| T17 Camera | 12:19 / 13:00 (−0:41) | Đọc thử | Phân tích AARO chưa xác minh (không mở được PDF). Footage chính thức lại tính là C (B3) | Tí ghi trang AARO; sửa phân loại |
| T18 Alien Probe | 12:17 / 12:00 (+0:17) | **Sửa lời** | Nguồn [5] ghi sai: arXiv 2403.05161 là bài phản biện của Desch (giả thuyết vi thiên thạch thủy tinh từ đá laterite), không phải bài so sánh với tro than của nhóm thám hiểm. Ch4 thiếu giả thuyết đối chứng này và kết quả Hyung 2025 (A7) | Thêm 2 câu, sửa nguồn, bỏ 1 câu chỉ dẫn dựng |
| T19 Proof | 12:38 / 14:00 (−1:22) | **Sửa lời** | Ch4 có 2 câu chỉ dẫn dựng (A8). Hai bước áp nhất quán cho năm hồ sơ (đạt) | Thay 2 câu; ông chủ chọn mục tiêu thời lượng (C1) |
| T20 Signal Returns | 12:35 / 14:00 (−1:25) | Đọc thử | Tách dữ liệu giả lập khỏi lưu trữ và cách dẫn IAA đều đạt. Thời lượng thấp hơn mục tiêu | Thu thử; ông chủ chọn mục tiêu (C1) |

---

## 2. Lỗi chặn thu

| # | Tập · chương | Lời hiện tại | Thay bằng | Căn cứ |
|---|---|---|---|---|
| A1 | T04 · ch3 (02:23–05:21) | "Keep those decisions separate on the screen." | "*Those are two separate decisions.*" | Chỉ dẫn dựng lọt vào lời (chuẩn bàn giao §2: tách lời thu khỏi chỉ dẫn dựng) |
| A2 | T08 · ch3 (02:11–04:02) | "Keep this plot on its own wavelength axis. The bump in the opening frame came from a measured spectrum of WASP thirty-nine b. The CFC calculation uses a different target and a different observing setup. If we put one on top of the other, the audience could think the model gases were predicted to appear in that measured data. Instead let one figure explain how a transit spectrum is read and the other show the conditions under which a particular industrial molecule might become detectable." | "*The bump we opened with came from a real measurement of WASP thirty-nine b. The CFC calculation models a different planet, observed in a different way. One shows how a transit spectrum is read. The other shows the conditions under which an industrial gas might become detectable.*" Đưa chỉ dẫn tách trục vào cue: *"Plot the CFC model on its own wavelength axis; never overlay it on the measured spectrum."* | Như trên |
| A2b | T08 · ch4 | "Draw a timeline of separate transit windows and fill in just the slices that contribute exposure." | "*Picture the observing time as separate transit windows. Only those slices add to the exposure.*" | Như trên |
| A3 | T11 · ch7 | "Keep those labels distinct when you put the two recommendations next to each other." | "*They answer different questions.*" | Như trên |
| A4 | T12 · ch4 | "Jupiter's magnetic environment sweeps past Europa on a period of about eleven point one hours." | "*Jupiter's magnetic environment sweeps past Europa on a period of about eleven point two hours.*" | Tài liệu National Academies về Clipper ghi chu kỳ synodic 11,2 h và chu kỳ quỹ đạo 85,2 h. NASA ghi "khoảng 11 giờ". Số 85,2 h trong lời đã đúng |
| A5 | T13 · ch3, ch4, ch5 | (1) "Put the analyzed group and the detected subset on screen together." (2) "Put the grain impact diagram back on screen and look at the distinction:" (3) "Keep the measurement and the transport calculation visible in separate lanes." | (1) bỏ câu, chuyển vào cue. (2) "*Here is the distinction:*" (3) "*The measurement and the transport calculation are separate steps.*" | Chỉ dẫn dựng lọt vào lời |
| A6 | T15 · ch2, ch3 | (1) "On the next picture, give Earth and Mars separate roots only after we have made that assumption explicit." (2) "On the scale of the whole diagram, that interval is too narrow to show at ordinary screen resolution. Open an inset for it." | (1) "*From here on, we assume Earth and Mars have separate roots.*" (2) "*On that scale, the stretch with radio technology is too thin to see.*" | Như trên |
| A7 | T18 · ch4 | "Coal fly ash is one proposed terrestrial comparison." (không có đối chứng thứ hai). Cũng ở ch3: "Split those claims across the screen." | Giữ câu tro than, thêm ngay sau: "*Steve Desch proposed a different terrestrial source: microtektites, glassy droplets thrown up by an ancient impact on Earth from weathered laterite rock. A 2025 comparison, with Loeb among its authors, reported that the spherules' element patterns differ from Australasian tektites and microtektites.*" Bỏ câu "Split those claims…". **Sửa Source file:** [5] đổi thành *Desch 2024, "Be,La,U-rich spherules as microtektites of terrestrial laterites", arXiv 2403.05161*. Thêm [6] *Hyung et al. 2025, RNAAS 9, 283*. Thêm nguồn cho phép so sánh với tro than: *Loeb et al. 2024, RNAAS (ad2370), so sánh với chuẩn tro bay NIST SRM1633a*. | Tóm tắt arXiv 2403.05161; RNAAS 2024; Hyung 2025. Chương "A chemical test that can discriminate" phải nêu giả thuyết mặt đất mạnh nhất. Desch 2024 là giả thuyết đó |
| A8 | T19 · ch4 | "The two published figures need their own axes and processing labels. Putting their curves one on top of the other without explaining how each was made would hide part of the dispute." | "*The two teams processed the data differently, and that difference is part of the dispute.*" Tùy chọn thêm cho Venus ở ch5: "*Here step one itself is disputed.*" | Chỉ dẫn dựng lọt vào lời; giữ thang hai bước nhất quán |
| A9 (không chặn) | T16 · ch5 | "…about sixty miles away, roughly ninety-seven kilometres. He described that as a journey of sixty miles, about ninety-seven kilometres, in less than a minute." | "*…about sixty miles away, roughly a hundred kilometres. He described that as a journey of sixty miles in less than a minute.*" | Văn bản của Fravor chỉ ghi "miles", không nói là dặm thường hay hải lý. "Roughly a hundred kilometres" đúng với cả hai cách hiểu (97–111 km) và bỏ được một lần quy đổi lặp |

Sau khi thay, cả tám tập đủ để đọc thử. Mọi câu thay đều ngắn hơn hoặc bằng câu cũ, trừ A7 (+40 từ, khoảng +21 s).

---

## 3. Lỗi chặn dựng

### B1. Cue của 14 tập Unallocated mới ở mức khung, chưa đủ cho người dựng khác

Bằng chứng từ kiểm tự động:

| Dấu hiệu | Số liệu | Chuẩn bị vi phạm |
|---|---|---|
| Độ dài cue | 9–16 cue mỗi tập; trung bình khoảng 51 s mỗi cue (T02 4.3 dài 63 s; T20 6.1 dài 70 s) | Chuẩn bàn giao §4: mỗi vật chứng mới, đổi ý, thẻ chữ hoặc biểu đồ cần chỉ dẫn riêng |
| Loại hình | 12/14 tập có B = 0 (T17, T19 có 8 s). Hình chính thức như Lebofsky Fig. 5 (T02 1.1), Greaves Fig. 1 (T19 1.1), ảnh Galileo (T12 1.1), footage GoFast (T17 2.1, nhãn OFFICIAL VIDEO) đều bị tính là C | Quy tắc 3 (khối giải thích bám vào vật chứng) và quy tắc 8 (phân loại theo cue) |
| Fallback | 13 tập dùng nguyên văn một câu cho mọi cue: "Use an authored diagram of the same comparison with the listed text…" | Chuẩn bàn giao §4: fallback phải cụ thể, có nguồn và nhãn. Với cue vốn đã là đồ họa tự dựng, câu này không phải phương án thay thế |
| Âm thanh | 13 tập lặp "Use the established cleared low bed, or silence" | Chưa có bed nào được "established": không tên tệp, không quyền. Người dựng không thực hiện được |
| Chương thiếu vật chứng | T02 ch2–4, T07 ch2, T10 ch5, T11 ch2, T18 ch5: hơn 2 phút chỉ có nguyên lý | Quy tắc 3–4 |

**Chuẩn đề nghị khi viết lại cue** (áp cho cả 14 tập):
- (1) Mỗi chương có ít nhất một cue B, dùng hình hoặc bảng trong nguồn đã liệt kê, ghi số hình hoặc trang.
- (2) Mỗi cue tối đa khoảng 30 s, hoặc tách cue ở mỗi vật chứng mới.
- (3) Fallback nêu tên hình thay thế cụ thể.
- (4) Cue âm thanh gọi tên tệp bed, hoặc ghi "no music" theo quyết định ở C3.

**Hình cần dùng theo tập** (Tí ghi số hình hoặc trang khi mở nguồn):

| Tập | Vật chứng nên lên hình |
|---|---|
| T02 | Hình phổ động của peryton và hình máy giám sát nhiễu 2,3–2,5 GHz trong Petroff 2015; Lebofsky 2019 Fig. 5 (tính là B) |
| T04 | Ảnh Arecibo và Lovell (Jodrell Bank) có credit; dòng thời gian EQ Pegasi theo Shostak; Sheikh 2021 họ tín hiệu BLC1 (gọi lại T03) |
| T05 | Wright 2018: bảng các khảo sát và hình haystack; tổng 6,0 × 10⁻¹⁸ |
| T07 | Griffith 2015: hình màu WISE với các nguồn đỏ; ảnh Arp 220 |
| T08 | Hình NASA WASP-39 b (B); hình phổ mô hình trong Lin 2014 |
| T10 | Hình khoảng cách phát hiện trong Sheikh 2025; một hình hoặc bảng trong Sagan 1993 |
| T11 | Ba ảnh tàu vũ trụ (B) |
| T12 | Hình dữ liệu từ trường E26 trong Kivelson 2000; ảnh Galileo (B); hoạt hình NASA "Induced Magnetic Field from Europa's Subsurface Ocean" (cần kiểm quyền) |
| T13 | Ảnh chùm phun Cassini; Postberg 2023 Fig. 1; hình INMS trong Waite 2017; hình trong Postberg 2018 |
| T15 | Ảnh đá trầm tích Gale (B) |
| T17 | Footage GoFast và hình NASA tr. 28 (tính là B) |
| T18 | Ảnh mẫu Bennu (B); bản đồ đường kéo và ảnh hạt cầu trong Loeb 2023; hình so sánh trong Desch 2024 |
| T19 | Greaves Fig. 1 và Villanueva Fig. 1 (B); bản in Big Ear; ảnh Cheyava; khung FLIR IR |
| T20 | Bản in Big Ear (B); Méndez Table 4 |

### B2. Khung 0–3 s chưa có dấu vết (quy tắc 2, QUY-TRINH §1.3)

- **T04 cue 1.1:** mở bằng bản đồ tự dựng. Đề xuất: *"Open on a credited photograph of the Arecibo dish with the Lovell Telescope at Jodrell Bank inset; by 00:12 connect two receiver lanes to one candidate. Fallback: authored two-site map labelled ILLUSTRATION."*
- **T05 cue 1.1:** mở bằng minh họa bồn tắm. Đề xuất: *"Open on Wright et al. 2018's survey table with the summed fraction highlighted; switch to the hot-tub analogy, labelled MODEL ANALOGY, on 'like one large hot tub'."*
- 18 tập còn lại đạt mốc 0–3 s. Câu hỏi mở đều kết trước giây 30: dài nhất T01 29,2 s; T11, T13, T18 26,5 s; T17 26,0 s.

### B3. Phân loại B/C và quyền theo cue (quy tắc 8)

- **Sáu tập cũ có giây tính B dưới nhãn minh họa:** T01 111 s (ví dụ 4.6 "Animate the proposed pulse…", B 26 s); T06 100 s; T14 100 s; T16 68 s; T09 51 s; T03 33 s. Tỷ lệ "hình thật" vì vậy đang cao hơn thực tế.
- **Các tập mới tính ngược lại:** hình chính thức bị tính là C (xem B1).
- **Thiếu cột tình trạng quyền** (đã có kèm tệp / đang chờ / không cần) và cột giây có thể thay khi có quyền.
- **D = 0 nhưng vẫn phụ thuộc tệp chưa kiểm:** 23 cue FLIR và GoFast ở T16, và GoFast ở T17, đều ghi "reviewed stream … Confirm against the master" (đúng cách ghi). Tuy vậy, tình trạng chờ kiểm này không hiện trong tổng A/B/C/D. Đề nghị thêm cột *Verification: stream-only* cho các cue này.
- **Fallback cue B của sáu tập cũ:** câu "Use the matching published figure or credited image crop" vẫn phụ thuộc cùng nguồn và cùng quyền với hình chính. Cue nào chưa có quyền thì cần fallback tự dựng cụ thể.
- Tỷ lệ cảnh chỉ có chữ: 0–4,1%, đạt dưới mục tiêu 15%.

### B4. Âm thanh của sáu tập cũ

- Mỗi chương có một cue âm thanh. Mức này **đủ** cho phần lớn các cảnh, vì nguyên tắc là giữ lời dẫn khô và không biến dữ liệu thành âm thanh.
- **Cần neo chi tiết hơn ở bốn chỗ:**
  - T16: chỗ trích hình hoặc tiếng phiên điều trần (cue 3.1–3.8, 5.5). Nếu dùng tiếng nhân chứng, phải có câu neo vào/ra và mức âm.
  - T01: "one light paper transition" cần câu neo cụ thể.
  - T06 và T14: "Bring in / Introduce a low cleared bed" cần tên tệp.
- **Cả 20 tập:** chưa có bed nào được chọn và có quyền (xem C3).

### B5. T01 cue 4.5: sơ đồ chưa giải thích hai lần giản lược

- Hiện cue chỉ có hai nhánh "2007 / 2025" và nhãn "ILLUSTRATION". Lời thu nói hai giá trị đến từ hai lần xử lý khác nhau, và bản 2025 dùng thêm tư liệu lưu trữ của khảo sát để xem lại thang tần số và công suất. Sơ đồ phải cho thấy đúng điều đó. Thay Picture bằng:

```text
Picture + source: One printout feeds two labelled branches. Left: "EHMAN · 1420.4556 MHz · channel centre from the original record" [B]. Right: "MÉNDEZ ET AL. 2025 · 1420.726 ± 0.005 MHz · frequency and power scales revisited with other survey archive material" [C, Table 4]. On "It also narrows the candidate regions without telling us which feed saw the event." shrink two separate sky patches around the two J2000 positions in Table 4; both remain. | Text: SAME RECORD · TWO REDUCTIONS | Label: ILLUSTRATION · values from Ehman [B] and Méndez et al. 2025, Table 4 [C] | Fallback: Two-row table with the same values, wording and credits; two static sky patches.
```

- Câu "channel centre from the original record" cần Tí đối chiếu với báo cáo của Ehman. Nếu báo cáo không nói như vậy, dùng nguyên chữ *"EHMAN · 1420.4556 MHz"*.
- Số trang 7, 11, 14 trong Source của Méndez vẫn **chưa xác minh**. Mục, Eq. 4 và Table 4 thì đúng.

---

## 4. Vì sao Tèo kết luận khác Tí

Commit `9f1a3d6` và `daa9615` ghi "Complete full-length research drafts…" và "resolve narration and cue gaps". Tèo đồng ý phần **lời**: 14 tập dàn ý đã thành bản dài có trục vật chứng thật (peryton, EQ Pegasi, G-HAT III, Lin 2014, Sheikh 2025, Kivelson 2000, Postberg/Waite, IM1, GoFast). Tèo không đồng ý ở hai điểm:

1. **"Cue gaps" chưa được giải quyết cho 14 tập mới.**
   - 13/14 tập có fallback và cue âm thanh lặp nguyên văn.
   - B = 0 cả ở cue mở bằng hình chính thức.
   - Mỗi cue khoảng một phút.
   - Người dựng khác nhận các cue này phải tự chọn vật chứng, tức là tự làm lại phần nghiên cứu hình.
2. **Tám tập vẫn còn lỗi lời phải sửa trước khi thu:** câu chỉ dẫn dựng đọc thành lời (A1–A8), một số đo sai (T12) và một giả thuyết đối chứng bị thiếu (T18).

---

## 5. Đối chiếu nguồn cho các điểm dễ lọt

| Điểm | Kết quả | Căn cứ |
|---|---|---|
| T01 · mở sau khi rút | **Đạt.** 0–3 s: bản in 6EQUJ5. Khoảng giây 6: tín hiệu mạnh. Khoảng giây 16: chỉ một feed bắt được. Câu hỏi kết ở giây 29,2, giữ hình 4 s sau đó. Khoảng dư 0,8 s nên đọc thử để chắc chắn | Đếm từ |
| T04 · EQ Pegasi | **Đạt.** Lời và thẻ chữ bám đúng lời kể của Shostak: Arecibo bắt, Jodrell Bank cũng nhận được, trong khoảng 10 phút vẫn còn khi chĩa kính đi chỗ khác, nhiều khả năng là vệ tinh. Lời không ghi năm, không gán việc chĩa kính cho trạm nào, không nhắc vụ "tín hiệu EQ Pegasi" của người nghiệp dư tháng 10/1998. Source [5] có ghi chú chặn suy diễn. Câu "IAA recommends independent checks across facilities, organisations, instruments and methods" **chưa xác minh nguyên văn** | Shostak, NBC News; SETI League 11/1998 |
| T10 · khoảng 1.000 lần | **Đạt.** "In this comparison… most detectable non-radio signature" kèm "in the beam while it was transmitting"; ch4 nói rõ điều kiện chùm và lịch phát. Khớp tóm tắt Sheikh 2025 (radar phát gián đoạn, nhắm vào thiên thể, vượt đối thủ gần nhất không phải radio khoảng 10³ lần) | arXiv 2502.02614 |
| T12 · phép đo → suy luận → giới hạn | **Đạt về mạch** (Galileo 3/1/2000 → mơ hồ giữa độ dày và độ dẫn → cảm ứng hai chu kỳ → radar → phổ bề mặt; chương nào cũng nêu giới hạn). **Sai số 11,1 h** (A4). REASON chưa được gọi tên trong lời (tùy chọn) | Kivelson 2000; tài liệu Clipper |
| T13 · ba vật chứng | **Đạt.** Phosphate (9/345, Postberg 2023), H₂ (Waite 2017, INMS, có xét nguồn từ thiết bị), hữu cơ phức tạp (Postberg 2018). Mỗi vật chứng có phép đo, suy luận và giới hạn riêng | Nguồn [3]–[5] trong Source |
| T16 · 76 s, IR/TV, RNG | **Đạt.** "The public file runs seventy-six seconds." đặt ở ch3; con số 90 s ở ch4 đã bỏ. Các cue có chữ về khoảng cách dùng khung IR sớm. 23 cue ghi "reviewed stream … Confirm against the master". Đơn vị: 15.000 ft ≈ 4,6 km và 12.000 ft ≈ 3,7 km đúng. "Sixty miles": xem A9 | Văn bản của Fravor: "approximately 90 second video… released by the USG in 2017"; "roughly 60 miles east" |
| T17 · đơn vị, NASA/AARO | **Đạt về đơn vị:** 435 mph ≈ 700 km/h; 13.000 ft ≈ 4 km; 390 m trong 22 s ≈ 40 mph ≈ 65 km/h. NASA và AARO được đặt cạnh nhau, ghi rõ hệ quy chiếu (so với mặt đất hay so với không khí), không gộp số. **Chưa xác minh:** độ cao và khoảng tốc độ đã hiệu chỉnh gió của AARO (không mở được PDF) | NASA UAP tr. 28 |
| T18 · IM1 | **Đạt về mức chắc chắn:** "So far… A lab with no stake… is the test still missing", kèm mốc thời gian. **Lỗi nguồn và thiếu đối chứng** (A7) | arXiv 2308.15623; 2311.07699; 2403.05161 (Desch); Hyung 2025 |
| T19 · hai bước | **Đạt.** Wow!: bước 1 chưa xong, nguồn chưa rõ. BLC1: xong cả hai bước. Cheyava: bước 1 xong, bước 2 còn mở. Tic Tac: bước 1 chưa xong. Venus: tranh luận ngay ở khâu nhận diện; nên gọi tên "step one" (A8) | Câu đã thống nhất ở V0.5.3 |
| T20 · mock và lưu trữ, IAA | **Đạt.** HYPOTHETICAL SCENARIO và MOCK DATA từ khung đầu. Ước tính lưu trữ để riêng, đúng như Méndez Table 4. Gọi lại EQ Pegasi theo câu kể hẹp. Tên tuyên bố đầy đủ trên hình đúng trang SETI Institute; lời thu dùng "the IAA's June 2026 SETI declaration"; "no reply should be sent" kèm câu "That wording describes a recommendation" | Trang SETI Institute |
| T05 · haystack | Tổng 6,0 × 10⁻¹⁸ (lời: "on the order of six times ten to the minus eighteen") **đúng**. Hai dòng ATA (2,5 × 10⁻²¹; 1,9 × 10⁻²⁰) **chưa xác minh** | Wright 2018, phần tổng |
| T08 · CFC | Sao lùn trắng, khoảng 10 lần mức Trái Đất, 1,2 ngày cho CCl₃F và 1,7 ngày cho CF₄ khớp kết quả đã xác minh ở V0.5.1, nay dẫn bài đăng chính thức [3] | Lin 2014 |
| T18 · Lazio arXiv 2606.13797 | **Chưa xác minh** | — |

---

## 6. Mục cần ông chủ duyệt

| # | Mục | Đề xuất của Tèo |
|---|---|---|
| C1 | **Mục tiêu thời lượng mới.** Sáu tập ngắn hơn mục tiêu 13:00 từ 41 đến 51 giây: 04 (12:19), 07 (12:14), 10 (12:12), 12 (12:10), 13 (12:09), 17 (12:19). Hai tập ngắn hơn mục tiêu 14:00 khoảng 1:20: 19 (12:38), 20 (12:35) | **Nhận thời lượng thực tế, không độn thêm.** Cả tám tập vẫn trong khung 12–18 phút của QUY-TRINH, và câu trả lời của từng tập đã đủ. Nếu ông chủ muốn giữ 14:00 cho T19, thêm một chương Venus về các lần quan sát lại sau 2021. Phần này cần Tí mở nguồn trước |
| C2 | Ngoại lệ dưới 12 phút: 05 (8:54), 08 (9:48), 11 (9:04), 14 (11:20), 15 (7:49) | Duyệt theo gói V0.5.3; số thực tế đều trong khoảng ±15 s so với mức đã thống nhất |
| C3 | **Chính sách nhạc nền** cho cả 20 tập | Chọn một trong hai: (a) không dùng nhạc, chỉ lời dẫn và khoảng lặng; (b) một bed có quyền, ghi tên tệp và giấy phép. Đây là điều kiện để cue âm thanh dùng được |
| C4 | Bốn tiêu đề mới (07, 09, 14, 18) | Vẫn chờ duyệt như gói V0.5.3 |
| C5 | Thứ tự viết 17 → 04 → … | Không còn cần, vì cả 20 tập đã có bản dài. Đề nghị đổi thành thứ tự **làm cue**: 02, 18, 19 (vật chứng nhiều, cue hiện thiếu nhất) → 17, 12, 13 → 04, 07, 10 → 05, 08, 11, 15, 20 |

---

## 7. Những gì còn thiếu để bàn giao cả bộ

1. Sửa A1–A8 và đọc thử 20 tập, căn lại mốc theo bản đọc.
2. Viết lại cue cho 14 tập theo B1–B2; sửa T01 cue 4.5.
3. Sửa phân loại B/C cho cả 20 tập; thêm cột tình trạng quyền và cột "verification" cho cue đọc từ bản stream.
4. Đối chiếu T16 và T17 trên master DVIDS (`DOD_110872545`, `DOD_110886776`).
5. Ông chủ quyết C1–C3.
6. Mỗi tập đóng đủ sáu tệp: `kich-ban.md`, lời dẫn sạch, CSV mốc dựng, chapters, SRT tiếng Việt, README. Thêm ZIP `TAT-XX-Video-v1.0-Handoff` và README gói theo QUY-TRINH §3.

---

## Nguồn đối chiếu ở lượt này

- [Tài liệu National Academies về Europa Clipper: synodic 11,2 h, quỹ đạo 85,2 h](https://www.nationalacademies.org/cdn/materials/9fba0b06-7ee1-4f4d-b463-816bf141e973) · [NASA, Induced Magnetic Field from Europa's Subsurface Ocean](https://science.nasa.gov/missions/europa-clipper/europa-clipper-resources/induced-magnetic-field-from-europas-subsurface-ocean)
- [Desch 2024, arXiv 2403.05161](https://arxiv.org/abs/2403.05161) · [Hyung et al. 2025, RNAAS 9, 283](https://digital.library.adelaide.edu.au/server/api/core/bitstreams/2197b1c8-912e-4bf7-b6b6-7f753e338ef5/content) · [Loeb et al. 2024, RNAAS](https://iopscience.iop.org/article/10.3847/2515-5172/ad2370/meta)
- [Văn bản của Fravor, U.S. House, 26/7/2023](https://docs.house.gov/meetings/GO/GO06/20230726/116282/HHRG-118-GO06-Wstate-FravorD-20230726.pdf)
- [Wright et al. 2018, arXiv 1809.07252](https://arxiv.org/pdf/1809.07252)
- [Sheikh et al. 2025](https://arxiv.org/html/2502.02614v1) · [Shostak, NBC News](https://www.nbcnews.com/news/amp/wbna3077998) · [SETI League 11/1998](https://setileague.org/press/pres9811.htm) · [SETI Institute, IAA Declaration June 2026](https://www.seti.org/research/seti-101/protocols-for-an-eti-signal-detection/)
- **Chưa mở được:** AARO GoFast PDF; Lazio 2026; trang bảng ATA trong Wright 2018; số trang của Méndez.
