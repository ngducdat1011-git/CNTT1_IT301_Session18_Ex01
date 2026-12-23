# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên / lỗi |
|---|---|---|---|
| 1. Xem bảng giá | Không có | Bảng các mặt hàng tăng dần theo giá; nếu bằng giá thì tên tăng dần | Danh sách rỗng thì không có dòng mặt hàng. Không thay đổi thứ tự hay dữ liệu của danh sách gốc. |
| 2. Thêm mặt hàng | Tên và giá dạng chuỗi | Thêm [tên đã bỏ khoảng trắng, giá nguyên] vào cuối danh sách; in Đã thêm <tên> | Tên rỗng: Lỗi: Tên mặt hàng không được để trống. Tên trùng không phân biệt hoa thường: Lỗi: Mặt hàng đã có: <tên nhập>. Giá nhỏ hơn 1000, lớn hơn 500000, số thập phân, số âm, chữ hoặc rỗng: Lỗi: Giá phải là số nguyên từ 1000 đến 500000. Không thêm dữ liệu khi lỗi. |
| 3. Đổi giá | Tên và giá mới dạng chuỗi | Cập nhật giá của mặt hàng đã có; in tên chuẩn, giá cũ và giá mới | Tên được chuẩn hóa bằng strip() và casefold(). Không tìm thấy: Lỗi: Không có mặt hàng <tên>. Giá sai dùng thông báo giá như chức năng 2; giá cũ không bị đổi. |
| 4. Xem k món rẻ nhất | k dạng chuỗi | In k mặt hàng đầu tiên của bảng đã xếp | Chỉ nhận số nguyên từ 1 đến số mặt hàng hiện có. Sai/rỗng/ngoài khoảng: Lỗi: Số mặt hàng phải từ 1 đến <n>. |
| 5. Thoát | Lựa chọn 5 | In Đang có <n> mặt hàng. Tạm biệt! và kết thúc | Lựa chọn menu khác 1–5: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. rồi quay lại menu. |

Quy tắc chuẩn hóa tên: bỏ khoảng trắng ở hai đầu bằng strip() và so sánh không phân biệt hoa thường bằng casefold(). Tên gốc được giữ để hiển thị. Giá chỉ hợp lệ khi là chuỗi chữ số biểu diễn số nguyên trong đoạn 1000–500000.

## 2. Luồng chương trình

1. Gọi make_items() để tạo danh sách ban đầu theo thứ tự nhập hàng.
2. Lặp: in menu và nhận lựa chọn.
3. Nếu chọn 1, gọi sort_by_price(items) rồi in kết quả; danh sách gốc không bị sửa.
4. Nếu chọn 2, nhận tên và giá, gọi add_item; bắt ValueError và in Lỗi: ... nếu dữ liệu sai.
5. Nếu chọn 3, nhận tên và giá mới, gọi update_price; bắt và in lỗi nếu mặt hàng không tồn tại hoặc giá sai.
6. Nếu chọn 4, nhận k, gọi cheapest; bắt và in lỗi nếu k không hợp lệ.
7. Nếu chọn 5, in số mặt hàng hiện có và kết thúc vòng lặp. Lựa chọn khác in thông báo không hợp lệ rồi lặp lại.

Mã giả:
items = make_items()
LẶP:
    hiển_thị_menu()
    choice = nhập_lựa_chọn()
    NẾU choice == 1: in sort_by_price(items)
    NẾU choice == 2: thử add_item(items, tên, giá); nếu lỗi thì in Lỗi
    NẾU choice == 3: thử update_price(items, tên, giá_mới); nếu lỗi thì in Lỗi
    NẾU choice == 4: thử in cheapest(items, k); nếu lỗi thì in Lỗi
    NẾU choice == 5: in số_mặt_hàng; THOÁT
    NẾU lựa chọn khác: in thông báo không hợp lệ


## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

### Các bước giải thuật

- B1: Tạo rows = [[name, price] for name, price in items]. Đây là bản sao mới gồm cả các cặp con.
- B2: Với mỗi vị trí i từ 0 đến n - 2, giả sử phần tử nhỏ nhất nằm ở i (min_index = i).
- B3: Duyệt các vị trí j từ i + 1 đến cuối đoạn chưa xếp. So sánh theo khóa (giá, tên.casefold()); nếu phần tử tại j nhỏ hơn thì cập nhật min_index.
- B4: Kết thúc lượt tìm, đổi rows[i] với rows[min_index] nếu hai vị trí khác nhau.
- B5: Lặp đến hết các vị trí; trả về rows. items ban đầu không bị thay đổi.

### Chạy tay với 5 mặt hàng mẫu

Danh sách ban đầu theo thứ tự nhập:

[Cải ngọt-18000, Cà chua-25000, Hành lá-8000, Khoai tây-32000, Cà rốt-22000]

- B1 / lượt i = 0: phần tử nhỏ nhất là Hành lá (8000), đổi với Cải ngọt ở đầu danh sách:
[Hành lá-8000, Cà chua-25000, Cải ngọt-18000, Khoai tây-32000, Cà rốt-22000]
- B2 / lượt i = 1: phần tử nhỏ nhất của đoạn còn lại là Cải ngọt (18000), đổi với Cà chua:
[Hành lá-8000, Cải ngọt-18000, Cà chua-25000, Khoai tây-32000, Cà rốt-22000]
- B3 / lượt i = 2: phần tử nhỏ nhất của đoạn còn lại là Cà rốt (22000), đổi với Khoai tây:
[Hành lá-8000, Cải ngọt-18000, Cà rốt-22000, Khoai tây-32000, Cà chua-25000]
- B4 / lượt i = 3: phần tử nhỏ nhất của hai phần tử còn lại là Cà chua (25000), đổi với Khoai tây:
[Hành lá-8000, Cải ngọt-18000, Cà rốt-22000, Cà chua-25000, Khoai tây-32000]

Kết quả cuối cùng tăng dần theo giá. Nếu giá bằng nhau, thuật toán so sánh tiếp tên đã casefold() nên thứ tự theo tên luôn nhất quán.

### Lưu đồ
    A([Bắt đầu]) --> B[Sao chép từng cặp tên và giá]
    B --> C[i = 0]
    C --> D{i < n - 1?}
    D -- Không --> J[Trả về danh sách đã xếp]
    J --> K([Kết thúc])
    D -- Có --> E[min_index = i; j = i + 1]
    E --> F{j < n?}
    F -- Có --> G{Cặp tại j nhỏ hơn min_index?}
    G -- Có --> H[min_index = j]
    G -- Không --> I[j = j + 1]
    H --> I
    I --> F
    F -- Không --> L[Đổi rows i và min_index nếu cần]
    L --> M[i = i + 1]
    M --> D


## 4. Số phép so sánh

Với n mặt hàng, lượt đầu so sánh n - 1 lần, lượt tiếp theo n - 2 lần, ... và lượt cuối so sánh 1 lần:(n-1) + (n-2) + ... + 1 = n(n-1)/2

Vì vậy Selection sort luôn thực hiện đúng n(n-1)/2 lần so sánh khóa, bất kể danh sách ban đầu đang lộn xộn hay gần được xếp xong. Thuật toán vẫn phải quét toàn bộ đoạn chưa xếp để chắc chắn tìm được phần tử nhỏ nhất. Với 2.000 mặt hàng có 2000 × 1999 / 2 = 1.999.000 lần so sánh; độ phức tạp thời gian là O(n²), bộ nhớ phụ để sao chép là O(n).

## 5. Vì sao phải chép từng cặp

Nếu chỉ tạo bản sao nông của danh sách ngoài, ví dụ rows = items.copy(), hai danh sách vẫn cùng tham chiếu đến các cặp con [tên, giá]. Khi update_price() sửa items[index][1], giá trong rows đã lấy trước đó cũng thay đổi theo. Điều này làm bảng đã xếp không còn là ảnh chụp dữ liệu tại thời điểm tạo và có thể mất thứ tự đúng.

Do đó cần tạo list mới và tạo lại từng cặp: [[name, price] for name, price in items]. Khi đó đổi giá ở danh sách gốc không làm thay đổi các cặp trong kết quả đã sao chép; đồng thời việc hoán đổi khi Selection sort cũng không làm thay đổi thứ tự nhập hàng ban đầu.
