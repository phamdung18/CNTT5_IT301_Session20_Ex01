import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from bang_ke import add_parcel, make_offices, merge_all, parcels_in_range


def run_checks():
    offices = make_offices()
    manifest, comparisons = merge_all(offices)
    assert len(manifest) == 8 and comparisons == 11
    assert [code for _, code in manifest[:2]] == ["VP1001", "VP1002"]

    before = [list(office["parcels"]) for office in offices]
    merge_all(offices)
    assert before == [office["parcels"] for office in offices]

    assert add_parcel(offices, 2, "vp1010", "11:30")[0]
    assert add_parcel(offices, 0, "bad", "99:99")[1] == "Bưu cục phải từ 1 đến 3"
    assert add_parcel(offices, 1, "VP1001", "12:00")[1] == "Mã bưu phẩm đã có: VP1001"
    assert add_parcel(offices, 3, "VP1011", "11:00")[1].startswith("Giờ nhận không được")
    assert parcels_in_range(manifest, "07:10", "07:10")[:2] == [
        ("07:10", "VP1001"),
        ("07:10", "VP1002"),
    ]
    print("4 mục kiểm tra đều đạt")


if __name__ == "__main__":
    run_checks()
