# Phân tích Viettel Post Manifest CLI

## Input/Output và luồng chương trình

- `make_offices()` trả list các dictionary `{"name": str, "parcels": list[tuple[str, str]]}`. Dữ liệu mẫu có 3 bưu cục, lần lượt 3, 2 và 3 bưu phẩm.
- `check_time(time_text)` nhận chuỗi và trả `True/False` cho định dạng `HH:MM`, trong khoảng 06:00–21:00.
- `merge_two(first, second)` nhận hai list đã xếp, trả `(list_mới, số_phép_so_sánh)`. List đầu vào không đổi; khi cùng giờ, `first` đi trước.
- `merge_all(offices)` nhận danh sách bưu cục, trộn lần lượt các list `parcels` và trả bảng kê mới cùng tổng so sánh. Với 0 bưu cục trả `([], 0)`; với 1 bưu cục vẫn trả bản sao list và 0 so sánh.
- `add_parcel(offices, office_number, code, time_text)` trả `(thành_công, thông_báo)`. Kiểm tra theo thứ tự bưu cục, mã, trùng mã, giờ và thứ tự giờ trong bưu cục.
- `parcels_in_range(manifest, start, end)` trả các bưu phẩm có `start <= giờ <= end`.
- `main.py` chỉ đảm nhiệm nhập/in, không để hàm nghiệp vụ gọi `input()` hoặc `print()`.

Luồng menu: in menu → đọc lựa chọn → gọi đúng chức năng → in `[menu chính]` và menu lại; lỗi chỉ in thông báo rồi tiếp tục vòng lặp. Lựa chọn 5 kết thúc.

## Thuật toán `merge_all`

1. Nếu không có bưu cục, trả `([], 0)`.
2. Sao chép list bưu phẩm của bưu cục đầu làm kết quả ban đầu.
3. Với từng bưu cục tiếp theo, gọi `merge_two(result, office["parcels"])`.
4. Cộng số phép so sánh của từng lần trộn.
5. Trả kết quả và tổng.

Lưu đồ:

```text
Bắt đầu
  |
offices rỗng?
  | Có -> trả [], 0
  | Không
result = bản sao bưu cục đầu, comparisons = 0
  |
Còn bưu cục tiếp theo?
  | Có -> merge_two(result, bưu cục hiện tại)
  |       cộng số so sánh -> quay lại
  | Không
Trả result, comparisons
```

Trong `merge_two`, điều kiện `first[i][0] <= second[j][0]` chọn bưu cục đứng trước khi hai giờ bằng nhau. Vì `merge_all` luôn trộn kết quả cũ với bưu cục mới, các bưu cục cũ có thứ tự ưu tiên trước các bưu cục sau; do đó cùng giờ, Cầu Giấy trước Hà Đông trước Long Biên.

## Chạy tay dữ liệu mẫu

Sau khi trộn Cầu Giấy (3 phần tử) với Hà Đông (2 phần tử), các lần so sánh là:

1. 07:10 = 07:10, lấy Cầu Giấy.
2. 08:00 > 07:10, lấy Hà Đông.
3. 08:00 < 09:30, lấy Cầu Giấy.
4. 10:00 > 09:30, lấy Hà Đông.

Kết quả trung gian có 5 phần tử, **4 phép so sánh**.

Trộn kết quả 5 phần tử với Long Biên (3 phần tử) có 7 phép so sánh; tổng cộng **4 + 7 = 11**. Bảng kê cuối là:

```text
07:10 VP1001
07:10 VP1002
08:00 VP1003
08:15 VP1005
09:00 VP1006
09:30 VP1009
10:00 VP1004
11:30 VP1008
```

## Độ phức tạp và edge cases

Với `k` bưu cục, mỗi bưu cục khoảng `m` phần tử, cách trộn lần lượt có số phần tử được chép xấp xỉ `m + 2m + ... + (k-1)m`, tức cỡ `k²m/2`; thời gian so sánh cũng tuyến tính theo kích thước các list trong từng lần trộn. Bộ nhớ phụ cho kết quả là O(km), ngoài các list đầu vào.

Một cách ít tốn hơn là dùng heap tối thiểu chứa phần tử đầu của mỗi bưu cục, mỗi lần lấy phần tử nhỏ nhất rồi nạp phần tử kế tiếp của đúng bưu cục đó. Cách này cần O(km log k) thời gian và O(k) bộ nhớ phụ ngoài kết quả.

Các bẫy được xử lý như sau: list rỗng trả bảng kê rỗng; một bưu cục trả bản sao chứ không trả chính list gốc; không dùng `pop`, nên dữ liệu không đổi; kiểm tra số bưu cục trước mã và giờ; khung giờ bao gồm cả hai đầu và từ chối khi bắt đầu muộn hơn kết thúc.
