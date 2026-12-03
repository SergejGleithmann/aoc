class Forest:
    def __init__(self, data):
        self.data = data

    def is_square(self, p, q):
        return self.data[p[0]][q[1]] == "#" and self.data[q[0]][p[1]] == "#"

    def check_diag(self, x, y, d=(1, 1)):
        res = 0
        candidates = []
        for i in range(len(self.data) - max(x, y)):
            if self.data[x + i * d[0]][y + i * d[1]] == "#":
                candidates.append((x + i, y + i))
        while len(candidates) > 1:
            c0 = candidates.pop()
            for c1 in candidates:
                res += self.is_square(c0, c1)
        return res

    def find_all_squares(self):
        res = self.check_diag(0, 0)
        for i in range(1, len(self.data) - 1):
            res += self.check_diag(i, 0)
            res += self.check_diag(0, i)
        return res

    def find_all_rotated_squares(self):
        res = self.check_diag(0, 0)
        for i in range(1, len(self.data) - 1):
            res += self.check_diag(i, 0)
            res += self.check_diag(0, i)
        return res


with open("2026/day03/resources/input.txt", "r") as file:
    forest = Forest(file.read().splitlines())

with open("2026/day03/resources/test.txt", "r") as file:
    test = Forest(file.read().splitlines())

with open("2026/day03/resources/test2.txt", "r") as file:
    test2 = Forest(file.read().splitlines())

with open("2026/day03/resources/test3.txt", "r") as file:
    test3 = Forest(file.read().splitlines())

with open("2026/day03/resources/test4.txt", "r") as file:
    test4 = Forest(file.read().splitlines())

assert len(forest.data) == len(forest.data[0])

print(forest.find_all_squares())
print(test.find_all_squares())
print(test2.find_all_squares())
print(test3.find_all_squares())

print(test4.find_all_squares())
