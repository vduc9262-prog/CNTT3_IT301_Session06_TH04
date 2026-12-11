# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lộ trình | không | 1. A -> 2. B -> ... | (không) |
| 2. Chèn điểm dừng | vị trí (int 1..n+1), tên (str) | Đã chèn vào vị trí i (dịch k điểm). | Vị trí phải từ 1 đến n+1; Tên điểm dừng phải có từ 1 đến 40 ký tự; Vị trí phải là số nguyên |
| 3. Xóa điểm dừng | vị trí (int 1..n) | Đã xóa tên (dịch k điểm). | Vị trí phải từ 1 đến n; Vị trí phải là số nguyên |
| 4.1 Đảo ngược | không | Đã đảo ngược (k lần đổi chỗ). | (không) |
| 4.2 Bắt đầu từ k | k (int 1..n) | Đã xoay (k lần đổi chỗ). | Vị trí phải từ 1 đến n; Vị trí phải là số nguyên; Lựa chọn không hợp lệ. |
| 5. Thoát | không | Chúc tài xế giao hàng thuận lợi! | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. route = make_route()
2. Lặp:
   - In menu 1-5
   - Đọc choice
   - 1: in lộ trình
   - 2: đọc pos, name → insert_stop → in kết quả hoặc Lỗi
   - 3: đọc pos → remove_stop → in kết quả hoặc Lỗi
   - 4: menu phụ 1/2 → reverse_route hoặc rotate_route → in số lần đổi chỗ hoặc Lỗi
   - 5: in lời chào, thoát
   - Khác: in lựa chọn không hợp lệ
3. Kết thúc khi chọn 5

## 3. Số điểm phải dịch

Với n điểm:

| Thao tác | Vị trí 1 | Giữa (khoảng n/2) | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | n | khoảng n/2 | 0 | O(n) xấu nhất, O(1) tốt nhất |
| Xóa | n-1 | khoảng n/2 | 0 | O(n) xấu nhất, O(1) tốt nhất |

Chèn cuối / xóa cuối là O(1); chèn/xóa đầu là O(n).

## 4. Xoay bằng ba lần đảo

Ví dụ k = 3 trên [Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]:

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu [0..1] | [Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền] |
| Đảo đoạn sau [2..4] | [Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà] |
| Đảo cả list [0..4] | [Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành] |

Vì sao đúng: đảo đoạn trước k đưa các điểm 1..k-1 ra sau (nhưng ngược); đảo đoạn k..n đưa các điểm còn lại lên trước (cũng ngược); đảo toàn bộ khôi phục thứ tự đúng và ghép hai đoạn lại.

Số lần đổi chỗ: floor(n/2) (mỗi lần đảo đoạn tốn khoảng độ dài/2); tổng O(n).
Bộ nhớ phụ: O(1) (chỉ dùng vài biến chỉ số), tốt hơn cắt lát O(n).
