# Kết nối AI với tài khoản quảng cáo

Các bước dưới đây lấy từ [Adsuploader](https://adsuploader.com/blog/meta-ads-mcp), chưa kiểm bằng tài liệu chính thức của Meta và chưa chạy thử trong kho này. Tìm trang hướng dẫn của Meta để xác nhận địa chỉ trước khi đăng nhập.

```bash
claude mcp add --transport http meta-ads https://mcp.facebook.com/ads
```

Sau đó gõ `/mcp` trong Claude Code và đăng nhập qua trình duyệt.

## Thứ tự an toàn
1. Tuần đầu chỉ cho đọc báo cáo.
2. Đặt giới hạn chi tiêu trong tài khoản trước khi cho quyền tạo.
3. Cho tạo nháp ở trạng thái tạm dừng. Đọc lại trạng thái sau khi tạo, không mặc định là đã dừng.
4. Người thật kiểm ngân sách, khu vực, link rồi tự bật.
5. Ghi lại mọi thay đổi: thời gian, đối tượng, giá trị cũ, giá trị mới.

Không dùng công cụ yêu cầu dán cookie hoặc mật khẩu Facebook.
