import math

with open("2026/day08/resources/input.txt") as file:
    data: dict[str, str] = {
        k: v for k, v in (l.split(": ", 1) for l in file.read().splitlines())
    }


def get(s: str, i: int) -> str:
    if i < len(s):
        return s[i]
    else:
        o = i - len(s)
        xl = int((math.sqrt(1 + 8 * o) - 1) // 2)  # Why tf is // float???
        d = o - xl * (xl + 1) // 2
        return get(s, 2 * xl - d)


def pw(s: str, start: int, length, offset=False) -> str:
    if offset:
        start += 100000000000000
    return "".join([get(s, i) for i in range(start - 1, start - 1 + length)])


print(pw("abcde", 60, 8), "dceacbed")

print(
    pw(data["Seed"], int(data["Password start"]), int(int(data["Password length"]))),
)

print(
    pw(
        data["Seed"],
        int(data["Password start"]),
        int(data["Password length"]),
        True,
    ),
)
