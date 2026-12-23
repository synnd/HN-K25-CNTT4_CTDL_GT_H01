# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên: Mai trọng Doanh**
- **Lớp: CNTT4**
- Link repository: [github.com/synnd/HN-K25-CNTT4_CTDL_GT_H01.git](https://github.com/synnd/HN-K25-CNTT4_CTDL_GT_H01.git)
- **Hệ điều hành (Windows/macOS):Windown 11**
- **Phiên bản Python (gõ `python --version`):3.1.14**

## 4.1. Phân tích độ phức tạp

| Hàm      | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                             |
| --------- | --------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| tim_may   | O(n)                                    | trường hợp xấu nhất thì mã bảo hành ở cuối danh sách                                               |
| loc_trung | O(n^2)                                  | ta phải duyệt hết danh sách để kiểm tra mã, mỗi phần tử cần kiểm tra not in danh sách tới cuối |
| goi_het   | O(n)                                    | vì mỗi lần duyệt xóa 1 phần tử nên ta pk duyệt hết vòng  lặp while với n phần tử               |

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X] enqueue
- [X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [X] huy_bao_hanh
- [X] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [X] hoan_tac đẩy thao tác vào _lam_lai
- [X] lam_lai
- [X] dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
Mã : PDDP làm hàm lỗi
```

### b) Tên lỗi Python báo

```text
Traceback (most recent call last):
  File "d:\MaiTrongDoanh_DSA_Hackathon\starter-kit\phonedoc\de_quy.py", line 23, in <module>
    print(la_doi_xung("PDDP") )
          ~~~~~~~~~~~^^^^^^^^
  File "d:\MaiTrongDoanh_DSA_Hackathon\starter-kit\phonedoc\de_quy.py", line 21, in la_doi_xung
    return la_doi_xung(ma[1:-1])
  File "d:\MaiTrongDoanh_DSA_Hackathon\starter-kit\phonedoc\de_quy.py", line 21, in la_doi_xung
    return la_doi_xung(ma[1:-1])
  File "d:\MaiTrongDoanh_DSA_Hackathon\starter-kit\phonedoc\de_quy.py", line 19, in la_doi_xung
    if ma[0] != ma[-1]:
       ~~^^^
IndexError: string index out of range
```

### b) Nguyên nhân

Lỗi với các mã chẵn, khi so sánh từ 2 đầu đổ về giữa , khi đã so sánh hết các phần tử ,  danh sách trả về [] mà trường cơ sở lại kiểm tra len(ds_phi) ==1 nên list rỗng vẫn qua được trường cơ sở và chạy tới dòng kiểm tra đối xứng , khi đó dẫn đến lỗi IndexError .
