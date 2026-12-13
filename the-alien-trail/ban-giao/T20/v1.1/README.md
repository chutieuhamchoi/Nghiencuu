# T20 · Hồ sơ bàn giao v1.1

T20 · If the Signal Came Back Tonight · Editorial script and cues · v1.1

- [Kịch bản có lời sửa](kich-ban.md) · [Lời thu tiếng Anh](Tap20-loi-dan.txt) · [Hồ sơ v0.2](https://github.com/chutieuhamchoi/Nghiencuu/blob/820d7a4552373e85a12416ab6e83606106a38436/the-alien-trail/ban-giao/T20/v0.2/README.md)

Thời lượng dự kiến **12:37**. CSV, chapters, SRT và kịch bản dùng chung timeline dự kiến; căn lại theo bản thu.  

- [CSV cue dựng](Tap20-moc-dung.csv) · [Chapters](Tap20-chapters.txt) · [Phụ đề tiếng Việt](Tap20-phu-de-vi.srt)
- Nguồn, credit, quyền và fallback nằm trong kịch bản/CSV. Lấy nhạc theo tên tệp đã ghi trong [kho nhạc](https://github.com/chutieuhamchoi/Nghiencuu/tree/main/nhac-nen). Chỉ dùng tài sản đã xác nhận quyền hoặc chuyển sang fallback được ghi trong cue.

## Thay đổi lời dẫn

- **Cũ:** The buffer is still filling.
  **Mới:** The buffer is still filling. If the second station gets only the screenshot, it cannot check what the first receiver actually measured.

## Câu neo đã đồng bộ trong Markdown

- ~02:11.0 · “The buffer is still filling. If the second station”

Các offset và mốc chương vẫn cần kiểm theo bản đọc thử.

## Dùng bảng cue v1.1

CSV trong ZIP đã tích hợp bảng căn theo lời. Dùng `time_in` / `time_out` làm mốc làm việc. Giữ các marker câu neo để đối chiếu khi thu. Mốc dự kiến 12:37; các vùng nhạc, sting, giữ hình và khoảng khô giữ thời lượng đã chốt ở v0.3. Nhạc/SFX lấy theo đúng mã và tên tệp ghi trong cue; [kho nhạc](https://github.com/chutieuhamchoi/Nghiencuu/tree/main/nhac-nen).

## Rà lại sau chấm điểm bản v1.0

- Thay “While one person saves the raw data, another gets a second station looking before the line fades. The second team needs the direction and coordinate frame, time, band, line width and drift, with the pointing and frequency uncertainties. Those numbers tell it where to look. Its own receiver record and observing log tell us what it actually measured.” bằng “One observer saves the raw data while another calls the second station. The call gives the direction and coordinate frame, the time, and the frequency window, including line width, drift and uncertainty. The second station points using that information, then records what its own receiver actually sees.”.

Giữ mốc chương và vùng nhạc của timeline dựng thử. Cue đã được cập nhật neo nếu lời đổi. Đội dựng cần căn theo bản thu để cập nhật thời lượng thực tế.

Neo đổi dự kiến (3), đọc thử và đối chiếu vị trí trước khi đặt cắt.

- “what it actually measured. If the second site” → “actually sees. If the second site sees a”
- “actually measured. If the second site sees a line,” → “actually sees. If the second site sees a line,”
- “The second team needs the direction and coordinate frame, time, band, line width and drift, with the pointing and frequency uncertainties.” → “The call gives the direction and coordinate frame”
