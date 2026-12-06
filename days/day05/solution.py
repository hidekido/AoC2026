"""Day 5"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)
import sys
sys.setrecursionlimit(10**6)

def parse(data: str):
    return data.strip().splitlines()


def part1(data: str):
    xs = data.strip().split(" ")
    res = defaultdict(int)
    for i in range(len(xs)):
        for j in range(len(xs)):
            for k in range(len(xs)):
                val = apply(apply(apply(0, xs[i]), xs[j]), xs[k])
                res[val] += 1
    return sum(res)

def apply(val: int, op: str) -> int:
    op = op.strip("[]")
    s = list(str(val))
    if m := re.fullmatch(r"(\d+)->(\d+)", op):
        a, b = map(int, m.groups())
        a = str(a)
        b = str(b)
        
        for i in range(len(s)):
            if s[i] == a:
                s[i] = b
        return int("".join(s))

    if op == "bksp":
        if len(s) == 1:
            return 0
        return int("".join(s[:-1]))

    if m := re.fullmatch(r"\*(\d+)", op):
        a = int(m[1])
        return val * a

    if m := re.fullmatch(r"(\d+)", op):
        a = int(m[1])
        s.append(str(a))
        return int("".join(s))

    if m := re.fullmatch(r"\/(\d+)", op):
        a = int(m[1])
        return val // a

    return int(f"{val:o}")

def part2(data: str):
    xs = data.strip().split(" ")
    res = defaultdict(int)
    def rec(num: int):
        if res[num] > 0:
            return
        res[num] += 1
        for op in xs:
            val = apply(num, op)
            if val > 9999:
                continue
            rec(val)
    rec(0)
    return sum(res)
