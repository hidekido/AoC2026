"""Day 2"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)


def parse(data: str):
    return data.strip().splitlines()


def part1(data: str):
    pattern = "roygbv"
    pos = 0
    res = 0
    for char in data:
        for index, next in enumerate(pattern):
            if next != char:
                continue
            if index > pos:
                res += index - pos
            else:
                res += len(pattern) - pos + index
            pos = index
    return res


def part2(data: str):
    mp = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    counts = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    last = "r"
    res = 0
    def dist(x: str, y: str) -> int:
        if mp[y] > mp[x]:
            return mp[y] - mp[x]
        return len(mp) - mp[x] + mp[y]
    for val in data:
        counts[val] += 1
    for i in range(len(data)):
        best = 0
        bestTarget = "r"
        for key in counts:
            if counts[key] == 0:
                continue
            if dist(last, key) > best:
                best = dist(last, key)
                bestTarget = key
        res += best
        last = bestTarget
        counts[last] -= 1
    return res
