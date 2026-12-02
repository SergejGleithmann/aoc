ORDER = "roygbv"

waypoints = dict(zip(ORDER, range(len(ORDER))))

with open("2026/day02/resources/input.txt", "r") as file:
    data = [waypoints[x] for x in file.read() if x != "\n"]


## PART 1
def step(origin, destination):
    if origin < destination:
        return destination - origin
    else:
        return destination + len(ORDER) - origin


def total_steps(data):
    state = 0
    steps = 0
    for i in data:
        steps += step(state, i)
        state = i
    return steps


print(total_steps(data))


## PART 2
def optimal(data):
    occs = {}
    for i in data:
        occs[i] = occs.get(i, 0) + 1

    state = 0
    # assert len(occs.keys()) == len(ORDER)
    return sum([6 * x for x in occs.values()]) - len(occs.keys())


print(optimal(data))
