"""Day 10"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)
from collections import deque
import heapq

def parse(data: str):
    fields = [[]]
    for line in data.strip().splitlines():
        if line == "":
            fields.append([])
        else:
            fields[-1].append(list(line))
    return fields

def part1(data: str):
    fields = parse(data)
    prod = 1
    for field in fields:
        dists = calc_dists(field)
        robots = get_robots(field)
        total = 0
        for robot in robots:
            total += dists[robot]
        prod *= total
    return prod

dirs = [[0, 1], [1, 0], [-1, 0], [0, -1]]

def calc_dists(field):
    n, m = len(field), len(field[0])
    res = {}
    shelters = []
    for i in range(n):
        for j in range(m):
            if field[i][j] == 'S':
                shelters.append((i, j))
                res[(i, j)] = 0
    for x, y in shelters:

        q = deque([(x, y)])
        
        while len(q) > 0:
            x, y = q.popleft()
            for i, j in dirs:
                if x + i < 0 or x + i >= n or y + j < 0 or y + j >= m:
                    continue
                if field[x + i][y + j] == '#' :
                    continue
                key = (x + i, y + j)
                if key in res:
                    continue
                q.append(key)
                res[key] = res[(x, y)] + 1
    return res

def get_robots(field):
    n, m = len(field), len(field[0])
    res = []
    for i in range(n):
        for j in range(m):
            if field[i][j] == '@':
                res.append((i, j))
    return res

def part2(data: str):
    fields = parse(data)
    prod = 1
    for field in fields:
        dists = calc_dists(field)
        robots = get_robots(field)
        prod *= search(dists, robots)
    return prod

def search(dists, robots):
    start = tuple(robots)
    q = []
    heapq.heappush(q, (max_dist(start, dists), 0, start))
    visited = defaultdict(bool)
    while len(q) > 0:
        dist, passed, state = heapq.heappop(q)
        if visited[state]:
            continue
        visited[state] = True
        if max_dist(state, dists) == 0:
            return passed
        for x, y in dirs:
            next_state = []
            for i, j in state:
                key = (i + x, j + y)
                if key not in dists:
                    next_state.append((i, j))
                    continue
                next_state.append(key)
            next_state = tuple(next_state)
            heapq.heappush(q, (max_dist(next_state, dists) + passed + 1, passed + 1, next_state))
    return -1


def max_dist(positions, dists):
    return max([dists[pos] for pos in positions])