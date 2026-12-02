"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table



"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank."""

from tiet_kiem import (
    money,
    parse_money,
    parse_rate,
    balance_after,
    months_to_reach,
    yearly_table
)


def show_menu():
    """In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc số nguyên trong khoảng cho phép."""

    text = input(prompt).strip()

    if not text.isdigit():
        raise ValueError(message)

    value = int(text)

    if not low <= value <= high:
        raise ValueError(message)

    return value


def main():
    """Vòng lặp menu chính."""

    principal = None
    rate_bp = None

    while True:
        show_menu()

        try:
            choice = read_count(
                "Chọn chức năng (1-5): ",
                1, 5,
                "Chức năng phải là số nguyên từ 1 đến 5"
            )

            # Chức năng 1: Nhập tiền gửi và lãi suất
            if choice == 1:
                amount = parse_money(input("Tiền gửi (đồng): "))
                rate = parse_rate(input("Lãi suất (%/năm): "))

                # Chỉ lưu khi cả hai dữ liệu đều hợp lệ
                principal = amount
                rate_bp = rate

                print(
                    f"Đã lưu: gửi {money(principal)}, "
                    f"lãi {rate_bp / 100:.2f}%/năm."
                )

            # Chức năng 5: Thoát
            elif choice == 5:
                print("Đã thoát chương trình.")
                break

            # Kiểm tra dữ liệu trước khi thực hiện chức năng 2-4
            elif principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")

            # Chức năng 2: Số dư sau n tháng
            elif choice == 2:
                months = read_count(
                    "Số tháng: ",
                    1, 600,
                    "Số tháng phải từ 1 đến 600"
                )

                result = balance_after(principal, rate_bp, months)

                print(f"Sau {months} tháng: {money(result)}")

            # Chức năng 3: Số tháng để đạt mục tiêu
            elif choice == 3:
                target = read_count(
                    "Số tiền mục tiêu (đồng): ",
                    1, 10_000_000_000,
                    "Số tiền mục tiêu phải là số nguyên từ 1 đến 10.000.000.000"
                )

                months = months_to_reach(
                    principal, rate_bp, target
                )

                print(f"Cần {months} tháng để đạt {money(target)}.")

            # Chức năng 4: Bảng số dư cuối mỗi năm
            elif choice == 4:
                years = read_count(
                    "Số năm: ",
                    1, 50,
                    "Số năm phải từ 1 đến 50"
                )

                results = yearly_table(principal, rate_bp, years)

                # In từng năm
                def display_years(data, index=1):
                    if index > len(data):
                        return

                    print(f"Năm {index}: {money(data[index - 1])}")

                    display_years(data, index + 1)

                display_years(results)

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
