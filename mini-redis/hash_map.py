"""직접 설계한 해시 함수와 연결 리스트 체이닝을 사용하는 해시맵."""

from linked_list import LinkedList


class HashMap:
    """문자열 키와 문자열 값을 저장한다. 버킷은 필요할 때 생성한다."""

    def __init__(self, bucket_count=8):
        if bucket_count < 1:
            raise ValueError("bucket_count must be positive")
        self._buckets = [None] * bucket_count
        self._size = 0

    def __len__(self):
        return self._size

    @property
    def bucket_count(self):
        return len(self._buckets)

    @property
    def load_factor(self):
        return self._size / self.bucket_count

    @staticmethod
    def _hash(key):
        """각 문자를 31을 곱한 누적값에 더하는 64비트 해시."""
        value = 0
        for char in key:
            value = (value * 31 + ord(char)) % (2 ** 64)
        return value

    def bucket_index(self, key):
        """현재 버킷 개수에 맞는 인덱스. 충돌 검증에도 사용한다."""
        return self._hash(key) % self.bucket_count

    def _find_node(self, key, index):
        """해당 버킷의 체인을 순회하여 정확히 일치하는 키를 찾는다."""
        chain = self._buckets[index]
        if chain is None:
            return None

        node = chain.head
        while node is not None:
            if node.data[0] == key:
                return node
            node = node.next
        return None

    def _insert_new(self, key, value):
        """중복이 없다고 확인된 키를 버킷에 바로 삽입한다."""
        index = self.bucket_index(key)
        if self._buckets[index] is None:
            self._buckets[index] = LinkedList()
        self._buckets[index].append((key, value))

    def set(self, key, value):
        """기존 키는 갱신하고, 새 키는 저장한 뒤 확장 여부를 판단한다."""
        node = self._find_node(key, self.bucket_index(key))
        if node is not None:
            node.data = (key, value)
            return

        self._insert_new(key, value)
        self._size += 1

        # 부동소수점 없이 load_factor > 0.75 조건을 표현한다.
        if self._size * 4 > self.bucket_count * 3:
            self._resize()

    def get(self, key):
        """키의 값을 반환한다. 문자열 값이 없으면 None을 반환한다."""
        node = self._find_node(key, self.bucket_index(key))
        if node is None:
            return None
        return node.data[1]

    def exists(self, key):
        return self._find_node(key, self.bucket_index(key)) is not None

    def delete(self, key):
        """키를 삭제한다. 성공 여부를 bool로 반환한다."""
        index = self.bucket_index(key)
        node = self._find_node(key, index)
        if node is None:
            return False

        chain = self._buckets[index]
        chain.remove(node)
        if len(chain) == 0:
            self._buckets[index] = None
        self._size -= 1
        return True

    def keys(self):
        """모든 버킷과 체인을 순회하며 저장된 키를 반환한다."""
        result = []
        for index in range(self.bucket_count):
            chain = self._buckets[index]
            if chain is not None:
                for key, value in chain.forward():
                    result.append(key)
        return result

    def _resize(self):
        """버킷을 두 배로 넓히고 기존 키를 새 인덱스에 재배치한다."""
        old_buckets = self._buckets
        self._buckets = [None] * (len(old_buckets) * 2)

        # 저장 개수는 이미 정확하므로 _size를 변경하지 않는다.
        # 기존에 키가 유일하므로 재배치 시 중복 탐색도 하지 않는다.
        for index in range(len(old_buckets)):
            chain = old_buckets[index]
            if chain is not None:
                for key, value in chain.forward():
                    self._insert_new(key, value)
