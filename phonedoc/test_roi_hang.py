"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    queue = LinkedQueue()

    # Thêm 3 máy
    queue.enqueue("BH01")
    queue.enqueue("BH02")
    queue.enqueue("BH03")

    # Máy cuối hàng rời hàng
    assert queue.roi_hang("BH03") is True

    # Thêm máy mới
    queue.enqueue("BH04")

    # Kiểm tra thứ tự các máy còn lại
    assert queue.to_list() == ["BH01", "BH02", "BH04"]


def test_roi_may_dau_hang():
    queue = LinkedQueue()

    # Thêm 2 máy
    queue.enqueue("BH01")
    queue.enqueue("BH02")

    # Máy đầu hàng rời hàng
    assert queue.roi_hang("BH01") is True

    # Kiểm tra máy tiếp theo được lấy ra
    assert queue.dequeue() == "BH02"

    # Kiểm tra hàng đã rỗng
    assert queue.is_empty() is True