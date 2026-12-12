# Rà độc lập · The Masked Archivist · Tập 10 V0.1

**Why Do Bare Circles Keep Appearing in the Namib Desert?**
Commit rà: `419d5b8196998e9b5121ea4bed768262edc0591f` (nhánh `draft/tap-10-namibia-v0.1`) · Người rà: Tèo · 12/12/2026

Thứ tự đọc: lời thu từ đầu đến cuối (ghi nhận xét riêng) → README → CSV → SRT → nguồn.

## 1. Kết luận

**Cần sửa trước khi đọc thử.** Phần kỹ thuật của gói khớp nhau, nhưng có bốn lỗi ảnh hưởng tới bản thu:

1. Đoạn mở chưa có vật chứng lạ trước giây 15. Cả lời thu không có từ "fairy circles".
2. Tiêu đề hỏi "keep appearing", nhưng dữ liệu chính của tập cho thấy số vòng đóng nhiều gấp 73 lần số vòng mới, còn câu trả lời lại giải thích vì sao cỏ chết trong vòng có sẵn. Ba ý này chưa thành một mạch.
3. Chương 7 dài 2 phút toàn thiết kế phép thử giả định, lặp lại chương 2 và chương 4.
4. `[PAUSE 2000 s]`, `3000 s`, `4000 s` sai đơn vị (thực tế là 2, 3, 4 giây). Người đọc hoặc TTS sẽ đọc sai.

**Còn thiếu trước khi bàn giao dựng:** ô `Text` của 7 cue đang chứa chỉ dẫn dựng thay vì chữ trên hình. Cue 05-03/05-04 gọi "Fig. 4" là ảnh trước/sau, nhưng Fig. 4 là biểu đồ tỷ lệ; ảnh drone trước/sau là Fig. 1. Nhãn `ARCHIVAL PHOTOGRAPH` sai cho ảnh Commons 2017, và cụm "(reverse this order for 08-02)" bị lặp vào mọi nhãn. Tư liệu thật CC BY 4.0 của Getzin 2022 (ảnh rễ, cảm biến, video đào rễ) chưa được dùng. Tỷ lệ hình cần tính lại.

Điểm: **đoạn mở 5/10 · toàn tập 6/10.** Chương 3–5 tốt. Hai chương cần rà kỹ nhất là chương 2 và chương 7.

## 2. Mốc 3–15–30 (116 từ/phút, cộng 3 giây mở không lời)

| Mốc | Hiện tại | Đánh giá |
| --- | --- | --- |
| 0–3 s | Kéo lùi không lời trên ảnh A1 | Đạt trên giấy. Độ sáng của A1 ở cỡ điện thoại chưa kiểm. |
| 3–15 s | "…missing over and over" (8,7 s) → "Inside, there's bare sand." (13,3 s) | Chưa đạt: chưa có quy mô, cái giá hay nghịch lý nào. |
| 15–30 s | Câu hỏi tiêu đề ở 18,0–23,2 s; "Whatever clears the middle…" ở 23,2–29,9 s | Câu hỏi đến đúng hạn. Câu mâu thuẫn khó nghe hiểu. Hình chuyển sang SCHEMATIC đúng lúc lời nói "Seen from above", tức lúc ảnh drone thật có ích nhất. |
| 30,9 s | "This is The Masked Archivist." | Đúng vị trí. Lời hứa còn trừu tượng. |

## 3. Ba đoạn dễ tụt nhịp

| Mốc | Câu neo | Câu hỏi người xem có tiến không | Đề xuất |
| --- | --- | --- | --- |
| 02:55–03:35 | "Take two young plants and follow them…" | Không. Người xem vẫn giữ câu "cỏ chết vì sao", trong khi lời thu nói về cách lấy mẫu giả định. | **Thay** bằng mốc thời gian thật của Getzin 2022: héo khoảng ngày 10, chết vàng khoảng ngày 20 (R2). |
| 12:09–13:27 | "In the termite account, the distribution of colonies…" | Yếu. Ý "đo ở hai cấp độ" được nói hai lần, không có vật chứng nào. | **Gộp** 06-03 vào 06-04, cắt khoảng 50 từ (khoảng −25 s). |
| 13:27–15:26 | "Put the two predictions beside the same live seedling." | Không. Chương lặp lại chương 2 (so rễ trước khi cây gục) và chương 4 (đo độ ẩm theo độ sâu). | **Cắt** từ 227 xuống khoảng 104 từ (R7). |

Thêm: câu "So when you see an arrow moving through sand in this film…" (04-03) là lời nói về chính bộ phim, nên **cắt** và để nhãn `PROPOSED FLOW` trên hình làm việc này.

## 4. Bằng chứng và tranh luận

**Đã đối chiếu:**

- Getzin et al. 2024, *Landsc Ecol* 39:122, CC BY 4.0: 10 ô drone; chỉ 3 ô Jag (NamibRand, gần Mt. Jagkop) được chụp lặp 2020–2023. Năm 2021, sau hạn 2020 (mưa 8 mm → 81 mm), có **1.092 vòng đóng (409/423/260) và 15 vòng mới (9/0/6)**, đúng đợt, đúng phạm vi. Từ 34% đến 58% số vòng trưởng thành mọc cỏ lại. Chú thích Fig. 1 ghi các vòng đã đóng hoặc giữ đóng, hoặc **mở lại** về sau. Rễ cây non khoảng 10 cm; phần lớn rễ cỏ lâu năm ở độ sâu 20–30 cm: đúng như kịch bản.
- Getzin et al. 2022, PPEES 57:125698, theo thông cáo Göttingen và bộ dữ liệu Mendeley: khoảng ngày 10 cỏ bắt đầu chết, ngày 20 chết hẳn. Rễ cây chết **dài bằng hoặc dài hơn** rễ cỏ sống bên ngoài và không có dấu ăn rễ. Tổn thương rễ chỉ thấy sau **50–60 ngày**. Cảm biến ghi mỗi 30 phút, từ mùa khô 2020 đến hết mùa mưa 2022; 12 cảm biến đặt ở độ sâu 20 cm trên mặt cắt giữa hai vòng tại Jag-1.
- Getzin & Yizhaq 2024, PPEES 63:125780: lớp đất mặt khoảng 10 cm khô rất nhanh. Độ dẫn nước cao trong khoảng 20 ngày đầu sau mưa.
- Jürgens & Gröngröft 2023 (DOI 10.1016/j.ppees.2023.125745): báo cáo có mối cát ở **hơn 1.700 vòng**. Họ lập luận rằng độ dẫn nước của cát giảm mạnh khi đất khô dần, nên cơ chế hút nước ngang không đứng vững.

**Quan sát trực tiếp:** cỏ nảy mầm, thời điểm cỏ chết, chiều dài và tình trạng rễ, chuỗi số đo độ ẩm, số vòng đóng/mở trên ảnh drone, sự có mặt của mối.
**Diễn giải:** mối ăn rễ tạo và giữ vòng (Jürgens); cỏ ở rìa hút nước qua lớp cát nông, làm cây non chết khát (Getzin); tranh luận về độ dẫn nước; mô hình kết hợp (Tarnita 2017).

**Sức nặng kết luận:** "favors water stress at the sites tested" đúng mức. Nhưng phần trình bày lệch: phe nước có số liệu (1.092, 10 cm, 20–30 cm), phe mối không có số nào. Câu cuối còn gộp ảnh drone vào làm bằng chứng cho phe nước, trong khi việc vòng mọc cỏ lại sau mưa không phân biệt được hai giả thuyết; chính 05-04 đã nói điều này.

**Tách ba câu hỏi:** cây non chết (chương 2–4) và khoảng cách giữa các vòng (chương 6) đã tách được. **Chưa tách** câu vòng mới hình thành ra sao với câu vì sao vòng được giữ trống: 15 vòng mới không được dùng, và câu hỏi cuối còn chung chung (R8).

## 5. Hình

| Cue | Nguy cơ | Hình chính | Hình thay thế |
| --- | --- | --- | --- |
| 01-00 (0–3 s) | Ảnh tĩnh, độ sáng chưa rõ | Đẩy hoặc kéo chậm trên A1, có mốc cố định | S1 Fig. 1 (ô Jag-1), CC BY 4.0, ghi credit bài báo |
| 01-01 "Seen from above" | Chuyển sang sơ đồ đúng lúc cần ảnh thật | Giữ A1 toàn cảnh hoặc S1 Fig. 1 | Bỏ SCHEMATIC ở đoạn này |
| 01-01, 01-03, 05-01, 05-02, 05-04, 06-01, 08-02 | Ô `Text` chứa chỉ dẫn dựng → dễ thành chữ đè lên hình (lỗi cũ ở Tập 05) | Ghi đúng chữ trên hình hoặc "—"; chuyển chỉ dẫn sang `Picture + source` | — |
| 03-01 tổ mối | Hình dưới cát dễ thành nền tối | Mặt cắt cát sáng màu, nhãn RECONSTRUCTION | Ảnh mối *Psammotermes* (credit UHH/MIN/Juergens, **chờ quyền**) |
| 04-01 rễ | Vật chứng then chốt nhưng chỉ có sơ đồ | Mendeley Fig. A.1/A.4: rễ cây chết trong vòng cạnh rễ cỏ sống bên ngoài (CC BY 4.0). **Giữ yên 6–8 s** để người xem đọc vật chứng, chỉ đẩy rất chậm | Video A.1/A.2 cảnh đào rễ ngoài thực địa (CC BY 4.0) |
| 04-02/04-03 đo ẩm | 163 s liền chỉ có sơ đồ | Mendeley Fig. A.2: dãy 12 cảm biến 20 cm tại Jag-1; Fig. A.5: tải dữ liệu từ logger | Sơ đồ độ sâu × thời gian (cần chuyển động để giải thích) |
| 05-02 cột 1.092 / 15 | Theo thang tuyến tính, cột 15 gần như không thấy | Lưới đơn vị 73:1 hoặc hai con số lớn kèm biểu tượng vòng | — |
| 05-03/05-04 trước/sau | Kịch bản ghi nhầm Fig. 4 (biểu đồ %) | **S1 Fig. 1**, căn khớp mốc địa hình, đổi qua lại hai khung | Fig. 4 chỉ dùng làm biểu đồ |
| 06-03, 07-01..07-03 | Sơ đồ chữ đứng yên kéo dài khoảng 4,5 phút (10:52–15:26) | Quay lại A1/Fig. 1 và ảnh rễ thật | Rút ngắn lời (R7) |

Cần thêm chuyển động để giải thích: dòng nước đề xuất, đồng hồ ngày sau mưa, ảnh trước/sau. Nên giữ yên để đọc vật chứng: ảnh rễ, dãy cảm biến.

## 6. Tỷ lệ hình (tính lại từ CSV)

Cộng lại CSV khớp số trong README: thật **88,0 s (8,7%)**, tái hiện 36,7 s (3,6%), đồ họa động 889,2 s (87,7%), tĩnh 0, chỉ có chữ 0. Tổng 1.013,97 s. Các cue nối liền, giây theo loại khớp độ dài từng cue.

Kiểm tra độc lập (ước tính trên giấy):

- 05-03 (16 s) và 05-04 (12 s) gọi Fig. 4. Nếu Fig. 4 là biểu đồ thì 28 s này không phải ảnh thật. Đổi sang Fig. 1 thì giữ được.
- 01-01: A1 chỉ chạy đến "Seen from above" ở khoảng 13,3 s, tức khoảng 10,3 s chứ không phải 13 s.
- 08-02: A1 bắt đầu từ "from the air" (khoảng 19,7 s của cue) đến hết, cộng 4 s giữ hình, tức khoảng 25,7 s chứ không phải 18 s. Riêng cue này, `Picture` và `Text` mâu thuẫn nhau.
- **Phương án hiện tại:** khoảng 65 s ảnh thật (6,4%) nếu giữ chữ Fig. 4; khoảng 93 s (9,2%) nếu sửa sang Fig. 1. Tỷ lệ 91% tái hiện/đồ họa động còn tùy bản dựng: 06-03, 07-03 dễ thành sơ đồ đứng yên.
- **Thay được ngay bằng CC BY 4.0** (Mendeley 10.17632/4m3c54btmk.1, giấy phép theo trang bộ dữ liệu; cần tải về kiểm từng tệp): 02-02 khoảng 12 s, 04-01 khoảng 20 s, 04-02 khoảng 8 s, 04-03 khoảng 6 s, 07-01 khoảng 8 s, 08-01 khoảng 10 s, tổng khoảng 64 s → ảnh thật khoảng 157 s (khoảng 15%).
- **Chờ quyền:** clip YouTube của Getzin (dC6WZvrYrNY, ekkWX3rBayo, KoWyV01wR7o); ảnh báo chí "Photo: Dr Stephan Getzin" (drone NamibRand 4/2022); ảnh mối của UHH/MIN/Juergens. Không dùng hình trong bài PPEES 2022 khi chưa rõ giấy phép.

## 7. Đồng bộ hồ sơ

Kiểm được trên giấy: 1.912 từ · 116 từ/phút · 25 s giữ hình (3 + 1 + 2 + 2 + 2 + 3 + 4 + 2 + 2 + 4) · 1.013,97 s = 16:54 · tám mốc chương khớp số tính lại (01:40,1 · 03:35,4 · 05:32,2 · 08:15,1 · 10:51,7 · 13:26,8 · 15:26,2) · 26 cue trong kịch bản cộng 01-00 khớp 27 dòng CSV · mọi câu neo On/Exit on có nguyên văn trong lời thu · SRT 153 khối, UTF-8, đánh số liên tục, không chồng lấn, khoảng trống trùng khoảng giữ hình, dòng cuối 1.009,966 + 4 = tổng · ZIP trùng từng byte với repo.

Lỗi trên giấy: đơn vị PAUSE sai (`2000 s`); cột `Hold seconds` trộn 1/3 với 2000/3000/4000; ZIP đặt tên `-Script.zip` thay vì `-Handoff.zip`; SRT căn theo khối 5–8 s, chưa căn theo câu; khối SRT 1 dịch "missing" thành "biến mất", nên đổi thành "vắng mặt".

Cần đọc thử hoặc xem bản dựng: tốc độ thật khi đọc tên riêng (Jürgens, Gröngröft) và "one thousand and ninety-two"; câu "Whatever clears the middle…" nghe có hiểu không; độ sáng của A1 trên điện thoại; nội dung thật của Fig. 1/Fig. 4 và các tệp Mendeley.

## 8. Đề xuất sửa lời (số từ ở 116 từ/phút)

| # | Vị trí | Thay đổi | Từ | Giây |
| --- | --- | --- | ---: | ---: |
| R1 | 01-01 | Mở bài mới (bên dưới) | +2 | +1,0 |
| R1b | 01-02 | Thêm "Scientists call these fairy circles." | +5 | +2,6 |
| R2 | 02-03 | Mốc thời gian thật thay cho thí nghiệm giả định | −15 | −7,8 |
| R3 | 03-02 câu 1 | Số 1.700 vòng của phe mối | +4 | +2,1 |
| R4 | 04-01 câu 1 | Rễ không bị ăn, dài bằng hoặc hơn, tổn thương sau 50–60 ngày | +32 | +16,6 |
| R5 | 04-03 | Cắt câu nói về mũi tên trong phim | −18 | −9,3 |
| R6 | 05-02 câu 1 + 05-03 câu 1 | Gắn phạm vi vào con số; vòng đóng rồi mở lại | +7 | +3,6 |
| R7 | Chương 7 | 227 → 104 từ | −123 | −63,6 |
| R8 | 08-02 câu cuối | Câu tranh luận gắn với 15 vòng mới | +20 | +10,3 |
| | **Tổng** | 1.912 → 1.826 từ | **−86** | **−44,5 → khoảng 16:09** |

Tùy chọn: gộp 06-03 vào 06-04 (khoảng −50 từ, −26 s).

**R1 (01-01):**
> At the edge of the Namib Desert, millions of bare circles break up the grass, each one a few meters across. After a good rain, grass can sprout inside them. Within about three weeks, it's dead, while the grass at the rim stays green. Why do bare circles keep appearing in the Namib Desert?

Mốc mới: quy mô và kích thước xong ở 13,9 s; nghịch lý ở 18,5–25,8 s; câu hỏi ở 25,8–30,9 s. Giữ ảnh drone thật suốt đoạn, không chuyển sang SCHEMATIC.

**R2 (02-03):**
> Getzin's team timed it. About ten days after rain, seedlings inside the circles were already wilting. By day twenty, they were yellow and dead, while the same grasses outside stayed green. Whatever kills them works fast, so the evidence has to be collected fast. Wait until only dry stalks remain, and the order of events is much harder to recover.

**R3 (03-02):** "Jürgens and Gröngröft report finding sand termites at more than seventeen hundred fairy circles."

**R4 (04-01):**
> When Getzin's team dug up those dead seedlings, the roots in their samples showed no sign of being eaten. They were as long as the roots of living grass outside, sometimes longer. Visible root damage turned up only fifty to sixty days after the rain, long after the plants had died.

**R6:** 05-02 câu 1: "In three plots near Mount Jagkop, the first good rains after a long drought, in 2021, left one thousand and ninety-two established circles filling in with grass. Only fifteen new circles formed." 05-03 câu 1: "In later seasons, some of those closing circles opened up again."

**R7 (thay toàn bộ 07-01..07-03, cue mới 07-01 và 07-02):**
> Put the two predictions beside the same live seedling. If termites are responsible, root damage should appear before the plant declines. If water is, the plant should lose access to moisture while its roots are still intact. Then change one thing at a time. Keep termites away from some seedlings without changing how water enters the soil, and vary the water reaching others. Run both tests at more than one site. If seedlings with intact roots keep dying as the top ten centimeters dry, even where termites are kept out, the water case gets stronger. If chewed roots come first, the termite case does.

**R8 (câu hỏi cuối):**
> At Jagkop, fifteen new circles opened in the same wet year that more than a thousand began to close. If you could dig beneath one of those new circles in the first three weeks after rain, which would you expect to find: chewed roots, or intact roots in drying sand?

08-01, sửa câu gộp ảnh drone: "The repeat drone maps show the pattern responds to rain, which any explanation has to account for." (thay "The repeat drone maps show that water and rainfall matter at the landscape scale too.").

**Tiêu đề:** giữ "keep appearing" nếu áp dụng R6 và R8 (vòng mở lại, vòng mới). Nếu không, đổi thành "What Keeps Namibia's Fairy Circles Bare?" để khớp câu trả lời và có từ khóa tìm kiếm.

## 9. Cue mẫu

```text
05-03 On "In later seasons, some of those closing circles opened up again." / Picture + source: S1 Fig. 1 (Jag-1, M/C/O panels), Getzin et al. 2024, Landsc Ecol 39:122, CC BY 4.0; register on fixed terrain, alternate 2020 → 2021 → later panel, slow 5% push / Text: 2020 · 2021 · LATER / Label: GETZIN ET AL. 2024 · CC BY 4.0 / Exit on: "Watch what a closing circle does to the question." / Fallback: authored plan of one marked ring closing then reopening, fixed rock landmark · SCHEMATIC

04-01 On "When Getzin's team dug up those dead seedlings," / Picture + source: Mendeley 10.17632/4m3c54btmk.1 Fig. A.4 (Bra-4: dead FC grasses vs vital matrix grasses), hold 7 s, slow push to root tips; then Video A.2 excavation 5 s / Text: INSIDE CIRCLE · OUTSIDE / Label: GETZIN ET AL. 2022 · CC BY 4.0 / Exit on: "Here is how the grasses at the rim enter the story." / Fallback: Fig. A.1 (Kam-1) same treatment; else bright authored root pair · SCHEMATIC
```
