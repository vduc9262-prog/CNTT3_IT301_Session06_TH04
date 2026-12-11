"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError. Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    name = check_name(name)
    n = len(route)
    if pos < 1 or pos > n + 1:
        raise ValueError("Vị trí phải từ 1 đến " + str(n + 1))
    # Them o trong o cuoi
    route.append(None)
    # Dich tu cuoi ve vi tri chen (chi so 0-based = pos-1)
    idx = pos - 1
    moves = 0
    for j in range(n, idx, -1):
        route[j] = route[j - 1]
        moves += 1
    route[idx] = name
    return moves


def remove_stop(route, pos):
    """Xoa diem dung o vi tri pos (1 den len(route)), tra ve (ten diem da xoa, so diem phai dich sang trai).
    Lo trinh rong hoac vi tri sai bao ValueError. Dich roi bo o cuoi bang pop()."""
    n = len(route)
    if pos < 1 or pos > n:
        raise ValueError("Vị trí phải từ 1 đến " + str(n))
    idx = pos - 1
    removed = route[idx]
    moves = 0
    for j in range(idx, n - 1):
        route[j] = route[j + 1]
        moves += 1
    route.pop()  # bo o cuoi
    return (removed, moves)


def reverse_range(route, i, j):
    """Dao nguoc doan route[i..j] (chi so tinh tu 0, gom ca hai dau) tai cho bang hai chi so; tra ve so lan doi cho."""
    swaps = 0
    while i < j:
        route[i], route[j] = route[j], route[i]
        swaps += 1
        i += 1
        j -= 1
    return swaps


def reverse_route(route):
    """Dao nguoc ca lo trinh tai cho, tra ve so lan doi cho."""
    if not route:
        return 0
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lo trinh de bat dau tu diem dung thu k (1 den len(route)).
    Tai cho: dao doan dau, dao doan sau, roi dao ca list. Tra ve so lan doi cho.
    Vi tri sai bao ValueError."""
    n = len(route)
    if n == 0:
        return 0
    if k < 1 or k > n:
        raise ValueError("Vị trí phải từ 1 đến " + str(n))
    if k == 1:
        return 0
    # k-1 la so diem dua xuong cuoi (chi so 0-based: dao [0..k-2], [k-1..n-1], roi toan bo)
    swaps = 0
    swaps += reverse_range(route, 0, k - 2)
    swaps += reverse_range(route, k - 1, n - 1)
    swaps += reverse_range(route, 0, n - 1)
    return swaps
