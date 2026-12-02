# Cấu trúc sổ sách đề xuất (một file Google Sheets / Excel, nhiều trang tính)

## 1. KhachHang
Mã KH | Tên | Điện thoại | Zalo | Facebook | Địa chỉ | Loại (lẻ / đại lý / nhà thầu / doanh nghiệp) | Nguồn (FB / Zalo / giới thiệu / gọi điện) | Trạng thái (mới / đang tư vấn / đã báo giá / đã mua / chăm sóc lại) | Ngày liên hệ gần nhất | Ghi chú

## 2. SanPham
Mã SP | Tên | Nhóm (đèn LED dân dụng / đèn công nghiệp / module LED / màn hình LED trong nhà / ngoài trời / phụ kiện) | Thông số (công suất, pitch, kích thước, độ sáng) | Đơn vị | Giá vốn | Giá bán lẻ | Giá đại lý | Bảo hành (tháng) | Tồn tối thiểu

## 3. NhapXuat
Ngày | Loại (nhập / xuất / trả hàng / điều chỉnh) | Mã SP | Số lượng | Đơn giá | Mã đơn / phiếu | Nhà cung cấp hoặc khách | Người thực hiện | Ghi chú

## 4. TonKho (công thức)
Mã SP | Tên | Tồn đầu kỳ | Tổng nhập | Tổng xuất | Tồn cuối = đầu + nhập − xuất | Tồn tối thiểu | Cảnh báo (nếu tồn cuối < tối thiểu)

## 5. DonHang
Mã đơn | Ngày | Mã KH | Sản phẩm / hạng mục thi công | Số lượng | Thành tiền | Chiết khấu | Phải thu | Đã thu | Còn nợ | Trạng thái (báo giá / đã chốt / đang thi công / đã giao / hoàn tất / huỷ) | Hạn giao | Người phụ trách

## 6. ThuChi
Ngày | Loại (thu / chi) | Hạng mục (bán hàng / nhập hàng / nhân công thi công / vận chuyển / quảng cáo / lương / mặt bằng / khác) | Số tiền | Hình thức (tiền mặt / chuyển khoản) | Mã đơn liên quan | Đối tượng | Ghi chú

## 7. CongNo
Đối tượng | Loại (phải thu / phải trả) | Mã đơn | Số tiền | Hạn thanh toán | Đã thanh toán | Còn lại | Số ngày quá hạn

## 8. BaoHanh
Mã đơn | Mã KH | Sản phẩm | Ngày lắp đặt | Hết hạn bảo hành | Lần sửa chữa | Ghi chú

## 9. NoiDung (marketing)
Ngày đăng | Kênh (fanpage / nhóm / Zalo / TikTok) | Chủ đề | Nội dung tóm tắt | Link | Lượt tương tác | Tin nhắn phát sinh | Đơn phát sinh
