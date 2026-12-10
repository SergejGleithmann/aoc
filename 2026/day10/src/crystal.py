from collections import deque

from heapq import heappush, heappop
from aoc_utils.two_d import Map, Point

INF = float("inf")

with open("2026/day10/resources/input.txt") as file:
    data = [
        Map([list(line) for line in field.splitlines()])
        for field in file.read().split("\n\n")
    ]

with open("2026/day10/resources/test.txt") as file:
    test = [
        Map([list(line) for line in field.splitlines()])
        for field in file.read().split("\n\n")
    ]

# Point is (x, y), i.e. (column, row).
DIRS = [
    Point((0, 1)),
    Point((1, 0)),
    Point((0, -1)),
    Point((-1, 0)),
]


def get_all(f: Map, symbol: str = "@") -> tuple[Point, ...]:
    return tuple(
        Point((x, y))
        for y, row in enumerate(f)
        for x, cell in enumerate(row)
        if cell == symbol
    )


def bfs(f: Map, p: Point) -> int:
    q = deque()
    q.append((p, 0, {p}))
    while True:  # q.not_empty:
        p, length, visited = q.popleft()
        for d in DIRS:
            r = p + d
            if f.in_bounds(r) and r not in visited:
                if f.get(r) == ".":
                    q.append((r, length + 1, visited | {r}))
                elif f.get(r) == "S":
                    return length + 1


def part1(data: list[Map]) -> int:
    res = 1
    for field in data:
        starts = get_all(field)
        res *= sum(bfs(field, start) for start in starts)
    return res


print(part1(test) == 48384)
print(part1(data))


############################
###        PART 2        ###
############################
def dist_to_goal(f: Map, goals: list[Point]) -> dict[Point, int]:
    # One BFS from all S cells gives each cell's distance to its nearest S.
    dist = {g: 0 for g in goals}
    q = deque(goals)
    while q:
        p = q.popleft()
        for d in DIRS:
            n = p + d
            if f.in_bounds(n) and n not in dist and f.get(n) != "#":
                dist[n] = dist[p] + 1
                q.append(n)
    return dist


def bfs_parallel(f: Map, ps: tuple[Point, ...]) -> int:
    goals = list(get_all(f, "S"))
    dist = dist_to_goal(f, goals)

    def h(state: tuple[Point, ...]) -> int | float:
        return max(dist.get(p, INF) for p in state)

    best = {ps: 0}
    heap = [(h(ps), 0, ps)]

    while heap:
        _, steps, state = heappop(heap)
        if all(f.get(p) == "S" for p in state):
            return steps
        for d in DIRS:
            next_state = tuple(p + d for p in state)
            # if all(f.in_bounds(r) for r in rs): Unnecessary because Maps are walled in #
            next_state = tuple(
                r if f.get(r) != "#" else p for p, r in zip(state, next_state)
            )
            next_steps = steps + 1
            next_h = h(next_state)
            if next_h < INF and next_steps < best.get(next_state, INF):
                best[next_state] = next_steps
                heappush(heap, (next_steps + next_h, next_steps, next_state))
    return 0


def part2(data: list[Map]) -> int:
    res = 1
    for field in data:
        starts = get_all(field)
        res *= bfs_parallel(field, starts)
    return res


print(part2(test) == 21 * 16 * 34)

print(part2(data))
