with open("2026/day04/resources/input.txt", "r") as file:
    barcodes: list[list[str]] = [list(line) for line in file.read().splitlines()]
    long_barcode: list[list[str]] = [char for line in barcodes for char in line]

examples: list[list[str]] = [
    list(x) for x in ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
]

with open("2026/day04/resources/long_example.txt", "r") as file:
    long_example: list[list[str]] = [
        char for line in file.read().splitlines() for char in line
    ]


def fits(command: list[str], barcode: list[str]):
    for i, x in enumerate(barcode):
        command_pos = i % len(command)
        if command[command_pos] == "?":
            command[command_pos] = x
        elif x not in ["?", command[command_pos]]:
            return None
    return command


def optimal_command(barcode: list[str]):
    maximum = len(barcode)
    minimum = max(len({x for x in barcode if x != "?"}), 1)
    for i in range(minimum, maximum + 1):
        candidate = fits(barcode[:i], barcode)
        if candidate != None:
            return i, candidate
    raise Exception(f"Impossible state: {barcode}")


def total_cost(barcodes: list[list[str]]) -> int:
    return sum([optimal_command(barcode)[0] for barcode in barcodes])


# Part 1
print(total_cost(examples))
print(total_cost(barcodes))

# Part 2
print(optimal_command(long_example)[0])
print(optimal_command(long_barcode)[0])
