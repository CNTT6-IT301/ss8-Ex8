# PHÂN TÍCH LỖI TRÌNH PHÁT (next_song / prev_song / play_first)

## 1. prev_song() của mã hiện tại dời current theo liên kết nào?

Sau `play_first()` và `next_song()`, `current` đang ở node **ZM002**. Lệnh `prev_song()` của mã hiện tại là `self.current = self.current.next`, tức là đi theo liên kết `next` (tiến), nên `current` nhảy sang **ZM003** thay vì lùi về ZM001. Đây là lỗi do chép nguyên `next_song` sang `prev_song`.

## 2. Dòng cần sửa trong prev_song

Sửa `self.current = self.current.next` thành `self.current = self.current.prev` để lùi đúng chiều.

## 3. Lần bấm "Bài trước" thứ hai của mã hiện tại

`current` đang ở ZM003, là node cuối nên `current.next` là `None`. Sau lệnh gán, `self.current` có giá trị **None**. Dòng `return "Đang phát: " + self.current.value` truy cập `.value` của `None` nên báo `AttributeError: 'NoneType' object has no attribute 'value'`.

## 4. Trình phát còn biết bài đang phát không? Vì sao phải kiểm tra biên trước?

Không. `current` là con trỏ duy nhất lưu bài đang phát; khi nó bị ghi đè bằng `None`, giá trị cũ mất và không có cách nào biết lại bài nào đang phát. Vì vậy phải kiểm tra biên **trước** khi dời `current`: nếu không dời được thì để `current` nguyên, trả về thông báo. Kiểm tra sau thì `current` đã bị mất rồi.

## 5. Điều kiện nhận biết biên chỉ bằng current

- Đang ở bài cuối: `self.current.next is None`
- Đang ở bài đầu: `self.current.prev is None`

(Chỉ được xét sau khi đã chắc chắn `self.current is not None`.)

## 6. Trình phát mới mở

`current` là `None`. `next_song()` của mã hiện tại báo `AttributeError: 'NoneType' object has no attribute 'next'` ở dòng `self.current = self.current.next`, vì truy cập `.next` trên `None`. Cách sửa: kiểm tra `self.current is None` trước và trả về `"Chưa phát bài nào."` (làm tương tự cho `prev_song`).

## 7. play_first() khi danh sách chưa có bài

Mã hiện tại gán `self.current = self.head` (là `None`) rồi chạy `self.current.value` nên báo `AttributeError`. Cần sửa: kiểm tra `self.head is None` trước, nếu đúng thì trả về `"Danh sách phát đang trống."` và không đổi `current`.

## 8. Số bước mỗi lần bấm nút

Mỗi lần bấm chỉ tốn **1 bước** (một phép gán `current = current.next` hoặc `current.prev`), tức là **O(1)**, dù danh sách có 3 hay 3.000 bài.

Nếu danh sách phát là danh sách liên kết đơn thì node không có `prev`, nên nút "Bài trước" phải duyệt từ `head` đến khi gặp node đứng ngay trước `current`. Trường hợp xấu nhất mất khoảng **n - 1 bước**, tức là **O(n)** (3.000 bài thì khoảng 2.999 bước). Đó là lý do dùng danh sách liên kết đôi.
