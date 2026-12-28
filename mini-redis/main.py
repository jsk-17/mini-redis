"""직접 구현한 HashMap을 이용하는 Mini Redis 명령행 프로그램."""

from hash_map import HashMap


def _wrong_number(command):
    return f"(error) ERR wrong number of arguments for '{command}' command"


def execute(store, command, args):
    """명령어 하나의 응답 문자열을 만든다. 원래 명령어 표기는 보존한다."""
    name = command.upper()

    if name == "SET":
        if len(args) != 2:
            return _wrong_number(command)
        store.set(args[0], args[1])
        return "OK"

    if name == "GET":
        if len(args) != 1:
            return _wrong_number(command)
        value = store.get(args[0])
        if value is None:
            return "(nil)"
        return f'"{value}"'

    if name == "DEL":
        if len(args) != 1:
            return _wrong_number(command)
        return f"(integer) {int(store.delete(args[0]))}"

    if name == "EXISTS":
        if len(args) != 1:
            return _wrong_number(command)
        return f"(integer) {int(store.exists(args[0]))}"

    if name == "DBSIZE":
        if len(args) != 0:
            return _wrong_number(command)
        return f"(integer) {len(store)}"

    if name == "KEYS":
        if len(args) != 0:
            return _wrong_number(command)
        keys = store.keys()
        if len(keys) == 0:
            return "(empty array)"
        lines = []
        for number, key in enumerate(keys, start=1):
            lines.append(f'{number}. "{key}"')
        return "\n".join(lines)

    return f"(error) ERR unknown command '{command}'"


def main():
    """프롬프트를 반복하고 exit, quit 또는 입력 종료 시 끝낸다."""
    store = HashMap()
    while True:
        try:
            line = input("mini-redis> ")
        except (EOFError, KeyboardInterrupt):
            print()
            break

        parts = line.split()
        if len(parts) == 0:
            continue

        command = parts[0]
        args = parts[1:]

        if command.upper() == "EXIT" or command.upper() == "QUIT":
            if len(args) == 0:
                break
            print(_wrong_number(command))
            continue

        print(execute(store, command, args))


if __name__ == "__main__":
    main()
