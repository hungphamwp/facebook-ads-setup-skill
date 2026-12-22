# Tối ưu: tìm đúng chỗ hỏng

Đi từ dưới lên: đơn hàng, chất lượng khách, giá mỗi khách, rồi mới tới CTR và CPM.

| Dấu hiệu | Nguyên nhân hay gặp | Việc nên làm |
|---|---|---|
| Không cắn tiền | Mẫu chưa duyệt, tệp quá hẹp, giới hạn giá thầu thấp | Kiểm trạng thái, mở rộng tệp, bỏ giới hạn giá |
| CPM cao, CTR bình thường | Tệp hẹp, mùa cao điểm | Mở rộng tệp, so với tuần trước |
| CTR thấp | Câu đầu hoặc hình chưa trúng | Làm góc mới, không chỉ đổi màu |
| CTR cao, ít khách | Trang chậm, quảng cáo hứa một đằng trang nói một nẻo | Sửa trang đích hoặc câu chào |
| Nhiều tin nhắn, ít số | Kịch bản xin số yếu, trả lời chậm | Sửa kịch bản, đo thời gian trả lời |
| Nhiều số, ít đơn | Khách sai nhu cầu, sale gọi muộn | Thêm câu hỏi lọc, nói rõ giá, kiểm sale |
| Tần suất tăng, kết quả giảm | Mẫu đã cũ | Thêm mẫu góc mới |
| Quảng cáo báo nhiều đơn hơn thực tế | Đếm trùng hoặc khác cách ghi nhận | Kiểm `event_id`, lấy CRM làm chuẩn |

## Quy tắc tắt, giữ, tăng
Công cụ `phan_tich_bao_cao.py` lấy số tiền đã chi chia cho giá mục tiêu để ra số kết quả đáng lẽ phải có.

- **Tắt:** kết quả thấp tới mức khó là do xui. Ví dụ đã chi gấp 3 lần giá mục tiêu mà chưa có kết quả nào: nếu mẫu thật sự đạt mục tiêu thì chuyện này chỉ xảy ra khoảng 5%.
- **Tăng:** kết quả cao hơn mục tiêu rõ rệt. Đối chiếu chất lượng khách trong CRM trước khi thêm tiền.
- **Chờ thêm:** chưa đủ dữ liệu. Không sửa.

So nhiều mẫu cùng lúc thì vẫn có mẫu "thắng" do may mắn. Mẫu thắng cần giữ được kết quả ở tuần sau.

## Giai đoạn máy học
Mốc thường được dẫn lại là khoảng 50 kết quả trong 7 ngày cho mỗi nhóm quảng cáo. Có nguồn nói mốc thấp hơn cho một số loại chiến dịch, nên xem thông báo ngay trong tài khoản.

- Ngân sách tham khảo mỗi ngày cho 1 nhóm = giá mỗi kết quả x 50 / 7.
- Sửa lớn về ngân sách, đối tượng, mẫu hoặc sự kiện tối ưu có thể khiến hệ thống học lại. Gom các thay đổi vào 1 lần.
- "Học hạn chế" không phải bị phạt. Giá vẫn đạt mục tiêu thì cứ chạy.

## Thử nghiệm
Mỗi lần thử 1 giả thuyết, ghi trước: đổi gì, đo bằng gì, bao giờ kết luận. Lưu nhật ký thay đổi để biết vì sao số tăng hay giảm.
