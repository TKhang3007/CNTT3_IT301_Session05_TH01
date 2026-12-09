"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    # Kiểm tra danh sách rỗng
    if len(bills) == 0:
        print("Chưa có hóa đơn nào.")
        return
    # Hiển thị từng hóa đơn
    for index, bill in enumerate(bills, start=1):
        print(f"{index}. {money(bill)}")
    # Tính tổng điểm và hạng thẻ
    points = total_points(bills)
    member_tier = tier(points)
    print(f"Điểm: {points} - Hạng: {member_tier}")


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    threshold_text = input("Ngưỡng (đồng): ")
    try:
        threshold = int(threshold_text)
        if threshold <= 0:
            raise ValueError
        count = count_big(bills, threshold)
        print(f"Có {count} hóa đơn từ {money(threshold)} trở lên")

    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")
        match choice:
            case "1":
                show_history(bills)
            case "2":
                amount_text = input("Số tiền hóa đơn (đồng): ")
                try:
                    amount = add_bill(bills, amount_text)
                    point = total_points(bills)
                    print(f"Đã thêm hóa đơn {money(amount)} - Điểm mới: {point}")
                except ValueError as error:
                    print("Lỗi:", error)
            case "3":
                count_menu(bills)
            case "4":
                result = largest(bills)
                if result is None:
                    print("Chưa có hóa đơn nào.")
                else:
                    print("Hóa đơn lớn nhất:", money(result))
            case "5":
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5")


if __name__ == "__main__":
    main()
