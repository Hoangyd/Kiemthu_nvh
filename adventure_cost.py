def tinh_chiphi(age, h):
    # kiểm tra kiểu dữ liệu
    if not isinstance(age, int) or not isinstance(h, int):
        return "Dữ liệu nhập vào phải là số nguyên"

    # kiểm tra hợp lệ
    if age < 13 or age > 30 or h <= 0 or h > 8:
        return "Không hợp lệ"

    # nhóm 13 <= age < 18
    if 13 <= age < 18:
        if 0 < h < 4:
            return h * 50000
        elif 4 <= h <= 8:
            return (h - 4) * 25000 + 200000
        else:
            return "Không hợp lệ"

    # nhóm 18 <= age <= 30
    if 18 <= age <= 30:
        if 0 < h < 4:
            return h * 100000
        elif 4 <= h <= 8:
            return (h - 4) * 50000 + 400000
        else:
            return "Không hợp lệ"

    return "Không hợp lệ"
