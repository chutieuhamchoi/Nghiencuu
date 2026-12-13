# T16 · Hồ sơ bàn giao v1.1

T16 · The Tic Tac Encounter · Editorial script and cues · v1.1

- [Kịch bản có lời sửa](kich-ban.md) · [Lời thu tiếng Anh](Tap16-loi-dan.txt) · [Hồ sơ v0.2](https://github.com/chutieuhamchoi/Nghiencuu/blob/820d7a4552373e85a12416ab6e83606106a38436/the-alien-trail/ban-giao/T16/v0.2/README.md)

Thời lượng dự kiến **13:36**. CSV, chapters, SRT và kịch bản dùng chung timeline dự kiến; căn lại theo bản thu.  

- [CSV cue dựng](Tap16-moc-dung.csv) · [Chapters](Tap16-chapters.txt) · [Phụ đề tiếng Việt](Tap16-phu-de-vi.srt)
- Nguồn, credit, quyền và fallback nằm trong kịch bản/CSV. Lấy nhạc theo tên tệp đã ghi trong [kho nhạc](https://github.com/chutieuhamchoi/Nghiencuu/tree/main/nhac-nen). Chỉ dùng tài sản đã xác nhận quyền hoặc chuyển sang fallback được ghi trong cue.

## Thay đổi lời dẫn

- **Cũ:** A statement that a radar saw something is not the radar record.
  **Mới:** Fravor reported a radar contact. The public record here gives us no radar track to link that contact to the later infrared clip.

## Câu neo đã đồng bộ trong Markdown

- ~09:18.0 · “That is the gap in the public file. Fravor”
- ~10:18.0 · “the public file. Fravor reported a radar contact”
- ~10:18.0 · “to the later infrared clip. To test the”
- ~10:23.0 · “Fravor reported a radar contact. The public record”
- 5.4 · “Fravor reported a radar contact.”
- 5.5 · “Fravor reported a radar contact.”

Các offset và mốc chương vẫn cần kiểm theo bản đọc thử.

## Dùng bảng cue v1.1

CSV trong ZIP đã tích hợp bảng căn theo lời. Dùng `time_in` / `time_out` làm mốc làm việc. Giữ các marker câu neo để đối chiếu khi thu. Mốc dự kiến 13:36; các vùng nhạc, sting, giữ hình và khoảng khô giữ thời lượng đã chốt ở v0.3. Nhạc/SFX lấy theo đúng mã và tên tệp ghi trong cue; [kho nhạc](https://github.com/chutieuhamchoi/Nghiencuu/tree/main/nhac-nen).

## Rà lại sau chấm điểm bản v1.0



Giữ mốc chương và vùng nhạc của timeline dựng thử. Cue đã được cập nhật neo nếu lời đổi. Đội dựng cần căn theo bản thu để cập nhật thời lượng thực tế.

**Nguồn hình.** Đã ghi điều kiện cho 21 cue dựa vào [FLIR DVIDS 955825](https://www.dvidshub.net/video/955825/flir-uap), [GoFast DVIDS 956683](https://www.dvidshub.net/video/956683/gofast-uap) và chính sách nguồn chính thức. Hai clip có nhãn public domain, áp [điều kiện DVIDS](https://www.dvidshub.net/about/copyright), credit Navy/NAVAIR và câu không hàm ý bảo trợ. Các cue còn lại đã chuyển sang thẻ hình tự dựng làm phương án chính, xem mục khóa phương án hình bên dưới. Dùng hai làn riêng cho lời khai và clip chuyến bay sau. Kiểm frame trên bản phát hành trước khi dựng.

## Khóa phương án hình cho 17 cue · 14/12/2026

17 cue trước đây chờ xác minh đã chuyển sang các thẻ hình tự dựng trong [T16-visual-cards.html](T16-visual-cards.html). Mở file HTML, chọn mã cue; có thể dùng `?clean=1#cue-1.2` để xem khung 16:9 không có điều hướng. Kịch bản và CSV ghi chính xác thẻ cần dùng, nguồn và chuyển động cần dựng. Thẻ ghi ILLUSTRATION; lời khai luôn tách khỏi video cảm biến. Không dùng ảnh phiên điều trần, ảnh bìa NASA hay bản chụp PDF ở 17 cue này. Các cue 2.6, 3.7, 3.11 và 5.8 có thể chèn thêm still FLIR DVIDS 955825 đã rà điều kiện, sau khi kiểm mốc trên tệp phát hành. 

| Cue | Mốc dự kiến | Hình dùng |
|---|---:|---|
| 1.2 | 00:07.000 | [Witness record](T16-visual-cards.html#cue-1.2) |
| 1.3 | 00:16.000 | [Two records](T16-visual-cards.html#cue-1.3) |
| 2.6 | 02:25.000 | [Public clip and missing records](T16-visual-cards.html#cue-2.6) |
| 3.1 | 03:04.000 | [Witness and date](T16-visual-cards.html#cue-3.1) |
| 3.5 | 04:44.000 | [Two flights](T16-visual-cards.html#cue-3.5) |
| 3.6 | 05:08.000 | [Missing radar record](T16-visual-cards.html#cue-3.6) |
| 3.7 | 05:27.000 | [Separate dates and records](T16-visual-cards.html#cue-3.7) |
| 3.8 | 05:35.000 | [Reported account](T16-visual-cards.html#cue-3.8) |
| 3.10 | 05:44.583 | [Unverified link](T16-visual-cards.html#cue-3.10) |
| 3.11 | 05:49.000 | [What the public file supplies](T16-visual-cards.html#cue-3.11) |
| 4.9 | 08:34.000 | [NASA independent study](T16-visual-cards.html#cue-4.9) |
| 5.1 | 09:05.000 | [The reported radar contact](T16-visual-cards.html#cue-5.1) |
| 5.7 | 10:45.000 | [What would close the gap](T16-visual-cards.html#cue-5.7) |
| 5.8 | 11:21.000 | [Two kinds of records](T16-visual-cards.html#cue-5.8) |
| 5.9 | 11:29.000 | [Testimony provenance](T16-visual-cards.html#cue-5.9) |
| 6.2 | 12:16.000 | [The witness statement](T16-visual-cards.html#cue-6.2) |
| 6.5 | 13:06.000 | [Identification remains open](T16-visual-cards.html#cue-6.5) |

Đã cập nhật phương án hình cho 17 cue. Lời dẫn, mốc dựng, audio, chapter và SRT giữ nguyên. Tệp HTML là tài sản hình, chưa phải video kết xuất. Khi dựng, animate các lớp thẻ theo chỉ dẫn, giữ cửa sổ recall và khoảng lặng gốc.
