# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Chọn chế độ xem (1 hoặc 2) | Danh sách các giao dịch định dạng + số dư lũy kế sau từng dòng | `"Sổ quỹ trống"` (nếu chưa có giao dịch) hoặc `"Lựa chọn không hợp lệ"` (nếu nhập sai tùy chọn xem) |
| 2 | Loại giao dịch ("THU"` / `"CHI"), Số tiền (`str` chuyển sang `int` dương) | Xác nhận ghi thành công giao dịch mới với mã tự tăng `GDxxx` và cập nhật số dư hiện tại | `"Loại giao dịch phải là THU hoặc CHI"`<br>`"Số tiền phải là số nguyên dương"`<br>`"Không đủ tiền trong quỹ: số dư <tiền>"` |
| 3 (2 báo cáo) | Chọn loại báo cáo (`str`: tổng kết thu-chi-tồn hoặc top `k` khoản chi lớn nhất; `k` kiểu `str` -> `int` dương) | Báo cáo 1: Tổng THU, tổng CHI, số dư cuối ca.<br>Báo cáo 2: Danh sách `k` khoản CHI lớn nhất (lớn trước) | `"Số lượng k phải là số nguyên dương"` (nếu nhập `k <= 0` hoặc không phải số)<br>`"Chưa có khoản chi nào"` (nếu sổ không có giao dịch CHI) |
| 4 | Không nhập thêm (hoặc xác nhận chạy benchmark trên các mốc `20.000`, `40.000`, `80.000`) | Bảng kết quả đo thời gian chạy 1 lần `balance` (`ms`) và dung lượng bộ nhớ `sys.getsizeof(book)` (`byte`) theo từng cỡ `n` | Không có bẫy nhập liệu (dữ liệu sinh tự động bằng `make_big_book(n)`) |
| Menu chính, menu phụ | Lựa chọn chức năng (`str`: `"1"`, `"2"`, `"3"`, `"4"`, `"5"` để thoát/quay lại) | Điều hướng vào chức năng tương ứng hoặc thoát chương trình | `"Lựa chọn không hợp lệ, vui lòng nhập lại"` (khi nhập chữ, ký tự lạ hoặc số ngoài menu) |

## 2. Luồng chương trình
1. **Khởi tạo:** Nạp dữ liệu sổ quỹ ban đầu từ `make_book()` (sao chép từ `SAMPLE_BOOK` với quỹ đầu ca `OPENING = 2.000.000đ`).
2. **Vòng lặp Menu chính:** Hiển thị danh sách 4 chức năng chính và tùy chọn thoát (`5`). Đọc lựa chọn của người dùng dưới dạng chuỗi (`input().strip()`).
3. **Điều hướng & Xử lý ngoại lệ:**
   - **Chọn 1 (Xem sổ quỹ):** Mở menu phụ chọn xem danh sách giao dịch thuần túy hoặc xem kèm số dư lũy kế (`running_balances`), định dạng từng dòng bằng `format_tx` / `money` và in ra màn hình.
   - **Chọn 2 (Thêm giao dịch):** Nhận `kind_text` và `amount_text`, kiểm tra hợp lệ trong `add_tx` (kiểm tra loại THU/CHI -> kiểm tra số nguyên dương -> kiểm tra đủ số dư nếu là CHI). Nếu hợp lệ thì sinh mã `next_code(book)` và `append` vào `book`; nếu lỗi thì bắt ngoại lệ/in thông báo lỗi và giữ nguyên `book`.
   - **Chọn 3 (Báo cáo):** Mở menu phụ chọn xem tổng kết thu/chi/tồn (`totals`) hoặc xem top `k` khoản chi lớn nhất (`top_expenses`).
   - **Chọn 4 (Đo hiệu năng):** Gọi `benchmark([20000, 40000, 80000])` và in bảng thống kê thời gian (`ms`) cùng bộ nhớ (`byte`).
   - **Chọn 5:** Kết thúc vòng lặp và thoát chương trình. Các lựa chọn khác báo lỗi và quay lại bước 2.
## 3. Hai cách tính số dư từng dòng

| Cách | Số phép cộng với n giao dịch | Big-O | Ước tính với 40.000 |
|---|---|---|---|
| Cộng lại từ đầu cho mỗi dòng |1+2+...+n |O(n^2) | xấp xỉ 800 triệu|
| Một lượt duyệt |n |O(n) | 40000|

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo:

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---|---|
| 20.000 | 15.3318| 173.016|
| 40.000 | 24.1213| 351.064|
| 80.000 | 31.0632| 711.960|

Nhận xét:
Về thời gian thực thi: tăng khá thấp khi khoảng cách n là gấp đôi ở mỗi khoảng 20000->40000->80000 cách nhau lần lượt là: 8.7895 và 6.9419
Về dung lượng thì tăng gần như gấp đôi theo khoảng cách giữa n 