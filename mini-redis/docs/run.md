# 명령행 저장소 실행 기록

실행 환경: Python 3.12.16 (AI 작업 환경).

아래는 해당 환경에서 코드를 실제 실행하여 얻은 원문이다. 과제 제출 전 본인 PC에서 동일한 명령을 직접 실행하고, 본인 환경의 결과로 코드 블록을 교체해야 한다.

## 실행 명령 및 화면

```text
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
```

## 확인 항목

- 빈 저장소: DBSIZE, KEYS, GET, EXISTS
- 데이터 저장, 덮어쓰기 및 키 개수 유지
- 소문자 및 혼합 대소문자 명령 실행
- 저장된 전체 키 조회
- DEL 성공 및 없는 키 삭제
- 알 수 없는 명령, 인자 개수 오류(입력 명령어의 대소문자 유지)
- quit 종료
