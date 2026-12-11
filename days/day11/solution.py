"""Day 11"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)
from math import inf

def parse(data: str):
    return data.strip().splitlines()


def part1(data: str):
    xs = parse(data)
    return run(xs, 2026)

def run(instr, input):
    acc = input
    for line in instr:
        parts = line.split()
        if len(parts) > 5:
            compare = int(parts[-1])
            if parts[-2] == '>' and acc <= compare:
                continue
            if parts[-2] == '<' and acc >= compare:
                continue
        if parts[3] == '-':
            acc = int(parts[2]) - acc
        else:
            acc = acc + int(parts[4])
    return acc

def part2(data: str):
    xs = parse(data)
    res = [(2026, 2026)]
    for line in reversed(xs):
        parts = line.split()
        value = 0
        op = "sub"
        if parts[3] == '-':
            value = int(parts[2])
        else:
            value = int(parts[4])
            op = "add"
        cond = None
        if len(parts) > 5:
            cond = (parts[7], int(parts[8]))
        next = []
        for seg in res:
            next += apply(seg, op, value, cond)
        res = merge(next)
    return sum([y - x + 1 for x, y in res])

def apply(segment, op, value, cond):
    x, y = segment
    if cond is None:
        satisfied, unsatisfied = (-inf, +inf), None
    elif cond[0] == '>':
        satisfied, unsatisfied = (cond[1] + 1, inf), (-inf, cond[1])
    else:
        satisfied, unsatisfied = (-inf, cond[1] - 1), (cond[1], inf)

    if op == "add":
        reverse = (x - value, y - value)
    else: 
        reverse = (value - y, value - x)

    s = intersect(satisfied, reverse)
    u = intersect(unsatisfied, segment)
    res = []
    if s:
        res.append(s)
    if u:
        res.append(u)
    return res

def intersect(one, two):
    if not one or not two:
        return None
    s, e = max(one[0], two[0]), min(one[1], two[1])
    if s <= e:
        return (s, e)
    return None

def merge(segments):
    segments = sorted(segments)
    x, y = segments[0]
    res = []
    for i in range(1, len(segments)):
        if y + 1 == segments[i][0]:
            y = segments[i][1]
        else:
            res.append((x, y))
            x, y = segments[i]
    res.append((x, y))
    return res