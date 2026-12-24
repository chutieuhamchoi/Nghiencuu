# Cài bộ chuyển giao trên Codex desktop

1. Giải nén ZIP vào thư mục tạm. Bên trong phải có storytelling-vi/SKILL.md và hai thư mục agents, references.
2. Nếu chuyển tài khoản trên cùng máy, kiểm tra xem skill đã xuất hiện chưa. Nếu đã có phiên bản khác, sao lưu ra ngoài thư mục skills trước khi quyết định thay thế.
3. Trên Windows, chép cả thư mục storytelling-vi vào %USERPROFILE%\.codex\skills\ hoặc thư mục skills trong CODEX_HOME tùy chỉnh. Kiểm tra đường dẫn cuối là skills\storytelling-vi\SKILL.md. Tránh lồng hai thư mục trùng tên.
4. Mở lại Codex, bắt đầu cuộc trò chuyện mới. Có thể mở START-HERE.md trực tiếp. Trong cuộc trò chuyện yêu cầu dùng $storytelling-vi và đọc START-HERE.md.
5. Thử lệnh “Đọc hướng dẫn của hai kênh trong gói, cho biết T05 Falcon Lake dùng hook gì và hai kênh khác nhau thế nào về giới thiệu, đăng ký. Không chỉnh tệp.” Kết quả cần nhận ra sáu thứ tiếng và ngoại lệ của The Alien Trail.
6. Đăng nhập GitHub bằng tài khoản đích nếu cần đồng bộ. Không chuyển cookie, token hay toàn bộ thư mục .codex.

## Kiểm tra toàn vẹn tùy chọn

Mở PowerShell trong thư mục storytelling-vi đã giải nén, rồi chạy

```powershell
Import-Csv -LiteralPath .\SHA256.csv | ForEach-Object {
  if ((Get-FileHash -LiteralPath $_.Path -Algorithm SHA256).Hash -ne $_.SHA256) { Write-Warning $_.Path }
}
```

Danh mục ghi các tệp trừ chính SHA256.csv. Tệp thiếu hoặc khác sẽ báo lỗi hoặc cảnh báo.
