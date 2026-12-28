# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | Không nhập thêm (`passengers`: `list`) | Từng dòng `<i>. <mã> \| <nhóm> \| ghế <ghế>` | Không còn ai: `Không còn khách chờ`; không làm đổi `passengers` |
| 2. Check-in hành khách | `ticket`, `group`, `seat` (`str`) | `Đã check-in <mã>` | Sai mã: `Mã vé phải có dạng VJ và 4 chữ số`; Trùng mã: `Hành khách đã check-in: <mã>`; Sai nhóm: `Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`; Sai ghế: `Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`; Trùng ghế: `Ghế <ghế> đã có người` |
| 3. Mời khách lên máy bay | `k_text` (`str` -> `int` trong `1..n`) | `Mời lên máy bay: <mã1>, <mã2>, ...` | `k` sai/ngoài khoảng/rỗng: `Số khách phải từ 1 đến <n>` |
| 4. Thoát / Menu | Lựa chọn (`str`) | `Còn <n> khách chờ. Tạm biệt!` | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình
1. Khởi tạo `passengers = make_passengers()` trong `main()`.
2. Vòng lặp menu `1-4`:
   - `1`: lấy `ordered = boarding_order(passengers)`. Nếu rỗng in `Không còn khách chờ`; ngược lại in từng dòng đánh số từ `1`.
   - `2`: đọc mã vé, nhóm, ghế; gọi `check_in(passengers, ticket, group, seat)` trong `try...except ValueError`, in `Đã check-in <mã>`.
   - `3`: đọc `k_text`; gọi `board(passengers, k_text)` trong `try...except ValueError`, in `Mời lên máy bay: <danh sách mã>`.
   - `4`: in `Còn <len(passengers)> khách chờ. Tạm biệt!` và thoát.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Khóa so sánh ba tiêu chí
Với mỗi hành khách `[ticket, group, seat]`, trích xuất khóa `(g_rank, -row, col_letter)`:
- `g_rank`: `0` (`Hỗ trợ đặc biệt`), `1` (`SkyBoss`), `2` (`Thường`) — so tăng dần.
- `-row`: phủ định số hàng (`1..40`) để biến thứ tự hàng giảm dần (hàng lớn lên trước) thành so sánh tăng dần tự nhiên trong tuple.
- `col_letter`: chữ ghế `'A'..'F'` — so tăng dần.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay
-  Giải thuật:  Chép `result = [row[:] for row in passengers]`. Với `i` từ `1` đến `len(result) - 1`, giữ `current = result[i]`, dời các phần tử `result[j]` có khóa lớn hơn khóa của `current` sang `j + 1`, rồi đặt `current` vào vị trí trống.
-  Lưu đồ:  `result` (bản chép) -> lặp `i = 1..n-1` -> `j = i - 1`, dịch phải khi `j >= 0` và `key(result[j]) > key(current)` -> gán `result[j + 1] = current`.
-  Chạy tay 6 khách mẫu: 
  - `VJ1004` (`0, -18, 'B'`)
  - `VJ1002` (`1, -2, 'A'`)
  - `VJ1006` (`1, -1, 'C'`)
  - `VJ1005` (`2, -31, 'A'`)
  - `VJ1003` (`2, -31, 'F'`)
  - `VJ1001` (`2, -12, 'C'`)
-  Độ phức tạp:  Thời gian  O(n^2)  trường hợp xấu nhất (gần  O(n)  khi đã gần có thứ tự), bộ nhớ phụ  O(n)  do tạo bản chép `result`.