# Đo lường và nối CRM

Meta chỉ thấy tin nhắn hoặc lượt điền mẫu. Muốn hệ thống tìm đúng người mua thì phải báo ngược khách nào chất lượng, khách nào đã mua.

## Mức tối thiểu, chưa cần lập trình
Mỗi khách trong Google Sheet hoặc CRM có các cột: ngày, nguồn, tên quảng cáo, số điện thoại, sale phụ trách, trạng thái, giá trị đơn, lý do không mua.

Mỗi tuần tính theo từng quảng cáo:
- Giá mỗi khách = tiền chi / số khách
- Giá mỗi khách đạt chuẩn = tiền chi / số khách đúng nhu cầu
- Giá mỗi đơn = tiền chi / số đơn

Quảng cáo có giá mỗi khách rẻ nhất nhiều khi lại có giá mỗi đơn đắt nhất.

## Báo ngược qua Conversions API cho tin nhắn
Theo tài liệu của Meta (đọc 22/12/2026):
- Sự kiện gửi kèm `action_source: business_messaging` và `messaging_channel: messenger`.
- Khách được nhận diện bằng `user_data.page_id` và `user_data.page_scoped_user_id`.
- Các sự kiện liên quan: `LeadSubmitted`, `QualifiedLead`, `Purchase`.
- Ứng dụng cần quyền `page_events` mức nâng cao, và quyền truy cập Marketing API.
- Mỗi page gắn với 1 tập dữ liệu.

```json
{
  "data": [{
    "event_name": "QualifiedLead",
    "event_time": 1766380000,
    "action_source": "business_messaging",
    "messaging_channel": "messenger",
    "user_data": {
      "page_id": "PAGE_ID",
      "page_scoped_user_id": "PSID"
    }
  }]
}
```

Đây là mẫu minh hoạ, chưa gửi thử lên Meta. Thay `event_time` bằng thời điểm thật và đối chiếu tài liệu trước khi dùng:
https://developers.facebook.com/documentation/ads-commerce/conversions-api/business-messaging

## Dữ liệu cá nhân
Chỉ thu thập thông tin cần dùng, cho khách biết mục đích, giới hạn người xem số điện thoại. Không đưa token vào mã nguồn hoặc GitHub.
