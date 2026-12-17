# Phân tích và thiết kế: yêu cầu đặt xe lặp

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `first_repeat_v1(requests)` | `requests`: `list[str]` (danh sách chuỗi `"mã khách>điểm đến"`). | `tuple[int, int]` dạng `(first_pos, repeat_pos)` (đếm từ 1) của yêu cầu lặp sớm nhất theo `repeat_pos`. Không sửa `requests`. | - **Bẫy 1 (Không lặp):** `None`.<br>- **Bẫy 2 (Rỗng / 1 phần tử):** `None`.<br>- **Bẫy 3 (Sớm nhất theo vị trí lặp):** `["A", "B", "B", "A"]` trả `(2, 3)`.<br>- **Bẫy 4 (Viết khác kiểu):** Chuẩn hóa bằng `normalize()` trước khi so sánh.<br>- **Bẫy 5 (200.000 yêu cầu):** Đúng nhưng chạy chậm $O(n^2)$. |
| `first_repeat_v2(requests)` | `requests`: `list[str]` (danh sách chuỗi `"mã khách>điểm đến"`). | `tuple[int, int]` dạng `(first_pos, repeat_pos)` (đếm từ 1) của yêu cầu lặp sớm nhất theo `repeat_pos`. Không sửa `requests`. | Giống hệt `first_repeat_v1`, riêng **Bẫy 5 (200.000 yêu cầu)** hoàn tất trong dưới 1 giây nhờ độ phức tạp $O(n)$. |
| `repeat_message(requests)` | `requests`: `list[str]`. | Chuỗi `"Yêu cầu thứ {repeat_pos} ({norm_req}) lặp lại yêu cầu thứ {first_pos}."` | - **Bẫy 1, 2 (Không lặp / rỗng / 1 phần tử):** `"Không có yêu cầu lặp trong {len(requests)} yêu cầu."`<br>- **Bẫy 4 (Viết khác kiểu):** `{norm_req}` in dạng đã qua `normalize()`.<br>- **Bẫy 5 (200.000 yêu cầu):** Dùng `first_repeat_v2`, trả lời trong dưới 1 giây. |

## 2. Giải pháp 1: Hai vòng lặp lồng nhau (Brute-force)

**Ý tưởng:**
Duyệt từng yêu cầu `requests[i]` từ trái sang phải (chỉ số `i` từ `0` đến `n - 1`). Với mỗi `i`, duyệt lại tất cả các yêu cầu đứng trước nó (`j` từ `0` đến `i - 1`). Ngay khi gặp `normalize(requests[j]) == normalize(requests[i])`, trả về `(j + 1, i + 1)`.

**Minh họa trên ví dụ ở mục 1:**
`requests = ["KH001>NOIBAI", "KH002>HOANKIEM", "KH003>MYDINH", "kh002>hoankiem ", "KH001>NOIBAI"]`
- `i = 0` (`KH001>NOIBAI`): Không có `j < 0`.
- `i = 1` (`KH002>HOANKIEM`): So với `j = 0` (`KH001>NOIBAI`) -> khác.
- `i = 2` (`KH003>MYDINH`): So với `j = 0, 1` -> đều khác.
- `i = 3` (`kh002>hoankiem ` -> chuẩn hóa `KH002>HOANKIEM`): So với `j = 0` (khác), so với `j = 1` (`KH002>HOANKIEM`) -> **trùng**. Trả về `(2, 4)`.

**Mã giả:**
```text
FUNCTION first_repeat_v1(requests):
    n = length(requests)
    FOR i FROM 0 TO n - 1:
        current = normalize(requests[i])
        FOR j FROM 0 TO i - 1:
            IF normalize(requests[j]) == current:
                RETURN (j + 1, i + 1)
    RETURN None