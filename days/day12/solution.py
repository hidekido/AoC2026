"""Day 12"""
from utils import *  # noqa: F401,F403  (ints, lines, grid, Counter, defaultdict, ...)

from typing import NamedTuple


class State(NamedTuple):
    cost: int
    x: int
    y: int
    d: str


def parse(data: str):
    return data.strip().splitlines()


def part1(data: str):
    xs = parse(data)
    rec = {}
    mun = {}
    index = 0
    while index < len(xs):
        room = xs[index].split("\"")[1]
        rec_room = []
        index += 2
        while xs[index] != "":
            rec_room.append(list(xs[index]))
            index += 1
        mun_room = []
        index += 1
        while index < len(xs) and xs[index] != "":
            mun_room.append(list(xs[index]))
            index += 1
        index += 2
        mun[room] = mun_room
        rec[room] = rec_room
    n, m = len(mun['T']), len(mun['T'][0])
    dirs = [[0, 1, "r"], [1, 0, "d"], [-1, 0, "u"], [0, -1, "l"]]

    def map_start(enter):
        match enter:
            case "r": return State(0, n // 2, 0,     "r")
            case "l": return State(0, n // 2, m - 1, "l")
            case "d": return State(0, 0,      m // 2, "d")
            case "u": return State(0, n - 1,  m // 2, "u")
            case _:   raise ValueError(enter)

    def map_finish(x, y):
        if x == -1:
            return 'u'
        if x == n:
            return 'd'
        if y == -1:
            return 'l'
        if y == m:
            return 'r'
        return None
    
    @cache
    def get_mun_paths(enter, room):
        start = map_start(enter)
        res = []
        if mun[room][start.x][start.y] != '.':
            return res
        visited = set()
        pq = [start]
        while pq:
            path, x, y, d = heapq.heappop(pq)
            if (x, y) in visited:
                continue
            visited.add((x, y))
            finish = map_finish(x, y)
            if finish:
                res.append((finish, path))
                continue
            
            for i, j, d in dirs:
                if i + x >= 0 and i + x < n and j + y >= 0 and j + y < m and mun[room][i + x][j + y] != '.':
                    continue
                heapq.heappush(pq, State(path + 1, i + x, j + y, d))
        return res

    @cache
    def get_paths(enter, room, degree):
        if degree == 0:
            return get_mun_paths(enter, room)
        start = map_start(enter)
        res = []
        pq = [start]
        visited = set()
        while pq:
            path, x, y, d = heapq.heappop(pq)
            if (x, y) in visited:
                continue
            visited.add((x, y))
            finish = map_finish(x, y)
            if finish:
                res.append((finish, path))
                continue
            
            next_rooms = get_paths(d, rec[room][x][y], degree - 1)
            for d, cost in next_rooms:
                i, j = x, y
                match d:
                    case "r":
                        j += 1
                    case "l":
                        j -= 1
                    case "u":
                        i -= 1
                    case "d":
                        i += 1
                heapq.heappush(pq, State(path + cost, i, j, d))
        return res

    return get_paths("r", "T", 9)[1][1] - 1


def part2(data: str):
    xs = parse(data)
    return None
