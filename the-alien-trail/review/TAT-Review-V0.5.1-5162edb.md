# Phản biện V0.5.1 · The Alien Trail

- Người phản biện: Tèo (Claude) · 12/12/2026
- Bản rà: commit ghim `5162edb871678ef1e98046dafbe6dae03ca1e074`. Lời thu và cue lấy từ `RESEARCH_SCRIPTS` bằng script. Diff so với `7a84cd8`.
- Phạm vi: chỉ phản biện. Không sửa repo, trạng thái, hồ sơ bàn giao hay tiêu đề đang hiển thị.
- Cách tính: 113 từ/phút, đếm theo khoảng trắng. Mọi mốc giây là ước tính, chưa có bản thu.
- Kiểm tự động trên 6 tập có cue: tổng A/B/C/D khớp header; mốc `~mm:ss` của mọi cue khớp số từ (±2 s); D = 0 ở cả 6 tập; không cue nào có A quá 8 s. Lỗi neo câu (On / Exit / Finish) được liệt kê bên dưới.

---

## 0. Kết luận nhanh

1. **Phần Tí sửa theo V0.5 phần lớn đã đạt.** Các mục đã đạt:
   - T20: hết "opening exercise" và "made-up"; đã đổi sang "no reply should be sent"; có đủ ba thẻ.
   - T17: 435 đã có đơn vị.
   - T14: đã đổi câu "approved" và bỏ con số 5,6 tỷ USD.
   - T08: đã tách hai nhãn MEASURED và MODEL.
   - T16: D = 0, GoFast có nhãn riêng.
   - 14 tập Unallocated: 13 tập đọc xong câu hỏi mở trước giây 30.
2. **Vướng lớn nhất mới lộ ra khi xem tệp FLIR gốc:**
   - Từ khoảng 00:18 đến 00:41, camera chuyển sang chế độ **TV (ánh sáng nhìn thấy)**, không phải hồng ngoại.
   - Cue 4.7 và 4.8 đang dùng khung 00:30 để nói về "no infrared plume". Đây là lỗi nội dung.
   - Từ khoảng 00:33, góc phải màn hình có trường **RNG**. Các thẻ chữ "Range unknown" hoặc "Range —" đặt lên những khung này sẽ mâu thuẫn với chính hình.
   - Có 9 trên 21 cue FLIR cần đổi timecode.
3. **Chỗ cắt và dời còn để lại cue bám vào câu đã bỏ:**
   - T03: cue 5.3 và 6.3.
   - T14: cue 1.4, 5.6, 5.6a và 5.6b.
   - Câu nối mới ở T16 ch2 bị hẫng.
4. **Câu hỏi mở:** chỉ T17 vượt 30 s khi có 3 s giữ hình trước lời. Tập này chỉ cần bỏ 2 từ.

---

## A. Lỗi phải sửa trước khi thu

| # | Tập · chương | Hiện tại | Thay bằng (EN) | Căn cứ |
|---|---|---|---|---|
| A1 | **T16 · ch2** (câu nối sau cắt) | "The public file is the clip. Fravor later dated the release to 2017. The official release came in 2020, and we'll use that date." | "The public file is the clip. *Fravor's statement dates the release to 2017, the year of the second unauthorized release. The authorized release came in 2020.*" | Câu hiện tại nhảy từ "phần thiếu trong hồ sơ" sang "ngày phát hành" mà không có nối. Câu thay gắn 2017 vào mốc DoD vừa nêu ("unauthorized releases in 2007 and 2017"), nên không còn hai năm trôi nổi. [DoD 27/4/2020; lời khai Fravor tr. 2] |
| A2 | **T03 · ch4→ch5** (ý lặp ngay sau chỗ dời) | Cuối ch4: "On its own, that silence would have proved little. Next to the family…". Đầu đoạn 2 ch5: "One helpful distinction here is between a failed follow-up and a successful explanation. A quiet later scan is useful when the observing conditions are known." | "*That is the difference between a failed follow-up and a successful explanation.*" (25 → 12 từ). Cue 5.2 đổi On theo câu mới. | Ý "lần quan sát lại im lặng" vừa nói ở cuối ch4, nhắc lại sau khoảng 40 s. |
| A3 | **T14 · ch5** ($110 triệu) | "…for Mars Future Missions, including work on instruments and landing systems that could support a future return." | "*It provided about one hundred and ten million dollars for Mars Future Missions, including radar, spectroscopy and landing technology for missions in the coming decade.*" | Congressional Record 8/1/2026, tr. H264 liệt kê "radar, spectroscopy, entry, descent, and landing" và công nghệ cho các sứ mệnh thập niên tới. Văn bản **không** nói "support a future return". |
| A4 | **T14 · ch4** (lặp với ch5) | "The team also released its data so other scientists can try to confirm or refute it. To go further, someone has to test that last route: try to make the same spots from the same ingredients, without life. And the strongest test would use the rock itself." | Bỏ ba câu (khoảng 45 từ, 24 s). Chương 4 kết ở "…Katie Stack Morgan said non-biological explanations are less likely, but cannot be ruled out." | Cả ba ý đều được nói lại ở ch5 ("What would move the verdict?…", "It released its data…"). Sau khi dời khối MSR xuống ch5, các ý lặp đứng sát nhau. |
| A5 | **T17 · mở** | "The display around it holds the numbers to test that." | "*The display holds the numbers to test that.*" | 51 từ = 27,1 s; cộng 3 s giữ hình là 30,1 s. Sau khi sửa còn 49 từ = 29,0 s. |
| A6 | **T08 · ch5** (câu trả lời) | "Roughly ten times Earth's level of those gases, around a small dim star, …" | "…*around a white dwarf*, with days of Webb time…" | Ch3 đã gọi đúng là white dwarf. "small dim star" làm lệch thuật ngữ. Số liệu 10 lần, 1,2 ngày (CCl₃F) và 1,7 ngày (CF₄) **đã xác minh** trong tóm tắt Lin et al. 2014. Chi tiết sao lùn trắng chưa thấy trong tóm tắt, cần đối chiếu thân bài. |
| A7 | **T19 · ch5** (tuyên bố IAA) | "Once a detection is confirmed, the result is reported in full and in the open." | "*Once a detection is confirmed, the result should be reported in full and in the open.*" | IAA June 2026, Nguyên tắc 3 dùng "should". Cùng lỗi đã sửa ở T20. |
| A8 | **T19 · ch5** (hai bước) | Chỉ hồ sơ Venus nói rõ bước ("even the first step is disputed"). Bốn hồ sơ còn lại chưa gắn với bước nào. | Thêm một câu chốt sau mỗi hồ sơ (+38 từ):<br>Wow!: "*Step one is only half done: one receiver, never recovered.*"<br>BLC1: "*Both steps done: identified, then explained as interference.*"<br>Cheyava Falls: "*Step one is done. Step two is open.*"<br>Tic Tac: "*Even step one is incomplete in public: no record pins down range or motion.*" | Ông chủ yêu cầu năm hồ sơ áp dụng rõ "identify the signal / explain its source". Hiện chỉ Venus đạt. |
| A9 | **T18 · ch5** (thiếu câu trả lời trước bridge) | Chương 5 kết bằng quy trình. Bridge chuyển sang chủ đề khác. | Thêm cuối ch5: "*So the fragment would have to show three things together: an unbroken record from discovery to lab, a material or isotope signature no known natural or human source makes, and the same result from independent labs working on separate pieces.*" | Câu hỏi mở: "What would a fragment and its chain of custody have to show…?". Hiện chưa có câu trả lời. |
| A10 | **T07 · mở và kết** | Câu hỏi: "What would separate warm dust from a galaxy full of technology?" Tiêu đề đề xuất: "Could We See an Alien Civilization's Waste Heat?" | Câu hỏi: "*Could we see that heat, and tell it from dust?*" (49 từ, 26 s). Thêm cuối ch5: "*Below that level, warm dust and technology look alike, and each red galaxy needs its own follow-up.*" | Đoạn kết đã trả lời "có thấy được không" nhưng chưa trả lời vế "phân biệt với bụi". |
| A11 | **T11 · ch5** (khớp với T14) | "…made completing Mars Sample Return its highest scientific priority…" rồi "For a sample we could one day hold in a lab, Mars came first." | Thêm sau câu đó: "*By 2026, Congress had declined to fund that return plan.*" | Decadal Summary đã xác minh: MSR ưu tiên cao nhất; Uranus là flagship số 1, Enceladus Orbilander số 2. Nhưng T14 kể việc Quốc hội không cấp tiền cho MSR. Nếu không có câu này, T11 khiến người xem hiểu MSR vẫn đang tiến hành. |

**Đã đạt, không cần sửa:**
- T01, chỗ cắt ch5: hai câu thay mới nối thẳng vào Verdict, không hẫng.
- T03: đoạn "The team also went back to the sky…" đặt cuối ch4 đọc trôi. Bridge (84 từ) đạt.
- T14: chương 3 (72 từ) mở thẳng vào phép đo. Khối MSR đặt sau "Other tests need the rock itself" là đúng chỗ.
- T02, T05, T08, T10: câu trả lời nằm trước bridge và trả đúng cả hai vế câu hỏi mở.
- T09: tiêu đề, câu hỏi mở và câu kết khớp nhau.
- T14 (tiêu đề đề xuất): khớp.
- T20: không còn "opening exercise" hay "made-up". Đã có "no reply should be sent" (IAA Nguyên tắc 7, đã xác minh). Thẻ HYPOTHETICAL SCENARIO hiện từ khung đầu. Có MOCK DATA và ARCHIVAL ESTIMATE.
- T17: 13.000 ft ≈ 4 km, 40 mph ≈ 65 km/h, 22 s và 435 mph "over the ground" đều có đơn vị (NASA UAP tr. 28).

### Đối chiếu tiêu đề · câu hỏi mở · câu trả lời

| Tập | Tiêu đề hiện tại → đề xuất | Câu hỏi mở | Câu trả lời cuối tập | Kết luận |
|---|---|---|---|---|
| 07 | Where Would an Alien City Hide Its Heat? → Could We See an Alien Civilization's Waste Heat? | Phân biệt bụi với công nghệ? | Thành phố biến mất; chỉ cỡ sao hoặc thiên hà mới thấy được; không thiên hà nào trên khoảng 85% | ⚠️ thiếu vế "bụi" (A10) |
| 09 | The Visitor Called ʻOumuamua → What Pushed ʻOumuamua? | What could have supplied the extra push? | Chưa ngã ngũ; khí thoát tự nhiên vẫn khớp; gánh nặng chứng minh thuộc về giả thuyết lạ thường | ✅ |
| 11 | Where Should We Look for Life First? | One search first, which world, which question? | Mars cho mẫu đá, Enceladus cho đại dương hiện tại | ✅ (thêm A11) |
| 14 | The Case for Life on Mars → Is This Mars Rock a Sign of Life? | Made by life, and what would it take? | Potential biosignature; thiếu thí nghiệm, đo tinh hơn và chính mẫu đá | ✅ |
| 18 | What Would an Alien Probe Leave Behind? → How Would We Prove a Fragment Came from an Alien Probe? | Fragment và chuỗi lưu giữ phải cho thấy gì? | Không có câu trả lời | ❌ (A9) |
| 19 | What Would Count as Proof? | Phép kiểm độc lập phải xác lập gì? | "a feature that independent instruments recover, and a source that survives…" | ✅ câu kết; ⚠️ chỉ 1/5 hồ sơ ghi rõ bước (A8) |

### Mốc mở của 14 tập Unallocated (đếm đến hết câu hỏi mở)

| Tập | Từ | Không giữ hình | Có 3 s giữ hình |
|---|---|---|---|
| 02 | 47 | 25,0 | 28,0 |
| 04 | 49 | 26,0 | 29,0 |
| 05 | 47 | 25,0 | 28,0 |
| 07 | 50 | 26,5 | 29,5 |
| 08 | 40 | 21,2 | 24,2 |
| 10 | 48 | 25,5 | 28,5 |
| 11 | 50 | 26,5 | 29,5 |
| 12 | 45 | 23,9 | 26,9 |
| 13 | 50 | 26,5 | 29,5 |
| 15 | 46 | 24,4 | 27,4 |
| **17** | **51** | 27,1 | **30,1** → A5 |
| 18 | 50 | 26,5 | 29,5 |
| 19 | 46 | 24,4 | 27,4 |
| 20 | 48 | 25,5 | 28,5 |

---

## B. Lỗi phải sửa trước khi dựng

### B1. T16 · bảng đối chiếu tư liệu gốc

**FLIR:** DVIDS 955825 · `DOD_110872545` · độ dài 1:16 (bản stream 77 s, xem trước 352×264). Em xem khung trực tiếp trên trang DVIDS ngày 12/12/2026. Bản master cần đăng nhập mới tải được, nên **phải đối chiếu lại trên master**. Sai số khi tua khoảng ±1 s.

- 00:00–00:03: khung xám (leader).
- **00:04–~00:17: IR**, trường nhìn hẹp, mục tiêu ở giữa. Từ 00:15 mục tiêu bắt đầu lóa.
- **~00:18–~00:41: TV.** Nhãn trên cùng đổi từ "IR" sang "TV", nền xám, mục tiêu là vệt tối dài.
- **~00:42–01:16: IR**, trường nhìn rộng hơn, mục tiêu nhỏ.
- **Từ khoảng 00:33–00:36 đến hết:** góc phải có trường **"RNG"** kèm số. Em không đọc và không diễn giải số này.

| Cue | Hiện tại | Hình thực thấy | Thay đổi |
|---|---|---|---|
| 1.1 | play 00:05, 7 s | IR, mục tiêu ở giữa | Đạt: **00:05–00:12** |
| 2.1 | play 12 s từ 00:05, freeze 5 s | 00:15–00:17 lóa, sát chỗ chuyển TV | **00:04–00:14**, freeze 00:14 |
| 2.3 | still 00:10 | IR | Đạt |
| 2.4 | still 00:10, giữ 28 s | IR | Đạt về hình. Giữ tĩnh 28 s quá dài: thêm *slow push-in 100→108%* |
| 3.7 | still 00:12 | IR | Đạt |
| 3.9 | play 00:12, 6 s | Đi qua chỗ chuyển IR→TV | **00:06–00:12** |
| 3.11 | still 00:15 | IR, mục tiêu lóa | Đạt (có thể lấy 00:12 cho sạch hơn) |
| 4.1 | play từ 00:04–00:21, freeze 5 s | Đoạn đề xuất trùm vào TV | **00:04–00:16**, freeze 00:16 |
| 4.2 | play 00:18, freeze 8 s | **Khung chuyển sang TV.** Lời đang đọc "a picture of heat" | **00:43–00:55 (IR)**, freeze 00:55 |
| 4.3 | still 00:18 | Khung chuyển chế độ | **00:12** (IR, đủ vùng số, chưa có RNG) |
| 4.5 | still 00:22–00:45, chữ "Range unknown" | TV; từ khoảng 00:33 có trường RNG, **mâu thuẫn với chữ** | **00:10** (IR), chữ: *RANGE NOT ESTABLISHED IN PUBLIC RECORD* |
| 4.6 | still 00:28 | TV | **00:12** |
| 4.7 | still 00:30, nói về vệt nhiệt | **TV, không phải IR.** Không thể minh họa "no infrared plume" | **00:12** (IR) |
| 4.8 | still 00:30 (cùng 4.7) | Như 4.7 | **00:12**, giữ cùng khung với 4.7 |
| 4.10 | still 00:34, "calibration fields visibly blank" | TV, có RNG | **00:12**. Đặt các ô trống ở **panel bên cạnh**, không vẽ đè lên khung chính thức |
| 4.11 | still 00:36 | TV, có RNG | Đạt (chữ không nói gì về khoảng cách). Ưu tiên khung IR 00:12 để thống nhất |
| 5.8 | still 00:12 | IR | Đạt |
| 5.10 | play 00:21, 9 s; lời "recorded an infrared clip" | TV | **00:43–00:52 (IR)** |
| 5.11 | still 00:36, chữ "Range —" | Có trường RNG, **mâu thuẫn** | **00:12** |
| 6.3 | play từ 00:04–00:21, freeze 6 s | Trùm vào TV | **00:04–00:16** hoặc 00:43–00:55 để khác 4.1 |
| 6.4 | still 00:36 | TV, có RNG | Đạt; nên đổi sang 00:12 |

**GoFast:** DVIDS 956683 · `DOD_110886776` · 0:34 (stream 1280×720).
- 00:00–00:01: đen.
- 00:02–00:10: dò tìm, chưa khóa mục tiêu.
- Khoảng 00:11: xuất hiện khung bắt mục tiêu.
- Từ 00:13: đã khóa, có số khoảng cách, mục tiêu giữ ở giữa khung trong khi mặt biển trôi.
- Trường ngày trên DVIDS ghi 11.01.2016. Dùng mốc tháng 1/2015 theo DoD và AARO, như ghi chú [8].

| Cue | Hiện tại | Hình thực thấy | Thay đổi |
|---|---|---|---|
| 4.4 | play 00:05–00:17 | Phần lớn là đoạn chưa khóa. Lời đang nói về "a measured range" | **00:11–00:23**, giữ 00:23 tối đa 5 s. Nguồn sửa từ [3, 6] thành **[8, 10]** |
| 6.6 | play 00:05–00:14 | Chưa khóa | **00:14–00:22**: đã khóa, mục tiêu đứng giữa khung, biển trôi. Khớp "same apparent motion" |

**Phiên điều trần:** video chính thức nhúng trên trang Ủy ban Oversight là YouTube `KQ7Dw-739VY` (kênh GOP Oversight, 2:34:35). Mốc lấy theo transcript. Bốn khung đánh dấu ✔ em đã xem hình trực tiếp.
- 41:49–42:30: tuyên thệ (✔ 41:55, cảnh rộng, nhân chứng giơ tay).
- 50:47: chủ tọa mời Fravor.
- 51:02–55:5x: lời mở đầu của Fravor (✔ 51:10 cận cảnh, biển tên "CDR. Fravor (Ret.)").
- 53:11: câu về độ cao 15.000/12.000 ft (✔ 53:15).
- 55:46: phần kết lời mở đầu (✔ 55:50).

| Cue | Lời đang đọc | Mốc đề xuất | Ghi chú |
|---|---|---|---|
| 1.2 | "David Fravor described seeing a white object." | 51:10 | ✔ cận cảnh, có biển tên |
| 3.1 | written statement, Nov 2004 | 51:02–51:12 (still 51:10) | ✔ |
| 3.2 | mô tả Tic Tac | 52:47–53:15 (still 53:15) | ✔ khung; đoạn nói khớp transcript |
| 3.6 | băng radar | still 55:50 | Chưa định vị đoạn Fravor nói về băng radar. Đây là khung minh họa |
| 3.7 | "two records…" | 51:10 | Như 1.2 |
| 3.8 | "a pilot's account" | 53:15 | ✔ |
| 5.1 | radar record | 55:50 | ✔ khung |
| 5.5 | "A statement… is not the radar record." | 55:50 | ✔ khung |
| 5.8 | "what this file supports" | 51:10 | ✔ |
| 5.9 | "under oath" | **41:52** (tuyên thệ) | ✔ 41:55. Nhãn: *SWEARING-IN · 26 JULY 2023* |
| 6.2 | "testified under oath" | 41:52 hoặc 53:15 | ✔ |

### B2. T16 · các điểm khác

- **4.7 và 4.8:** dùng cùng khung (đạt), nhưng khung phải đổi sang IR như bảng trên. Chữ "FRAVOR: NO IR PLUME (HIS READING)" quy đúng cho Fravor (đạt).
- **4.4 và 6.6:** có chữ GOFAST riêng (đạt). 4.4 dừng hình tối đa 5 s (đạt).
- **Fallback chưa độc lập:**
  - Cue 1.3, 3.10, 6.5 dùng fallback "matching published figure or credited crop [1, 4]", tức vẫn cần FLIR và ảnh điều trần. Đổi thành: *"Two authored lanes — WITNESS ACCOUNT · 26 JULY 2023 and OFFICIAL IR VIDEO · NOV 2004 — with no imagery, labelled ILLUSTRATION."*
  - Các cue FLIR khác (khung IR tự dựng) và cue điều trần (thẻ nhân chứng) đã độc lập (đạt).
- **Nhãn thiếu credit điều trần:** cue 3.7 và 5.8 ghép ảnh điều trần với khung FLIR nhưng Label chỉ ghi "STILL FROM OFFICIAL VIDEO · U.S. Navy/DoD via NAVAIR". Thêm: *"+ U.S. House Oversight Committee hearing, 26 July 2023"*.
- **Cue 5.7:** "Hold a schematic" giữ tĩnh 35 s. Dựng dần từng làn: *radar → flight data → sensor settings → shape/colour/sound*, mỗi làn hiện khi lời đọc đến.
- **Chữ tĩnh của sáu tập có cue:** A dài nhất 7 s (T16 2.3, 2.4, 3.2, 4.10). Đạt mức khoảng 8 s.

### B3. T03

**Cue 5.3** đang bám vào câu đã cắt. Hình hai trang bài báo và mũi tên theo "see what changed the interpretation" không còn câu tương ứng. Thay bằng:

```text
On: "Consider the decision a future observer faces when the software flags another sloping trace." | Picture + source: Start on a tight waterfall window around the BLC1 trace (Smith et al. 2021, Fig. 1) [1]. On "There is also value in preserving a larger frequency window", widen to the full receiver span with the related traces (Sheikh et al. 2021) [2]. On "Those files can hold a positive test of an ordinary cause", highlight one related trace. | Text: KEEP THE WIDE FILE | Label: PUBLISHED EVIDENCE · Smith et al. 2021 / Sheikh et al. 2021 | Exit on: "BLC1 looked promising precisely because one narrow view left some causes hard to see." | Fallback: Authored narrow-window vs. full-band schematic, labelled ILLUSTRATION. | A 0 s · B 8 s · C 19 s · D 0 s
```

**Cue 6.3** đang bám vào câu đã cắt "That makes the process worth studying…". Hình zoom-out băng tần không phục vụ câu đang đọc về kính thứ hai. Thay bằng:

```text
On: "Now imagine that, during the original scans, another telescope was looking at the same direction on a separate receiver." | Picture + source: Two lanes on a shared UTC and frequency axis. Top lane: the Parkes BLC1 trace (Smith et al. 2021, Fig. 1) [1]. Bottom lane: a second receiver drawn as an empty outline. On "Suppose it left a trace of its own, or that its record stayed blank", toggle the bottom lane between a dashed trace and a blank lane. On "If both saw the signal", apply a labelled correction step and align the two traces. | Text: SECOND RECEIVER · HYPOTHETICAL | Label: PUBLISHED EVIDENCE (Parkes lane) + ILLUSTRATION · HYPOTHETICAL (second lane) | Exit on: "Which parts of a candidate would a second telescope actually have to reproduce?" | Fallback: Both lanes authored, labelled ILLUSTRATION. | A 0 s · B 4 s · C 34 s · D 0 s
```

**Cue 6.6:** Label đang là "PUBLISHED EVIDENCE" cho làn minh họa ("[2; illustrative]"). Đổi thành *"ILLUSTRATION · HYPOTHETICAL second observation"*.

### B4. T14

| Cue | Lỗi | Sửa |
|---|---|---|
| 1.4 | Text vẫn là câu hỏi cũ "What could the rover establish?" | *Text: MADE BY LIFE?* |
| 3.6 | "Finish the motion by" trùng chính câu On | Đổi sang *"Finish the motion by: 'Those measurements are real, and they have been published.'"* |
| 5.6 | Finish-anchor "The team took one more step that matters." nằm **sau** Exit | Bỏ mệnh đề Finish. Giữ Exit "The core from Cheyava Falls joined a growing collection." |
| 5.6a | Finish-anchor là câu cũ ("…it was one of twenty-seven rock cores…"), không còn trong lời thu | Neo lại: *"By the time the result was published in 2025, Perseverance had gathered twenty-seven rock cores."* Exit on: *"Ten tubes at Three Forks were left as a backup."* (22 s) |
| 5.6c (mới) | Ảnh Three Forks đang hiện lúc lời đọc về ngân sách | `On: "Ten tubes at Three Forks were left as a backup." \| Picture + source: Three Forks depot image with tubes on the surface [6]. \| Text: THREE FORKS DEPOT · 10 TUBES \| Label: PUBLISHED EVIDENCE · NASA/JPL-Caltech \| Exit on: "In January 2026, the congressional spending agreement…" \| Fallback: Credited Perseverance sample-tube image [1]. \| A 0 s · B 5 s · C 0 s · D 0 s` |
| 5.6b | Ảnh depot; Exit nằm lấn sang câu về dữ liệu | Excerpt H264 5 s, sau đó thanh ngân sách đặt trên khung mặt Sao Hỏa trung tính. Chữ: *"DOES NOT SUPPORT THE EXISTING MSR PROGRAM" · $110M MARS FUTURE MISSIONS*. Exit on: *"The team took one more step that matters."* Cue 5.7 bắt đầu ở câu này (khoảng 30 s) |

### B5. T01

- Cue 5.5 ("Repeat observation · example") và 6.6 ("Repeat later · simultaneous capture") là hình giả định nhưng gắn nhãn "EDITORIAL SEQUENCE". Đổi thành *"ILLUSTRATION · EXAMPLE, NOT A REAL OBSERVATION"*.
- Cue 5.6 vẽ một làn trống nhưng gắn "PUBLISHED EVIDENCE". Đổi thành *"PUBLISHED EVIDENCE (printout) + ILLUSTRATION (empty lane)"*.

### B6. T08 và T20

- **T08:** hai khung MEASURED · JWST và MODEL · LIN ET AL. 2014 **dựng tách được** (đạt). Thêm chỉ dẫn: *"Plot the CFC model on its own wavelength axis; do not align it with the NIRSpec axis of the measured spectrum."* Các dải CFC nằm ở hồng ngoại giữa, ngoài dải của phổ WASP-39 b. Nếu đặt chung trục, người xem sẽ hiểu là cùng một phép đo.
- **T20:** Source [4] ghi "sections V–VII and Table 1". Table 1 chỉ là bảng nhật ký quan sát tháng 8/1977. Tọa độ và tần số nằm ở **Table 4** → sửa thành *"Section 8.2 and Table 4"*.

---

## C. Mục cần ông chủ quyết định

1. **T16 · trường RNG trên FLIR.** Từ khoảng 00:33 màn hình có trường "RNG" kèm số. Lời thu nói "his account cannot tell us the range to the object in the clip" và "Neither record… establishes how far away the object was". Hai câu này vẫn đứng được nếu hiểu là "không có phân tích chính thức nào xác lập khoảng cách", nhưng người xem tinh ý sẽ thấy con số. Có hai phương án:
   - **(a) Khuyến nghị.** Chỉ dùng khung 00:04–00:17 cho mọi chữ về khoảng cách (như bảng B1), giữ nguyên lời.
   - **(b)** Thêm vào ch4 sau "Around the edges, the display shows numbers…": *"Late in the clip, a range field appears. We found no official analysis that explains what it measured."* Câu này cần Tí kiểm lại báo cáo AARO hoặc NASA trước khi dùng.
2. **T16 · độ dài clip.** Lời thu ghi "According to Fravor, it runs about ninety seconds". Tệp chính thức dài 1:16. Câu đã quy cho Fravor nên không sai. Có thể thêm *"The public file runs seventy-six seconds."* (6 từ).
3. **T14 · 11:45.** Lời đã đủ để duyệt ngoại lệ:
   - Câu hỏi mở được trả lời đủ hai vế. Hồ sơ có một vật chứng chính và đủ các phép đo. Phần bị cắt là phần lạc trục, không phải vật chứng còn thiếu.
   - Sau A4, tập còn khoảng 11:25.
   - Em đề xuất **duyệt ngoại lệ khoảng 11:25**, không độn thêm.
   - Nếu ông chủ muốn giữ mức 12 phút: thêm khoảng 70 từ mô tả PIXL và SHERLOC đo gì ở ch4, sau khi Tí mở Hurowitz et al. 2025 (phần Methods).
4. **Các quyết định ở mục C của lượt V0.5 vẫn chờ chốt:**
   - Thời lượng ngoại lệ 05, 08, 11, 15.
   - Đưa 02 và 18 lên 12 phút.
   - Bốn tiêu đề mới (07, 09, 14, 18).
   - Thứ tự viết 17 → 04 → 19 → 20.

---

## D. Nguồn đã đối chiếu lượt này (12/12/2026)

- **Méndez et al. 2025 (arXiv 2508.10657v1):**
  - Eq. 4: ≥ 256 ± 63 Jy, là giới hạn dưới.
  - §8.2 và Table 3: không có đài UHF Ohio phát trên các kênh hài bậc 2 và 3.
  - Table 4: 1420,726 ± 0,005 MHz; J2000 19:25:02 / 19:27:55, −26:57.
  - Tác giả nghiêng về nguồn gốc thiên văn.
  - **Số trang 7, 11, 14 chưa xác minh:** bản HTML không có số trang. Mục, phương trình và bảng đều đúng.
- **Congressional Record 8/1/2026, tr. H264:** câu trích MSR và $110 triệu đã xác minh, kèm danh mục sử dụng tiền (xem A3).
- **Public Law 119-74:** H.R. 6938, CJS; Energy-Water; Interior Appropriations Act 2026, ký ngày 23/1/2026.
- **Decadal Summary (Origins, Worlds, and Life):** MSR là ưu tiên khoa học cao nhất; Uranus Orbiter and Probe là flagship số 1, Enceladus Orbilander số 2.
- **Lin, Gonzalez Abad & Loeb 2014 (tóm tắt):** CF₄ và CCl₃F; khoảng 10 lần mức Trái Đất; 1,2 và 1,7 ngày JWST. Chi tiết sao lùn trắng chưa thấy trong tóm tắt.
- **IAA June 2026:** Nguyên tắc 2 (không bắt buộc công bố khi đang kiểm), Nguyên tắc 3 ("should"), Nguyên tắc 7 ("no reply should be sent").
- **DVIDS 955825 và 956683:** xem khung trực tiếp (B1). **Chưa đối chiếu trên bản master.**
- **Phiên điều trần:** trang Oversight và YouTube `KQ7Dw-739VY`. Có transcript và 4 khung đã xem.

---

## Prompt gửi Tí

```text
Tí ơi, Tèo đã rà V0.5.1 (commit 5162edb). Báo cáo đầy đủ ở file TAT-Review-V0.5.1.md. Lượt này chỉ sửa lời thu và cue trong RESEARCH_SCRIPTS. Không đổi tiêu đề đang hiển thị, trạng thái hay hồ sơ bàn giao.

1. Sửa lời trước khi thu (mục A, dùng nguyên văn tiếng Anh trong báo cáo):
   T16 ch2 câu nối năm phát hành (A1); T03 câu "failed follow-up" (A2); T14 câu $110M theo H264 (A3) và bỏ ba câu lặp cuối ch4 (A4); T17 bỏ "around it" (A5); T08 "white dwarf" ở câu trả lời (A6); T19 "should be reported" (A7) và bốn câu chốt hai bước (A8); T18 thêm câu trả lời trước bridge (A9); T07 câu hỏi mở và câu kết (A10); T11 thêm câu MSR 2026 (A11).
   Cách kiểm: đếm lại mốc mở của 14 tập Unallocated, phải ≤ 30 s kể cả 3 s giữ hình. Đặt tiêu đề, câu hỏi mở và câu trả lời cạnh nhau cho 07, 18, 19.

2. Sửa cue trước khi dựng (mục B):
   T16: đổi timecode theo bảng B1. FLIR có ba đoạn: IR 00:04–00:17, TV 00:18–00:41, IR 00:42–01:16; trường RNG xuất hiện từ khoảng 00:33. Không dùng khung TV cho lời về hồng ngoại hay vệt nhiệt. Không đặt chữ "Range unknown / Range —" lên khung có RNG. GoFast 4.4 dùng 00:11–00:23, 6.6 dùng 00:14–00:22. Ảnh điều trần lấy từ YouTube KQ7Dw-739VY theo các mốc 41:52, 51:10, 53:15, 55:50. Sửa fallback của 1.3, 3.10, 6.5; thêm credit điều trần cho 3.7 và 5.8; cue 5.7 dựng dần từng làn.
   T03: thay cue 5.3 và 6.3 bằng bản trong B3; đổi Label cue 6.6.
   T14: sửa cue 1.4, 3.6, 5.6 và 5.6a; thêm cue 5.6c; đổi Exit của 5.6b (B4).
   T01: đổi Label các cue 5.5, 5.6, 6.6 (B5). T08: thêm chỉ dẫn tách trục bước sóng. T20: Source [4] đổi sang Table 4.
   Cách kiểm: mọi neo On / Exit / Finish phải có nguyên văn trong lời thu và nằm đúng thứ tự; A/B/C/D khớp header; D = 0.

3. Các mục cần chốt (mục C): trao đổi với Tèo trước, chưa tự sửa. Với từng mục, Tí trả lời Đồng ý / Không đồng ý với đề xuất của Tèo, nêu lý do và đưa phương án của Tí nếu khác, để hai bên thống nhất một phương án rồi trình ông chủ duyệt:
   C1. Trường RNG trên FLIR. Tèo đề xuất (a): chỉ dùng khung 00:04–00:17 cho mọi chữ về khoảng cách, giữ nguyên lời thu. Phương án (b): thêm câu "Late in the clip, a range field appears. We found no official analysis that explains what it measured." Nếu Tí chọn (b), cần dẫn báo cáo AARO hoặc NASA cho thấy chưa có phân tích chính thức nào về trường này.
   C2. Độ dài clip. Lời đang ghi "about ninety seconds" theo lời Fravor; tệp chính thức dài 1:16. Tèo đề xuất thêm "The public file runs seventy-six seconds." Tí cân nhắc xem câu này có làm loãng mạch ch4 không.
   C3. T14 còn khoảng 11:25 sau A4. Tèo đề xuất duyệt ngoại lệ, không độn thêm. Nếu Tí muốn giữ 12 phút, đưa khoảng 70 từ mô tả PIXL và SHERLOC đo gì, kèm vị trí nguồn trong Hurowitz et al. 2025.
   C4. Các mục còn treo từ V0.5:
       - thời lượng ngoại lệ 05, 08, 11, 15;
       - đưa 02 và 18 lên 12 phút;
       - tiêu đề mới cho 07, 09, 14, 18;
       - thứ tự viết 17 → 04 → 19 → 20.
       Tí nêu lại quan điểm cho từng mục.
   Trả lời theo bảng: Mục | Đề xuất của Tèo | Ý kiến của Tí | Phương án thống nhất đề xuất.
```
