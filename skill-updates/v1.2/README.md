# Tèo · Cập nhật hai skill kịch bản V1.2

[Tải trọn bộ](./Teo-Skills-V1.2.zip) · [Skill chung](./storytelling-vi-V1.2.zip) · [Skill riêng](./the-masked-archivist-V1.2.zip) · [Mã kiểm tra](./SHA256SUMS.txt)

Trong GitHub, chọn ZIP rồi bấm Download raw file. Chỉ cần tải trọn bộ. Hai ZIP riêng dành cho máy đã có skill còn lại.

## Cập nhật

1. Tải vào thư mục tạm, so SHA-256 của ZIP với SHA256SUMS.txt trên GitHub. Sau giải nén, so từng tệp với SHA256.csv bên trong mỗi thư mục skill. Nếu sai thì dừng và báo tệp.
2. Sao lưu bản cũ ra ngoài thư mục skills. So sánh tùy chỉnh riêng trước khi thay. Giữ hai thư mục storytelling-vi và the-masked-archivist ngang cấp, mỗi thư mục chứa SKILL.md ngay bên trong.
3. Với Claude Code, dùng ~/.claude/skills hoặc .claude/skills của dự án theo phạm vi hiện có. Với Codex dùng thư mục skills trong CODEX_HOME, mặc định ~/.codex/skills. Nếu giao diện chỉ nhận một skill mỗi lần, dùng từng ZIP riêng. Môi trường không có quyền ghi thì chỉ đọc và báo rõ phạm vi đã áp dụng. Không chạy lệnh ngoài phạm vi cài và kiểm tra.
4. Mở phiên mới, kiểm tra cả hai skill. Từ thư mục cha của hai skill, dùng Node.js 18+ chạy `node the-masked-archivist/scripts/visual-gate.test.cjs`. Kết quả thành công trả mã 0 và đường dẫn thư mục thử. Kiểm tra tiếp bằng `node the-masked-archivist/scripts/visual-gate.cjs check DIR`, thay DIR bằng đường dẫn vừa nhận. Công cụ đóng ZIP dùng PowerShell với Compress-Archive. check_episode.py cần Python 3 và chỉ kiểm phần lời.
5. Thử trên bản giải nén của [Ran V1.2](https://github.com/chutieuhamchoi/Nghiencuu/raw/4dc551f5597e2cc99efa1e01f2ccc6447c8d5c0b/the-masked-archivist/17-ran/Masked-Archivist-Tap17-Ran-V1.2.zip) hoặc [Santa V1.1](https://github.com/chutieuhamchoi/Nghiencuu/raw/4dc551f5597e2cc99efa1e01f2ccc6447c8d5c0b/the-masked-archivist/18-santa/Masked-Archivist-Tap18-Santa-V1.1.zip). Kết quả dự kiến tương ứng 227 cảnh với 73,37% AI_VIDEO và 209 cảnh với 68,94%. Không chạy build trên bản mẫu để tránh ghi đè.

## Thay đổi từ V1.1

- Skill chung bổ sung cách tìm nghịch lý, thực hiện lời hứa tiêu đề, gợi lại chi tiết đã đổi nghĩa và phân bổ cảnh theo hành động.
- Skill riêng bổ sung Title Promise & Retention cho tập 22–30 phút, kiểm tra theo mốc và giữ giới hạn bằng chứng.
- Tính theo giây. AI_VIDEO mục tiêu 60%, tối thiểu 50%. AI_STILL và GRAPHIC mỗi loại tối đa 20%. TEXT_BRAND tối đa 5%. ARCHIVE tùy nguồn. Chỉ chấp nhận ngoại lệ tỷ lệ đã có xác nhận của chủ kênh.
- Lập Visual-Input.json, tạo Visual-Plan.csv, AI-Video-Prompts.md, Character-Consistency.md và Visual-Audit.md. Kiểm riêng trước đóng gói và sau giải nén. Không tự gán cảnh chưa phân loại. Dừng bàn giao khi FAIL. PASS tự động chỉ kiểm cấu trúc và tỷ lệ. Cần người duyệt nội dung, quyền, hình và độ liên tục.
- Các ví dụ cũ chỉ tham khảo giọng kể. Khi có khác biệt, ưu tiên quy trình TMA mới. Gói này không cấp quyền đăng hay sửa trang web.