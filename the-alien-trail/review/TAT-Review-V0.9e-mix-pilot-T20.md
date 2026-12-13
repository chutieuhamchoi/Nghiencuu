# TAT · Review V0.9e · Rà bản mix pilot T20

- **File:** `the-alien-trail/pilot/T20/` (12 phần ghép lại). SHA-256 `76d5e51a…c785a937`, khớp trang nghe. MP3 192 kbps, 48 kHz, dài 12:28.03.
- **Đối chiếu với:** kịch bản và cue ở commit `99701c0`; mốc nhạc lấy theo bản chốt `3ff381a` (sting IAA 10:19.8–10:21.0, thẻ IAA ở 10:21.0).
- **Cách rà (đo bằng máy, có giới hạn):**
  - **Lời đọc:** nhận dạng giọng nói (pocketsphinx, bộ từ vựng dựng từ kịch bản) rồi so khớp với 101 câu.
  - **Nhạc:** tương quan chéo với chính các file trong `nhac-nen` để xác định đoạn nhạc, vị trí trong file và mức nhạc so với giọng. Đoạn không nhạc xác nhận thêm bằng các khoảng lặng tuyệt đối (giá trị 0) giữa câu.
  - **Độ to:** chuẩn EBU R128.
  - Em không nghe chủ quan như tai người. Các nhận định "gắt / giữ nhịp" ghi kèm số đo để ông chủ nghe lại.

## 1. Tổng quát

| Hạng mục | Kết quả |
|---|---|
| Độ to | −14,0 LUFS, đỉnh thật −2,0 dBTP, LRA 2,4 LU. **Đạt** (chuẩn khoảng −14 LUFS, ≤ −1 dBTP). |
| Lời đọc | **Đủ 101/101 câu, đúng thứ tự, không thiếu, không lặp.** Khớp 98,6% số từ; phần lệch là lỗi nhận dạng, không phải lỗi đọc. |
| Tốc độ đọc | 122 từ/phút khi đang nói, 111 từ/phút tính cả nghỉ (kịch bản dự toán 113). Các mốc chương khớp cue đến 0,05 s (2:11.03, 3:40.03, 5:53.03, 9:29.03, 11:18.03). |
| Nhạc đúng file và đúng đoạn | B05 (BGM-WON-002 loop) chạy liền mạch qua các đoạn, quay vòng ở khoảng 4:08.3. B01 (BGM-INV-002 loop). B04 ch5 = bản đầy đủ 00:00–00:42. B04 ch6 = 1:13–2:08 bản gốc (đuôi bản 60 s), **không trùng câu nhạc với ch5**. M01 bản 12 s từ 12:16.8. Điểm vào/ra lệch kế hoạch không quá khoảng 0,5 s. |
| Mức nhạc dưới giọng | Trung vị −21,5 dB, p90 −18,0 dB. Đúng dải 18–22 dB, trừ 4 chỗ nhạc phồng lên (mục 3). |
| Đoạn phải giữ khô | 0:00–0:25; 2:11–3:44; 5:53–7:29; 9:02–9:33; 10:21–11:22 đều **không có nhạc** (tương quan ở mức nền 0,03–0,07, và có khoảng lặng tuyệt đối giữa câu). 7 recall 4 s đều khô. |
| T02 | Có đúng 4 lần: 1:16.800, 5:02.800, 5:50.800, 10:19.900. Không có tiếng động hay SFX nào ngoài kế hoạch. |

## 2. Sting T02 gần 10:20

- **Giọng:** câu "…does not decide which report the team can issue." dứt khoảng **10:19.10**. Sau đó **10:19.20–10:19.85 là im lặng tuyệt đối** (giá trị 0).
- **Sting:** khớp T02 ở **10:19.900** (tương quan 0,97); trễ 0,1 s so với kế hoạch 10:19.8.
  - Đạt đỉnh khoảng −31,6 dBFS (RMS 20 ms) sau khoảng 20 ms. Thấp hơn giọng (khoảng −14 dBFS) **khoảng 17–18 dB**, tức nóng hơn mức ghi trong cue (−20 dB dưới giọng) khoảng 2 dB.
  - Tắt dần: −46 dBFS ở 10:20.70, −58 dBFS ở 10:20.80, **về 0 ở khoảng 10:20.88**.
  - Phần đuôi bị cắt chỉ còn quanh −64 dBFS, nghe không thấy.
- **Thẻ IAA:** theo cue ở **10:21.0**. MP3 không có hình, nên kết luận dựa trên mốc dự kiến của thẻ: **đuôi sting dứt trước thẻ khoảng 0,12 s. Đạt.** Giọng "For communication, the IAA's…" vào lại ở khoảng 10:21.05–10:21.10.
- **Có gắt không:** về mức thì không lớn (dưới giọng 17–18 dB). Nhưng sting **vào lạnh**: đi thẳng từ 0,65 s im lặng tuyệt đối lên đỉnh trong khoảng 20 ms, rồi lại về 0 ngay trước giọng. Đây là chỗ duy nhất trong bài sting vào từ im lặng; ba sting kia đều vào khi nhạc nền đang tắt dần. Chưa phải lỗi, nhưng ông chủ cần nghe xác nhận. Nếu thấy chói, chỉnh như mục 4, M2.

## 3. Chỗ nhạc lấn lời (nhạc phồng lên khoảng −15 đến −16 dB dưới giọng)

| Mốc | Nhạc | Hiện tượng | Lời đọc lúc đó |
|---|---|---|---|
| 1:43.5–1:46.5 | B05 (vị trí file khoảng 73 s) | Câu nhạc tự phồng, −15,5 dB dưới giọng | "…keep it with the record." |
| 3:50.5–3:53.5 | B05 (file khoảng 101 s) | −15,0 dB | "Perhaps the second telescope had already looked away…" |
| 4:35.5–4:41.5 | B05 (file khoảng 27–30 s, chỗ nhạc vào lại mạnh sau vòng lặp) | −15,6 dB | "The third decision comes before the two plots are aligned: each team saves its original result…" |
| 10:00.6–10:03.6 | B04 (file khoảng 27 s) | −16,1 dB. **Nhạc phồng đúng câu "Third, they might confirm a detection…"**, dễ khiến khả năng thứ ba nghe như kết luận | "Third, they might confirm a detection after independent verification." |
| 12:16.8–12:24.2 | M01 | −18,2 dB dưới câu kết, nóng hơn mức −20 dB khoảng 2 dB | "The next time a candidate appears, those are the records…" |

## 4. Đề xuất sửa

**Không có lỗi chặn.**

| Mã | Mốc | Sửa |
|---|---|---|
| M1 | 1:43–1:47, 3:50–3:54, 4:35–4:42 | Kéo B05 xuống thêm 3 dB (tự động hóa mức hoặc ducking mạnh hơn), đưa về khoảng −19 dB dưới giọng. |
| M2 | 10:19.9 | Nếu nghe thấy gắt: hạ sting 2 dB (về khoảng −20 dB dưới giọng) và thêm fade vào 30–40 ms. Giữ mốc kết thúc trước 10:21.0. |
| M3 | 10:00–10:04 | Hạ B04 3 dB dưới câu "Third, they might confirm a detection…", cho mức nhạc không nhấn vào khả năng "confirm". |
| M4 | 12:16.8–12:24.2 | Hạ M01 2 dB dưới câu kết; từ 12:24.2 trả về mức gốc để đuôi M01 bung tự nhiên. Đuôi M01 hiện còn đủ tới khoảng 12:27.5 (tắt dưới −80 dBFS). |
| M5 | Toàn bài (bản thu thật) | Các khoảng nghỉ giữa câu đang là im lặng tuyệt đối (0) ở mọi đoạn khô. Bản cuối nên lót room tone khoảng −60 dBFS cho đoạn khô không "chết" hẳn, nhất là 10:19.2–10:19.85 trước sting. |

**Chỉ cần nghe xác nhận (máy không kết luận được):**

- **4:08.3**: chỗ B05 quay vòng, nằm dưới câu "Perhaps a line at the level…". Có năng lượng tần số cao ở 4:08.42–4:08.55, nhiều khả năng là phụ âm "s/l" của giọng, nhưng cần nghe xem có tiếng tách không.
- **2:11–3:44**: đoạn 93 s khô, đọc 119 từ/phút, chỗ nghỉ giữa câu ngắn và đều. Về kỹ thuật thì sạch; giữ được nhịp hay không còn tùy cảm nhận với giọng nháp.
- **Chữ máy nhận dạng kém**, có thể là chỗ khó nghe với giọng nháp: 0:22 "to test it is gone"; 1:04 "A filename"; 6:00–6:06 "A similar line shape is one comparison; a common direction is another."; 6:16 "The Méndez reanalysis"; 9:50 "Describe the tests completed…". Nghe lại phát âm "Méndez" và "IAA's" (10:21).
- **0:25.0**: B05 vào ngay từ đầu file loop, không có fade, trùng điểm cắt chương. Chấp nhận được; nghe xem có cụt không.

## 5. Kết luận

**Bản pilot T20 đạt để đi tiếp.** Lời đủ và đúng thứ tự, độ to đạt chuẩn, nhạc đúng file và đúng đoạn, các đoạn khô và recall sạch, sting IAA dứt trước thẻ. Sửa M1, M3, M4 ở vòng mix kế tiếp. M2 và M5 tùy ông chủ nghe. Các điểm "nghe xác nhận" cần tai người.
