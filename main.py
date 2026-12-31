"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""
from nhap_lo import make_stock, parse_batch, first_duplicate, import_batch, position_of


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Vòng lặp menu; duy trì stock, known và positions đồng bộ."""
    stock = make_stock()
    known = set(stock)

    positions = {}
    for index, code in enumerate(stock, start=1):
        positions[code] = index

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for index, code in enumerate(stock, start=1):
                print(f"{index}. {code}")
            print(f"Có {len(stock)} mã")

        elif choice == "2":
            try:
                text = input("Các mã (cách nhau bởi dấu phẩy): ")
                codes = parse_batch(text)
                duplicate = first_duplicate(codes)

                if duplicate is None:
                    print(f"Lô {len(codes)} mã: không có mã lặp")
                else:
                    first_index, duplicate_index = duplicate
                    duplicate_code = codes[duplicate_index - 1]
                    print(
                        f"Lô {len(codes)} mã: mã thứ {duplicate_index} "
                        f"lặp lại mã thứ {first_index} ({duplicate_code})"
                    )
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                text = input("Các mã (cách nhau bởi dấu phẩy): ")
                codes = parse_batch(text)

                # Ghi nhận vị trí trước khi nhập để không phải tìm lại trong stock.
                old_length = len(stock)
                added, skipped = import_batch(stock, known, codes)

                for index in range(old_length, len(stock)):
                    positions[stock[index]] = index + 1

                print(f"Đã nhập {added} mã, bỏ {len(skipped)} mã trùng")
                if skipped:
                    print("Mã bị bỏ: " + ", ".join(skipped))
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            try:
                text = input("Mã cần tra: ")
                code = text.strip().upper()
                position = position_of(positions, text)

                if position is None:
                    print(f"Chưa có mã {code}")
                else:
                    print(f"Mã {code} ở vị trí {position}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print(f"Hệ thống có {len(stock)} mã. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
