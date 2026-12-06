"""Day 1"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)


def parse(data: str) -> Counter[int]:
    return Counter(ints(data))


def part1(data: Counter):
    return math.prod(value for value, _ in parse(data).most_common(3))


def part2(data: Counter):
    return math.prod(value for value, _ in parse(data).most_common()[:-4:-1])
