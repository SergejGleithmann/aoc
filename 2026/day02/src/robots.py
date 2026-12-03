ORDER: str = "roygbv"

waypoints: dict[str, int] = dict(zip(ORDER, range(len(ORDER))))

with open("2026/day02/resources/input.txt", "r") as file:
    data: list[int] = [waypoints[x] for x in file.read() if x != "\n"]


## PART 1
def step(origin: int, destination: int):
    res: int = (destination + len(ORDER) - origin) % len(ORDER)
    return res if res != 0 else len(ORDER)


def total_steps(data: list[int]) -> int:
    state: int = 0
    steps: int = 0
    for i in data:
        steps += step(state, i)
        state = i
    return steps


print(total_steps(data))


## PART 2
def optimal(data: list[int]) -> int:
    occs: dict[int, int] = {}
    for i in data:
        occs[i] = occs.get(i, 0) + 1
    return sum([6 * x for x in occs.values()]) - len(occs.keys())


print(optimal(data))
