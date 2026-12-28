# Mini Redis

Python으로 이중 연결 리스트, 해시맵, 최소 힙을 직접 구현하고,
직접 만든 해시맵을 명령행 키-값 저장소로 사용하는 실습 프로젝트이다.
데이터는 실행 중 메모리에만 저장되며 프로그램을 종료하면 사라진다.

**처음 실행하는 사람도 아래 1~7단계를 그대로 따라 하면 설치 확인, 시연, 검증 기록 작성 및 GitHub 제출을 완료할 수 있다.**
입력할 명령 블록만 터미널에 입력하고, 예상 출력 블록은 입력하지 말고 결과를 비교하는 데 사용한다.

## 1. 개발 환경 및 프로젝트 폴더 준비

### 1-1. 필요한 프로그램

- Python 3.10 이상: [설치 페이지](https://www.python.org/downloads/)
- Git: [설치 페이지](https://git-scm.com/downloads)
- VS Code (권장, 필수는 아님): [설치 페이지](https://code.visualstudio.com/)

Windows에서 Python 설치 옵션에 Add Python to PATH가 있으면 체크한다.
Git은 Windows 설치 시 Git Bash도 함께 설치한다. 설치 후 터미널을 다시 연다.
외부 Python 패키지를 설치할 필요는 없다.

### 1-2. 압축을 풀고 터미널 열기

1. 제공된 mini-redis.zip 파일의 압축을 푼다.
2. VS Code를 열고 File(파일) → Open Folder(폴더 열기)를 클릭한다.
3. 압축을 푼 폴더 중 main.py가 있는 mini-redis 폴더를 선택한다.
4. Terminal(터미널) → New Terminal(새 터미널)을 클릭한다.
5. Windows라면 터미널 프로필 메뉴에서 Git Bash를 선택한다. macOS/Linux는 기본 터미널을 사용한다.

**입력할 명령**

~~~bash
pwd
ls -a
~~~

main.py와 linked_list.py, hash_map.py, min_heap.py, README.md, docs 폴더가 보여야 한다.
mini-redis 폴더만 보이면 아래 명령을 한 번 더 실행한다.

~~~bash
cd mini-redis
ls -a
~~~

### 1-3. Python 버전 확인하기

macOS/Linux:

~~~bash
python3 --version
git --version
~~~

Windows Git Bash:

~~~bash
python --version
git --version
~~~

Python 3.10 이상이어야 한다. 예를 들어 Python 3.12.16이 출력되면 정상이다.

이 README에서는 모든 Python 명령을 python3로 통일한다.
Windows에서 python 명령만 작동하는 경우 같은 Git Bash 터미널에 다음을 입력한다.

~~~bash
alias python3=python
python3 --version
~~~

python 명령이 없고 py -3 --version만 작동한다면 대신 다음을 입력한다.

~~~bash
alias python3='py -3'
python3 --version
~~~

이 설정은 현재 Git Bash 창에만 적용되므로 새 창을 열면 다시 설정한다.
일반 PowerShell/CMD에서도 CLI는 python main.py 또는 py main.py로 실행할 수 있지만,
아래의 여러 줄 자료구조 검증 명령은 Git Bash 또는 macOS/Linux 터미널 기준이다.

## 2. 시연 1 — 명령행 저장소 실행 및 명령어 6종

### 2-1. 프로그램 실행

프로젝트 폴더의 터미널에 다음을 입력하고 Enter를 누른다.

~~~bash
python3 main.py
~~~

**예상 출력**

~~~text
mini-redis>
~~~

mini-redis>가 보이면 프로그램이 시작된 것이다. 프롬프트 자체는 입력하지 않는다.

### 2-2. 명령어를 순서대로 실행

프로그램을 새로 실행한 상태에서 아래 명령어를 위부터 한 줄씩 입력하고 Enter를 누른다.
중간에 프로그램을 종료하지 않고 마지막 quit까지 하나의 세션에서 실행한다.
발표 시에는 한 줄마다 출력이 맞는지 확인하고 설명하면 된다.

**입력할 명령**

~~~text
DBSIZE
KEYS
GET unknown
EXISTS unknown
SET city Busan
GET city
EXISTS city
set city Seoul
gEt city
DBSIZE
SET river Nakdong
SET port Gadeok
DBSIZE
KEYS
DEL river
GET river
DEL river
EXISTS river
DBSIZE
KEYS
LOOKUP city
gEt
KEYS city
SET city
quit
~~~

### 2-3. 예상 실행 화면

~~~text
$ python3 main.py
mini-redis> DBSIZE
(integer) 0
mini-redis> KEYS
(empty array)
mini-redis> GET unknown
(nil)
mini-redis> EXISTS unknown
(integer) 0
mini-redis> SET city Busan
OK
mini-redis> GET city
"Busan"
mini-redis> EXISTS city
(integer) 1
mini-redis> set city Seoul
OK
mini-redis> gEt city
"Seoul"
mini-redis> DBSIZE
(integer) 1
mini-redis> SET river Nakdong
OK
mini-redis> SET port Gadeok
OK
mini-redis> DBSIZE
(integer) 3
mini-redis> KEYS
1. "port"
2. "city"
3. "river"
mini-redis> DEL river
(integer) 1
mini-redis> GET river
(nil)
mini-redis> DEL river
(integer) 0
mini-redis> EXISTS river
(integer) 0
mini-redis> DBSIZE
(integer) 2
mini-redis> KEYS
1. "port"
2. "city"
mini-redis> LOOKUP city
(error) ERR unknown command 'LOOKUP'
mini-redis> gEt
(error) ERR wrong number of arguments for 'gEt' command
mini-redis> KEYS city
(error) ERR wrong number of arguments for 'KEYS' command
mini-redis> SET city
(error) ERR wrong number of arguments for 'SET' command
mini-redis> quit
~~~

실제 화면과 비교한다. $ 및 mini-redis>는 프롬프트 표시이며, 예상 출력은 직접 입력하지 않는다.
KEYS의 출력 순서는 과제에서 자유지만 현재 코드에 위 명령을 입력하면 표시한 순서대로 나온다.

### 2-4. 발표 중 확인할 내용

| 시연 내용 | 확인할 결과 |
|---|---|
| 빈 저장소 | 첫 DBSIZE는 0, KEYS는 (empty array) |
| 없는 키 조회 | GET unknown은 (nil), EXISTS unknown은 0 |
| 저장 및 조회 | SET city Busan은 OK, GET city는 "Busan" |
| 존재 확인 | EXISTS city는 1 |
| 덮어쓰기 | set city Seoul 뒤 gEt city는 "Seoul", DBSIZE는 여전히 1 |
| 대소문자 | set, gEt 같은 명령도 정상 실행됨 |
| 추가 저장 | river, port를 넣으면 키 3개 |
| KEYS | 전체 키 목록을 줄마다 표시 |
| 삭제 | DEL river 첫 실행은 1, 두 번째는 0 |
| 삭제 후 확인 | river는 (nil), DBSIZE는 2 |
| 오류 1종 | LOOKUP city는 unknown command |
| 오류 2종 | gEt, KEYS city, SET city는 wrong number of arguments |
| 종료 | quit을 입력하면 터미널로 돌아감 |

exit도 종료 명령으로 지원한다. 다시 실행하면 빈 저장소로 시작한다.
명령어 대소문자는 구분하지 않고 키와 값은 구분한다. 공백 없는 값만 지원한다.
오류에서 명령어 대소문자는 입력 그대로 유지한다.

### 2-5. 실행 기록 저장

1. VS Code에서 docs/run.md를 연다.
2. 터미널에서 실제 실행 명령과 응답을 모두 선택하여 복사한다.
3. 기존 출력 코드 블록의 내용을 본인의 실행 결과로 교체한다.
4. 문서 상단 실행 환경을 실제 Python 버전 및 운영체제로 수정한다.
5. Ctrl+S(macOS: Cmd+S)로 저장한다. 스크린샷 대신 텍스트 원문을 기록한다.

## 3. 시연 2 — 자료구조 동작 검증

현재 mini-redis>가 보인다면 먼저 quit을 입력해 종료한다.
이 단계의 명령들은 Mini Redis 프롬프트가 아닌 일반 OS 터미널에서 실행한다.
Windows 사용자는 1단계에서 준비한 Git Bash를 사용한다.
각 입력 명령 블록을 첫 줄부터 마지막 작은따옴표까지 통째로 복사해 터미널에 붙여 넣고 Enter를 누른다.
각 검증은 독립적인 새 자료구조를 만들기 때문에 이전 결과에 영향을 받지 않는다.
AssertionError가 나오지 않고 예상 출력과 동일하면 성공이다.

### 3-1. 이중 연결 리스트: 가운데 삭제와 맨 앞 이동

A, B, C, D를 삽입한 뒤 B를 삭제하고 C를 맨 앞으로 옮긴다.

**입력할 명령**

~~~bash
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
~~~

**예상 출력**

~~~text
가운데를 지운 뒤 앞에서부터: A C D
가운데를 지운 뒤 뒤에서부터: D C A
맨 앞으로 옮긴 뒤 앞에서부터: C A D
맨 앞으로 옮긴 뒤 뒤에서부터: D A C
~~~

**정상 동작 확인:** 삭제 후 A C D와 D C A, 이동 후 C A D와 D A C가 역순으로 일치해야 한다. 노드 참조를 알고 있으므로 주변 연결만 변경한다.

### 3-2. 해시맵: 충돌 키 조회와 삭제

초기 버킷 8개에 a와 i를 저장하고 둘의 인덱스를 확인한다. 이어 a만 삭제한다.

**입력할 명령**

~~~bash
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
~~~

**예상 출력**

~~~text
버킷 8 / 저장 2개 / 로드 팩터 0.250
a 버킷 인덱스: 1
i 버킷 인덱스: 1
GET a: 1
GET i: 2
DEL a: True
삭제 후 GET a: None
삭제 후 GET i: 2
~~~

**정상 동작 확인:** a와 i의 인덱스는 모두 1이다. 두 키 모두 조회되며 a 삭제 이후 i는 2로 계속 조회된다. 여기서 True는 자료구조 메서드의 삭제 성공, None은 없는 값이며 CLI에서는 각각 (integer) 1과 (nil)로 변환된다.

### 3-3. 해시맵: 버킷 확장 후 모든 키 재조회

key1부터 key6까지 저장한 뒤 key7을 추가한다. 버킷 개수와 로드 팩터를 확인하고 일곱 키를 모두 재조회한다.

**입력할 명령**

~~~bash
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
~~~

**예상 출력**

~~~text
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
~~~

**정상 동작 확인:** 6/8은 0.750이므로 확장하지 않는다. 7/8 = 0.875는 0.75를 초과하므로 버킷이 8에서 16으로 확장된다. 이후 로드 팩터는 약 0.438이고 7/7 값이 조회되어야 한다.

### 3-4. 최소 힙: 다섯 쌍 삽입과 오름차순 제거

우선순위 8, 3, 9, 1, 5의 쌍을 삽입하고 최솟값을 확인한 뒤 모두 꺼낸다.

**입력할 명령**

~~~bash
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
~~~

**예상 출력**

~~~text
삽입 완료: 5
최솟값 확인: (1, 'D')
POP: (1, 'D')
POP: (3, 'B')
POP: (5, 'E')
POP: (8, 'A')
POP: (9, 'C')
남은 항목: 0
~~~

**정상 동작 확인:** 우선순위 1, 3, 5, 8, 9 순으로 꺼내지고 마지막 항목 수가 0이어야 한다. 상향 조정과 하향 조정으로 최소 힙 속성을 유지한다.

### 3-5. 자료구조 확인 기록 저장

1. VS Code에서 docs/verification.md를 연다.
2. 1~4번 각 항목의 실행 명령 블록에 본인이 사용한 명령을 기록한다.
3. 출력 원문 블록을 실제 터미널 출력으로 교체한다.
4. 실행 환경을 본인의 Python 버전과 운영체제로 수정한다.
5. 해시 설계 설명은 본인의 말로 다시 쓰고, 시간 복잡도와 AI 활용 기록을 확인한다.
6. Ctrl+S 또는 Cmd+S로 저장한다.

해시 함수 설계 이유는 다음 질문에 답하는 방식으로 정리한다.

- ord는 무엇을 반환하는가?
- 단순히 문자 정수값을 더하는 방법과 31을 곱하여 누적하는 방법은 어떤 차이가 있는가?
- a와 i의 정수값은 97과 105이다. 각각을 8로 나누면 왜 동일한 인덱스가 나오는가?
- 키가 충돌해도 체인에서 정확한 키를 비교하면 올바른 값을 찾는 이유는 무엇인가?
- 버킷을 넓힌 뒤 새 버킷 수로 인덱스를 다시 계산해야 하는 이유는 무엇인가?

제공된 초기 검증 기록은 AI 작업 환경에서 얻었다. 과제 규정에 따라 본인의 PC에서 실행한 내용으로 교체하고 설명을 자신의 말로 작성한다.

## 4. 프로젝트 구조 및 설명

~~~text
mini-redis/
├── .gitignore
├── README.md
├── main.py
├── linked_list.py
├── hash_map.py
├── min_heap.py
└── docs/
    ├── run.md
    └── verification.md
~~~

| 파일 | 역할 |
|---|---|
| main.py | 명령어 파싱과 실행, 출력 형식과 오류 처리 |
| linked_list.py | 이중 연결 리스트와 노드 구현 |
| hash_map.py | 해시 함수, 체이닝, 키 관리, 저장 공간 확장 |
| min_heap.py | 최소 힙의 삽입·조회·제거 |
| docs/run.md | 명령어 및 오류 실행 기록 |
| docs/verification.md | 자료구조 검증 기록, 복잡도 분석 및 AI 활용 기록 |

| 명령어 | 기능 | 응답 |
|---|---|---|
| SET key value | 키 저장 또는 값 갱신 | OK |
| GET key | 키 조회 | "value" 또는 (nil) |
| DEL key | 키 삭제 | (integer) 1 또는 0 |
| EXISTS key | 키 존재 확인 | (integer) 1 또는 0 |
| DBSIZE | 키 개수 | (integer) N |
| KEYS | 전체 키 조회 | N. "키" 또는 (empty array) |
| exit / quit | 종료 | 프로그램 종료 |

- LinkedList: append, appendleft가 반환한 노드를 remove, move_to_front에 넘긴다. forward, backward는 데이터를 순회하며 빈 리스트의 pop, popleft는 IndexError를 발생시킨다.
- HashMap: 초기 버킷 8개, 로드 팩터가 0.75를 초과하면 2배 확장한다. 없는 키의 get은 None, delete는 False를 반환한다.
- MinHeap: (priority, value) 쌍을 저장하며 빈 힙의 peek와 pop은 None을 반환한다. 같은 우선순위의 순서는 보장하지 않는다. CLI와 별도로 검증한다.
- main: 모든 데이터는 직접 구현한 HashMap으로 관리한다.

### 시간 복잡도

| 연산 | 시간 복잡도 |
|---|---|
| 연결 리스트의 노드를 알고 있을 때 삽입·삭제·이동 | O(1) |
| 연결 리스트 전체 순회 | O(n) |
| HashMap SET | 평균·분할상환 O(1), 최악 O(n) |
| HashMap GET / DEL / EXISTS | 평균 O(1), 최악 O(n) |
| 버킷 확장 | O(m+n), 확장 시 O(n) |
| KEYS | O(m+n) |
| DBSIZE | O(1) |
| 힙 push / pop | O(log n) |
| 힙 peek | O(1) |

n은 데이터 개수, m은 버킷 개수이다. 키 길이가 일정하다고 가정하며, 실제 해시 계산에는 문자열 길이 L에 따른 O(L) 비용이 추가된다.
자세한 내용은 [자료구조 검증 기록](docs/verification.md)을 참고한다.

## 5. GitHub 업로드 방법

### 5-1. 새 저장소 만들기

1. [GitHub 새 저장소 생성 페이지](https://github.com/new)에 로그인한다.
2. Repository name에 mini-redis를 입력한다.
3. 공개 여부는 과제 지침에 맞춰 선택한다. 비공개라면 채점자가 접근 가능해야 한다.
4. 프로젝트에 README와 .gitignore가 이미 있으므로 자동 생성 옵션은 선택하지 않는다.
5. Create repository를 눌러 빈 저장소를 만든다.

### 5-2. 로컬 Git 저장소 준비

mini-redis>에서 나온 상태로 프로젝트 폴더의 터미널에서 실행한다.

~~~bash
git init
git branch -M main
git add .gitignore README.md main.py linked_list.py hash_map.py min_heap.py docs/run.md docs/verification.md
git status
~~~

커밋 대상에 소스 4개와 README, .gitignore 및 검증 문서 2개가 있는지 확인한다.
비밀번호, 토큰, API 키, .env 파일을 추가하지 않는다.

Git이 이름과 이메일을 요구하면 아래의 YOUR_NAME 및 YOUR_EMAIL을 본인 정보로 바꿔 실행한다.
공개 저장소에서 개인 이메일을 노출하고 싶지 않다면 GitHub에서 제공하는 커밋용 noreply 주소를 사용한다.

~~~bash
git config user.name "YOUR_NAME"
git config user.email "YOUR_EMAIL"
~~~

다음 명령으로 커밋한다.

~~~bash
git commit -m "Implement and verify Mini Redis"
~~~

### 5-3. GitHub 연결 및 업로드

GitHub 저장소 페이지의 HTTPS 주소를 복사한다.
아래 YOUR_GITHUB_ID를 본인 아이디로 바꾸거나, 복사한 저장소 주소 전체로 교체한다.

~~~bash
git remote add origin https://github.com/YOUR_GITHUB_ID/mini-redis.git
git push -u origin main
~~~

인증 요청이 나오면 본인 계정으로 로그인한다.
저장소 연결과 상태를 확인한다.

~~~bash
git remote -v
git status
~~~

GitHub 저장소 페이지를 새로고침하고 README, Python 파일 4개, docs 폴더 및 문서 2개가 열리는지 확인한다.
제출할 URL은 예를 들어 https://github.com/YOUR_GITHUB_ID/mini-redis 이다.
ZIP 자체를 저장소에 추가하지 않는다.

### 5-4. 이미 GitHub에 업로드한 프로젝트를 수정하는 경우

기존 Git 저장소의 README 및 검증 문서를 교체한 뒤 저장한다.
현재 origin이 본인 저장소를 가리키는지 git remote -v로 확인한다.
origin이 설정되어 있다면 git init 및 git remote add origin을 다시 할 필요가 없다.

~~~bash
git add README.md docs/run.md docs/verification.md
git status
git commit -m "Update demo guide and verification records"
git push
~~~

## 6. 자주 발생하는 오류 해결

| 상황 | 해결 |
|---|---|
| python3: command not found | Python 설치 여부를 확인하고 Windows Git Bash에서는 1-3의 별칭 설정을 다시 실행한다. |
| can't open file 'main.py' | pwd와 ls -a로 현재 폴더를 확인하고 main.py가 있는 폴더로 이동한다. |
| ModuleNotFoundError | Python 파일 4개가 같은 폴더에 있는지 확인한다. |
| 검증 명령을 입력했는데 unknown command | mini-redis>에 OS 명령을 입력한 상태이다. quit으로 종료한 후 다시 실행한다. |
| 추가 입력을 기다리는 > 표시 | 여러 줄 명령의 마지막 작은따옴표가 누락되지 않았는지 확인한다. Ctrl+C로 취소하고 블록 전체를 다시 붙여 넣어도 된다. |
| AssertionError | 출력과 소스 코드를 비교하여 원인을 확인한다. 예상 결과만 수정하여 오류를 숨기지 않는다. |
| fatal: remote origin already exists | git remote -v에서 본인 저장소인지 확인한다. 맞다면 origin을 다시 추가하지 말고 push한다. |
| git push 인증 실패 | GitHub 로그인과 저장소 접근 권한을 확인한다. |
| push rejected (non-fast-forward) | 원격에 기존 커밋이 있는지 확인하고 강제 푸시하지 않는다. |

## 7. 제출 전 체크리스트

- [ ] Python 3.10 이상에서 main.py 실행 확인
- [ ] 명령어 6종, 빈 저장소, 덮어쓰기, 잘못된 명령과 인자 오류 검증
- [ ] 연결 리스트 양방향 순회, 해시맵 충돌·삭제·재배치, 최소 힙 검증
- [ ] docs/run.md에 본인 실행 결과 복사
- [ ] docs/verification.md에 본인 검증 결과 및 설계 설명 작성
- [ ] 시간 복잡도와 AI 활용 기록 확인
- [ ] GitHub에 필요한 파일을 업로드한 뒤 접근 가능한 저장소 URL 제출

## 구현 범위

필수 미션을 구현했으며 보너스 과제, 네트워크 통신, 데이터 영속화,
만료 시간, 메모리 제한, 동시성, KEYS 패턴 매칭 및 따옴표로 감싼 공백 포함 값은 구현하지 않는다.

## 검증 문서

- [명령어 실행 기록](docs/run.md)
- [자료구조 동작 확인 기록](docs/verification.md)
