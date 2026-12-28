"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""
import re

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]
_TICKET_PATTERN = re.compile(r"^VJ(\d{4})$")
_SEAT_PATTERN = re.compile(r"^(\d{1,2})([A-Fa-f])$")


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    cleaned = str(text).strip().upper()
    match = _SEAT_PATTERN.match(cleaned)
    if not match:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    row = int(match.group(1))
    col = match.group(2)
    if row < 1 or row > 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    return row, col


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    cleaned = str(name).strip().casefold()
    for idx, group_name in enumerate(GROUPS):
        if group_name.casefold() == cleaned:
            return idx
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def _normalize_group(name):
    """Trả về tên nhóm chuẩn theo GROUPS."""
    return GROUPS[group_rank(name)]


def _normalize_ticket(text):
    """Chuẩn hóa và kiểm tra mã vé dạng VJ + 4 chữ số."""
    cleaned = str(text).strip().upper()
    if not _TICKET_PATTERN.match(cleaned):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    return cleaned


def _sort_key(passenger):
    """Khóa xếp hạng: nhóm tăng dần, hàng giảm dần (-row), chữ ghế tăng dần."""
    _, group_name, seat_text = passenger
    row, col = parse_seat(seat_text)
    # Dùng -row để hàng lớn (cuối máy bay) đứng trước hàng nhỏ trong cùng nhóm
    return (group_rank(group_name), -row, col)


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    normalized_ticket = _normalize_ticket(ticket)
    normalized_group = _normalize_group(group)
    row, col = parse_seat(seat)
    normalized_seat = f"{row}{col}"

    for existing_ticket, _, existing_seat in passengers:
        if existing_ticket == normalized_ticket:
            raise ValueError(f"Hành khách đã check-in: {normalized_ticket}")
        if existing_seat == normalized_seat:
            raise ValueError(f"Ghế {normalized_seat} đã có người")

    passengers.append([normalized_ticket, normalized_group, normalized_seat])
    return normalized_ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    ordered = [row[:] for row in passengers]

    for i in range(1, len(ordered)):
        current = ordered[i]
        current_key = _sort_key(current)
        j = i - 1
        while j >= 0 and _sort_key(ordered[j]) > current_key:
            ordered[j + 1] = ordered[j]
            j -= 1
        ordered[j + 1] = current

    return ordered


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    total = len(passengers)
    raw = str(k_text).strip()
    if not raw.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {total}")

    k = int(raw)
    if k < 1 or k > total:
        raise ValueError(f"Số khách phải từ 1 đến {total}")

    ordered = boarding_order(passengers)
    invited = ordered[:k]
    invited_tickets = [row[0] for row in invited]
    invited_set = set(invited_tickets)

    remaining = [row for row in passengers if row[0] not in invited_set]
    passengers[:] = remaining
    return invited_tickets