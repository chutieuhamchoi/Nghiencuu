# TAT · T20 pilot mix v2 · Ghi chú dựng

- **Trạng thái:** V2 là bản đối chiếu sau vòng đo A/B V0.9f. [V3 là bản mix pilot T20 đã chốt](TAT-Mix-v3-T20-chot.md).
- **File đối chiếu v2:** `the-alien-trail/pilot/T20/T20-pilot-mix-v2.mp3`
  - SHA-256 `5bfc08ab02795d33be5933dff14a766a9a1678a4703bd1619af3410640f89018`
  - MP3 320 kbps, 48 kHz stereo, dài 748,032 s
- **Bản cũ giữ nguyên:** `the-alien-trail/pilot/T20/` (audio-00…11.bin), SHA-256 `76d5e51a…c785a937`.

## Nguồn dựng: không có session

Trong workspace của phiên này và trong repo **không có session mix, track rời hay script render** của T20-pilot.mp3. Bản pilot được xuất ở phiên của Tí (`/workspace/scratch/…`), phiên này không với tới.

Vì vậy v2 được dựng **trực tiếp từ bản pilot cũ**, như sau:

1. Giải mã pilot v1 về PCM 48 kHz.
2. Với từng đoạn cần chỉnh, căn chính xác file nhạc gốc trong `nhac-nen/mp3` vào mix. Độ lệch tìm được là 0 mẫu ở 48 kHz (B04 lệch 1 mẫu).
3. Ước lượng mức nhạc theo từng kênh, cửa sổ 3 s, bước 0,5 s.
4. Cộng thêm một phần âm của chính tín hiệu nhạc đó để hạ đúng số dB, có ramp cosine 0,3 s ở hai đầu.
5. Giọng đọc và mọi đoạn ngoài vùng chỉnh **không đổi một mẫu nào** trước khi mã hóa lại (đã kiểm hiệu = 0).

Script: `the-alien-trail/pilot/T20/mix-v2-fix.py`.

**Giới hạn:**

- Đây là chỉnh trên bản trộn, không phải automation trên track.
- Mã hóa MP3 lần hai (đã dùng 320 kbps để giảm mất mát).
- Khi có session mix thật, áp lại M1, M3 và M4 bằng automation trên từng track.

## Mốc đã chỉnh

| Mã | Track | Vùng giữ mức mới | Ramp | Mức nhạc / giọng v1 → v2 |
|---|---|---|---|---|
| M1a | B05 | 01:43.0–01:47.0 | 01:42.7→01:43.0, 01:47.0→01:47.3 | −15,2 → −18,1 dB (−3,0) |
| M1b | B05 | 03:50.0–03:54.0 | 03:49.7→03:50.0, 03:54.0→03:54.3 | −15,9 → −18,8 dB (−2,9) |
| M1c | B05 | 04:35.0–04:42.0 | 04:34.7→04:35.0, 04:42.0→04:42.3 | −16,1 → −19,1 dB (−3,0) |
| M3 | B04 | 10:00.0–10:04.0 | 09:59.7→10:00.0, 10:04.0→10:04.3 | −15,2 → −18,1 dB (−2,9) |
| M4 | M01 | 12:16.8–12:24.2 | trả về mức gốc 12:24.2→12:24.5 | −18,3 → −20,3 dB (−2,0) |
| M2 | T02 | — | — | **Giữ nguyên** (chưa có xác nhận của ông chủ là nghe gắt) |
| M5 | — | — | — | Để dành cho vòng dùng bản thu thật. Kiểm tiếng tích 10:19.635 trong khoảng nghỉ trước sting. |

Đối chứng ngoài vùng chỉnh: B05 01:30–01:40 vẫn −19,3 dB (không đổi); M01 sau 12:24.5 vẫn mức gốc.

## Số đo trên MP3 mới

- **Độ to:** −14,0 LUFS, LRA 2,4 LU, đỉnh thật −2,0 dBTP (như v1).
- **Thời lượng và vị trí:** 748,0 s, lệch so với v1 0 ms.
- **Sting T02:** vào 10:19.900. Xuống dưới −60 dBFS ở 10:20.785 (RMS 5 ms) hoặc 10:20.820 (RMS 20 ms), sớm hơn mốc thẻ IAA 10:21.000 lần lượt 0,215 s và 0,180 s. Về mức nền ở 10:20.900, trước thẻ 0,100 s. Giọng vào lại ở 10:21.037.

## Kết quả "nghe"

Em không nghe bằng tai. Các điểm sau chưa được chỉnh nên giữ nguyên như v1; nhận định dưới đây lấy từ số đo ở báo cáo V0.9e:

- **04:08.3:** chỗ B05 quay vòng. Có năng lượng tần số cao ở 04:08.42–04:08.55 dưới giọng, nhiều khả năng là phụ âm. **Cần tai người xác nhận.**
- **06:16 "Méndez", 10:21 "IAA's":** máy nhận đúng từ, phát âm cần nghe xác nhận.
- **00:22, 01:04, 06:00–06:06, 09:50:** câu đều có đủ trong file. Máy nhận dạng kém ở các chỗ này, nên đánh dấu nghe lại.

## Đo A/B V0.9f và bàn giao vòng thu thật

- Hai bản lệch 0 mẫu. Ngoài 5 vùng chỉnh, sai số mã hóa là −88,2 dBFS RMS.
- Mức hạ M1a / M1b / M1c / M3 / M4 lần lượt là −2,96 / −2,91 / −3,02 / −2,94 / −1,99 dB. Phép đo cho thấy mức giọng giữ nguyên và không phát hiện tiếng tách ở biên.
- Áp dụng M2 nếu người nghe thấy cú vào T02 ở 10:19.900 quá gắt. Khi đó hạ 2 dB, fade vào 30–40 ms và xác nhận đuôi sting tắt trước 10:21.000.
- Nghe xác nhận B05 quay vòng ở 04:08.3, “Méndez” ở 06:16, “IAA's” ở 10:21 và độ rõ lời ở 00:22, 01:04, 06:00–06:06, 09:50. Nghe A/B các biên vùng chỉnh và mức giọng bên dưới nhạc.

### M5 · Tiếng tích trong đoạn khô

V0.9f ghi nhận 14 tiếng tích có từ v1, dài 20–45 ms, đỉnh khoảng −46 đến −58 dBFS. Kiểm tra các điểm nối clip giọng để xác định nguồn. Ở vòng thu thật, kiểm lại trên timeline mới, cắt câm khoảng 60 ms quanh từng tiếng còn tồn tại hoặc thay đoạn đó bằng room tone khoảng −60 dBFS. Kiểm kỹ 10:19.635 và khoảng nghỉ trước sting 10:19.2–10:19.85.

| Mốc | Mốc |
|---|---|
| 00:24.560 | 05:49.930 |
| 02:07.935 | 06:06.580 |
| 02:22.570 | 06:25.575 |
| 02:44.550 | 06:57.565 |
| 03:07.575 | 07:18.565 |
| 03:39.565 | 10:19.635 |
| 05:27.565 | 10:43.575 |

[Báo cáo A/B V0.9f](https://github.com/chutieuhamchoi/Nghiencuu/blob/0bbe1666512ac8d0b5a395576b2e4d0b2720ef6f/the-alien-trail/review/TAT-Review-V0.9f-AB-mix-v1-v2-T20.md)
