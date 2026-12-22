# Phân tích lỗi: dải Giá tốt

## 1. Chạy tay k = 3

Với dữ liệu đầu vào `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]` (9 món, chỉ số từ `0` đến `8`) và `k = 3`:

| Lượt | min_index | List sau lượt |
|---|---|---|
| Ban đầu | - | `[259, 99, 149, 389, 129, 99, 459, 75, 199]` |
| `i = 0` (lượt 1) | `7` (`75`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| `i = 1` (lượt 2) | `1` (`99`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| `i = 2` (lượt 3) | `5` (`99`) | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` |

- **Vì sao kết quả `[75, 99, 99]` đúng mà trang shop vẫn bị lỗi?**
  Sau 3 lượt Selection sort, 3 giá nhỏ nhất đã được đưa về 3 vị trí đầu nên `prices[:3]` trả về đúng `[75, 99, 99]`. Tuy nhiên, hàm đã thực hiện hoán đổi **tại chỗ (in-place)** trực tiếp trên list `prices` được truyền vào, làm danh sách gốc bị xáo trộn từ `[259, 99, 149, 389, 129, 99, 459, 75, 199]` thành `[75, 99, 99, 389, 129, 149, 459, 259, 199]`, khiến các món trên trang shop không còn theo thứ tự đăng bán ban đầu.

## 2. Lỗi đổi list gốc

- **Dòng làm list gốc bị đổi:** Dòng 9 trong mã gốc (`gia_tot.py`):
  ```python
  prices[i], prices[min_index] = prices[min_index], prices[i]
  ```
  Vì `prices` là tham chiếu trỏ thẳng tới list của bên gọi, phép gán hoán đổi phần tử qua chỉ số trên `prices` làm biến đổi chính list gốc.
- **Cách sửa mà vẫn dùng đúng giải thuật:** Trước khi chạy vòng lặp Selection sort, sao chép list sang một biến mới (ví dụ `arr = list(prices)` hoặc `prices.copy()`), sau đó thực hiện các lượt tìm `min_index`, hoán đổi và cắt `[:limit]` trên bản sao `arr`. Giải thuật Selection sort từng phần không đổi nhưng `prices` gốc được giữ nguyên.

## 3. Lỗi với k âm

- **Với `k = -2`:**
  - Vòng `for i in range(-2):` chạy **0 lượt** (vì `range(-2)` rỗng).
  - Biểu thức trả về `prices[:-2]` thực hiện cắt list với chỉ số âm `-2`, nghĩa là **lấy từ đầu list đến trước 2 phần tử cuối** (bỏ 2 phần tử cuối). Trong kịch bản chạy thử (khi list 9 món đã bị lượt gọi `k = 3` trước đó xáo trộn thành `[75, 99, 99, 389, 129, 149, 459, 259, 199]`), `prices[:-2]` trả về 7 món `[75, 99, 99, 389, 129, 149, 459]`. Đây là nguyên nhân cấu hình tắt dải bằng `k = -2` lại hiển thị gần hết danh sách món.
- **Vì sao `k = 0` lại tình cờ đúng?**
  - Với `k = 0`, vòng `for i in range(0):` cũng chạy **0 lượt**, và lát cắt `prices[:0]` cắt từ chỉ số `0` đến trước `0`, cho ra `[]`. Kết quả tình cờ khớp đặc tả dù code chưa xử lý điều kiện `k <= 0`.

## 4. Lỗi khi k lớn hơn số món

- Với list 4 món `[120, 80, 95, 60]` (`len(prices) == 4`, chỉ số hợp lệ là `0, 1, 2, 3`) và `k = 10`:
  - 4 lượt đầu (`i = 0, 1, 2, 3`, tức lượt 1 đến lượt 4) chạy xong, đưa list về `[60, 80, 95, 120]`.
  - **Lỗi xảy ra ở lượt thứ 5 (`i = 4`), tại dòng 9 trong mã gốc:**
    ```python
    prices[i], prices[min_index] = prices[min_index], prices[i]
    ```
  - **Nguyên nhân:** Vòng lặp ngoài chạy theo `range(10)` mà không giới hạn theo độ dài list. Khi `i = 4`, dòng 5 gán `min_index = 4`; vòng lặp trong `for j in range(5, 4)` rỗng nên không chạy; đến dòng 9, chương trình truy cập `prices[min_index]` (tức `prices[4]`) trên list chỉ có 4 phần tử nên phát sinh `IndexError: list index out of range`.

## 5. Số phép so sánh của k lượt

- Sau khi sửa (`rounds = min(k, n - 1)`), với `1 <= k <= n - 1`:
  - Lượt `i` (`0 <= i < k`) chạy vòng trong `for j in range(i + 1, n)` gồm `(n - 1) - i` phép so sánh `arr[j] < arr[min_index]`.
  - Tổng số phép so sánh là:
    $$(n - 1) + (n - 2) + \dots + (n - k) = \frac{k(2n - k - 1)}{2}$$
  - (Trường hợp biên: nếu `k <= 0` hoặc `n <= 1` thì tốn `0` phép so sánh; nếu `k >= n` thì dừng ở `n - 1` lượt nên tốn tối đa $\frac{n(n - 1)}{2}$ phép so sánh.)
- **Tính cho `n = 2.000`, `k = 5`:**
  - Chạy `5` lượt Selection sort:
    $$1999 + 1998 + 1997 + 1996 + 1995 = \frac{5 \times (2 \times 2000 - 5 - 1)}{2} = 9.985 \text{ phép so sánh.}$$
  - Xếp cả list bằng Selection sort (`n - 1 = 1999` lượt):
    $$\frac{2000 \times 1999}{2} = 1.999.000 \text{ phép so sánh.}$$
  - Chạy `5` lượt ít hơn khoảng **200,2 lần** (chỉ bằng **0,50%** số phép so sánh của xếp cả list bằng Selection sort; và vẫn ít hơn cả việc dùng thuật toán xếp cả list $O(n \log_2 n)$ vốn cần khoảng $2000 \times 11 \approx 22.000$ phép so sánh).

## 6. Khi nào chạy k lượt

- **Nên chạy `k` lượt** khi `k` nhỏ hơn rất nhiều so với `n` ($k \ll n$), như dải "Giá tốt" chỉ hiển thị $k = 3 \dots 6$ món trên shop lớn có hàng nghìn món. Lúc này độ phức tạp là $O(kn)$ (tuyến tính theo $n$ khi $k$ nhỏ), tiết kiệm rất nhiều so với $O(n^2)$ của Selection sort toàn bộ list. Khi `k` lớn (xấp xỉ `n`, hoặc $k \gg \log_2 n$ nếu so với thuật toán $O(n \log n)$), việc chạy `k` lượt Selection sort không còn lợi thế.
- **Có khi nào hai cách tốn như nhau không?**
  - So với **xếp cả list bằng Selection sort** rồi cắt `k` phần tử đầu, hai cách tốn **như nhau** khi `k >= n - 1` (gồm `k = n - 1`, `k = n`, và `k > n`): vì `rounds = min(k, n - 1)` nên cả hai đều chạy đủ `n - 1` lượt và tốn đúng $\frac{n(n - 1)}{2}$ phép so sánh (hoặc cùng bằng `0` phép so sánh khi `n <= 1`).

## 7. Bộ nhớ phụ

- **Bộ nhớ phụ sau khi sửa:** **$O(n)$** theo `n`, do cần tạo bản sao `arr = list(prices)` kích thước `n` để không sửa `prices`, cùng lát cắt trả về `arr[:limit]` có tối đa $\min(k, n) \le n$ phần tử. (Riêng trường hợp `k <= 0` hoặc list rỗng thì trả về `[]` ngay nên chỉ tốn $O(1)$.)
- **Cách giữ list gốc mà không chép cả list:** Có thể giảm bộ nhớ phụ xuống **$O(k)$** bằng cách chỉ đọc `prices` (không hoán đổi trên `prices`):
  - **Dùng tập/danh sách chỉ số đã chọn (kích thước tối đa `k`):** Chạy tối đa `k` lượt quét chỉ đọc trên `prices`; mỗi lượt chọn vị trí `min_index` nhỏ nhất mà chỉ số đó chưa có trong danh sách `k` chỉ số đã chọn, rồi thêm giá trị vào kết quả.
  - **Dùng cấu trúc top-`k` (Max-Heap hoặc mảng đệm kích thước `k`):** Duyệt một lượt `prices` (chỉ đọc) để giữ tối đa `k` giá nhỏ nhất, sau đó sắp xếp mảng `k` phần tử đó tăng dần.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| List rỗng: `prices = []`, `k = 3` | `[]` | `[]` |
| `k = 0`: `prices = [259, 99, 149, 75]`, `k = 0` | `[]` (list gốc giữ nguyên) | `[]` (list gốc giữ nguyên) |
| `k` âm: `prices = [259, 99, 149, 75]`, `k = -2` | `[]` (list gốc giữ nguyên) | `[]` (list gốc giữ nguyên) |
| `k > n`: `prices = [120, 80, 95, 60]`, `k = 10` | `[60, 80, 95, 120]` (list gốc giữ nguyên) | `[60, 80, 95, 120]` (list gốc giữ nguyên) |
| Giá trùng nhau: `prices = [99, 75, 99, 50, 75, 120]`, `k = 4` | `[50, 75, 75, 99]` (list gốc giữ nguyên) | `[50, 75, 75, 99]` (list gốc giữ nguyên) |
