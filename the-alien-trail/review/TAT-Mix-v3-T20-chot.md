# TAT · T20 pilot mix v3 · Bản chốt

- **File:** `the-alien-trail/pilot/T20/T20-pilot-mix-v3.mp3`
  - SHA-256 `a42fd687772034b324d917b1f3ea1051d13905dd6c0d1d8035a6229a4d2c8331`
  - MP3 320 kbps, 48 kHz, 748,0 s
  - Trang nghe: `pilot/T20/mix-v3.html`
- **Giữ nguyên:** v1 (`audio-*.bin`) và v2 (`T20-pilot-mix-v2.mp3`).
- **Nguồn:** bản PCM của v2 trước khi mã hóa (không mã hóa chồng lần ba). Script: `pilot/T20/mix-v3-fix.py`.
- **Quyết định của ông chủ (13/12/2026):** chốt bằng số đo, không nghe ở vòng giọng nháp.

## Thay đổi so với v2

1. **Câm 14 tiếng tích lẻ** (có từ v1) trong các khoảng im lặng tuyệt đối:
   - 0:24.56 · 2:07.94 · 2:22.57 · 2:44.55 · 3:07.57 · 3:39.57 · 5:27.56 · 5:49.93 · 6:06.58 · 6:25.57 · 6:57.57 · 7:18.56 · 10:19.64 · 10:43.57
   - Mỗi tiếng dài 24–52 ms, đỉnh −46 đến −58 dBFS.
   - Chỉ câm khi có ít nhất 100 ms im lặng tuyệt đối ở hai bên, nên không chạm giọng hay nhạc.
2. **M2 · sting T02 ở 10:19.90:** −2 dB, fade vào 30 ms (cosine).

## Số đo trên MP3 v3

| Hạng mục | Kết quả |
|---|---|
| Độ to | −14,0 LUFS, LRA 2,4 LU, đỉnh thật −2,0 dBTP. **Đạt.** |
| Tiếng lẻ còn lại trong im lặng | **0** (v2 có 14) |
| Sting | Bật 10:19.903. RMS 50 ms lớn nhất −29,8 → **−32,0 dBFS**. 10 ms đầu −35,7 → −49,3 dBFS (vào mềm hơn). Dưới −60 dBFS ở 10:20.785; về 0 ở 10:20.900, sớm hơn thẻ IAA (10:21.0) **0,10 s**. Giọng vào lại ở 10:21.039. |
| Ngoài các vùng sửa | Hiệu v3 − v2 ở −170,6 dBFS (lớn nhất −114 dBFS), tức **giống hệt**. M1, M3, M4 của v2 giữ nguyên. |

## Checklist vòng thu thật

- [ ] M5: dùng room tone lấy từ cùng buổi thu cho các khoảng nghỉ khô. Kiểm kỹ 10:19.2–10:19.85 theo timeline pilot và căn lại theo lời thu thật.
- [ ] Nghe “Méndez” (06:16), “IAA's” (10:21) và độ rõ lời ở 00:22, 01:04, 06:00–06:06, 09:50.
- [ ] Nghe chỗ B05 quay vòng ở 04:08.3.
- [ ] Dùng [phiếu nghe 2 phút](../pilot/T20/nghe/) để xác định mốc. Các clip trên phiếu trích từ v2. Dùng bản thu thật và pilot v3 khi xác nhận sting và các khoảng nghỉ.
- [ ] Áp M1–M4 bằng automation trên từng track trong session mix thật. B05 −3 dB tại 01:43–01:47, 03:50–03:54 và 04:35–04:42. B04 −3 dB tại 10:00–10:04. M01 −2 dB tại 12:16.8–12:24.2, trả mức đến 12:24.5. T02 −2 dB, fade vào 30 ms, đuôi tắt trước thẻ IAA. Căn lại các mốc theo lời và hình.
- [ ] Kiểm điểm nối clip giọng và nghe lại bản xuất tại những khoảng nghỉ tương ứng với 14 mốc trong pilot.

### Kiểm nguồn 14 tiếng tích

V0.9f phát hiện các tiếng tích đã có trong v1, nhiều tiếng khoảng 0,45 s trước câu mở đoạn. Script v3 xác định chúng nằm trong vùng gần im lặng ít nhất 100 ms ở hai bên trên bản PCM trộn. Mẫu này phù hợp với giả thuyết có tín hiệu dư ở đầu hoặc cuối clip giọng nháp. Repo chỉ có bản trộn và script xử lý v2/v3 nên chưa xác định được clip hoặc thao tác nối gây ra từng tiếng.

Khi có bản thu thật, solo track giọng và so clip thô với clip đã cắt tại các điểm nối. Nếu tiếng tích có trong clip thô, xử lý tại nguồn. Nếu chỉ có sau dựng, chỉnh biên clip hoặc thêm fade ngắn, rồi thay phần nghỉ bằng room tone sạch. Kiểm lại stem giọng và bản mix xuất cuối.

[Báo cáo A/B V0.9f](TAT-Review-V0.9f-AB-mix-v1-v2-T20.md)
