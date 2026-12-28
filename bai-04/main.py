"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def _handle_view(passengers):
    """Chức năng 1: hiển thị thứ tự lên máy bay trên bản chép."""
    ordered = boarding_order(passengers)
    if not ordered:
        print("Không còn khách chờ")
        return
    for idx, (ticket, group, seat) in enumerate(ordered, start=1):
        print(f"{idx}. {ticket} | {group} | ghế {seat}")


def _handle_check_in(passengers):
    """Chức năng 2: check-in hành khách mới."""
    ticket = input("Mã vé: ")
    group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
    seat = input("Ghế: ")
    normalized_ticket = check_in(passengers, ticket, group, seat)
    print(f"Đã check-in {normalized_ticket}")


def _handle_board(passengers):
    """Chức năng 3: mời k khách đầu lên máy bay."""
    k_text = input("Số khách mời: ")
    tickets = board(passengers, k_text)
    print("Mời lên máy bay: " + ", ".join(tickets))


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            _handle_view(passengers)
        elif choice == "2":
            try:
                _handle_check_in(passengers)
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                _handle_board(passengers)
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()