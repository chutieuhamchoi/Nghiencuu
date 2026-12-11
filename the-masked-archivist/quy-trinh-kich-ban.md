# Quy trình xây dựng kịch bản

## Tiêu chuẩn viết và dựng

Áp dụng đầy đủ [bộ 10 quy tắc viết và dựng kịch bản](./quy-trinh-va-tieu-chuan-kich-ban-ban-giao.md#bộ-10-quy-tắc-viết-và-dựng-kịch-bản), theo mức **Bắt buộc** hoặc **Gợi ý** ghi ở từng mục. Các mục dưới đây là chỉ dẫn triển khai về đoạn mở, cue và phụ đề.

## Phân cảnh mở theo mốc 3 – 15 – 30 giây

- 0–3 giây: khung đầu có chuyển động, đủ sáng, đọc được trên điện thoại, khớp với tiêu đề và thumbnail. Tránh mở bằng ảnh tĩnh tối, logo hay thẻ chữ. Có thể giữ 3–4 giây không lời.
- Trước 15 giây: người xem biết video trả lời câu hỏi gì, hoặc thấy vật chứng lạ nhất.
- Trước 30 giây: câu hỏi trung tâm đã được nói ra và mâu thuẫn chính đã hiện trên hình. Khi lời dẫn nói mâu thuẫn sau giây 30, đưa mâu thuẫn lên chữ trên hình trước giây 30.
- Giới thiệu kênh chỉ đặt sau mốc 30 giây.
- Ưu tiên sửa bằng hình và chữ trên hình, hạn chế đổi lời dẫn.
- Hình mở phải có nguồn hoặc nhãn. README ghi đúng tên tệp cần tải.
- Đối chiếu đoạn mở của video tham khảo và ghi kết quả đã xác minh. Bỏ câu điều kiện “nếu…”.
- Khi thêm giây ở đoạn mở, lùi mọi mốc phía sau. Cập nhật kịch bản, lời dẫn TXT có mốc, CSV, chapters, phụ đề tiếng Việt và README, rồi đóng lại ZIP.

## Chỉ dẫn hình viết theo cue (10/12/2026)

1. Mỗi khi lời dẫn chuyển sang vật chứng hoặc ý mới, trích nguyên văn câu kích hoạt và ghi đủ hình + nguồn/tệp, chữ trên hình, nhãn, điểm gỡ (Exit on) và hình thay thế (Fallback).
2. Mỗi [PAUSE] có dòng During pause: mô tả hình trong suốt khoảng nghe và chia giây nếu có nhiều clip. Khi có hai phương án âm thanh, ghi hình cho cả hai.
3. Mỗi thẻ chữ, số liệu hoặc biểu đồ chỉ phục vụ một ý và phải có điểm gỡ. Thẻ đứng yên không quá khoảng 8 giây nếu không có chuyển động.
4. Khi lời dẫn yêu cầu nhìn một hình (“look at”, “picture”, “here is”, “put … next to”, “watch”), hiện hình đó. Nền tối dùng được nếu hình hoặc đồ họa vẫn truyền đạt đúng ý lời dẫn.
5. Mỗi footage hoặc ảnh tư liệu cần quyền phải có Fallback kèm nhãn. Hình thay thế phải minh họa được ý, kể cả khi dùng nền trơn.
6. Tách nhãn hình và âm thanh. Dữ liệu thật giữ nhãn nguồn, tránh gắn “Mock data”.
7. Mọi mốc giờ trong checklist, CSV và README phải neo bằng câu kích hoạt.
8. Giữ cue giống nhau trong kịch bản, CSV và README. Ghi rõ ZIP cũ đã được phiên bản hiện hành thay thế.
9. Khi nghiệm thu, dò từng cue và từng [PAUSE] theo lời dẫn. Trả lại dựng nếu cảnh chỉ có chữ trong lúc lời dẫn yêu cầu hình.

## Phụ đề tiếng Việt trong hồ sơ bàn giao

- Mỗi tập có một tệp SRT UTF-8 tên `TapXX-phu-de-vi.srt`, dịch đủ lời thu cuối cùng. Đóng tệp vào ZIP và ghi trong README.
- Khi chưa có âm thanh, căn mốc dự kiến theo lời thu, tốc độ đọc, mốc chương và khoảng nghỉ. Ghi là mốc dự kiến. Sau khi thu, căn lại theo âm thanh thực tế trước khi phát hành.
- Khi lời thu hoặc mốc đổi, cập nhật bản dịch và timecode cùng hồ sơ. Kiểm tra số cue liên tục, mốc tăng dần, không chồng lấn và chữ dễ đọc.
