# Tèo · Cập nhật hai skill kịch bản V1.3

[Tải trọn bộ](./Teo-Skills-V1.3.zip) · [Skill chung](./storytelling-vi-V1.3.zip) · [Skill riêng](./the-masked-archivist-V1.3.zip) · [Mã kiểm tra](./SHA256SUMS.txt)

Trong GitHub, chọn ZIP rồi bấm Download raw file. Chỉ cần tải trọn bộ. Hai ZIP riêng dành cho máy đã có skill còn lại.

## Cập nhật

1. Tải vào thư mục tạm, so SHA-256 của ZIP với SHA256SUMS.txt trên GitHub. Sau giải nén, so từng tệp với SHA256.csv bên trong mỗi thư mục skill. Nếu sai thì dừng và báo tệp.
2. Sao lưu bản cũ ra ngoài thư mục skills. So sánh tùy chỉnh riêng trước khi thay. Giữ hai thư mục storytelling-vi và the-masked-archivist ngang cấp, mỗi thư mục chứa SKILL.md ngay bên trong.
3. Với Claude Code, dùng ~/.claude/skills hoặc .claude/skills của dự án theo phạm vi hiện có. Với Codex dùng thư mục skills trong CODEX_HOME, mặc định ~/.codex/skills. Nếu giao diện chỉ nhận một skill mỗi lần, dùng từng ZIP riêng. Môi trường không có quyền ghi thì chỉ đọc và báo rõ phạm vi đã áp dụng. Không chạy lệnh ngoài phạm vi cài và kiểm tra.
4. Dùng Node.js 18+ chạy `node the-masked-archivist/scripts/visual-gate.test.cjs` từ thư mục cha hai skill. Kết quả PASS budget and mapping tests.
5. Thử trên bản sao Tập 12 V2.5, dùng visual-gate.cjs build rồi check trên bản sao. Audit mới ghi 20 clip và 100 giây. Không ghi đè hồ sơ đã duyệt.

## Thay đổi

TMA V1.3 • Tối đa 100 giây video AI mỗi tập, 3–5 giây mỗi clip. Không ép dùng hết hay áp trần ảnh AI. Kiểm cả thời lượng dựng và tổng giây tính phí cộng dự toán còn lại. Ưu tiên cảnh chuyển động có ý nghĩa, xen ảnh chân thực với chuyển động máy trong phần mềm dựng. Các kênh khác giữ quy tắc riêng.

Bổ sung Budget.md, Motion-Map.csv, Render-Log.csv, AI-Still-Prompts.md khi có ảnh gốc. Hồ sơ cũ giữ phiên bản cũ đến khi được yêu cầu chuyển đổi. Không tự đăng web. Kiểm thủ công bản dựng, quyền và phí thực tế.
