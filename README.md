# facebook-ads-setup

Skill cho Claude Code giúp thiết lập và tối ưu quảng cáo Facebook, Instagram cho doanh nghiệp Việt Nam. Không dùng Claude Code vẫn đọc được như tài liệu hướng dẫn.

## Làm được gì
- Hỏi đúng thông tin, tính giá tối đa cho mỗi khách để lại số từ lợi nhuận thật.
- Chọn mục tiêu, dựng chiến dịch gọn, viết mẫu quảng cáo theo 5 góc.
- Kiểm tra page, tin nhắn, form, Pixel trước khi bật.
- Đọc file CSV từ Trình quản lý quảng cáo, gợi ý mẫu nào nên tắt, chờ thêm hoặc tăng tiền.
- Tìm nguyên nhân khi giá cao, khách rác, nhiều tin nhắn mà ít số.
- Nối kết quả từ CRM về Meta để tìm khách chất lượng hơn.

Skill hướng dẫn giữ mọi chiến dịch mới ở trạng thái tạm dừng cho tới khi bạn duyệt.

## Cài đặt
```bash
git clone https://github.com/hungphamwp/facebook-ads-setup-skill ~/.claude/skills/facebook-ads-setup
```

Mở phiên Claude Code mới rồi nói, ví dụ:
- "Set up quảng cáo Facebook cho tiệm rèm của tôi, ngân sách 9 triệu/tháng"
- "Phân tích file báo cáo này, mẫu nào nên tắt?"
- "Quảng cáo ra nhiều tin nhắn mà ít số điện thoại, sửa sao?"

## Dùng riêng 2 công cụ
Cần Python 3, không phải cài thêm thư viện.

```bash
python3 scripts/tinh_ngan_sach.py --lai-gop 600000 --ty-le-chot 20 --phan-cho-ads 40 --ngan-sach-thang 9000000
python3 scripts/phan_tich_bao_cao.py examples/bao-cao-mau.csv --gia-muc-tieu 48000
python3 -m unittest tests/test_scripts.py
```

Số trong `examples/` là số giả để chạy thử.

## Giới hạn
- Không cam kết kết quả quảng cáo.
- Giao diện và chính sách Meta thay đổi thường xuyên. Mục nào lấy từ nguồn bên thứ 3 đã ghi trong `references/thay-doi-2026.md`.
- Phần nối Conversions API và cổng AI của Meta là hướng dẫn, chưa chạy thử trong kho này.
- Không liên kết với Meta.

Tác giả: Hưng Phạm, [HPB Media](https://hmarketing.vn). Giấy phép MIT.
