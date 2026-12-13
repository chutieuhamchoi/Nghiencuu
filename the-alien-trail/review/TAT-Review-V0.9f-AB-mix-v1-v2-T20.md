# TAT · Review V0.9f · Đo A/B mix T20 v1 ↔ v2

- **v1:** `audio-00…11.bin` ghép, SHA-256 `76d5e51a…c785a937`. **Khớp.**
- **v2:** `T20-pilot-mix-v2.mp3` (commit 6ccf190), SHA-256 `5bfc08ab…f89018`. **Khớp**, cả bản trong repo lẫn bản tải từ GitHub Pages.
- **Cách đo:** giải mã cả hai về PCM 48 kHz stereo; căn mẫu; tính tín hiệu hiệu v2 − v1; chiếu lên nhạc gốc đã căn trong `nhac-nen/mp3`; đo EBU R128.
- **Chưa nghe bằng tai.** Các mục nghe ghi rõ là "chờ nghe".

## 1. Căn mẫu và phần ngoài 5 vùng chỉnh

- **Độ lệch thời gian v2 so với v1:** 0 mẫu. Hai bản đều dài 748,000 s.
- **Ngoài 5 vùng:**
  - Hiệu v2 − v1 ở mức **−88,2 dBFS RMS**, lớn nhất −57,1 dBFS.
  - So với tín hiệu (−16,8 dBFS) là khoảng 71 dB, tức chỉ còn sai số mã hóa MP3 lần hai.
  - Đều theo từng phút (−86 đến −93 dBFS). Không có thay đổi nội dung.

## 2. Trong 5 vùng (đo trên MP3 v2 đã giải mã)

| Vùng | Mức hạ thực tế | Nhạc/giọng v1 → v2 | Giọng (phần dư sau khi bỏ nhạc) | Biên (hiệu tần số cao > 6 kHz, khung 20 ms) |
|---|---|---|---|---|
| B05 01:42.7–01:47.3 | **−2,96 dB** | −15,2 → −18,1 | không đổi (lệch −49,7 dB so với giọng) | lớn nhất −75,7 dBFS |
| B05 03:49.7–03:54.3 | **−2,91 dB** | −15,9 → −18,8 | không đổi (−45,6 dB) | lớn nhất −75,3 dBFS |
| B05 04:34.7–04:42.3 | **−3,02 dB** | −16,1 → −19,1 | không đổi (−49,7 dB) | lớn nhất −79,7 dBFS |
| B04 09:59.7–10:04.3 | **−2,94 dB** | −15,2 → −18,1 | không đổi (−53,1 dB) | lớn nhất −76,1 dBFS |
| M01 12:16.8–12:24.5 | **−1,99 dB** | −18,3 → −20,3 | không đổi (−58,6 dB) | 12:16.8: −85,6; 12:24.2: −103,3; 12:24.5: −120,2 dBFS |

- **Biên:** không có tiếng tách. Mọi gai tần số cao ở biên đều dưới −75 dBFS.
- **M01 vào ở 12:16.8:** hiệu tăng dần theo đúng đường vào mềm của chính file M01 (khoảng −70 lên −51 dBFS trong khoảng 0,16 s), không có bước nhảy.
- **Trả mức 12:24.2–12:24.5:** hiệu giảm mượt từ −55 về −120 dBFS.
- **Tiếng bơm:** về đo đạc, hệ số chỉnh là một đường mượt (cửa sổ 3 s, ramp 0,3 s), không bám theo nhịp giọng, nên không tạo bơm mới. **Chờ nghe xác nhận.**

## 3. Độ to và sting T02

- **v2:** −14,0 LUFS, LRA 2,4 LU, đỉnh thật −2,0 dBTP. **Đạt.**
- **Sting** (v1 và v2 trùng từng mốc):

| Mốc | Thời điểm | So với thẻ IAA 10:21.0 |
|---|---|---|
| Bật | 10:19.900 (đỉnh mẫu −22,2 dBFS; RMS 50 ms lớn nhất −29,8 dBFS; lên đỉnh dưới 10 ms) | — |
| Dưới −60 dBFS | **10:20.785** (RMS 5 ms) / 10:20.82 (RMS 20 ms, như ghi chú dựng) | sớm hơn **0,215 s** (0,18 s nếu tính khung 20 ms) |
| Về mức nền (0 tuyệt đối) | **10:20.900** | sớm hơn **0,100 s** |
| Giọng vào lại | 10:21.037 | — |

- **Kết luận về M2:** **không bắt buộc ở v2.**
  - Về mức thì sting nhỏ, khoảng 16 dB dưới RMS giọng.
  - Cú vào nhanh (dưới 10 ms) đi thẳng từ im lặng tuyệt đối. Nếu tai ông chủ thấy chói thì áp M2 (−2 dB, fade vào 30–40 ms; mốc tắt vẫn trước 10:21.0).
  - Khi lót room tone (M5), cú vào sẽ bớt lạnh.

## 4. Phát hiện mới (có sẵn từ v1, không do v2 gây ra)

Trong các khoảng im lặng tuyệt đối ở đoạn khô có **14 tiếng lẻ ngắn 20–45 ms, đỉnh −46 đến −58 dBFS**. Phần lớn nằm khoảng 0,45 s trước câu mở đầu đoạn, nhiều khả năng là dấu vết chỗ nối clip giọng nháp. Báo cáo V0.9e chưa bắt được.

| Mốc | Đỉnh | Mốc | Đỉnh |
|---|---|---|---|
| 0:24.560 | −49,9 dBFS | 6:06.580 | −51,4 dBFS |
| 2:07.935 | −49,7 dBFS | 6:25.575 | −54,5 dBFS |
| 2:22.570 | −56,9 dBFS | 6:57.565 | −57,1 dBFS |
| 2:44.550 | −57,8 dBFS | 7:18.565 | −46,4 dBFS |
| 3:07.575 | −52,1 dBFS | **10:19.635** | −47,5 dBFS (0,27 s trước sting) |
| 3:39.565 | −51,9 dBFS | 10:43.575 | −54,7 dBFS |
| 5:27.565 | −48,0 dBFS | | |
| 5:49.930 | −52,1 dBFS | | |

- Trên nền im lặng tuyệt đối, tiếng ở −46 đến −52 dBFS có thể nghe thành tiếng "tích" khi đeo tai nghe. **Chờ nghe.**
- **Sửa:** bản nháp có thể để nguyên. Với bản thu thật, cắt câm 60 ms quanh từng mốc hoặc lót room tone theo M5; kiểm lại riêng 10:19.635 cùng lúc xử lý khoảng 10:19.2–10:19.85.

## 5. Mục chờ nghe

Các mục sau không bị v2 chỉnh, giữ nguyên như v1:

- 04:08.3: chỗ B05 quay vòng.
- 06:16 "Méndez".
- 10:21 "IAA's".
- Độ rõ lời ở 00:22, 01:04, 06:00–06:06, 09:50.
- Nghe A/B: độ rõ giọng trong 5 vùng; tiếng bơm; lúc M01 vào ở 12:16.8 và lúc trả mức ở 12:24.2.

## 6. Kết luận

**v2 đạt để chốt làm bản mix pilot.**

- Năm vùng hạ đúng mục tiêu (sai lệch ±0,1 dB), giọng không đổi, không có tiếng tách ở biên.
- Ngoài vùng chỉnh chỉ còn sai số mã hóa ở −88 dBFS.
- Độ to và đỉnh thật đạt. Sting dứt trước thẻ IAA.

Không có lỗi chặn. M2 tùy tai ông chủ. Mười bốn tiếng lẻ (có từ v1) xử lý cùng M5 ở vòng bản thu thật.
