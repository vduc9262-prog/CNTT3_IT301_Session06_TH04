"""Chuong trinh menu dong lenh lo trinh tai xe Ahamove. Chay: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Co san. In menu chinh."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Doc vi tri la so nguyen; khong phai so nguyen bao ValueError."""
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def show_route(route):
    """In lo trinh dang 1. A -> 2. B -> ..."""
    if not route:
        print("(Lộ trình trống)")
        return
    parts = []
    for i, name in enumerate(route):
        parts.append(str(i + 1) + ". " + name)
    print(" -> ".join(parts))


def main():
    """Vong lap menu: doc lua chon 1-5; loi du lieu in Loi: <thong bao>."""
    route = make_route()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_route(route)
        elif choice == "2":
            try:
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                moves = insert_stop(route, pos, name)
                print("Đã chèn vào vị trí " + str(pos) + " (dịch " + str(moves) + " điểm).")
            except ValueError as e:
                print("Lỗi: " + str(e))
        elif choice == "3":
            try:
                pos = read_pos("Vị trí xóa: ")
                name, moves = remove_stop(route, pos)
                print("Đã xóa " + name + " (dịch " + str(moves) + " điểm).")
            except ValueError as e:
                print("Lỗi: " + str(e))
        elif choice == "4":
            print("1. Đảo ngược lộ trình")
            print("2. Bắt đầu từ điểm thứ k")
            sub = input("Chọn (1-2): ").strip()
            try:
                if sub == "1":
                    swaps = reverse_route(route)
                    print("Đã đảo ngược (" + str(swaps) + " lần đổi chỗ).")
                elif sub == "2":
                    k = read_pos("Bắt đầu từ điểm thứ: ")
                    swaps = rotate_route(route, k)
                    print("Đã xoay (" + str(swaps) + " lần đổi chỗ).")
                else:
                    print("Lựa chọn không hợp lệ.")
            except ValueError as e:
                print("Lỗi: " + str(e))
        elif choice == "5":
            print("Chúc tài xế giao hàng thuận lợi!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
