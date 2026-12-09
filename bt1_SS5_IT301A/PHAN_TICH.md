# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng |       Dữ liệu nhập (kiểu)     |          Kết quả in ra khi hợp lệ                     |         Thông báo trong các bẫy         |
     1               Không nhập                 danh sách hóa đơn, tổng điểm và hạng thẻ                        Danh sấch trống
     2               Nhập số tiền(int)             đã thêm hóa đơn và hiển thị điểm mới                         Số tiền phải là số nguyên từ 1.000 đến 5.000.000
     3               Nhập ngưỡng (int)           Hiển thị danh sách từ ngưỡng trở lên                           Ngưỡng phải là số nguyên dương
     4               Không nhập                  Hiển thị hóa đơn lớn nhất                                      Danh sách trống
     5               Không nhập                  Hiển thị `Cảm ơn quý khách. Hẹn gặp lại!`                      Không có
                                                 và kết thúc ct                   
## 2. Luồng chương trình
Hiển thị menu chọn chức năng
Chọn chức năng từ 1-5:

    Lựa chọn 1:
        Hiển thị lịch sử hóa đơn
        Tính tổng điểm của các hóa đơn
        Hiển thị điểm và hạng thẻ

    Lựa chọn 2:
        Nhập số tiền cần thêm
        Kiểm tra số tiền có phải số nguyên hay không
        Kiểm tra số tiền có nằm trong khoảng 1.000 đến 5.000.000 không
        Nếu hợp lệ thì thêm vào cuối danh sách
        Hiển thị thông báo thêm thành công và điểm mới
        Nếu không hợp lệ thì hiển thị thông báo lỗi

    Lựa chọn 3:
        Nhập ngưỡng hóa đơn cần tìm
        Kiểm tra ngưỡng có phải số nguyên dương không
        Đếm số hóa đơn có số tiền lớn hơn hoặc bằng ngưỡng
        Hiển thị kết quả

    Lựa chọn 4:
        Tìm hóa đơn có số tiền lớn nhất
        Hiển thị kết quả
        Nếu danh sách rỗng thì thông báo chưa có hóa đơn nào

    Lựa chọn 5:
        In lời chào
        Kết thúc chương trình
Hiển thị lại menu cho đến khi người dùng chọn 5
## 3. Ba hàm đệ quy
| Hàm          |      Trường hợp cơ sở             |        Bước đệ quy                                           |                 Vì sao dừng                                                 |
 total_points     Nếu danh sách rỗng thì trả về 0     Lấy điểm của hóa đơn đầu tiên rồi cộng với kết 
                                                        quả gọi lại hàm trên phần còn lại                           Mỗi lần gọi hàm danh sách giảm một phần tử, đến khi danh sách rỗng thì dừng

 count_big        Nếu danh sách rỗng thì trả về 0     Kiểm tra hóa đơn đầu tiên có lớn hơn hoặc bằng ngưỡng không,
                                                      nếu đúng thì cộng 1 rồi gọi lại hàm với phần còn lại          Mỗi lần gọi hàm danh sách giảm một phần tử, đến khi danh sách rỗng thì dừng
 largest          Nếu danh sách rỗng thì trả về None. 
               Nếu chỉ còn một phần tử thì trả về phần 
               tử đó                                   Tìm số lớn nhất trong phần còn lại rồi so sánh với phần tử 
                                                        đầu tiên                                                    Mỗi lần gọi hàm danh sách giảm một phần tử, đến khi còn một phần tử thì dừng


Chuỗi lời gọi của total_points([45000, 120000, 59000]):
Lần 1: total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])

Lần 2: total_points([120000, 59000])
= 12 + total_points([59000])

Lần 3: total_points([59000])
= 5 + total_points([])

Lần 4: total_points([])
= 0
## 4. Hội viên có 5.000 hóa đơn
Nếu một hội viên có 5.000 hóa đơn thì các hàm đệ quy có thể gặp lỗi RecursionError
Nguyên nhân là Python có giới hạn số lần gọi hàm đệ quy. Khi số lần gọi quá nhiều thì chương trình sẽ bị lỗi
Trong bài này, mỗi lần gọi hàm đều sử dụng bills[1:] để lấy danh sách còn lại. Việc này cũng tạo ra danh sách mới nên sẽ tốn thêm thời gian và bộ nhớ