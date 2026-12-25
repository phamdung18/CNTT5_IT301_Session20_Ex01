import re


def make_offices():
    """Tạo dữ liệu mẫu của ba bưu cục."""
    return [
        {
            "name": "Cầu Giấy",
            "parcels": [
                ("07:10", "VP1001"),
                ("08:00", "VP1003"),
                ("10:00", "VP1004"),
            ],
        },
        {
            "name": "Hà Đông",
            "parcels": [
                ("07:10", "VP1002"),
                ("09:30", "VP1009"),
            ],
        },
        {
            "name": "Long Biên",
            "parcels": [
                ("08:15", "VP1005"),
                ("09:00", "VP1006"),
                ("11:30", "VP1008"),
            ],
        },
    ]


def check_time(time_text):
    """Kiểm tra giờ có dạng HH:MM và nằm trong khoảng 06:00–21:00."""
    if not isinstance(time_text, str) or not re.fullmatch(r"\d{2}:\d{2}", time_text):
        return False
    hour, minute = map(int, time_text.split(":"))
    return 6 <= hour <= 21 and 0 <= minute <= 59


def check_code(code):
    """Kiểm tra mã bưu phẩm VP và bốn chữ số, không phân biệt hoa thường."""
    return isinstance(code, str) and re.fullmatch(r"VP\d{4}", code, re.IGNORECASE) is not None


def merge_two(first, second):
    """Trộn hai list đã xếp; phần tử bên `first` được ưu tiên khi cùng giờ."""
    merged = []
    comparisons = 0
    i = 0
    j = 0

    while i < len(first) and j < len(second):
        comparisons += 1
        # <= giữ thứ tự bưu cục đứng trước trong danh sách khi cùng giờ.
        if first[i][0] <= second[j][0]:
            merged.append(first[i])
            i += 1
        else:
            merged.append(second[j])
            j += 1

    merged.extend(first[i:])
    merged.extend(second[j:])
    return merged, comparisons


def merge_all(offices):
    """Trộn lần lượt các bưu cục, trả bảng kê mới và tổng so sánh."""
    if not offices:
        return [], 0

    result = list(offices[0]["parcels"])
    total_comparisons = 0
    for office in offices[1:]:
        result, comparisons = merge_two(result, office["parcels"])
        total_comparisons += comparisons
    return result, total_comparisons


def all_codes(offices):
    """Trả các mã hiện có, dùng để kiểm tra trùng."""
    return {code.upper() for office in offices for _, code in office["parcels"]}


def add_parcel(offices, office_number, code, time_text):
    """Thêm bưu phẩm; trả (thành công, thông báo)."""
    office_count = len(offices)
    if not isinstance(office_number, int) or not 1 <= office_number <= office_count:
        return False, f"Bưu cục phải từ 1 đến {office_count}"

    code = code.upper() if isinstance(code, str) else code
    if not check_code(code):
        return False, "Mã bưu phẩm phải có dạng VP và 4 chữ số"
    if code in all_codes(offices):
        return False, f"Mã bưu phẩm đã có: {code}"
    if not check_time(time_text):
        return False, "Giờ phải có dạng HH:MM từ 06:00 đến 21:00"

    parcels = offices[office_number - 1]["parcels"]
    if parcels and time_text < parcels[-1][0]:
        return False, (
            "Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục "
            f"({parcels[-1][0]})"
        )
    parcels.append((time_text, code))
    return True, f"Đã nhận {code} tại bưu cục {offices[office_number - 1]['name']}"


def parcels_in_range(manifest, start_time, end_time):
    """Lọc bảng kê, tính cả hai đầu mốc thời gian."""
    return [item for item in manifest if start_time <= item[0] <= end_time]
