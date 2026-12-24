"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [
        ["S1", "Mắt Biếc 2", "19:30", 42],
        ["S2", "Lật Mặt 8", "09:15", 120],
        ["S3", "Mắt Biếc 2", "14:00", 5],
        ["S4", "Hoạt hình Tí Hon", "10:45", 0],
        ["S5", "Lật Mặt 8", "21:50", 42],
    ]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    err_msg = "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
    cleaned = str(text).strip()
    if len(cleaned) != 5 or cleaned[2] != ":":
        raise ValueError(err_msg)
    hour_str, minute_str = cleaned[:2], cleaned[3:]
    if not (hour_str.isdigit() and minute_str.isdigit()):
        raise ValueError(err_msg)
    hour, minute = int(hour_str), int(minute_str)
    if not (8 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError(err_msg)
    return cleaned


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    target = str(code).strip().upper()
    for show in shows:
        if show[0].upper() == target:
            return show
    raise ValueError(f"Không có suất {target}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    show_code = str(code).strip().upper()
    if not show_code or any(s[0].upper() == show_code for s in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {show_code}")

    film_name = str(film).strip()
    if not film_name:
        raise ValueError("Tên phim không được để trống")

    show_time = check_time(time_text)

    seats_str = str(seats_text).strip()
    if not seats_str.isdigit():
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    seats = int(seats_str)
    if not (0 <= seats <= 200):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([show_code, film_name, show_time, seats])
    return show_code


def _comes_before(show_a, show_b, mode):
    """Trả True nếu show_a phải đứng trước show_b theo mode."""
    if mode == "gio":
        key_a = (show_a[2], show_a[0].upper())
        key_b = (show_b[2], show_b[0].upper())
        return key_a < key_b
    elif mode == "ghe":
        key_a = (-show_a[3], show_a[0].upper())
        key_b = (-show_b[3], show_b[0].upper())
        return key_a < key_b
    else:
        raise ValueError("Chế độ xếp không hợp lệ")


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode 'gio': giờ tăng dần, 'ghe': ghế trống giảm dần; cùng khóa theo mã."""
    copied = [row[:] for row in shows]
    n = len(copied)
    if n == 0:
        return [], 0

    passes = 0
    for i in range(n):
        swapped = False
        passes += 1
        for j in range(0, n - 1 - i):
            if _comes_before(copied[j + 1], copied[j], mode):
                copied[j], copied[j + 1] = copied[j + 1], copied