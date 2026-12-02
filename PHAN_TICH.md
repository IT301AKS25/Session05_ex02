# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng                    | Dữ liệu nhập (kiểu)            | Kết quả khi hợp lệ                         | Thông báo trong các bẫy                                                                                                                        |
| ---------------------------- | ------------------------------ | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Nhập tiền gửi và lãi suất | Tiền gửi (str), lãi suất (str) | Lưu tiền gửi và lãi suất; thông báo đã lưu | `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`; `Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân`          |
| 2. Số dư sau n tháng         | Số tháng (int, 1–600)          | `Sau n tháng: <tiền>`                      | Chưa nhập dữ liệu: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; nhập sai: `Lỗi: ...`                                                       |
| 3. Số tháng đạt mục tiêu     | Số tiền mục tiêu (int)         | `Cần <k> tháng để đạt <tiền>.`             | Đã đạt mục tiêu: 0 tháng; lãi tháng bằng 0: `Số dư không tăng, không bao giờ đạt mục tiêu`; quá 600 tháng: `Cần hơn 600 tháng để đạt mục tiêu` |
| 4. Bảng số dư cuối mỗi năm   | Số năm (int, 1–50)             | In số dư cuối từng năm                     | Chưa nhập dữ liệu: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; nhập sai: `Lỗi: ...`                                                       |
| 5. Thoát                     | Không có                       | Kết thúc chương trình                      | Không có                                                                                                                                       |

## 2. Luồng chương trình

1. Hiển thị menu chính gồm 5 chức năng.
2. Nhập lựa chọn từ 1 đến 5.
3. Nếu chọn chức năng 1:
   - Nhập tiền gửi và lãi suất.
   - Kiểm tra dữ liệu bằng `parse_money`, `parse_rate`.
   - Nếu hợp lệ thì lưu dữ liệu.
4. Nếu chọn chức năng 2, 3 hoặc 4:
   - Kiểm tra đã nhập tiền gửi và lãi suất chưa.
   - Nếu chưa nhập thì thông báo yêu cầu thực hiện chức năng 1.
   - Nếu đã nhập thì nhận dữ liệu cần thiết và gọi hàm nghiệp vụ tương ứng.
5. Nếu có lỗi nhập liệu hoặc lỗi nghiệp vụ thì in `Lỗi: <thông báo>` và quay lại menu.
6. Nếu chọn chức năng 5 thì kết thúc chương trình.

## 3. Ba hàm đệ quy

| Hàm               | Trường hợp cơ sở                                    | Bước đệ quy                                                 | Vì sao dừng                                                                          |
| ----------------- | --------------------------------------------------- | ----------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `balance_after`   | `months == 0`: trả về số dư hiện tại                | Tính lãi tháng, cộng vào số dư rồi gọi lại với `months - 1` | Số tháng giảm 1 sau mỗi lần gọi, về 0 thì dừng                                       |
| `months_to_reach` | Số dư hiện tại >= mục tiêu: trả về số tháng đã tính | Tính lãi tháng, cập nhật số dư và gọi lại với `months + 1`  | Số tháng tăng liên tục nhưng bị giới hạn tối đa 600; nếu lãi bằng 0 thì báo lỗi ngay |
| `yearly_table`    | `years == 0`: trả về danh sách rỗng                 | Tính số dư sau 12 tháng, sau đó gọi lại với số năm giảm 1   | Số năm giảm 1 sau mỗi lần gọi, về 0 thì dừng                                         |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

Hàm `months_to_reach` chỉ được phép tính tối đa 600 tháng.

- Mỗi lần gọi đệ quy tương ứng với 1 tháng.
- Nếu đạt mục tiêu thì trả về ngay.
- Nếu lãi mỗi tháng bằng 0 thì báo lỗi ngay, không gọi đệ quy tiếp.
- Nếu đã tính đủ 600 tháng mà vẫn chưa đạt mục tiêu thì báo `Cần hơn 600 tháng để đạt mục tiêu`.

Do đó, hàm có tối đa khoảng 601 tầng gọi (bao gồm lần gọi ban đầu và các lần kiểm tra giới hạn). Giới hạn này giúp tránh đệ quy vô hạn và thấp hơn nhiều so với giới hạn đệ quy mặc định của Python, nên tránh được `RecursionError`.
