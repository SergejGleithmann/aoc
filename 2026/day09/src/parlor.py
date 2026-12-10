import sys

sys.setrecursionlimit(30000)


from functools import reduce

with open("2026/day09/resources/input.txt") as file:
    data = [[c for c in l] for l in file.read().splitlines()]

with open("2026/day09/resources/test.txt") as file:
    test = [[c for c in l] for l in file.read().splitlines()]

with open("2026/day09/resources/test_res.txt") as file:
    test_res = [[c for c in l] for l in file.read().splitlines()]


class Wire:
    def __init__(self, symbol, cost, connections: set[int]):
        self.cost = cost
        self.connections = connections
        self.symbol = symbol

    def get_out(self, input):
        (x,) = self.connections - {input}
        return x


UP = 1
DOWN = 2
LEFT = 4
RIGHT = 8

# Row/column offset for moving one step in a direction.
OFFSETS = {UP: (-1, 0), DOWN: (1, 0), LEFT: (0, -1), RIGHT: (0, 1)}
# Side through which the next cell is entered after leaving via a direction.
OPPOSITE = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}

# Primary data: one Wire per symbol, with its cost and connected directions.
WIRES = {
    ".": Wire(".", 0, set()),
    "#": Wire("#", 0, set()),
    "|": Wire("|", 2, {UP, DOWN}),
    "-": Wire("-", 3, {LEFT, RIGHT}),
    "F": Wire("F", 5, {DOWN, RIGHT}),
    "7": Wire("7", 7, {DOWN, LEFT}),
    "L": Wire("L", 11, {UP, RIGHT}),
    "J": Wire("J", 13, {UP, LEFT}),
}

# Derived lookups: direction bitmask -> symbol, and symbol -> cost.
wires = {
    reduce(lambda x, y: x | y, w.connections, 0): sym
    for sym, w in WIRES.items()
    if w.connections
}

# Mapping DIR -> WIRES
wire_sets = {
    d: reduce(
        set.union, [w.symbol for w in WIRES.values() if d in w.connections], set()
    )
    for d in [UP, DOWN, LEFT, RIGHT]
}

COSTS = {sym: w.cost for sym, w in WIRES.items()}

DIRS = [
    (-1, 0, ["|", "F", "7"]),
    (1, 0, ["|", "L", "J"]),
    (0, -1, ["-", "F", "L"]),
    (0, 1, ["-", "J", "7"]),
]


def check_dir(
    m: list[list[str]], i: int, j: int, di: int, dj: int, connectors: list[str]
) -> bool | None:
    if (
        (0 <= i + di < len(m))
        and (0 <= j + dj < len(m[i]))
        and m[i + di][j + dj] != "#"
    ):
        if m[i + di][j + dj] == ".":
            return None
        else:
            return m[i + di][j + dj] in connectors
    else:
        return False


def dirs_to_wires(dirs):
    return reduce(
        lambda x, y: x | y, (b << i for i, b in enumerate(dirs) if b is not None), 0
    )


def check_adjacent(m: list[list[str]], i: int, j: int) -> str | None:
    if m[i][j] != ".":
        return None
    dirs = [check_dir(m, i, j, *d) for d in DIRS]
    if len([x for x in dirs if x is not None]) >= 3:
        dirs = [
            (b if b is not None else 2 - sum([x for x in dirs if x is not None]))
            for b in dirs
        ]
    elif len([x for x in dirs if x == True]) == 2:
        dirs = [(False if b is None else b) for b in dirs]
    elif len([x for x in dirs if x != False]) == 2:
        dirs = [(True if b is None else b) for b in dirs]
    res = wires.get(dirs_to_wires(dirs), ".")
    if res != ".":
        return res
    else:
        return None


def get_options(m: list[list[str]], i: int, j: int) -> set[str]:
    # True: neighbour connects to us -> we must connect in that direction.
    # False: neighbour does not connect to us (or is off-grid / '#') -> we must not.
    # None: neighbour is unknown ('.') -> no constraint.
    options = set(wires.values())
    for (di, dj, connectors), d in zip(DIRS, [UP, DOWN, LEFT, RIGHT]):
        b = check_dir(m, i, j, di, dj, connectors)
        if b is True:
            options &= wire_sets[d]
        elif b is False:
            options -= wire_sets[d]
    return options


def deduce(m: list[list[str]]) -> list[list[str]]:
    while True:
        changes = 0
        for i in range(len(m)):
            for j in range(len(m[i])):
                res = check_adjacent(m, i, j)
                if res:
                    m[i][j] = res
                    changes += 1
        if changes == 0:
            return m


def cost(m: list[list[str]]) -> int:
    return sum(
        [
            COSTS[c] * (1 + i + j * 1000)
            for i, l in enumerate(m)
            for j, c in enumerate(l)
        ]
    )


def deduce_loop(m: list[list[str]]):
    size = len(m) * len(m[0])

    visited: set[tuple[int, int]] = set()

    def help(m, i, j, direction):
        if all(x != "." for l in m for x in l):
            return True
        if (
            not ((0 <= i < len(m)) and (0 <= j < len(m[0])))
            or m[i][j] == "#"
            or (i, j) in visited
        ):
            return False
        visited.add((i, j))
        current = m[i][j]
        # The wire must actually connect to the side we entered from.
        options = {o for o in get_options(m, i, j) if direction in WIRES[o].connections}
        for o in options:
            m[i][j] = o

            out = WIRES[o].get_out(direction)
            di, dj = OFFSETS[out]
            res = help(m, i + di, j + dj, OPPOSITE[out])
            if res:
                return res
        # cleanup
        m[i][j] = current
        visited.discard((i, j))
        return False

    help(m, 0, 0, DOWN)
    return m


# print(check_adjecent(test, 0, 0))

# print("\n".join(["".join(l) for l in deduce(test)]))
deduce(test)
print(test == test_res)
print(cost(test), cost(test) == 1853455)
print(cost(deduce(data)))
deduce_loop(test)
print("\n".join(["".join(l) for l in test]))
print(cost(test) == 2663193)
deduce_loop(data)
print(cost(data))
