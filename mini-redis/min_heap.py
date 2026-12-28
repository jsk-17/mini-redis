"""일반 리스트의 인덱스로 완전 이진 트리를 표현한 최소 힙."""


class MinHeap:
    """(priority, value) 쌍을 저장한다. 우선순위 값만 비교한다."""

    def __init__(self):
        self._items = []

    def __len__(self):
        return len(self._items)

    def push(self, priority, value):
        """맨 뒤에 삽입한 후 부모와 비교하여 위로 올린다."""
        self._items.append((priority, value))
        self._sift_up(len(self._items) - 1)

    def peek(self):
        """최소 우선순위 쌍을 제거하지 않고 반환한다."""
        if len(self._items) == 0:
            return None
        return self._items[0]

    def pop(self):
        """최소 우선순위 쌍을 반환하고 힙을 재정렬한다."""
        if len(self._items) == 0:
            return None

        smallest = self._items[0]
        last = self._items.pop()
        if len(self._items) > 0:
            self._items[0] = last
            self._sift_down(0)
        return smallest

    def _swap(self, i, j):
        self._items[i], self._items[j] = self._items[j], self._items[i]

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self._items[parent][0] <= self._items[index][0]:
                break
            self._swap(parent, index)
            index = parent

    def _sift_down(self, index):
        size = len(self._items)
        while True:
            left = index * 2 + 1
            right = index * 2 + 2
            smallest = index

            if left < size and self._items[left][0] < self._items[smallest][0]:
                smallest = left
            if right < size and self._items[right][0] < self._items[smallest][0]:
                smallest = right

            if smallest == index:
                break
            self._swap(index, smallest)
            index = smallest
