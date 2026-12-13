# T01–T20 · Cue theo câu neo lời dẫn v0.3

Áp dụng theo thứ tự T01 → T20. Bản căn dự kiến có thể dùng để đánh dấu timeline trước thu. Cột gốc là mốc bàn giao v0.3. Cột **anchor_in_estimate / anchor_out_estimate** ước tính thời điểm câu neo trong chương, phân bố từ theo thời lượng phần đọc và cộng offset khi được ghi. Câu lặp chọn mốc gần cue nhất nếu phân biệt được. **refined_in / refined_out** là vùng đề xuất: dịch điểm cắt chung của hai cue hình liền nhau tới neo On của cue sau nếu còn trong ±4 s, không chạm vùng bảo vệ và giữ thời lượng hợp lệ ở cả hai bên. Các vùng audio, hold, recall và âm gốc giữ khoảng đã duyệt; marker câu neo được ghi riêng để không làm trôi sting hoặc mất khoảng khô. Dòng thiếu neo hoặc thiếu vị trí duy nhất giữ mốc v0.3. 

Mốc vẫn là **ước tính**, căn lần cuối theo waveform và hình thực. CSV bổ sung để dựng và soát, còn [ZIP v0.3](../README.md) là bộ hồ sơ gốc.

| Tập | CSV căn theo lời | Dòng | Có marker | Điểm cắt đã căn | Vùng giữ bảo vệ |
|---|---|---:|---:|---:|---:|
| T01 | [CSV](Tap01-cue-theo-loi.csv) | 100 | 100 | 7 | 78 |
| T02 | [CSV](Tap02-cue-theo-loi.csv) | 73 | 73 | 4 | 49 |
| T03 | [CSV](Tap03-cue-theo-loi.csv) | 76 | 76 | 4 | 55 |
| T04 | [CSV](Tap04-cue-theo-loi.csv) | 53 | 53 | 8 | 31 |
| T05 | [CSV](Tap05-cue-theo-loi.csv) | 39 | 39 | 5 | 24 |
| T06 | [CSV](Tap06-cue-theo-loi.csv) | 75 | 75 | 3 | 57 |
| T07 | [CSV](Tap07-cue-theo-loi.csv) | 53 | 53 | 7 | 31 |
| T08 | [CSV](Tap08-cue-theo-loi.csv) | 42 | 42 | 5 | 26 |
| T09 | [CSV](Tap09-cue-theo-loi.csv) | 74 | 74 | 6 | 50 |
| T10 | [CSV](Tap10-cue-theo-loi.csv) | 51 | 51 | 6 | 30 |
| T11 | [CSV](Tap11-cue-theo-loi.csv) | 46 | 46 | 4 | 31 |
| T12 | [CSV](Tap12-cue-theo-loi.csv) | 54 | 54 | 7 | 33 |
| T13 | [CSV](Tap13-cue-theo-loi.csv) | 52 | 52 | 6 | 31 |
| T14 | [CSV](Tap14-cue-theo-loi.csv) | 79 | 79 | 5 | 57 |
| T15 | [CSV](Tap15-cue-theo-loi.csv) | 34 | 34 | 6 | 18 |
| T16 | [CSV](Tap16-cue-theo-loi.csv) | 113 | 113 | 4 | 95 |
| T17 | [CSV](Tap17-cue-theo-loi.csv) | 65 | 65 | 13 | 39 |
| T18 | [CSV](Tap18-cue-theo-loi.csv) | 51 | 51 | 8 | 30 |
| T19 | [CSV](Tap19-cue-theo-loi.csv) | 62 | 62 | 3 | 47 |
| T20 | [CSV](Tap20-cue-theo-loi.csv) | 58 | 58 | 7 | 36 |
