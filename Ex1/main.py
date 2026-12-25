import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from bang_ke import (
    add_parcel,
    check_time,
    make_offices,
    merge_all,
    parcels_in_range,
)


def print_menu():
    print("===== VIETTEL POST - BẢNG KÊ BƯU PHẨM =====")
    print("1. Xem các bưu cục")
    print("2. Nhận bưu phẩm")
    print("3. Xem bảng kê chung")
    print("4. Xem bưu phẩm trong khung giờ")
    print("5. Thoát")


def show_offices(offices):
    for number, office in enumerate(offices, 1):
        print(f"{number}. {office['name']}: {len(office['parcels'])} bưu phẩm")


def receive_parcel(offices):
    try:
        office_number = int(input("Bưu cục số: "))
    except ValueError:
        office_number = 0
    code = input("Mã bưu phẩm: ")
    time_text = input("Giờ nhận (HH:MM): ")
    success, message = add_parcel(offices, office_number, code, time_text)
    print(message if success else f"Lỗi: {message}")


def show_manifest(offices):
    manifest, comparisons = merge_all(offices)
    for time_text, code in manifest:
        print(f"{time_text} {code}")
    print(f"Tổng {len(manifest)} bưu phẩm, {comparisons} phép so sánh")


def show_time_range(offices):
    start_time = input("Giờ bắt đầu (HH:MM): ")
    end_time = input("Giờ kết thúc (HH:MM): ")
    if not check_time(start_time):
        print("Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
        return
    if not check_time(end_time):
        print("Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
        return
    if start_time > end_time:
        print("Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc")
        return

    manifest, _ = merge_all(offices)
    selected = parcels_in_range(manifest, start_time, end_time)
    if not selected:
        print("Không có bưu phẩm trong khung giờ này")
    else:
        for time_text, code in selected:
            print(f"{time_text} {code}")


def main():
    offices = make_offices()
    print_menu()
    while True:
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_offices(offices)
        elif choice == "2":
            receive_parcel(offices)
        elif choice == "3":
            show_manifest(offices)
        elif choice == "4":
            show_time_range(offices)
        elif choice == "5":
            break
        else:
            print("Lỗi: Chức năng phải từ 1 đến 5")
        print("\n[menu chính]")
        print_menu()


if __name__ == "__main__":
    main()
