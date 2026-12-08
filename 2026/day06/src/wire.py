import copy
from functools import reduce
import math
from queue import Queue
import re

from sympy import solve
from sympy.abc import x, y, q, r, s

with open("2026/day06/resources/input.txt", "r") as file:
    wires = [line for line in file.read().splitlines()]


with open("2026/day06/resources/test.txt", "r") as file:
    test = [line for line in file.read().splitlines()]


def parse(lines: list[str]) -> dict[int, set[int]]:
    return {
        int(m.group("org")): set(map(int, m.group("dest").split(",")))
        for line in lines
        if (m := re.match(r"(?P<org>\d+)-(?P<dest>[0-9,]+)", line))
    }


def untangle(wires: dict[int, set[int]]) -> dict[int, set[int]]:
    out = copy.deepcopy(wires)
    for k, l in wires.items():
        for j in l:
            if j not in out:
                out[j] = set([k])
            else:
                out[j].add(k)
    return out


def find_edges(wires: dict[int, set[int]]) -> set[int]:
    return {k for k, v in wires.items() if len(v) == 2}


def reachable(wires: dict[int, set[int]], start: int, max_depth: int) -> set[int]:
    visited: set[int] = {start}
    queue: Queue[tuple[int, int]] = Queue()
    queue.put((start, 0))
    while not queue.empty():
        current, depth = queue.get()
        visited.add(current)
        if depth < max_depth - 1:
            for i in wires[current]:
                if i not in visited:
                    visited.add(i)
                    queue.put((i, depth + 1))

    return visited


# Annahme: Feld ist Quadratisch und alle Verbindungen existieren
# => 2 verbindungen bedeuten Ecke.
def map_stats(wires: dict[int, set[int]]) -> tuple[set[int], int]:
    edges = find_edges(wires)
    size = len(wires)
    return edges, int(math.sqrt(size))


def find_mid(map: dict[int, set[int]]) -> set[int]:
    corners, length = map_stats(map)
    return reduce(
        set[int].intersection,
        [reachable(map, k, length) for k in corners],
    )


def reach_set(
    wires: dict[int, set[int]], start: int, objectives: set[int]
) -> dict[int, int]:
    visited: dict[int, int] = {start: 0}
    queue: Queue[int] = Queue()
    queue.put(start)
    depth = 0
    while not queue.empty() and not objectives.issubset(visited.keys()):
        current = queue.get()
        depth = visited[current]
        for i in wires[current]:
            if i not in visited:
                visited[i] = depth + 1
                queue.put(i)

    return visited


def triangulate(
    d: dict[int, int], start: int, o: dict[int, tuple[int, int]], size: int
):
    assert len(o) == 3
    for x in range(size):
        for y in range(size):
            if all([abs(x - px) + abs(y - py) == d[p] for p, (px, py) in o.items()]):
                return x, y


test_map = untangle(parse(test))
real_map = untangle(parse(wires))
print(find_mid(test_map))
print(find_mid(real_map))
print(real_map[2026])
print(reach_set(real_map, 2026, {1, 2, 3}))
_, size = map_stats(real_map)
print(
    triangulate(
        reach_set(real_map, 2026, {1, 2, 3}),
        2026,
        {1: (47, 30), 2: (29, 59), 3: (56, 35)},
        100,
    )
)
