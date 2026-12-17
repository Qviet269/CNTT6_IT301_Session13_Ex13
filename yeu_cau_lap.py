"""Phát hiện yêu cầu đặt xe bị gửi lặp trên ứng dụng Xanh SM."""


def normalize(request):
    """Có sẵn. Yêu cầu chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return request.strip().upper()


def first_repeat_v1(requests):
    """Giải pháp 1 (vòng lặp lồng nhau): O(n^2) thời gian, O(1) bộ nhớ phụ.
    Trả về (vị trí lần đầu, vị trí lặp) đếm từ 1, hoặc None nếu không có lặp.
    """
    total = len(requests)
    for i in range(total):
        current = normalize(requests[i])
        for j in range(i):
            if normalize(requests[j]) == current:
                return (j + 1, i + 1)
    return None


def first_repeat_v2(requests):
    """Giải pháp 2 (bảng băm dict): O(n) thời gian trung bình, O(n) bộ nhớ phụ.
    Trả về (vị trí lần đầu, vị trí lặp) đếm từ 1, hoặc None nếu không có lặp.
    """
    seen = {}
    for index, request in enumerate(requests, start=1):
        normalized = normalize(request)
        if normalized in seen:
            return (seen[normalized], index)
        seen[normalized] = index
    return None


def repeat_message(requests):
    """Dòng thông báo cho nhóm hỗ trợ (sử dụng giải pháp 2 - O(n))."""
    result = first_repeat_v2(requests)
    if result is None:
        return f"Không có yêu cầu lặp trong {len(requests)} yêu cầu."
    first_pos, repeat_pos = result
    normalized = normalize(requests[repeat_pos - 1])
    return f"Yêu cầu thứ {repeat_pos} ({normalized}) lặp lại yêu cầu thứ {first_pos}."


if __name__ == "__main__":
    requests = ["KH001>NOIBAI", "KH002>HOANKIEM", "KH003>MYDINH", "kh002>hoankiem ", "KH001>NOIBAI"]
    print(first_repeat_v1(requests), first_repeat_v2(requests))
    print(repeat_message(requests))
    print(repeat_message(["KH001>NOIBAI", "KH001>MYDINH", "KH002>NOIBAI"]))
    print(repeat_message([]))
    big = ["KH%06d>Q1" % i for i in range(200000)] + ["kh000123>q1"]
    print(repeat_message(big))