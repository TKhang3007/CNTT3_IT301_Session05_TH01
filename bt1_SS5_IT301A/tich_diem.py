"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tổng điểm: mỗi hóa đơn được (số tiền // 10000) điểm. Đệ quy, không vòng lặp."""
    # Nếu danh sách rỗng thì trả về 0
    if len(bills) == 0:
        return 0
    # Tính điểm hóa đơn đầu tiên
    point = bills[0] // 10000
    # Tính tiếp các hóa đơn còn lại
    return point + total_points(bills[1:])


def count_big(bills, threshold):
    """Số hóa đơn có số tiền >= threshold. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở
    if len(bills) == 0:
        return 0
    # Kiểm tra hóa đơn đầu tiên
    count = 1 if bills[0] >= threshold else 0
    # Đếm tiếp phần danh sách còn lại
    return count + count_big(bills[1:], threshold)


def largest(bills):
    """Hóa đơn lớn nhất; lịch sử rỗng trả None. Đệ quy, không vòng lặp, không dùng max()."""
    # Danh sách rỗng
    if len(bills) == 0:
        return None
    # Danh sách chỉ có một hóa đơn
    if len(bills) == 1:
        return bills[0]
    # Tìm số lớn nhất trong phần còn lại
    rest_largest = largest(bills[1:])
    # So sánh hóa đơn đầu tiên với kết quả còn lại
    if bills[0] >= rest_largest:
        return bills[0]
    return rest_largest

    

def add_bill(bills, amount_text):
    """Thêm hóa đơn vào cuối lịch sử, trả về số tiền. Lỗi (lịch sử giữ nguyên):
    "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"."""
    error_message = ("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
    try:
        # Chuyển dữ liệu nhập thành số nguyên
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError(error_message)
    # Kiểm tra giới hạn số tiền
    if amount < 1000 or amount > 5000000:
        raise ValueError(error_message)
    # Thêm hóa đơn vào cuối danh sách
    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm: dưới 50 "Thành viên", từ 50 "Bạc", từ 100 "Vàng", từ 200 "Kim cương"."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
