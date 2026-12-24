# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu | Menu phụ `sub` (`str`: `"1"` hoặc `"2"`) | Danh sách suất chiếu (`mã \| giờ \| tên phim \| số ghế trống` hoặc `Hết vé`) và `(xếp xong sau <k> lượt)`. Không sửa lịch gốc. | Nhập khác 1/2: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| 2. Thêm suất chiếu | `code`, `film`, `time_text`, `seats_text` (`str`) | `Đã thêm suất <MÃ>` | - Trống/trùng mã: `Lỗi: Mã suất trống hoặc đã có: <MÃ>`<br>- Tên phim trống: `Lỗi: Tên phim không được để trống`<br>- Giờ sai: `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`<br>- Ghế sai: `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| 3. Đặt vé | `code`, `qty_text` (`str`) | `Đặt vé thành công. Còn <k> ghế` | - Mã không có: `Lỗi: Không có suất <MÃ>`<br>- Số vé sai: `Lỗi: Số vé phải từ 1 đến 10`<br>- Quá số ghế/hết vé: `Lỗi: Suất <MÃ> chỉ còn <k> ghế` |
| 4. Thoát | Chọn `"4"` (`str`) | `Tạm biệt!` và kết thúc vòng lặp | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo `shows = make_shows()`.
2. Lặp vô hạn:
   - Gọi `show_menu()`, nhận `choice`.
   - Nếu `choice == "1"`:
     - In menu phụ (`1. Theo giờ chiếu`, `2. Theo ghế trống`), nhận `sub`.
     - Nếu `sub == "1"`: gọi `sort_shows(shows, "gio")` và in kết quả + số lượt.
     - Nếu `sub == "2"`: gọi `sort_shows(shows, "ghe")` và in kết quả + số lượt.
     - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`
   - Nếu `choice == "2"`: nhập 4 thông tin, gọi `add_show(...)` trong `try...except ValueError`, in `Đã thêm suất <MÃ>` hoặc `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: nhập mã suất và số vé, gọi `book(...)` trong `try...except ValueError`, in `Đặt vé thành công. Còn <k> ghế` hoặc `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: in `Tạm biệt!`, thoát vòng lặp.
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`

## 3. Hàm so sánh cho hai cách xếp

Hàm `_comes_before(show_a, show_b, mode)` trả `True` khi `show_a` đứng trước `show_b`:
- `mode == "gio"` (giờ tăng dần, cùng giờ theo mã tăng dần):
  `(show_a[2], show_a[0].upper()) < (show_b[2], show_b[0].upper())`
- `mode == "ghe"` (ghế giảm dần, cùng số ghế theo mã tăng dần):
  `(-show_a[3], show_a[0].upper()) < (-show_b[3], show_b[0].upper())`

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước
1. Tạo bản sao sâu từng dòng `copied = [row[:] for row in shows]` để không sửa lịch gốc.
2. Nếu `n == 0`: trả về `([], 0)`.
3. Khởi tạo `passes = 0`.
4. Với `i` từ `0` đến `n - 1`:
   - `swapped = False`, `passes += 1`.
   - Với `j` từ `0` đến `n - 2 - i`:
     - Nếu `copied[j + 1]` đứng trước `copied[j]` theo `_comes_before`:
       - Đổi chỗ `copied[j]` và `copied[j + 1]`.
       - Đặt `swapped = True`.
   - Nếu `not swapped`: thoát vòng lặp (`break`).
5. Trả về `(copied, passes)`.

### Lưu đồ
```text
[Bắt đầu]
   |
[Sao chép shows -> copied; passes = 0; i = 0]
   |
<n == 0?> --(Đúng)--> [Trả về ([], 0)] -> [Kết thúc]
   | (Sai)
[swapped = False; passes += 1; j = 0]
   |
<copied[j+1] đứng trước copied[j]?> --(Đúng)--> [Đổi chỗ; swapped = True]
   |                                                |
   +<-----------------------------------------------+
[j += 1] -> <j < n - 1 - i?> --(Đúng)--> (lặp lại so sánh)
   | (Sai)
<swapped == False?> --(Đúng)--> [Trả về (copied, passes)] -> [Kết thúc]
   | (Sai)
[i += 1] -> <i < n?> --(Đúng)--> (lặp lại lượt mới)
   | (Sai)
[Trả về (copied, passes)] -> [Kết thúc]