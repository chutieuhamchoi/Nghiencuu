# The Alien Trail – Review bản biên tập v0.2, kịch bản video nghiên cứu

Người review: Tèo · 10/12/2026 · Bàn giao cho Tí

## 0. Phạm vi và phiên bản đã đọc

- **Bản đọc:** nhánh `edit/tat-scripts-v0.2`, commit `4f5108b11713783aeed98c2e700d324030e75b72` (10/12/2026 20:28 +07, “Expand episode 03 and reconcile source and scene references”). So với `main` @ `76ef81d`. Diff có hai commit: `a06c219` (đoạn mở mới cho cả 20 tập, phát triển Tập 01) và `4f5108b` (phát triển Tập 03, đối chiếu nguồn).
- **Dữ liệu:** `RESEARCH_SCRIPTS` trong `the-alien-trail/index.html`. Cả 20 tập ghi `v0.2 editorial draft · 14:00 target · Timing provisional`.
- **Đối chiếu:** báo cáo v0.1 (mục C, D) và [QUY-TRINH.md](https://github.com/chutieuhamchoi/Nghiencuu/blob/main/the-alien-trail/QUY-TRINH.md) phiên bản 1.0.
- **Ngoài phạm vi:** Short AI. Em chưa sửa repo.
- **Cách tính thời lượng:** chỉ đếm Narration, 145 từ/phút.

| Tập | Narration v0.1 | Narration v0.2 | Ước đọc v0.2 |
|---|---|---|---|
| 01 | 380 | 1.517 | ~10:28 |
| 03 | 286 | 1.502 | ~10:22 |
| 02, 04–20 | 263–314 | 298–405 | ~2:03–2:48 |

Tập 01 và 03 đã đủ khung chữ cho bản thu khoảng 12–14 phút, khi tính cả các khoảng dừng hình. 18 tập còn lại mới tăng 30–130 từ, chủ yếu do đoạn mở mới và các câu được nối thêm vào cuối đoạn cũ.

**Mức ưu tiên:** P0 = sai hoặc dễ gây hiểu nhầm về bằng chứng, phải sửa trước khi cập nhật `main` · P1 = ảnh hưởng rõ đến mạch điều tra, lời dẫn hoặc khả năng dựng · P2 = câu chữ, nhịp, trình bày.

---

## 1. Bảng phát hiện

### 1a. Đã kiểm chứng bằng nguồn em mở trong lượt này

| Tập | Mốc / chương | Mức | Phát hiện | Sửa thế nào | Nguồn |
|---|---|---|---|---|---|
| 17 | Source file [1], [2] | **P0** | Số trang in bị lệch một trang. Ghi “printed p. 29 (PDF p. 30)” và “printed pp. 30–31 (PDF pp. 31–32)”. Em mở PDF: GoFast nằm trên trang có số in **28**, là trang **30/36** của trình đọc PDF. “Data on UAP / Status of Existing Data” bắt đầu ở trang in **29** (PDF 31). “Collecting New Data / Multisensor platforms” ở trang in **30** (PDF 32). | [1] → “GoFast example, printed p. 28 (PDF p. 30)”. [2] → “Data on UAP and Collecting New Data, printed pp. 29–30 (PDF pp. 31–32)”. Giữ link `#page=30` và `#page=31`. Quy tắc: số trang PDF = số in + 2. | [NASA UAP Independent Study Team Final Report](https://science.nasa.gov/wp-content/uploads/2023/09/UAP-Independent-Study-Team-Final-Report.pdf), đã mở trong trình xem PDF |
| 14 | 03:10–06:10 và đoạn mở | P1 | “the U.S. Congress declined to fund NASA's existing Mars Sample Return program” đúng ý nhưng chưa đúng văn bản. Bản giải trình dùng câu “does not support the existing Mars Sample Return (MSR) program”, đồng thời cấp $110 triệu cho dòng Mars Future Missions, gồm cả công nghệ MSR đang làm dở. Viết “declined to fund” mà bỏ vế sau dễ khiến khán giả hiểu là mọi việc đã dừng hẳn. | Dùng đoạn thay thế ở mục 6.3. | [Space.com](https://www.space.com/astronomy/mars/experts-push-back-against-cancellation-of-nasas-mars-sample-return-project), [Live Science](https://www.livescience.com/space/mars/nasas-mars-sample-return-is-dead-leaving-china-to-retrieve-signs-of-life-from-the-red-planet) |
| 14 | 06:10–09:20 | P1 | Đoạn em đề xuất ở v0.1 (“Without life, the same reactions usually need high temperatures or acidic water, and the Bright Angel rocks show no sign of either”) **bỏ sót con đường phi sinh học thứ ba**. Theo JPL, hợp chất hữu cơ có thể tham gia phản ứng ở nhiệt độ thấp, và hiện chưa biết điều đó có xảy ra không. Câu hiện tại nói mạnh hơn bằng chứng. Lỗi này từ đề xuất của Tèo. | Thay bằng chương mẫu ở mục 6.3. | [JPL, 10/9/2025](https://www.jpl.nasa.gov/news/nasa-says-mars-rover-discovered-potential-biosignature-last-year/) |
| 03 | 03:10–06:10 | P1 | “The companion analysis reports a first detection near 982.0024 megahertz.” Phần văn bản em đọc được của Sheikh et al. ghi “982.002 MHz”. Con số 982.0024 có thể nằm trong Table 1 nhưng em chưa thấy. | Viết “near 982.002 megahertz” cho đến khi Tí mở Table 1 và đối chiếu. | [Sheikh et al. 2021](https://www.nature.com/articles/s41550-021-01508-8), mục Initial investigation |
| 03 | 06:10–09:20 | P1 | Chương “The family” chưa có số liệu, dù bài gốc có đủ: 36 trong 111 tín hiệu khớp là “lookalike”, thêm 27 lookalike đối xứng (drift âm), các khoảng cách là bội của 133,33 MHz, hai chuỗi khớp dao động đồng hồ 2,000004 MHz (Fig. 5). | Thay đoạn theo mục 5.2. | Như trên, mục Intermodulation analysis, Fig. 4–5 |
| 03 | 09:20–12:30 | P1 | Chưa nhắc các lần quan sát lại: 19, 26 và 30/11/2020, rồi 29/4–3/5/2021. Đây là ví dụ thật về “lần nhìn thứ hai”, nối sang Tập 04. | Thêm hai câu theo mục 5.2. | Như trên |
| 01 | 06:10–09:20 | P1 | Kịch bản trích số liệu của Méndez et al. 2025 (1420,726 ± 0,005 MHz; ≥ 256 ± 63 Jy) nhưng bỏ qua kết luận chính của bài: tác giả nghiêng về nguồn gốc thiên văn và đã loại trừ hài bậc hai, bậc ba của các đài UHF kênh 14, 53, 54. Đã nêu số liệu thì cũng phải nêu lập trường của bài để cân bằng. | Thêm đoạn ở mục 5.1. | [Méndez et al. 2025, mục VI–VIII](https://arxiv.org/html/2508.10657v1) |
| 01 | 00:30–03:10 | P1 | “The narrower width of the peak measures something else. When Ehman fitted the pattern…” còn mơ hồ. Ehman nói rõ 37 giây là độ rộng nửa công suất của chùm tia, không phải thời lượng tín hiệu, và có người đã hiểu nhầm. | Thay câu theo mục 5.1. | [Ehman, mục Intermittency, Duration, and Modulation](https://bigear.org/Wow30th/wow30th.htm) |
| 16 | 03:10–06:10 | — | Đã kiểm chứng: Fravor viết rằng tổ bay chuẩn bị cất cánh khi nhóm anh về tàu Nimitz, và “It was that crew that took the now famous approximately 90 second video”. Câu hiện tại trong kịch bản đúng. | Giữ nguyên. Em chưa xác nhận được chi tiết này nằm ở trang 2 như Source ghi; Tí mở PDF để chốt số trang. | [Fravor, written statement, 26/7/2023](https://docs.house.gov/meetings/GO/GO06/20230726/116282/HHRG-118-GO06-Wstate-FravorD-20230726.pdf) |
| 16 | 00:30–03:10 | P1 | Fravor viết video được “released by the USG in 2017”. Tuyên bố DoD lại nói video lưu hành sau các lần phát tán **không được phép** năm 2007 và 2017, và chỉ được phát hành chính thức ngày 27/4/2020. Nếu dùng lời Fravor, phải nói rõ hai mốc này. | Câu mẫu ở mục 6.4. | [ABC dẫn tuyên bố DoD](https://abc7.com/science/pentagon-declassifies-navy-videos-that-shows-ufos/6134626/) |
| 04 | 00:30–03:10 | — | Đã kiểm chứng: Jodrell Bank là trạm thứ hai cho phần tần số thấp 1.200–1.750 MHz của Phoenix tại Arecibo (10/1998–3/2004). | Giữ nguyên. Có thể thêm Green Bank 140 ft (10/1996–4/1998) với trạm phụ ở Woodbury, Georgia. | [SETI Institute, Project Phoenix](https://www.seti.org/research/seti-101/project-phoenix/) |
| 06 | Source file / 00:00 | P1 | Đường cong ánh sáng Kepler ở đoạn mở ghi “redrawn from Boyajian et al.”, nhưng nguồn [1] là bài **2018** (các lần sụt sau Kepler). Đường cong Kepler nằm trong Boyajian et al. **2016**, MNRAS 457, 3988. | Thêm [4] Boyajian et al. 2016 và sửa nhãn thành “Redrawn from Boyajian et al. 2016”. | [Boyajian et al. 2016](https://academic.oup.com/mnras/article/457/4/3988/2589003) |
| 14 | 03:10–06:10 | P2 | Số thứ tự mẫu không thống nhất giữa các nguồn: photojournal NASA 2024 gọi lõi này là mẫu đá thứ 22; trang SVS gọi Sapphire Canyon là mẫu thứ 25 (đếm mọi loại mẫu). | Không đọc số thứ tự trong lời dẫn. | [PIA26368](https://science.nasa.gov/photojournal/perseverance-finds-a-rock-with-leopard-spots/), [NASA SVS](https://svs.gsfc.nasa.gov/31352) |

### 1b. Còn chờ nguồn, không đưa vào Narration cho đến khi mở được

| Tập | Mốc | Mức | Điểm cần kiểm | Việc của Tí |
|---|---|---|---|---|
| 14 | Source [3] | P1 | Congressional Record 8/1/2026, “p. H264”. Em chỉ mở được phần đầu bản giải trình (H255–H263), chưa tới mục NASA. | Mở PDF trên govinfo, tìm “Mars Sample Return”, ghi đúng trang H. |
| 14 | Source [2] | P1 | Hurowitz et al. 2025 (Nature): trang báo lỗi khi em mở. Chi tiết khoáng vật trong mục 6.3 đang dựa trên JPL và NASA. | Mở bản PDF, ghi Fig. cho vivianite/greigite và cho phần thảo luận phi sinh học. |
| 03 | Opening, 03:10 | P1 | Fig. 1 của Smith et al. 2021: chưa kiểm giấy phép. Sheikh et al. 2021 đã xác nhận CC BY 4.0. | Kiểm giấy phép Smith et al.; nếu không mở, dựng lại từ dữ liệu BL Open Data. |
| 12 | Source [2] | P2 | Kivelson et al. 2000, “decisive January 3, 2000 flyby”: em chưa mở PubMed. | Đối chiếu tóm tắt. |
| 19 | 06:10–09:20 | P2 | “Recalibration changed what could be claimed from the ALMA data” mới là tóm tắt, chưa có nguồn cụ thể. | Dẫn đúng bản đính chính của Greaves et al. hoặc thông báo ALMA. |
| 09 | 06:10–09:20 | P1 | Bialy & Loeb: phần tóm tắt em đọc được không có chữ “artificial”, chỉ nói “light probes designed for interstellar travel”. | Giữ cách diễn đạt trong chương mẫu ở mục 6.2, hoặc trích đúng câu trong PDF. |

---

## 2. Bốn lỗi P0 của v0.1

| P0 | Trạng thái | Ghi chú |
|---|---|---|
| Tập 01, hai loa Big Ear | **Đã xử lý đúng** | “about three minutes later” và nhãn “about 172 seconds apart” khớp Ehman (172,37 s). Câu về hai chiều thời gian (“If the first feed saw the signal… If the second feed saw it…”) đúng và hay. |
| Tập 12, Galileo và Europa Clipper | **Đã xử lý đúng** | Đoạn mở và chương 2 ghi Galileo; Clipper “due at Jupiter in April 2030”. Còn hai câu trùng ý ở chương 4 (xem mục 3). |
| Tập 17, trang PDF GoFast | **Chưa đúng** | Số trang PDF đúng, số trang in lệch một. Xem bảng 1a. |
| Tập 18, credit Lazio | **Đã xử lý đúng** | “Lazio, Solar System Technosignatures, arXiv:2606.13797 (2026)”. |

---

## 3. Đoạn mở 3–15–30 của 20 tập

Cả 20 đoạn mở đều dài 64–70 từ, đọc khoảng 26–29 giây, nên câu hỏi điều tra rơi vào 0:25–0:29. Nhịp chữ đã đạt. Hai lỗi chung về chỉ dẫn dựng:

- **P1 – Trường On-screen text bị dùng để mô tả cảnh.** Ở 18/20 tập, dòng On-screen của đoạn mở là ghi chú sản xuất, không phải chữ hiện lên hình. Ví dụ Tập 07: “WISE survey measurements or published G-HAT catalog, redrawn from Griffith et al.”; Tập 12: “Credited Galileo image of fractured Europa”. Cần tách thành chữ hiện trên hình (ví dụ `Galileo · Europa · 1990s`) và dòng credit riêng.
- **P2 – Câu Visual sinh theo mẫu bị lỗi ngữ pháp:** “By 00:15 show highlight…”, “show put access…”, “show switch explicitly…”, “show separate the sensor…”, “Boyajian et al..”, “Griffith et al..”, “Greaves et al. and Villanueva et al..”. Tập 07 còn có câu không phải hình (“show infrared-bright galaxies also have natural heat sources”).

| Tập | Thứ lên hình ở 0:03 | Loại | Đánh giá | Tư liệu đề xuất |
|---|---|---|---|---|
| 01 | Bản in Big Ear có chữ Wow! | Phép đo gốc | Tốt | — |
| 02 | Ảnh kính Green Bank | Ảnh bối cảnh | **Thay** | Waterfall thật từ BL Open Data hoặc hình ví dụ nhiễu trong Price et al. (arXiv 1906.07750), dựng lại kèm “Redrawn from Price et al.” |
| 03 | Waterfall BLC1 dựng lại từ Smith Fig. 1 | Phép đo | Tốt | Kiểm giấy phép (mục 1b) |
| 04 | Ảnh Arecibo và Jodrell Bank | Ảnh bối cảnh | **Thay hoặc rút** | Giữ ảnh 2–3 giây, rồi đến 0:12 chuyển sang hình thật về lần nhìn lại BLC1 năm 2020 trong Sheikh et al. (CC BY 4.0) |
| 05 | So sánh khảo sát, dựng lại từ Wright et al. | Phép đo đã công bố | Tốt | Đoạn mở và chương 2 đều nói “bồn tắm nước nóng” (xem mục 7) |
| 06 | Đường cong Kepler | Phép đo | Tốt | Sửa nguồn thành Boyajian 2016 |
| 07 | Danh mục G-HAT / WISE | Phép đo | Tốt | — |
| 08 | Phổ WASP-39 b của Webb | Phép đo | Tốt | — |
| 09 | Ảnh ghép ESO eso1737d | Quan sát thật | Đạt | Đến 0:15 nên lên đồ thị phần dư quỹ đạo, dựng lại từ Micheli et al. 2018 |
| 10 | Ảnh Galileo về Trái Đất | Quan sát thật | Đạt | Đến 0:15 lên phổ hoặc tín hiệu radio trong Sagan et al. 1993, dựng lại vì hình gốc thuộc Nature |
| 11 | Ba ảnh Europa, Enceladus, Jezero | Ảnh bối cảnh | Chấp nhận (P2) | Tập này là tập luận đề nên dùng được |
| 12 | Ảnh Galileo về Europa | Quan sát thật, không phải phép đo then chốt | **Bổ sung** | Đến 0:15 phải có đồ thị từ trường đảo chiều, dựng lại từ Kivelson et al. 2000 |
| 13 | Ảnh cột phun của Cassini | Quan sát thật | **Bổ sung** | Đến 0:15 lên phổ khối CDA hoặc INMS, dựng lại |
| 14 | Ảnh Cheyava Falls | Quan sát thật, chính là bằng chứng | Tốt | Dùng bản có chú thích PIA26368, credit NASA/JPL-Caltech/MSSS |
| 15 | Toàn cảnh Gale của Curiosity | Ảnh bối cảnh | Chấp nhận (P2) | Nếu đưa vụ ALH84001 vào, ảnh SEM của NASA 1996 mạnh hơn (chưa kiểm quyền) |
| 16 | Clip FLIR tháng 11/2004 | Bản ghi cảm biến | Tốt | Dùng bản DoD/NAVAIR |
| 17 | Clip GoFast | Bản ghi cảm biến | Tốt | — |
| 18 | Mẫu Bennu trong phòng lưu mẫu | Quan sát thật | Tốt | — |
| 19 | Phổ Sao Kim, dựng lại | Phép đo | Tốt | Thêm “2020” và “2021” lên hai panel |
| 20 | Bản in Big Ear, rồi cảnh báo giả định | Phép đo + mô phỏng có nhãn | Tốt | — |

---

## 4. Cầu nối, trùng lặp, chỉ dẫn dựng, tần số, MSR và nhãn

### 4.1 Cầu nối

| Cầu nối | Trạng thái | Ghi chú |
|---|---|---|
| 01 → 20 | **Đạt** | Tập 01 cài chữ Wow! viết tay ở đoạn mở và hỏi “If the signal returned tonight…” ở lời kết. Tập 20 mở bằng “Jerry Ehman's handwritten reaction”. |
| 02 → 03 | **Đạt** | Lời kết Tập 02 không còn tiết lộ kết quả. |
| 15 → 16 | **Đạt** | Câu chuyển từ bằng chứng do nhiệm vụ thu thập sang bằng chứng do người khác báo cáo rất tốt. |
| 03 → 04 | Đạt | Câu hỏi cuối Tập 03 dẫn đúng sang Tập 04. |
| 16 → 17 | P2 | Chương 4 Tập 16 nay chỉ còn 40 từ và giao hẳn câu hỏi cho Tập 17. Ý đúng, nhưng chương bị trống (xem mục 6.4). |

### 4.2 Trùng lặp

- **02/03/19:** Đã tách. Tập 19 chuyển sang phosphine Sao Kim; Tập 02 dùng nguồn Price/Lebofsky. Chương 4 Tập 02 vẫn dạy phép thử ON/OFF trùng chương 3 Tập 03. Chấp nhận được, vì 02 giảng nguyên lý còn 03 áp vào dữ liệu thật.
- **04/05/20:** Còn trùng một phần. Tập 20 chương 3 đã rút gọn tốt (“As we saw earlier, silence is informative only when…”). Nhưng **chương 4 Tập 20 chép gần nguyên văn đoạn tần số của Tập 01** (P1). Rút thành một câu gọi lại cộng hai tọa độ, xem mục 7.
- **Trùng trong cùng tập (P1):** sửa v0.2 chủ yếu là nối câu mới vào cuối đoạn cũ, nên nhiều đoạn nói một ý hai lần:
  - Tập 05: “bồn tắm nước nóng” ở cả đoạn mở lẫn chương 2.
  - Tập 06 chương 4: “During the measured dips… depended on the filter” rồi ngay sau là “Across the four dips of 2017, the star faded more in blue…”.
  - Tập 09: cánh buồm xuất hiện ở đoạn mở, rồi chương 4 có cả “A pressure-driven or engineered proposal…” lẫn “In 2018, Shmuel Bialy and Avi Loeb…”.
  - Tập 12 chương 4: “To connect it to the ocean…” và “To link that material to the ocean below…”.
  - Tập 14: đoạn mở đã nói lõi mẫu nằm lại trên Sao Hỏa, chương 3 nói lại.
  - Tập 04: đoạn IAA bị nối vào chương 5, trong khi đúng chỗ là chương 2.

### 4.3 Câu dạng mệnh lệnh hoặc chỉ dẫn dựng còn trong Narration (P1)

| Tập | Chương | Câu hiện tại | Thay bằng |
|---|---|---|---|
| 02 | 03:10 | “Ask whether the drift follows a consistent sky direction in a different observation.” | “The next question is whether the drift follows the same direction on the sky in a separate observation.” |
| 04 | 00:30 | “Save each team’s raw data and processing history before combining results.” | “That only works if each team keeps its raw data and processing history separate until the results are compared.” |
| 04 | 03:10 | “Compare residuals with the measurement uncertainties.” | “What is left over after that correction has to be compared with the uncertainty of each measurement.” |
| 04 | 09:20 | “Establish what the second instrument could have recovered before treating its silence as evidence.” | “Its silence counts as evidence only once we know what it could have recovered.” |
| 06 | 09:20 | “Measure future dips the same way… Look for infrared emission under explicit assumptions…” | “Future dips can be measured the same way, to see whether the colour pattern holds. Infrared observations can test how much warm material is present, provided the assumptions about its temperature and position are stated.” |
| 07 | 09:20 | “State the limits with the model.” | “A result like this is only as general as the model behind it.” |
| 08 | 00:30, 06:10 | “Compare the star during a transit…”, “Fit the spectrum without the proposed compound…” | “Astronomers compare the star during a transit with the star outside it.” / “One test is to fit the spectrum without the proposed compound and see what changes.” |
| 18 | 03:10, 09:20 | “Compare ordinary aerospace materials…”, “Keep part of the object intact…” | “Investigators would compare it with ordinary aerospace materials and known debris first.” / “Part of the object would be kept intact for tests nobody has thought of yet.” |
| 19 | 03:10 | “Ask whether the measurements share clocks, processing or environmental interference.” | “The question is whether the measurements share clocks, processing or interference.” |
| 01 | 12:30 | “For the end of the season, keep the Big Ear printout in mind.” | Câu này hướng về khán giả, chấp nhận được (P2). |

### 4.4 Hai giá trị tần số Wow!

Tập 01 và 20 đều hiện đủ “Ehman: 1420.4556 MHz · Méndez et al. 2025: 1420.726 ± 0.005 MHz” và đọc lưu lượng là giới hạn dưới “about 256 janskys… uncertainty of 63”. Cả hai con số khớp mục VI–VII của bài 2025. **Đạt.** Đề xuất bổ sung hai tọa độ vào On-screen của Tập 20: RA 19h25m02s ± 3s (loa dương) và RA 19h27m55s ± 3s (loa âm), Dec −26°57′ ± 20′ (J2000), theo mục V và Fig. 1 của Méndez et al. 2025.

### 4.5 Ngân sách Mars Sample Return

Xem bảng 1a. Câu thay thế ở mục 6.3.

### 4.6 Nhãn Illustration / Simulation / Reconstruction (P1)

Các cảnh mà Visual hoặc Edit development mô tả hình tổng hợp, giả lập, mô hình hay dựng lại, nhưng On-screen text chưa có nhãn:

- **01:** ch.5 (gói dữ liệu giả định) → `Mock data`
- **02:** ch.2 (waterfall tổng hợp) → `Simulation`; ch.3 (hai hoạt hình drift) → `Illustration`
- **03:** ch.2 (bản chép sổ quan sát) → `Facsimile` hoặc `Reconstruction`; ch.4 (các lookalike) → `Redrawn from Sheikh et al. 2021, Fig. 4–5`
- **04:** ch.2, ch.3 (bản ghi giả) → `Mock data`
- **05:** ch.4 (lịch phát) → `Illustration`; ch.5 → `Redrawn from Wright et al. 2018`
- **06:** ch.3 (ba mô hình) → `Model`; ch.5 → `Schematic`
- **07:** ch.3–5 → `Model`
- **08:** ch.4 → `Simulation`
- **09:** ch.2 (quỹ đạo) → `Illustration · Based on astrometric fit`
- **10:** ch.3 (búp sóng) → `Illustration`; ch.4 → `Model`
- **11:** ch.4 → `Hypothetical`
- **12:** ch.3 (radar tổng hợp) → `Simulation`; ch.5 → `Model`
- **13:** ch.5 → `Proposed · Illustration`
- **15:** ch.2 → `Hypothetical`
- **17:** ch.2 → `Simulation`
- **18:** ch.2, ch.5 → `Mock`
- **20:** ch.2–4 → `Exercise · Mock data`

---

## 5. Tập 01 và 03 đọc như bản chuẩn bị thu

### 5.1 Tập 01 · The Wow! Signal (1.517 từ)

Mạch điều tra chặt, giọng kể tốt, hai lỗi lớn của v0.1 đã sửa đúng. Ba việc còn lại: một câu mơ hồ, phần cân bằng gắn với bài 2025, và mốc dựng cho các chương dài.

1. **P1 · 00:30–03:10 · Câu mơ hồ về độ rộng chùm tia.** Câu hiện tại: “The narrower width of the peak measures something else. When Ehman fitted the pattern of rise and fall, part of the question was whether it looked like the response the telescope would give as a compact source drifted through its most sensitive region. A broad time window and a width measured around the peak can both describe the same set of readings.”

   > There is a second number people sometimes confuse with that one. Big Ear's beam was about thirty-seven seconds wide at half its peak sensitivity. That figure describes the telescope, not the signal. Ehman's point was that the six readings rise and fall the way a compact source would, if it drifted through a beam of exactly that shape.

2. **P1 · 06:10–09:20 · Thiếu lập trường của bài 2025.** Chèn sau câu “It also narrows the candidate regions without telling us which feed saw the event.”:

   > The authors go further than revising numbers. They argue that the signal more likely had an astrophysical origin than a source on Earth, and they checked one obvious suspect: they found no television transmitter whose harmonics would land on the hydrogen line. That is a conclusion about probabilities. It still leaves the source itself unidentified.

3. **P2 · 12:30–14:00 · Câu khó nghe.** Câu hiện tại: “Decades of scrutiny have left the original printout recognizable. We can read the six marks, see how the numbers were generated and hear why a later team might choose different values for the same observation.”

   > Nearly fifty years later, the printout still holds up to scrutiny. We can read the six marks, explain how the machine produced them and follow why a later team arrived at different values for the same event.

4. **P2 · 09:20–12:30 · Lặp ý.** “two possible positions” được nói ở ch.3, ch.5 và lời kết. Bỏ câu “Two separately identified receiver outputs would have given us a way to assign the detection to a feed.” ở ch.5, vì ch.3 đã nói đủ.

**Mốc dựng cho Tập 01** (ước theo 145 từ/phút). Ghi vào từng chương để người dựng bám theo:

- **00:30–03:10:** 00:30 toàn trang bản in · 00:55 khoanh cột kênh · 01:15 bảng mã 0–9, A–Z (`Diagram`) · 01:45 sáu cột tín hiệu/nhiễu, U ≈ 30 · 02:15 “12 s × 6 = 72 s” · 02:35 nhãn “Beam width ≈ 37 s” · 02:50 khe kênh 10 kHz
- **03:10–06:10:** 03:10 hoạt hình cửa sổ/đèn đường (`Illustration`) · 03:50 hai loa, Trái Đất quay · 04:30 lần đi qua thứ hai bị thiếu (giữ nhịp im) · 05:10 hai vùng trời
- **06:10–09:20:** 06:10 vạch hydro · 06:50 hai giá trị tần số trên hình · 07:30 thẻ giả thuyết đám mây hydro (`Proposed mechanism`) · 08:10 thẻ máy phát và thẻ nhiễu mặt đất · 08:50 tóm tắt điều mỗi giả thuyết phải giải thích
- **09:20–12:30:** 09:20 gỡ dần lớp chú thích · 10:20 gói dữ liệu hiện đại (`Mock data`) · 11:30 chia đôi khung hình: 1977 và hôm nay

### 5.2 Tập 03 · The Signal from the Direction of Proxima (1.502 từ)

Phần phát triển dựa sát hai bài gốc và giới hạn kết luận đúng mức (“Interference supported · Device unresolved”). Còn thiếu số liệu ở hai chương giữa, có một con số chưa đối chiếu được, và vài câu độn.

1. **P1 · 03:10–06:10 · Con số tần số.** Câu hiện tại: “The companion analysis reports a first detection near 982.0024 megahertz.” → “The companion analysis places the signal near 982.002 megahertz.” (Mở Table 1 rồi mới thêm chữ số.)

2. **P1 · 00:30–03:10 · Thiếu thời lượng quan sát.** Thêm sau câu “Smith's team found the event in observations from April twenty-ninth.”:

   > Over the campaign, Parkes spent about twenty-six hours on Proxima. BLC1 was the first signal in Breakthrough Listen's search to pass every one of its initial tests.

   Nguồn: [Scientific American](https://www.scientificamerican.com/article/a-mysterious-alien-beacon-was-actually-a-false-alarm/). Câu độn có thể bỏ: “The observers knew that before they searched the data.”

3. **P1 · 06:10–09:20 · Đưa số liệu vào chương “The family”.** Thay đoạn từ “The team found frequency relationships consistent with intermodulation…” đến “…made an explanation tied only to Proxima less credible.” bằng:

   > The numbers are what made the case. Out of a hundred and eleven automated matches, thirty-six looked like BLC1, and twenty-seven more looked like its mirror image, drifting the other way. Their positions were not random. One set was spaced by multiples of 133.33 megahertz. Two sequences lined up with a clock oscillator running at almost exactly two megahertz, one of the most ordinary components in human electronics. And some of these relatives appeared in scans pointed away from Proxima.

   On-screen: `36 lookalikes · 27 mirrored · Redrawn from Sheikh et al. 2021, Fig. 4–5 (CC BY 4.0)`.

4. **P1 · 09:20–12:30 · Thêm lần nhìn lại.** Chèn trước câu “Consider the decision a future observer faces…”:

   > The team also went back to the sky. Parkes observed Proxima again in November 2020 and in April and May 2021. BLC1 did not return. On its own, that silence would have proved little. Next to the family of lookalikes, it fit the same story.

5. **P2 · 03:10–06:10 · Lặp ý.** “The observations were made with the same dish.” và “The initial check was doing its job.” không thêm thông tin; bỏ được khoảng 25 từ.

**Mốc dựng cho Tập 03:**

- **00:30–03:10:** 00:30 lịch chiến dịch 29/4–4/5/2019 · 01:10 trục tần số/thời gian · 01:50 vết chéo hẹp · 02:30 nhãn `BLC1 = Breakthrough Listen candidate 1`
- **03:10–06:10:** 03:10 ba panel ON/OFF (`Redrawn from Smith et al. 2021, Fig. 1`) · 04:20 panel ON bị trống · 05:10 tần số 982.002 MHz
- **06:10–09:20:** 06:10 dải băng rộng · 06:50 lần lượt các lookalike · 07:40 lookalike đối xứng · 08:20 lưới khoảng cách 133,33 MHz và 2 MHz
- **09:20–12:30:** 09:20 chia hai thẻ cơ chế/thiết bị · 10:20 các lần quan sát lại 2020–2021 · 11:20 chuỗi kiểm tra từ lúc gắn cờ đến kết luận nhiễu

---

## 6. Đề xuất viết tiếp các tập ưu tiên: 06, 09, 14, 16

Mỗi tập gồm đề cương bốn chương giữa và đoạn kết, kèm một chương mẫu 300–350 từ. Chương mẫu chỉ dùng chi tiết đã kiểm chứng; chi tiết “chưa xác minh” nằm ngoài lời dẫn.

### 6.1 Tập 06 · The Star That Kept Dimming

| Chương | Câu hỏi | Hiện vật / phép đo | Dữ kiện có nguồn | Câu chuyển |
|---|---|---|---|---|
| 00:30–03:10 · The Kepler record | Ngôi sao này khác thường ở chỗ nào? | Đường cong Kepler, `Redrawn from Boyajian et al. 2016` | Các lần sụt không theo chu kỳ, tới khoảng 20%, kéo dài 5–80 ngày; tình nguyện viên Planet Hunters phát hiện, sự kiện đầu sâu 0,5%, dài 4 ngày, bị gọi là “bizarre”; sao F3, không có dư hồng ngoại đáng kể ([Boyajian 2016](https://boris.unibe.ch/102319/1/stw218.pdf); [LSU](https://repository.lsu.edu/physics_astronomy_pubs/417)) | “The authors' best guess was a swarm of comet fragments. Others put a stranger idea on the list.” |
| 03:10–06:10 · A list that included aliens | Mỗi giả thuyết dự đoán điều gì? | Bảng các nhóm giả thuyết (`Model`) | Boyajian 2016 nghiêng về mảnh vỡ sao chổi từ một lần vỡ duy nhất; Wright & Sigurðsson 2016 liệt kê các nhóm lời giải, trong đó có cấu trúc nhân tạo (danh mục chi tiết **chưa xác minh**, Tí mở bài [2]) | “To separate them, astronomers needed the star to dim again, and a measurement that the ideas disagree about.” |
| 06:10–09:20 · Follow the colors | Phép đo đa màu phân xử thế nào? | Phép đo đa băng 2017, `Redrawn from Boyajian et al. 2018; Bodman et al.` | Xem chương mẫu | “So where could that much dust come from, and would it leave a warm glow?” |
| 09:20–12:30 · Heat and the long fade | Còn phép đo nào ràng buộc thêm? | Phân bố năng lượng phổ, đường cong mờ dần dài hạn | Kepler: không có dư hồng ngoại đáng kể (Boyajian 2016); phần mờ giữa các lần sụt cũng phụ thuộc màu và đổi theo thời gian ([Bodman et al.](https://arxiv.org/abs/1806.08842)); màu của phần mờ dài hạn chưa được ràng buộc ([Boyajian 2018](https://arxiv.org/abs/1801.00732)) | Dẫn sang câu hỏi nhiệt thải ở Tập 07 |
| 12:30–14:00 · Kết | — | Đường cong Kepler cạnh dữ liệu đa màu | Kết luận có giới hạn: các lần sụt 2017 phù hợp bụi mỏng; nguồn của bụi chưa rõ; giả thuyết cấu trúc không còn cần thiết nhưng chưa bị loại tuyệt đối. Dữ liệu còn thiếu: hồng ngoại theo thời gian, các lần sụt sau, đo đa màu. | “If a structure really did collect starlight, where would that energy go?” |

**Chương mẫu · 06:10–09:20 · Follow the colors** (333 từ)

> In May 2017, the star started to fade again, and this time astronomers were ready. A network of observers, professional and amateur, had been monitoring it, and over the rest of the year they caught four main dips. The team gave them names: Elsie, Celeste, Skara Brae and Angkor. None came close to the deepest events Kepler had seen. Each removed only about one to two and a half percent of the starlight, over several days to a few weeks. But depth was not the measurement that mattered. This time, the light was recorded through several color filters at once.
>
> Here is why that matters. An opaque object — a solid panel, a planet, a giant structure — blocks light the way a hand blocks a flashlight. It takes away the same fraction of blue light as red light. Very small dust grains behave differently. They scatter and absorb short, blue wavelengths more effectively than long, red ones. So if fine dust is in the way, the star should fade more in blue than in red.
>
> That is what the filters showed. During the 2017 dips, the dimming was not gray. Tabetha Boyajian and her colleagues concluded that the data were inconsistent with optically thick material, the kind a solid structure would be. Instead, the measurements fit an occulter made mostly of ordinary dust, much of it thin enough for light to pass through, with grains far smaller than a micron. A later analysis led by Eva Bodman found the same color dependence in all four dips. It also found that the slow fading between the dips was colored too, and changed over time.
>
> This does not tell us where the dust came from. The team also noted that changes in the star's own surface could not be fully excluded. But it shifts the burden. A simple megastructure predicts gray dimming, and the star did not dim gray. Any artificial explanation now has to add something that behaves, in color, exactly like dust.

Nguồn: [Boyajian et al. 2018, abstract](https://arxiv.org/abs/1801.00732) (tên bốn lần sụt, độ sâu 1–2,5%, “non-grey extinction”, không khớp vật chất dày quang học, hạt dưới 1 µm, có thể là biến thiên quang quyển) · [Bodman et al.](https://arxiv.org/abs/1806.08842) (cả bốn lần sụt phụ thuộc bước sóng; phần mờ giữa các lần sụt cũng phụ thuộc màu và đổi theo thời gian) · Boyajian 2016 (Kepler sâu tới khoảng 20%). Credit hình: `Redrawn from Boyajian et al. 2018 and Bodman et al.`; hình gốc thuộc AAS, phải dựng lại.

### 6.2 Tập 09 · The Visitor Called ʻOumuamua

| Chương | Câu hỏi | Hiện vật / phép đo | Dữ kiện có nguồn | Câu chuyển |
|---|---|---|---|---|
| 00:30–03:10 · An object from elsewhere | Vì sao biết nó đến từ ngoài Hệ Mặt Trời? | Ảnh eso1737d, quỹ đạo `Illustration · Based on astrometric fit` | Phát hiện ngày 19/10/2017 ([ESO, bản thảo Micheli](https://messenger.eso.org/public/archives/releases/sciencepapers/eso1820/eso1820a.pdf)); quỹ đạo không liên kết, hyperbol ([Micheli et al. 2018](https://ui.adsabs.harvard.edu/abs/2018Natur.559..223M/abstract)); kính Pan-STARRS (**chưa xác minh** trong lượt này) | “By the time anyone knew what it was, it was already leaving.” |
| 03:10–06:10 · A tumbling, elongated body | Đường cong ánh sáng cho biết gì về hình dạng? | Đường cong ánh sáng, dựng lại (`Model`) | Thân dài khác thường, quay lộn; bề mặt giống nhân sao chổi (tóm tắt Micheli et al. 2018); con số tỷ lệ hình dạng **chưa xác minh**, cần mở Meech et al. 2017 | “Then the path itself began to disagree with gravity.” |
| 06:10–09:20 · The extra push | Lực nào đẩy nó? | Phần dư quỹ đạo, `Redrawn from Micheli et al. 2018` | Xem chương mẫu | “Which observations, made earlier, could have told them apart?” |
| 09:20–12:30 · A test we missed | Còn thiếu dữ liệu gì? | Cửa sổ quan sát thu hẹp dần | ISSI Team 2019: mọi quan sát đều phù hợp nguồn gốc tự nhiên; độ mờ và thời gian quan sát ngắn giới hạn hiểu biết ([arXiv 1907.01910](https://arxiv.org/abs/1907.01910)); Ligterink 2023 phản biện cơ chế H₂ ([Nature 623, E14](https://par.nsf.gov/servlets/purl/10505370)) | Sang Tập 10: quay kính nhìn lại Trái Đất |
| 12:30–14:00 · Kết | — | Ảnh eso1737d | Kết luận có giới hạn: lực đẩy có thật (30σ); cơ chế chưa chốt; tự nhiên vẫn là cách giải thích phù hợp với quan sát, nhưng không phải mọi phiên bản tự nhiên đều thuyết phục. Dữ liệu còn thiếu: phổ, quan sát sớm hơn, cung quỹ đạo dài hơn. | “What could a distant observer measure about us?” |

**Chương mẫu · 06:10–09:20 · The extra push** (308 từ)

> Every position measured for ʻOumuamua was a test of one simple idea: that only gravity was steering it. In 2018, a team led by Marco Micheli combined the available observations and found that the idea failed. The object was drifting away from the predicted path, and the mismatch was not random noise. They reported the extra acceleration at thirty sigma, far beyond anything chance would produce. The push pointed away from the Sun, and it weakened with distance.
>
> For a comet, that pattern is familiar. Sunlight warms the ice, gas escapes, and the recoil nudges the body. Micheli's team judged outgassing a physically viable explanation. But ʻOumuamua showed no sign of cometary activity: no cloud of dust like the one that usually comes with the gas.
>
> That gap opened the door to a different idea. Shmuel Bialy and Avi Loeb asked whether sunlight itself could be doing the pushing. Radiation pressure is tiny, so the object would need an enormous surface for its mass: about a tenth of a gram for every square centimetre. As a flat sheet, that would be only a third of a millimetre to almost a millimetre thick. They discussed what could make such an object, including light probes designed for interstellar travel.
>
> Natural explanations kept developing too. In 2023, Jennifer Bergner and Darryl Seligman proposed that, during the object's long journey, cosmic rays had turned some of its water ice into trapped hydrogen. Warmed by the Sun, that hydrogen could escape without lifting much dust. Within months, another researcher argued that this mechanism struggles to produce enough force.
>
> So each explanation pays a price. Outgassing has to hide its dust. A sail has to be astonishingly thin and light. And every model has to reproduce the same measured push, from the same short arc of observations, of an object no telescope ever resolved.

Nguồn: [Micheli et al. 2018](https://ui.adsabs.harvard.edu/abs/2018Natur.559..223M/abstract), bản thảo trên [ESA Hubble](https://esahubble.org/static/archives/releases/science_papers/heic1813/heic1813a.pdf) (30σ, lực tỷ lệ với r⁻² hoặc r⁻¹, không có dấu hiệu hoạt động) · [Bialy & Loeb 2018](https://arxiv.org/abs/1810.11490) (0,1 g/cm², 0,3–0,9 mm, “light probes designed for interstellar travel”) · [Bergner & Seligman 2023](https://arxiv.org/abs/2303.13698) · [Ligterink 2023](https://par.nsf.gov/servlets/purl/10505370). Đồ thị phần dư phải dựng lại (`Redrawn from Micheli et al. 2018`), vì hình gốc thuộc Nature.

### 6.3 Tập 14 · The Case for Life on Mars

| Chương | Câu hỏi | Hiện vật / phép đo | Dữ kiện có nguồn | Câu chuyển |
|---|---|---|---|---|
| 00:30–03:10 · Bright Angel | Tảng đá nằm trong bối cảnh nào? | PIA26368 có chú thích, bản đồ Jezero | Ảnh ngày 18/7/2024 (sol 1.212); đá hình đầu mũi tên, kích thước 1 m × 0,6 m, nằm trong lòng sông cổ thuộc vùng Bright Angel; vân canxi sulfat trắng, dải đỏ hematit ([NASA PIA26368](https://science.nasa.gov/photojournal/perseverance-finds-a-rock-with-leopard-spots/)) | “The rover did not stop at a picture. It drilled.” |
| 03:10–06:10 · Sapphire Canyon | Mẫu đang ở đâu, và có về được không? | Ảnh lỗ khoan; văn bản ngân sách | Lõi khoan ngày 21/7/2024 (PIA26368); tình trạng MSR (đoạn thay thế dưới bảng) | “So the case has to be argued from what the rover measured in place.” |
| 06:10–09:20 · Test the processes | Khoáng vật nói gì, và điều gì còn mở? | Bản đồ hóa học các “leopard spots” | Xem chương mẫu | “If that last route can be tested, how would we know the answer?” |
| 09:20–12:30 · What would decide it | Phép thử nào phân xử được? | Thẻ “đã có / cần có” | Dữ liệu đã công bố để cộng đồng xác nhận hoặc bác bỏ ([JPL 2025](https://www.jpl.nasa.gov/news/nasa-says-mars-rover-discovered-potential-biosignature-last-year/)); thí nghiệm phản ứng hữu cơ ở nhiệt độ thấp; quan sát ở thang nhỏ hơn | Sang Tập 15 |
| 12:30–14:00 · Kết | — | Đá Cheyava Falls | Kết luận có giới hạn: dấu vết sinh học tiềm năng; con đường phi sinh học ít khả năng hơn nhưng chưa bị loại trừ. Dữ liệu còn thiếu: phân tích trong phòng thí nghiệm, thí nghiệm tái tạo. | Câu nối hiện có (“Imagine those tests eventually demonstrated life…”) |

**Thay câu MSR ở ch.3** (dùng chung cho đoạn mở):

> But in January 2026, Congress approved a spending agreement stating that it “does not support the existing Mars Sample Return program.” It kept about one hundred and ten million dollars for future Mars technology, including some of the work begun for sample return. No mission is currently set to bring this core home.

Câu cuối là suy luận từ các nguồn, chưa có văn bản chính thức nói thẳng như vậy. Nếu muốn chặt hơn: “For now, no funded mission is set to bring this core home.” Trước khi thu, Tí kiểm lại tình trạng Mars Sample Return và Mars Future Missions tại thời điểm đó.

**Chương mẫu · 06:10–09:20 · Test the processes** (317 từ)

> Start with what the rover actually saw. Cheyava Falls is an arrowhead-shaped rock about a metre long, found in an ancient riverbed in a part of Jezero Crater called Bright Angel. White veins of calcium sulfate run along it. Between them is reddish rock, colored by the iron oxide hematite. And on that reddish band sit the leopard spots: light patches about a millimetre across, each ringed by a thin, dark rim.
>
> The rover's instruments then measured what the rock is made of. Associated with the spots are two minerals. Vivianite is an iron phosphate. Greigite is an iron sulfide. The surrounding rocks are rich in organic carbon, sulfur, oxidized iron and phosphorus.
>
> On Earth, spots like these mark reaction fronts, places where chemistry moves iron and phosphate from one form to another. Reactions of that kind can release energy, and microbes are very good at living on exactly that kind of energy. That is why scientists take the pattern seriously.
>
> But a reaction is not a microbe. The same minerals can also form without life. NASA's team named three ways: sustained high temperatures, acidic conditions, or organic compounds binding the ingredients together. The Bright Angel rocks show no evidence of heating or acid. The third route is the hard one. Nobody yet knows whether organic compounds could drive these reactions at low temperatures, with no life involved.
>
> That is why the claim stops where it does. In September 2025, the team published the result in Nature, and NASA called it a potential biosignature. Project scientist Katie Stack Morgan said non-biological explanations are less likely, but cannot be ruled out. The team also released its data so other scientists can try to confirm or refute it.
>
> To go further, someone has to test that last route: try to make the same spots from the same ingredients, without life. And the strongest test would use the rock itself.

Nguồn: [NASA PIA26368, 25/7/2024](https://science.nasa.gov/photojournal/perseverance-finds-a-rock-with-leopard-spots/) (hình dạng, kích thước, lòng sông cổ, vân trắng, hematit) · [NASA SVS 31352](https://svs.gsfc.nasa.gov/31352) (đốm sáng cỡ milimét, viền tối; phản ứng giải phóng sắt và phosphat, có thể là nguồn năng lượng cho vi sinh vật) · [JPL 10/9/2025](https://www.jpl.nasa.gov/news/nasa-says-mars-rover-discovered-potential-biosignature-last-year/) (vivianite, greigite, cacbon hữu cơ, ba con đường phi sinh học, lời Katie Stack Morgan, dữ liệu công khai). Credit: NASA/JPL-Caltech/MSSS. Bài Nature gốc em chưa mở được, xem mục 1b.

### 6.4 Tập 16 · The Tic Tac Encounter

| Chương | Câu hỏi | Hiện vật / phép đo | Dữ kiện có nguồn | Câu chuyển |
|---|---|---|---|---|
| 00:30–03:10 · Establish the file | Video nào là chính thức, phát hành khi nào? | Tuyên bố DoD, mục video trên NAVAIR FOIA | 27/4/2020 DoD cho phép phát hành ba video không mật: một quay tháng 11/2004, hai quay tháng 1/2015; trước đó chúng lan truyền sau các lần phát tán không được phép năm 2007 và 2017 ([ABC](https://abc7.com/science/pentagon-declassifies-navy-videos-that-shows-ufos/6134626/)); hiện tượng trong video “remain characterized as ‘unidentified’” ([Inquirer dẫn tuyên bố](https://newsinfo.inquirer.net/1266035/pentagon-releases-videos-showing-ufos-in-encounters-with-us-navy-pilots-report)) | “Authenticating a file tells us where it came from. It does not tell us what it shows.” |
| 03:10–06:10 · Two records, two flights | Lời khai và clip ghi lại điều gì? | Văn bản khai của Fravor; clip FLIR | Xem chương mẫu | “What, then, can the clip itself establish?” |
| 06:10–09:20 · What the clip can supply | Từ clip đo được gì? | Clip ở tốc độ gốc; các số hiển thị có tài liệu | Clip dài khoảng 90 giây theo Fravor (thời lượng thật **cần đo** trên bản NAVAIR); Fravor mô tả clip “no IR plume”, đây là diễn giải của nhân chứng, không phải phép đo. Không dùng báo cáo NASA cho clip 2004. | “To turn motion in a frame into speed, we need range. The next episode shows how.” |
| 09:20–12:30 · What would close the gap | Bản ghi nào còn thiếu? | Bảng “phát biểu vật lý ↔ bản ghi cần có” | Lời khai nhắc trạm kiểm soát không lưu trên USS Princeton theo dõi qua Aegis và con số “60 miles… less than a minute” (Fravor); bản ghi radar không đi kèm lời khai; NASA khuyến nghị dữ liệu đa cảm biến đã hiệu chuẩn (printed pp. 29–30, PDF pp. 31–32) | Câu nối hiện có |
| 12:30–14:00 · Kết | — | Hai cột “nhân chứng / thiết bị” | Kết luận có giới hạn: sự việc có thật và có nhân chứng; các đặc tính vật lý chưa được xác lập. Dữ liệu còn thiếu: radar thô, nhật ký đồng bộ, dữ liệu cảm biến đầy đủ. | “Take one camera and give the same motion two explanations.” |

**Chương mẫu · 03:10–06:10 · Two records, two flights** (320 từ)

> Start with the witness. In a written statement to a House Oversight subcommittee in July 2023, former Navy commander David Fravor described a training flight in November 2004. He wrote that he saw a small, white object shaped like a Tic Tac, with no rotors and no wings, moving abruptly above a patch of disturbed white water. He says it then turned, began to climb toward his aircraft, and accelerated out of sight. His statement gives altitudes: his jet at about fifteen thousand feet, the object at about twelve thousand. It adds that another aircraft in his flight stayed higher, watching both of them.
>
> These are observations from a trained aviator, given under oath. They are also judgments made by eye, over open ocean, with no fixed landmarks to measure size or distance against. The statement's most dramatic figure, an object covering sixty miles in less than a minute, comes from a different source: tracking reported by the air controller aboard the cruiser USS Princeton. The statement relays that report. It is not the radar record itself.
>
> Now the clip. Fravor writes that, when his flight returned to the USS Nimitz, another crew was getting ready to launch. It was that crew, he says, that recorded the roughly ninety-second infrared video. Fravor says the government released it in 2017. The Pentagon's own account is different: the video circulated after unauthorized releases, and the Department of Defense formally authorized its release in April 2020, describing it as taken in November 2004.
>
> So the case rests on two records, made at different times by different people. One is a pilot's account of what he saw. The other is a sensor recording from a later flight. Neither can confirm the details of the other. The clip cannot show us the object Fravor describes at the moment he describes it, and his account cannot tell us the range to the object in the clip.

Nguồn: [Fravor, written statement, 26/7/2023](https://docs.house.gov/meetings/GO/GO06/20230726/116282/HHRG-118-GO06-Wstate-FravorD-20230726.pdf) (mọi chi tiết về lượt bay, độ cao, máy bay yểm trợ, USS Princeton, tổ bay quay clip, “released by the USG in 2017”; số trang chưa xác nhận) · [ABC dẫn tuyên bố DoD 27/4/2020](https://abc7.com/science/pentagon-declassifies-navy-videos-that-shows-ufos/6134626/). Không nêu tên Alex Dietrich trong lời dẫn khi chưa có ý kiến về quyền riêng tư; văn bản của Fravor có nêu tên. Link [1] trên war.gov báo lỗi khi em mở; nên lưu thêm bản trên defense.gov hoặc NAVAIR FOIA Reading Room.

---

## 7. 14 tập còn lại: chương cần mở rộng nhất và chất liệu

Mục tiêu mỗi tập khoảng 1.600 từ: mở đầu 65 từ, bốn chương giữa mỗi chương 300–350 từ, kết 150–200 từ. Hiện các chương giữa có 44–133 từ.

| Tập | Chương cần mở rộng nhất | Nội dung nên phát triển | Nguồn / hiện vật cụ thể |
|---|---|---|---|
| 02 | 00:30 và 06:10 | Dựng waterfall từ dữ liệu thật; phép thử ON/OFF của khảo sát 1.327 sao; các vùng tần số nhiễu lặp lại | [Price et al., arXiv 1906.07750](https://arxiv.org/abs/1906.07750) (phương pháp, nhiễu); [Lebofsky et al., arXiv 1906.07391](https://arxiv.org/abs/1906.07391) (định dạng và kho dữ liệu). Số lượt khớp và tỷ lệ loại bỏ: Tí trích từ bài, **chưa xác minh** |
| 04 | 00:30 và 09:20 | Chuyển đoạn IAA về ch.2. Ch.2 kể hai cấu hình Phoenix: Arecibo + Jodrell Bank (1.200–1.750 MHz, 1998–2004), Green Bank 140 ft + Woodbury (1996–1998). Ch.5 dùng các lần quan sát lại BLC1 năm 2020–2021 làm ví dụ “kết quả trống có điều kiện” | [SETI Institute, Project Phoenix](https://www.seti.org/research/seti-101/project-phoenix/); [Sheikh et al. 2021](https://www.nature.com/articles/s41550-021-01508-8); [Tuyên bố IAA 2026](https://www.seti.org/research/seti-101/protocols-for-an-eti-signal-detection/) |
| 05 | 00:30 và 03:10 | Bỏ câu “bồn tắm” lặp ở ch.2. Ch.2 lấy một mục tiêu thật, liệt kê dải tần, thời gian, độ nhạy. Ch.3 so sánh hai khảo sát đã công bố (một hẹp-sâu, một rộng-nông) | [Wright et al. 2018](https://arxiv.org/abs/1809.07252v3); khảo sát cụ thể Tí chọn từ bảng của bài |
| 07 | 09:20 | Nêu đủ kết quả G-HAT III: 563 nguồn mở rộng có màu đỏ, 90 nguồn ít được nghiên cứu (phần lớn là thiên hà đang hình thành sao mạnh), 5 thiên hà xoắn “thụ động” bất thường; Arp 220 | [Griffith et al. 2015, abstract](https://pdf.arxiv.org/pdf/1504.03418) |
| 08 | 03:10 và 09:20 | Vì sao chọn sao lùn trắng (vùng ở được khoảng 0,01 AU); so sánh với CH₄ (~1,5 giờ) và N₂O (~12 giờ) ở nồng độ như Trái Đất | [Lin et al. 2014](https://arxiv.org/abs/1406.3025), [v1 abstract](https://web3.arxiv.org/abs/1406.3025v1); [CfA 2014](https://dashboard.si.edu/es/newsdesk/releases/new-approach-seti-targeting-alien-polluters) |
| 10 | 00:30 và 09:20 | Ch.2 kể kỹ thí nghiệm Galileo 1990 (oxy, metan mất cân bằng, sắc tố, radio dải hẹp). Ch.5 dùng hai kết quả của Earth Detecting Earth: 13 bậc độ lớn; radar hành tinh hơn dấu vết không phải radio gần nhất khoảng 10³ lần về khoảng cách | [Sagan et al. 1993](https://www.nature.com/articles/365715a0) (mở bài để lấy chi tiết); [Sheikh et al. 2025](https://arxiv.org/abs/2502.02614); bảng khoảng cách chi tiết lấy từ PDF |
| 11 | 06:10 | Một ví dụ thật về kết quả mơ hồ (thí nghiệm Viking 1976, **chưa xác minh**); bảng sứ mệnh: Clipper (bay sát Europa 49 lần ở độ cao 25–100 km), Cassini, Perseverance | [Europa Clipper overview](https://link.springer.com/article/10.1007/s11214-024-01070-5) |
| 12 | 00:30 và 03:10 | Ch.2: lượt bay ngày 3/1/2000 và trường cảm ứng đảo chiều. Ch.3: radar REASON thăm dò vỏ băng như thế nào. Gộp hai câu trùng ở ch.4 | [Kivelson et al. 2000](https://pubmed.ncbi.nlm.nih.gov/10958778/); [Clipper Magnetometer](https://link.springer.com/10.1007/s11214-023-00989-5); [NASA timeline](https://science.nasa.gov/mission/europa-clipper/mission-timeline/) |
| 13 | 03:10 và 06:10 | Áp dụng mục C v0.1: hydro 2017; phosphat trong hạt băng giàu muối; HCN và hợp chất hữu cơ bị oxy hóa (Peter et al. 2023, phân tích thống kê dữ liệu INMS, các con đường hóa học còn phải thử trong phòng thí nghiệm). Ch.4 dùng so sánh “pin đồng hồ / ắc quy ô tô” của nhóm tác giả | [NASA 14/12/2023](https://www.nasa.gov/missions/cassini/nasa-study-finds-life-sparking-energy-source-and-molecule-at-enceladus/); nguồn [1] về phosphat **chưa mở** |
| 15 | 00:30 và 03:10 | Ch.2: vụ ALH84001 năm 1996 và thang báo cáo CoLD của NASA. Ch.3: đá trao đổi giữa các hành tinh làm lý do nghi chung tổ tiên | Cả hai **chưa xác minh**; Tí mở bài gốc trước khi viết |
| 17 | 00:30 và 09:20 | Sửa số trang. Ch.2: thị sai với số đo trên màn hình. Ch.5: nhận định của NASA về dữ liệu UAP (“rarely, if ever, collected in a concerted effort”, metadata hiệu chuẩn thường thiếu, printed p. 29) và nền tảng đa cảm biến (printed p. 30) | [NASA UAP report](https://science.nasa.gov/wp-content/uploads/2023/09/UAP-Independent-Study-Team-Final-Report.pdf), PDF pp. 30–32 |
| 18 | 09:20 | Kết luận của Lazio: chỉ đặt được giới hạn trên rất thô, vật thể khá lớn vẫn có thể chưa bị phát hiện, độ đầy đủ của tìm kiếm phụ thuộc khoảng cách tới Mặt Trời. Ch.2: quy trình lưu mẫu OSIRIS-REx (trích FAQ cụ thể) | [Lazio 2026](https://arxiv.org/abs/2606.13797); FAQ OSIRIS-REx **chưa mở** |
| 19 | 06:10 và 09:20 | Ch.4: diễn biến phosphine (công bố 2020, phân tích độc lập 2021, hiệu chuẩn lại dữ liệu ALMA). Ch.5: đối chiếu từng bước với Tuyên bố IAA 2026 | [Greaves et al. 2020](https://www.nature.com/articles/s41550-020-1174-4); [Villanueva et al. 2021](https://www.nature.com/articles/s41550-021-01422-z); nguồn cho phần hiệu chuẩn lại **chờ** |
| 20 | 06:10 | Rút đoạn tần số đang trùng Tập 01 thành câu gọi lại bên dưới, rồi dùng chỗ trống cho cách hai trạm đối chiếu tọa độ RA/Dec | [Méndez et al. 2025, mục V](https://arxiv.org/html/2508.10657v1) |

Câu gọi lại đề xuất cho Tập 20, chương 4:

> We met the two frequency estimates in the first episode: 1420.4556 megahertz from Ehman, and about 1420.726 from the 2025 reanalysis. That reanalysis also narrowed the two candidate positions, both near declination minus twenty-seven degrees. A new candidate would have to land inside one of those regions, at a compatible frequency, before resemblance could become a test.

---

## 8. Hình từ bài báo cần dựng lại và ghi credit

| Tập | Hình | Giấy phép | Credit đề xuất |
|---|---|---|---|
| 03 | Smith et al. 2021, Fig. 1 | **Chưa kiểm** | `Redrawn from Smith et al. 2021, Nature Astronomy, Fig. 1` |
| 03, 04 | Sheikh et al. 2021, Fig. 1, 4, 5 | CC BY 4.0, đã kiểm | `Adapted from Sheikh et al. 2021, CC BY 4.0` |
| 05 | Wright et al. 2018, hình so sánh khảo sát | AAS | `Redrawn from Wright et al. 2018` |
| 06 | Boyajian et al. 2016 (Kepler), 2018; Bodman et al. | AAS / RAS | `Redrawn from Boyajian et al. 2016` · `Redrawn from Boyajian et al. 2018 and Bodman et al.` |
| 07 | Griffith et al. 2015 | AAS | `Redrawn from Griffith et al. 2015` |
| 09 | Micheli et al. 2018 (phần dư quỹ đạo) | Nature | `Redrawn from Micheli et al. 2018` |
| 10 | Sagan et al. 1993 | Nature | `Redrawn from Sagan et al. 1993` |
| 12 | Kivelson et al. 2000 | Science | `Redrawn from Kivelson et al. 2000` |
| 19 | Greaves et al. 2020; Villanueva et al. 2021, Fig. 1 | Nature Astronomy | `Redrawn from Greaves et al. 2020 and Villanueva et al. 2021` |
| 01, 20 | Bản in Big Ear | Chưa kiểm, xem bigear.org | Ghi theo hướng dẫn của Big Ear Radio Observatory / NAAPO |
| 08, 11–14, 18 | Ảnh NASA / JPL / ESA / ESO | Thường cho phép dùng, kiểm từng ảnh | NASA/JPL-Caltech/… ; `ESO/K. Meech et al.` cho eso1737d |

---

## 9. Danh sách việc của Tí theo thứ tự

### Phải sửa trước khi cập nhật `main`

1. Tập 17: sửa số trang in của [1] và [2] (printed 28 / PDF 30; printed 29–30 / PDF 31–32).
2. Tập 14: thay câu MSR bằng câu bám đúng văn bản; thay chương 06:10 bằng chương mẫu ở mục 6.3, đủ ba con đường phi sinh học.
3. Tập 03: đổi 982.0024 thành 982.002 cho đến khi mở được Table 1.
4. Tập 06: thêm nguồn Boyajian et al. 2016 cho đường cong Kepler.
5. Tập 01: thêm câu về lập trường của Méndez et al. 2025 (mục 5.1, ý 2).
6. Tập 16: thêm câu về chênh lệch “2017” và “2020”.
7. Cả 20 tập: tách trường On-screen text của đoạn mở thành chữ hiện trên hình và dòng credit; sửa lỗi ngữ pháp trong các câu Visual.

### Phải hoàn thiện trước khi thu

8. Tập 01 và 03: áp dụng các thay thế ở mục 5 và ghi mốc dựng vào từng chương. Đọc thử bằng giọng chính thức để chốt tốc độ đọc.
9. Tập 06, 09, 14, 16: viết đủ bốn chương giữa và đoạn kết theo đề cương ở mục 6, dùng chương mẫu làm chuẩn độ dài và giọng.
10. Gỡ các đoạn trùng trong từng tập (05, 06, 09, 12, 14, 04, 20) và chuyển câu mệnh lệnh sang giọng kể (mục 4.3).
11. Gắn nhãn cho các cảnh liệt kê ở mục 4.6.
12. Thay tư liệu mở đầu của Tập 02 và 04; bổ sung phép đo ở 0:15 cho Tập 09, 10, 12, 13 (mục 3).
13. Phát triển 14 tập còn lại theo mục 7, ưu tiên các tập đã có nguồn kiểm chứng: 07, 08, 12, 13, 17, 20.
14. Mở các nguồn còn chờ ở mục 1b; mọi chi tiết “chưa xác minh” chỉ được vào lời dẫn sau khi có link kèm trang, mục hoặc hình.
15. Kiểm quyền và ghi credit theo mục 8. Nâng phiên bản từng tập và ghi chú thay đổi; bàn giao theo mẫu Tập / Tuyến / Phiên bản / Đã chốt / Link hồ sơ / Việc còn mở / Người hoặc bước tiếp theo.

---

## 10. Nguồn đã mở trong lượt này

- [NASA UAP Independent Study Team Final Report (PDF, xem trang in 28–30 / PDF 30–32)](https://science.nasa.gov/wp-content/uploads/2023/09/UAP-Independent-Study-Team-Final-Report.pdf)
- [Ehman, Big Ear Wow! signal account](https://bigear.org/Wow30th/wow30th.htm)
- [Méndez et al. 2025, Arecibo Wow! II](https://arxiv.org/html/2508.10657v1)
- [Sheikh et al. 2021, Nature Astronomy](https://www.nature.com/articles/s41550-021-01508-8) · [Scientific American về BLC1](https://www.scientificamerican.com/article/a-mysterious-alien-beacon-was-actually-a-false-alarm/)
- [SETI Institute, Project Phoenix](https://www.seti.org/research/seti-101/project-phoenix/) · [Tuyên bố IAA 2026](https://www.seti.org/research/seti-101/protocols-for-an-eti-signal-detection/)
- [Fravor, written statement, House Oversight, 26/7/2023](https://docs.house.gov/meetings/GO/GO06/20230726/116282/HHRG-118-GO06-Wstate-FravorD-20230726.pdf) · [ABC dẫn tuyên bố DoD 27/4/2020](https://abc7.com/science/pentagon-declassifies-navy-videos-that-shows-ufos/6134626/) · [Inquirer](https://newsinfo.inquirer.net/1266035/pentagon-releases-videos-showing-ufos-in-encounters-with-us-navy-pilots-report)
- [Boyajian et al. 2018](https://arxiv.org/abs/1801.00732) · [Bodman et al.](https://arxiv.org/abs/1806.08842) · [Boyajian et al. 2016 (LSU)](https://repository.lsu.edu/physics_astronomy_pubs/417) · [Boyajian et al. 2016 (PDF)](https://boris.unibe.ch/102319/1/stw218.pdf)
- [Micheli et al. 2018 (ADS)](https://ui.adsabs.harvard.edu/abs/2018Natur.559..223M/abstract) · [bản thảo trên ESA Hubble](https://esahubble.org/static/archives/releases/science_papers/heic1813/heic1813a.pdf) · [Bialy & Loeb 2018](https://arxiv.org/abs/1810.11490) · [ʻOumuamua ISSI Team 2019](https://arxiv.org/abs/1907.01910) · [Bergner & Seligman 2023](https://arxiv.org/abs/2303.13698) · [Ligterink 2023](https://par.nsf.gov/servlets/purl/10505370)
- [JPL 10/9/2025, Cheyava Falls](https://www.jpl.nasa.gov/news/nasa-says-mars-rover-discovered-potential-biosignature-last-year/) · [NASA PIA26368](https://science.nasa.gov/photojournal/perseverance-finds-a-rock-with-leopard-spots/) · [NASA SVS 31352](https://svs.gsfc.nasa.gov/31352)
- [Space.com về MSR](https://www.space.com/astronomy/mars/experts-push-back-against-cancellation-of-nasas-mars-sample-return-project) · [Live Science về MSR](https://www.livescience.com/space/mars/nasas-mars-sample-return-is-dead-leaving-china-to-retrieve-signs-of-life-from-the-red-planet) · [Universe Today](https://www.universetoday.com/articles/nasas-mars-sample-return-is-dead-paving-the-way-for-china)
- [Griffith et al. 2015](https://pdf.arxiv.org/pdf/1504.03418) · [Lin et al. 2014](https://arxiv.org/abs/1406.3025) · [Sheikh et al. 2025, Earth Detecting Earth](https://arxiv.org/abs/2502.02614) · [Europa Clipper overview](https://link.springer.com/article/10.1007/s11214-024-01070-5) · [NASA Enceladus 14/12/2023](https://www.nasa.gov/missions/cassini/nasa-study-finds-life-sparking-energy-source-and-molecule-at-enceladus/) · [Lazio 2026](https://arxiv.org/abs/2606.13797)

**Không mở được trong lượt này:** Hurowitz et al. 2025 trên nature.com (lỗi trang), mục NASA trong Congressional Record 8/1/2026 (chỉ đọc được phần đầu), trang tuyên bố DoD trên war.gov (lỗi trang), Kivelson et al. 2000, Sagan et al. 1993, nguồn phosphat của NASA, FAQ OSIRIS-REx.
