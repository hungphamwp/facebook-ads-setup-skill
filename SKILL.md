---
name: facebook-ads-setup
description: Thiết lập và tối ưu quảng cáo Facebook/Instagram (Meta Ads) cho doanh nghiệp Việt Nam, từ tính ngân sách, chọn mục tiêu, dựng chiến dịch, viết mẫu quảng cáo đến đọc báo cáo và quyết định tắt, giữ hay tăng tiền. Dùng khi người dùng nói "set up quảng cáo Facebook", "chạy ads", "tối ưu quảng cáo", "quảng cáo tin nhắn", "form khách hàng tiềm năng", "giá mỗi số điện thoại cao", "khách rác", "Meta Ads", "CPL", "ROAS", "Pixel", "Conversions API".
---

# Thiết lập và tối ưu quảng cáo Facebook

Mục tiêu: có khách mua với chi phí chịu được, không phải có nhiều lượt thích hay tin nhắn rẻ.

## Nguyên tắc bắt buộc

1. **Không tự tiêu tiền.** Mọi chiến dịch tạo ra ở trạng thái TẠM DỪNG. Chỉ bật, tăng ngân sách, đổi thanh toán hoặc xoá khi người dùng đồng ý với đúng con số và đúng chiến dịch đó.
2. **Không bịa số.** Không tự nghĩ ra giá mỗi khách "trung bình ngành". Lấy số từ tài khoản của người dùng, hoặc tính ngược từ lợi nhuận bằng `scripts/tinh_ngan_sach.py`.
3. **Không hứa kết quả.** Nói rõ đâu là số đo được, đâu là giả định.
4. **Giao diện Meta đổi thường xuyên.** Tên nút không khớp thì tìm mục có cùng ý nghĩa và nói cho người dùng biết. Xem `references/thay-doi-2026.md`.
5. **Không xin mật khẩu, mã 2 lớp hay token trong khung chat.** Người dùng tự đăng nhập.

## Bước 1: Hỏi đủ thông tin

Hỏi gộp 1 lần, bỏ qua câu đã biết:

- Bán gì, giá bao nhiêu, lãi gộp mỗi đơn bao nhiêu?
- Khách chốt ở đâu: Messenger, Zalo, gọi điện, website hay cửa hàng?
- Khu vực bán? Có giới hạn tuổi hoặc giới tính thật sự không?
- Ngân sách tối đa mỗi tháng?
- Trong 10 người để lại số thì chốt được mấy người?
- Đã chạy bao giờ chưa? Có thì xin file CSV xuất từ Trình quản lý quảng cáo.
- Ai trả lời khách, trong khung giờ nào, sau bao lâu?
- Ngành có bị hạn chế không: sức khoẻ, tài chính, tuyển dụng, bất động sản?

Trả lời khách chậm thì sửa khâu này trước. Quảng cáo tốt không cứu được tin nhắn bị bỏ quên.

## Bước 2: Tính ngân sách trước khi mở chiến dịch

```bash
python3 scripts/tinh_ngan_sach.py --lai-gop 600000 --ty-le-chot 20 --phan-cho-ads 40 --ngan-sach-thang 9000000
```

Công cụ trả về giá tối đa cho mỗi khách để lại số, số khách dự kiến và số nhóm quảng cáo nên mở. Ngân sách không đủ thì nói thẳng: gộp nhóm, chọn sự kiện dễ đạt hơn, hoặc chưa nên chạy.

## Bước 3: Chọn mục tiêu

| Tình huống | Mục tiêu | Tối ưu cho |
|---|---|---|
| Khách cần tư vấn, page trả lời nhanh | Khách hàng tiềm năng hoặc Tương tác, đích là ứng dụng nhắn tin | Khách tiềm năng qua tin nhắn nếu tài khoản có; không có thì cuộc trò chuyện |
| Cần số điện thoại để sale gọi | Khách hàng tiềm năng, mẫu phản hồi tức thì | Khách tiềm năng, loại mẫu "Ý định cao hơn" |
| Bán trên website, đã đo được đơn | Doanh số | Mua hàng |
| Website mới, còn ít đơn | Doanh số | Sự kiện gần mua nhất mà có đủ lượng |
| Cửa hàng địa phương | Khách hàng tiềm năng hoặc Tương tác | Tin nhắn hoặc cuộc gọi, giới hạn bán kính |

Đừng chọn Lưu lượng truy cập hoặc Tương tác bài viết khi việc cần là ra đơn: hệ thống sẽ tìm người hay bấm, không phải người hay mua.

## Bước 4: Kiểm tra đo lường

Làm theo `references/kiem-tra-truoc-khi-chay.md`. Chưa đo được kết quả thì chưa bật. Bán qua Messenger mà có CRM thì đọc `references/do-luong-va-crm.md` để báo khách chất lượng về Meta.

## Bước 5: Dựng chiến dịch

Cấu trúc khởi đầu, giữ gọn:

```
1 chiến dịch (1 mục tiêu)
└── 1 nhóm quảng cáo, tệp rộng, đúng khu vực bán
    ├── Mẫu A: nỗi đau
    ├── Mẫu B: kết quả hoặc bằng chứng
    └── Mẫu C: ưu đãi
```

- Chỉ tách nhóm khi khác thật sự về sản phẩm, khu vực hoặc ưu đãi. Tách nhiều nhóm làm dữ liệu loãng.
- Đối tượng: để rộng, dùng sở thích như gợi ý. Giới hạn cứng chỉ dành cho khu vực, độ tuổi bắt buộc và loại trừ khách đã mua.
- Vị trí: để tự động. Theo nguồn bên thứ 3, từ 10/2026 nhiều mục tiêu không còn cho chọn vị trí thủ công ở cấp nhóm.
- Xem lại từng tính năng tự chỉnh sửa nội dung bằng AI, vì có thể đang bật sẵn. Tắt mục nào làm sai sản phẩm, giá hoặc chữ tiếng Việt.
- Đặt tên: `[MụcTiêu]_[SảnPhẩm]_[KhuVực]_[NgàyChạy]`, mẫu: `[Góc]_[ĐịnhDạng]_v1`.

Xuất cho người dùng bảng thiết lập theo `references/mau-ban-thiet-lap.md` để họ làm theo từng ô hoặc duyệt trước khi tạo.

## Bước 6: Viết mẫu quảng cáo

Viết ít nhất 3 góc khác nhau theo `references/viet-mau-quang-cao.md`. Đổi 1 từ trong tiêu đề không tính là mẫu mới. Rà chính sách trước khi đưa.

## Bước 7: Theo dõi và tối ưu

Xuất báo cáo cấp quảng cáo ra CSV rồi chạy:

```bash
python3 scripts/phan_tich_bao_cao.py bao-cao.csv --gia-muc-tieu 48000
```

Công cụ so số kết quả thật với số đáng lẽ phải có ở giá mục tiêu, nên không vội kết luận khi dữ liệu còn ít. Sau đó đọc `references/toi-uu.md` để tìm nguyên nhân.

Nhịp làm việc:
- **Ngày 1 đến 3:** chỉ sửa lỗi (mẫu bị từ chối, link hỏng, không cắn tiền, tin nhắn không ai trả lời).
- **Ngày 4 đến 7:** chạy công cụ, tắt mẫu yếu rõ ràng.
- **Hằng tuần:** thêm mẫu mới, đối chiếu với đơn thật trong CRM.
- **Khi tăng tiền:** mỗi lần khoảng 20%, chờ vài ngày rồi xem lại. Đây là kinh nghiệm thực hành, không phải giới hạn chính thức của Meta.

## Bước 8: Báo cáo cho người dùng

Ngắn gọn, theo thứ tự: đã chi bao nhiêu, được bao nhiêu khách và đơn, giá mỗi khách so với mức tối đa, việc cần làm ngay, điều chưa đủ dữ liệu để kết luận.

## Kết nối trực tiếp tài khoản quảng cáo

Muốn AI đọc hoặc tạo nháp ngay trong tài khoản, đọc `references/ket-noi-ai.md`. Không có kết nối thì skill vẫn dùng được bằng file CSV và bảng thiết lập.
