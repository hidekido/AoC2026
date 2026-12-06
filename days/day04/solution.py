"""Day 4"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)


def parse(data: str):
    return data.strip().splitlines()


def part1(data: str):
    xs = parse(data)
    res = 0
    for line in xs:
        val = solve(line)
        print(line, val)
        res += val
    return res

def solve(line: str) -> int:
    n = len(line)
    def check(chunk) -> bool:
        uniq = []
        for i in range(len(chunk)):
            uniq.append(defaultdict(int))
        for i in range(n):
            uniq[i % len(chunk)][line[i]] += 1
        for count in uniq:
            if len(count) == 1 or len(count) == 2 and count['?'] > 0:
                continue
            return False
        return True
    for res in range(1, n + 1):
        chunk = line[:res]
        if check(chunk):
            return res
    return 1

def part2(data: str):
    xs = data.replace("\n", "")
    return solve(xs)
