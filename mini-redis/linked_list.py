"""이중 연결 리스트: 노드를 알고 있을 때 삽입, 삭제, 이동은 O(1)."""


class Node:
    """데이터와 양쪽 노드의 참조를 가진 리스트의 구성 요소."""

    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
        self._owner = None


class LinkedList:
    """head와 tail을 관리하는 이중 연결 리스트."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def __len__(self):
        return self._size

    def append(self, data):
        """맨 뒤에 새 노드를 연결하고 그 노드를 반환한다."""
        node = Node(data)
        node._owner = self
        node.prev = self.tail
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._size += 1
        return node

    def appendleft(self, data):
        """맨 앞에 새 노드를 연결하고 그 노드를 반환한다."""
        node = Node(data)
        node._owner = self
        node.next = self.head
        if self.head is None:
            self.tail = node
        else:
            self.head.prev = node
        self.head = node
        self._size += 1
        return node

    def _check_owner(self, node):
        if node is None or node._owner is not self:
            raise ValueError("이 리스트에 속한 노드가 아닙니다.")

    def _unlink(self, node):
        """이웃의 연결을 바꾼다. 크기나 소유자는 호출자가 관리한다."""
        if node.prev is None:
            self.head = node.next
        else:
            node.prev.next = node.next

        if node.next is None:
            self.tail = node.prev
        else:
            node.next.prev = node.prev

        node.prev = None
        node.next = None

    def remove(self, node):
        """지정한 노드를 제거하고 데이터를 반환한다."""
        self._check_owner(node)
        self._unlink(node)
        node._owner = None
        self._size -= 1
        return node.data

    def popleft(self):
        """첫 번째 데이터를 제거한다. 빈 리스트면 IndexError."""
        if self.head is None:
            raise IndexError("pop from empty linked list")
        return self.remove(self.head)

    def pop(self):
        """마지막 데이터를 제거한다. 빈 리스트면 IndexError."""
        if self.tail is None:
            raise IndexError("pop from empty linked list")
        return self.remove(self.tail)

    def move_to_front(self, node):
        """기존 노드를 제거하지 않고 맨 앞으로 다시 연결한다."""
        self._check_owner(node)
        if node is self.head:
            return

        self._unlink(node)
        node.next = self.head
        self.head.prev = node
        self.head = node

    def forward(self):
        """head부터 next를 따라 데이터를 차례로 반환한다."""
        current = self.head
        while current is not None:
            yield current.data
            current = current.next

    def backward(self):
        """tail부터 prev를 따라 데이터를 차례로 반환한다."""
        current = self.tail
        while current is not None:
            yield current.data
            current = current.prev
