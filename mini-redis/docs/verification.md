# 자료구조 동작 확인 기록

실행 환경: Python 3.12.16 (AI 작업 환경).

아래는 해당 환경에서 코드를 실제 실행하여 얻은 원문이다. 과제 제출 전 본인 PC에서 동일한 명령을 직접 실행하고, 본인 환경의 결과로 코드 블록을 교체해야 한다.

아래 명령은 프로젝트 루트의 macOS/Linux 또는 Git Bash에서 실행한다. Windows에서 python3 명령이 없다면 python으로 바꾼다.

## 1. 이중 연결 리스트 — 삭제와 이동

**실행 명령**

```bash
python3 -c 'from linked_list import LinkedList
items = LinkedList()
a = items.append("A")
b = items.append("B")
c = items.append("C")
d = items.append("D")
items.remove(b)
front = list(items.forward())
back = list(items.backward())
assert front == ["A", "C", "D"] and front == back[::-1]
print("가운데를 지운 뒤 앞에서부터:", " ".join(front))
print("가운데를 지운 뒤 뒤에서부터:", " ".join(back))
items.move_to_front(c)
front = list(items.forward())
back = list(items.backward())
assert front == ["C", "A", "D"] and front == back[::-1]
print("맨 앞으로 옮긴 뒤 앞에서부터:", " ".join(front))
print("맨 앞으로 옮긴 뒤 뒤에서부터:", " ".join(back))'
```

**출력 원문**

```text
가운데를 지운 뒤 앞에서부터: A C D
가운데를 지운 뒤 뒤에서부터: D C A
맨 앞으로 옮긴 뒤 앞에서부터: C A D
맨 앞으로 옮긴 뒤 뒤에서부터: D A C
```

## 2. 해시맵 — 충돌과 삭제

**실행 명령**

```bash
python3 -c 'from hash_map import HashMap
store = HashMap()
store.set("a", "1")
store.set("i", "2")
assert store.bucket_count == 8
assert store.bucket_index("a") == store.bucket_index("i")
print(f"버킷 {store.bucket_count} / 저장 {len(store)}개 / 로드 팩터 {store.load_factor:.3f}")
print("a 버킷 인덱스:", store.bucket_index("a"))
print("i 버킷 인덱스:", store.bucket_index("i"))
assert store.get("a") == "1" and store.get("i") == "2"
print("GET a:", store.get("a"))
print("GET i:", store.get("i"))
print("DEL a:", store.delete("a"))
assert store.get("a") is None and store.get("i") == "2"
print("삭제 후 GET a:", store.get("a"))
print("삭제 후 GET i:", store.get("i"))'
```

**출력 원문**

```text
버킷 8 / 저장 2개 / 로드 팩터 0.250
a 버킷 인덱스: 1
i 버킷 인덱스: 1
GET a: 1
GET i: 2
DEL a: True
삭제 후 GET a: None
삭제 후 GET i: 2
```

## 3. 해시맵 — 버킷 확장과 모든 키 재조회

**실행 명령**

```bash
python3 -c 'from hash_map import HashMap
store = HashMap()
for number in range(1, 7):
    store.set("key" + str(number), "value" + str(number))
print(f"확장 전: 버킷 {store.bucket_count} / 저장 {len(store)}개 / 로드 팩터 {store.load_factor:.3f}")
assert store.bucket_count == 8 and store.load_factor == 0.75
print(f"7번째 삽입 시 확장 판단 비율: {7 / store.bucket_count:.3f}")
store.set("key7", "value7")
print(f"확장 후: 버킷 {store.bucket_count} / 저장 {len(store)}개 / 로드 팩터 {store.load_factor:.3f}")
assert store.bucket_count == 16 and len(store) == 7
found = 0
for number in range(1, 8):
    key = "key" + str(number)
    value = store.get(key)
    assert value == "value" + str(number)
    print(key, "->", value)
    found += 1
assert len(store.keys()) == 7
print(f"조회 확인: {found} / 7")'
```

**출력 원문**

```text
확장 전: 버킷 8 / 저장 6개 / 로드 팩터 0.750
7번째 삽입 시 확장 판단 비율: 0.875
확장 후: 버킷 16 / 저장 7개 / 로드 팩터 0.438
key1 -> value1
key2 -> value2
key3 -> value3
key4 -> value4
key5 -> value5
key6 -> value6
key7 -> value7
조회 확인: 7 / 7
```

## 4. 최소 힙 — 우선순위 오름차순 반환

**실행 명령**

```bash
python3 -c 'from min_heap import MinHeap
heap = MinHeap()
for priority, value in [(8, "A"), (3, "B"), (9, "C"), (1, "D"), (5, "E")]:
    heap.push(priority, value)
print("삽입 완료:", len(heap))
print("최솟값 확인:", heap.peek())
result = []
while len(heap) > 0:
    pair = heap.pop()
    result.append(pair)
    print("POP:", pair)
assert result == [(1, "D"), (3, "B"), (5, "E"), (8, "A"), (9, "C")]
print("남은 항목:", len(heap))'
```

**출력 원문**

```text
삽입 완료: 5
최솟값 확인: (1, 'D')
POP: (1, 'D')
POP: (3, 'B')
POP: (5, 'E')
POP: (8, 'A')
POP: (9, 'C')
남은 항목: 0
```

## 5. 해시 함수 설계 이유

설계 설명 초안(AI 작성, 제출 전 본인의 말로 수정):

- 각 문자의 유니코드 정수값에 31을 곱하며 누적한다. 단순히 문자값을 모두 더하면 순서가 달라도 같은 결과가 되기 쉬우므로 순서가 반영되도록 했다.
- 2의 64제곱으로 나눈 나머지를 사용해 누적 정수의 크기가 지나치게 커지지 않게 했다.
- 버킷 개수로 나눈 나머지는 항상 유효한 배열 인덱스가 된다.
- 충돌 자체를 없애는 함수는 아니며, 현재처럼 2의 거듭제곱 크기의 버킷에서는 일부 입력이 몰릴 수 있다. 정확한 키 비교와 체이닝으로 충돌을 처리한다.

본인이 직접 설명할 부분: 위 설계를 선택한 이유, 인덱스가 계산되는 과정, 실제 충돌을 경험한 사례를 자신의 언어로 작성한다.

## 6. 시간 복잡도

n: 저장된 키(또는 노드) 개수, m: 버킷 개수, L: 키 길이. 아래 해시맵 표는 키의 길이를 일정하다고 가정한다.

| 연산 | 평균 또는 분할상환 | 최악 | 근거 |
|---|---|---|---|
| SET | 평균·분할상환 O(1) | O(n) | 검색 후 삽입; 확장 시 재배치 |
| GET / EXISTS | 평균 O(1) | O(n) | 해당 버킷의 체인 순회 |
| DEL | 평균 O(1) | O(n) | 키 탐색 후 연결 변경은 O(1) |
| 버킷 확장 | O(m+n), 확장 시 O(n) | O(n) | 새 배열 생성과 모든 키 재배치; 확장 시 m과 n은 비례 |
| KEYS | O(m+n) | O(m+n) | 빈 버킷 포함 전체 순회, 결과 키 수만큼 추가 공간 |
| DBSIZE | O(1) | O(1) | _size 직접 반환 |

- 해시 계산에는 추가로 O(L)이 필요하다. 키 비교까지 고려하면 긴 키가 한 버킷에 모일 때 최악 조회 비용은 O(nL)이다.
- 확장 시 각 키의 해시를 새로 계산하지만, 이미 중복이 없는 키를 바로 삽입하므로 중복 탐색을 하지 않는다. 키 길이를 고려하면 재배치 비용은 O(m + n + 모든 키 길이의 합)이다.
- 이중 연결 리스트: 참조를 이미 아는 노드 삽입·삭제·이동 O(1), 양방향 전체 순회 O(n).
- 최소 힙: 삽입·최솟값 제거 O(log n), 최솟값 조회·개수 확인 O(1).

## 7. AI 활용 기록

AI를 활용해 자료구조 구현과 문서의 초안을 작성하고, 검증 명령 및 시간 복잡도 분석을 도움받았다.

> 제출 전 자신의 PC에서 직접 실행한 기록으로 교체하고, 실제 도움받은 범위에 맞게 AI 활용 기록을 확인할 것.
