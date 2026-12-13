# T04 · Hồ sơ bàn giao v1.1

T04 · The Second Telescope · Editorial script and cues · v1.1

- [Kịch bản có lời sửa](kich-ban.md) · [Lời thu tiếng Anh](Tap04-loi-dan.txt) · [Hồ sơ v0.2](https://github.com/chutieuhamchoi/Nghiencuu/blob/820d7a4552373e85a12416ab6e83606106a38436/the-alien-trail/ban-giao/T04/v0.2/README.md)

Thời lượng dự kiến **12:31**. CSV, chapters, SRT và kịch bản dùng chung timeline dự kiến; căn lại theo bản thu.  End card giữ NO MUSIC; E01 không dùng ở bản này.

- [CSV cue dựng](Tap04-moc-dung.csv) · [Chapters](Tap04-chapters.txt) · [Phụ đề tiếng Việt](Tap04-phu-de-vi.srt)
- Nguồn, credit, quyền và fallback nằm trong kịch bản/CSV. Lấy nhạc theo tên tệp đã ghi trong [kho nhạc](https://github.com/chutieuhamchoi/Nghiencuu/tree/main/nhac-nen). Chỉ dùng tài sản đã xác nhận quyền hoặc chuyển sang fallback được ghi trong cue.

## Thay đổi lời dẫn

- **Cũ:** Once the candidate survives an off-target check, identifying the particular source would require its own evidence, such as a matching track or transmitter.
  **Mới:** Once the signal persists off target, identifying the source takes a separate test, such as matching a satellite track or a transmitter.
- **Cũ:** Now picture the call to the second team going out again. The useful message contains more than a still image.
  **Mới:** The second station has the signal. What must it send so a third team can check the match? The useful message contains more than a still image.
- **Cũ:** The next episode asks the same question of the whole search.
  **Mới:** How much of the search was sensitive enough for silence to count?

## Câu neo đã đồng bộ trong Markdown

- 4.3 · “Once the signal persists off target, identifying the source takes a separate test, such as matching a satellite track or a transmitter.”
- 4.3-s2 · “Once the signal persists off target, identifying the source takes a separate test, such as matching a satellite track or a transmitter.”
- ~08:17.8 · “The second station has the signal. What must it”
- 5.1 · “The second station has the signal.”

Các offset và mốc chương vẫn cần kiểm theo bản đọc thử.

## Dùng bảng cue v1.1

CSV trong ZIP đã tích hợp bảng căn theo lời. Dùng `time_in` / `time_out` làm mốc làm việc. Giữ các marker câu neo để đối chiếu khi thu. Mốc dự kiến 12:31; các vùng nhạc, sting, giữ hình và khoảng khô giữ thời lượng đã chốt ở v0.3. Nhạc/SFX lấy theo đúng mã và tên tệp ghi trong cue; [kho nhạc](https://github.com/chutieuhamchoi/Nghiencuu/tree/main/nhac-nen).

## Rà lại sau chấm điểm bản v1.0

- Thay “The useful message contains more than a still image. Include the direction, the time standard, the search band and the receiver settings needed to understand what was saved. A narrow candidate may drift out of a fixed bin while an operator is switching modes. Give the receiving team a window wide enough to include the predicted track and a timing reference that lets them relate their data to yours. Ask them to preserve the same pieces from their end. An agreement written down afterward is far easier to test when the original records remain available.” bằng “The third team needs the observing direction, a common clock reference and a record of the receiver settings. The line can drift out of a narrow bin, so both stations save enough of the band to follow it. Neither station has to take the other’s screenshot on trust.”.

Giữ mốc chương và vùng nhạc của timeline dựng thử. Cue đã được cập nhật neo nếu lời đổi. Đội dựng cần căn theo bản thu để cập nhật thời lượng thực tế.

Neo đổi dự kiến (1), đọc thử và đối chiếu vị trí trước khi đặt cắt.

- “Give the receiving team a window wide enough to include the predicted track and a timing reference that lets them relate their data to yours.” → “both stations save enough of the band to follow it”
