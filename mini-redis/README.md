# Mini Redis

Python으로 이중 연결 리스트, 해시맵, 최소 힙을 직접 구현하고,
직접 만든 해시맵을 명령행 키-값 저장소로 사용하는 실습 프로젝트이다.
외부 라이브러리는 필요하지 않으며 데이터는 실행 중인 메모리에만 저장된다.

## 실행 환경 및 실행 방법

- Python 3.10 이상
- 프로젝트 루트에서 다음 명령으로 실행한다.

```bash
python3 main.py
```

Windows에서 python3가 없다면 `python main.py` 또는 `py main.py`를 실행한다.
별도 패키지 설치는 필요하지 않다.

```text
mini-redis> SET city Busan
OK
mini-redis> GET city
"Busan"
mini-redis> quit
```

## 명령어

| 명령어 | 기능 | 응답 |
|---|---|---|
| SET key value | 키 저장 및 기존 값 갱신 | OK |
| GET key | 키 조회 | "value" 또는 (nil) |
| DEL key | 키 삭제 | (integer) 1 또는 (integer) 0 |
| EXISTS key | 키 존재 여부 확인 | (integer) 1 또는 (integer) 0 |
| DBSIZE | 현재 키 개수 | (integer) N |
| KEYS | 전체 키 목록 | N. "키" 또는 (empty array) |
| exit / quit | 프로그램 종료 | 종료 |

명령어의 대소문자는 구분하지 않지만 키와 값의 대소문자는 구분한다.
공백으로 명령어와 인자를 나누며, 따옴표로 감싼 공백 포함 값은 지원하지 않는다.
KEYS는 패턴 인자를 지원하지 않는다. 잘못된 명령 또는 인자 개수는
과제의 오류 출력 형식으로 응답한다.

## 구현 구조

```text
.
|-- main.py
|-- linked_list.py
|-- hash_map.py
|-- min_heap.py
|-- .gitignore
`-- docs/
    |-- run.md
    `-- verification.md
```

- LinkedList: 양방향 참조, 앞뒤 삽입 및 삭제, 특정 노드 삭제 및 이동을 구현했다.
  append, appendleft가 반환한 노드 참조를 remove, move_to_front에 넘긴다.
  forward, backward는 순서대로 데이터를 반환하는 제너레이터이다.
  빈 리스트의 pop, popleft는 IndexError를 발생시킨다.
- HashMap: 버킷을 리스트로 만들고 각 버킷에서 LinkedList로 체이닝한다.
  31을 곱하는 누적 해시로 직접 인덱스를 계산한다.
  초기 버킷은 8개이며, 새 키 저장 후 75%를 초과하면 2배로 확장하고 모든 키를 재배치한다.
  없는 키의 get은 None, delete는 False를 반환한다.
- MinHeap: 배열에 (priority, value) 쌍을 저장하고 상향 및 하향 조정을 구현했다.
  peek와 pop은 빈 힙에서 None을 반환한다. 같은 우선순위의 순서는 보장하지 않는다.
  최소 힙은 이번 명령행 기능과 별도로 검증한다.
- main: 입력을 파싱하고 명령어 6종 및 오류 형식을 구현한다. 저장소는 전부 HashMap을 사용한다.

## 검증 기록

- [명령어 실행 기록](docs/run.md)
- [자료구조 동작 확인 기록](docs/verification.md)

제공된 기록은 AI 작업 환경에서 실제 실행한 결과이다.
과제 규정에 따라 제출자는 자신의 환경에서 직접 명령어와 동작 확인 명령을 재실행하고
문서의 실행 환경과 출력 원문을 교체한다.
해시 함수 설계 이유도 본인 코드 이해를 바탕으로 자신의 말로 수정한다.

## 범위

필수 미션을 구현했으며 보너스 과제, 네트워크 통신, 데이터 영속화,
만료 시간, 메모리 제한, 동시성 및 KEYS 패턴 매칭은 구현하지 않는다.
