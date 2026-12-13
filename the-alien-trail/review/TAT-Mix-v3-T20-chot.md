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

## Để sang vòng bản thu thật

- Room tone (M5).
- Nghe phát âm "Méndez", "IAA's" và các câu ở 00:22, 01:04, 06:00–06:06, 09:50.
- Nghe chỗ B05 quay vòng ở 04:08.3.
- Phiếu nghe 2 phút: `pilot/T20/nghe/`.
- Khi có session thật, áp M1, M2, M3, M4 bằng automation trên track.
