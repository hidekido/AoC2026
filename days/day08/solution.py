"""Day 8"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)

def parse(data: str):
    return data.strip().splitlines()


def part1(data: str):
    xs = parse(data)
    seed = xs[0].split()[-1]
    start = int(xs[1].split()[-1])
    length = int(xs[2].split()[-1])
    cur = list(seed)
    iteration = 1
    while len(cur) < start + length + 1:
        for i in range(iteration * 2 - 2, iteration - 2, -1):
            cur.append(cur[i])
        iteration += 1
    return "".join(cur[start - 1:start + length - 1])


def part2(data: str):
    xs = parse(data)
    seed = xs[0].split()[-1]
    start = int(xs[1].split()[-1]) + 100000000000000
    length = int(xs[2].split()[-1])
    res = []
    # S = n·a + d·n(n−1)/2
    # i = n + n(n - 1) / 2
    # n^2 + n - 2i = 0
    # n = (-1 + sqrt(1 + 4 * 2i)) / 2
    
    for i in range(start - 1, start + length - 1):
        cur = i
        while cur >= len(seed):
            sum = cur - len(seed) + 1
            n = math.ceil((-1 + math.sqrt(1 + 8 * sum)) / 2)
            end = n * (2 + (n - 1)) // 2 + len(seed)
            cur = end - cur + n - 2
        res.append(seed[cur])
    
    return "".join(res)

