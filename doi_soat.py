"""Đối soát cuối ngày giữa nhật ký chuyến đi và nhật ký thanh toán của Xanh SM."""


def normalize(code):
    """Có sẵn. Mã chuyến chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return code.strip().upper()


def reconcile(trips, payments):
    """Trả dict ba danh sách: "chua_thanh_toan", "khong_co_chuyen", "thanh_toan_trung"."""
    trip_codes = set()
    trip_order = []
    for code in trips:
        normalized_code = normalize(code)
        if normalized_code not in trip_codes:
            trip_codes.add(normalized_code)
            trip_order.append(normalized_code)

    payment_counts = {}
    payment_order = []
    for code, amount in payments:
        normalized_code = normalize(code)
        if normalized_code not in payment_counts:
            payment_counts[normalized_code] = 1
            payment_order.append(normalized_code)
        else:
            payment_counts[normalized_code] += 1

    # Set và dict cho phép kiểm tra sự tồn tại trung bình O(1), còn list giữ thứ tự báo cáo.
    unpaid_trips = []
    for code in trip_order:
        if code not in payment_counts:
            unpaid_trips.append(code)

    payments_without_trips = []
    duplicate_payments = []
    for code in payment_order:
        if code not in trip_codes:
            payments_without_trips.append(code)
        if payment_counts[code] >= 2:
            duplicate_payments.append(code)

    return {
        "chua_thanh_toan": unpaid_trips,
        "khong_co_chuyen": payments_without_trips,
        "thanh_toan_trung": duplicate_payments,
    }


def report(result):
    """Các dòng báo cáo đối soát (list chuỗi)."""
    unpaid_trips = result["chua_thanh_toan"]
    payments_without_trips = result["khong_co_chuyen"]
    duplicate_payments = result["thanh_toan_trung"]

    unpaid_text = ", ".join(unpaid_trips) if unpaid_trips else "không có"
    no_trip_text = ", ".join(payments_without_trips) if payments_without_trips else "không có"
    duplicate_text = ", ".join(duplicate_payments) if duplicate_payments else "không có"

    return [
        f"Chưa thanh toán ({len(unpaid_trips)}): {unpaid_text}",
        f"Thanh toán không có chuyến ({len(payments_without_trips)}): {no_trip_text}",
        f"Thanh toán trùng ({len(duplicate_payments)}): {duplicate_text}",
    ]


if __name__ == "__main__":
    trips = ["CX0001", "CX0002", "cx0003 ", "CX0004", "CX0002", "CX0005"]
    payments = [("CX0001", 125000), ("CX0003", 48000), ("CX0009", 61000), ("cx0001", 125000),
                ("CX0005", 230000), ("CX0001", 125000), ("CX0009", 61000)]
    for line in report(reconcile(trips, payments)):
        print(line)
    big_trips = ["CX%06d" % i for i in range(200000)]
    big_payments = [("CX%06d" % i, 50000) for i in range(1000, 201000)]
    big = reconcile(big_trips, big_payments)
    print("Ngày lớn:", len(big["chua_thanh_toan"]), len(big["khong_co_chuyen"]), len(big["thanh_toan_trung"]))
