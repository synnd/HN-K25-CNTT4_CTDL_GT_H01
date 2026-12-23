"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng máy chờ kiểm tra của cửa hàng PhoneDoc.

Máy đến trước được kiểm tra trước. Mỗi phần tử trong hàng là mã bảo hành (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (máy sắp được kiểm tra)
        self.tail = None    # node cuối hàng (máy vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        # HOAN_THIEN
        new_node = Node(value)
        if self.is_empty():
            self.head= self.tail = new_node
        else :
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1    
            
        

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        # HOAN_THIEN
        value = self.peek()
        self.head = self.head.next
        
        if self.head is None:
            self.tail = None
        
        self._size -=1
        return value
        

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        # HOAN_THIEN
        return self._size

    def roi_hang(self, value):
        """Bỏ node đầu tiên có giá trị value."""
        prev = None
        current = self.head

        while current is not None:
            if current.value == value:
                # Trường hợp 1: Node cần xóa ở đầu hàng
                if prev is None:
                    self.head = current.next
                else:
                    # Trường hợp 2: Node cần xóa ở giữa hoặc cuối
                    prev.next = current.next

                # Nếu node bị xóa là cuối hàng
                if current == self.tail:
                    self.tail = prev

                self._size -= 1
                return True

            prev = current
            current = current.next

        return False
