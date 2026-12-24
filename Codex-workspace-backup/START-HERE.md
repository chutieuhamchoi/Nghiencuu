# Codex-workspace-backup • 1.0

[Prompt khôi phục](MASTER-PROMPT.md) · [Tệp gộp ChatGPT](CHATGPT-RESTORE.md) · [Danh mục](Danh-sach-du-an/INDEX.md)

## ChatGPT Desktop
Tải CHATGPT-RESTORE.md vào nguồn của Project mới. Chép PROJECT-INSTRUCTIONS.md vào hướng dẫn Project. Gửi nội dung MASTER-PROMPT.md. Nếu cần kênh cũ, tải thêm đúng tài liệu trong Quy-trinh và bản đang làm. Lưu hồ sơ kênh đã điền vào nguồn Project. Tệp gộp có quy trình chung, không chứa mọi kịch bản hay tệp nhạc.

## Codex trên máy khác
Tải ZIP từ OneDrive hoặc lấy thư mục này trong kho GitHub. Giải nén, mở PowerShell ở thư mục chứa START-HERE.md. Nếu dùng Node.js 18 trở lên, chạy lệnh sau với đường dẫn mới do anh chọn.

```
node restore.cjs "../YouTube-Workspace"
```

Lệnh kiểm toàn bộ tệp trong bảng SHA-256, tạo thư mục mới và đặt bốn skill ở .agents/skills trong dự án đó. Lệnh không dùng mạng và từ chối ghi vào thư mục đã tồn tại. Mở thư mục mới làm Project Codex, gửi MASTER-PROMPT.md rồi điền KENH.md theo kênh. Nếu không có Node, chép các tệp gốc và thư mục tài liệu sang thư mục mới, chép bốn thư mục con trong Skills vào .agents/skills.

## Giới hạn
Đây là bộ khôi phục cách làm việc và tài liệu YouTube. Không khôi phục tài khoản, Memory, lịch sử chat, đăng nhập, API key, cài đặt ứng dụng hoặc dữ liệu chưa lưu. Kho trực tuyến có thể cần quyền truy cập riêng. Không đưa thông tin riêng tư vào bản đồng bộ công khai. Bảng kiểm tra giúp phát hiện thiếu hoặc đổi tệp, không xác nhận người phát hành.
