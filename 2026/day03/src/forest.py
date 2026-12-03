# simple handwritten 2d map and 2d Point
from aoc_utils.two_d import Point, Map

with open("2026/day03/resources/input.txt", "r") as file:
    forest = Map(file.read().splitlines())

with open("2026/day03/resources/test.txt", "r") as file:
    test = Map(file.read().splitlines())

with open("2026/day03/resources/test2.txt", "r") as file:
    test2 = Map(file.read().splitlines())

with open("2026/day03/resources/test3.txt", "r") as file:
    test3 = Map(file.read().splitlines())

with open("2026/day03/resources/test4.txt", "r") as file:
    test4 = Map(file.read().splitlines())

with open("2026/day03/resources/test5.txt", "r") as file:
    test5 = Map(file.read().splitlines())


### Variante, die Quadratkoordinaten sammelt
def return_square(forest: Map, p: Point, q: Point) -> frozenset[int] | None:
    d = ((q - p) * (-1, 1)).swap()
    assert d[0] >= 0 and d[1] <= 0
    check = (
        forest.in_bounds(p + d)
        and forest.get(p + d) == "#"
        and forest.in_bounds(q + d)
        and forest.get(q + d) == "#"
    )
    return frozenset({p, q, p + d, q + d}) if check else None


def find_squares(forest: Map) -> tuple[int, int]:
    res1 = set()
    res2 = set()
    for i in range(forest.dim[0]):
        for j in range(forest.dim[1]):
            if forest.get((i, j)) == "#":
                for x in range(i, forest.dim[0]):
                    for y in range(j, forest.dim[1]):
                        if forest.get((x, y)) == "#":
                            if i != x or j != y:
                                check = return_square(
                                    forest, Point((i, j)), Point((x, y))
                                )
                                if check:
                                    # print((i, j), (x, y))
                                    res2.add(check)
                                    if i == x or j == y:
                                        res1.add(check)
    return len(res1), len(res2)


### Variante, die nur zählt
def check_square(forest: Map, p: Point, q: Point) -> bool:
    d = ((q - p) * (-1, 1)).swap()
    return (
        forest.in_bounds(p + d)
        and forest.get(p + d) == "#"
        and forest.in_bounds(q + d)
        and forest.get(q + d) == "#"
    )


def count_squares(forest) -> tuple[int, int]:
    res1 = 0
    res2 = 0
    for i in range(forest.dim[0]):
        for j in range(forest.dim[1]):
            if forest.get((i, j)) == "#":
                for x in range(i + 1, forest.dim[0]):
                    for y in range(j, forest.dim[1]):
                        if forest.get((x, y)) == "#":
                            if i != x or j != y:

                                if check_square(forest, Point((i, j)), Point((x, y))):
                                    res2 += 1
                                    if i == x or j == y:
                                        res1 += 1
    return res1, res2


### (Part 1, Part 2)
print(find_squares(forest) == count_squares(forest))
#### Tests
print(find_squares(test) == count_squares(test))  # 2
print(find_squares(test2) == count_squares(test2))  # 30
print(find_squares(test3) == count_squares(test3))  # 5
print(find_squares(test4) == count_squares(test4))  # 2
print(find_squares(test5) == count_squares(test5))  # 5
