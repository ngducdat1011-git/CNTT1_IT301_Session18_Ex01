"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Kiểm tra và chuyển giá thành số nguyên hợp lệ; sai thì ValueError."""
    thong_bao = "Giá phải là số nguyên từ 1000 đến 500000"
    if not isinstance(text, str):
        raise ValueError(thong_bao)

    gia_text = text.strip()
    # Chỉ chấp nhận chuỗi chữ số nguyên, không nhận số thập phân hay chữ.
    if not gia_text.isdigit():
        raise ValueError(thong_bao)

    gia = int(gia_text)
    if gia < 1000 or gia > 500000:
        raise ValueError(thong_bao)
    return gia


def find_index(items, name):
    """Tìm vị trí theo tên, không phân biệt hoa thường và bỏ khoảng trắng hai đầu."""
    ten_can_tim = name.strip().casefold()
    for index, item in enumerate(items):
        if item[0].strip().casefold() == ten_can_tim:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả về tên đã bỏ khoảng trắng."""
    ten = name.strip()
    if not ten:
        raise ValueError("Tên mặt hàng không được để trống")

    if find_index(items, ten) != -1:
        raise ValueError("Mặt hàng đã có: " + ten)

    gia = check_price(price_text)
    items.append([ten, gia])
    return ten


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả về (tên chuẩn, giá cũ, giá mới)."""
    ten_tim = name.strip()
    index = find_index(items, ten_tim)
    if index == -1:
        raise ValueError("Không có mặt hàng " + ten_tim)

    gia_moi = check_price(price_text)
    ten_chuan = items[index][0]
    gia_cu = items[index][1]
    items[index][1] = gia_moi
    return ten_chuan, gia_cu, gia_moi


def sort_by_price(items):
    """Trả list mới đã xếp bằng Selection sort; giá bằng nhau thì xếp theo tên."""
    # Chép cả từng cặp để việc đổi giá trong items không ảnh hưởng bản kết quả.
    rows = [[name, price] for name, price in items]
    n = len(rows)

    # Mỗi lượt chọn phần tử nhỏ nhất của đoạn chưa xếp rồi đổi lên đầu đoạn.
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            gia_j = rows[j][1]
            gia_min = rows[min_index][1]
            ten_j = rows[j][0].casefold()
            ten_min = rows[min_index][0].casefold()

            if gia_j < gia_min or (gia_j == gia_min and ten_j < ten_min):
                min_index = j

        if min_index != i:
            rows[i], rows[min_index] = rows[min_index], rows[i]

    return rows


def cheapest(items, k_text):
    """Trả về k mặt hàng rẻ nhất theo thứ tự tăng dần."""
    n = len(items)
    thong_bao = "Số mặt hàng phải từ 1 đến " + str(n)

    if not isinstance(k_text, str):
        raise ValueError(thong_bao)
    chuoi_k = k_text.strip()
    if not chuoi_k.isdigit():
        raise ValueError(thong_bao)

    k = int(chuoi_k)
    if k < 1 or k > n:
        raise ValueError(thong_bao)

    return sort_by_price(items)[:k]
