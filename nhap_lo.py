"""Nhập lô mã đơn giao hàng của Ahamove: phát hiện mã lặp bằng bảng băm, duyệt lô một lượt."""


def make_stock():
    """Có sẵn. Các mã đơn đã có trong hệ thống (list theo thứ tự nhập)."""
    return ["AH000101", "AH000102", "AH000105", "AH000109", "AH000112"]


def normalize(text):
    """Có sẵn. Chuẩn hóa mã đơn: bỏ khoảng trắng, viết hoa; mã đúng có dạng AH và 6 chữ số, sai thì báo lỗi."""
    code = text.strip().upper()
    if len(code) != 8 or code[:2] != "AH" or not code[2:].isdigit():
        raise ValueError("Mã đơn không hợp lệ: " + text.strip())
    return code


def parse_batch(text):
    """Tách chuỗi mã, chuẩn hóa, giữ thứ tự và giữ cả mã lặp. Không có mã nào thì báo lỗi."""
    codes = []

    for item in text.split(","):
        if item.strip():
            codes.append(normalize(item))

    if not codes:
        raise ValueError("Lô không có mã nào")

    return codes


def first_duplicate(codes):
    """Trả vị trí lần đầu và vị trí lặp đầu tiên; không lặp trả None. Duyệt một lượt."""
    first_positions = {}

    for index, code in enumerate(codes, start=1):
        if code in first_positions:
            return first_positions[code], index
        first_positions[code] = index

    return None


def import_batch(stock, known, codes):
    """Thêm mã chưa có vào stock và known; trả số mã thêm và danh sách mã bị bỏ."""
    added = 0
    skipped = []

    for code in codes:
        if code in known:
            skipped.append(code)
        else:
            stock.append(code)
            known.add(code)
            added += 1

    return added, skipped


def position_of(positions, text):
    """Tra vị trí mã đã chuẩn hóa bằng từ điển hoặc trả None."""
    code = normalize(text)
    return positions.get(code)
