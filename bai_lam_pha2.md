# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên: Mai Trọng Doanh **
- **Lớp: CNTT4**
- **Link repository:[github.com/synnd/HN-K25-CNTT4_CTDL_GT_H01.git](https://github.com/synnd/HN-K25-CNTT4_CTDL_GT_H01.git)**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):CHAT GPT**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng: [chatgpt.com/share/6b2b7e1c-646c-83e8-b838-6551964703a4](https://chatgpt.com/share/6b2b7e1c-646c-83e8-b838-6551964703a4)**

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [X] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
PS D:\MaiTrongDoanh_DSA_Hackathon\starter-kit\phonedoc> python -m pytest -q test_roi_hang.py
..                                                                                                                                                                        [100%]
=============================================================================== warnings summary ===============================================================================
C:\Users\maido\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\anyio\pytest_plugin.py:14
  C:\Users\maido\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
2 passed, 1 warning in 0.07s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
PS D:\MaiTrongDoanh_DSA_Hackathon\starter-kit\phonedoc> python -u "d:\MaiTrongDoanh_DSA_Hackathon\starter-kit\phonedoc\kiem_chung.py"
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
PS D:\MaiTrongDoanh_DSA_Hackathon\starter-kit\phonedoc>
```

| Trường hợp                                          | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai                                              |
| ------------------------------------------------------ | --------------------------- | --------------------------------------------------------------- |
| TH1. Hàng rỗng                                       | Đúng                      | Không có node để xóa, trả về false, hàng giữ nguyên  |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng       | Đúng                      | cập nhật head = None, tail= None , _size = 0                  |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới | Đúng                      | cập nhật tail = prev, sau đó enqueue( ) hoạt động đúng |
| TH4. Mã bảo hành không có trong hàng             | Đúng                      | Duyệt hết hàng , trả về False không thay đổi dữ liệu  |

### b) Độ phức tạp của roi_hang

| Bước                                                              | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                           |
| ------------------------------------------------------------------- | ---------------------------- | -------------------------------------------------------------------------------------------- |
| Tìm node có giá trị value                                       | O(n)                         | có thể duyệt tòan bộ n node mới tìm thấy hoặc xác định không tồn tại          |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                         | Chỉ cần thay đổi một số liên kết next các cập nhât head , tail , _size nếu cần |


Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?


Không giảm, độ phức tạp vẫn là \(O(n)\) vì vẫn phải duyệt danh sách để tìm node có giá trị cần xóa. Danh sách liên kết đôi chỉ giúp thao tác gỡ node nhanh hơn khi đã biết vị trí node, nhưng bước tìm kiếm vẫn là \(O(n)\).

**Kết luận:** `roi_hang()` có độ phức tạp thời gian \(O(n)\), bộ nhớ phụ \(O(1)\). Cả 4 trường hợp biên đều đáp ứng đúng yêu cầu Mục 4.6.
