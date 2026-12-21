# Tèo · Cập nhật hai skill kịch bản V1.4

[Tải trọn bộ](./Teo-Skills-V1.4.zip) · [Skill chung](./storytelling-vi-V1.4.zip) · [Skill riêng](./the-masked-archivist-V1.4.zip) · [Mã kiểm tra](./SHA256SUMS.txt)

Trong GitHub, chọn ZIP rồi bấm Download raw file. Chỉ cần tải trọn bộ. Hai ZIP riêng dành cho máy đã có skill còn lại.

## Cập nhật

1. Tải vào thư mục tạm, so SHA-256 của ZIP với SHA256SUMS.txt trên GitHub. Sau giải nén, so từng tệp với SHA256.csv bên trong mỗi thư mục skill. Nếu sai thì dừng và báo tệp.
2. Sao lưu bản cũ ra ngoài thư mục skills. So sánh tùy chỉnh riêng trước khi thay. Giữ hai thư mục storytelling-vi và the-masked-archivist ngang cấp, mỗi thư mục chứa SKILL.md ngay bên trong.
3. Với Claude Code, dùng ~/.claude/skills hoặc .claude/skills của dự án theo phạm vi hiện có. Với Codex dùng thư mục skills trong CODEX_HOME, mặc định ~/.codex/skills. Nếu giao diện chỉ nhận một skill mỗi lần, dùng từng ZIP riêng. Môi trường không có quyền ghi thì chỉ đọc và báo rõ phạm vi đã áp dụng. Không chạy lệnh ngoài phạm vi cài và kiểm tra.
4. Dùng Node.js 18+ chạy `node the-masked-archivist/scripts/visual-gate.test.cjs` từ thư mục cha hai skill. Kết quả PASS budget and mapping tests.
5. Thử trên bản sao Tập 12 V2.5, dùng visual-gate.cjs build rồi check trên bản sao. Audit mới ghi 20 clip và 100 giây. Không ghi đè hồ sơ đã duyệt.

## Thay đổi

## Khi nào trả lời câu hỏi của tiêu đề?

Với tiêu đề Why, ghi câu hỏi chính, câu trả lời hẹp nhất có căn cứ và mốc người nghe nhận được câu trả lời ấy. Nếu nguồn cho phép, cho biết ít nhất một phần lý do trong 10–15% đầu hoặc sớm hơn khi tự nhiên. Đây là mốc biên tập tham khảo. Không tính một vật gợi ý là lời giải. Nếu chưa biết nguyên nhân, nói rõ giới hạn và điều có thể kiểm chứng.

Sau mỗi câu trả lời lớn, đọc tiếp hai câu. Người nghe còn muốn biết điều gì, và câu chuyện có trả được điều đó bằng chi tiết mới, hệ quả hoặc chuyển biến cảm xúc không? Chuyển từ mục đích sang cái giá, trải nghiệm hoặc kết quả. Tránh hứa tìm ra thủ phạm, người ra quyết định hay động cơ khi hồ sơ không xác định được. Chỉ trì hoãn câu trả lời nếu có lý do kể chuyện cụ thể. Khi chuyển lời giải lên sớm, bỏ các đoạn giả vờ chưa biết, sửa câu nối và cho lần nhắc sau một chức năng mới. Ghi mốc kiểm tra sau lời giải, tách dự báo khỏi dữ liệu retention thật.

Trong phiếu TMA, ghi theo từng mốc: câu hỏi trên tiêu đề, câu trả lời sớm, nguồn và giới hạn, lý do nghe tiếp, đoạn giải đáp sau. Ví dụ Nautilus V2.6: muốn ghi hình → máy quay trên băng và trong tàu thấy hai điều khác nhau → có xác định được cuộn phim của lần thử ấy không? Phân biệt mục tiêu, kết quả và người đề xuất. Khi sửa lời, đồng bộ Anh–Việt, cue, phụ đề, nhạc, chương, ảnh, nhật ký clip, trang đọc và ZIP. Giữ ngân sách 100 giây.

TMA V1.4 • Tối đa 100 giây video AI mỗi tập, 3–5 giây mỗi clip. Không ép dùng hết hay áp trần ảnh AI. Kiểm cả thời lượng dựng và tổng giây tính phí cộng dự toán còn lại. Ưu tiên cảnh chuyển động có ý nghĩa, xen ảnh chân thực với chuyển động máy trong phần mềm dựng. Các kênh khác giữ quy tắc riêng.

Bổ sung Budget.md, Motion-Map.csv, Render-Log.csv, AI-Still-Prompts.md khi có ảnh gốc. Hồ sơ cũ giữ phiên bản cũ đến khi được yêu cầu chuyển đổi. Không tự đăng web. Kiểm thủ công bản dựng, quyền và phí thực tế.
