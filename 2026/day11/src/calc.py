from functools import reduce
import re

with open("2026/day11/resources/input.txt") as file:
    data = [
        re.match(
            r"acc += (?P<arg1>(\+|-)?\d+|acc) +(?P<op1>\+|-) +(?P<arg2>(\+|-)?\d+|acc)( +if +(?P<arg3>(\+|-)?\d+|acc) +(?P<op2><|>) (?P<arg4>(\+|-)?\d+|acc))?",
            line,
        )
        for line in file.read().splitlines()
    ]


def int_acc(arg, x: int) -> int:
    if arg == "acc":
        return x
    else:
        return int(arg)


def execute(val: int, m: re.Match[str] | None) -> int:
    if m is None:
        return val
    if m.group("arg3"):
        arg3 = int_acc(m.group("arg3"), val)
        arg4 = int_acc(m.group("arg4"), val)
        cond = arg3 < arg4 if m.group("op2") == "<" else arg3 > arg4
        if not cond:
            return val
    return int_acc(m.group("arg1"), val) + (
        -1 if m.group("op1") == "-" else 1
    ) * int_acc(m.group("arg2"), val)


print(reduce(execute, data, 2026))
